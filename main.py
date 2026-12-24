import json
from pathlib import Path

# Project data file
DATA_FILE = Path(__file__).with_name("students.json")

subjects = ["Python", "SQL", "Excel", "PowerBI"]

# Original student records from teacher
initial_students = [
    {
        "roll_no": 1101,
        "name": "Rohit",
        "branch": "Data Science",
        "Python": 89,
        "SQL": 85,
        "Excel": 98,
        "PowerBI": 99
    },
    {
        "roll_no": 1102,
        "name": "Mohit",
        "branch": "Data Science",
        "Python": 81,
        "SQL": 89,
        "Excel": 94,
        "PowerBI": 96
    }
]


# Load student records
def load_students():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Error reading data file.")
            return []
    return initial_students.copy()


students = load_students()


# Save student records
def save_students():
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


# Calculate total marks
def total_marks(student):
    return sum(student[sub] for sub in subjects)


# Calculate average
def average(student):
    return total_marks(student) / len(subjects)


# Calculate percentage
def percentage(student):
    return (total_marks(student) / 400) * 100


# Check pass or fail
def check_result(student):
    for sub in subjects:
        if student[sub] < 40:
            return "Fail"
    return "Pass"


# Calculate grade
def grade(student):
    if check_result(student) == "Fail":
        return "F"

    avg = average(student)

    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B+"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "D"


# Display student details
def display_student(student):
    print("\n" + "=" * 40)
    print("STUDENT PERFORMANCE RECORD")
    print("=" * 40)

    print("Roll Number:", student["roll_no"])
    print("Name:", student["name"])
    print("Branch:", student["branch"])

    for sub in subjects:
        print(sub + ":", student[sub])

    print("-" * 40)
    print("Total Marks:", total_marks(student), "/ 400")
    print("Average:", round(average(student), 2))
    print("Percentage:", round(percentage(student), 2), "%")
    print("Result:", check_result(student))
    print("Grade:", grade(student))
    print("=" * 40)


# Find student using roll number
def find_student(roll):
    for student in students:
        if student["roll_no"] == roll:
            return student
    return None


# Add new student
def add_student():
    print("\n--- ADD NEW STUDENT ---")

    try:
        roll = int(input("Enter Roll Number: "))

        if find_student(roll):
            print("Roll number already exists!")
            return

        name = input("Enter Student Name: ").strip()
        branch = input("Enter Branch: ").strip()

        if not name or not branch:
            print("Name and branch cannot be empty.")
            return

        student = {
            "roll_no": roll,
            "name": name,
            "branch": branch
        }

        for sub in subjects:
            mark = int(input(f"Enter {sub} marks (0-100): "))

            if mark < 0 or mark > 100:
                print("Invalid marks!")
                return

            student[sub] = mark

        students.append(student)
        save_students()
        print("Student added successfully!")

    except ValueError:
        print("Please enter valid numbers.")


# View all students
def view_students():
    print("\n--- ALL STUDENTS ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        display_student(student)


# Search student
def search_student():
    try:
        roll = int(input("Enter Roll Number: "))
        student = find_student(roll)

        if student:
            display_student(student)
        else:
            print("Student not found!")

    except ValueError:
        print("Invalid roll number.")


# Update student marks
def update_student():
    try:
        roll = int(input("Enter Roll Number: "))
        student = find_student(roll)

        if not student:
            print("Student not found!")
            return

        print("Student:", student["name"])

        for sub in subjects:
            mark = int(input(f"Enter new {sub} marks (0-100): "))

            if mark < 0 or mark > 100:
                print("Invalid marks!")
                return

            student[sub] = mark

        save_students()
        print("Student marks updated successfully!")

    except ValueError:
        print("Please enter valid numbers.")


# Delete student
def delete_student():
    try:
        roll = int(input("Enter Roll Number: "))
        student = find_student(roll)

        if not student:
            print("Student not found!")
            return

        confirm = input(
            f"Delete {student['name']}? (yes/no): "
        ).strip().lower()

        if confirm == "yes":
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Invalid roll number.")

# Find class topper
def show_topper():

    if not students:
        print("No student records available.")
        return

    topper = max(students, key=total_marks)

    print("\n===== CLASS TOPPER =====")
    print("Name:", topper["name"])
    print("Roll Number:", topper["roll_no"])
    print("Total Marks:", total_marks(topper))
    print("Percentage:", round(percentage(topper), 2), "%")
    print("Grade:", grade(topper))


# Display student ranking
def show_ranking():

    if not students:
        print("No student records available.")
        return

    ranked_students = sorted(
        students,
        key=total_marks,
        reverse=True
    )

    print("\n===== STUDENT RANKING =====")

    for rank, student in enumerate(ranked_students, start=1):
        print(
            rank,
            student["name"],
            "-",
            total_marks(student),
            "Marks"
        )


# Calculate class average
def class_statistics():

    if not students:
        print("No student records available.")
        return

    total_percentage = sum(
        percentage(student) for student in students
    )

    class_average = total_percentage / len(students)

    print("\n===== CLASS STATISTICS =====")
    print("Total Students:", len(students))
    print("Class Average:", round(class_average, 2), "%")


# Subject-wise performance
def subject_analysis():

    if not students:
        print("No student records available.")
        return

    print("\n===== SUBJECT PERFORMANCE =====")

    for subject in subjects:

        subject_total = sum(
            student[subject] for student in students
        )

        subject_average = subject_total / len(students)

        print(
            subject,
            "Average:",
            round(subject_average, 2)
        )
# Main menu
def main():

    while True:
        print("\n" + "=" * 45)
        print(" STUDENT PERFORMANCE MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Show Class Topper")
        print("7. Show Student Ranking")
        print("8. Show Class Statistics")
        print("9. Show Subject Analysis")
        print("10. Exit")

        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            show_topper()

        elif choice == "7":
            show_ranking()

        elif choice == "8":
            class_statistics()

        elif choice == "9":
            subject_analysis()

        elif choice == "10":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice! Please try again.")


# Start application
if __name__ == "__main__":
    main()