import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

scores = np.array([40, 60, 80, 30, 90])

# Categorize scores
categories = np.where(scores > 50, "Pass", "Fail")

# Create Series
S = pd.Series(categories)

# Count Pass and Fail
counts = S.value_counts()

print("Pass and Fail Count:")
print(counts)

# Plot pie chart
plt.pie(counts, labels=counts.index, autopct="%1.1f%%")

plt.title("Pass vs Fail Distribution")

plt.show()
