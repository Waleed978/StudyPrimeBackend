from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.campus import CampusCreate, CampusRead
from app.crud import crud_campus
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CampusRead)
def create_campus(campus_in: CampusCreate, db: Session = Depends(get_db)):
    return crud_campus.create(db, campus_in)

@router.get("/", response_model=List[CampusRead])
def list_campuses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_campus.get_multi(db, skip=skip, limit=limit)

@router.get("/{campus_id}", response_model=CampusRead)
def get_campus(campus_id: int, db: Session = Depends(get_db)):
    campus = crud_campus.get(db, campus_id)
    if not campus:
        raise HTTPException(status_code=404, detail="Campus not found")
    return campus

@router.put("/{campus_id}", response_model=CampusRead)
def update_campus(campus_id: int, campus_in: CampusCreate, db: Session = Depends(get_db)):
    campus = crud_campus.update(db, campus_id, campus_in.dict())
    if not campus:
        raise HTTPException(status_code=404, detail="Campus not found")
    return campus

@router.delete("/{campus_id}", response_model=dict)
def delete_campus(campus_id: int, db: Session = Depends(get_db)):
    success = crud_campus.delete(db, campus_id)
    if not success:
        raise HTTPException(status_code=404, detail="Campus not found")
    return {"ok": True} 