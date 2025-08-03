from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.program import ProgramCreate, ProgramRead
from app.crud import crud_program
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ProgramRead)
def create_program(program_in: ProgramCreate, db: Session = Depends(get_db)):
    return crud_program.create(db, program_in)

@router.get("/", response_model=List[ProgramRead])
def list_programs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_program.get_multi(db, skip=skip, limit=limit)

@router.get("/{program_id}", response_model=ProgramRead)
def get_program(program_id: int, db: Session = Depends(get_db)):
    program = crud_program.get(db, program_id)
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    return program

@router.put("/{program_id}", response_model=ProgramRead)
def update_program(program_id: int, program_in: ProgramCreate, db: Session = Depends(get_db)):
    program = crud_program.update(db, program_id, program_in.dict())
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    return program

@router.delete("/{program_id}", response_model=dict)
def delete_program(program_id: int, db: Session = Depends(get_db)):
    success = crud_program.delete(db, program_id)
    if not success:
        raise HTTPException(status_code=404, detail="Program not found")
    return {"ok": True} 