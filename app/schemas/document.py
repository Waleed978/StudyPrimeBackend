from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentBase(BaseModel):
    file_name: str
    document_type: Optional[str]
    file_path: str
    uploaded_at: Optional[datetime]

class DocumentCreate(DocumentBase):
    student_id: int

class DocumentRead(DocumentBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
