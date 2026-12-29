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

# import sqlite3

# connection = sqlite3.connect("employees.db") #connection is Variable that stores the database connection 

# cursor = connection.cursor() #A cursor is an object used to execute SQL queries and retrieve their results.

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

# connection.commit() #It commits the changes made to the database, ensuring that the inserted data is saved.     

# cursor.execute("SELECT * FROM employees") #It executes a SQL query to retrieve all records from the employees table.    

# employees = cursor.fetchall() #It fetches all the rows returned by the previous query and stores them in the employees variable.

# for employee in employees:
#     print(employee) #It prints each employee record to the console.     

# connection.close() #It closes the database connection, releasing any resources associated with it.


# import sqlite3
# from pathlib import Path

# # Project root directory
# BASE_DIR = Path(__file__).resolve().parent.parent

# # Database file location
# DATABASE_PATH = BASE_DIR / "employees.db"


# def get_connection():
#     connection = sqlite3.connect(DATABASE_PATH)

#     # Return rows as dictionary-like objects
#     connection.row_factory = sqlite3.Row

#     return connection


# def create_table():
#     connection = get_connection()

#     try:
#         cursor = connection.cursor()

#         cursor.execute("""
#             CREATE TABLE IF NOT EXISTS employees (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 name TEXT NOT NULL,
#                 email TEXT NOT NULL,
#                 department TEXT NOT NULL,
#                 salary REAL NOT NULL
#             )
#         """)

#         connection.commit()

#     finally:
#         connection.close()


import sqlite3
from pathlib import Path

# Find project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database file path
DATABASE_PATH = BASE_DIR / "employees.db"


# Create database connection
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def create_table():
     connection = get_connection()
     try:
          cursor = connection.cursor()

          cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)
     finally:
          connection.close()

