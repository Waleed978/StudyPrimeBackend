from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.background_check import BackgroundCheckCreate, BackgroundCheckRead
from app.crud import crud_background_check
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=BackgroundCheckRead)
def create_background_check(check_in: BackgroundCheckCreate, db: Session = Depends(get_db)):
    return crud_background_check.create(db, check_in)

@router.get("/", response_model=List[BackgroundCheckRead])
def list_background_checks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_background_check.get_multi(db, skip=skip, limit=limit)

@router.get("/{check_id}", response_model=BackgroundCheckRead)
def get_background_check(check_id: int, db: Session = Depends(get_db)):
    check = crud_background_check.get(db, check_id)
    if not check:
        raise HTTPException(status_code=404, detail="Background check not found")
    return check

@router.put("/{check_id}", response_model=BackgroundCheckRead)
def update_background_check(check_id: int, check_in: BackgroundCheckCreate, db: Session = Depends(get_db)):
    check = crud_background_check.update(db, check_id, check_in.dict())
    if not check:
        raise HTTPException(status_code=404, detail="Background check not found")
    return check

@router.delete("/{check_id}", response_model=dict)
def delete_background_check(check_id: int, db: Session = Depends(get_db)):
    success = crud_background_check.delete(db, check_id)
    if not success:
        raise HTTPException(status_code=404, detail="Background check not found")
    return {"ok": True} 