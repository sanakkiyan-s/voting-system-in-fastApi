from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
import models
import schema
from passlib.context import CryptContext

from sqlalchemy.orm import Session
import utils
import outh



router= APIRouter()
@router.post("/create_user", response_model=schema.UserResponse,status_code=status.HTTP_201_CREATED)
def create_user(user: schema.UserCreate, db: Session = Depends(utils.get_db)):

    hashed_password=  utils.pwd_context.hash(user.password)
    user.password = hashed_password
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/users/{user_id}", response_model=schema.UserOut)
def get_user(user_id: int, db: Session = Depends(utils.get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    for post in user.posts:
        print(post.title)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
