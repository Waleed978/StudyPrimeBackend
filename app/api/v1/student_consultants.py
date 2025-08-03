from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.student_consultant import StudentConsultantCreate, StudentConsultantRead
from app.crud import crud_student_consultant

router = APIRouter()

def get_db():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=StudentConsultantRead)
def create_student_consultant(student_consultant_in: StudentConsultantCreate, db: Session = Depends(get_db)):
    return crud_student_consultant.create(db, student_consultant_in)

@router.get("/", response_model=list[StudentConsultantRead])
def list_student_consultants(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_student_consultant.get_multi(db, skip=skip, limit=limit)

@router.get("/{student_consultant_id}", response_model=StudentConsultantRead)
def get_student_consultant(student_consultant_id: int, db: Session = Depends(get_db)):
    student_consultant = crud_student_consultant.get(db, student_consultant_id)
    if not student_consultant:
        raise HTTPException(status_code=404, detail="Student consultant mapping not found")
    return student_consultant

@router.get("/student/{student_id}", response_model=list[StudentConsultantRead])
def get_consultants_by_student(student_id: int, db: Session = Depends(get_db)):
    return crud_student_consultant.get_by_student_id(db, student_id)

@router.get("/consultant/{consultant_user_id}", response_model=list[StudentConsultantRead])
def get_students_by_consultant(consultant_user_id: int, db: Session = Depends(get_db)):
    return crud_student_consultant.get_by_consultant_id(db, consultant_user_id)

@router.put("/{student_consultant_id}", response_model=StudentConsultantRead)
def update_student_consultant(student_consultant_id: int, student_consultant_in: StudentConsultantCreate, db: Session = Depends(get_db)):
    student_consultant = crud_student_consultant.update(db, student_consultant_id, student_consultant_in.dict())
    if not student_consultant:
        raise HTTPException(status_code=404, detail="Student consultant mapping not found")
    return student_consultant

@router.delete("/{student_consultant_id}")
def delete_student_consultant(student_consultant_id: int, db: Session = Depends(get_db)):
    success = crud_student_consultant.delete(db, student_consultant_id)
    if not success:
        raise HTTPException(status_code=404, detail="Student consultant mapping not found")
    return {"message": "Student consultant mapping deleted successfully"} 