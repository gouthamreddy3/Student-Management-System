import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = Path(
    os.getenv("DATABASE_PATH", str(BASE_DIR / "student_management.db"))
)

SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
            connection.executescript(file.read())

        connection.commit()
        print("Database initialized successfully!")

    finally:
        connection.close()
