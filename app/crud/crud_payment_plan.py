from sqlalchemy.orm import Session
from app.db.models.payment_plan import PaymentPlan
from app.schemas.payment_plan import PaymentPlanCreate
from typing import List, Optional

def get(db: Session, plan_id: int) -> Optional[PaymentPlan]:
    return db.query(PaymentPlan).filter(PaymentPlan.id == plan_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[PaymentPlan]:
    return db.query(PaymentPlan).offset(skip).limit(limit).all()

def create(db: Session, plan_in: PaymentPlanCreate) -> PaymentPlan:
    db_obj = PaymentPlan(**plan_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, plan_id: int, plan_in: dict) -> Optional[PaymentPlan]:
    obj = get(db, plan_id)
    if not obj:
        return None
    for field, value in plan_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, plan_id: int) -> bool:
    obj = get(db, plan_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 