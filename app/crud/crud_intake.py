from sqlalchemy.orm import Session
from app.db.models.intake import Intake
from app.schemas.intake import IntakeCreate
from typing import List, Optional

def get(db: Session, intake_id: int) -> Optional[Intake]:
    return db.query(Intake).filter(Intake.id == intake_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Intake]:
    return db.query(Intake).offset(skip).limit(limit).all()

def create(db: Session, intake_in: IntakeCreate) -> Intake:
    db_obj = Intake(**intake_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, intake_id: int, intake_in: dict) -> Optional[Intake]:
    obj = get(db, intake_id)
    if not obj:
        return None
    for field, value in intake_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, intake_id: int) -> bool:
    obj = get(db, intake_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 