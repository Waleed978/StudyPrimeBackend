from sqlalchemy.orm import Session
from app.db.models.course import Course
from app.schemas.course import CourseCreate
from typing import List, Optional

def get(db: Session, course_id: int) -> Optional[Course]:
    return db.query(Course).filter(Course.id == course_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Course]:
    return db.query(Course).offset(skip).limit(limit).all()

def create(db: Session, course_in: CourseCreate) -> Course:
    db_obj = Course(**course_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, course_id: int, course_in: dict) -> Optional[Course]:
    obj = get(db, course_id)
    if not obj:
        return None
    for field, value in course_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, course_id: int) -> bool:
    obj = get(db, course_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 