
# Date: November 30, 2026
# P5 - STUDENT INFORMATION FILE SYSTEM
# Name: EGIE BOY P. DELA CRUZ
# Section: IV-BSIT A


# IMPORT MODULES
import csv
import os


# GLOBAL VARIABLES
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")
students = []


# FUNCTION 1 - LOAD STUDENT RECORDS FROM FILE
def load_students():
    # The global keyword allows this function to modify the global students list.
    global students

    # Check if the file exists before attempting to read it.
    # If the file does not exist, start with an empty list.
    if not os.path.exists(FILE_NAME):
        students = []
        print("No existing records found. Starting with an empty list.")
        return

    try:
        # Open the file in read mode and load existing student records.
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            students = list(reader)

        print("Student records loaded successfully.")

    # Handle file reading errors.
    except (OSError, csv.Error) as e:
        print("Error loading records:", e)
        students = []


# FUNCTION 2 - SAVE STUDENT RECORDS TO FILE
def save_students():
    try:
        # Open the file in write mode to save all student records.
        # The csv writer stores each student record on a separate line.
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(students)

        print("Records saved successfully.")

    # Handle file writing errors.
    except OSError as e:
        print("Error saving records:", e)


# FUNCTION 3 - ADD A NEW STUDENT RECORD
def add_student():
    print("\n--- ADD STUDENT ---")

    # Ask for the student's ID.
    student_id = input("Student ID: ").strip()

    # Check if the entered ID already exists.
    if any(student[0] == student_id for student in students):
        print("Student ID already exists.")
        return

    # Accept the student's personal and academic information.
    full_name = input("Full Name: ").strip()
    course_section = input("Course/Section: ").strip()

    # Validate the general average using exception handling.
    try:
        average = float(input("General Average: "))

        # Make sure the average is within the valid range.
        if not 0 <= average <= 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        # Display an error if the input is not a valid number.
        print("Invalid average. Please enter a number.")
        return

    # Add the new student information to the global list.
    students.append([student_id, full_name, course_section, str(average)])

    # Save the updated list to the text file.
    save_students()

    print("Student added successfully!")


# FUNCTION 4 - DISPLAY ALL STUDENT RECORDS
def display_students():
    print("\n--- ALL STUDENT RECORDS ---")

    # Check if there are records to display.
    if not students:
        print("No student records found.")
        return

    # Display the information of each student.
    for student in students:
        print("----------------------------------------")
        print("Student ID:", student[0])
        print("Full Name:", student[1])
        print("Course/Section:", student[2])
        print("General Average:", student[3])

    print("----------------------------------------")


# FUNCTION 5 - SEARCH STUDENT BY ID
def search_student():
    print("\n--- SEARCH STUDENT ---")

    # Ask the user for the student ID to search.
    student_id = input("Enter Student ID to search: ").strip()

    # Search for the matching ID in the student list.
    for student in students:
        if student[0] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student[0])
            print("Full Name:", student[1])
            print("Course/Section:", student[2])
            print("General Average:", student[3])
            return

    # Display a message if the ID does not exist.
    print("Student not found.")


# FUNCTION 6 - UPDATE STUDENT INFORMATION
def update_student():
    print("\n--- UPDATE STUDENT ---")

    # Ask for the ID of the student to update.
    student_id = input("Enter Student ID to update: ").strip()

    # Search for the student using their ID.
    for student in students:
        if student[0] == student_id:
            print("Student found. Enter new information.")

            # Accept the updated student information.
            new_name = input("New Full Name: ").strip()
            new_course = input("New Course/Section: ").strip()

            # Validate the new general average.
            try:
                new_average = float(input("New General Average: "))

                # Check if the average is within the valid range.
                if not 0 <= new_average <= 100:
                    print("Average must be between 0 and 100.")
                    return

            except ValueError:
                # Handle invalid numeric input.
                print("Invalid average. Please enter a number.")
                return

            # Update the student's information in the list.
            student[1] = new_name
            student[2] = new_course
            student[3] = str(new_average)

            # Save the updated information to the text file.
            save_students()

            print("Student information updated successfully!")
            return

    # Display a message if the student ID was not found.
    print("Student not found.")


# FUNCTION 7 - MAIN MENU
def main():
    # Load previously saved student records when the program starts.
    load_students()

    # Use a loop to keep the menu running until the user exits.
    while True:
        print("\n========================================")
        print("   STUDENT INFORMATION FILE SYSTEM")
        print("   Name: EGIE BOY P. DELA CRUZ")
        print("   Section: IV-BSIT A")
        print("========================================")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")

        # Ask the user to select an option.
        choice = input("Enter your choice (1-5): ")

        # Call the appropriate function based on the user's choice.
        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            print("\nThank you for using Student Information File System!")
            break

        else:
            # Handle invalid menu choices.
            print("Invalid choice. Please select from 1 to 5.")


# PROGRAM START
# Run the main function only when this file is executed directly.
if __name__ == "__main__":
    main()


# FILE HANDLING AND EXCEPTION HANDLING:
# The program uses file handling to save and load student records in students.txt.
# The with open() statement automatically closes the file after each operation.
# Exception handling is used to prevent errors from invalid input or file operations.
# The student records are stored in a global list and saved whenever records are added or updated.
