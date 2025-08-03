from pydantic import BaseModel
from typing import Optional

class StudentPreferenceBase(BaseModel):
    preferred_country: Optional[str]
    preferred_intake: Optional[str]
    preferred_degree: Optional[str]
    preferred_course: Optional[str]

class StudentPreferenceCreate(StudentPreferenceBase):
    student_id: int

class StudentPreferenceRead(StudentPreferenceBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
