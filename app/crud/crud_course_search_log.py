from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db.models.course_search_log import CourseSearchLog
from app.schemas.course_search_log import CourseSearchLogCreate
from typing import List, Optional, Dict, Any

def get(db: Session, log_id: int) -> Optional[CourseSearchLog]:
    return db.query(CourseSearchLog).filter(CourseSearchLog.id == log_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[CourseSearchLog]:
    return db.query(CourseSearchLog).offset(skip).limit(limit).all()

def get_by_student_id(db: Session, student_id: int, skip: int = 0, limit: int = 100) -> List[CourseSearchLog]:
    return db.query(CourseSearchLog).filter(CourseSearchLog.student_id == student_id).offset(skip).limit(limit).all()

def check_existing_combination(db: Session, student_id: int, course_id: int, intake_id: int) -> Optional[CourseSearchLog]:
    """Check if a student has already added this course-intake combination"""
    return db.query(CourseSearchLog).filter(
        CourseSearchLog.student_id == student_id,
        CourseSearchLog.course_id == course_id,
        CourseSearchLog.intake_id == intake_id
    ).first()

def create(db: Session, log_in: CourseSearchLogCreate) -> Dict[str, Any]:
    # Check if the combination already exists
    existing_log = check_existing_combination(db, log_in.student_id, log_in.course_id, log_in.intake_id)
    
    if existing_log:
        return {
            "success": False,
            "message": "This course is already added for this intake against this student",
            "existing_log": existing_log,
            "log": None,
            "error": None
        }
    
    try:
        db_obj = CourseSearchLog(**log_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return {
            "success": True,
            "message": "Course search log created successfully",
            "log": db_obj,
            "existing_log": None,
            "error": None
        }
    except IntegrityError as e:
        db.rollback()
        # Handle any other integrity errors
        return {
            "success": False,
            "message": "Database integrity error occurred",
            "log": None,
            "existing_log": None,
            "error": str(e)
        }

def update(db: Session, log_id: int, log_in: dict) -> Optional[CourseSearchLog]:
    obj = get(db, log_id)
    if not obj:
        return None
    for field, value in log_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, log_id: int) -> bool:
    obj = get(db, log_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 