
prices = [100, 200, 300, 400]

# Apply 10% discount if price > 200
updated = [p * 0.9 if p > 200 else p for p in prices]

print("Updated Prices:", updated)
