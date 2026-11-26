import random

# Generate 10 random numbers
numbers = []

for i in range(10):
    num = random.randint(1, 20)
    numbers.append(num)

print("Random Numbers:")
print(numbers)

# Count even and odd numbers
even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("\nEven Numbers Count:", even_count)
print("Odd Numbers Count:", odd_count)

# Remove duplicates using set
unique_numbers = set(numbers)

print("\nNumbers without duplicates:")
print(unique_numbers)
