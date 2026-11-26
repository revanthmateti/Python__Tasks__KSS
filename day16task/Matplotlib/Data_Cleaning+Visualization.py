import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = np.array([100, np.nan, 200, 150, np.nan, 300])

# Convert into Pandas Series
S = pd.Series(data)

print("Original Data:")
print(S)

# Calculate mean (ignores NaN values)
mean = S.mean()

# Replace NaN with mean
cleaned = S.fillna(mean)

print("Cleaned Data:")
print(cleaned)

# Calculate average
average = cleaned.mean()

# Filter values greater than average
filtered = cleaned[cleaned > average]

# Create subplots
plt.figure(figsize=(10, 4))

# Line graph
plt.subplot(1, 2, 1)
plt.plot(cleaned, marker="o")
plt.title("Cleaned Data Line Graph")
plt.xlabel("Index")
plt.ylabel("Values")
plt.grid(True)

# Bar chart
plt.subplot(1, 2, 2)
plt.bar(filtered.index, filtered.values)
plt.title("Values Above Average")
plt.xlabel("Index")
plt.ylabel("Values")

plt.tight_layout()
plt.show()
