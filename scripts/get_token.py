
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def get_session_token():
    if not DATABASE_URL:
        print("DATABASE_URL not found")
        return

    try:
        conn = psycopg2.connect(DATABASE_URL, sslmode='require' if 'neon.tech' in DATABASE_URL else 'prefer')
        cur = conn.cursor()
        cur.execute("SELECT token FROM \"session\" ORDER BY \"createdAt\" DESC LIMIT 1")
        token = cur.fetchone()[0]
        print(token)
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    get_session_token()
