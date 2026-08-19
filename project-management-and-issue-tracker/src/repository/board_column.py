from sqlalchemy.orm import Session
from src.models.board_column import BoardColumn
from src.schema.board_column import CreateBoardColumn
from src.models.issues import Issue

def create_board_column(db:Session,column:CreateBoardColumn):
    board_column=BoardColumn(**column.model_dump())
    db.add(board_column)
    db.commit()
    db.refresh(board_column)
    return board_column

def get_all_board_column(db:Session):
    return db.query(BoardColumn).all()


def get_board_id(db:Session, column_id:int):
    return db.query(BoardColumn).filter(BoardColumn.id==column_id).first()

def update_borad_column(db: Session,board,data):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(board, key, value)
    db.commit()
    db.refresh(board)
    return board


def count_issues_in_column(db:Session,column_id:int):
    return db.query(Issue).filter(Issue.board_column_id==column_id).count()