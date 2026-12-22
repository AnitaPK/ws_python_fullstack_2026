# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self._department = "IT"
#         self.__salary = salary
#     def get_salary(self):
#         return self.__salary
#     def set_salary(self, salary):
#         if salary > 0:
#             self.__salary = salary
#             print("Salary updated successfully")
#         else:
#             print("Invalid salary")
#     @property
#     def salary(self):
#         return self.__salary

#     @salary.setter
#     def salary(self, value):
#         if value <= 0:
#             raise ValueError("Salary must be greater than zero")
#         self.__salary = value


# emp_rahul = Employee("Rahul", 50000)
# print(emp_rahul.name)
# print(emp_rahul._department)
# # print(emp_rahul.__salary)  # AttributeError
# print(emp_rahul.get_salary())

# emp_rahul.set_salary(100000)
# print(emp_rahul.get_salary())

# emp_rahul.salary = 200000
# print(emp_rahul.salary)


class Employee:
    def __init__(self, emp_id, name, salary, department):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.__salary = 0
        self.salary = salary
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Salary must be numeric")
        if value <= 0:
            raise ValueError("Salary must be positive")
        self.__salary = value
    def display_employee(self):
        print("\nEmployee Details")
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)
    def calculate_bonus(self):
        return 5000


emp_Rahul = Employee(101,"Rahul", 9000, "IT")
emp_Rahul.display_employee()
# emp_Rahul.salary = "rtyuio"
# emp_Rahul.display_employee()
# emp_Rahul.salary = -9876543
# emp_Rahul.display_employee()
# emp_Rahul.salary = 10000
emp_Rahul.display_employee()

class Manager(Employee):
    def __init__(self, emp_id, name, salary,department, team_size):
        super().__init__(emp_id, name,salary,department)
        self.team_size = team_size
    def display_team_size(self):
        print("Team Size:", self.team_size)
    def calculate_bonus(self):
        return 15000

manager_Pooja = Manager(102, "Pooja", 80000,"IT",5)
manager_Pooja.display_employee()
# print(manager_Pooja.team_size)
manager_Pooja.display_team_size()

class Developer(Employee):
    def __init__(self, emp_id, name, salary,department, language):
        super().__init__(emp_id, name, salary,department)
        self.language = language
    def display_language(self):
        print("Lanuage : ", self.language)
    def calculate_bonus(self):
        return 10000


developer_Amit = Developer(103, "Amit", 50000, "IT", "DotNet")
developer_Amit.display_employee()
developer_Amit.display_language()
bonusOfDev = developer_Amit.calculate_bonus()
print("Bonus of Developer Amit : ", bonusOfDev)
bonusOfMngr = manager_Pooja.calculate_bonus()
print("Bonus of Manager Pooja : ", bonusOfMngr)
bonusOfEmp = emp_Rahul.calculate_bonus()
print("Bonus of Employee : ", bonusOfEmp)
