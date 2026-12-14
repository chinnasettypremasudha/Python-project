import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent / "students.db"
def connect_db():
    return sqlite3.connect(DB_PATH)
def create_table():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                marks INTEGER NOT NULL CHECK(marks BETWEEN 0 AND 100)
            )
        """)
create_table()
