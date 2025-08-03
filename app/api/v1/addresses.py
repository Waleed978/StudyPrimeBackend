from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.address import AddressCreate, AddressRead
from app.crud import crud_address
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=AddressRead)
def create_address(address_in: AddressCreate, db: Session = Depends(get_db)):
    return crud_address.create(db, address_in)

@router.get("/", response_model=List[AddressRead])
def list_addresses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_address.get_multi(db, skip=skip, limit=limit)

@router.get("/{address_id}", response_model=AddressRead)
def get_address(address_id: int, db: Session = Depends(get_db)):
    address = crud_address.get(db, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    return address

@router.put("/{address_id}", response_model=AddressRead)
def update_address(address_id: int, address_in: AddressCreate, db: Session = Depends(get_db)):
    address = crud_address.update(db, address_id, address_in.dict())
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    return address

@router.delete("/{address_id}", response_model=dict)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    success = crud_address.delete(db, address_id)
    if not success:
        raise HTTPException(status_code=404, detail="Address not found")
    return {"ok": True} 