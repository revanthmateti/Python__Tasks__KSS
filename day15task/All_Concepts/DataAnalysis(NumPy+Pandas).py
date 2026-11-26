import numpy as np
import pandas as pd

# Generate random student marks
marks = np.random.randint(30, 101, 5)

# Create DataFrame
df = pd.DataFrame({
    "Student": ["Rahul", "Priya", "Arun", "Sneha", "Kiran"],
    "Marks": marks
})

print("Student Marks:")
print(df)

# Filter passing students
passing = df[df["Marks"] >= 40]

print("\nPassing Students:")
print(passing)

# Calculate mean using NumPy
average = np.mean(marks)

print("\nAverage Marks:", average)

# Print results using loop
print("\nStudent Results:")

for index, row in df.iterrows():

    if row["Marks"] >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print(row["Student"], row["Marks"], result)
