from pydantic import BaseModel
from typing import Optional

class UniversityBase(BaseModel):
    university_name: Optional[str]
    no_of_campuses: Optional[int]
    ranking_uk: Optional[int]
    ranking_global: Optional[int]

class UniversityCreate(UniversityBase):
    pass

class UniversityRead(UniversityBase):
    id: int
    class Config:
        from_attributes = True 
