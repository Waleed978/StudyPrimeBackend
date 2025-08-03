from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.payment_plan import PaymentPlanCreate, PaymentPlanRead
from app.crud import crud_payment_plan
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=PaymentPlanRead)
def create_payment_plan(plan_in: PaymentPlanCreate, db: Session = Depends(get_db)):
    return crud_payment_plan.create(db, plan_in)

@router.get("/", response_model=List[PaymentPlanRead])
def list_payment_plans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_payment_plan.get_multi(db, skip=skip, limit=limit)

@router.get("/{plan_id}", response_model=PaymentPlanRead)
def get_payment_plan(plan_id: int, db: Session = Depends(get_db)):
    plan = crud_payment_plan.get(db, plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Payment plan not found")
    return plan

@router.put("/{plan_id}", response_model=PaymentPlanRead)
def update_payment_plan(plan_id: int, plan_in: PaymentPlanCreate, db: Session = Depends(get_db)):
    plan = crud_payment_plan.update(db, plan_id, plan_in.dict())
    if not plan:
        raise HTTPException(status_code=404, detail="Payment plan not found")
    return plan

@router.delete("/{plan_id}", response_model=dict)
def delete_payment_plan(plan_id: int, db: Session = Depends(get_db)):
    success = crud_payment_plan.delete(db, plan_id)
    if not success:
        raise HTTPException(status_code=404, detail="Payment plan not found")
    return {"ok": True} 