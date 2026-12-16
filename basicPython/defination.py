def greet():
    print("Welcome to Python")

greet()

greet()
# Create a function to print your name.
def printName():
    print("I am Rahul")

printName()

# Create a function to print the multiplication table of 25.
def multiTable():
    for i in range(1,11):
        print(25*i)

multiTable()

def multiTableFrmUser(num):
    for i in range(1,11):
        print(num * i)

multiTableFrmUser(17)
multiTableFrmUser(21)

def add(a,b):
    print(a , " + ", b , " = " ,a+b)

add(10,20)
add(43,82)

def welGreeting(name,age):
    print("Welcome ", name, "Your age is", age)

welGreeting("Rahul",20)

# Function to calculate simple interest.
# p principle rupee
# r rate  percentage
# t time. monthwise 
# simpleInterest = (p * r * t) / 100
def calSimpleInterent(p, r, t):
    simpleInterest = (p * r * t) / 100
    print("simple Interest is", simpleInterest)

calSimpleInterent(10000, 5, 12)

# *args 

def addOfNums(*nums):
    total = 0
    for n in nums:
        total += n
    print("Total is ", total)

addOfNums(10,20)
addOfNums(1,2,3,4,5,6,7,8,9)
addOfNums(0)

def stud_details(**details):
    print(type(details))
    print(details)
    for k , v in details.items():
        print(k, " === ", v)

stud_details(name="Rahul",age=20,course="Python")
stud_details(title="iPhone", price=1234567,quantity=10)

def findSquare(n):
    square = n*n
    return square
    # print("Hello")

sqareOf16 = findSquare(16)
print("square of 16 is", sqareOf16)

# Return the factorial of a number. 
# 5! = 5* 4* 3*2*1 
def factorial(num):
    fact = 1
    for n in range(num, 1, -1):
        fact = fact * n
        print(fact)

    return fact
factOf5 = factorial(5)
print("Factorial of 5 is", factOf5)
factOf11 = factorial(11)
print("Factorial of 11 is", factOf11)

count = 10
def globalCOunt():
    global count
    print(count, "Before update")
    count = 30
    print(count,"after update")

print(count)
globalCOunt()
print("Outside function aftert function call", count)

def calculate_area(len, wid):
    return len * wid

def display_area(l,w):
    area = calculate_area(l,w)
    print("area is", area)

display_area(300, 250)