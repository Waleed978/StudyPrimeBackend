from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.course import CourseCreate, CourseRead
from app.crud import crud_course

router = APIRouter()

def get_db():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CourseRead)
def create_course(course_in: CourseCreate, db: Session = Depends(get_db)):
    return crud_course.create(db, course_in)

@router.get("/", response_model=list[CourseRead])
def list_courses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_course.get_multi(db, skip=skip, limit=limit)

@router.get("/{course_id}", response_model=CourseRead)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = crud_course.get(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/{course_id}", response_model=CourseRead)
def update_course(course_id: int, course_in: CourseCreate, db: Session = Depends(get_db)):
    course = crud_course.update(db, course_id, course_in.dict())
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    success = crud_course.delete(db, course_id)
    if not success:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course deleted successfully"} 