import numpy as np

temps = np.array([28, 32, 35, 31, 29, 40, 38])

filtered = temps[temps > 30]

indices = np.where(temps > 30)

print("Temperatures Greater Than 30:", filtered)
print("Indices:", indices[0])
