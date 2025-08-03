from pydantic import BaseModel
from typing import Optional

class LanguageRequirementBase(BaseModel):
    test_score_overall: Optional[str]
    listening: Optional[float]
    reading: Optional[float]
    writing: Optional[float]
    speaking: Optional[float]

class LanguageRequirementCreate(LanguageRequirementBase):
    course_id: int
    test_id: int

class LanguageRequirementRead(LanguageRequirementBase):
    id: int
    course_id: int
    test_id: int
    class Config:
        from_attributes = True 
