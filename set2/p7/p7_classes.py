
# Date: November 30, 2026
# P7 - STUDENT MANAGEMENT SYSTEM WITH CLASSES
# Name: EGIE BOY P. DELA CRUZ
# Section: IV-BSIT A

# Student class
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0
        self.set_grade(grade)

    # Getter for the private grade attribute
    def get_grade(self):
        return self.__grade

    # Setter that rejects invalid grades
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True
        else:
            print("Invalid grade. Grade must be between 0 and 100.")
            return False

    # Update student information
    def update_information(self, name, course, grade):
        self.name = name
        self.course = course
        self.set_grade(grade)

    # Display student information
    def display_information(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.get_grade()}")
        print("-----------------------------")


# Subject class
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"Subject: {self.subject_code} - {self.subject_name}")


# Section class
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    # Add a student to the section
    def add_student(self, student):
        self.students.append(student)

    # Display all students in the section
    def display_students(self):
        print(f"\nSECTION: {self.section_name}")
        self.subject.display_subject()
        print("\nSTUDENT RECORDS")
        print("=============================")

        for student in self.students:
            student.display_information()


# Create a subject
subject1 = Subject("IT101", "Introduction to Computing")

# Create a section
section1 = Section("IV-BSIT A", subject1)

# Create three student objects
student1 = Student("2026-001", "Juan Dela Cruz", "BSIT", 89)
student2 = Student("2026-002", "Maria Santos", "BSIT", 92)
student3 = Student("2026-003", "Pedro Reyes", "BSIT", 85)

# Add students to the section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)

# Update one student's information
student2.update_information("Maria Santos", "BSIT", 95)

# Display all student records
section1.display_students()
