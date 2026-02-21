import sqlite3

conn = sqlite3.connect("database/tenants/cafeteria.db")  # ajusta si tu ruta es diferente
cursor = conn.cursor()

print("\n--- ORDERS ---")
cursor.execute("SELECT * FROM orders")
orders = cursor.fetchall()
for row in orders:
    print(row)

print("\n--- ORDER ITEMS ---")
cursor.execute("SELECT * FROM order_items")
items = cursor.fetchall()
for row in items:
    print(row)

conn.close()