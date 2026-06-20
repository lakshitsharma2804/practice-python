# Program: Student Grade Manager
# Concepts Used: List, Loop, If-Else, Search

students = []

for i in range(3):
    name = input("Enter Student Name: ")
    marks = int(input("Enter Marks: "))

    students.append([name, marks])

total_marks = 0
topper_name = students[0][0]
highest_marks = students[0][1]

print("\nStudent Report")

for student in students:
    name = student[0]
    marks = student[1]

    total_marks += marks

    if marks > highest_marks:
        highest_marks = marks
        topper_name = name

    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    elif marks >= 60:
        grade = "D"
    else:
        grade = "F"

    print(name, "-", marks, "-", grade)

average = total_marks / len(students)

print("\nAverage Marks =", average)
print("Topper =", topper_name)
print("Highest Marks =", highest_marks)