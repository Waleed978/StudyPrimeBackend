from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.emergency_contact import EmergencyContactCreate, EmergencyContactRead
from app.crud import crud_emergency_contact
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=EmergencyContactRead)
def create_emergency_contact(contact_in: EmergencyContactCreate, db: Session = Depends(get_db)):
    return crud_emergency_contact.create(db, contact_in)

@router.get("/", response_model=List[EmergencyContactRead])
def list_emergency_contacts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_emergency_contact.get_multi(db, skip=skip, limit=limit)

@router.get("/{contact_id}", response_model=EmergencyContactRead)
def get_emergency_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = crud_emergency_contact.get(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Emergency contact not found")
    return contact

@router.put("/{contact_id}", response_model=EmergencyContactRead)
def update_emergency_contact(contact_id: int, contact_in: EmergencyContactCreate, db: Session = Depends(get_db)):
    contact = crud_emergency_contact.update(db, contact_id, contact_in.dict())
    if not contact:
        raise HTTPException(status_code=404, detail="Emergency contact not found")
    return contact

@router.delete("/{contact_id}", response_model=dict)
def delete_emergency_contact(contact_id: int, db: Session = Depends(get_db)):
    success = crud_emergency_contact.delete(db, contact_id)
    if not success:
        raise HTTPException(status_code=404, detail="Emergency contact not found")
    return {"ok": True} 