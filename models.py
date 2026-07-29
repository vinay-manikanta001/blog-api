from sqlalchemy.orm import relationship
from core.database import Base
from sqlalchemy import Integer, String, Column, DateTime, Text, ForeignKey,Boolean
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,index=True)
    username = Column(String,unique=True,nullable=False)
    email = Column(String,unique=True,nullable=False)
    hashed_password  = Column(String,nullable=False)
    role = Column(String,default="user")
    verification_token = Column(String,nullable = True)
    is_verified = Column(Boolean,default=False)
    reset_token = Column(String,nullable = True)
    reset_token_expiry = Column(DateTime, nullable=True)
    created_at = Column(DateTime,default=datetime.now)

    posts = relationship("Post",back_populates="author",cascade="all,delete-orphan")

    comments = relationship("Comment",back_populates="author",cascade="all,delete-orphan")

    likes = relationship("Like",back_populates="user",cascade="all,delete-orphan")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer,primary_key=True,index=True)
    title = Column(String,nullable=False)
    content = Column(Text,nullable=False)
    user_id = Column(Integer,ForeignKey("users.id"),nullable=False)
    created_at = Column(DateTime,default=datetime.now)
    author = relationship("User",back_populates="posts")
    comments = relationship("Comment",back_populates="post",cascade="all,delete-orphan")
    likes = relationship("Like",back_populates="post",cascade="all,delete-orphan")


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer,primary_key=True,index=True)
    content = Column(Text,nullable=False)
    user_id = Column(Integer,ForeignKey("users.id"),nullable=False)
    post_id = Column(Integer,ForeignKey("posts.id"),nullable=False)
    created_at = Column(DateTime,default=datetime.now)
    author = relationship("User",back_populates="comments")
    post = relationship("Post",back_populates="comments")


class Like(Base):
    __tablename__ = "likes"

    id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("users.id"),nullable=False)
    post_id = Column(Integer,ForeignKey("posts.id"),nullable=False)
    created_at = Column(DateTime,default=datetime.now)

    user = relationship("User",back_populates="likes")
    post = relationship("Post",back_populates="likes")