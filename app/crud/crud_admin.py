from sqlalchemy.orm import Session
from app.db.models.admin import Admin
from app.schemas.admin import AdminCreate
from typing import List, Optional

def get(db: Session, admin_id: int) -> Optional[Admin]:
    return db.query(Admin).filter(Admin.id == admin_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Admin]:
    return db.query(Admin).offset(skip).limit(limit).all()

def create(db: Session, admin_in: AdminCreate) -> Admin:
    db_obj = Admin(**admin_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, admin_id: int, admin_in: dict) -> Optional[Admin]:
    obj = get(db, admin_id)
    if not obj:
        return None
    for field, value in admin_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, admin_id: int) -> bool:
    obj = get(db, admin_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 