from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class LeadDetailBase(BaseModel):
    lead_quality: Optional[str]
    follow_up_date: Optional[date]
    counsellor_name: Optional[str]
    sub_agent: Optional[str]
    lead_source: Optional[str]
    lead_stage: Optional[str]
    date_created: Optional[datetime]

class LeadDetailCreate(LeadDetailBase):
    student_id: Optional[int]
    created_by: Optional[int]

class LeadDetailRead(LeadDetailBase):
    id: int
    student_id: Optional[int]
    created_by: Optional[int]
    class Config:
        from_attributes = True 
