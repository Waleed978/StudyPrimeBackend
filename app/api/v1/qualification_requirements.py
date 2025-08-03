from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.qualification_requirement import QualificationRequirementCreate, QualificationRequirementRead
from app.crud import crud_qualification_requirement
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=QualificationRequirementRead)
def create_qualification_requirement(req_in: QualificationRequirementCreate, db: Session = Depends(get_db)):
    return crud_qualification_requirement.create(db, req_in)

@router.get("/", response_model=List[QualificationRequirementRead])
def list_qualification_requirements(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_qualification_requirement.get_multi(db, skip=skip, limit=limit)

@router.get("/{req_id}", response_model=QualificationRequirementRead)
def get_qualification_requirement(req_id: int, db: Session = Depends(get_db)):
    req = crud_qualification_requirement.get(db, req_id)
    if not req:
        raise HTTPException(status_code=404, detail="Qualification requirement not found")
    return req

@router.put("/{req_id}", response_model=QualificationRequirementRead)
def update_qualification_requirement(req_id: int, req_in: QualificationRequirementCreate, db: Session = Depends(get_db)):
    req = crud_qualification_requirement.update(db, req_id, req_in.dict())
    if not req:
        raise HTTPException(status_code=404, detail="Qualification requirement not found")
    return req

@router.delete("/{req_id}", response_model=dict)
def delete_qualification_requirement(req_id: int, db: Session = Depends(get_db)):
    success = crud_qualification_requirement.delete(db, req_id)
    if not success:
        raise HTTPException(status_code=404, detail="Qualification requirement not found")
    return {"ok": True} 