from pydantic import BaseModel
from src.utils.enum import IssueLink

class CreateIssueLink(BaseModel):
    input_id:int
    output_id:int
    link_type:IssueLink

class IssueLinkResponse(BaseModel):
    id:int
    input_id:int
    output_id:int
    link_type:IssueLink

    class Config:
        from_attributes=True
        



