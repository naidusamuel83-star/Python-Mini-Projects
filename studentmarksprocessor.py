marks = [45, 72, 88, 33, 91, 65]
pass_marks = [mark for mark in marks if mark >= 50]
grade_points = [
    10 if mark >= 90
    else 9 if mark >= 75
    else 8 if mark >= 60
    else 6 
    for mark in pass_marks
]
print("Pass Marks:", pass_marks)
print("Grade Points:", grade_points)