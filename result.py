print("=== STUDENT RESULT CALCULATOR ===")

name = input("Enter student name: ")

total_marks = int(input("Enter total maximum marks: "))
student_marks = int(input("Enter obtained marks: "))

percentage = (student_marks / total_marks) * 100

print("\n----- RESULT -----")
print("Student Name:", name)
print("Marks:", student_marks, "/", total_marks)
print("Percentage:", round(percentage, 2), "%")

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 75:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")