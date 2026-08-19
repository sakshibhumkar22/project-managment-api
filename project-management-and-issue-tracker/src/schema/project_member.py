from pydantic import BaseModel,Field
from src.utils.enum import ProjectMemberRole
from typing import Optional


class CreateProjectMember(BaseModel):
    user_id:int=Field(...)
    project_id:int=Field(...)
    role:ProjectMemberRole


class UpdateProjectMember(BaseModel):
    user_id:Optional[int]=None
    project_id:Optional[int]=None
    role:Optional[ProjectMemberRole]=None
    

class ProjectMemberResponse(BaseModel):
    id: int
    user_id:int
    project_id:int
    role:ProjectMemberRole

    class Config:
        from_attributes=True


