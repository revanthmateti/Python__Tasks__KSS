import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

marks = np.array([45, 67, 89, 56, 72, 91, 38])
students = ["A", "B", "C", "D", "E", "F", "G"]

# Create DataFrame
df = pd.DataFrame({
    "Student": students,
    "Marks": marks
})

print(df)

# Create dashboard
plt.figure(figsize=(12, 8))

# 1. Line Graph
plt.subplot(2, 3, 1)
plt.plot(df["Student"], df["Marks"], marker="o")
plt.title("Marks Trend")
plt.xlabel("Students")
plt.ylabel("Marks")

# 2. Bar Chart
plt.subplot(2, 3, 2)
plt.bar(df["Student"], df["Marks"])
plt.title("Student vs Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

# 3. Pie Chart
plt.subplot(2, 3, 3)

pass_count = np.sum(marks > 50)
fail_count = np.sum(marks <= 50)

plt.pie([pass_count, fail_count],
        labels=["Pass", "Fail"],
        autopct="%1.1f%%")

plt.title("Pass vs Fail")

# 4. Histogram
plt.subplot(2, 3, 4)
plt.hist(df["Marks"], bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

# 5. Scatter Plot
plt.subplot(2, 3, 5)
plt.scatter(range(len(marks)), marks)
plt.title("Index vs Marks")
plt.xlabel("Index")
plt.ylabel("Marks")

plt.tight_layout()
plt.show()
