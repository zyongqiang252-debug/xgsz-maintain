import sys
import os

# 将 backend 目录添加到 Python 搜索路径（确保 app 模块可被找到）
# __file__ = backend/app/main.py → dirname = backend/app → dirname = backend
_backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _backend_dir not in sys.path:
    sys.path.insert(0, _backend_dir)

# 同时支持从项目根目录运行的情况
_project_root = os.path.dirname(_backend_dir)
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import asyncio
from loguru import logger

from app.core.config import settings
from app.core.ws_manager import manager as notification_ws
from app.api import work_orders, knowledge, devices, spare_parts, users, categories, search, dashboard, dispatch, duty_schedules, leave_requests, notifications, customer, customers
from app.api import warehouses, stocktakes, part_instances, spare_part_requisitions
from app.api.work_order_imports import router as work_order_imports_router
from app.api.manual_codes import router as manual_codes_router
from app.api.dingtalk import router as dingtalk_router, ensure_oa_services_started, stop_oa_services
from app.api.session import router as session_router
from app.api.fault_codes import router as fault_codes_router
from app.api.cascade_data import router as cascade_data_router
from app.api.upload import router as upload_router
from app.api.auth import router as auth_router
from app.api.dingtalk_mock import router as dingtalk_mock_router
from app.api.mobile import router as mobile_router
from app.mcp.server import mcp_http_app

logger.remove()
logger.add(
    settings.LOG_FILE,
    rotation="10 MB",
    retention="30 days",
    level=settings.LOG_LEVEL,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    enqueue=False,
    backtrace=False,
    diagnose=False,
)
# 标准输出：低延迟，排查钉钉机器人链路必看
import sys as _sys
logger.add(
    _sys.stdout,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {message}",
    enqueue=False,
    backtrace=False,
    diagnose=False,
)

# MCP Server 实例（lifespan 与 mount 复用同一实例）
_mcp_app = mcp_http_app()


@asynccontextmanager
async def lifespan(app: FastAPI):
    notification_ws.set_loop(asyncio.get_running_loop())
    logger.info(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION} 启动中...")
    logger.info(f"📊 数据库: {settings.DATABASE_URL.split('@')[1] if '@' in settings.DATABASE_URL else 'N/A'}")
    logger.info(f"🔴 Redis: {settings.REDIS_HOST}:{settings.REDIS_PORT}")
    # 第三方接入参数以数据库为准（网页「系统设置」里填的），.env 只作兜底
    try:
        from app.core.database import SessionLocal
        from app.core.runtime_settings import load_into_settings
        _db = SessionLocal()
        try:
            load_into_settings(_db)
        finally:
            _db.close()
    except Exception as e:
        logger.warning(f"⚠️ 加载运行期配置失败（沿用 .env）: {e}")
    logger.info(f"🤖 DeepSeek API: {'已配置' if settings.DEEPSEEK_API_KEY else '未配置'}")
    # 预热：探测推理服务（bge-m3 编码 + reranker 重排）是否就绪，不阻塞启动
    try:
        from app.core.embeddings import is_server_available
        from app.core.config import settings as _s
        if is_server_available():
            logger.info(f"🧠 推理服务就绪: {_s.EMBEDDING_SERVER_URL}（{_s.EMBEDDING_MODEL_NAME} + {_s.RERANKER_MODEL_NAME}）")
        else:
            logger.warning(
                f"⚠️ 推理服务不可用: {_s.EMBEDDING_SERVER_URL}。检索将降级为 BM25-only，"
                "请尽快启动推理服务（start_all.ps1 / start_embedding_server.ps1）"
            )
    except Exception as e:
        logger.warning(f"⚠️ 推理服务探测失败: {e}")
    # MCP Server 生命周期（StreamableHTTPSessionManager 任务组初始化）
    try:
        ensure_oa_services_started(app)
        async with _mcp_app.lifespan(app):
            yield
    finally:
        stop_oa_services(app)
    logger.info("👋 应用关闭中...")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="芯光智数 - 以工单收录与知识沉淀为核心",
    lifespan=lifespan,
    # 生产环境可用 DOCS_ENABLED=false 关掉接口文档，避免暴露全部路由
    docs_url="/docs" if settings.DOCS_ENABLED else None,
    redoc_url="/redoc" if settings.DOCS_ENABLED else None,
    openapi_url="/openapi.json" if settings.DOCS_ENABLED else None,
)

