from pydantic import BaseModel,Field
from src.schema.validation import CheckName


class CreateLabels(CheckName):
    project_id:int=Field(...)
    name:str=Field(...,min_length=1, max_length=15)
    color:str=Field(...,min_length=1)

class LabelResponse(BaseModel):
    id:int
    project_id:int
    name:str
    color:str


    class Config:
        from_attributes=True

