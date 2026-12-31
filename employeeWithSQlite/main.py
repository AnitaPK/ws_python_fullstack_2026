import sqlite3

connection = sqlite3.connect("employee.db")

cursor = connection.cursor()

def createTable():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        department TEXT,
        salary REAL
    )
    """)

    connection.commit()
    print("Employee table created succesfully...")

def addNewEmp():
    cursor.execute("""
    INSERT INTO employees (name, department, salary)
    values (?,?,?)
    """, ("Riya", "HR",10000))
    connection.commit()
    print("Employee added successfully...")

def getAllEmp():
    cursor.execute("select * from employees")
    data = cursor.fetchall()

    for em in data:
        print(em)

def getEmpById():
    cursor.execute("select * from employees where id = ?", (2,))
    getSingleEmp = cursor.fetchone()

    print(getSingleEmp)

def updateEmp():
    id=3
    name="Pooja"
    salary = 30000
    department = "Finance"
    cursor.execute("""update employees 
    set name = ?, salary =? ,department = ?
     where id = ? 
     """,(name,salary,department,id))
    connection.commit()
    print("Employee updated successfully...")

def deleteEmp():
    ID = 5
    cursor.execute('delete from employees where id = ?', (ID,))
    connection.commit()
    print("Employee Deleted Successfully")

# updateEmp()

getAllEmp()


while(True):
    print

cursor.close()
connection.close()
