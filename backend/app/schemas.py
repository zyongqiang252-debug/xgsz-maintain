from pydantic import BaseModel, Field
from typing import Optional, List, Any, Generic, TypeVar
from datetime import date, datetime

T = TypeVar("T")


# ==================== 设备 ====================
class DeviceCreate(BaseModel):
    device_code: str = Field(..., max_length=50)
    alert_level: Optional[str] = None
    device_name: str = Field(..., max_length=200)
    device_type: Optional[str] = None
    model: Optional[str] = None
    manufacturer: Optional[str] = None
    location: Optional[str] = None
    purchase_date: Optional[date] = None
    warranty_expiry: Optional[date] = None
    remark: Optional[str] = None
    serial_no: Optional[str] = None
    room: Optional[str] = None
    rack_no: Optional[str] = None
    rack_unit: Optional[str] = None
    bmc_ip: Optional[str] = None
    business_ip: Optional[str] = None
    gpu_model: Optional[str] = None
    gpu_count: Optional[int] = None
    gpu_serial: Optional[str] = None
    driver_version: Optional[str] = None
    cuda_version: Optional[str] = None
    firmware_version: Optional[str] = None
    cpu_model: Optional[str] = None
    memory_gb: Optional[int] = None
    os_version: Optional[str] = None
    project: Optional[str] = None
    run_status: Optional[str] = "UNKNOWN"
    fault_tags: Optional[list] = None
    ext_system_id: Optional[str] = None
    status_source: Optional[str] = None
    status_reason: Optional[str] = None
    monitor_extra: Optional[dict] = None


class DeviceUpdate(BaseModel):
    device_name: Optional[str] = None
    alert_level: Optional[str] = None
    device_type: Optional[str] = None
    model: Optional[str] = None
    manufacturer: Optional[str] = None
    location: Optional[str] = None
    purchase_date: Optional[date] = None
    warranty_expiry: Optional[date] = None
    remark: Optional[str] = None
    serial_no: Optional[str] = None
    room: Optional[str] = None
    rack_no: Optional[str] = None
    rack_unit: Optional[str] = None
    bmc_ip: Optional[str] = None
    business_ip: Optional[str] = None
    gpu_model: Optional[str] = None
    gpu_count: Optional[int] = None
    gpu_serial: Optional[str] = None
    driver_version: Optional[str] = None
    cuda_version: Optional[str] = None
    firmware_version: Optional[str] = None
    cpu_model: Optional[str] = None
    memory_gb: Optional[int] = None
    os_version: Optional[str] = None
    project: Optional[str] = None
    run_status: Optional[str] = None
    last_heartbeat: Optional[datetime] = None
    fault_tags: Optional[list] = None
    ext_system_id: Optional[str] = None
    status_source: Optional[str] = None
    status_reason: Optional[str] = None
    last_sync_time: Optional[datetime] = None
    monitor_extra: Optional[dict] = None


class DeviceResponse(BaseModel):
    id: int
    alert_level: Optional[str] = None
    device_code: str
    device_name: str
    device_type: Optional[str]
    model: Optional[str]
    manufacturer: Optional[str]
    location: Optional[str]
    purchase_date: Optional[date]
    warranty_expiry: Optional[date]
    remark: Optional[str]
    serial_no: Optional[str] = None
    room: Optional[str] = None
    rack_no: Optional[str] = None
    rack_unit: Optional[str] = None
    bmc_ip: Optional[str] = None
    business_ip: Optional[str] = None
    gpu_model: Optional[str] = None
    gpu_count: Optional[int] = None
    gpu_serial: Optional[str] = None
    driver_version: Optional[str] = None
    cuda_version: Optional[str] = None
    firmware_version: Optional[str] = None
    cpu_model: Optional[str] = None
    memory_gb: Optional[int] = None
    os_version: Optional[str] = None
    project: Optional[str] = None
    run_status: Optional[str] = "UNKNOWN"
    last_heartbeat: Optional[datetime] = None
    fault_tags: Optional[list] = None
    ext_system_id: Optional[str] = None
    status_source: Optional[str] = None
    status_reason: Optional[str] = None
    last_sync_time: Optional[datetime] = None
    monitor_extra: Optional[dict] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ==================== 工单 ====================
