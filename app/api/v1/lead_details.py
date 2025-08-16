from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.lead_detail import LeadDetailCreate, LeadDetailRead, LeadDetailUpdate
from app.crud import crud_lead_detail
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=LeadDetailRead)
def create_lead_detail(lead_in: LeadDetailCreate, db: Session = Depends(get_db)):
    return crud_lead_detail.create(db, lead_in)

@router.get("/", response_model=List[LeadDetailRead])
def list_lead_details(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_lead_detail.get_multi(db, skip=skip, limit=limit)

@router.get("/{lead_id}", response_model=LeadDetailRead)
def get_lead_detail(lead_id: int, db: Session = Depends(get_db)):
    lead = crud_lead_detail.get(db, lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead detail not found")
    return lead

@router.put("/{lead_id}", response_model=LeadDetailRead)
def update_lead_detail(lead_id: int, lead_in: LeadDetailUpdate, db: Session = Depends(get_db)):
    # Convert to dict and remove None values for partial update
    update_data = lead_in.dict(exclude_unset=True)
    lead = crud_lead_detail.update(db, lead_id, update_data)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead detail not found")
    return lead

@router.delete("/{lead_id}", response_model=dict)
def delete_lead_detail(lead_id: int, db: Session = Depends(get_db)):
    success = crud_lead_detail.delete(db, lead_id)
    if not success:
        raise HTTPException(status_code=404, detail="Lead detail not found")
    return {"ok": True} 