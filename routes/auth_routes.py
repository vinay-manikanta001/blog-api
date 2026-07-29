from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from core.auth import hash_password,create_access_token,verify_password
from core.database import get_db
from core.dependencies import get_current_user
from schemas import UserRegisterSchema, TokenSchema, UserProfileSchema,MessageResponseSchema,PasswordForgotSchema,PasswordResetSchema
from models import User
from datetime import datetime,timedelta
import secrets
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
    verification_token = secrets.token_urlsafe(32)

    new_user = User(
        username = user.username,
        email = user.email,
        hashed_password = hashed_password,
        verification_token = verification_token
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    await send_email(
        recipient = user.email,
        subject = "Welcome to blog api",
        body=f"""Welcome to Blog API

        Thank you for registering.

        Please verify your email by clicking the link below:

        http://127.0.0.1:8000/auth/verify-email?token={verification_token}
        """

    )

    return {
        "message":"user registered successfully"
    }

@router.get("/verify-email")
def verify_email(token:str,db:Session = Depends(get_db)):

    db_user = db.query(User).filter(User.verification_token == token).first()

    if not db_user:
        raise HTTPException(
            status_code = 400,
            detail = "invalid verification token"
        )

    db_user.is_verified = True
    db_user.verification_token = None

    db.commit()
    return {
        "message":"email verified successfully"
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

@router.post("/forgot-password")
async def forgot_password(request:PasswordForgotSchema,db:Session = Depends(get_db)):

    db_user = db.query(User).filter(User.email == request.email).first()

    if not db_user:
        return {
            "message": "If the email exists, a reset link has been sent."
        }

    reset_token = secrets.token_urlsafe(32)

    reset_token_expiry = datetime.now()+timedelta(minutes=15)

    db_user.reset_token = reset_token
    db_user.reset_token_expiry = reset_token_expiry

    db.commit()

    reset_link = f"http://localhost:8000/reset-password?token={reset_token}"
    body = f"""
    Hello,

    You requested to reset your password.

    Click the link below to reset your password:

    {reset_link}

    If you did not request this, please ignore this email.

    Thank you.
    """

    await send_email(db_user.email,"Password Reset",body,)

    return {
        "message": "If the email exists, a reset link has been sent."
    }

@router.post("/reset-password")
async def reset_password(info : PasswordResetSchema,db:Session = Depends(get_db)):

    db_user = db.query(User).filter(User.reset_token == info.token).first()

    if not db_user:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired reset token."
        )

    if datetime.now() > db_user.reset_token_expiry:
        raise HTTPException(
            status_code = 400,
            detail =  "Reset token has expired."
        )

    if info.new_password == info.confirm_password:
        hashed_password = hash_password(info.new_password)
        db_user.hashed_password = hashed_password
        db_user.reset_token = None
        db_user.reset_token_expiry = None
        db.commit()
    else:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match."
        )

    return {
        "message": "Password reset successfully."
    }


