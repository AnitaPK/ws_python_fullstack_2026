# tuple 

student = ("Rahul", 22, "Python")
print(type(student))
print(student)

name, age, course = student
print(name)
print(age)
print(course)

numbers = (60,10,90,40,70,50,20,30,80,)

# Find the maximum and minimum tuple elements.
maximumNum = max(numbers)
print("Maximum Number :", maximumNum)
minimumNum = min(numbers)
print("Minimum Number :", minimumNum)

# Count occurrences of an element.
elemt = 40 # find occurence
occurence40 = numbers.count(40)
print("Occurences of 40 is", occurence40)

# Find the index of a given element.
element = 50 # find index of 50
for v in numbers:
    index50 = numbers.index(element)
    break
print("Index of 50 is ", index50)

# Convert a tuple into a list and update an element.
list_numbers = list(numbers) # convert to list
list_numbers[3] = 100

numbers = tuple(list_numbers) # convert to tuple
print(numbers)

num1 = (1,2,3,4,5)
num2 = (2,3,6,7,8,9)
# Find common elements between two tuples.

commonElmt = []
for num in num1:
    if(num in num2):
        commonElmt.append(num)

print(commonElmt)
tupleOfCommonElmt = tuple(commonElmt)
print(tupleOfCommonElmt)

# Concatenate two tuples.
concatNumbers = num1 + num2
print(concatNumbers)

# Remove duplicate values by converting through a set.
uniqueNumbers = set(concatNumbers)
print(uniqueNumbers)

# Find the sum of numeric tuple elements.
sumOfNumbers = 0
for num in numbers:
    sumOfNumbers = sumOfNumbers + num
print(sumOfNumbers)


#set 

a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))


# Remove duplicates from a list using a set.
numList = [60,10,90,40,70,50, 10, 60,60,40]
print(numList)
uniqueNumSet = set(numList)
uniqueNumList = list(uniqueNumSet)
print("uniqueNumList",uniqueNumList)


list1 = [50, 10, 60,60,40]
list2 = [60,10,90,40,70,]

# Find common elements in two lists.
commonElmt = set(list1) & set(list2)
print("CommonElmt", commonElmt)

# Find unique elements in two lists.
uniqueElmt = set(list1) ^ set(list2)
print("UniqueElmt ", uniqueElmt)

# Find elements present in the first list but not the second.
presentInFirstOnly = set(list1) - set(list2)

# Check whether one set is a subset of another.
l1 = {1,2,3}
l2 = {1,2,3,4,5,6}
if l1.issubset(l2):
    print(l1, "is subset Of", l2)
else:
    print(l1 , "is not subset of ", l2)

print(l1 <= l2) #alternative for subset

# Find students enrolled in either of two courses.
python_batch = {"Rahul","Pooja"}
java_batch = {"Ritesh", "Abhijeet", "Rahul"}
allStudents = python_batch | java_batch
print(allStudents)

# Find students enrolled in both courses.
inBothCourse = python_batch & java_batch
print(inBothCourse)

# Find unique characters in a string.
word = "programming"
uniqueCharacters = set(word)
print(uniqueCharacters)

# Check whether two strings contain the same unique characters.

word1 = "programing"
if set(word) == set(word1):
    print("contains same unique characters")
else:
    print("contains different unique characters") 

# union  | 
# intersection & 
# difference - 
# symmetric_diff ^ 

# Dictionary 

student = {
    "name": "Rahul",
    "age": 22,
    "course": "Python",
    "marks": 85
}
print("data type",type(student))
print("Value of name",student["name"])
# Update
student["marks"] = 90
print("Updated marks", student)
# Add
student["address"] = {
    "city":"Pune",
    "state":"MH",
    "pincode":"411000"
}
print("Added new City", student)

# Loop
for key, value in student.items():
    if isinstance(value, dict):
        for k, v in value.items():
            print(k, "---------", v)
    else:
        print(key, "---------", value)

a = 10 
b = "Random"
c = {price: 1000}
print(isinstance(a,int))
print(isinstance(b,str))
print(isinstance(c,dict))


# Create a student record using a dictionary.
# Find the student with the highest marks.
# Calculate the average marks of students.
# Count the frequency of words in a sentence.
# Count the frequency of characters in a string.
# Merge two dictionaries.
# Find common keys between two dictionaries.
# Sort a dictionary by values.
# Create a phone book application.
# Create a product inventory system.
# Store multiple student records using a list of dictionaries.
# Group students based on their courses.

