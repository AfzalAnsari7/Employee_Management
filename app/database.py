# import sqlite3

# connection = sqlite3.connect("employees.db")
# cursor = connection.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS employees (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     email TEXT NOT NULL,
#     department TEXT NOT NULL,
#     salary REAL NOT NULL
# )
# """)

# cursor.execute("""
# INSERT INTO employees (name, email, department, salary)
# VALUES (?, ?, ?, ?)
# """, ("Afzal", "afzal@example.com", "IT", 35000))

# connection.commit()

# cursor.execute("SELECT * FROM employees")

# employees = cursor.fetchall()

# for employee in employees:
#     print(employee)

# connection.close()

import sqlite3t321  2;[]]=-0983q2   1``

connection = sqlite3.connect("employees.db") #connection is Variable that stores the database connection 

cursor = connection.cursor() #A cursor is an object used to execute SQL queries and retrieve their results.

curson.execute("""
CREATE TABLE IF NOT EXISTS employees (
