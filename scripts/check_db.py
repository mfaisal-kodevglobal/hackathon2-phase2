
from sqlalchemy import text, create_engine
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

engine = create_engine(DATABASE_URL)

def check_sessions():
    with engine.connect() as connection:
        # Check current time
        result = connection.execute(text("SELECT NOW()"))
        now = result.scalar()
        print(f"Current DB time: {now}")

        # Check table names
        result = connection.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"))
        tables = [row[0] for row in result]
        print(f"Tables: {tables}")
        
        if 'session' in tables:
            # Check number of sessions
            result = connection.execute(text("SELECT COUNT(*) FROM \"session\""))
            count = result.scalar()
            print(f"Total sessions: {count}")
            
            # Show a sample session (masked token)
            if count > 0:
                result = connection.execute(text("SELECT id, \"userId\", token, \"expiresAt\" FROM \"session\" LIMIT 1"))
                row = result.fetchone()
                if row:
                    print(f"Sample session: id={row[0]}, userId={row[1]}, token={row[2][:5]}..., expiresAt={row[3]}")
                    if row[3] < now:
                        print("WARNING: Sample session is EXPIRED!")
                    else:
                        print("Sample session is still VALID.")
        else:
            print("'session' table not found!")

if __name__ == "__main__":
    check_sessions()
