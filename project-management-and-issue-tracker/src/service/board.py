from sqlalchemy.orm import Session
from src.utils.enum import BoardType
from src.custom_exception.exceptions import BoardAlraedyExists, BoardNotFound
from src.repository.board import create_board,get_all_board,get_board_by_id,get_board_id,update_board
from src.utils.enum import BoardType
from src.schema.borad import CreateBorad

def create_board_service(db:Session,boards:CreateBorad):
    existing=get_board_by_id(db,boards.name, boards.project_id)
    if existing:
        raise BoardAlraedyExists(status_code=409, details="Board already exists")
    return create_board(db,boards)

def get_all_board_service(db:Session):
    return get_all_board(db)

def upadate_board_service(db:Session,board_id, data):
    board=get_board_id(db,board_id)
    if not board:
        raise BoardNotFound(status_code=404, details="Board not found")
    return update_board(db,board,data)


