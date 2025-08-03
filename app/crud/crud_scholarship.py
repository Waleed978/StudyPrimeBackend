from sqlalchemy.orm import Session
from app.db.models.scholarship import Scholarship
from app.schemas.scholarship import ScholarshipCreate
from typing import List, Optional

def get(db: Session, scholarship_id: int) -> Optional[Scholarship]:
    return db.query(Scholarship).filter(Scholarship.id == scholarship_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Scholarship]:
    return db.query(Scholarship).offset(skip).limit(limit).all()

def create(db: Session, scholarship_in: ScholarshipCreate) -> Scholarship:
    db_obj = Scholarship(**scholarship_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, scholarship_id: int, scholarship_in: dict) -> Optional[Scholarship]:
    obj = get(db, scholarship_id)
    if not obj:
        return None
    for field, value in scholarship_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, scholarship_id: int) -> bool:
    obj = get(db, scholarship_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 