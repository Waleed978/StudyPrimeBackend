from pydantic import BaseModel
from typing import Optional

class LanguageWaiverBase(BaseModel):
    study_gap: Optional[float]
    last_qualification_type: Optional[str]
    cgpa: Optional[float]
    hsc_total_marks: Optional[float]
    hsc_english_marks: Optional[float]
    special_conditions: Optional[str]

class LanguageWaiverCreate(LanguageWaiverBase):
    course_id: int

class LanguageWaiverRead(LanguageWaiverBase):
    id: int
    course_id: int
    class Config:
        from_attributes = True 
