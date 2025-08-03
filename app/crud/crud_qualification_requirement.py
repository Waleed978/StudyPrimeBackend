from sqlalchemy.orm import Session
from app.db.models.qualification_requirement import QualificationRequirement
from app.schemas.qualification_requirement import QualificationRequirementCreate
from typing import List, Optional

def get(db: Session, req_id: int) -> Optional[QualificationRequirement]:
    return db.query(QualificationRequirement).filter(QualificationRequirement.id == req_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[QualificationRequirement]:
    return db.query(QualificationRequirement).offset(skip).limit(limit).all()

def create(db: Session, req_in: QualificationRequirementCreate) -> QualificationRequirement:
    db_obj = QualificationRequirement(**req_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, req_id: int, req_in: dict) -> Optional[QualificationRequirement]:
    obj = get(db, req_id)
    if not obj:
        return None
    for field, value in req_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, req_id: int) -> bool:
    obj = get(db, req_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 