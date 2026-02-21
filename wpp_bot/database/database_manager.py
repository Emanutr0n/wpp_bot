import sqlite3
from pathlib import Path


class DatabaseManager:
    def __init__(self, tenant_name: str):
        """
        tenant_name ejemplo: 'cafeteria'
        """
        self.tenant_name = tenant_name
        self.base_path = Path(__file__).parent / "tenants"
        self.base_path.mkdir(exist_ok=True)

        self.db_path = self.base_path / f"{tenant_name}.db"

    def get_connection(self):
        """
        Devuelve una conexión SQLite al tenant correspondiente
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
