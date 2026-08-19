import numpy as np

num_students = int(input("Enter the number of students: "))
num_subjects = int(input("Enter the number of subjects: "))

marks = np.zeros((num_students, num_subjects))

for i in range(num_students):
    print(f"\n--- Enter marks for Student {i + 1} ---")
    for j in range(num_subjects):
        marks[i, j] = float(input(f"Enter mark for Subject {j + 1} (out of 100): "))

total_marks = np.sum(marks, axis=1)

max_possible_marks = num_subjects * 100
percentages = (total_marks / max_possible_marks) * 100

grades = []
for pct in percentages:
    if pct >= 90:
        grades.append("A+")
    elif pct >= 80:
        grades.append("A")
    elif pct >= 70:
        grades.append("B+")
    elif pct >= 60:
        grades.append("B")
    elif pct >= 50:
        grades.append("C")
    else:
        grades.append("F")

print("\n" + "=" * 55)
print(f"{'Student Name':<15} | {'Total Marks':<12} | {'Percentage':<12} | {'Grade':<6}")
print("=" * 55)

for i in range(num_students):
    student_name = f"Student {i + 1}"
    print(
        f"{student_name:<15} | {total_marks[i]:<12.2f} | {percentages[i]:<11.2f}% | {grades[i]:<6}"
    )

print("=" * 55)