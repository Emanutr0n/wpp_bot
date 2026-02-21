import json
import logging
from datetime import datetime
from database.database_manager import DatabaseManager

logger = logging.getLogger(__name__)


class SessionsRepository:

    def __init__(self):
        # Usamos la misma DB "cafeteria" para mantener consistencia
        self.db_manager = DatabaseManager("cafeteria")

    def init_tables(self):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                user_id TEXT PRIMARY KEY,
                state TEXT NOT NULL,
                order_data TEXT,
                updated_at TEXT NOT NULL
            )
        """)

        conn.commit()
        conn.close()

    def save_session(self, user_id: str, state: str, order_data: dict):
        conn = self.db_manager.get_connection()

        try:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO sessions (user_id, state, order_data, updated_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    state = excluded.state,
                    order_data = excluded.order_data,
                    updated_at = excluded.updated_at
            """, (
                user_id,
                state,
                json.dumps(order_data),
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

            conn.commit()

        except Exception as e:
            conn.rollback()
            logger.error(f"Error guardando sesión: {e}")
            raise

        finally:
            conn.close()

    def get_session(self, user_id: str):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT state, order_data, updated_at
            FROM sessions
            WHERE user_id = ?
        """, (user_id,))

        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        state, order_data, updated_at = row

        return {
            "state": state,
            "order_data": json.loads(order_data) if order_data else {},
            "updated_at": updated_at
        }

    def delete_session(self, user_id: str):
        conn = self.db_manager.get_connection()

        try:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM sessions WHERE user_id = ?",
                (user_id,)
            )
            conn.commit()
        finally:
            conn.close()