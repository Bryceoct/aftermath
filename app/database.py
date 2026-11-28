import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "aftermath.db"


def get_connection(database_path=DATABASE_PATH):
    return sqlite3.connect(database_path)


def initialize_database(database_path=DATABASE_PATH):

    connection = get_connection(database_path)
    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY,
                service TEXT NOT NULL,
                message TEXT NOT NULL,
                severity TEXT NOT NULL CHECK (severity IN ('INFO', 'WARNING', 'ERROR')),
                timestamp TEXT NOT NULL
                )""")
        connection.commit()

    finally:
        connection.close()
