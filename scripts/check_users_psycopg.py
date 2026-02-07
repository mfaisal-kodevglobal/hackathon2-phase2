
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def check_users():
    if not DATABASE_URL:
        print("DATABASE_URL not found")
        return

    try:
        conn = psycopg2.connect(DATABASE_URL, sslmode='require' if 'neon.tech' in DATABASE_URL else 'prefer')
        cur = conn.cursor()
        cur.execute('SELECT id, email, name FROM "user"')
        users = cur.fetchall()
        print(f"Users found: {len(users)}")
        for u in users:
            print(f"ID: {u[0]}, Email: {u[1]}, Name: {u[2]}")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_users()
