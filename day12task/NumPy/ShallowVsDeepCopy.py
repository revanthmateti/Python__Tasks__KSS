import copy

employees = [[101, "A"], [102, "B"], [103, "C"]]

# Create shallow copy
shallow = copy.copy(employees)

# Modify nested list
employees[0][1] = "Z"

print("Original:", employees)
print("Shallow Copy:", shallow)

# Create deep copy
deep = copy.deepcopy(employees)

# Modify original again
employees[0][1] = "X"

print("\nOriginal:", employees)
print("Deep Copy:", deep)
