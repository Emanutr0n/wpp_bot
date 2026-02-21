import sqlite3

conn = sqlite3.connect("database/tenants/cafeteria.db")  # ajusta la ruta si es necesario
cursor = conn.cursor()

# Borrar datos
cursor.execute("DELETE FROM order_items;")
cursor.execute("DELETE FROM orders;")

conn.commit()
conn.close()

print("Base de datos limpiada correctamente.")
