from pydantic import BaseModel, StringConstraints
from typing import Optional, Annotated

UsernameStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=50)]
PasswordStr = Annotated[str, StringConstraints(min_length=6, max_length=128)]

class UserBase(BaseModel):
    username: UsernameStr
    user_type: str

class UserCreate(UserBase):
    password: PasswordStr

class UserRead(UserBase):
    id: int

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    username: str
    password: str

class UserLoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserRead

