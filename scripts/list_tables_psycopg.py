
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def list_tables():
    if not DATABASE_URL:
        print("DATABASE_URL not found")
        return

    # Basic masking for safety
    masked_url = DATABASE_URL.split('@')[-1] if '@' in DATABASE_URL else "URL provided"
    print(f"Connecting to: ...@{masked_url}")

    try:
        conn = psycopg2.connect(DATABASE_URL, sslmode='require' if 'neon.tech' in DATABASE_URL else 'prefer')
        cur = conn.cursor()
        cur.execute("SELECT tablename FROM pg_catalog.pg_tables WHERE schemaname = 'public'")
        tables = cur.fetchall()
        if not tables:
            print("No tables found in public schema.")
        else:
            print("Tables found:")
            for table in tables:
                print(f"- {table[0]}")
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error listing tables: {e}")

if __name__ == "__main__":
    list_tables()
