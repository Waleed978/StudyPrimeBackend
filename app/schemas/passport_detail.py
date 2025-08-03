from pydantic import BaseModel
from typing import Optional
from datetime import date

class PassportDetailBase(BaseModel):
    passport_number: Optional[str]
    issue_country: Optional[str]
    issue_state: Optional[str]
    issue_date: Optional[date]
    expiry_date: Optional[date]

class PassportDetailCreate(PassportDetailBase):
    student_id: int

class PassportDetailRead(PassportDetailBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
