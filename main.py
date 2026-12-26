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
s2 = Student(2, "Keshav", 21, "DSA", 9)