class WorkOrderCreate(BaseModel):
    work_order_no: Optional[str] = Field(None, max_length=50)
    customer_id: Optional[int] = Field(None, gt=0)
    order_type: Optional[str] = None
    device_id: Optional[int] = None
    device_code: Optional[str] = None
    fault_object: Optional[str] = None
    fault_code: Optional[str] = None
    device_error_code: Optional[str] = None
    log_text: Optional[str] = None
    gpu_index: Optional[str] = None
    fault_device_sn: Optional[str] = None
    service_mode: Optional[str] = None
    need_rma: Optional[bool] = None
    is_on_hold: Optional[bool] = None
    hold_reason: Optional[str] = None
    hold_remark: Optional[str] = None
    hold_started_at: Optional[datetime] = None
    hold_total_minutes: Optional[int] = None
    rma_vendor: Optional[str] = None
    rma_no: Optional[str] = None
    rma_status: Optional[str] = None
    rma_shipped_at: Optional[datetime] = None
    rma_vendor_received_at: Optional[datetime] = None
    rma_returned_at: Optional[datetime] = None
    rma_replacement_sn: Optional[str] = None
    rma_remark: Optional[str] = None
    customer_accept_status: Optional[str] = None
    customer_accept_at: Optional[datetime] = None
    customer_accept_by: Optional[str] = None
    customer_accept_remark: Optional[str] = None
    project_name: Optional[str] = None
    delivery_batch: Optional[str] = None
    rack_location: Optional[str] = None
    power_on_at: Optional[datetime] = None
    warranty_start: Optional[datetime] = None
    warranty_end: Optional[datetime] = None
    fault_description: str
    fault_category: Optional[str] = None
    fault_phenomenon_type: Optional[str] = None
    fault_phenomenon: Optional[str] = None
    fault_media: Optional[List[str]] = None
    attachments: Optional[List[dict]] = None
    root_cause_category: Optional[str] = None
    root_cause_type: Optional[str] = None
    root_cause: Optional[str] = None
    solution_steps: Optional[str] = None
    solution_ref_knowledge_id: Optional[int] = None
    repair_result: Optional[str] = None
    follow_up_plan: Optional[str] = None
    work_hours: Optional[float] = None
    used_parts: Optional[List[dict]] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    technician_id: Optional[int] = None
    assignee_id: Optional[int] = None
    reporter_id: Optional[int] = None
    priority: Optional[str] = "MEDIUM"
    location: Optional[str] = None
    status: Optional[str] = "DRAFT"
    tags: Optional[List[str]] = None
    created_by: Optional[int] = None


class WorkOrderUpdate(BaseModel):
    customer_id: Optional[int] = Field(None, gt=0)
    device_id: Optional[int] = None
    order_type: Optional[str] = None
    device_code: Optional[str] = None
    fault_object: Optional[str] = None
    fault_code: Optional[str] = None
    device_error_code: Optional[str] = None
    log_text: Optional[str] = None
    gpu_index: Optional[str] = None
    fault_device_sn: Optional[str] = None
    service_mode: Optional[str] = None
    need_rma: Optional[bool] = None
    is_on_hold: Optional[bool] = None
    hold_reason: Optional[str] = None
    hold_remark: Optional[str] = None
    hold_started_at: Optional[datetime] = None
    hold_total_minutes: Optional[int] = None
    rma_vendor: Optional[str] = None
    rma_no: Optional[str] = None
    rma_status: Optional[str] = None
    rma_shipped_at: Optional[datetime] = None
    rma_vendor_received_at: Optional[datetime] = None
    rma_returned_at: Optional[datetime] = None
    rma_replacement_sn: Optional[str] = None
    rma_remark: Optional[str] = None
    customer_accept_status: Optional[str] = None
    customer_accept_at: Optional[datetime] = None
    customer_accept_by: Optional[str] = None
    customer_accept_remark: Optional[str] = None
    project_name: Optional[str] = None
    delivery_batch: Optional[str] = None
    rack_location: Optional[str] = None
    power_on_at: Optional[datetime] = None
    warranty_start: Optional[datetime] = None
    warranty_end: Optional[datetime] = None
    fault_description: Optional[str] = None
    fault_category: Optional[str] = None
    fault_phenomenon_type: Optional[str] = None
    fault_phenomenon: Optional[str] = None
    fault_media: Optional[List[str]] = None
    attachments: Optional[List[dict]] = None
    root_cause_category: Optional[str] = None
    root_cause_type: Optional[str] = None
    root_cause: Optional[str] = None
    solution_steps: Optional[str] = None
    solution_ref_knowledge_id: Optional[int] = None
    repair_result: Optional[str] = None
    follow_up_plan: Optional[str] = None
    work_hours: Optional[float] = None
    used_parts: Optional[List[dict]] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    technician_id: Optional[int] = None
    assignee_id: Optional[int] = None
    priority: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    tags: Optional[List[str]] = None


