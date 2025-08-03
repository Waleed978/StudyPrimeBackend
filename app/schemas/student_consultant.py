from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class StudentConsultantBase(BaseModel):
    student_id: int
    consultant_user_id: int

class StudentConsultantCreate(StudentConsultantBase):
    pass

class StudentConsultantRead(StudentConsultantBase):
    id: int
    assigned_at: Optional[datetime] = None

    class Config:
        from_attributes = True 