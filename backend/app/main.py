# cd /Users/afzalansari/employee_management

# # 1. Exclude files that shouldn't be uploaded
# printf "venv/\n__pycache__/\n*.pyc\nemployees.db\n.env\n.DS_Store\n" > .gitignore

# # 2. Create the local repo and commit
# git init
# git add .
# git status          # check the list: you should not see venv or employees.db
# git commit -m "Initial commit"

# # 3. Connect to GitHub and push
# git branch -M main
# git remote add origin https://github.com/AfzalAnsari7/Employee_Management.git
# git push -u origin main



# from fastapi import FastAPI  #import FastAPI class from fastapi module
# from pydantic import BaseModel #import BaseModel class from pydantic module. BaseModel is used to define data models for request and response bodies in FastAPI.

# app = FastAPI(title="Employee Management API") #creating an instance of FastAPI class and assigning it to the variable app. The title parameter is used to set the title of the API documentation.

# @app.get("/health") #decorator that defines a GET endpoint at the path /health. When a GET request is made to this endpoint, the function below will be executed.

# def health_check(): #function that will be executed when a GET request is made to the /health endpoint. It returns a dictionary with a message indicating that the API is healthy.
#     return {"message": "API is healthy"}    

# @app.get("/employees")  #decorator that defines a GET endpoint at the root path /. When a GET request is made to this endpoint, the function below will be executed.

# def get_employees():  #function that will be executed when a GET request is made to the /employees endpoint. It returns a list of employee names.
#     employees = ["John Doe", "Jane Smith", "Alice Johnson"]  #list of employee names
#     return {"employees": employees}  #returning the list of employee names as a dictionary with the key "employees" 

# @app.post("/employees") #decorator that defines a POST endpoint at the path /employees. When a POST request is made to this endpoint, the function below will be executed.


# class Employee(BaseModel): #class that defines the data model for an employee. It inherits from BaseModel, which allows FastAPI to automatically validate and serialize the data. The class has four attributes: name, email, department, and salary, each with their respective data types.
#     name: str
#     email: str
#     department: str
#     salary: float

# def create_employee(employee: Employee):#function that will be executed when a POST request is made to the /employees endpoint. It takes an Employee object as a parameter and returns a dictionary with a message indicating that an employee has been created successfully.
#     return {
#         "message": "Employee created successfully"
#     }


# from fastapi import FastAPI  ,HTTPException #Used to create our backend application, define API endpoints, receive HTTP requests and send responses and handle HTTP exceptions. For example, if an employee with a given ID is not found, an HTTPException can be raised with a 404 status code.
# from pydantic import BaseModel #Used to define data structures and validate incoming data. For example, employee name must be a string and salary must be a number.

# app = FastAPI(title="Employee Management API") #It creates a FastAPI application object and stores it in the variable app.

# class Employee(BaseModel):
#     name: str
#     email: str
#     department: str
#     salary: float

# class EmployeeUpdate(BaseModel):
#     name: str | None = None
#     email: str | None = None
#     department: str | None = None
#     salary: float | None = None


# employees1 = [
#     {"id": 1, "name": "Afzal", "salary": 35000},
#     {"id": 2, "name": "Rahul", "salary": 25000},
#     {"id": 3, "name": "Neha", "salary": 30000}
# ]
#  #It initializes an empty list called employees to store employee data.

#  # It defines a GET endpoint at the path /employees. When a GET request is made to this endpoint, the function below will be executed ->  It defines a GET endpoint at the path /employees/{employee_id}. When a GET request is made to this endpoint, the function below will be executed.
# @app.get("/employees/{employee_id}")
# def get_employee(employee_id: int):
#     for employee in employees1:
#         if employee["id"] == employee_id:
#             return employee

#     raise HTTPException(
#         status_code=404,
#         detail="Employee not found"
#     )        
    
