

from pydantic import BaseModel, EmailStr, conint
from datetime import datetime
from typing import Annotated

class Post_update(BaseModel):
    
    title: str | None = None
    content: str | None = None
    published: bool | None = True
  
    class Config:
        orm_mode = True


class PostVoteResponse(BaseModel):
    post_id: int
    user_id: int

    class Config:
        orm_mode = True

class UserResponse(BaseModel):
    id: int
    email: str

    

    class Config:
        orm_mode = True

class Post_res(BaseModel):
    
    title: str | None = None
    content: str | None = None
    created_at: datetime
    user_id: int | None = None
    user: UserResponse | None = None
    
    
  
    class Config:
        from_attributes = True
class postWithVotes(BaseModel):
    Post: Post_res
    votes: int
        
class UserOut(BaseModel):
    id: int
    email: str
    created_at: datetime
    posts: list[Post_res] = []
    votes: list[PostVoteResponse] = []
    

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    email: EmailStr
    password: str

    class Config:
        orm_mode = True

class LoginResponse(BaseModel):
    access_token: str
    token_type: str

    class Config:
        orm_mode = True


class TokenData(BaseModel):
    id:int | None = None

    class Config:
        orm_mode = True


class vote(BaseModel):
    post_id: int
    dir: Annotated[int, conint(ge=0, le=1)]

    class Config:
        orm_mode = True

    