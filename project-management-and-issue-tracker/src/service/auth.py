from src.repository.user import get_user_by_email, create_user
from src.core.security import verify_password, get_password_hashed, create_access_token, refresh_token
from sqlalchemy.orm import Session
from src.models.user import User
from fastapi import HTTPException
from src.custom_exception.exceptions import UserAlreadyExists, UserNotFound, EmailAlreadyExists
from src.schema.auth import UserResgister

def Register_user(db: Session, payload: UserResgister):
    existing= get_user_by_email(db,payload.email)
    if existing:
        raise EmailAlreadyExists(status_code=409, details="User email already exists")
    hashed_password=get_password_hashed(payload.password)
    if not hashed_password:
        print("No password")
    new_user = User(
        name=payload.name,
        email=payload.email,
        password=hashed_password
    )
    return create_user(db, new_user)

def Login(db:Session,payload):
    print('--service')
    user=get_user_by_email(db, payload.email)

    if not user:
        raise UserNotFound(status_code=404, details="User not found")
    if not verify_password(payload.password, user.password):
        raise HTTPException(status_code=401, detail="Incorrect password")
    return user