
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def check_sessions():
    if not DATABASE_URL:
        print("DATABASE_URL not found")
        return

    try:
        conn = psycopg2.connect(DATABASE_URL, sslmode='require' if 'neon.tech' in DATABASE_URL else 'prefer')
        cur = conn.cursor()
        cur.execute('SELECT "userId", token FROM "session"')
        sessions = cur.fetchall()
        for s in sessions:
            print(f"UserId: {s[0]}, Token: {s[1]}")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_sessions()
