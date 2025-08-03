from pydantic import BaseModel
from typing import Optional

class AssessmentModeBase(BaseModel):
    mode_name: Optional[str]
    mode_detail: Optional[str]

class AssessmentModeCreate(AssessmentModeBase):
    course_id: int

class AssessmentModeRead(AssessmentModeBase):
    id: int
    course_id: int
    class Config:
        from_attributes = True 
