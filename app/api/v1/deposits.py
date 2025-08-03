from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.deposit import DepositCreate, DepositRead
from app.crud import crud_deposit

router = APIRouter()

def get_db():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=DepositRead)
def create_deposit(deposit_in: DepositCreate, db: Session = Depends(get_db)):
    return crud_deposit.create(db, deposit_in)

@router.get("/", response_model=list[DepositRead])
def list_deposits(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_deposit.get_multi(db, skip=skip, limit=limit)

@router.get("/{deposit_id}", response_model=DepositRead)
def get_deposit(deposit_id: int, db: Session = Depends(get_db)):
    deposit = crud_deposit.get(db, deposit_id)
    if not deposit:
        raise HTTPException(status_code=404, detail="Deposit not found")
    return deposit

@router.put("/{deposit_id}", response_model=DepositRead)
def update_deposit(deposit_id: int, deposit_in: DepositCreate, db: Session = Depends(get_db)):
    deposit = crud_deposit.update(db, deposit_id, deposit_in.dict())
    if not deposit:
        raise HTTPException(status_code=404, detail="Deposit not found")
    return deposit

@router.delete("/{deposit_id}")
def delete_deposit(deposit_id: int, db: Session = Depends(get_db)):
    success = crud_deposit.delete(db, deposit_id)
    if not success:
        raise HTTPException(status_code=404, detail="Deposit not found")
    return {"message": "Deposit deleted successfully"} 