import os
import sqlite3
from pathlib import Path

APP_DIR = Path.home() / "EduLeadPro"
DB_PATH = APP_DIR / "edulead.db"


class DatabaseManager:

    def __init__(self):
        self.ensure_directory()
        self.conn = sqlite3.connect(DB_PATH)
        self.create_tables()

    def ensure_directory(self):
        if not APP_DIR.exists():
            APP_DIR.mkdir(parents=True)

    def create_tables(self):
        cursor = self.conn.cursor()

        # Users Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT
        )
        """)

        # Leads Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT,
            source TEXT,
            status TEXT DEFAULT 'New',
            priority TEXT DEFAULT 'Cold',
            counselor TEXT,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.commit()

    def get_connection(self):
        return self.conn
