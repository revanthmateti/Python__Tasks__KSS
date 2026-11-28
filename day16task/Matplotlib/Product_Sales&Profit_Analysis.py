import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sales = np.array([200, 300, 250, 400, 350])
profit = np.array([50, 70, 60, 90, 80])
products = ["A", "B", "C", "D", "E"]

# Create DataFrame
df = pd.DataFrame({
    "Product": products,
    "Sales": sales,
    "Profit": profit
})

print(df)

# Create dashboard
plt.figure(figsize=(12, 8))

# 1. Line Graph
plt.subplot(2, 3, 1)
plt.plot(df["Product"], df["Sales"], marker="o")
plt.title("Sales Trend")
plt.xlabel("Products")
plt.ylabel("Sales")

# 2. Bar Chart
plt.subplot(2, 3, 2)
plt.bar(df["Product"], df["Sales"])
plt.title("Product-wise Sales")
plt.xlabel("Products")
plt.ylabel("Sales")

# 3. Pie Chart
plt.subplot(2, 3, 3)
plt.pie(df["Sales"], labels=df["Product"], autopct="%1.1f%%")
plt.title("Sales Contribution")

# 4. Histogram
plt.subplot(2, 3, 4)
plt.hist(df["Profit"], bins=5)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")

# 5. Scatter Plot
plt.subplot(2, 3, 5)
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.tight_layout()
plt.show()
