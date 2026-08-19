from fastapi import APIRouter, Depends, HTTPException
from src.service.user import get_all_users_service, get_user_service, update_user_service
from src.custom_exception.exceptions import UserNotFound
from src.schema.user import  UserResponse, UpdateUser
from sqlalchemy.orm import Session
from src.utils.dependency import get_current_user
from src.db.session import get_db
from typing import List

router=APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[UserResponse])
def get_all_user(db:Session=Depends(get_db)):
    try:
        return get_all_users_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id:int, db:Session=Depends(get_db)):
    try:
        return get_user_service(db,user_id)
    except UserNotFound:
        raise HTTPException(status_code=404, detail="User not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/{user_id}", response_model=UserResponse)
def update_user(user_id:int,data:UpdateUser, db:Session=Depends(get_db)):
    try:
        return update_user_service(db, user_id,data)
    except UserNotFound:
        raise HTTPException(status_code=404, detail="User not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    

