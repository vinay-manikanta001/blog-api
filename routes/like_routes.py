from fastapi import APIRouter,Depends,HTTPException
from core.dependencies import get_current_user
from core.database import get_db
from sqlalchemy.orm import Session
from models import Post,Like

like_router = APIRouter(
    prefix="/like",
    tags=["likes"]
)

@like_router.post("/like/{post_id}")
def create_like(post_id:int,current_user = Depends(get_current_user),db:Session = Depends(get_db)):

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="post not found"
        )

    already_liked = db.query(Like).filter(Like.user_id == current_user.id , Like.post_id == post_id).first()

    if already_liked:
        raise HTTPException(
            status_code=400,
            detail="Bad request"
        )

    new_like = Like(
        user_id = current_user.id,
        post_id = post.id
    )

    db.add(new_like)
    db.commit()
    db.refresh(new_like)

    return {
        "message":"liked successfully"
    }

@like_router.delete('/like/{post_id}')
def delete_like(post_id:int,current_user = Depends(get_current_user),db:Session = Depends(get_db)):

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="post not found"
        )

    liked = db.query(Like).filter(Like.user_id == current_user.id , Like.post_id == post_id).first()

    if not liked:
        raise HTTPException(
            status_code=404,
            detail="you have not liked this post"
        )

    db.delete(liked)
    db.commit()
    return{
        "message":"like deleted successfully"
    }

@like_router.get("/like/{post_id}")
def count_likes(post_id:int,db:Session= Depends(get_db)):

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="post not found"
        )

    likes = db.query(Like).filter(Like.post_id == post_id).count()

    return{
        "likes":likes
    }