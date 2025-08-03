from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.course_search_log import CourseSearchLogCreate, CourseSearchLogRead, CourseSearchLogResponse
from app.crud import crud_course_search_log
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CourseSearchLogResponse)
def create_course_search_log(log_in: CourseSearchLogCreate, db: Session = Depends(get_db)):
    result = crud_course_search_log.create(db, log_in)
    
    if not result["success"]:
        raise HTTPException(
            status_code=409, 
            detail=result["message"]
        )
    
    return result

@router.get("/", response_model=List[CourseSearchLogRead])
def list_course_search_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_course_search_log.get_multi(db, skip=skip, limit=limit)

@router.get("/student/{student_id}", response_model=List[CourseSearchLogRead])
def get_course_search_logs_by_student(student_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logs = crud_course_search_log.get_by_student_id(db, student_id, skip=skip, limit=limit)
    if not logs:
        return []
    return logs

@router.get("/{log_id}", response_model=CourseSearchLogRead)
def get_course_search_log(log_id: int, db: Session = Depends(get_db)):
    log = crud_course_search_log.get(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Course search log not found")
    return log

@router.put("/{log_id}", response_model=CourseSearchLogRead)
def update_course_search_log(log_id: int, log_in: CourseSearchLogCreate, db: Session = Depends(get_db)):
    log = crud_course_search_log.update(db, log_id, log_in.dict())
    if not log:
        raise HTTPException(status_code=404, detail="Course search log not found")
    return log

@router.delete("/{log_id}", response_model=dict)
def delete_course_search_log(log_id: int, db: Session = Depends(get_db)):
    success = crud_course_search_log.delete(db, log_id)
    if not success:
        raise HTTPException(status_code=404, detail="Course search log not found")
    return {"ok": True} 