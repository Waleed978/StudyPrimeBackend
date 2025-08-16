from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class CourseIntakeCombination(BaseModel):
    course_id: int
    intake_id: int

class CourseDetailsRequest(BaseModel):
    course_intake_combinations: List[CourseIntakeCombination]

# Import the detailed schemas from course_search
from app.schemas.course_search import (
    TestScore,
    AcceptedTest,
    LanguageWaiverInfo,
    PaymentPlanInfo,
    ScholarshipInfo,
    QualificationRequirementInfo
)

class CourseDetailsResponse(BaseModel):
    course_id: int
    intake_id: int
    university_name: str
    course_name: str
    program_level: str
    program_type: str
    location: str
    state: str
    country: str
    intake: str
    year: int
    first_year_tuition_fee: int
    deposit_amount: Optional[int] = None
    deposit_type: Optional[str] = None  # Fixed or %
    assessment_mode: Optional[str] = None
    payment_plans: Optional[List[PaymentPlanInfo]] = None
    has_language_waiver: Optional[LanguageWaiverInfo] = None
    accepted_tests: Optional[List[AcceptedTest]] = None
    scholarships: Optional[List[ScholarshipInfo]] = None
    qualification_requirements: Optional[List[QualificationRequirementInfo]] = None
    
    class Config:
        from_attributes = True 