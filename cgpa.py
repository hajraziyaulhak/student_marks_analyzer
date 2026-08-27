# CGPA Calculator

n = int(input("Enter number of subjects: "))

total_grade_points = 0
total_credits = 0

for i in range(n):
    print(f"\nSubject {i + 1}")

    grade_point = float(input("Enter grade point: "))
    credit = float(input("Enter credit: "))

    total_grade_points += grade_point * credit
    total_credits += credit

cgpa = total_grade_points / total_credits

print("\n--- CGPA Result ---")
print("Total Credits:", total_credits)
print("CGPA:", round(cgpa, 2))
