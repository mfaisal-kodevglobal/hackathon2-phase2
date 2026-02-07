
import os
import uuid
from sqlmodel import Session, create_engine, select
from backend.models.user import User
from backend.auth.user import create_user, UserCreate
from dotenv import load_dotenv

load_dotenv()

# Use the same DB as the backend
DATABASE_URL = os.getenv('DATABASE_URL')
engine = create_engine(DATABASE_URL)

def create_test_user():
    with Session(engine) as session:
        # Check if user exists
        statement = select(User).where(User.email == "test@example.com")
        existing_user = session.exec(statement).first()
        
        if existing_user:
            print(f"User already exists: {existing_user.email}")
            return
            
        user_create = UserCreate(
            email="test@example.com",
            password="Admin123",
            full_name="Test User"
        )
        
        # Simple password hashing if create_user doesn't handle it
        # But we'll use the existing function
        try:
            user = create_user(session, user_create)
            print(f"Successfully created user: {user.email}")
            print(f"Login with Email: test@example.com")
            print(f"Password: Admin123")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    create_test_user()
