from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from src.custom_exception.exceptions import BoardColumnAlreadyExists, BoardColumnNotFound
from typing import List
from src.schema.board_column import CreateBoardColumn, BoardColumnResponse, UpdateBoardColumn
from src.service.borad_column import create_boad_column_service, get_all_board_column_service,update_board_column_service
from src.utils.required_role import required_roles


router=APIRouter(prefix="/board_columns", tags=["board_columns"])

@router.post("/", response_model=BoardColumnResponse)
def create_board_column(column:CreateBoardColumn, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN']))):
    try:
        return create_boad_column_service(db,column)
    except BoardColumnAlreadyExists:
        raise HTTPException(status_code=409, detail="Board column already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=List[BoardColumnResponse])
def get_all_board_column(db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return get_all_board_column_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/", response_model=BoardColumnResponse)
def update_column_board(board_id, data:UpdateBoardColumn, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN']))):
    try:
        return update_board_column_service(db,board_id,data)
    except BoardColumnNotFound:
        raise HTTPException(status_code=404, detail="Board Column not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
    
    