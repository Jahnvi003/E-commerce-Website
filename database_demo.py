import sqlite3

conn = sqlite3.connect("fluffpup.db")
row = conn.execute("select * from DOGS").fetchone()
for i in row:
    print(row[i])