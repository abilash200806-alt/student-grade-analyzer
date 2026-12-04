# Student grade analyzer using Python


def calc_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 35:
        return "E"
    else:
        return "F"


def check_result(marks):
    for mark in marks:
        if mark < 35:
            return "Fail"
    return "Pass"


def analyze_stud(name, subjects):
    marks = []
    print("Enter marks for the student:", name)

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks in {subject} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Please enter a mark between 0 and 100.")
            except ValueError:
                print("Invalid input!!")

    total = sum(marks)
    average = total / len(subjects)
    grade: str = calc_grade(average)
    result = check_result(marks)

    return {
        "Name": name,
        "Marks": marks,
        "Total": total,
        "Average": average,
        "Grade": grade,
        "Result": result,
    }


# Start of code
print("=" * 40)
print(" STUDENT GRADE ANALYZER")
print("=" * 40)

subjects = ["english", "mathematics", "physics", "chemistry", "computer science"]
students = []

number = int(input("Enter number of students: "))
for i in range(number):
    print(f"Student {i + 1}")
    name = input("Enter student name: ")
    student = analyze_stud(name, subjects)
    students.append(student)


# Display performance report
for student in students:
    print("Student name:", student["Name"])
    print("Subject marks:", student["Marks"])
    print("Total marks:", student["Total"])
    print("Average:", student["Average"])
    print("Grade:", student["Grade"])
    print("Pass/fail:", student["Result"])
    print("=" * 50)


# Class performance summary
if students:
    passed = sum(1 for student in students if student["Result"] == "Pass")
    failed = len(students) - passed
    class_average = sum(student["Average"] for student in students) / len(students)

    print("Total students:", len(students))
    print("Passed students:", passed)
    print("Failed students:", failed)
    print("Class average:", round(class_average, 2))
    print("=" * 100)
    print("Thanks for using Analyzer")
