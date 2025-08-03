from sqlalchemy.orm import Session
from app.db.models.student_preference import StudentPreference
from app.schemas.student_preference import StudentPreferenceCreate
from typing import List, Optional

def get(db: Session, pref_id: int) -> Optional[StudentPreference]:
    return db.query(StudentPreference).filter(StudentPreference.id == pref_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[StudentPreference]:
    return db.query(StudentPreference).offset(skip).limit(limit).all()

def create(db: Session, pref_in: StudentPreferenceCreate) -> StudentPreference:
    db_obj = StudentPreference(**pref_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, pref_id: int, pref_in: dict) -> Optional[StudentPreference]:
    obj = get(db, pref_id)
    if not obj:
        return None
    for field, value in pref_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, pref_id: int) -> bool:
    obj = get(db, pref_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 