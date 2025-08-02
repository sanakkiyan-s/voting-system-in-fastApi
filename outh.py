from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta
import schema
from config import settings

print(settings.SECRET_KEY)

outh2_scheme= OAuth2PasswordBearer(tokenUrl="auth/login")
SECRET_KEY = settings.SECRET_KEY

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    to_encode = data.copy()
    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})

    jwt_token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return jwt_token

def verify_token(token: str, credentials_exception):
    try:
        print("Verifying token...")
        payload = jwt.decode(token=token,key= SECRET_KEY, algorithms=[ALGORITHM])
        print("Token payload:", payload)
        id: str = payload.get("sub")
        print("Extracted ID:", id)
        print("Type of ID:", type(id))
         # Ensure 'id' is present in the payload
         # If 'id' is not present, raise an exception
         # If 'id' is None, raise an exception
        if id is None:
            raise credentials_exception
        return schema.TokenData(id=int(id))
    except JWTError:
        raise credentials_exception


def get_current_user(token: str = Depends(outh2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentialsssssssssss",
        headers={"WWW-Authenticate": "Bearer"},
    )
    return verify_token(token, credentials_exception)