from sqlalchemy.orm import Session
from app.db.models.deposit import Deposit
from app.schemas.deposit import DepositCreate
from typing import List, Optional

def get(db: Session, deposit_id: int) -> Optional[Deposit]:
    return db.query(Deposit).filter(Deposit.id == deposit_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Deposit]:
    return db.query(Deposit).offset(skip).limit(limit).all()

def create(db: Session, deposit_in: DepositCreate) -> Deposit:
    db_obj = Deposit(**deposit_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, deposit_id: int, deposit_in: dict) -> Optional[Deposit]:
    obj = get(db, deposit_id)
    if not obj:
        return None
    for field, value in deposit_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, deposit_id: int) -> bool:
    obj = get(db, deposit_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 