
# Bristol McLean
# CIS261
# WK10 VIBE Coding - Student Grade Calculator

import os

DATA_FILE = "student_grades.txt"


# Student class
class Student:

    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.student_id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    # Calculate the average of the three test scores
    def calculate_average(self):
        return (self.test1 + self.test2 + self.test3) / 3

    # Determine the letter grade
    def calculate_grade(self):
        if self.average >= 90:
            return "A"
        elif self.average >= 80:
            return "B"
        elif self.average >= 70:
            return "C"
        elif self.average >= 60:
            return "D"
        else:
            return "F"


# Validate test scores
def get_test_score(message):
    while True:
        try:
            score = float(input(message))

            if 0 <= score <= 100:
                return score
            else:
                print("Score must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# Add a new student
def add_student(students):
    print("\n" + "=" * 50)
    print("ADD NEW STUDENT")
    print("=" * 50)

    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not name or not student_id:
        print("Name and student ID are required.")
        return

    if "|" in name or "|" in student_id:
        print("Name and ID cannot contain the | character.")
        return

    # Check for duplicate student IDs
    for student in students:
        if student.student_id.lower() == student_id.lower():
            print("Student ID already exists.")
            return

    test1 = get_test_score("Enter Test 1 score: ")
    test2 = get_test_score("Enter Test 2 score: ")
    test3 = get_test_score("Enter Test 3 score: ")

    # Create a new Student object
    student = Student(name, student_id, test1, test2, test3)

    students.append(student)

    print(f"\n\u2713 Added Student: {student.name} (ID: {student.student_id})")
    print(f"  Average: {student.average:.2f} | Grade: {student.grade}")



# Display all students
def display_students(students):
    print("\n" + "=" * 85)
    print("ALL STUDENT RECORDS")
    print("=" * 85)

    if not students:
        print("No student records found.")
        return

    print(f"{'Name':<22}{'ID':<10}{'Test 1':>9}"
          f"{'Test 2':>9}{'Test 3':>9}"
          f"{'Average':>10}{'Grade':>8}")

    print("-" * 85)

    for student in students:
        print(f"{student.name:<22}"
              f"{student.student_id:<10}"
              f"{student.test1:>9.2f}"
              f"{student.test2:>9.2f}"
              f"{student.test3:>9.2f}"
              f"{student.average:>10.2f}"
              f"{student.grade:>8}")

    print("-" * 85)
    print(f"Total students: {len(students)}")


# Search for a student by name
def search_student(students):
    print("\n" + "=" * 50)
    print("SEARCH STUDENT")
    print("=" * 50)

    search_name = input("Enter student name to search: ").strip().lower()
    found = False

    for student in students:

        if student.name.lower() == search_name:
            print("\nFound student:")
            print(f"    Name: {student.name}")
            print(f"    ID: {student.student_id}")
            print(f"    Test 1: {student.test1:.2f}")
            print(f"    Test 2: {student.test2:.2f}")
            print(f"    Test 3: {student.test3:.2f}")
            print(f"    Average: {student.average:.2f}")
            print(f"    Grade: {student.grade}")

            found = True

    if not found:
        print(f"No student found with that name: {search_name}")


# Calculate and display class statistics
def class_statistics(students):
    print("\n" + "=" * 50)
    print("CLASS STATISTICS")
    print("=" * 50)

    if not students:
        print("No student records available.")
        return

    total = 0
    highest = students[0]
    lowest = students[0]

    for student in students:
        total += student.average

        if student.average > highest.average:
            highest = student

        if student.average < lowest.average:
            lowest = student

    class_average = total / len(students)

    print(f"Class Average: {class_average:.2f}")
    print(f"Highest Average: {highest.average:.2f} "
          f"({highest.name})")
    print(f"Lowest Average: {lowest.average:.2f} "
          f"({lowest.name})")

    # Display grade distribution
    print("\nGrade Distribution:")

    for grade in ["A", "B", "C", "D", "F"]:
        count = 0

        for student in students:
            if student.grade == grade:
                count += 1
        if count != 0:
            print(f"    {grade}: {count} student(s)")
 
# Save student records to a text file
def save_students(students):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:

            for student in students:
                file.write(
                    f"{student.name}|"
                    f"{student.student_id}|"
                    f"{student.test1:.2f}|"
                    f"{student.test2:.2f}|"
                    f"{student.test3:.2f}|"
                    f"{student.average:.2f}|"
                    f"{student.grade}\n"
                )

        print("\nSaving student records...")
        print(f"\u2713 Saved {len(students)} student record(s) to file.")
        return True

    except OSError as error:
        print(f"Error saving student records: {error}")
        return False


# Load existing student records
def load_students():
    students = []

    if not os.path.exists(DATA_FILE):
        return students

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:

            for line in file:
                if not line.strip():
                    continue

                data = line.strip().split("|")

                try:
                    if len(data) != 7:
                        raise ValueError("Invalid record format")

                    student = Student(
                        data[0],
                        data[1],
                        float(data[2]),
                        float(data[3]),
                        float(data[4])
                    )

                    students.append(student)

                except ValueError:
                    print("An invalid student record was skipped.")

        print(f"Loaded {len(students)} student record(s).")

    except OSError as error:
        print(f"Error loading student records: {error}")

    return students


# Display the main menu
def display_menu():
    print("\n" + "=" * 50)
    print("STUDENT GRADE CALCULATOR")
    print("=" * 50)
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit (or press ESC)")
    print("=" * 50)


# Main program
def main():

    students = load_students()
    print("\n" + "=" * 50)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("=" * 50)

    while True:

        display_menu()

        choice = input(
            "Select an option (1-5) or press ESC then Enter: "
        ).strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            class_statistics(students)

        elif choice == "5" or choice == "\x1b":
            if save_students(students):
                print("Thank you for using Student Grade Calculator!")
                break

        else:
            print("Invalid selection. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
