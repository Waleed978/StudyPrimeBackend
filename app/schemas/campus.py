from pydantic import BaseModel
from typing import Optional

class CampusBase(BaseModel):
    campus_name: Optional[str]
    location: Optional[str]
    university_id: Optional[int]
    state: Optional[str]
    country: Optional[str]

class CampusCreate(CampusBase):
    university_id: int

class CampusRead(CampusBase):
    id: int
    university_id: int
    class Config:
        from_attributes = True 
