from pydantic import BaseModel
from typing import Optional
from datetime import date

class EnglishTestBase(BaseModel):
    exam_type: Optional[str]
    status: Optional[str]
    overall_score: Optional[float]
    reading_score: Optional[float]
    writing_score: Optional[float]
    listening_score: Optional[float]
    speaking_score: Optional[float]
    exam_date: Optional[date]

class EnglishTestCreate(EnglishTestBase):
    student_id: int

class EnglishTestRead(EnglishTestBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
