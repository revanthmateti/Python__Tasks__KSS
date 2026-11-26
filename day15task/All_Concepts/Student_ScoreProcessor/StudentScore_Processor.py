import math

# List of tuples
students = [
    ("Rahul", 75),
    ("Priya", 45),
    ("Arun", 85),
    ("Sneha", 60),
    ("Kiran", 40)
]

# Convert list of tuples into dictionary
student_dict = dict(students)

print("Student Dictionary:")
print(student_dict)

# Find students scoring above 50
print("\nStudents scoring above 50:")

for name, marks in student_dict.items():
    if marks > 50:
        print(name, marks)

# Calculate average using math module
total = sum(student_dict.values())
average = math.floor(total / len(student_dict))

print("\nAverage Marks:", average)

# Store results in a text file
with open("students.txt", "w") as file:
    file.write("Student Results\n")

    for name, marks in student_dict.items():
        file.write(name + " : " + str(marks) + "\n")

    file.write("Average Marks: " + str(average))

print("\nResults saved to students.txt")
