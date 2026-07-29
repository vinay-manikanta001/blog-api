from typing import Optional
from pydantic import BaseModel,EmailStr
from datetime import datetime

class UserRegisterSchema(BaseModel):
    username :str
    email : str
    password : str

class UserLoginSchema(BaseModel):
    email :str
    password : str

class TokenSchema(BaseModel):
    access_token : str
    token_type : str

class UserResponseSchema(BaseModel):
    id : int
    username : str
    email : str
    role : str

    model_config = {
        "from_attributes":True
    }

class CreatePostSchema(BaseModel):
    title : str
    content : str

class PostResponseSchema(BaseModel):
    id:int
    title:str
    content:str
    user_id:int
    created_at :datetime

    model_config = {
        "from_attributes": True
    }

class UpdatePostSchema(BaseModel):
    title:Optional[str] = None
    content:Optional[str] = None

class CreateCommentSchema(BaseModel):
    post_id : str
    content : str

class CommentResponseSchema(BaseModel):
    id : int
    post_id : int
    content : str
    user_id :int
    created_at:datetime

    model_config = {
        "from_attributes":True
    }

class LikeResponseSchema(BaseModel):
    id:int
    user_id:int
    post_id:int
    created_at:datetime

    model_config = {
        "from_attributes":True
    }

class UserProfileSchema(BaseModel):
    id:int
    username:str
    email:str
    role:str
    created_at:datetime
    posts:list[PostResponseSchema]
    comments:list[CommentResponseSchema]
    likes:list[LikeResponseSchema]

    model_config = {
        "from_attributes":True
    }

class MessageResponseSchema(BaseModel):
    message :str

class PasswordForgotSchema(BaseModel):
    email : EmailStr

class PasswordResetSchema(BaseModel):
    token:str
    new_password:str
    confirm_password:str








