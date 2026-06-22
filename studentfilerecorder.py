students = []
try:
    number_of_students = int(input("Enter the number of students: "))
    for _ in range(number_of_students):
        student = {}
        student["name"] = input("Enter student name: ")
        student["age"] = int(input("Enter student age: "))
        student["grade"] = input("Enter student grade: ")
        students.append(student)
except ValueError:
    print("Invalid input. Please enter a valid number for the age.") 

file = open("students.txt", "a")
for student in students:
    file.write(f"Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}\n")
file.close()

