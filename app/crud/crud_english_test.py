from sqlalchemy.orm import Session
from app.db.models.english_test import EnglishTest
from app.schemas.english_test import EnglishTestCreate
from typing import List, Optional

def get(db: Session, test_id: int) -> Optional[EnglishTest]:
    return db.query(EnglishTest).filter(EnglishTest.id == test_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[EnglishTest]:
    return db.query(EnglishTest).offset(skip).limit(limit).all()

def create(db: Session, test_in: EnglishTestCreate) -> EnglishTest:
    db_obj = EnglishTest(**test_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, test_id: int, test_in: dict) -> Optional[EnglishTest]:
    obj = get(db, test_id)
    if not obj:
        return None
    for field, value in test_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, test_id: int) -> bool:
    obj = get(db, test_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 