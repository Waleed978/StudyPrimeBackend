from sqlalchemy.orm import Session
from app.db.models.campus import Campus
from app.schemas.campus import CampusCreate
from typing import List, Optional

def get(db: Session, campus_id: int) -> Optional[Campus]:
    return db.query(Campus).filter(Campus.id == campus_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Campus]:
    return db.query(Campus).offset(skip).limit(limit).all()

def create(db: Session, campus_in: CampusCreate) -> Campus:
    db_obj = Campus(**campus_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, campus_id: int, campus_in: dict) -> Optional[Campus]:
    obj = get(db, campus_id)
    if not obj:
        return None
    for field, value in campus_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, campus_id: int) -> bool:
    obj = get(db, campus_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 