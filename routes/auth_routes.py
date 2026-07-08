from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter,Depends,HTTPException,BackgroundTasks
from sqlalchemy.orm import Session
from auth import hash_password,create_access_token,verify_password
from database import get_db
from dependencies import get_current_user
from schemas import UserRegisterSchema, UserLoginSchema,TokenSchema,UserResponseSchema,UserProfileSchema,MessageResponseSchema
from models import User
import time

router = APIRouter(
    prefix="/auth",
    tags = ["Authentication"]
)

def send_email(email):
    print("=" * 40)
    print("📧 Sending Welcome Email...")
    time.sleep(5)
    print(f"To: {email}")
    print("✅ Welcome Email Sent Successfully")
    print("=" * 40)

@router.post("/register",summary="Register User",description="Create a new user account after validating the new username,email and password",response_model=MessageResponseSchema)
def register(user:UserRegisterSchema,background_tasks:BackgroundTasks,db:Session = Depends(get_db)):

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

    background_tasks.add_task(send_email,user.email)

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


    