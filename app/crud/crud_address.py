from sqlalchemy.orm import Session
from app.db.models.address import Address
from app.schemas.address import AddressCreate
from typing import List, Optional

def get(db: Session, address_id: int) -> Optional[Address]:
    return db.query(Address).filter(Address.id == address_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Address]:
    return db.query(Address).offset(skip).limit(limit).all()

def create(db: Session, address_in: AddressCreate) -> Address:
    db_obj = Address(**address_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, address_id: int, address_in: dict) -> Optional[Address]:
    obj = get(db, address_id)
    if not obj:
        return None
    for field, value in address_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, address_id: int) -> bool:
    obj = get(db, address_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 