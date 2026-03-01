# Student Grade Management System.
# What to build 
# Store student names and there marks.
# Calculate grade based on marks.
# show pass and fail.

def calculate_grade(marks):
    if (marks>90):
        return 'A'
    elif (marks>75):
        return 'B'
    elif (marks>60):
        return 'C'
    elif (marks>40):
        return 'D'
    else:
        return 'Fail'
    
student = {
    "Rupesh" : 89,
    "Diksha" : 95,
    "Aditya" : 85,
    "Umakant" : 65,
    "Trupti" : 100,
}
for name,marks in student.items():
    grade = calculate_grade(marks)
    if grade == "Fail":
        result = "Fail"
    else:
        result = "pass"
    print(f"name:{name} marks:{marks} grade:{grade} result:{result}")