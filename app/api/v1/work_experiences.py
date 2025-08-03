from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.work_experience import WorkExperienceCreate, WorkExperienceRead
from app.crud import crud_work_experience
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=WorkExperienceRead)
def create_work_experience(exp_in: WorkExperienceCreate, db: Session = Depends(get_db)):
    return crud_work_experience.create(db, exp_in)

@router.get("/", response_model=List[WorkExperienceRead])
def list_work_experiences(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_work_experience.get_multi(db, skip=skip, limit=limit)

@router.get("/{exp_id}", response_model=WorkExperienceRead)
def get_work_experience(exp_id: int, db: Session = Depends(get_db)):
    exp = crud_work_experience.get(db, exp_id)
    if not exp:
        raise HTTPException(status_code=404, detail="Work experience not found")
    return exp

@router.put("/{exp_id}", response_model=WorkExperienceRead)
def update_work_experience(exp_id: int, exp_in: WorkExperienceCreate, db: Session = Depends(get_db)):
    exp = crud_work_experience.update(db, exp_id, exp_in.dict())
    if not exp:
        raise HTTPException(status_code=404, detail="Work experience not found")
    return exp

@router.delete("/{exp_id}", response_model=dict)
def delete_work_experience(exp_id: int, db: Session = Depends(get_db)):
    success = crud_work_experience.delete(db, exp_id)
    if not success:
        raise HTTPException(status_code=404, detail="Work experience not found")
    return {"ok": True} 