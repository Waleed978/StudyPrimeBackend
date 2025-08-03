from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.intake import IntakeCreate, IntakeRead
from app.crud import crud_intake
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=IntakeRead)
def create_intake(intake_in: IntakeCreate, db: Session = Depends(get_db)):
    return crud_intake.create(db, intake_in)

@router.get("/", response_model=List[IntakeRead])
def list_intakes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_intake.get_multi(db, skip=skip, limit=limit)

@router.get("/{intake_id}", response_model=IntakeRead)
def get_intake(intake_id: int, db: Session = Depends(get_db)):
    intake = crud_intake.get(db, intake_id)
    if not intake:
        raise HTTPException(status_code=404, detail="Intake not found")
    return intake

@router.put("/{intake_id}", response_model=IntakeRead)
def update_intake(intake_id: int, intake_in: IntakeCreate, db: Session = Depends(get_db)):
    intake = crud_intake.update(db, intake_id, intake_in.dict())
    if not intake:
        raise HTTPException(status_code=404, detail="Intake not found")
    return intake

@router.delete("/{intake_id}", response_model=dict)
def delete_intake(intake_id: int, db: Session = Depends(get_db)):
    success = crud_intake.delete(db, intake_id)
    if not success:
        raise HTTPException(status_code=404, detail="Intake not found")
    return {"ok": True} 