from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.student_preference import StudentPreferenceCreate, StudentPreferenceRead
from app.crud import crud_student_preference
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=StudentPreferenceRead)
def create_student_preference(pref_in: StudentPreferenceCreate, db: Session = Depends(get_db)):
    return crud_student_preference.create(db, pref_in)

@router.get("/", response_model=List[StudentPreferenceRead])
def list_student_preferences(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_student_preference.get_multi(db, skip=skip, limit=limit)

@router.get("/{pref_id}", response_model=StudentPreferenceRead)
def get_student_preference(pref_id: int, db: Session = Depends(get_db)):
    pref = crud_student_preference.get(db, pref_id)
    if not pref:
        raise HTTPException(status_code=404, detail="Student preference not found")
    return pref

@router.put("/{pref_id}", response_model=StudentPreferenceRead)
def update_student_preference(pref_id: int, pref_in: StudentPreferenceCreate, db: Session = Depends(get_db)):
    pref = crud_student_preference.update(db, pref_id, pref_in.dict())
    if not pref:
        raise HTTPException(status_code=404, detail="Student preference not found")
    return pref

@router.delete("/{pref_id}", response_model=dict)
def delete_student_preference(pref_id: int, db: Session = Depends(get_db)):
    success = crud_student_preference.delete(db, pref_id)
    if not success:
        raise HTTPException(status_code=404, detail="Student preference not found")
    return {"ok": True} 