import random
import numpy as np
import pandas as pd
import math


# Student class
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):

        if self.marks >= 90:
            return "A"

        elif self.marks >= 75:
            return "B"

        elif self.marks >= 60:
            return "C"

        elif self.marks >= 40:
            return "D"

        else:
            return "Fail"


try:
    # Generate random marks
    marks = np.array([
        random.randint(0, 100) for i in range(5)
    ])

    names = ["Rahul", "Priya", "Amit", "Sneha", "Kiran"]

    students = []

    # Create student objects
    for i in range(5):

        student = Student(names[i], int(marks[i]))

        students.append(student)

    # Create report data
    report = []

    for student in students:

        grade = student.calculate_grade()

        report.append({
            "Name": student.name,
            "Marks": student.marks,
            "Grade": grade
        })

    # Convert into DataFrame
    df = pd.DataFrame(report)

    print("Exam Results:")
    print(df)

    # Calculate statistics using math module
    average = math.floor(sum(marks) / len(marks))

    highest = max(marks)
    lowest = min(marks)

    print("\nExam Statistics:")
    print("Average Marks:", average)
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)

    # Save report to file
    df.to_csv("exam_report.csv", index=False)

    print("\nReport saved successfully!")

except Exception as e:
    print("An error occurred:", e)
