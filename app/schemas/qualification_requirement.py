from pydantic import BaseModel
from typing import Optional

class QualificationRequirementBase(BaseModel):
    criteria: Optional[str]

class QualificationRequirementCreate(QualificationRequirementBase):
    course_id: int

class QualificationRequirementRead(QualificationRequirementBase):
    id: int
    course_id: int
    class Config:
        from_attributes = True 
