from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.university import UniversityCreate, UniversityRead
from app.crud import crud_university

router = APIRouter()

def get_db():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UniversityRead)
def create_university(university_in: UniversityCreate, db: Session = Depends(get_db)):
    return crud_university.create(db, university_in)

@router.get("/", response_model=list[UniversityRead])
def list_universities(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_university.get_multi(db, skip=skip, limit=limit)

@router.get("/{university_id}", response_model=UniversityRead)
def get_university(university_id: int, db: Session = Depends(get_db)):
    university = crud_university.get(db, university_id)
    if not university:
        raise HTTPException(status_code=404, detail="University not found")
    return university

@router.put("/{university_id}", response_model=UniversityRead)
def update_university(university_id: int, university_in: UniversityCreate, db: Session = Depends(get_db)):
    university = crud_university.update(db, university_id, university_in.dict())
    if not university:
        raise HTTPException(status_code=404, detail="University not found")
    return university

@router.delete("/{university_id}")
def delete_university(university_id: int, db: Session = Depends(get_db)):
    success = crud_university.delete(db, university_id)
    if not success:
        raise HTTPException(status_code=404, detail="University not found")
    return {"message": "University deleted successfully"} 