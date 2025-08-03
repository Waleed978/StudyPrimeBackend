from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.language_requirement import LanguageRequirementCreate, LanguageRequirementRead
from app.crud import crud_language_requirement
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=LanguageRequirementRead)
def create_language_requirement(req_in: LanguageRequirementCreate, db: Session = Depends(get_db)):
    return crud_language_requirement.create(db, req_in)

@router.get("/", response_model=List[LanguageRequirementRead])
def list_language_requirements(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_language_requirement.get_multi(db, skip=skip, limit=limit)

@router.get("/{req_id}", response_model=LanguageRequirementRead)
def get_language_requirement(req_id: int, db: Session = Depends(get_db)):
    req = crud_language_requirement.get(db, req_id)
    if not req:
        raise HTTPException(status_code=404, detail="Language requirement not found")
    return req

@router.put("/{req_id}", response_model=LanguageRequirementRead)
def update_language_requirement(req_id: int, req_in: LanguageRequirementCreate, db: Session = Depends(get_db)):
    req = crud_language_requirement.update(db, req_id, req_in.dict())
    if not req:
        raise HTTPException(status_code=404, detail="Language requirement not found")
    return req

@router.delete("/{req_id}", response_model=dict)
def delete_language_requirement(req_id: int, db: Session = Depends(get_db)):
    success = crud_language_requirement.delete(db, req_id)
    if not success:
        raise HTTPException(status_code=404, detail="Language requirement not found")
    return {"ok": True} 