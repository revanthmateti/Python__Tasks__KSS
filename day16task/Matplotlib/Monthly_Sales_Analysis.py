import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sales = np.array([100, 150, 200, 180, 220, 300])
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

# Create DataFrame
df = pd.DataFrame({
    "Month": months,
    "Sales": sales
})

print(df)

# Create dashboard
plt.figure(figsize=(12, 8))

# 1. Line Graph
plt.subplot(2, 3, 1)
plt.plot(df["Month"], df["Sales"], marker="o")
plt.title("Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales")

# 2. Bar Chart
plt.subplot(2, 3, 2)
plt.bar(df["Month"], df["Sales"])
plt.title("Month-wise Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

# 3. Pie Chart
plt.subplot(2, 3, 3)
plt.pie(df["Sales"], labels=df["Month"], autopct="%1.1f%%")
plt.title("Monthly Sales Contribution")

# 4. Histogram
plt.subplot(2, 3, 4)
plt.hist(df["Sales"], bins=5)
plt.title("Sales Frequency")
plt.xlabel("Sales")
plt.ylabel("Frequency")

# 5. Scatter Plot
plt.subplot(2, 3, 5)
plt.scatter(range(len(sales)), sales)
plt.title("Index vs Sales")
plt.xlabel("Month Index")
plt.ylabel("Sales")

plt.tight_layout()
plt.show()
