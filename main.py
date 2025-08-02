from fastapi import FastAPI, Depends, HTTPException, status
import models
import schema
from database import engine, SessionLocal
from passlib.context import CryptContext
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from routers import post, user, auth , vote
# PS C:\Users\SS\Desktop\python> cd fastApi
# PS C:\Users\SS\Desktop\python\fastApi> py -3 -m venv venv
# ctrl + shift + p
# Select Interpreter
# PS C:\Users\SS\Desktop\python\fastApi> .\venv\Scripts\activate
# (venv) PS C:\Users\SS\Desktop\python\fastApi>
# Create an app instance


app = FastAPI()
origins = ["*"]
app.add_middleware(CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


models.Base.metadata.create_all(bind=engine)

app.include_router(post.router, prefix="/posts", tags=["postsss"])
app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(vote.router)