# @app.post("/employees")
# def create_employee(employee: Employee):
#     employee_data = employee.model_dump()
#     employee_data["id"] = len(employees1) + 1
#     employees.append(employee_data)

#     return {
#         "message": "Employee created successfully",
#         "employee": employee_data
#     }

# @app.patch("/employees/{employee_id}")
# def employee_update(employee_id: int, employee_update: EmployeeUpdate):
#     for employee in employees:
#         if employee["id"] == employee_id:
#             update_data = employee_update.model_dump(exclude_unset=True)
#             employee.update(update_data)
#             return {
#                 "message": "Employee updated successfully",
#                 "employee": employee
#             }

#     raise HTTPException(
#         status_code=404,
#         detail="Employee not found"
#     )

# @app.delete("/employees/{employee_id}")
# def delete_employee(employee_id: int):
#     for employee in employees1:
#         if employee["id"] == employee_id:
#             employees1.remove(employee)
#             return {
#                 "message": "Employee deleted successfully"              
#             }
#     raise HTTPException(
#         status_code=404,
#         detail="Employee not found"
#     )  

# Exercise 1: Create a complete Employee API

# Your task:
# 1. Create an employee using POST.
# 2. Get all employees.
# 3. Get one employee using their ID.
# 4. Update their salary using PATCH.
# 5. Delete that employee using DELETE.
# 6. Try getting that deleted employee again. It should return 404.
# Use Swagger (/docs) to test each operation


# from fastapi import FastAPI, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel
# from app.database import get_connection, create_table


# # Create FastAPI application
# app = FastAPI(title="Employee Management API")


# # CORS Middleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


# # Create database table
# create_table()


# # Employee model for creating employees
# class Employee(BaseModel):
#     name: str
#     email: str
#     department: str
#     salary: float


# # Employee model for updating employees
# class EmployeeUpdate(BaseModel):
#     name: str | None = None
#     email: str | None = None
#     department: str | None = None
#     salary: float | None = None


# # CREATE EMPLOYEE
# @app.post("/employees")
# def create_employee(employee: Employee):

#     connection = get_connection()

#     try:
#         cursor = connection.cursor()

#         cursor.execute("""
#             INSERT INTO employees (name, email, department, salary)
#             VALUES (?, ?, ?, ?)
#         """, (
#             employee.name,
#             employee.email,
#             employee.department,
#             employee.salary
#         ))

#         connection.commit()

#         employee_id = cursor.lastrowid

#         return {
#             "message": "Employee created successfully",
#             "employee": {
#                 "id": employee_id,
#                 **employee.model_dump()
#             }
#         }

#     finally:
#         connection.close()


# # GET ALL EMPLOYEES
# @app.get("/employees")
# def get_employees():

#     connection = get_connection()

#     try:
#         cursor = connection.cursor()

#         cursor.execute("SELECT * FROM employees")

#         employees = cursor.fetchall()

#         return {
#             "employees": [
#                 dict(employee) for employee in employees
#             ]
#         }

#     finally:
#         connection.close()


# # GET SINGLE EMPLOYEE
# @app.get("/employees/{employee_id}")
# def get_employee(employee_id: int):

#     connection = get_connection()

#     try:
#         cursor = connection.cursor()

#         cursor.execute(
#             "SELECT * FROM employees WHERE id = ?",
#             (employee_id,)
#         )

#         employee = cursor.fetchone()

#         if employee is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Employee not found"
#             )

#         return dict(employee)

#     finally:
#         connection.close()


# # UPDATE EMPLOYEE
# @app.patch("/employees/{employee_id}")
# def update_employee(
#     employee_id: int,
#     employee_update: EmployeeUpdate
# ):

#     update_data = employee_update.model_dump(
#         exclude_unset=True
#     )

#     if not update_data:
#         raise HTTPException(
#             status_code=400,
#             detail="No fields provided for update"
#         )

#     connection = get_connection()

#     try:
#         cursor = connection.cursor()

