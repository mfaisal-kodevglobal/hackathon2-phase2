
from sqlalchemy import text, create_engine
from sqlmodel import select
import os
from dotenv import load_dotenv
import sys

# Add backend to path to import models
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from db.session import engine, Session
from models.user import User
from models.task import Task # Import Task within the function to satisfy SQLModel registry
from jose import jwt
from config import settings

def test_auth(token):
    print(f"Testing token: {token}")
    with Session(engine) as session:
        # 1. Try Better Auth session
        try:
            print("Checking Better Auth session...")
            query_token = text('SELECT "userId" FROM "session" WHERE token = :token')
            result = session.execute(query_token, {"token": token}).first()
            
            if not result:
                print("Token match failed, checking ID column...")
                query_id = text('SELECT "userId" FROM "session" WHERE id = :token')
                result = session.execute(query_id, {"token": token}).first()
                
            if result:
                user_id = result[0]
                print(f"Found session for user_id: {user_id}")
                
                statement = select(User).where(User.id == user_id)
                user = session.exec(statement).first()
                if user:
                    print(f"User object type: {type(user)}")
                    try:
                        # In SQLModel, user should have email attribute
                        # If it's a Row, we can try user._mapping['email']
                        email = getattr(user, 'email', None)
                        if email is None and hasattr(user, '_mapping'):
                            email = user._mapping.get('email')
                        
                        print(f"Authenticated as: {email}")
                        return True
                    except Exception as e:
                        print(f"Error accessing user email: {repr(e)}")
                else:
                    print(f"User {user_id} not found via SQLModel select")
            else:
                print("No session match found in database")
        except Exception as e:
            print(f"Better Auth check error: {repr(e)}")

    print("Authentication FAILED")
    return False

if __name__ == "__main__":
    # Get a token from the DB first
    with engine.connect() as connection:
        result = connection.execute(text("SELECT token FROM \"session\" LIMIT 1"))
        row = result.fetchone()
        if row:
            token = row[0]
            test_auth(token)
        else:
            print("No sessions in DB")
