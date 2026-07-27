
from fastapi import APIRouter,Depends,HTTPException
from core.database import get_db
from core.dependencies import get_current_user
from sqlalchemy.orm import Session
from schemas import CreateCommentSchema, CommentResponseSchema
from models import Comment,Post


comment_router = APIRouter(
    prefix="/comment",
    tags=["comments"]
)

@comment_router.post("/create_comment")
def create_comment(comment : CreateCommentSchema,current_user = Depends(get_current_user),db:Session = Depends(get_db)):

    post = db.query(Post).filter(Post.id == comment.post_id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="post not found"
        )

    new_comment = Comment(
        content = comment.content,
        post_id = comment.post_id,
        user_id = current_user.id

    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return {
        "message":"comment created successfully"
    }

@comment_router.get("/{post_id}",response_model=list[CommentResponseSchema])
def get_comment_by_id(post_id : int,db:Session = Depends(get_db)):

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="post not found"
        )

    comments = db.query(Comment).filter(Comment.post_id == post.id).all()

    return comments

@comment_router.delete("/{comment_id}")
def delete_comment(comment_id:int,db:Session = Depends(get_db),current_user= Depends(get_current_user)):

    comment = db.query(Comment).filter(Comment.id == comment_id).first()

    if not comment:
        raise HTTPException(
            status_code=404,
            detail="comment not found"
        )

    post = db.query(Post).filter(Post.id == comment.post_id).first()

    if (comment.user_id == current_user.id or post.user_id == current_user.id):
        db.delete(comment)
        db.commit()

    else:
        raise HTTPException(
            status_code=403,
            detail="you are not allowed to delete this comment"
        )
    return {
        "message":"comment deleted successfully"
    }