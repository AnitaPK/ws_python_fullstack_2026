# students = ["Rahul","Pooja","Amar"]

# print(type(students))
# print(students)

# students.append("Ritesh") # append at last 
# print(students)

# students.insert(1, "Om") #insert at index number
# print(students)

# students.pop() # last element
# print(students)

# students.remove("Om")  # element
# print(students)

# students.clear()
# print(students)

# # numArray = [1,2,3,4,5,6,7,8,9,10]
# numArray = list(range(1,11))
# print(numArray)
# print(max(numArray))
# print(len(numArray))
# print(min(numArray))

# sum1 = sum(numArray)
# print(sum1)
# avg1 = sum1 / len(numArray)
# print(avg1)

# even = []
# odd = []

# for num in numArray:
#     if(num % 2 == 0):
#         even.append(num)
#     else:
#         odd.append(num)

# print("Even Array : ", even)
# print("Odd Array : ", odd)

# print("====================================")
# # Remove duplicate elements
# numArray2 = [30, 20, 41, 20, 10, 50, 50, 40]

# #[30, 20, 20, 50, 40]

# print(numArray2)
# uniqueArray = []

# for num in numArray2:
#     if num not in uniqueArray:
#         uniqueArray.append(num)

# print(uniqueArray)

# #Find the second-largest number.

# largestNum = numArray2[0]
# secondLargetNum = 0

# for num in numArray2:
#     if num > largestNum:
#         secondLargetNum = largestNum
#         largestNum = num
#     elif largestNum > num > secondLargetNum:
#         secondLargetNum = num 
#     # else:
#         # secondLargetNum = num

# print("Second Largest :", secondLargetNum)


# # Reverse a list without using reverse().

# reverseArray = []

# for i in range(len(numArray2)-1, -1, -1):
#     reverseArray.append(numArray2[i])
# print(reverseArray)


# # Count the frequency of each element.
# frequency = []
# count = []
# for num in numArray2:
#     if num not in frequency:
#         frequency.append(num)
#         count.append(1)
#     else:
#         indexNum = frequency.index(num)
#         count[indexNum] += 1

# for i in range(0,len(frequency)):
#     print("Freaquncy of ", frequency[i] , "is", count[i]) 
    
# #Move all zeros to the end.

# numArray3 = [9,0,4,0,3,7,0, 8]
# output = [9,4,3,7,8,0,0,0]
# count = 0
# newArray = []
# for num in numArray3:
#     if num == 0:
#         count += 1
#     else:
#         newArray.append(num)

# for i in range (0, count):
#     newArray.append(0)

# print(newArray)