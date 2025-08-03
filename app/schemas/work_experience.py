from pydantic import BaseModel
from typing import Optional

class WorkExperienceBase(BaseModel):
    company_name: str
    designation: str
    months_of_experience: Optional[int]
    currently_working: Optional[bool]

class WorkExperienceCreate(WorkExperienceBase):
    student_id: int

class WorkExperienceRead(WorkExperienceBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
