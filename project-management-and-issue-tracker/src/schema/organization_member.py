from pydantic import BaseModel,Field
from typing import Optional
from src.utils.enum import OrganizationMemberRole

class CreateOrgMember(BaseModel):
    user_id:int=Field(...)
    organization_id: int=Field(...)
    role: OrganizationMemberRole

class UpdateOrgMember(BaseModel):
    user_id:Optional[int]=None
    organization_id: Optional[int]=None
    role:Optional[OrganizationMemberRole]=None

class OrgMemberResponse(CreateOrgMember):
    id: int

    class Config:
        from_attributes=True
