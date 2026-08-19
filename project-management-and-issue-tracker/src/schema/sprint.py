from pydantic import BaseModel,Field
from datetime import datetime
from typing import Optional
from src.schema.validation import CheckName

class CreateSprint(CheckName):
    name:str=Field(..., min_length=1)
    goal: str=Field(...,min_length=1)
    start_date: datetime
    end_date: datetime
    project_id: int=Field(...)
    is_active:bool=False

class UpdateSprint(BaseModel):
    name:Optional[str]=None
    goal:Optional[str]=None
    start_date:Optional[datetime]=None
    end_date:Optional[datetime]=None
    project_id:Optional[int]=None
    is_active:Optional[bool]=None


class SprintResponse(BaseModel):
    id:int
    name:str
    goal: str
    start_date: datetime
    end_date: datetime
    project_id: int
    is_active:bool=False


    class Config:
        from_attributes=True
        
