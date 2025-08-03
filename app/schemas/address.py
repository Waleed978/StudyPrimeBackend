from pydantic import BaseModel
from typing import Optional

class AddressBase(BaseModel):
    address_type: Optional[str]
    line1: Optional[str]
    line2: Optional[str]
    street: Optional[str]
    country: Optional[str]
    state: Optional[str]
    city: Optional[str]
    pincode: Optional[str]

class AddressCreate(AddressBase):
    student_id: int

class AddressRead(AddressBase):
    id: int
    student_id: int
    class Config:
        from_attributes = True 
