from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import date

class CourseSearchFilters(BaseModel):
    # Course filters
    course_name: Optional[List[str]] = None  # Multiple course names
    
    # University filters
    university_name: Optional[List[str]] = None  # Multiple universities
    country: Optional[List[str]] = None  # Multiple countries
    state: Optional[List[str]] = None  # Multiple states
    location: Optional[List[str]] = None  # Multiple locations
    
    # Program filters
    program_level: Optional[List[str]] = None  # Multiple program levels (Undergraduate, Postgraduate, etc.)
    program_type: Optional[List[str]] = None  # Multiple program types (Taught, Research, etc.)
    
    # Intake filters
    intake: Optional[List[str]] = None  # Multiple intakes
    intake_year: Optional[List[int]] = None  # Multiple years
    max_fee_year: Optional[int] = None  # Single max value
    
    # Financial filters
    max_deposit: Optional[int] = None  # Single max value
    
    # Assessment and payment filters
    assessment_mode: Optional[List[str]] = None  # Multiple assessment modes
    payment_plan_type: Optional[List[str]] = None  # Multiple payment plan types
    
    # Language filters
    has_language_waiver: Optional[bool] = None  # Language waiver availability
    test_names: Optional[List[str]] = None  # Multiple test names
    
    # Pagination
    skip: Optional[int] = 0
    limit: Optional[int] = 100

class TestScore(BaseModel):
    overall: Optional[float]
    listening: Optional[float]
    reading: Optional[float]
    writing: Optional[float]
    speaking: Optional[float]

class AcceptedTest(BaseModel):
    test_name: str
    type: Optional[str]
    mode: Optional[str]
    scores: List[TestScore]

class LanguageWaiverInfo(BaseModel):
    study_gap: Optional[float]
    last_qualification_type: Optional[str]
    cgpa: Optional[float]
    hsc_total_marks: Optional[float]
    hsc_english_marks: Optional[float]
    special_conditions: Optional[str]

class PaymentPlanInfo(BaseModel):
    plan_type: Optional[str]
    deadline: Optional[str]
    installment: Optional[str]
    due_at: Optional[str]
    frequency: Optional[str]
    type: Optional[str]
    detail: Optional[str]

class ScholarshipInfo(BaseModel):
    criteria: Optional[str]
    discount_fixed: Optional[float]
    discount_percent: Optional[float]
    submission_type: Optional[str]
    discount_duration_type: Optional[str]

class QualificationRequirementInfo(BaseModel):
    criteria: str

class CourseSearchResult(BaseModel):
    course_id: int  # Added for student course selection
    intake_id: int  # Added for student course selection
    university_name: str
    course_name: str
    program_level: str
    program_type: str
    location: str
    state: str
    country: str
    intake: str
    year: int
    first_year_tuition_fee: int  # Renamed from fee_year for clarity
    deposit_amount: Optional[int] = None
    deposit_type: Optional[str] = None  # Fixed or %
    assessment_mode: Optional[str] = None
    payment_plans: Optional[List[PaymentPlanInfo]] = None
    has_language_waiver: Optional[LanguageWaiverInfo] = None
    accepted_tests: Optional[List[AcceptedTest]] = None
    scholarships: Optional[List[ScholarshipInfo]] = None
    qualification_requirements: Optional[List[QualificationRequirementInfo]] = None

class CourseSearchResponse(BaseModel):
    courses: List[CourseSearchResult]
    total_count: int
    filters_applied: dict 