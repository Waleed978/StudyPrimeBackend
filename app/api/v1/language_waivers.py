from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.language_waiver import LanguageWaiverCreate, LanguageWaiverRead
from app.crud import crud_language_waiver
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=LanguageWaiverRead)
def create_language_waiver(waiver_in: LanguageWaiverCreate, db: Session = Depends(get_db)):
    return crud_language_waiver.create(db, waiver_in)

@router.get("/", response_model=List[LanguageWaiverRead])
def list_language_waivers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_language_waiver.get_multi(db, skip=skip, limit=limit)

@router.get("/{waiver_id}", response_model=LanguageWaiverRead)
def get_language_waiver(waiver_id: int, db: Session = Depends(get_db)):
    waiver = crud_language_waiver.get(db, waiver_id)
    if not waiver:
        raise HTTPException(status_code=404, detail="Language waiver not found")
    return waiver

@router.put("/{waiver_id}", response_model=LanguageWaiverRead)
def update_language_waiver(waiver_id: int, waiver_in: LanguageWaiverCreate, db: Session = Depends(get_db)):
    waiver = crud_language_waiver.update(db, waiver_id, waiver_in.dict())
    if not waiver:
        raise HTTPException(status_code=404, detail="Language waiver not found")
    return waiver

@router.delete("/{waiver_id}", response_model=dict)
def delete_language_waiver(waiver_id: int, db: Session = Depends(get_db)):
    success = crud_language_waiver.delete(db, waiver_id)
    if not success:
        raise HTTPException(status_code=404, detail="Language waiver not found")
    return {"ok": True} 