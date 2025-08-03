from sqlalchemy.orm import Session
from app.db.models.assessment_mode import AssessmentMode
from app.schemas.assessment_mode import AssessmentModeCreate
from typing import List, Optional

def get(db: Session, mode_id: int) -> Optional[AssessmentMode]:
    return db.query(AssessmentMode).filter(AssessmentMode.id == mode_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[AssessmentMode]:
    return db.query(AssessmentMode).offset(skip).limit(limit).all()

def create(db: Session, mode_in: AssessmentModeCreate) -> AssessmentMode:
    db_obj = AssessmentMode(**mode_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, mode_id: int, mode_in: dict) -> Optional[AssessmentMode]:
    obj = get(db, mode_id)
    if not obj:
        return None
    for field, value in mode_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, mode_id: int) -> bool:
    obj = get(db, mode_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 