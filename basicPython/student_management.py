students = []
passing_marks = 40
def total_marks(marks):
    total = sum(marks)
    return total
def cal_percentage(marks):
    per = total_marks(marks) / len(marks)
    return per
def check_result(marks):
    for m in marks:
        if m < passing_marks:
            return "FAIL"
        return "PASS"


def add_student():
    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")
    marks = []
    for i in range(3):
        mark = float(input(f"Enter subject {i + 1} marks: "))
        marks.append(mark)
    student = {
        "id": student_id,
        "name": name,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully!")

def display_students():
    if len(students) == 0:
        print("No student records found")
        return
    for student in students:
        print(student)

def search_student():
    student_id = input("Enter student ID: ")
    for student in students:
        if student["id"] == student_id:
            print(student)
            break
    print("Student not found")
def update_student_marks():
    student_id = input("Enter student ID: ")
    new_marks = []
    for i in range(3):
        mark = float(input(f"Enter subject {i + 1} marks: "))
        new_marks.append(mark)
    for student in students:
        if student["id"] == student_id:
            student["marks"] = new_marks
            print("Students marks updated successfully")

def delete_student():
    student_id = input("Enter student ID: ")
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return
        print("Student deleted successfully")
    print("Student not found")

def display_ranking():
    print("***********Display ranking************")
    if len(students) == 0:
        print("No student rcord found")

    # sort student by percentage descending order 
    sorted_students = sorted(
        students,
        key=lambda student: cal_percentage(student["marks"]), 
        reverse=True) 
    print("Rank ||| ID ||| NAME ||| PERCENTAGE ||| RESULT")


    for  rank , student in enumerate(sorted_students, start=1):
        percentage = cal_percentage(student["marks"])
        result = check_result(student["marks"])
        print(rank, student["id"],student["name"],percentage,result,sep= "|||")

def main():

    while True:
        print("^^^^^^^^^^^^^^^^STUDENT MANAGEMENT SYSTEM ^^^^^^^^^^^^^^^^")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student ")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Display result By Rank")
        print("7. Exit")

        choice = input("\nEnter Your Choice")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            display_ranking()
        elif choice == "7":
            print("******Thank YOU ***********")
            break
        else:
            print("Enter correct Choice")


main()
