from sqlalchemy.orm import Session
from app.db.models.background_check import BackgroundCheck
from app.schemas.background_check import BackgroundCheckCreate
from typing import List, Optional

def get(db: Session, check_id: int) -> Optional[BackgroundCheck]:
    return db.query(BackgroundCheck).filter(BackgroundCheck.id == check_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[BackgroundCheck]:
    return db.query(BackgroundCheck).offset(skip).limit(limit).all()

def create(db: Session, check_in: BackgroundCheckCreate) -> BackgroundCheck:
    db_obj = BackgroundCheck(**check_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, check_id: int, check_in: dict) -> Optional[BackgroundCheck]:
    obj = get(db, check_id)
    if not obj:
        return None
    for field, value in check_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, check_id: int) -> bool:
    obj = get(db, check_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 