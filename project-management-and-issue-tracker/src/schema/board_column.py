from pydantic import BaseModel, Field
from src.utils.enum import StatusEnum
from typing import Optional


class CreateBoardColumn(BaseModel):
    workflow: StatusEnum
    wip_limit: int = Field(...)
    board_id: int = Field(...)


class UpdateBoardColumn(BaseModel):
    workflow: Optional[StatusEnum] = None
    wip_limit: Optional[int] = None
    board_id: Optional[int] = None


class BoardColumnResponse(BaseModel):
    id: int
    workflow: StatusEnum
    wip_limit: int
    board_id: int

    class Config:
        from_attributes = True
