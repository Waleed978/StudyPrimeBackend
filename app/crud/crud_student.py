from sqlalchemy.orm import Session
from app.db.models.student import Student
from app.schemas.student import StudentCreate
from typing import List, Optional

def get(db: Session, student_id: int) -> Optional[Student]:
    return db.query(Student).filter(Student.id == student_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Student]:
    return db.query(Student).offset(skip).limit(limit).all()

def create(db: Session, student_in: StudentCreate) -> Student:
    db_student = Student(**student_in.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def update(db: Session, student_id: int, student_in: dict) -> Optional[Student]:
    student = get(db, student_id)
    if not student:
        return None
    for field, value in student_in.items():
        setattr(student, field, value)
    db.commit()
    db.refresh(student)
    return student

def delete(db: Session, student_id: int) -> bool:
    student = get(db, student_id)
    if not student:
        return False
    db.delete(student)
    db.commit()
    return True

def get_by_ids(db: Session, student_ids: List[int]) -> List[Student]:
    """Get multiple students by their IDs"""
    return db.query(Student).filter(Student.id.in_(student_ids)).all() 