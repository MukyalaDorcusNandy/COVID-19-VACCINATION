#Assignment
#University system display information
#classes:person(parent), and subclasses student, lecturer, staff
#whatbtheir lecturers teach, student numbers
# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

# Subclass: Student
class Student(Person):
    def __init__(self, name, age, student_number):
        super().__init__(name, age)
        self.student_number = student_number

    def display_info(self):
        super().display_info()
        print(f"Student Number: {self.student_number}")

# Subclass: Lecturer
class Lecturer(Person):
    def __init__(self, name, age, courses_taught):
        super().__init__(name, age)
        self.courses_taught = courses_taught  # a list of courses

    def display_info(self):
        super().display_info()
        print("Courses Taught: " + ", ".join(self.courses_taught))

# Subclass: Staff
class Staff(Person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def display_info(self):
        super().display_info()
        print(f"Department: {self.department}")

# Testing
student = Student("Alice", 20, "STU2025001")
lecturer = Lecturer("Dr. Smith", 45, ["Mathematics", "Physics"])
staff = Staff("Mr. Johnson", 38, "Library Services")

print("=== Student ===")
student.display_info()
print("\n=== Lecturer ===")
lecturer.display_info()
print("\n=== Staff ===")
staff.display_info()
