import psycopg2
import os
import time

# Wait for DB to be ready
time.sleep(3)

conn = psycopg2.connect(
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    host="db",
    port=5432
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cur.execute("""
INSERT INTO users (name)
VALUES ('Manoj'), ('Kumar')
ON CONFLICT DO NOTHING;
""")

conn.commit()
cur.close()
conn.close()
