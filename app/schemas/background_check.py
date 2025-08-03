from pydantic import BaseModel
from typing import Optional

class BackgroundCheckBase(BaseModel):
    has_immigration_history: Optional[bool]
    has_medical_condition: Optional[bool]
    visa_refused: Optional[bool]
    criminal_record: Optional[bool]

class BackgroundCheckCreate(BackgroundCheckBase):
    student_id: int

class BackgroundCheckRead(BackgroundCheckBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
