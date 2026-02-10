import sqlite3

from pathlib import Path

DATABASE_PATH = Path("app.db")

def get_connections () -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_database() -> None:
    connection = get_connections()
    cursor = connection.cursor()

    cursor.execute(""" CREATE TABLE IF NOT EXISTS users(
                   id INTEGER PRIMARY KEY,
                   name TEXT NOT NULL,
                   email TEXT NOT NULL UNIQUE)""")
    
    connection.commit()
    connection.close()