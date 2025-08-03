from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.assessment_mode import AssessmentModeCreate, AssessmentModeRead
from app.crud import crud_assessment_mode
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=AssessmentModeRead)
def create_assessment_mode(mode_in: AssessmentModeCreate, db: Session = Depends(get_db)):
    return crud_assessment_mode.create(db, mode_in)

@router.get("/", response_model=List[AssessmentModeRead])
def list_assessment_modes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_assessment_mode.get_multi(db, skip=skip, limit=limit)

@router.get("/{mode_id}", response_model=AssessmentModeRead)
def get_assessment_mode(mode_id: int, db: Session = Depends(get_db)):
    mode = crud_assessment_mode.get(db, mode_id)
    if not mode:
        raise HTTPException(status_code=404, detail="Assessment mode not found")
    return mode

@router.put("/{mode_id}", response_model=AssessmentModeRead)
def update_assessment_mode(mode_id: int, mode_in: AssessmentModeCreate, db: Session = Depends(get_db)):
    mode = crud_assessment_mode.update(db, mode_id, mode_in.dict())
    if not mode:
        raise HTTPException(status_code=404, detail="Assessment mode not found")
    return mode

@router.delete("/{mode_id}", response_model=dict)
def delete_assessment_mode(mode_id: int, db: Session = Depends(get_db)):
    success = crud_assessment_mode.delete(db, mode_id)
    if not success:
        raise HTTPException(status_code=404, detail="Assessment mode not found")
    return {"ok": True} 