students = [
    {
        "roll_no":1101,
        "Name":"Rohit",
        "Branch":"Data science",
        "Python": 89,
        "SQL":85,
        "Excel":98,
        "PowerBi":99
    },
    {
        "roll_no":1102,
        "Name":"Mohit",
        "Branch":"Data science",
        "Python": 81,
        "SQL":89,
        "Excel":94,
        "PowerBi":96
    }
]
def total_marks(students):
    total = students["Python"] + students["SQL"] + students["Excel"] + students["PowerBi"]
    return total

def average(students):
    total = total_marks(students)
    return total/4

def perenctage(students):
    total = total_marks(students)
    return (total/400) * 100
    
def check_result(students):
    if students["Python"] < 40:
        return "Fail"
    elif students["SQL"] < 40:
        return "Fail"
    elif students["Excel"] < 40:
        return "Fail"
    elif students["PowerBi"] < 40:
        return "Fail"
    else:
        return "Pass"

def grade(students):
    result = check_result(students)
    if result == "Fail":
        return "Fail"
    avg = average(students)
    if avg >=90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >=70:
        return "B+"
    elif avg >=60:
        return "B"
    elif avg >=50:
        return "C"
    elif avg >=40:
        return "D"
    else:
        return "F"

for i in students:
    print("=====================================")
    print("Student Performance Records")
    print("="*40)
    print("Student Roll no:",i["roll_no"])
    print("Student Name:", i["Name"])
    print("Total Marks:", total_marks(i))
    print("Average Marks:",average(i))
    print("Percentage Marks%:",perenctage(i))
    print("Result", check_result(i))
    print("Grade: ",grade(i))
    print("=" * 40)