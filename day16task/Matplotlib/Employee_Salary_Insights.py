import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

salaries = np.array([25000, 30000, 28000, 40000, 50000, 35000])
departments = ["HR", "IT", "HR", "IT", "Sales", "Sales"]

# Create DataFrame
df = pd.DataFrame({
    "Department": departments,
    "Salary": salaries
})

print(df)

# Create dashboard
plt.figure(figsize=(12, 8))

# 1. Line Graph
plt.subplot(2, 3, 1)
plt.plot(df["Salary"], marker="o")
plt.title("Salary Trend")
plt.xlabel("Employee Index")
plt.ylabel("Salary")

# 2. Bar Chart
plt.subplot(2, 3, 2)
plt.bar(df["Department"], df["Salary"])
plt.title("Department-wise Salary")
plt.xlabel("Department")
plt.ylabel("Salary")

# 3. Pie Chart
plt.subplot(2, 3, 3)
counts = df["Department"].value_counts()

plt.pie(counts, labels=counts.index, autopct="%1.1f%%")
plt.title("Department Distribution")

# 4. Histogram
plt.subplot(2, 3, 4)
plt.hist(df["Salary"], bins=5)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

# 5. Scatter Plot
plt.subplot(2, 3, 5)
plt.scatter(range(len(salaries)), salaries)
plt.title("Index vs Salary")
plt.xlabel("Employee Index")
plt.ylabel("Salary")

plt.tight_layout()
plt.show()
