import psycopg2
import time
import os
from dotenv import load_dotenv

load_dotenv()

# The password needs to have the %40 for psycopg2 URI parsing, but wait, the password is just Yasuntha2008@
password = "Yasuntha2008%40"
tenant = "xqyeupltceooanygvgjh"

regions = [
    "ap-south-1",
    "us-east-1", "us-east-2", "us-west-1", "us-west-2",
    "eu-central-1", "eu-west-1", "eu-west-2", "eu-west-3",
    "ap-southeast-1", "ap-southeast-2", "ap-northeast-1", "ap-northeast-2",
    "sa-east-1", "ca-central-1"
]

print("Starting region scan for pooler...")
for region in regions:
    pooler_host = f"aws-0-{region}.pooler.supabase.com"
    db_url = f"postgresql://postgres.{tenant}:{password}@{pooler_host}:6543/postgres"
    print(f"Testing {pooler_host}...")
    try:
        conn = psycopg2.connect(db_url, connect_timeout=2)
        print(f"\nSUCCESS! Found working URL:")
        print(db_url)
        conn.close()
        # Save to .env
        with open('.env', 'r') as f:
            lines = f.readlines()
        with open('.env', 'w') as f:
            for line in lines:
                if line.startswith('SUPABASE_DB_URL='):
                    f.write(f"SUPABASE_DB_URL={db_url}\n")
                else:
                    f.write(line)
        break
    except Exception as e:
        pass
print("Scan complete.")
