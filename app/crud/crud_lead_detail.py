from sqlalchemy.orm import Session
from app.db.models.lead_detail import LeadDetail
from app.schemas.lead_detail import LeadDetailCreate
from typing import List, Optional

def get(db: Session, lead_id: int) -> Optional[LeadDetail]:
    return db.query(LeadDetail).filter(LeadDetail.id == lead_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[LeadDetail]:
    return db.query(LeadDetail).offset(skip).limit(limit).all()

def create(db: Session, lead_in: LeadDetailCreate) -> LeadDetail:
    db_obj = LeadDetail(**lead_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, lead_id: int, lead_in: dict) -> Optional[LeadDetail]:
    obj = get(db, lead_id)
    if not obj:
        return None
    for field, value in lead_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, lead_id: int) -> bool:
    obj = get(db, lead_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 