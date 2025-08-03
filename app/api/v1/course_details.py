from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.course_details import CourseDetailsRequest, CourseDetailsResponse
from app.crud import crud_course_details
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=List[CourseDetailsResponse])
def get_course_details(course_request: CourseDetailsRequest, db: Session = Depends(get_db)):
    """
    Get detailed course information for multiple course-intake combinations
    """
    return crud_course_details.get_course_details(db, course_request.course_intake_combinations) 