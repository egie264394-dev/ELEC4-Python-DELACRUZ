
# Date: November 30, 2026
# P8 - INHERITANCE AND POLYMORPHISM
# Name: EGIE BOY P. DELA CRUZ
# Section: IV-BSIT A


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


# Child class: Student
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override the parent method
    def introduce(self):
        print(f"I am {self.name}, a student taking {self.course}.")
        print(f"Student ID: {self.student_id}")


# Child class: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject, employee_id):
        super().__init__(name, age)
        self.subject = subject
        self.employee_id = employee_id

    # Override the parent method
    def introduce(self):
        print(f"I am {self.name}, a teacher handling {self.subject}.")
        print(f"Employee ID: {self.employee_id}")


# Create objects from different classes
person1 = Person("Alex Cruz", 30)
student1 = Student("Maria Santos", 20, "2026-001", "BSIT")
teacher1 = Teacher("John Reyes", 35, "Programming", "T-001")

# Polymorphism: different objects in one list
people = [person1, student1, teacher1]

print("PERSON INTRODUCTIONS")
print("=============================")

for person in people:
    person.introduce()
    print("-----------------------------")


# Explanation:
# Inheritance is demonstrated when Student and Teacher inherit the
# common attributes name and age, and the introduce() method from Person.
# Both child classes use super().__init__() to initialize the parent attributes.
# Polymorphism is demonstrated by placing different objects in one list
# and calling introduce(), which produces different outputs for each class.