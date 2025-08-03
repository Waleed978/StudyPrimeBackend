from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.document import DocumentCreate, DocumentRead
from app.crud import crud_document
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=DocumentRead)
def create_document(doc_in: DocumentCreate, db: Session = Depends(get_db)):
    return crud_document.create(db, doc_in)

@router.get("/", response_model=List[DocumentRead])
def list_documents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_document.get_multi(db, skip=skip, limit=limit)

@router.get("/{doc_id}", response_model=DocumentRead)
def get_document(doc_id: int, db: Session = Depends(get_db)):
    doc = crud_document.get(db, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@router.put("/{doc_id}", response_model=DocumentRead)
def update_document(doc_id: int, doc_in: DocumentCreate, db: Session = Depends(get_db)):
    doc = crud_document.update(db, doc_id, doc_in.dict())
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@router.delete("/{doc_id}", response_model=dict)
def delete_document(doc_id: int, db: Session = Depends(get_db)):
    success = crud_document.delete(db, doc_id)
    if not success:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"ok": True} 