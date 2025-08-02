from sqlalchemy import  Column, Integer, String, ForeignKey, Boolean, text
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from database import Base
from pydantic import BaseModel

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))
    posts = relationship("Post", back_populates="user", cascade="all, delete-orphan",passive_deletes=True)
    votes = relationship("Vote", back_populates="user", cascade="all, delete-orphan", passive_deletes=True)

class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True, nullable=False, index=True)
    title = Column(String, index=True,nullable=False)
    content = Column(String, index=True,nullable=False)
    published = Column(Boolean, server_default=text("true"), nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    user = relationship("User", back_populates="posts")
    votes = relationship("Vote", back_populates="post", cascade="all, delete-orphan", passive_deletes=True)

class Vote(Base):
    __tablename__ = "votes"
    
    post_id = Column(Integer, ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    
    post = relationship("Post", back_populates="votes")
    user = relationship("User", back_populates="votes")

1
    

