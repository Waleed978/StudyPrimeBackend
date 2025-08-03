from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.passport_detail import PassportDetailCreate, PassportDetailRead
from app.crud import crud_passport_detail
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=PassportDetailRead)
def create_passport_detail(passport_in: PassportDetailCreate, db: Session = Depends(get_db)):
    return crud_passport_detail.create(db, passport_in)

@router.get("/", response_model=List[PassportDetailRead])
def list_passport_details(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_passport_detail.get_multi(db, skip=skip, limit=limit)

@router.get("/{passport_id}", response_model=PassportDetailRead)
def get_passport_detail(passport_id: int, db: Session = Depends(get_db)):
    passport = crud_passport_detail.get(db, passport_id)
    if not passport:
        raise HTTPException(status_code=404, detail="Passport detail not found")
    return passport

@router.put("/{passport_id}", response_model=PassportDetailRead)
def update_passport_detail(passport_id: int, passport_in: PassportDetailCreate, db: Session = Depends(get_db)):
    passport = crud_passport_detail.update(db, passport_id, passport_in.dict())
    if not passport:
        raise HTTPException(status_code=404, detail="Passport detail not found")
    return passport

@router.delete("/{passport_id}", response_model=dict)
def delete_passport_detail(passport_id: int, db: Session = Depends(get_db)):
    success = crud_passport_detail.delete(db, passport_id)
    if not success:
        raise HTTPException(status_code=404, detail="Passport detail not found")
    return {"ok": True} 