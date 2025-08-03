from pydantic import BaseModel, EmailStr, StringConstraints
from typing import Optional, Annotated
from datetime import date

StrictStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
MobileStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=7)]

class StudentBase(BaseModel):
    given_name: StrictStr
    last_name: StrictStr
    mobile_number: MobileStr
    email: EmailStr
    gender: Optional[str]
    date_of_birth: Optional[date]
    marital_status: Optional[str]
    nationality: Optional[str]
    place_of_birth: Optional[str]
    highest_qualification: Optional[str]
    study_gap_years: Optional[float]
    total_years_of_education: Optional[float]
    has_work_experience: Optional[bool]
    personal_notes: Optional[str]

class StudentCreate(StudentBase):
    pass

class StudentRead(StudentBase):
    id: int

    class Config:
        from_attributes = True
