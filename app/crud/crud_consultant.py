from sqlalchemy.orm import Session
from app.db.models.consultant import Consultant
from app.schemas.consultant import ConsultantCreate
from typing import List, Optional

def get(db: Session, consultant_id: int) -> Optional[Consultant]:
    return db.query(Consultant).filter(Consultant.id == consultant_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Consultant]:
    return db.query(Consultant).offset(skip).limit(limit).all()

def create(db: Session, consultant_in: ConsultantCreate) -> Consultant:
    db_obj = Consultant(**consultant_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, consultant_id: int, consultant_in: dict) -> Optional[Consultant]:
    obj = get(db, consultant_id)
    if not obj:
        return None
    for field, value in consultant_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, consultant_id: int) -> bool:
    obj = get(db, consultant_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True

def get_multi_with_user_info(db: Session, skip: int = 0, limit: int = 100) -> List[Consultant]:
    return db.query(Consultant).join(Consultant.user).offset(skip).limit(limit).all() 