
import os
import sys
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')
if DATABASE_URL and (DATABASE_URL.startswith("postgres://") or DATABASE_URL.startswith("postgresql://")):
    # SQLAlchemy requires postgresql://
    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

def check_users():
    if not DATABASE_URL:
        print("DATABASE_URL not found")
        return

    try:
        engine = create_engine(DATABASE_URL)
        with engine.connect() as connection:
            # Better Auth typically creates a 'user' table
            result = connection.execute(text("SELECT email, name FROM \"user\""))
            users = result.fetchall()
            if not users:
                print("No users found in the 'user' table.")
            else:
                print("Users found:")
                for user in users:
                    print(f"- Email: {user.email}, Name: {user.name}")
    except Exception as e:
        print(f"Error checking users: {e}")

if __name__ == "__main__":
    check_users()