class WorkOrderResponse(BaseModel):
    id: int
    work_order_no: str
    device_id: Optional[int]
    device_code: Optional[str] = None
    fault_object: Optional[str] = None
    device_type: Optional[str] = None
    device_name: Optional[str] = None
    fault_code: Optional[str]
    device_error_code: Optional[str] = None
    gpu_index: Optional[str] = None
    fault_device_sn: Optional[str] = None
    service_mode: Optional[str] = None
    need_rma: Optional[bool] = None
    is_on_hold: Optional[bool] = None
    hold_reason: Optional[str] = None
    hold_remark: Optional[str] = None
    hold_started_at: Optional[datetime] = None
    hold_total_minutes: Optional[int] = None
    rma_vendor: Optional[str] = None
    rma_no: Optional[str] = None
    rma_status: Optional[str] = None
    rma_shipped_at: Optional[datetime] = None
    rma_vendor_received_at: Optional[datetime] = None
    rma_returned_at: Optional[datetime] = None
    rma_replacement_sn: Optional[str] = None
    rma_remark: Optional[str] = None
    customer_accept_status: Optional[str] = None
    customer_accept_at: Optional[datetime] = None
    customer_accept_by: Optional[str] = None
    customer_accept_remark: Optional[str] = None
    project_name: Optional[str] = None
    delivery_batch: Optional[str] = None
    rack_location: Optional[str] = None
    power_on_at: Optional[datetime] = None
    warranty_start: Optional[datetime] = None
    warranty_end: Optional[datetime] = None
    fault_description: str
    fault_category: Optional[str] = None
    fault_phenomenon_type: Optional[str] = None
    fault_phenomenon: Optional[str]
    fault_media: Optional[Any] = None
    attachments: Optional[Any] = None
    root_cause_category: Optional[str] = None
    root_cause_type: Optional[str] = None
    root_cause: Optional[str]
    solution_steps: Optional[str]
    solution_ref_knowledge_id: Optional[int] = None
    repair_result: Optional[str] = None
    follow_up_plan: Optional[str] = None
    work_hours: Optional[float] = None
    used_parts: Optional[Any]
    start_time: Optional[datetime]
    end_time: Optional[datetime]
    technician_id: Optional[int]
    assignee_id: Optional[int] = None
    reporter_id: Optional[int] = None
    priority: Optional[str] = "MEDIUM"
    location: Optional[str] = None
    status: str
    tags: Optional[Any]
    confidence: Optional[float] = None
    analysis_result: Optional[Any] = None
    dispatch_score: Optional[Any] = None
    completion_report: Optional[Any] = None
    created_at: datetime
    updated_at: datetime
    created_by: Optional[int] = None
    created_by_employee_id: Optional[str] = None
    created_by_name: Optional[str] = None
    created_by_department: Optional[str] = None
    reporter_name: Optional[str] = None
    customer_id: Optional[int] = None
    customer_name: Optional[str] = None
    customer_company: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_contact_name: Optional[str] = None
    customer_contact_phone: Optional[str] = None
    customer_site_id: Optional[int] = None
    customer_site_name: Optional[str] = None
    customer_address: Optional[str] = None
    technician_name: Optional[str] = None
    transfer_from_name: Optional[str] = None
    collaborators: Optional[Any] = None
    progress_logs: List["WorkOrderProgressLogResponse"] = []
    # SLA / 回访 / 成本
    response_due_at: Optional[datetime] = None
    resolve_due_at: Optional[datetime] = None
    first_response_at: Optional[datetime] = None
    dispatcher_id: Optional[int] = None
    resolved_at: Optional[datetime] = None
    sla_status: Optional[str] = None
    alert_level: Optional[str] = None  # 由优先级/SLA 推导的 P0~P3
    order_type: Optional[str] = None  # REPAIR/MAINTENANCE/INSPECTION/IMPORT
    status_group: Optional[str] = None  # 对外 6 状态分组
    status_group_label: Optional[str] = None  # 分组中文名（草稿/待派工/处理中…）
    dispatcher_name: Optional[str] = None  # 分配人（派工人）姓名
    dispatched_at: Optional[datetime] = None  # 最近一次派工时间
    satisfaction_score: Optional[int] = None
    satisfaction_comment: Optional[str] = None
    feedback_at: Optional[datetime] = None
    labor_cost: Optional[float] = None
    parts_cost: Optional[float] = None
    total_cost: Optional[float] = None

    model_config = {"from_attributes": True}


