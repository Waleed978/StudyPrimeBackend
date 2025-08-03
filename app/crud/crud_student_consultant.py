from sqlalchemy.orm import Session
from app.db.models.student_consultant import StudentConsultant
from app.schemas.student_consultant import StudentConsultantCreate
from typing import List, Optional

def get(db: Session, student_consultant_id: int) -> Optional[StudentConsultant]:
    return db.query(StudentConsultant).filter(StudentConsultant.id == student_consultant_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[StudentConsultant]:
    return db.query(StudentConsultant).offset(skip).limit(limit).all()

def get_by_student_id(db: Session, student_id: int) -> List[StudentConsultant]:
    return db.query(StudentConsultant).filter(StudentConsultant.student_id == student_id).all()

def get_by_consultant_id(db: Session, consultant_user_id: int) -> List[StudentConsultant]:
    return db.query(StudentConsultant).filter(StudentConsultant.consultant_user_id == consultant_user_id).all()

def create(db: Session, student_consultant_in: StudentConsultantCreate) -> StudentConsultant:
    db_student_consultant = StudentConsultant(**student_consultant_in.dict())
    db.add(db_student_consultant)
    db.commit()
    db.refresh(db_student_consultant)
    return db_student_consultant

def update(db: Session, student_consultant_id: int, student_consultant_in: dict) -> Optional[StudentConsultant]:
    student_consultant = get(db, student_consultant_id)
    if not student_consultant:
        return None
    for field, value in student_consultant_in.items():
        setattr(student_consultant, field, value)
    db.commit()
    db.refresh(student_consultant)
    return student_consultant

def delete(db: Session, student_consultant_id: int) -> bool:
    student_consultant = get(db, student_consultant_id)
    if not student_consultant:
        return False
    db.delete(student_consultant)
    db.commit()
    return True 