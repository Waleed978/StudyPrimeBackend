from pydantic import BaseModel
from typing import Optional

class LanguageTestBase(BaseModel):
    test_name: Optional[str]
    type: Optional[str]
    mode: Optional[str]

class LanguageTestCreate(LanguageTestBase):
    pass

class LanguageTestRead(LanguageTestBase):
    id: int
    class Config:
        from_attributes = True 
