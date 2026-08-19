from sqlalchemy.orm import Session
from src.models.board import Board
from src.utils.enum import BoardType
from src.schema.borad import CreateBorad


def create_board(db:Session, boards:CreateBorad):
    board=Board(**boards.model_dump())
    db.add(board)
    db.commit()
    db.refresh(board)
    return board

def get_all_board(db:Session):
    return db.query(Board).all()

def get_board_id(db:Session, board_id):
    return db.query(Board).filter(Board.id==board_id).first()

def get_board_by_id(db:Session, name,project_id):
    return db.query(Board).filter(Board.name==name, Board.project_id==project_id).first()

def update_board(db:Session, board, data):
    for key, value in data.model_dump(exclude_unset=True).items():
         setattr(board, key, value)
    db.commit()
    db.refresh(board)
    return board

