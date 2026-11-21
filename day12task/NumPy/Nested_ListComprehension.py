
data = [[1, 2, 3], [4, 5], [6]]

# Flatten the nested list
flat = [x for sublist in data for x in sublist]

print("Flattened List:", flat)

# Find squares of even numbers
squares = [x**2 for x in flat if x % 2 == 0]

print("Squares of Even Numbers:", squares)
