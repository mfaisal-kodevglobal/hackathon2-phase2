
import os
import sys
from sqlalchemy import create_engine
from sqlmodel import Session, select
from dotenv import load_dotenv

# Add backend to path to import models
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from models.user import User, UserCreate
from auth.user import create_user

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')
# Convert postgres:// to postgresql:// if needed for SQLAlchemy 2.0+
if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

engine = create_engine(DATABASE_URL)

def create_requested_user():
    email = "faisal@gmail.com"
    name = "Muhammad Faisal"
    password = "Admin123"
    
    with Session(engine) as session:
        # Check if user already exists
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()
        
        if user:
            print(f"User {email} already exists.")
            return
        
        print(f"Creating user {email}...")
        try:
            user_create = UserCreate(email=email, password=password, full_name=name)
            new_user = create_user(session=session, user_create=user_create)
            print(f"User created successfully! ID: {new_user.id}")
        except Exception as e:
            print(f"Error creating user: {e}")

if __name__ == "__main__":
    if not DATABASE_URL:
        print("DATABASE_URL not found in .env")
    else:
        create_requested_user()
