
import numpy as np

arr = np.array([-5, 10, 15, -2, 20, 25, 30])

# Filter positive and even numbers
result = arr[(arr > 0) & (arr % 2 == 0)]

print("Filtered Values:", result)
