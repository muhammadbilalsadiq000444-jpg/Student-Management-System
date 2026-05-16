from student import Student
from database import create_table
from operations import add_student,view_students, delete_students, update_students

create_table()

while True:

    print("\nStudent Management System")
    print("1 Add Students")
    print("2 View Students")
    print("3 Update Students")
    print("4 Delete Students")
    print("5 Exit")

    choice = input("Enter Choice: ")
    if choice == "1":
        student_id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter age: "))
        grade = float(input("Enter grade: "))
        attendence = float(input("Enter Attendence: "))
        email = input("Enter Email: ")

        s = Student(student_id, name, age, grade,attendence, email)
        add_student(s)

    elif choice == "2":
        view_students()

    elif choice == "3":
        student_id = int(input("Enter ID: "))
        grade = float(input("Enter new grade"))
        update_students(student_id, grade)

    elif choice == "4":
        student_id = int(input("Enter ID"))
        delete_students(student_id)

    elif choice == "5":
        break

    else:
        print("Invalid Choice!")
        







