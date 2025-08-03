from sqlalchemy.orm import Session
from app.db.models.academic_record import AcademicRecord
from app.schemas.academic_record import AcademicRecordCreate
from typing import List, Optional

def get(db: Session, record_id: int) -> Optional[AcademicRecord]:
    return db.query(AcademicRecord).filter(AcademicRecord.id == record_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[AcademicRecord]:
    return db.query(AcademicRecord).offset(skip).limit(limit).all()

def create(db: Session, record_in: AcademicRecordCreate) -> AcademicRecord:
    db_obj = AcademicRecord(**record_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, record_id: int, record_in: dict) -> Optional[AcademicRecord]:
    obj = get(db, record_id)
    if not obj:
        return None
    for field, value in record_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, record_id: int) -> bool:
    obj = get(db, record_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 