_cors_origins = [o.strip() for o in (settings.CORS_ORIGINS or "").split(",") if o.strip()]
if not _cors_origins:
    _cors_origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(work_orders.router, prefix="/api/v1/work-orders", tags=["工单管理"])
app.include_router(knowledge.router, prefix="/api/v1/knowledge", tags=["知识管理"])
app.include_router(manual_codes_router, prefix="/api/v1/manual-codes", tags=["设备手册错误码"])
app.include_router(devices.router, prefix="/api/v1/devices", tags=["设备管理"])
app.include_router(warehouses.router, prefix="/api/v1/warehouses", tags=["仓库库位"])
app.include_router(stocktakes.router, prefix="/api/v1/stocktakes", tags=["库存盘点"])
app.include_router(part_instances.router, prefix="/api/v1/part-instances", tags=["备件实例"])
# ⚠️ 领用单路径是 /spare-parts/requisitions，必须注册在 /spare-parts/{part_id} 之前，
# 否则 "requisitions" 会被当成 part_id 去转 int 而报 422。
app.include_router(spare_part_requisitions.router, prefix="/api/v1/spare-parts/requisitions", tags=["备件领用"])
app.include_router(spare_parts.router, prefix="/api/v1/spare-parts", tags=["备件管理"])
app.include_router(users.router, prefix="/api/v1/users", tags=["用户管理"])
app.include_router(categories.router, prefix="/api/v1/categories", tags=["分类管理"])
app.include_router(search.router, prefix="/api/v1/search", tags=["知识检索"])
app.include_router(session_router, prefix="/api/v1/session", tags=["会话管理"])
app.include_router(dingtalk_router, prefix="/api/v1/dingtalk", tags=["钉钉集成"])
app.include_router(mobile_router, prefix="/api/v1", tags=["移动端"])
app.include_router(fault_codes_router, prefix="/api/v1", tags=["故障码映射"])
app.include_router(cascade_data_router, prefix="/api/v1", tags=["级联分类数据"])
app.include_router(upload_router, prefix="/api/v1", tags=["文件上传"])
app.include_router(auth_router, prefix="/api/v1/auth", tags=["认证登录"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["数据驾驶舱"])
app.include_router(duty_schedules.router, prefix="/api/v1/duty-schedules", tags=["排班管理"])
app.include_router(leave_requests.router, prefix="/api/v1/leave-requests", tags=["请假申请"])
app.include_router(notifications.router, prefix="/api/v1/notifications", tags=["站内通知"])
app.include_router(customer.router, prefix="/api/v1", tags=["客户报修门户"])
app.include_router(customers.router, prefix="/api/v1", tags=["客户管理"])
app.include_router(dispatch.router, tags=["派工管理"])
if settings.DINGTALK_MOCK_MODE:
    app.include_router(dingtalk_mock_router, tags=["钉钉扫码模拟"])
app.include_router(work_order_imports_router, prefix="/api/v1/work-order-imports", tags=["历史工单导入"])
from app.api.system_settings import router as system_settings_router  # noqa: E402
from app.api.export import router as export_router  # noqa: E402
app.include_router(system_settings_router, prefix="/api/v1/system-settings", tags=["系统设置"])
app.include_router(export_router, prefix="/api/v1/export", tags=["报表导出"])
from app.api.export_all import router as export_all_router  # noqa: E402
app.include_router(export_all_router, prefix="/api/v1/export", tags=["一键导出"])
from app.api.maintenance import router as maintenance_router  # noqa: E402
from app.api.inspections import router as inspections_router  # noqa: E402
app.include_router(maintenance_router, prefix="/api/v1/maintenance", tags=["保养计划"])
app.include_router(inspections_router, prefix="/api/v1/inspections", tags=["点检巡检"])
from app.api.system_info import router as system_info_router  # noqa: E402
app.include_router(system_info_router, prefix="/api/v1/system-info", tags=["系统信息"])

# ============================================================
# MCP 经反向代理后不能依赖来源 IP 判断身份
@app.middleware("http")
async def mcp_access_guard(request: Request, call_next):
    if request.url.path.startswith("/mcp"):
        import hmac
        auth = request.headers.get("Authorization", "")
        key = settings.MCP_API_KEY
        if not key or not hmac.compare_digest(auth.encode(), f"Bearer {key}".encode()):
            return JSONResponse(status_code=403, content={"detail": "MCP access denied"})
    return await call_next(request)


app.mount("/mcp", _mcp_app, name="mcp")

# ============================================================
# 静态文件服务 - 上传附件目录
_uploads_dir = os.path.join(_backend_dir, "uploads")
os.makedirs(_uploads_dir, exist_ok=True)


class AttachmentFiles(StaticFiles):
    async def get_response(self, path, scope):
        # 导入原件不能通过静态附件路由读取，包括旧批次。
        if os.path.normcase(path.split(os.sep)[0]).lower() in {"pdf_import", "excel_import"}:
            return JSONResponse(status_code=404, content={"detail": "Not found"})
        return await super().get_response(path, scope)


app.mount("/api/v1/upload/files", AttachmentFiles(directory=_uploads_dir), name="upload_files")


# ============================================================
# 前端静态资源托管（SPA）：frontend/dist 构建产物
# 放在所有 API 路由之后挂载，未匹配的路径回落到 index.html（history 路由刷新不 404）
# ============================================================
_frontend_dist = os.path.join(_project_root, "frontend", "dist")


@app.get("/", tags=["系统"], include_in_schema=False)
async def root():
    """根路径：有前端构建产物时返回 SPA 首页，否则返回 API 信息"""
    if os.path.isfile(os.path.join(_frontend_dist, "index.html")):
        from fastapi.responses import FileResponse
        return FileResponse(os.path.join(_frontend_dist, "index.html"),
                            headers={"Cache-Control": "no-store, must-revalidate"})
    return {
        "message": f"欢迎使用 {settings.APP_NAME}",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "status": "running"
    }


if os.path.isdir(_frontend_dist):
    # assets 等静态资源（js/css/图片）
    app.mount("/assets", StaticFiles(directory=os.path.join(_frontend_dist, "assets")), name="frontend_assets")
else:
    logger.warning(f"⚠️ 前端构建产物不存在: {_frontend_dist}，根路径将返回 API 信息（执行 npm run build 生成）")


@app.get("/health", tags=["系统"])
def health_check():
    from sqlalchemy import text
    from app.core.database import engine
    from app.core.cache_service import cache_service

    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception:
        return JSONResponse(status_code=503, content={"status": "unhealthy", "database": "unavailable"})
    try:
        client = cache_service.client
        redis_ok = client is not None and client.ping()
    except Exception:
        redis_ok = False
    return {
        "status": "healthy",
        "database": "connected",
        "redis": "connected" if redis_ok else "unavailable",
        "version": settings.APP_VERSION,
        "mcp": "configured" if settings.MCP_API_KEY else "disabled",
    }


if os.path.isdir(_frontend_dist):
    # 静态资源 + SPA 兜底（单一路由）：命中 public 静态文件则返回文件，否则回落 index.html
    @app.get("/{full_path:path}", tags=["系统"], include_in_schema=False)
    async def frontend_static_or_spa(full_path: str):
        from fastapi.responses import FileResponse
        ext = os.path.splitext(full_path)[1].lower()
        if ext in {".png", ".jpg", ".jpeg", ".svg", ".ico", ".webp", ".txt", ".json"}:
            file_path = os.path.normpath(os.path.join(_frontend_dist, full_path))
            if file_path.startswith(os.path.normpath(_frontend_dist)) and os.path.isfile(file_path):
                return FileResponse(file_path)
            raise __import__("fastapi").HTTPException(status_code=404)
        return FileResponse(os.path.join(_frontend_dist, "index.html"),
                            headers={"Cache-Control": "no-store, must-revalidate"})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.BACKEND_PORT,
        reload=settings.DEBUG
    )