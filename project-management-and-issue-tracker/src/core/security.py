import os
import jwt
from dotenv import load_dotenv
from passlib.context import CryptContext
from datetime import datetime, timedelta

load_dotenv()

SECRET_KEY= os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES=os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")

password_context=CryptContext(schemes=['bcrypt'], deprecated="auto")

def get_password_hashed(password):
    if len(password)<8:
        raise ValueError("Password should be atleast 8 chara")
    return password_context.hash(password)

def verify_password(plain_pass, hashed_pass):
    return password_context.verify(plain_pass, hashed_pass)

def create_access_token(data):
    data_to_encode=data.copy()
    expire=datetime.now()+timedelta(minutes=int(ACCESS_TOKEN_EXPIRE_MINUTES))
    data_to_encode.update({'exp':expire, 'type': 'access'})
    return jwt.encode(data_to_encode, SECRET_KEY, algorithm=ALGORITHM)

def refresh_token(data):
    data_to_encode=data.copy()
    expire=datetime.now()+timedelta(60*24*7)
    data_to_encode.update({'exp':expire, 'type': 'refresh'})
    return jwt.encode(data_to_encode,SECRET_KEY, algorithm=ALGORITHM)
