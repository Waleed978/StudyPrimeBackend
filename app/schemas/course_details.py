from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class CourseIntakeCombination(BaseModel):
    course_id: int
    intake_id: int

class CourseDetailsRequest(BaseModel):
    course_intake_combinations: List[CourseIntakeCombination]

class CourseDetailsResponse(BaseModel):
    course_id: int
    intake_id: int
    university_name: str
    course_name: str
    location: str
    state: Optional[str]
    country: str
    program_level: str
    program_type: str
    intake: str
    year: int
    first_year_tuition_fee: float
    deposit_amount: Optional[float]
    deposit_type: Optional[str]  # Fixed or %
    assessment_mode: Optional[str]
    payment_plan_type: Optional[str]
    has_language_waiver: bool
    accepted_tests: Optional[str]
    is_verified: bool = True  # Default to verified
    tags: List[str] = []  # For affordable, quick admit, high admit rate tags
    
    class Config:
        from_attributes = True 