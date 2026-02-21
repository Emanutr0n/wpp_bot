import sqlite3
from typing import Optional


class HelpRequestsRepository:

    def __init__(self, db_path: str = "database.db"):
        self.db_path = db_path
        self._create_table()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        with self._get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS help_requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    tenant TEXT NOT NULL,
                    status TEXT DEFAULT 'PENDING',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def create_help_request(self, user_id: str, tenant: str):
        with self._get_connection() as conn:
            conn.execute("""
                INSERT INTO help_requests (user_id, tenant)
                VALUES (?, ?)
            """, (user_id, tenant))

    def mark_as_resolved(self, request_id: int):
        with self._get_connection() as conn:
            conn.execute("""
                UPDATE help_requests
                SET status = 'RESOLVED'
                WHERE id = ?
            """, (request_id,))