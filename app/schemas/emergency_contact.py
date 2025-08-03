from pydantic import BaseModel, EmailStr
from typing import Optional

class EmergencyContactBase(BaseModel):
    name: Optional[str]
    email: Optional[EmailStr]
    phone: Optional[str]
    relationship: Optional[str]

class EmergencyContactCreate(EmergencyContactBase):
    student_id: int

class EmergencyContactRead(EmergencyContactBase):
    id: int
    student_id: int

    class Config:
        from_attributes = True 
