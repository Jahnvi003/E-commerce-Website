import sqlite3
con = sqlite3.connect("venv/dog_tables.db")
# con.execute("Create table DOGS_INFO(ID INTEGER  PRIMARY KEY, NAME TEXT, TYPE TEXT, AGE INTEGER, WEIGHT [lbs] INTEGER)")
con.execute("drop table DOGS_INFO")
# variables
# request
# connect
