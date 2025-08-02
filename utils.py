from database import SessionLocal  # Adjust the import path as needed
from passlib.context import CryptContext

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_user_id():
    return 3 # Placeholder for user ID, replace with actual logic

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


