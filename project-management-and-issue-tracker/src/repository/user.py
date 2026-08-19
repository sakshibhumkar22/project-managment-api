from src.models.user import User
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from src.schema.auth import UserResgister


def create_user(db:Session, user: UserResgister):
    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    except SQLAlchemyError as e:
        raise e

def get_user_by_email(db:Session,email:str):
    return db.query(User).filter(User.email==email).first()

def get_all_user(db:Session):
    return db.query(User).all()

def get_user(db:Session, user_id: int):
    user=db.query(User).filter(User.id==user_id).first()
    return user


def update_user(db:Session,user,data):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(user,key,value)
    db.commit()
    db.refresh(user)
    return user



