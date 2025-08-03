from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.admin import AdminCreate, AdminRead
from app.crud import crud_admin
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=AdminRead)
def create_admin(admin_in: AdminCreate, db: Session = Depends(get_db)):
    return crud_admin.create(db, admin_in)

@router.get("/", response_model=List[AdminRead])
def list_admins(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_admin.get_multi(db, skip=skip, limit=limit)

@router.get("/{admin_id}", response_model=AdminRead)
def get_admin(admin_id: int, db: Session = Depends(get_db)):
    admin = crud_admin.get(db, admin_id)
    if not admin:
        raise HTTPException(status_code=404, detail="Admin not found")
    return admin

@router.put("/{admin_id}", response_model=AdminRead)
def update_admin(admin_id: int, admin_in: AdminCreate, db: Session = Depends(get_db)):
    admin = crud_admin.update(db, admin_id, admin_in.dict())
    if not admin:
        raise HTTPException(status_code=404, detail="Admin not found")
    return admin

@router.delete("/{admin_id}", response_model=dict)
def delete_admin(admin_id: int, db: Session = Depends(get_db)):
    success = crud_admin.delete(db, admin_id)
    if not success:
        raise HTTPException(status_code=404, detail="Admin not found")
    return {"ok": True} 