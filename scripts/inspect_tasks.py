
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def check_tasks_schema():
    if not DATABASE_URL:
        print("DATABASE_URL not found")
        return

    try:
        conn = psycopg2.connect(DATABASE_URL, sslmode='require' if 'neon.tech' in DATABASE_URL else 'prefer')
        cur = conn.cursor()
        
        print("Checking columns for 'tasks' table:")
        cur.execute("""
            SELECT column_name, data_type 
            FROM information_schema.columns 
            WHERE table_name = 'tasks'
        """)
        columns = cur.fetchall()
        for col in columns:
            print(f"- {col[0]} ({col[1]})")
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_tasks_schema()