#         cursor.execute(
#             "SELECT * FROM employees WHERE id = ?",
#             (employee_id,)
#         )

#         employee = cursor.fetchone()

#         if employee is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Employee not found"
#             )

#         columns = ", ".join(
#             f"{column} = ?" for column in update_data
#         )

#         values = list(update_data.values())
#         values.append(employee_id)

#         cursor.execute(
#             f"UPDATE employees SET {columns} WHERE id = ?",
#             values
#         )

#         connection.commit()

#         cursor.execute(
#             "SELECT * FROM employees WHERE id = ?",
#             (employee_id,)
#         )

#         updated_employee = cursor.fetchone()

#         return {
#             "message": "Employee updated successfully",
#             "employee": dict(updated_employee)
#         }

#     finally:
#         connection.close()


# # DELETE EMPLOYEE
# @app.delete("/employees/{employee_id}")
# def delete_employee(employee_id: int):

#     connection = get_connection()

#     try:
#         cursor = connection.cursor()

#         cursor.execute(
#             "SELECT * FROM employees WHERE id = ?",
#             (employee_id,)
#         )

#         employee = cursor.fetchone()

#         if employee is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Employee not found"
#             )

#         cursor.execute(
#             "DELETE FROM employees WHERE id = ?",
#             (employee_id,)
#         )

#         connection.commit()

#         return {
#             "message": "Employee deleted successfully"
#         }

#     finally:
#         connection.close()

from fastapi import FastAPI,HTTPException
from app.database import get_connection
from pydantic import BaseModel


# Create FastAPI application
app = FastAPI() #create fast api application 


#create test endpoints
@app.get("/db-test") #create endpoints
def test_database_connection():
    connection = get_connection()
    try:
        return{
            "message": "Database connection successful!"
        }
    finally:
        connection.close()



#get all employee list
@app.get("/list_employees")
def get_employee():
    connection = get_connection()
    
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM employees")

        employees = cursor.fetchall()

        if not employees:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return{
            "message":"Fetch Suggesfully",
            "employees":[
                employee for employee in employees
            ]
        }


    finally:
        connection.close()

# Step 2: Your exercise
# Add a new endpoint in main.py.

# Requirements:
# 1. Route: /employees/{employee_id}
# 2. Receive employee_id as a parameter.
# 3. Use get_connection().
# 4. Execute the SQL query using WHERE id = ?.
# 5. Use fetchone().
# 6. If employee doesn't exist, return 404.
# 7. Return the employee as a dictionary.
# 8. Close connection in finally.

#get employee by their ID
@app.get("/employee_list/{employee_id}")
def get_employee_id(employee_id:int):
    connection = get_connection()

    try:
        cursor= connection.cursor()
        cursor.execute("SELECT * FROM employees WHERE salary = ? and id = ?",(employee_id,))
        employee = cursor.fetchone()
        if not employee:
            raise HTTPException(
                status_code = 404,
                detail="Employee not found"
            )
        return{
            "message":f"Employee Found at ID - {employee_id}",
            "employee- Name":employee
        }
    finally:
        connection.close()


#update employee
class EmployeeUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    department: str | None = None
    salary: float | None = None

@app.patch("/update_employee/{id}")
def employee_update(id:int,employee:EmployeeUpdate):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM employees WHERE id = ? ",(id,))

        existing_employee = cursor.fetchone()

        if not existing_employee:
            raise HTTPException(
                status_code = 404,
                detail = "Employee Not Found")

        update_data = employee.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
            )

        fields =",".join(
            f"{key} = ?" for key in update_data
            )
        
        values = list(update_data.values())
        values.append(id)

        cursor.execute(
            f"UPDATE employees SET {fields} WHERE id = ?",values
        )
        
        connection.commit()

        cursor.execute("SELECT * FROM employees WHERE id = ?",(id,)
)
        updated_employee = cursor.fetchone()

        return {
        "message": "Employee updated successfully",
        "data": dict(updated_employee)
        }
    finally:
        connection.close()


