from schemas import CreatePostSchema, PostResponseSchema, UpdatePostSchema
from fastapi import Depends,APIRouter,HTTPException
from core.database import get_db
from core.dependencies import get_current_user
from sqlalchemy.orm import Session
from models import Post
from sqlalchemy import or_

post_router = APIRouter(
    prefix="/posts",
    tags=["Post"]
)

@post_router.post('/create_post',response_model=PostResponseSchema)
def create_post(post:CreatePostSchema,db:Session = Depends(get_db),current_user= Depends(get_current_user)):

    new_post = Post(
        title = post.title,
        content = post.content,
        user_id = current_user.id

    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@post_router.get('/',response_model=list[PostResponseSchema])
def get_all_posts(page:int = 1,limit :int = 10,search:str= "",db:Session = Depends(get_db)):
    offset = (page -1)*limit
    query = db.query(Post)
    if search:
        query = query.filter(
            or_(Post.title.ilike(f"%{search}%"),Post.content.ilike(f"%{search}%"))
        )
    query = query.offset(offset)
    query = query.limit(limit)
    all_posts = query.all()

    return all_posts

@post_router.get('/{id}',response_model=PostResponseSchema)
def get_post_by_id(id:int,db:Session = Depends(get_db)):

    single_post = db.query(Post).filter(Post.id == id).first()

    if not single_post:
        raise HTTPException(
            status_code=401,
            detail = "post not found"
        )

    return single_post

@post_router.put('/{id}')
def update_post(id:int,update_post:UpdatePostSchema,db:Session = Depends(get_db),current_user = Depends(get_current_user)):

    post = db.query(Post).filter(Post.id == id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail = "post not found"
        )

    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to update this post"
        )

    if not update_post.title and not update_post.content:
        raise HTTPException(
            status_code=400,
            detail="At least one field is required"
        )

    if update_post.title:
        post.title = update_post.title


    if update_post.content:
        post.content = update_post.content

    db.commit()
    db.refresh(post)

    return {
        "message":"post updated successfully"
    }

@post_router.delete('/delete_post/{id}')
def delete_post(id:int,current_user = Depends(get_current_user),db:Session= Depends(get_db)):

    post = db.query(Post).filter(Post.id == id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail = "post not found"
        )

    if post.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to delete this post"
        )

    db.delete(post)
    db.commit()

    return {
        "message":"post deleted successfully"
    }

