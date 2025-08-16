from pydantic import BaseModel, Field
from typing import Optional, Union
from datetime import date, datetime

class LeadDetailBase(BaseModel):
    lead_quality: Optional[str] = None
    follow_up_date: Optional[date] = None
    counsellor_name: Optional[str] = None
    sub_agent: Optional[str] = None
    lead_source: Optional[str] = None
    lead_stage: Optional[str] = None
    date_created: Optional[datetime] = None

class LeadDetailCreate(LeadDetailBase):
    student_id: Optional[int] = None
    created_by: Optional[int] = None

class LeadDetailUpdate(BaseModel):
    lead_quality: Optional[str] = None
    follow_up_date: Optional[date] = None
    counsellor_name: Optional[str] = None
    sub_agent: Optional[str] = None
    lead_source: Optional[str] = None
    lead_stage: Optional[str] = None
    date_created: Optional[datetime] = None
    student_id: Optional[int] = None
    created_by: Optional[int] = None

class LeadDetailRead(LeadDetailBase):
    id: int
    student_id: Optional[int] = None
    created_by: Optional[int] = None
    
    class Config:
        from_attributes = True 
