from sqlalchemy.orm import Session
from app.db.models.passport_detail import PassportDetail
from app.schemas.passport_detail import PassportDetailCreate
from typing import List, Optional

def get(db: Session, passport_id: int) -> Optional[PassportDetail]:
    return db.query(PassportDetail).filter(PassportDetail.id == passport_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[PassportDetail]:
    return db.query(PassportDetail).offset(skip).limit(limit).all()

def create(db: Session, passport_in: PassportDetailCreate) -> PassportDetail:
    db_obj = PassportDetail(**passport_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, passport_id: int, passport_in: dict) -> Optional[PassportDetail]:
    obj = get(db, passport_id)
    if not obj:
        return None
    for field, value in passport_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, passport_id: int) -> bool:
    obj = get(db, passport_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 