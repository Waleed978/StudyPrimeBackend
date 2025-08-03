from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.language_test import LanguageTestCreate, LanguageTestRead
from app.crud import crud_language_test
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=LanguageTestRead)
def create_language_test(test_in: LanguageTestCreate, db: Session = Depends(get_db)):
    return crud_language_test.create(db, test_in)

@router.get("/", response_model=List[LanguageTestRead])
def list_language_tests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_language_test.get_multi(db, skip=skip, limit=limit)

@router.get("/{test_id}", response_model=LanguageTestRead)
def get_language_test(test_id: int, db: Session = Depends(get_db)):
    test = crud_language_test.get(db, test_id)
    if not test:
        raise HTTPException(status_code=404, detail="Language test not found")
    return test

@router.put("/{test_id}", response_model=LanguageTestRead)
def update_language_test(test_id: int, test_in: LanguageTestCreate, db: Session = Depends(get_db)):
    test = crud_language_test.update(db, test_id, test_in.dict())
    if not test:
        raise HTTPException(status_code=404, detail="Language test not found")
    return test

@router.delete("/{test_id}", response_model=dict)
def delete_language_test(test_id: int, db: Session = Depends(get_db)):
    success = crud_language_test.delete(db, test_id)
    if not success:
        raise HTTPException(status_code=404, detail="Language test not found")
    return {"ok": True} 