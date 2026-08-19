from src.schema.user import CreateUser
from sqlalchemy.orm import Session
from src.repository.user import get_all_user, get_user, update_user
from src.custom_exception.exceptions import UserNotFound


def get_all_users_service(db:Session):
    return get_all_user(db)


def get_user_service(db:Session, user_id:int):
    user=get_user(db,user_id)
    if not user:
        raise UserNotFound(status_code=404, details="User not found")
    return user

def update_user_service(db:Session,user_id,data):
    user=get_user(db,user_id)
    if not user:
        raise UserNotFound(status_code=404, details="User not found")
    return update_user(db,user,data)

    



