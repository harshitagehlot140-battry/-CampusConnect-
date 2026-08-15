"""
init_db.py
Initializes the SQLite database (campus.db) using schema.sql
Run this once before starting the app: python init_db.py
"""
import sqlite3
import os

DB_NAME = "campus.db"
SCHEMA_FILE = "schema.sql"

def init_db():
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        print(f"[INFO] Old database '{DB_NAME}' removed.")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    with open(SCHEMA_FILE, "r") as f:
        sql_script = f.read()

    cursor.executescript(sql_script)
    conn.commit()
    conn.close()
    print(f"[SUCCESS] Database '{DB_NAME}' created and seeded successfully.")

if __name__ == "__main__":
    init_db()
