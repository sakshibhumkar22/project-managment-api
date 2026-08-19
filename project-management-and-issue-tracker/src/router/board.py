from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from src.service.board import create_board_service, get_all_board_service, upadate_board_service
from src.schema.borad import CreateBorad, BoradResponse, UpdateBoard
from src.custom_exception.exceptions import BoardAlraedyExists, BoardNotFound
from typing import List
from src.utils.required_role import required_roles

router=APIRouter(prefix="/boards", tags=["boards"])

@router.post("/", response_model=BoradResponse)
def create_board(boards:CreateBorad, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return create_board_service(db,boards)
    except BoardAlraedyExists:
        raise HTTPException(status_code=409, detail="Board already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=List[BoradResponse])
def get_all_boards(db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER','VIEWER']))):
    try:
        return get_all_board_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.patch("/{board_id}", response_model=BoradResponse)
def update_board(board_id, data:UpdateBoard , db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return upadate_board_service(db,board_id,data)
    except BoardNotFound:
        raise HTTPException(status_code=404, detail="Board not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    