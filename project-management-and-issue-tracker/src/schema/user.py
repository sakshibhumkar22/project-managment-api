from pydantic import BaseModel, EmailStr,Field
from typing import Optional
from src.schema.validation import CheckName

class CreateUser(CheckName):
    name: str=Field(...,min_length=1)
    email: EmailStr=Field(...)
    password: str=Field(..., min_length=8)
    is_active: bool

class UpdateUser(BaseModel):
    name : Optional[str]=None
    email:Optional[EmailStr]=None
    password : Optional[str]=None
    is_active:Optional[bool]=None

class UserResponse(BaseModel):
    id: int
    name:str
    email: EmailStr
    password: str
    is_active:bool

    class Config:
        from_attributes=True





