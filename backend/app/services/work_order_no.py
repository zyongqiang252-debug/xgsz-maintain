"""工单编号统一生成：xgsz-YYYYMMDD-NNN（每天从 001 开始）。"""
from datetime import date

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models.work_order import WorkOrder


def next_work_order_no(db: Session, day: date | None = None) -> str:
    day = day or date.today()
    prefix = f"xgsz-{day:%Y%m%d}-"
    if db.get_bind().dialect.name == "postgresql":
        # 同一天的编号分配串行到事务结束，避免两次建单读到相同最大值。
        db.execute(text("SELECT pg_advisory_xact_lock(72401, :day)"), {"day": day.toordinal()})
    db.flush()
    numbers = db.query(WorkOrder.work_order_no).filter(WorkOrder.work_order_no.like(f"{prefix}%"))
    suffixes = (number[len(prefix):] for number, in numbers)
    seq = 1 + max((int(v) for v in suffixes if v.isdecimal()), default=0)
    return f"{prefix}{seq:03d}"
