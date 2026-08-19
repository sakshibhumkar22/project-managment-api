import jwt
from fastapi import Depends, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from src.repository.user import get_user_by_email
from src.core.security import SECRET_KEY, ALGORITHM
from src.models.user import User
from typing import List

oauth2_schema = OAuth2PasswordBearer(tokenUrl="/auth/Login")


def get_current_user(
    token: str = Depends(oauth2_schema), db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        user = get_user_by_email(db, email)
        if not user:
            raise HTTPException(status_code=404, detail="Email not found")
        return user

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")



