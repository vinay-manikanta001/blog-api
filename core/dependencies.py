from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException
from core.auth import decode_access_token
from core.database import get_db
from sqlalchemy.orm import Session
from models import User

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)

def get_current_user(token=Depends(oauth2_scheme),db:Session = Depends(get_db)):

    email =decode_access_token(token)

    db_user = db.query(User).filter(User.email == email).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="invalid credentials"
        )

    return db_user

def get_current_admin(current_user = Depends(get_current_user)):

    if current_user.role.lower() != "admin":
        raise HTTPException(
            status_code=403,
            detail="your not allowed"
        )

    return current_user




