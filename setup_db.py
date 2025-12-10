import sqlite3


conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()


cursor.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, name TEXT, country TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS products (product_id INTEGER PRIMARY KEY, name TEXT, category TEXT, price REAL)")
cursor.execute("CREATE TABLE IF NOT EXISTS orders (order_id INTEGER PRIMARY KEY, user_id INTEGER, product_id INTEGER, quantity INTEGER)")


cursor.executemany("INSERT INTO users VALUES (?, ?, ?)", [(1, 'Alice', 'USA'), (2, 'Bob', 'Canada')])
cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", [(101, 'Laptop', 'Tech', 1200), (102, 'Coffee', 'Food', 20)])
cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [(1001, 1, 101, 1), (1002, 2, 102, 5)])

conn.commit()
conn.close()
print("✅ Database created: ecommerce.db")