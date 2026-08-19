from pydantic import BaseModel,Field
from typing import Optional
from src.utils.enum import ProjectTypeEnum, VisiblityEnum
from src.schema.validation import CheckName


class CreateProject(CheckName):
    name:str=Field(...,min_length=1)
    key:str=Field(..., min_length=3)
    workspace_id:int=Field(...)
    type:ProjectTypeEnum
    visiblity: VisiblityEnum
    is_archive:bool=False
    is_deleted:bool=False

class UpdateProject(BaseModel):
    name:Optional[str]=None
    key:Optional[str]=None
    workspace_id:Optional[int]=None
    type:Optional[ProjectTypeEnum]=None
    visiblity:Optional[VisiblityEnum]=None
    is_archive:Optional[bool]=None
    is_deleted:Optional[bool]=None


class ProjectResponse(CreateProject):
    id: int

    class Config:
        from_attributes=True