class WorkOrderFeedbackIn(BaseModel):
    score: int = Field(..., ge=1, le=5, description="满意度 1-5 分")
    comment: Optional[str] = Field(None, max_length=500)


class WorkOrderTransition(BaseModel):
    to_status: str
    technician_id: Optional[int] = Field(None, description="派工/改派时指定的维修员 ID")
    collaborator_ids: Optional[List[int]] = Field(None, description="协作人（维修员）ID 列表，主责之外")
    service_mode: Optional[str] = Field(None, description="接单时确认的服务方式 REMOTE/SITE/RMA")
    to_pool: Optional[bool] = Field(None, description="技术员自建单提交时选择放入工单池")
    source: Optional[str] = "WEB"
    remark: Optional[str] = None
    location: Optional[str] = None
    attachments: Optional[Any] = None


class WorkOrderDispatchCreate(BaseModel):
    device_id: Optional[int] = None
    device_code: Optional[str] = None
    fault_code: Optional[str] = None
    fault_description: str
    fault_media: Optional[List[str]] = None
    priority: Optional[str] = "MEDIUM"
    location: Optional[str] = None
    technician_id: int
    collaborator_ids: Optional[List[int]] = Field(None, description="协作人 ID 列表")
    tags: Optional[List[str]] = None
    fault_category: Optional[str] = None
    fault_phenomenon_type: Optional[str] = None
    fault_phenomenon: Optional[str] = None


class WorkOrderProgressLogResponse(BaseModel):
    id: int
    work_order_id: int
    from_status: Optional[str] = None
    to_status: str
    operator_id: Optional[int] = None
    operator_name: Optional[str] = None
    source: str
    remark: Optional[str] = None
    location: Optional[str] = None
    attachments: Optional[Any] = None
    created_at: datetime

    model_config = {"from_attributes": True}


# ==================== 工单分析与审核 ====================
class TicketAnalysisResponse(BaseModel):
    """工单 AI 分析响应"""
    work_order_id: int
    # 标准化字段
    standardized_fault_code: Optional[str] = None
    standardized_fault_phenomenon: Optional[str] = None
    standardized_root_cause: Optional[str] = None
    standardized_solution_steps: Optional[str] = None
    # 分类字段
    device_type: Optional[str] = None
    fault_category: Optional[str] = None
    tags: List[str] = []
    severity: Optional[str] = None
    # 校验
    completeness_score: float = 0.0
    missing_fields: List[str] = []
    validation_notes: str = ""
    # 综合
    confidence: float = 0.0
    raw_reasoning: str = ""
    suggested_actions: List[str] = []
    # 库存关联
    inventory: Optional[dict] = None


class WorkOrderReviewRequest(BaseModel):
    """工单审核请求"""
    action: str = Field(..., pattern="^(approve|reject)$")
    comment: Optional[str] = None


class WorkOrderReviewResponse(BaseModel):
    """工单审核响应"""
    work_order_id: int
    new_status: str
    action: str
    comment: Optional[str] = None


# ==================== 知识条目 ====================
class KnowledgeCreate(BaseModel):
    title: str = Field(..., max_length=300)
    content: str
    device_type: Optional[str] = None
    fault_code: Optional[str] = None
    fault_tags: Optional[List[str]] = None
    source_type: Optional[str] = None
    source_id: Optional[int] = None
    status: Optional[str] = "DRAFT"


class KnowledgeUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    device_type: Optional[str] = None
    fault_code: Optional[str] = None
    fault_tags: Optional[List[str]] = None
    status: Optional[str] = None


