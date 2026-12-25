
students = [
    {"name": "Aarav", "marks": 78},
    {"name": "Sita", "marks": 92},
    {"name": "Ram", "marks": 35},
    {"name": "Nisha", "marks": 88},
    {"name": "Bikash", "marks": 42},
    {"name": "Anita", "marks": 95},
    {"name": "Rohan", "marks": 28}
]

# the total no. of students
print("Total no. of students:",len(students))

# The average marks, rounded to two decimal places.
total_marks = 0
passed_student=[]
failed_students = []
highest_marks = students[0]["marks"]
highest_scoring_student = students[0]["name"]
for std in students:
    total_marks += std["marks"]
    if(std["marks"] >= 40):
        passed_student.append(std["name"])
    else:
        failed_students.append(std["name"])
    if std["marks"] > highest_marks:
        highest_marks = std["marks"]
        highest_scoring_student= std["name"]
        

avg_marks = total_marks/len(students)

print("The average marks rounded to two decimal places:",round(avg_marks, 2) )
#The name of the highest-scoring student
print("highest-scoring student is:", highest_scoring_student)
#The names of all students who passed
print("The name of all students who passed are:", passed_student)
#The names of all students who failed.
print("The names of all students who failed are:", failed_students)