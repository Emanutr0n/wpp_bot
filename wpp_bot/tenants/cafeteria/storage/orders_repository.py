import logging
from database.database_manager import DatabaseManager
from datetime import datetime


logger = logging.getLogger(__name__)


class OrdersRepository:

    def __init__(self):
        self.db_manager = DatabaseManager("cafeteria")

    def init_tables(self):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id TEXT NOT NULL,
                total REAL NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                product_name TEXT NOT NULL,
                price REAL NOT NULL,
                FOREIGN KEY(order_id) REFERENCES orders(id)
            )
        """)

        conn.commit()
        conn.close()

    def save(self, customer_id: str, products: list):
        conn = self.db_manager.get_connection()

        try:
            cursor = conn.cursor()

            total = sum(p["price"] for p in products)
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute(
                """
                INSERT INTO orders (customer_id, total, created_at)
                VALUES (?, ?, ?)
                """,
                (customer_id, total, created_at)
            )

            order_id = cursor.lastrowid

            for product in products:
                cursor.execute(
                    """
                    INSERT INTO order_items (order_id, product_name, price)
                    VALUES (?, ?, ?)
                    """,
                    (order_id, product["name"], product["price"])
                )

            conn.commit()

            logger.info(f"Pedido guardado correctamente. ID={order_id}")
            return order_id

        except Exception as e:
            conn.rollback()
            logger.error(f"Error guardando pedido: {e}")
            raise

        finally:
            conn.close()
