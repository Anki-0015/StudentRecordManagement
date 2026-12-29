import csv
import json
from datetime import datetime

STUDENTS_FILE = "students.json"
TEACHERS_FILE = "teachers.json"
LOG_FILE = "activity.log"
LOGIN_HISTORY_FILE = "login_history.log"
CSV_FILE = "students.csv"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"
MAX_ATTEMPTS = 3

class StudentAlreadyExistsError(Exception):
    pass


class StudentNotFoundError(Exception):
    pass


class InvalidMarksError(Exception):
    pass

def write_log(filename, message):

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a") as file:
        file.write(f"{time} - {message}\n")

def log_operation(func):

    def wrapper(self):
        func(self)
        write_log(LOG_FILE, f"{func.__name__} executed")

    return wrapper

def admin_required(func):

    def wrapper(self):
        if not self.is_admin:
            print("Access Denied! Admin login required.")
            return
        func(self)

    return wrapper

def limit_attempts(func):

    def wrapper(self):
        if self.failed_attempts >= MAX_ATTEMPTS:
            print("Too many wrong attempts. Login is blocked.")
            return

        self.failed_attempts += 1
        success = func(self)

        if success:
            self.failed_attempts = 0
        else:
            print("Attempts left: ", MAX_ATTEMPTS - self.failed_attempts)

    return wrapper

class Person:

    def __init__(self, name, age):

        self.name = name
        self.age = age

    def display_details(self):

        print("Name: ", self.name)
        print("Age: ", self.age)

class Teacher(Person):

    def __init__(self, name, age, subject):

        super().__init__(name, age)
        self.subject = subject

    def display_details(self):

        super().display_details()
        print("Subject: ", self.subject)

    def to_dict(self):

        return {
            "name": self.name,
            "age": self.age,
            "subject": self.subject
        }

class Student(Person):

    def __init__(self, student_id, name, age, course, marks):

        super().__init__(name, age)
        self.student_id = student_id
        self.course = course
        self.marks = marks

    def display_details(self):

        print("Student ID: ", self.student_id)
        super().display_details()
        print("Course: ", self.course)
        print("Marks: ", self.marks)

    def update_info(self, name, age, course, marks):

        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def to_dict(self):

        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }


def read_marks(message):

    marks = float(input(message))

    if not 0 <= marks <= 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")

    return marks

class StudentManager:

    def __init__(self):

        self.students = []
        self.is_admin = False
        self.failed_attempts = 0
        self.load_students()

    def load_students(self):

        try:
            with open(STUDENTS_FILE, "r") as file:
                records = json.load(file)
        except FileNotFoundError:
            print("No saved records yet. Starting with an empty list.")
            return

        for record in records:
            student = Student(
                int(record["student_id"]),
                record["name"],
                int(record["age"]),
                record["course"],
                float(record["marks"])
            )
            self.students.append(student)

    def save_students(self):

        records = []
        for i in self.students:
            records.append(i.to_dict())

        with open(STUDENTS_FILE, "w") as file:
            json.dump(records, file, indent=4)

    @limit_attempts
    def admin_login(self):

        username = input("enter username: ")
        password = input("enter password: ")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            self.is_admin = True
            print("Login successful!")
            write_log(LOGIN_HISTORY_FILE, f"{username} - success")
            return True
        else:
            print("Wrong username or password.")
            write_log(LOGIN_HISTORY_FILE, f"{username} - failed")
            return False

    @admin_required
    @log_operation
    def add_student(self):

        student_id = int(input("enter student id: "))

        if self.find_student(student_id) is not None:
            raise StudentAlreadyExistsError("A student with this ID already exists.")

        name = input("enter student name: ")
        age = int(input("enter student age: "))
        course = input("enter student course: ")
        marks = read_marks("enter student marks: ")

        student = Student(student_id, name, age, course, marks)
        self.students.append(student)
        self.save_students()
        print("Student added successfully!")

    def load_teachers(self):

        try:
            with open(TEACHERS_FILE, "r") as file:
                records = json.load(file)
            if not isinstance(records, list):
                raise ValueError
            return [Teacher(**record) for record in records]
        except FileNotFoundError:
            return []
        except (ValueError, TypeError):
            print("teachers.json is damaged. Repair it, or rename it to start fresh.")
            return None

    @admin_required
    @log_operation
    def add_teacher(self):

        teachers = self.load_teachers()
        if teachers is None:
            return

        name = input("enter teacher name: ").strip()
        age = int(input("enter teacher age: "))
        subject = input("enter teacher subject: ").strip()

        if not name or not subject or age <= 0:
            print("Enter a name, a positive age, and a subject.")
            return

        teachers.append(Teacher(name, age, subject))
        with open(TEACHERS_FILE, "w") as file:
            json.dump([teacher.to_dict() for teacher in teachers], file, indent=4)
        print("Teacher added successfully!")

    @log_operation
    def view_teachers(self):

        teachers = self.load_teachers()
        if teachers is None:
            return
        if not teachers:
            print("No teachers found.")
            return

        for teacher in teachers:
            print()
            teacher.display_details()

    @log_operation
    def view_students(self):

        if len(self.students) == 0:
            print("No students found.")
            return

        for i in self.students:
            i.display_details()


    def find_student(self, student_id):

        for i in self.students:
            if i.student_id == student_id:
                return i
        return None

    @log_operation
    def search_student(self):

        student_id = int(input("enter student id to search: "))
        student = self.find_student(student_id)

        if student is not None:
            student.display_details()
        else:
            raise StudentNotFoundError("Student not found.")

    @admin_required
    @log_operation
    def update_student(self):

        student_id = int(input("enter student id to update student info: "))
        student = self.find_student(student_id)

        if student is None:
            raise StudentNotFoundError("Student not found.")
        else:
            name = input("enter new name: ")
            age = int(input("enter new age: "))
            course = input("enter new course: ")
            marks = read_marks("enter new marks: ")

            student.update_info(name, age, course, marks)
            self.save_students()
            print("Student info updated successfully")

    @admin_required
    @log_operation
    def delete_student(self):
    
        student_id = int(input("enter student id to delete: "))
        student = self.find_student(student_id)

        if student is None:
            raise StudentNotFoundError("Student not found.")
        else:
            self.students.remove(student)
            self.save_students()
            print("Student deleted successfully.")

    @log_operation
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

    @log_operation
    def export_csv(self):

        if len(self.students) == 0:
            print("No students found.")
            return

        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["student_id", "name", "age", "course", "marks"])
            writer.writeheader()
            for i in self.students:
                writer.writerow(i.to_dict())

        print("Students exported to", CSV_FILE)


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
    print("9. Export to CSV")
    print("10. View All Teachers")
    print("11. Add Teacher")
    print()


try:
    manager = StudentManager()
except (ValueError, KeyError, TypeError):
    print("students.json is damaged. Repair it, or rename it to start fresh.")
    exit()
except OSError as error:
    print("File error:", error)
    exit()

while True:

    show_menu()
    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            manager.admin_login()
        elif choice == "2":
            manager.add_student()
        elif choice == "3":
            manager.view_students()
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
        elif choice == "9":
            manager.export_csv()
        elif choice == "10":
            manager.view_teachers()
        elif choice == "11":
            manager.add_teacher()
        else:
            print("Invalid choice. Please try again.")

    except ValueError:
        print("Invalid input. Please enter a number.")
    except StudentAlreadyExistsError as error:
        print("Error:", error)
    except StudentNotFoundError as error:
        print("Error:", error)
    except InvalidMarksError as error:
        print("Error:", error)
    except OSError as error:
        print("File error:", error)