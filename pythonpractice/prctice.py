
# Daily Python Practice
# Topic: Dictionary Operations

students = {
    "Atharva": 85,
    "Rahul": 78,
    "Rohan": 92,
    "Sneha": 88
}

# Display all students
print("Student Marks:")

for name, marks in students.items():
    print(f"{name}: {marks}")

# Find the topper
topper = max(students, key=students.get)

print("\nTopper:", topper)
print("Highest Marks:", students[topper])

# Calculate average
average = sum(students.values()) / len(students)

print("Class Average:", average)

# Find students scoring above 80
print("\nStudents scoring above 80:")

for name, marks in students.items():
    if marks > 80:
        print(name, marks)
