from pydantic import BaseModel,Field
from typing import Optional
from src.schema.validation import CheckName

class CreateWorkspace(CheckName):
    name:str=Field(...,min_length=1, max_length=20)
    organization_id:int=Field(...)
    is_deleted:bool=False

class UpdateWorkspace(BaseModel):
    name:Optional[str]=None
    organization_id:Optional[int]=None
    is_deleted:Optional[bool]=None

class WorkspaceResponse(BaseModel):
    id:int
    name:str
    organization_id:int
    is_deleted:bool=False



    class Config:
        from_attributes=True