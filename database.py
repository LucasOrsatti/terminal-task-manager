import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).parent / "db" / "tasks.db"


def get_connection():
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            completed_at TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS migrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            migration TEXT UNIQUE
        )
    """)
    cursor.execute("SELECT migration FROM migrations WHERE migration = 'add_completed_at'")
    if not cursor.fetchone():
        cursor.execute("PRAGMA table_info(tasks)")
        columns = [col[1] for col in cursor.fetchall()]
        if 'completed_at' not in columns:
            cursor.execute("ALTER TABLE tasks ADD COLUMN completed_at TIMESTAMP")
        cursor.execute("INSERT INTO migrations (migration) VALUES ('add_completed_at')")
    conn.commit()
    conn.close()