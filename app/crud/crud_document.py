from sqlalchemy.orm import Session
from app.db.models.document import Document
from app.schemas.document import DocumentCreate
from typing import List, Optional

def get(db: Session, doc_id: int) -> Optional[Document]:
    return db.query(Document).filter(Document.id == doc_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Document]:
    return db.query(Document).offset(skip).limit(limit).all()

def create(db: Session, doc_in: DocumentCreate) -> Document:
    db_obj = Document(**doc_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, doc_id: int, doc_in: dict) -> Optional[Document]:
    obj = get(db, doc_id)
    if not obj:
        return None
    for field, value in doc_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, doc_id: int) -> bool:
    obj = get(db, doc_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 