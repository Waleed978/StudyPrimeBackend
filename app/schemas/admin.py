from pydantic import BaseModel, EmailStr
from typing import Optional

class AdminBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str]
    department: Optional[str]

class AdminCreate(AdminBase):
    user_id: int

class AdminRead(AdminBase):
    id: int
    user_id: int
    class Config:
        from_attributes = True 
