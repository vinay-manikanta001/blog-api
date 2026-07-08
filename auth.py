from fastapi import HTTPException
from passlib.context import CryptContext
from datetime import datetime,timedelta
import os
from dotenv import load_dotenv
from jose import jwt,JWTError

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
TOKEN_EXPIRE_MINUTES = 30


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated = "auto"
)

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(
        plain_password,
        hashed_password
):
    return pwd_context.verify(
        plain_password,hashed_password
    )

def create_access_token(data:dict):
    to_encode = data.copy()

    expire = datetime.utcnow()+timedelta(minutes=TOKEN_EXPIRE_MINUTES)

    to_encode.update({
        "exp":expire
    })

    access_token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return access_token

def decode_access_token(token:str):

    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])

        email = payload.get("sub")

        return email

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail = "invalid credentials"
        )