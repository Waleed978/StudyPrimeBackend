from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, Literal, List
from datetime import datetime

class CourseSearchLogBase(BaseModel):
    shortlist_date: Optional[datetime]
    notes: Optional[str]
    course_status: Optional[Literal['successful', 'unsuccessful']] = Field(default='unsuccessful')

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
    course_status: Literal['successful', 'unsuccessful']
    class Config:
        from_attributes = True

class CourseSearchLogUpdate(BaseModel):
    shortlist_date: Optional[datetime] = None
    notes: Optional[str] = None
    course_status: Optional[Literal['successful', 'unsuccessful']] = None

class CourseSearchLogUpdateWithStatus(BaseModel):
    course_status: Literal['successful', 'unsuccessful']

class CountryStatistic(BaseModel):
    country: str
    total: int
    successful: int

class CountryStatisticsResponse(BaseModel):
    country_stats: List[CountryStatistic]

class SessionStatistic(BaseModel):
    intake: str
    year: int
    enrollment_count: int

class CountrySessionStatistics(BaseModel):
    country: str
    sessions: List[SessionStatistic]

class SessionStatisticsResponse(BaseModel):
    session_statistics: List[CountrySessionStatistics]

class UniversityStatistic(BaseModel):
    university: str
    total: int
    successful: int

class UniversityStatisticsResponse(BaseModel):
    university_stats: List[UniversityStatistic]

class CourseSearchLogResponse(BaseModel):
    success: bool
    message: str
    log: Optional[CourseSearchLogRead] = None
    existing_log: Optional[CourseSearchLogRead] = None
    error: Optional[str] = None 
