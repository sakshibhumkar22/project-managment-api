from pydantic import BaseModel,Field
from src.utils.enum import BoardType
from typing import Optional
from src.schema.validation import CheckName


class CreateBorad(CheckName):
    name: str=Field(...,min_length=1,max_length=15)
    type:BoardType
    project_id:int=Field(...)


class UpdateBoard(BaseModel):
    name:Optional[str]=None
    type:Optional[BoardType]=None
    project_id:Optional[int]=None

class BoradResponse(BaseModel):
    id:int
    name: str
    type:BoardType
    project_id:int

    class Config:
        from_attributes=True
