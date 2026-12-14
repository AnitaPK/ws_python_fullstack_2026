print("Hello World")
price = 100
print(price)

name= "Rahul"
age = 20
salary = 35000
percentage = 75.5
is_student = True

print(name)
print(age)
print(salary)
print(percentage)
print(is_student)

# str , int, float, bool, list , tuple , range , Set ,dict Dictionary, NoneType
#'' "" , numbers , true/false [], (), range(), {} unique

print(type(name))
print(type(age))
print(type(percentage))
print(type(is_student))

first_name = "Rahul"
last_name = "Patil"
print(first_name+" "+last_name)
print(first_name * 3)

print(len(first_name)) # returns length of string
print(first_name.upper())
print(first_name.lower())

is_login = True
is_admin = False
print(type(is_login))

fruits = ["Apple", "Banana", "Orange"]
print(fruits[2])
fruits.append("Mango")
print(fruits)
print(type(fruits))

colors = ("Red", "Green", 'Blue')
print(colors)
print(colors[1])
print(type(colors))

num1 = range(1,7)
print(num1)
print(type(num1))
print(list(num1))

num2 = {10, 20, 30, 20, 10}
print(num2)
print(type(num2))

student = {
    "name":"Rahul",
    "age":20,
    "course":"PYTHON"
}
print(student)
print(type(student))
print(student["course"])

result = None 
print(result)
print(type(result))

a = 10 
b = a 
print(id(a))
print(id(b))

import sys 
x = [10, 20, 30]
print(sys.getsizeof(x)) # 88 byte

print("Apple" in fruits)
print("apple" not in fruits)
