"""独立回归测试，不依赖运行中的服务或业务库。"""
import time
from datetime import date
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

from app.api import auth, customer, devices, dingtalk, export, work_orders
from app.core.login_limit import limit_login
from app.core.security import get_current_user
from app.schemas import WorkOrderCreate, WorkOrderUpdate
from app.services.work_order_no import next_work_order_no


@pytest.fixture(scope="session", autouse=True)
def cleanup():
    """覆盖只适用于在线集成测试的清理夹具。"""


@pytest.mark.parametrize("schema", [WorkOrderCreate, WorkOrderUpdate])
def test_order_input(schema):
    order = schema(fault_description="test", customer_accept_status="ACCEPTED",
                   is_on_hold=True, hold_total_minutes=50, reporter_id=8)
    assert order.model_dump(exclude_unset=True) == {"fault_description": "test"}


@pytest.mark.parametrize("path", ["/register", "/register-dingtalk", "/dingtalk/create-new-account"])
def test_registration(path):
    app = FastAPI()
    app.include_router(auth.router)
    assert TestClient(app).post(path).status_code == 403


def test_export_and_device_permissions():
    app = FastAPI()
    app.include_router(export.router)
    app.include_router(devices.router, prefix="/devices")
    app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(role="TECHNICIAN")
    client = TestClient(app)
    assert client.get("/devices.xlsx").status_code == 403
    assert client.delete("/devices/42").status_code == 403


def test_wrong_codes_expire(monkeypatch):
    phone = "test"
    monkeypatch.setattr(auth, "_verify_codes", {phone: dict(code="1", tried=0, ts=time.time(), scene="bind")})
    for _ in range(5):
        with pytest.raises(HTTPException):
            auth.verify_code(auth.VerifyCodeRequest(phone=phone, code="2"))
    assert phone not in auth._verify_codes


def test_disabled_user():
    with pytest.raises(HTTPException) as exc:
        auth._build_login_result(SimpleNamespace(is_active=False))
    assert exc.value.status_code == 403


def test_login_limit():
    for _ in range(10):
        limit_login(None, "test", "name")
    with pytest.raises(HTTPException) as exc:
        limit_login(None, "test", "NAME")
    assert exc.value.status_code == 429


def test_scheduler(monkeypatch):
    monkeypatch.setattr(dingtalk.settings, "SCHEDULER_TOKEN", "")
    assert not dingtalk._check_scheduler_token("")
    monkeypatch.setattr(dingtalk.settings, "SCHEDULER_TOKEN", "configured")
    assert dingtalk._check_scheduler_token("configured")


def test_numbering():
    with Session(create_engine("sqlite://")) as db:
        db.execute(text("CREATE TABLE work_orders (work_order_no TEXT)"))
        for suffix in ["999", "1000", "custom"]:
            db.execute(text("INSERT INTO work_orders VALUES (:n)"), {"n": "xgsz-20260101-" + suffix})
        assert next_work_order_no(db, date(2026, 1, 1)) == "xgsz-20260101-1001"


def test_duplicate_accept():
    db = MagicMock()
    query = db.query.return_value.filter.return_value
    query.with_for_update.return_value.first.return_value.customer_accept_status = "ACCEPTED"
    with pytest.raises(HTTPException) as exc:
        customer.accept_report(1, customer.CustomerAcceptIn(accepted=False), SimpleNamespace(id=1), db)
    assert exc.value.status_code == 409
    db.commit.assert_not_called()


def test_mcp_requires_key(monkeypatch):
    from app.main import mcp_access_guard, settings
    app = FastAPI()
    app.middleware("http")(mcp_access_guard)
    app.get("/mcp")(lambda: {})
    client = TestClient(app)
    monkeypatch.setattr(settings, "MCP_API_KEY", "")
    assert client.get("/mcp").status_code == 403
    monkeypatch.setattr(settings, "MCP_API_KEY", "configured")
    assert client.get("/mcp", headers={"Authorization": "Bearer configured"}).status_code == 200


def test_private_imports(tmp_path):
    from app.main import AttachmentFiles
    app = FastAPI()
    app.mount("/files", AttachmentFiles(directory=tmp_path))
    client = TestClient(app)
    for folder in ("pdf_import", "excel_import"):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "test").write_text("private")
        assert client.get(f"/files/{folder}/test").status_code == 404
    (tmp_path / "photo.jpg").write_bytes(b"test")
    assert client.get("/files/photo.jpg").status_code == 200


def test_health(monkeypatch):
    from app.main import health_check
    from app.core import database, cache_service
    monkeypatch.setattr(cache_service, "cache_service", SimpleNamespace(client=None))
    monkeypatch.setattr(database, "engine", create_engine("sqlite://"))
    assert health_check()["redis"] == "unavailable"
    monkeypatch.setattr(database, "engine", MagicMock())
    database.engine.connect.side_effect = RuntimeError()
    assert health_check().status_code == 503


def test_export_filters_match_list():
    app = FastAPI()
    app.include_router(export.router)
    app.include_router(work_orders.router, prefix="/orders")
    paths = app.openapi()["paths"]
    def params(url):
        return {param["name"] for param in paths[url]["get"]["parameters"]}
    assert params("/work-orders.xlsx") == params("/orders/") - {"page", "page_size"}


def test_excel_text():
    from openpyxl import Workbook
    from app.services.excel_style import add_sheet
    wb = Workbook()
    add_sheet(wb, "test", ["name"], [["=example"]])
    cell = wb["test"]["A4"]
    assert cell.data_type == "s" and cell.value == "=example"
