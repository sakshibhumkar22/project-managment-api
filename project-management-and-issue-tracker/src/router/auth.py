from fastapi.security import OAuth2PasswordRequestForm
from fastapi import  Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from src.schema.auth import TokenResponse, UserResgister, UserResgisterResponse, LoginSchema
from src.core.security import create_access_token, refresh_token
from src.db.session import get_db
from src.utils.dependency import get_current_user
from src.service.auth import Register_user, Login



router=APIRouter(prefix="/auth", tags=["auth"])

@router.post("/Registration", response_model=UserResgisterResponse)
def register_user(user:UserResgister, db: Session=Depends(get_db)):
    return Register_user(db,user)
      
    
@router.post("/Login")
def login(form_data: OAuth2PasswordRequestForm=Depends(), db: Session=Depends(get_db)):
    try:
        data= LoginSchema(
            email=form_data.username,
            password=form_data.password
        )
        print('--router1')
        user=Login(db,data)
        print('--router2')
        access_token= create_access_token(data={"sub":user.email})
        refresh= refresh_token(data={"sub": user.email})
        return TokenResponse(access_token=access_token, refresh_token=refresh,token_type='bearer')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/me")
def get_me(user=Depends(get_current_user)):
    return user
    
@router.post("/refresh_token")
def refresh_access(refresh_token: str):
    new_access_token = create_access_token(refresh_token)
    if not new_access_token:
        raise HTTPException(status_code=401,detail="Invalid refresh token")
    return {"access token":new_access_token, "token_type": "bearer"}

