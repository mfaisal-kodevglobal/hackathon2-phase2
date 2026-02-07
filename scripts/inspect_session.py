
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def check_session_schema():
    if not DATABASE_URL:
        print("DATABASE_URL not found")
        return

    try:
        conn = psycopg2.connect(DATABASE_URL, sslmode='require' if 'neon.tech' in DATABASE_URL else 'prefer')
        cur = conn.cursor()
        
        print("Checking columns for 'session' table:")
        cur.execute("""
            SELECT column_name, data_type 
            FROM information_schema.columns 
            WHERE table_name = 'session'
        """)
        columns = cur.fetchall()
        for col in columns:
            print(f"- {col[0]} ({col[1]})")
        
        print("\nChecking current sessions count:")
        cur.execute("SELECT count(*) FROM \"session\"")
        count = cur.fetchone()[0]
        print(f"Total sessions: {count}")
        
        if count > 0:
            print("\nLatest session token prefix (first 10 chars):")
            cur.execute("SELECT token FROM \"session\" ORDER BY \"createdAt\" DESC LIMIT 1")
            token = cur.fetchone()[0]
            print(f"Token: {token[:10]}...")

        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_session_schema()
