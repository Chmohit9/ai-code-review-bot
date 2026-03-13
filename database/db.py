import sqlite3

DB_NAME = "analysis.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn


def init_db():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS reports(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        repo TEXT,
        pr INTEGER,
        score REAL,
        issues INTEGER
    )
    """)

    conn.commit()
    conn.close()