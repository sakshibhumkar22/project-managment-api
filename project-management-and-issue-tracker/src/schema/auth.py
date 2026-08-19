from pydantic import BaseModel, EmailStr,Field
from src.schema.validation import CheckName


class UserResgister(CheckName):
    name: str=Field(...,min_length=1,max_length=15)
    email: EmailStr=Field(...)
    password: str=Field(...)

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

class UserResgisterResponse(UserResgister):
    pass


class TokenResponse(BaseModel):
    access_token:str
    refresh_token: str
    token_type:str="bearer"

class RefreshToken(BaseModel):
    refresh_token:str


