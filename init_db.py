import sqlite3

conn = sqlite3.connect('database.db')

conn.execute('''
CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    cantidad INTEGER NOT NULL
)
''')

productos = [
    ('Laptop', 10),
    ('Mouse', 25),
    ('Teclado', 15),
    ('Monitor', 8),
    ('Impresora', 5)
]

conn.executemany(
    'INSERT INTO productos(nombre,cantidad) VALUES (?,?)',
    productos
)

conn.commit()
conn.close()

print("Base de datos creada correctamente")
