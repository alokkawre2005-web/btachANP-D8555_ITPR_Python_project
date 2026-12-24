Student Performance Record Management System

1. Project Overview

The Student Performance Record Management System is a Python-based application designed to manage student academic records efficiently.

It allows users to add, view, search, update, and delete student records. It also provides performance analysis, class rankings, and subject-wise statistics.

2. Project Objectives

- Manage student academic information.
- Calculate total marks, percentage, and grades.
- Check student pass/fail status.
- Generate class rankings and identify the topper.
- Analyze class and subject performance.
- Store student records permanently using JSON.

3. Features

- Add Student: Register a new student with roll number, name, branch, and subject marks.
- View Students: Display all student records.
- Search Student: Find records using roll number.
- Update Marks: Modify existing student marks.
- Delete Student: Remove student records.
- Class Topper: Identify the highest-scoring student.
- Student Ranking: Display students in descending order of total marks.
- Class Statistics: Calculate overall class average.
- Subject Analysis: Calculate average marks for each subject.

4. Technologies Used

- Python 3
- JSON for data storage
- VS Code
- Git and GitHub

5. Subjects

- Python
- SQL
- Excel
- PowerBI

6. Grading System

Percentage| Grade
90 and above| A+
80–89| A
70–79| B+
60–69| B
50–59| C
40–49| D
Below 40| F

Passing Rule: A student fails if marks in any one subject are below 40, regardless of the overall percentage.

7. Project Structure

btachANP-D8555_ITPR_Python_project/
│
├── main.py
├── teacher_original.py
├── students.json
├── .gitignore
└── README.md

8. How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Execute:

python main.py

6. Follow the menu displayed in the terminal.

9. Data Storage

Student records are stored in "students.json" using Python's JSON module. This allows records to remain available after the program is closed and restarted.

10. Conclusion

This project demonstrates the practical use of Python programming concepts, including functions, lists, dictionaries, conditional statements, loops, exception handling, and file handling.

It provides a simple system for managing student academic records and analyzing their performance.

---

Project Name: Student Performance Record Management System
Language: Python
Repository: btachANP-D8555_ITPR_Python_project