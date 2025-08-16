from pydantic import BaseModel, EmailStr
from typing import Optional

class ConsultantBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str]
    department: Optional[str]

class ConsultantCreate(ConsultantBase):
    user_id: int

class ConsultantUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    department: Optional[str] = None

class ConsultantRead(ConsultantBase):
    id: int
    user_id: int
    class Config:
        from_attributes = True

class ConsultantWithUserInfo(BaseModel):
    id: int
    user_id: int
    full_name: str
    email: EmailStr
    phone: Optional[str]
    department: Optional[str]
    username: str
    user_type: str
    
    class Config:
        from_attributes = True 
