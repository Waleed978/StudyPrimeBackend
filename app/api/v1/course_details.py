from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.course_details import CourseDetailsRequest, CourseDetailsResponse
from app.crud import crud_course_details
from typing import List, Dict, Any

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Dict[str, Any])
def get_course_details(course_request: CourseDetailsRequest, db: Session = Depends(get_db)):
    """
    Get detailed course information for multiple course-intake combinations
    
    This endpoint returns the same detailed information as the course search API,
    including payment plans, accepted tests, scholarships, qualification requirements,
    and language waiver details.
    """
    course_details = crud_course_details.get_course_details(db, course_request.course_intake_combinations)
    
    return {
        "courses": course_details,
        "total_count": len(course_details)
    } 