
import numpy as np

salary = np.array([25000, 40000, 15000, 50000, 30000])

# Filter salaries above 30000
result = salary[salary > 30000]

print("Salaries Above 30000:", result)

# Count employees
count = np.sum(salary > 30000)

print("Number of Employees:", count)
