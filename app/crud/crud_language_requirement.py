from sqlalchemy.orm import Session
from app.db.models.language_requirement import LanguageRequirement
from app.schemas.language_requirement import LanguageRequirementCreate
from typing import List, Optional

def get(db: Session, req_id: int) -> Optional[LanguageRequirement]:
    return db.query(LanguageRequirement).filter(LanguageRequirement.id == req_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[LanguageRequirement]:
    return db.query(LanguageRequirement).offset(skip).limit(limit).all()

def create(db: Session, req_in: LanguageRequirementCreate) -> LanguageRequirement:
    db_obj = LanguageRequirement(**req_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, req_id: int, req_in: dict) -> Optional[LanguageRequirement]:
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