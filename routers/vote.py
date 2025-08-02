from fastapi import APIRouter, status, Depends, HTTPException
import schema
import outh
import models
import utils
from sqlalchemy.orm import Session


router=APIRouter(prefix="/vote", tags=["vote"])



# @router.post("/", status_code=status.HTTP_201_CREATED)
# def create_vote(vote: schema.vote, db: Session = Depends(schema.get_db), current_user: schema.TokenData = Depends(outh.get_current_user)):

#     post = db.query(schema.Post).filter(schema.Post.id == vote.post_id).first()
#     if not post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    
#     existing_vote = db.query(schema.Vote).filter(
#         schema.Vote.post_id == vote.post_id,
#         schema.Vote.user_id == current_user.id
#     ).first()
    
#     if existing_vote:
#         if vote.dir == 0:
#             db.delete(existing_vote)
#             db.commit()
#             return {"message": "Vote removed"}
#         else:
#             raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Vote already exists")
    
#     new_vote = schema.Vote(post_id=vote.post_id, user_id=current_user.id, dir=vote.dir)
#     db.add(new_vote)
#     db.commit()
#     db.refresh(new_vote)
    
#     return new_vote


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_vote(vote: schema.vote, db: Session = Depends(utils.get_db), current_user: schema.TokenData = Depends(outh.get_current_user)):
    if(vote.dir == 0):
        existing_vote = db.query(models.Vote).filter(
            models.Vote.post_id == vote.post_id,
            models.Vote.user_id == current_user.id
        ).first()
        
        if not existing_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vote not found")
        
        db.delete(existing_vote)
        db.commit()
        return {"message": "Vote removed"}
    else:
        post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
        if not post:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
        new_vote = models.Vote(post_id=vote.post_id, user_id=current_user.id)
        db.add(new_vote)
        db.commit() 
        db.refresh(new_vote)
        return {"message": "Vote added", "vote": new_vote}