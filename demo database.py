import sqlite3

# conn = sqlite3.connect("demo_database.db")
# conn.execute("Create table users1(ID INTEGER, NAME TEXT NOT NULL, AGE INT)")
# conn.execute("insert into users(ID,NAME,AGE) values(12,'abc',23)")
# conn.commit()

# conn1 = sqlite3.connect("Stock.db")
conn1.execute("Create table Stock5(ID INTEGER PRIMARY KEY AUTOINCREMENT, ITEM TEXT NOT NULL, QUANTITY INTEGER, PRICE INTEGER)")

# conn1.execute("insert into Stock(ID, ITEM, QUANTITY, PRICE) values(1,'A',12,60)")
# conn1.commit()

conn = sqlite3.connect("fluffpup.db")
row = conn.execute("select * from admin_login").fetchone()
print(f"Data is: {row[0]}")

