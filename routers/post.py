from fastapi import FastAPI, Depends, HTTPException, status, APIRouter

from database import engine, SessionLocal
from passlib.context import CryptContext

from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List

import schema
import utils
import models
import outh



router = APIRouter()

@router.get("/", response_model=List[schema.postWithVotes])
def read_root(db: Session = Depends(utils.get_db)):
    return db.query(models.Post,func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).all()
     




@router.delete("/delete/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, db: Session = Depends(utils.get_db)):
    deleted = db.query(models.Post).filter(models.Post.id == post_id).delete(synchronize_session=False)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Post not found")
    db.commit()
    return {"message": "Post deleted successfully"}


@router.put("/update/{post_id}")
def update_post(post_id: int, post: schema.Post_update, db: Session = Depends(utils.get_db)):
    existing_post = db.query(models.Post).filter(models.Post.id == post_id)
    new_post= existing_post.first()
    if not new_post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    existing_post.update(post.model_dump(), synchronize_session=False)
  
   
    db.commit()
    db.refresh(new_post)
    return {"message": "Post updated successfully", "post": new_post}



@router.post("/create",response_model=schema.Post_res)
def create_post(post: schema.Post_update, db: Session = Depends(utils.get_db), user_id: schema.TokenData = Depends(outh.get_current_user)):
    # Set the user_id from the dependency
    print(user_id.id)
    new_post = models.Post(**post.model_dump(),user_id =int (user_id.id ))
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

