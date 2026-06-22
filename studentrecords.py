students = []
n = int(input("Enter the number of students: "))
for i in range(n):
    print(f"Enter details for student {i+1}:")
    name = input("Name: ")
    age = int(input("Age: "))
    grade = input("Grade: ")

    student = {
        "name": name,
        "age": age,
        "grade": grade
    }
    students.append(student)

print("\nStudent Records:")
for i, student in enumerate(students):
    print(f"Student {i+1}:")
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Grade: {student['grade']}")
    print()