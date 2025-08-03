from pydantic import BaseModel
from typing import Optional

class PaymentPlanBase(BaseModel):
    plan_type: Optional[str]
    deadline: Optional[str]
    installment: Optional[str]
    due_at: Optional[str]
    frequency: Optional[str]
    type: Optional[str]
    detail: Optional[str]

class PaymentPlanCreate(PaymentPlanBase):
    campus_id: int

class PaymentPlanRead(PaymentPlanBase):
    id: int
    campus_id: int
    class Config:
        from_attributes = True 
