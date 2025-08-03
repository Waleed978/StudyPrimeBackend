from sqlalchemy.orm import Session
from app.db.models.university import University
from app.schemas.university import UniversityCreate
from typing import List, Optional

def get(db: Session, university_id: int) -> Optional[University]:
    return db.query(University).filter(University.id == university_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[University]:
    return db.query(University).offset(skip).limit(limit).all()

def create(db: Session, university_in: UniversityCreate) -> University:
    db_obj = University(**university_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, university_id: int, university_in: dict) -> Optional[University]:
    obj = get(db, university_id)
    if not obj:
        return None
    for field, value in university_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, university_id: int) -> bool:
    obj = get(db, university_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 