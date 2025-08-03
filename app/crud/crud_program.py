from sqlalchemy.orm import Session
from app.db.models.program import Program
from app.schemas.program import ProgramCreate
from typing import List, Optional

def get(db: Session, program_id: int) -> Optional[Program]:
    return db.query(Program).filter(Program.id == program_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[Program]:
    return db.query(Program).offset(skip).limit(limit).all()

def create(db: Session, program_in: ProgramCreate) -> Program:
    db_obj = Program(**program_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, program_id: int, program_in: dict) -> Optional[Program]:
    obj = get(db, program_id)
    if not obj:
        return None
    for field, value in program_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, program_id: int) -> bool:
    obj = get(db, program_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 