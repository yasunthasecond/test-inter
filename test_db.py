import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()
db_url = os.getenv("SUPABASE_DB_URL")
print(f"Connecting to {db_url}...")
try:
    conn = psycopg2.connect(db_url, connect_timeout=5)
    print("Success!")
    conn.close()
except Exception as e:
    print(f"Failed: {e}")
