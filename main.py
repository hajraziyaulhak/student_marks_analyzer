# Student Marks Analyzer

name = input("Enter student name: ")
n = int(input("Enter number of subjects: "))

marks = []

for i in range(n):
    mark = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(mark)

total = sum(marks)
percentage = total / n

# Calculate grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
elif percentage >= 40:
    grade = "E"
else:
    grade = "F"

# Pass/Fail
if percentage >= 40 and all(mark >= 40 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

# Display results
print("\n--- Student Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("Result:", result)
# Student Marks Analyzer

name = input("Enter student name: ")
n = int(input("Enter number of subjects: "))

marks = []

for i in range(n):
    mark = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(mark)

total = sum(marks)
percentage = total / n

# Calculate grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
elif percentage >= 40:
    grade = "E"
else:
    grade = "F"

# Pass/Fail
if percentage >= 40 and all(mark >= 40 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

# Display results
print("\n--- Student Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("Result:", result)
