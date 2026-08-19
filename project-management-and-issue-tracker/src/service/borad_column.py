from sqlalchemy.orm import Session
from src.schema.board_column import CreateBoardColumn
from src.repository.board_column import create_board_column, get_all_board_column,get_board_id,update_borad_column, count_issues_in_column
from src.custom_exception.exceptions import BoardColumnAlreadyExists , BoardColumnNotFound
from src.utils.enum import StatusEnum
from fastapi import HTTPException


def create_boad_column_service(db:Session, column:CreateBoardColumn):
    return create_board_column(db,column)


def get_all_board_column_service(db:Session):
    return get_all_board_column(db)

def update_board_column_service(db:Session, board_id, data):
    board=get_board_id(db,board_id)
    if not board:
        raise BoardColumnNotFound(status_code=404, details="Board column not found")
    return update_borad_column(db,board, data)


def check_wip_limit(db:Session,column_id):
    column=get_board_id(db,column_id)
    if not column:
        raise Exception("Column not found")
    issue_count=count_issues_in_column(db,column_id)
    if issue_count> column.wip_limit:
        return "WIP limit exceeded"
    return None
