from pydantic import BaseModel
from typing import Optional

class AcademicRecordBase(BaseModel):
    level: Optional[str]
    degree_type: Optional[str]
    specialisation: Optional[str]
    grading_scheme: Optional[str]
    grade_value: Optional[str]
    graduation_year: Optional[int]
    has_backlogs: Optional[bool]
    naac_accreditation: Optional[str]
    university_name: Optional[str]

class AcademicRecordCreate(AcademicRecordBase):
    student_id: int

class AcademicRecordRead(AcademicRecordBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
