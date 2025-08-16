from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.consultant import ConsultantCreate, ConsultantRead, ConsultantUpdate, ConsultantWithUserInfo
from app.crud import crud_consultant
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ConsultantRead)
def create_consultant(consultant_in: ConsultantCreate, db: Session = Depends(get_db)):
    return crud_consultant.create(db, consultant_in)

@router.get("/", response_model=List[ConsultantRead])
def list_consultants(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_consultant.get_multi(db, skip=skip, limit=limit)

@router.get("/with-user-info", response_model=List[ConsultantWithUserInfo])
def list_consultants_with_user_info(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get list of consultants with their user information including username and user_type.
    This endpoint provides comprehensive consultant data including user credentials.
    """
    return crud_consultant.get_multi_with_user_info(db, skip=skip, limit=limit)

@router.get("/{consultant_id}", response_model=ConsultantRead)
def get_consultant(consultant_id: int, db: Session = Depends(get_db)):
    consultant = crud_consultant.get(db, consultant_id)
    if not consultant:
        raise HTTPException(status_code=404, detail="Consultant not found")
    return consultant

@router.put("/{consultant_id}", response_model=ConsultantRead)
def update_consultant(consultant_id: int, consultant_in: ConsultantUpdate, db: Session = Depends(get_db)):
    # Convert to dict and remove None values
    update_data = consultant_in.dict(exclude_unset=True)
    consultant = crud_consultant.update(db, consultant_id, update_data)
    if not consultant:
        raise HTTPException(status_code=404, detail="Consultant not found")
    return consultant

@router.delete("/{consultant_id}", response_model=dict)
def delete_consultant(consultant_id: int, db: Session = Depends(get_db)):
    success = crud_consultant.delete(db, consultant_id)
    if not success:
        raise HTTPException(status_code=404, detail="Consultant not found")
    return {"ok": True} 