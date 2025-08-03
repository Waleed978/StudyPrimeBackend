from pydantic import BaseModel
from typing import Optional

class ProgramBase(BaseModel):
    level: Optional[str]
    type: Optional[str]

class ProgramCreate(ProgramBase):
    campus_id: int

class ProgramRead(ProgramBase):
    id: int
    campus_id: int
    class Config:
        from_attributes = True 