class KnowledgeResponse(BaseModel):
    id: int
    title: str
    content: str
    device_type: Optional[str]
    fault_code: Optional[str]
    fault_tags: Optional[Any]
    source_type: Optional[str]
    source_id: Optional[int]
    status: str
    version: int
    milvus_id: Optional[str]
    review_comment: Optional[str] = None
    extraction_meta: Optional[Any] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ==================== 知识提取与审核 ====================
class KnowledgeExtractRequest(BaseModel):
    """从工单提取知识条目请求"""
    work_order_id: int


class KnowledgeDedupResult(BaseModel):
    """去重检测结果"""
    has_duplicate: bool = False
    similarity_score: float = 0.0
    matched_items: List[dict] = []


class KnowledgeExtractResponse(BaseModel):
    """知识提取响应"""
    extracted: dict  # 提取的知识内容
    dedup: KnowledgeDedupResult  # 去重检测结果
    knowledge_id: Optional[int] = None  # 如果自动创建了知识条目
    auto_created: bool = False  # 是否自动创建（无重复时）


class KnowledgeReviewRequest(BaseModel):
    """知识审核请求"""
    action: str = Field(..., pattern="^(submit|publish|reject|deprecate)$")
    comment: Optional[str] = None


class KnowledgeReviewResponse(BaseModel):
    """知识审核响应"""
    knowledge_id: int
    new_status: str
    action: str
    comment: Optional[str] = None


# ==================== 备件 ====================
class SparePartCreate(BaseModel):
    part_code: str = Field(..., max_length=50)
    part_name: str = Field(..., max_length=200)
    specification: Optional[str] = None
    unit: Optional[str] = "个"
    stock_quantity: Optional[int] = 0
    safety_stock: Optional[int] = 0
    unit_price: Optional[float] = 0.0
    device_type: Optional[str] = None
    location: Optional[str] = None
    supplier: Optional[str] = None
    serial_no: Optional[str] = None
    attachments: Optional[List[str]] = None
    warehouse_id: Optional[int] = None
    need_sn: Optional[bool] = False


class SparePartUpdate(BaseModel):
    """备件资料维护：不含库存数量（库存只能通过入库/出库/盘点流水改变）"""
    part_name: Optional[str] = None
    specification: Optional[str] = None
    unit: Optional[str] = None
    safety_stock: Optional[int] = None
    unit_price: Optional[float] = None
    device_type: Optional[str] = None
    location: Optional[str] = None
    supplier: Optional[str] = None
    serial_no: Optional[str] = None
    attachments: Optional[List[str]] = None
    warehouse_id: Optional[int] = None
    need_sn: Optional[bool] = False


class SparePartResponse(BaseModel):
    id: int
    part_code: str
    part_name: str
    specification: Optional[str]
    unit: Optional[str]
    stock_quantity: int
    safety_stock: int
    unit_price: float
    device_type: Optional[str]
    location: Optional[str]
    supplier: Optional[str]
    warehouse_id: Optional[int] = None
    serial_no: Optional[str] = None
    attachments: Optional[Any] = None
    need_sn: Optional[bool] = False
    reserved_quantity: Optional[int] = 0
    available_quantity: Optional[float] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ==================== 用户 ====================
class UserCreate(BaseModel):
    username: str = Field(..., max_length=50)
    employee_id: Optional[str] = Field(None, max_length=50)
    password: str = Field(..., min_length=6, max_length=100)
    real_name: str = Field(..., max_length=100)
    email: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = "TECHNICIAN"
    is_active: Optional[bool] = True


class UserUpdate(BaseModel):
    employee_id: Optional[str] = None
    real_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    department: Optional[str] = None
    title: Optional[str] = None
    password: Optional[str] = Field(None, min_length=6, max_length=100, description="传值则重置密码")


class UserResponse(BaseModel):
    id: int
    username: str
    employee_id: Optional[str] = None
    real_name: str
    email: Optional[str]
    phone: Optional[str]
    role: str
    is_active: bool
    department: Optional[str] = None
    title: Optional[str] = None
    current_workload_count: Optional[int] = 0
    last_login_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ==================== 分类树 ====================
class CategoryCreate(BaseModel):
    name: str = Field(..., max_length=100)
    code: str = Field(..., max_length=50)
    parent_id: Optional[int] = None
    category_type: str = Field(..., max_length=30)
    sort_order: Optional[int] = 0
    description: Optional[str] = None


