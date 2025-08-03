from pydantic import BaseModel
from typing import Optional

class IntakeBase(BaseModel):
    intake: Optional[str]
    year: Optional[int]
    fee_year: Optional[int]

class IntakeCreate(IntakeBase):
    course_id: int

class IntakeRead(IntakeBase):
    id: int
    course_id: int
    class Config:
        from_attributes = True 
