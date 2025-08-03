from sqlalchemy.orm import Session
from app.db.models.emergency_contact import EmergencyContact
from app.schemas.emergency_contact import EmergencyContactCreate
from typing import List, Optional

def get(db: Session, contact_id: int) -> Optional[EmergencyContact]:
    return db.query(EmergencyContact).filter(EmergencyContact.id == contact_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[EmergencyContact]:
    return db.query(EmergencyContact).offset(skip).limit(limit).all()

def create(db: Session, contact_in: EmergencyContactCreate) -> EmergencyContact:
    db_obj = EmergencyContact(**contact_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, contact_id: int, contact_in: dict) -> Optional[EmergencyContact]:
    obj = get(db, contact_id)
    if not obj:
        return None
    for field, value in contact_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, contact_id: int) -> bool:
    obj = get(db, contact_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 