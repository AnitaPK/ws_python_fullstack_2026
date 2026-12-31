# file = open("employee.txt", "r")

# with open("employee.txt","r") as file: 
#     data = file.read()

# print(data)

import json
def add_employee():
    try:
        with open("employee.json", "r") as file:
            employees = json.load(file)
            print(employees,"eeeeeeee")
    except FileNotFoundError:
        employees = []
    isIDExists = False
    ID = int(input("Enter employee ID : "))
    # print(employees)
    for emp in employees:
        if emp['id'] == ID :
            print("ID already exists...")
            isIDExists = True
            return
    if(not isIDExists):
        newID = int(input("Re Enter employee ID : "))
        name = input("Enter Name : ")
        dept = input("Entyer Department : ")
        salary = int(input("Enter Salary : "))
    
    new_emp = {
        "id":newID,
        "name": name,
            "department": dept,
        "salary":salary
        }
    employees.append(new_emp)
    # convertToJSON = json.dump(employees)

    with open("employee.json", "w") as file:
        json.dump(employees, file, indent=4)
        print("Employee saved successfully...")

def display_employees():
    try:
        with open("employee.json", "r") as file:
            employees = json.load(file)
            print("========= Employee Details =======")
            for emp in employees:
                print("--------", emp["id"] ,"---------")
                print("Employye Name", emp["name"])
                print("Employye Department", emp["department"])
                print("Employye Salary", emp["salary"])

    except FileNotFoundError:
        print("Data Not Available")

def update_employee():
    try:
        with open("employee.json", "r") as file:
            employees = json.load(file)
            print(employees,"eeeeeeee")
    except FileNotFoundError:
        print("Data not available")
    ID = int(input("Enter employee ID : "))
    for emp in employees:
        if emp['id'] != ID :
            print("ID does not exists...")
        else:
            name = input("Enter updated name")
            dept = input("Enter updated department")
            dept = input("Enter updated salary")
            emp['name'] = name
            emp['department'] = dept
            emp['salary'] = salary
        
     with open("employee.json", "w") as file:
        json.dump(employees, file, indent=4)
        print("Employee updated successfully...")


def delete_employee():
    try:
        with open("employee.json", "r") as file:
            employees = json.load(file)
            print(employees,"eeeeeeee")
    except FileNotFoundError:
        print("Data not available")
    ID = int(input("Enter employee ID : "))
    for emp in employees:
        if emp['id'] != ID :
            print("ID does not exists...")
        else:
            employees.remove(emp)


# add_employee()
# display_employees()
#delete_employee()
#update_employee()

