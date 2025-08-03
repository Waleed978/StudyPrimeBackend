from pydantic import BaseModel
from typing import Optional

class DepositBase(BaseModel):
    stage: Optional[str]
    fixed_or_variable: Optional[str]
    figure: Optional[int]

class DepositCreate(DepositBase):
    campus_id: int

class DepositRead(DepositBase):
    id: int
    campus_id: int
    class Config:
        from_attributes = True 
