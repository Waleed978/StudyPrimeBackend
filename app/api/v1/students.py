from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.student import StudentCreate, StudentRead
from typing import List
from app.crud import crud_student

router = APIRouter()

def get_db():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=StudentRead)
def create_student(student_in: StudentCreate, db: Session = Depends(get_db)):
    return crud_student.create(db, student_in)

@router.get("/", response_model=list[StudentRead])
def list_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_student.get_multi(db, skip=skip, limit=limit)

@router.post("/by-ids", response_model=list[StudentRead])
def get_students_by_ids(student_ids: List[int], db: Session = Depends(get_db)):
    """
    Get multiple students by their IDs.
    Accepts a list of student IDs and returns the corresponding student data.
    """
    students = crud_student.get_by_ids(db, student_ids)
    return students

@router.get("/{student_id}", response_model=StudentRead)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = crud_student.get(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.put("/{student_id}", response_model=StudentRead)
def update_student(student_id: int, student_in: StudentCreate, db: Session = Depends(get_db)):
    student = crud_student.update(db, student_id, student_in.dict())
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    success = crud_student.delete(db, student_id)
    if not success:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"} 