from pydantic import BaseModel,Field
from typing import Optional
from src.schema.validation import CheckName


class CreateOrganization(CheckName):
    name: str=Field(...,min_length=1,max_length=15)
    slug: str=Field(...,min_length=1, max_length=15)
    owned_by: int=Field(...)
    is_deleted : bool=False

class UpdateOrganization(BaseModel):
    name: Optional[str]=None
    slug : Optional[str]=None
    owned_by: Optional[int]=None
    is_deleted : Optional[bool]=None

class OrganizationResponse(BaseModel):
    name: str
    slug: str
    owned_by: int
    is_deleted : bool=False
    id: int 

    class Config:
        from_attributes=True