#create employee
# Your POST endpoint — now assemble it
# Put together the pieces you've learned:
# 1. Open database connection.
# 2. Create cursor.
# 3. Execute INSERT.
# 4. Commit.
# 5. Get the new ID using cursor.lastrowid.
# 6. Fetch the inserted employee.
# 7. Return the employee as a dictionary.
# 8. Close connection in finally.

# ASGI = Asynchronous Server Gateway Interface.-> To define communication between an ASGI server such as Uvicorn and a Python web application such as FastAPI.

# Complete HTTP request flow in FastAPI
# 1. Swagger
   
#    Sends an HTTP POST request with JSON data.
# 2. Uvicorn
   
#    Receives the HTTP request.
# 3. ASGI
   
#    Defines how Uvicorn communicates with FastAPI.
# 4. FastAPI
   
#    Matches the route and validates the JSON using Pydantic.
# 5. Pydantic
   
#    Creates the CreateEmployee object.
# 6. Your function
   
#    FastAPI invokes create_employee(employee).
# 7. SQLite
   
#    Your function executes the INSERT query.

class CreateEmployee(BaseModel):
    name: str
    email: str
    department: str
    salary: float 

@app.post("/Create_Employee")
def create_employee(employee:CreateEmployee):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
        """INSERT INTO employees (name,email,department,salary)
        VALUES(?,?,?,?)""",(employee.name,employee.email,employee.department,employee.salary)
        )

        connection.commit()

        employee_id = cursor.lastrowid

        cursor.execute("SELECT * FROM employees WHERE id = ?",(employee_id,))
        created_employee =cursor.fetchone()

        cursor.execute("SELECT * FROM employees")
        employee_list =cursor.fetchall()

        return{
            "message":"Employee Create Successfully",
            "employee_id":dict(created_employee),
            "employee_list":[dict(emp) for emp in employee_list]
        }
    finally:
        connection.close()





#delete employee

@app.delete("/delete_employee/{id}")
def delete_employee(id:int):
    connection = get_connection()
    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM employees WHERE id = ?",(id,))

        is_employee_exist = cursor.fetchone()

        if not is_employee_exist:
            raise HTTPException(
                status_code = 404,
                detail = "Requesting Employee Not Found In Database"
            )

        cursor.execute("DELETE FROM employees WHERE id = ?",(id,))

        connection.commit()
        cursor.execute("SELECT * FROM employees")
        remaining_employees = cursor.fetchall()

        return{
            "Delete Message":"Delete Successfully",
            "Employee":dict(is_employee_exist),
            "Message":"Left employee list below",
            "Remaining Employee List":[dict(emp) for emp in remaining_employees]
        }
    finally:
        connection.close()



# PUT — Full employee update
class EmployeeUpdatePUT(BaseModel):
    name: str
    email: str
    department:str
    salary:float

@app.put("/replace_employee_data/{emp_id}")
def update_employee_data(emp_id:int,employee:EmployeeUpdatePUT):
    connection = get_connection()
    try:

        cursor = connection.cursor()
        cursor.execute("SELECT * FROM employees WHERE id = ?",(emp_id,))
        request_emp = cursor.fetchone()

        if not request_emp:
            raise HTTPException(
                status_code=404,
                detail ="Requested Employee Not Found",   
            )
        
        cursor.execute("""
            UPDATE employees
            SET name = ?, email = ?, department = ?, salary = ?
            WHERE id = ?
            """,(employee.name,employee.email,employee.department,employee.salary,emp_id)
            )
        
        connection.commit()

        cursor.execute("SELECT * FROM employees WHERE id=?",(emp_id,))
        updated_employee= cursor.fetchone()
        return{
            "updated message":"Requested Employee Updated",
            "employee":updated_employee
        }
    finally:
        connection.close()
