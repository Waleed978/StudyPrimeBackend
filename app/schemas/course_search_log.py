from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class CourseSearchLogBase(BaseModel):
    shortlist_date: Optional[datetime]
    notes: Optional[str]

class CourseSearchLogCreate(CourseSearchLogBase):
    student_id: int
    course_id: int
    intake_id: int
    user_id: int

class CourseSearchLogRead(CourseSearchLogBase):
    id: int
    student_id: int
    course_id: int
    intake_id: int
    user_id: int
    class Config:
        from_attributes = True

class CourseSearchLogResponse(BaseModel):
    success: bool
    message: str
    log: Optional[CourseSearchLogRead] = None
    existing_log: Optional[CourseSearchLogRead] = None
    error: Optional[str] = None 
