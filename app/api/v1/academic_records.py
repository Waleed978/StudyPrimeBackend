from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.academic_record import AcademicRecordCreate, AcademicRecordRead
from app.crud import crud_academic_record
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=AcademicRecordRead)
def create_academic_record(record_in: AcademicRecordCreate, db: Session = Depends(get_db)):
    return crud_academic_record.create(db, record_in)

@router.get("/", response_model=List[AcademicRecordRead])
def list_academic_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_academic_record.get_multi(db, skip=skip, limit=limit)

@router.get("/{record_id}", response_model=AcademicRecordRead)
def get_academic_record(record_id: int, db: Session = Depends(get_db)):
    record = crud_academic_record.get(db, record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Academic record not found")
    return record

@router.put("/{record_id}", response_model=AcademicRecordRead)
def update_academic_record(record_id: int, record_in: AcademicRecordCreate, db: Session = Depends(get_db)):
    record = crud_academic_record.update(db, record_id, record_in.dict())
    if not record:
        raise HTTPException(status_code=404, detail="Academic record not found")
    return record

@router.delete("/{record_id}", response_model=dict)
def delete_academic_record(record_id: int, db: Session = Depends(get_db)):
    success = crud_academic_record.delete(db, record_id)
    if not success:
        raise HTTPException(status_code=404, detail="Academic record not found")
    return {"ok": True} 