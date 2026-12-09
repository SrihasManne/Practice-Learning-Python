import sqlite3
connection = sqlite3.connect('mydatabase.db')
cursor = connection.cursor()

cursor.execute('CREATE TABLE USERS (id INTEGER PRIMARY KEY, name TEXT)')
cursor.execute("INSERT INTO users (name) VALUES ('Alice')")
connection.commit()

cursor.execute('SELECT * FROM users')
print(cursor.fetchall())

connection.close()