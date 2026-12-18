class Student:
    college = "ABC College"
    def display(self):
        print("College: ", self.college)

    pass

student1 = Student()
student2 = Student()

print("Type of Student : ", type(Student))
print("Type od s1 : ", type(student1))

# Instance attributes
student1 = Student()
student1.name = "Rahul"
student1.age = 22
student1.course = "Python"

student2 = Student()
student2.name = "Priya"
student2.age = 23
student2.course = "MERN"
print(student1.name)
print(student1.age)
print(student1.course)
print(student2.name)
print(student2.age)
print(student2.course)

student1.display()

class Student1:
    college = "ABC College"
    def __init__(self, name):
        self.name = name
    def display(self):
        print("College name : ", self.college)
student3 = Student1("Kareena")
student3.display()


class Employee:
    company = "ABC Technologies"
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

emp1 = Employee("Rahul", 30000)
emp2 = Employee("Priya", 40000)
print(emp1.name, emp1.salary, emp1.company)
print(emp2.name, emp2.salary, emp2.company)


class DemoStudent:
    college = "ABC College"
    def __init__(self, name):
        self.name = name
    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college

student1 = DemoStudent("Rahul")
student2 = DemoStudent("Priya")

print(student1.college)
print(student2.college)
DemoStudent.change_college("XYZ College")
print(student1.college)
print(student2.college)

class DemoTwoStudent:
    @staticmethod
    def college_rules():
        print("Attendance must be above 75%")
        print("Students must submit assignments")

DemoTwoStudent.college_rules()
 