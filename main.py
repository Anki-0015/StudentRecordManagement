class Student:

    def __init__(self, student_id, name, age, course, marks):

        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def display_info(self):

        print("Student ID: ", self.student_id)
        print("Name: ", self.name)
        print("Age: ", self.age)
        print("Course: ", self.course)
        print("Marks: ", self.marks)

    def update_info(self, name, age, course, marks):

        self.name = name
        self.age = age
        self.course = course
        self.marks = marks


s1 = Student(1, "Ankit", 21, "Full-Stack", 88)
s2 = Student(2, "Keshav", 21, "DSA", 95)

class StudentManger:

    def __init__(self):

        self.students = []

    def add_student(self):

        student_id = int(input("enter student id: "))
        name = input("enter student name: ")
        age = int(input("enter student age: "))
        course = input("enter student course: ")
        marks = float(input("enter student marks: "))        

        student = Student(student_id, name, age, course, marks)
        self.students.append(student)
        print("Student added successfully!")

    def display_students(self):

        if len(self.students) == 0:
            print("No students found.")
            return

        for i in self.students:
            i.display_info()


    def find_student(self, student_id):

        for i in self.students:
            if i.student_id == student_id:
                return i
        return None

    def search_student(self):

        student_id = int(input("enter student id to search: "))
        student = self.find_student(student_id)

        if student is not None:
            student.display_info()
        else:
            print("Student not found.")

    def update_student(self):

        student_id = int(input("enter student id to update student info: "))
        student = self.find_student(student_id)

        if student is None:
            print("Student not found.")
            return
        else:
            name = input("enter new name: ")
            age = int(input("enter new age: "))
            course = input("enter new course: ")
            marks = float(input("enter new marks: "))

            student.update_info(name, age, course, marks)
            print("Student info updated successfully")

    def delete_student(self):
    
        student_id = int(input("enter student id to delete: "))
        student = self.find_student(student_id)

        if student is None:
            print("Student not found.")
            return
        else:
            self.students.remove(student)
            print("Student deleted successfully.")

    def cal_avg(self):

        if len(self.students) == 0:
            print("No students found")
            return
        else:
            total = 0

            for i in self.students:
                total += i.marks

        avg = total / len(self.students)
        print("Average marks: ", avg)


def show_menu():
    print()
    print("==================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("==================================")
    print()
    print("1. Admin Login")
    print("2. Add Student")
    print("3. View All Students")
    print("4. Search Student")
    print("5. Update Student")
    print("6. Delete Student")
    print("7. Calculate Average Marks")
    print("8. Exit")
    print()

manager = StudentManger()

while True:

    show_menu()
    choice = input("enter your choice: ")

    if choice == "1":
        print("do it later")
    elif choice == "2":
        manager.add_student()
    elif choice == "3":
        manager.display_students()
    elif choice == "4":
        manager.search_student()
    elif choice == "5":
        manager.update_student()
    elif choice == "6":
        manager.delete_student()
    elif choice == "7":
        manager.cal_avg()
    elif choice == "8":
        print("Exiting the program...")
        break
    else:
        print("Invalid choice. Please try again.")