from pydantic import BaseModel
from typing import Optional

class CourseBase(BaseModel):
    course_name: Optional[str]
    duration_year: Optional[int]
    pre_reqs: Optional[str]

class CourseCreate(CourseBase):
    program_id: int

class CourseRead(CourseBase):
    id: int
    program_id: int
    class Config:
        from_attributes = True 
