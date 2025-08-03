from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.scholarship import ScholarshipCreate, ScholarshipRead
from app.crud import crud_scholarship
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ScholarshipRead)
def create_scholarship(scholarship_in: ScholarshipCreate, db: Session = Depends(get_db)):
    return crud_scholarship.create(db, scholarship_in)

@router.get("/", response_model=List[ScholarshipRead])
def list_scholarships(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_scholarship.get_multi(db, skip=skip, limit=limit)

@router.get("/{scholarship_id}", response_model=ScholarshipRead)
def get_scholarship(scholarship_id: int, db: Session = Depends(get_db)):
    scholarship = crud_scholarship.get(db, scholarship_id)
    if not scholarship:
        raise HTTPException(status_code=404, detail="Scholarship not found")
    return scholarship

@router.put("/{scholarship_id}", response_model=ScholarshipRead)
def update_scholarship(scholarship_id: int, scholarship_in: ScholarshipCreate, db: Session = Depends(get_db)):
    scholarship = crud_scholarship.update(db, scholarship_id, scholarship_in.dict())
    if not scholarship:
        raise HTTPException(status_code=404, detail="Scholarship not found")
    return scholarship

@router.delete("/{scholarship_id}", response_model=dict)
def delete_scholarship(scholarship_id: int, db: Session = Depends(get_db)):
    success = crud_scholarship.delete(db, scholarship_id)
    if not success:
        raise HTTPException(status_code=404, detail="Scholarship not found")
    return {"ok": True} 