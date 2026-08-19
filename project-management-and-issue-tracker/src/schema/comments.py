from pydantic import BaseModel
from typing import Optional

class CreateCommnets(BaseModel):
    content:str
    issue_id:int
    user_id: int


class UpdateComments(BaseModel):
    content:Optional[str]=None
    issue_id: Optional[int]=None
    user_id:Optional[int]=None

class CommentResponse(BaseModel):
    id:int
    content:str
    issue_id:int
    user_id: int


    class Config:
        from_attributes=True


