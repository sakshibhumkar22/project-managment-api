from pydantic import BaseModel, Field
from src.utils.enum import IssueTypeEnum, PriorityLevel, StatusEnum
from typing import Optional


class CreateIssue(BaseModel):
    title: str = Field(..., min_length=1, max_length=30)
    description: str = Field(..., min_length=1)
    project_id: int = Field(...)
    reporter_id: int = Field(...)
    assignee_id: int = Field(...)
    issue_type: IssueTypeEnum
    priority_levels: PriorityLevel
    status: StatusEnum
    sequence_number: int = Field(..., gt=1)
    issue_key_id: str
    parent_id: int = Field(...)
    board_column_id: int = Field(...)
    sprint_id: Optional[int]
    story_points: int
    is_deleted: bool=False

class UpdateIssue(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    project_id: Optional[int]=None
    reporter_id: Optional[int]=None
    assignee_id: Optional[int]=None
    issue_type: Optional[IssueTypeEnum]=None
    priority_levels: Optional[PriorityLevel]=None
    status: Optional[StatusEnum]
    sequence_number: Optional[int]=None
    issue_key_id: Optional[str]=None
    parent_id: Optional[int]=None
    board_column_id: Optional[int]=None
    sprint_id: Optional[int]
    story_points: Optional[int]=None    
    is_deleted: Optional[bool]=None
    

class ResponseIssue(BaseModel):
    id: int
    title: str
    description: str
    project_id: int
    reporter_id: int
    assignee_id: int
    issue_type: IssueTypeEnum
    priority_levels: PriorityLevel
    status: StatusEnum
    sequence_number: int
    issue_key_id: str
    parent_id: int
    board_column_id: int
    sprint_id: Optional[int]
    story_points: int
    is_deleted: bool=False

class BacklogResponse(BaseModel):
    project_id:int
    


    class Config:
        from_attributes = True
