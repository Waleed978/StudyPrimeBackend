from sqlalchemy.orm import Session
from app.db.models.language_test import LanguageTest
from app.schemas.language_test import LanguageTestCreate
from typing import List, Optional

def get(db: Session, test_id: int) -> Optional[LanguageTest]:
    return db.query(LanguageTest).filter(LanguageTest.id == test_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[LanguageTest]:
    return db.query(LanguageTest).offset(skip).limit(limit).all()

def create(db: Session, test_in: LanguageTestCreate) -> LanguageTest:
    db_obj = LanguageTest(**test_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, test_id: int, test_in: dict) -> Optional[LanguageTest]:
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