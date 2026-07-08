from fastapi import APIRouter,Depends,HTTPException
from dependencies import get_current_admin
from sqlalchemy.orm import Session
from database import get_db
from models import User,Post
from schemas import UserProfileSchema, UserResponseSchema

admin_router = APIRouter(
    prefix="/admin",
    tags=["admins"]
)

@admin_router.get("/users",response_model=list[UserResponseSchema])
def get_all_users(page:int = 1,limit:int = 10,search:str="",current_admin = Depends(get_current_admin),db:Session = Depends(get_db)):

    offset = (page-1)*limit
    query = db.query(User)
    if search:
        query = query.filter(User.username.ilike(f"%{search}%"))

    query = query.offset(offset).limit(limit)
    all_users= query.all()

    return all_users

@admin_router.delete("/user/{id}")
def delete_user(id:int,current_admin = Depends(get_current_admin),db:Session = Depends(get_db)):

    user_to_delete = db.query(User).filter(User.id == id).first()

    if not user_to_delete:
        raise HTTPException(
            status_code=404,
            detail="user not found"
        )

    elif user_to_delete.id == current_admin.id:
        raise HTTPException(
            status_code=403,
            detail = "you cannot delete your own account"
        )

    db.delete(user_to_delete)
    db.commit()

    return {
        "message":"user deleted successfully"
    }

@admin_router.delete("/posts/{id}")
def delete_posts(id:int,db:Session = Depends(get_db),current_admin = Depends(get_current_admin)):

    post_to_delete = db.query(Post).filter(Post.id == id).first()

    if not post_to_delete:
        raise HTTPException(
            status_code=404,
            detail = "post not found"
        )

    db.delete(post_to_delete)
    db.commit()

    return{
        "message":"post deleted successfully"
    }






