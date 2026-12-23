import json

employee = {
    "id": 101,
    "name": "Rahul",
    "department": "IT",
    "salary": 45000
}
print(employee)
json_employee = json.dumps(employee)

print(json_employee)
print(type(json_employee))

employee_data = json.loads(json_employee)
print(employee_data)
print(type(employee_data))
