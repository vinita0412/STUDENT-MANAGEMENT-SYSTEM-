#--------------------------------------------------------------PROJECT----------------------------------------------------------------------------------#
'''
##PROBLEM STATEMENT

Create a Student Management System using Python and Object Oriented Program(OOP):


The system should allow the user to:

Add a new student.
View all student.
Search for a student using Student ID.
Update a Student's marks.
Delete a student record using Student Id.
Display the student with the highest marks using Student ID.
Exit the application.
Student Details.

Each Student should have:

Student ID
Student Name
Age
Marks
'''

class Student:

    def __init__(self, student_id, student_name, student_age, student_marks):
        self.student_id = student_id
        self.student_name = student_name
        self.student_age = student_age
        self.student_marks = student_marks

    def display(self):
        print(f"Student ID : {self.student_id}")
        print(f"Student Name : {self.student_name}")
        print(f"Student Age : {self.student_age}")
        print(f"Student Marks : {self.student_marks}")


class StudentManagementSystem:

    def __init__(self):
        self.student = []

    ## 1. Add Student
    def student_add(self):

        stuid = input("Enter Student ID : ")
        stuname = input("Enter Student Name : ")
        stuage = int(input("Enter Student Age : "))
        stumarks = float(input("Enter Student Marks : "))

        students = Student(stuid, stuname, stuage, stumarks)

        self.student.append(students)

        print("----- Student Added Successfully -----")

    ## 2. View Students
    def view_students(self):

        if len(self.student) == 0:
            print("No Student Records Found")
        else:
            for students in self.student:
                students.display()
                print("-" * 30)

    ## 3. Search Student
    def search_student(self):

        searchid = input("Enter Student ID to Search : ")

        for students in self.student:

            if students.student_id == searchid:
                print("----- Student Found -----")
                students.display()
                return

        print("No Student Found With This ID")

    ## 4. Update Marks
    def update_student(self):

        updateid = input("Enter Student ID : ")

        for students in self.student:

            if students.student_id == updateid:

                newmarks = float(input("Enter New Marks : "))

                students.student_marks = newmarks

                print("----- Marks Updated Successfully -----")

                return

        print("No Student Found With This ID")

    ## 5. Delete Student
    def delete_student_record(self):

        deleteid = input("Enter Student ID to Delete : ")

        for students in self.student:

            if students.student_id == deleteid:

                self.student.remove(students)

                print("----- Student Deleted Successfully -----")

                return

        print("No Student Found With This ID")

    ## 6. Highest Marks Student
    def highest_marks_student(self):

        if len(self.student) == 0:
            print("No Student Records Found")
            return

        topper = self.student[0]

        for students in self.student:

            if students.student_marks > topper.student_marks:

                topper = students

        print("----- Student With Highest Marks -----")

        topper.display()


S = StudentManagementSystem()

while True:

    print("\n----- STUDENT MANAGEMENT SYSTEM -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Highest Marks Student")
    print("7. Exit")

    choice = input("Enter Your Choice : ")

    if choice == "1":
        S.student_add()

    elif choice == "2":
        S.view_students()

    elif choice == "3":
        S.search_student()

    elif choice == "4":
        S.update_student()

    elif choice == "5":
        S.delete_student_record()

    elif choice == "6":
        S.highest_marks_student()

    elif choice == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")