import pytest

from conftest import PREFIX, RUN


@pytest.fixture(scope="module")
def report_customer(api, admin):
    phone = "139" + str(int(RUN, 16)).zfill(8)
    password = "PortalPass123"
    status, customer = api.post("/customers/", admin, json={
        "name": f"{PREFIX}reporter {RUN}",
        "company": f"{PREFIX}company {RUN}",
        "phone": phone,
        "password": password,
        "sla_response_hours": 3,
    })
    assert status == 200, customer
    status, portal = api.post("/customer/login", json={"phone": phone, "password": password})
    assert status == 200, portal
    return customer, portal["token"]


def test_collaborator_can_find_assigned_order_in_my_orders(api, builder, techs):
    order = builder.to("SUBMITTED", case="collaboration")
    status, assigned = builder.move(
        order["id"], "ASSIGNED", technician_id=techs["a"]["id"],
        collaborator_ids=[techs["b"]["id"]],
    )
    assert status == 200, assigned
    for relation in (None, "collaborating"):
        params = {"mine": "all", "keyword": order["work_order_no"]}
        if relation:
            params["relation"] = relation
        status, page = api.get("/work-orders/", techs["b"]["token"], params=params)
        assert status == 200, page
        assert [item["id"] for item in page["items"]] == [order["id"]]
    status, page = api.get("/work-orders/", techs["b"]["token"], params={
        "mine": "all", "relation": "assigned", "keyword": order["work_order_no"],
    })
    assert status == 200 and page["total"] == 0


def test_admin_report_appears_in_customer_portal_only_after_submission(api, builder, report_customer):
    customer, portal_token = report_customer
    order = builder.create(case="chat-report", customer_id=customer["id"])
    assert order["customer_id"] == customer["id"]
    assert order["customer_company"] == customer["company"]
    status, reports = api.get("/customer/reports", portal_token)
    assert status == 200 and all(item["id"] != order["id"] for item in reports["items"])
    status, submitted = builder.move(order["id"], "SUBMITTED")
    assert status == 200, submitted
    status, reports = api.get("/customer/reports", portal_token)
    assert status == 200
    assert any(item["id"] == order["id"] and item["status"] == "SUBMITTED" for item in reports["items"])


def test_admin_can_change_customer_only_before_submission(api, admin, builder, report_customer):
    customer, _ = report_customer
    order = builder.create(case="chat-report-draft")
    assert order["customer_id"] is None
    path = f"/work-orders/{order['id']}"
    status, linked = api.put(path, admin, json={"customer_id": customer["id"]})
    assert status == 200 and linked["customer_id"] == customer["id"]
    status, unlinked = api.put(path, admin, json={"customer_id": None})
    assert status == 200 and unlinked["customer_company"] is None
    status, submitted = builder.move(order["id"], "SUBMITTED")
    assert status == 200 and submitted["customer_id"] is None
    status, result = api.put(path, admin, json={"customer_id": customer["id"]})
    assert status == 400, result


def test_staff_can_search_by_customer_company(api, admin, report_customer):
    customer, portal_token = report_customer
    status, order = api.post("/customer/reports", portal_token, json={
        "fault_description": f"{PREFIX}customer search {RUN}",
    })
    assert status == 200, order
    status, page = api.get("/work-orders/", admin, params={"keyword": customer["company"]})
    assert status == 200, page
    assert order["work_order_no"] in [item["work_order_no"] for item in page["items"]]
