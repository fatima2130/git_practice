
name = input("Enter student name: ")
marks = int(input("Enter your marks: "))

if marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "Fail"

print("Student Name:", name)
print("Grade:", grade)
