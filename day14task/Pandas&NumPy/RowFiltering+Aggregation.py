import numpy as np
import pandas as pd

arr = np.array([
    [100, 200],
    [150, 250],
    [80, 120],
    [300, 400]
])

df = pd.DataFrame(arr, columns=["Sales", "Profit"])

print("Original DataFrame:")
print(df)

filtered = df[df["Sales"] > 100]

print("\nFiltered DataFrame:")
print(filtered)

average = filtered["Profit"].mean()

print("\nAverage Profit:")
print(average)
