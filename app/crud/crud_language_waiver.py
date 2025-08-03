from sqlalchemy.orm import Session
from app.db.models.language_waiver import LanguageWaiver
from app.schemas.language_waiver import LanguageWaiverCreate
from typing import List, Optional

def get(db: Session, waiver_id: int) -> Optional[LanguageWaiver]:
    return db.query(LanguageWaiver).filter(LanguageWaiver.id == waiver_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[LanguageWaiver]:
    return db.query(LanguageWaiver).offset(skip).limit(limit).all()

def create(db: Session, waiver_in: LanguageWaiverCreate) -> LanguageWaiver:
    db_obj = LanguageWaiver(**waiver_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, waiver_id: int, waiver_in: dict) -> Optional[LanguageWaiver]:
    obj = get(db, waiver_id)
    if not obj:
        return None
    for field, value in waiver_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, waiver_id: int) -> bool:
    obj = get(db, waiver_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 