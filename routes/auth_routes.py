from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from core.auth import hash_password,create_access_token,verify_password
from core.database import get_db
from core.dependencies import get_current_user
from schemas import UserRegisterSchema, TokenSchema, UserProfileSchema,MessageResponseSchema
from models import User
import time
from services.mail_services import send_email

router = APIRouter(
    prefix="/auth",
    tags = ["Authentication"]
)



@router.post("/register",summary="Register User",description="Create a new user account after validating the new username,email and password",response_model=MessageResponseSchema)
async def register(user:UserRegisterSchema,db:Session = Depends(get_db)):

    db_user = db.query(User).filter(User.username == user.username).first()

    if db_user:
        raise HTTPException(
            status_code=400,
            detail="user already exists"
        )

    hashed_password = hash_password(user.password)

    new_user = User(
        username = user.username,
        email = user.email,
        hashed_password = hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    await send_email(
        recipient = user.email,
        subject = "Welcome to blog api",
        body = "Thankyou for registering with our blog api"

    )

    return {
        "message":"user registered successfully"
    }

@router.post("/login",summary="Login User",description="Verify the user's email and password. If the credentials are valid, return a JWT access token.",response_model=TokenSchema)
def login(form_data : OAuth2PasswordRequestForm = Depends(),db:Session = Depends(get_db)):

    db_user = db.query(User).filter(User.email == form_data.username).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="user not exists"
        )

    verification = verify_password(form_data.password,db_user.hashed_password)

    if not verification:
        raise HTTPException(
            status_code=401,
            detail="invalid password"
        )

    access_token = create_access_token(
        {
            "sub":db_user.email
        }
    )

    return {
        "access_token":access_token,
        "token_type":"bearer"
    }

@router.get("/profile",response_model=UserProfileSchema)
def get_profile(current_user = Depends(get_current_user)):

    return current_user


    