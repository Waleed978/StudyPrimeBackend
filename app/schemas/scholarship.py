from pydantic import BaseModel
from typing import Optional

class ScholarshipBase(BaseModel):
    criteria: Optional[str]
    discount_fixed: Optional[float]
    discount_percent: Optional[float]
    submission_type: Optional[str]
    discount_duration_type: Optional[str]

class ScholarshipCreate(ScholarshipBase):
    course_id: int

class ScholarshipRead(ScholarshipBase):
    id: int
    course_id: int
    class Config:
        from_attributes = True 