class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    parent_id: Optional[int] = None
    sort_order: Optional[int] = None
    description: Optional[str] = None


class CategoryResponse(BaseModel):
    id: int
    name: str
    code: str
    parent_id: Optional[int]
    category_type: str
    sort_order: int
    description: Optional[str]
    children: List["CategoryResponse"] = []
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ==================== 排班/请假 ====================
class DutyScheduleCreate(BaseModel):
    date: date
    shift: Optional[str] = "ALL_DAY"
    user_id: int
    schedule_type: Optional[str] = "MANUAL"
    note: Optional[str] = None
    leave_type: Optional[str] = None
    leave_status: Optional[str] = 'APPROVED'


class DutyScheduleResponse(BaseModel):
    id: int
    date: date
    shift: str
    user_id: int
    schedule_type: str
    note: Optional[str]
    leave_type: Optional[str]
    leave_status: str
    source_leave_request_id: Optional[int] = None
    source_substitute_for_id: Optional[int] = None
    created_at: datetime

    model_config = {"from_attributes": True}


# =============================================================
# 请假申请单 (Phase 2.1)
# =============================================================
class LeaveRequestDetailCreate(BaseModel):
    """单日单班次请假单元，由后端按区间拆单落库；外部可直接传明细或传 from_date+to_date 由后端拆"""
    leave_date: date
    leave_shift: str = "ALL_DAY"


class LeaveRequestSubmit(BaseModel):
    """维修师傅提交请假申请（钉钉卡片回调或网页端表单）"""
    requester_id: Optional[int] = None  # 如不传，取 current_user.id
    leave_type: str = "ANNUAL"
    leave_reason: Optional[str] = None
    # 方式一：按日期区间 + 统一班次（常用）
    date_from: Optional[date] = None
    date_to: Optional[date] = None
    shift_of_range: Optional[str] = "ALL_DAY"
    # 方式二：显式传拆单明细（跨多天、班次不一的复杂情况）
    details: Optional[List[LeaveRequestDetailCreate]] = None
    # 幂等/关联ID
    correlation_id: str  # 调用方必须传（钉钉 outTrackId / 前端 UUID）
    # 备注
    note: Optional[str] = None


class LeaveRequestApprove(BaseModel):
    """主管批准"""
    substitute_user_id: Optional[int] = None   # 人数不足时强制指定顶岗人
    approver_comment: Optional[str] = None


class LeaveRequestReject(BaseModel):
    """主管拒绝"""
    approver_comment: str = Field(..., min_length=2, max_length=500, description="拒绝理由（必填）")


class LeaveRequestQuery(BaseModel):
    """列表查询过滤条件"""
    status: Optional[str] = None        # PENDING / APPROVED / REJECTED / CANCELLED
    requester_id: Optional[int] = None
    approver_id: Optional[int] = None
    date_from: Optional[date] = None    # 与请假明细日期交叠过滤
    date_to: Optional[date] = None
    leave_type: Optional[str] = None


class LeaveRequestDetailResponse(BaseModel):
    id: int
    leave_request_id: int
    leave_date: date
    leave_shift: str

    model_config = {"from_attributes": True}


class LeaveRequestResponse(BaseModel):
    id: int
    requester_id: int
    requester_name: str
    leave_type: str
    leave_reason: Optional[str]
    status: str
    approver_id: Optional[int] = None
    approver_name: Optional[str] = None
    approver_comment: Optional[str] = None
    substitute_user_id: Optional[int] = None
    substitute_name: Optional[str] = None
    correlation_id: Optional[str] = None
    submitted_at: Optional[datetime] = None
    handled_at: Optional[datetime] = None
    details: List[LeaveRequestDetailResponse] = []
    created_at: datetime
    updated_at: datetime
    # 辅助计算属性
    on_duty_after: Optional[dict] = None  # {date: remaining_count} 审批通过后每天剩余值班人数
    pending_work_orders: Optional[List[dict]] = None  # 审批时返回未完成工单冲突警告

    model_config = {"from_attributes": True}


# ==================== 通用 ====================
class PaginatedResponse(BaseModel, Generic[T]):
    total: int
    items: List[T]
    page: int = 1
    page_size: int = 10
