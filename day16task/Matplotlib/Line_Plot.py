import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

temps = np.array([28, 30, 32, 31, 29])

# Convert into Pandas Series
S = pd.Series(temps)

print(S)

# Plot line graph
plt.plot(S, marker="o")

plt.title("Daily Temperature Trend")
plt.xlabel("Days")
plt.ylabel("Temperature")

plt.grid(True)

plt.show()
