from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from database import engine, SessionLocal
from sqlalchemy.orm import Session
import utils  # Add this line if 'utils' is a module in your project
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import models
import outh
import schema  # Add this import to fix the 'schema' is not defined error

router = APIRouter()


@router.post("/login",response_model=schema.LoginResponse, status_code=status.HTTP_200_OK)
def login(user_credentials:OAuth2PasswordRequestForm=Depends(), db: Session = Depends(utils.get_db)):
    user=db.query(models.User).filter(models.User.email==user_credentials.username).first()

    if not user or  not utils.pwd_context.verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials")
    #create a token or session here
    token=outh.create_access_token(data={"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}




