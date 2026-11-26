# Store shopping items
cart = ["Apple", "Banana", "Milk", "Apple", "Bread"]

# Remove duplicates
unique_cart = set(cart)

print("Shopping Cart:")
print(unique_cart)

# Item prices
prices = {
    "Apple": 30,
    "Banana": 10,
    "Milk": 50,
    "Bread": 40
}

total = 0

# Calculate total cost
try:
    for item in unique_cart:
        if item in prices:
            total += prices[item]
        else:
            print("Price not available for", item)

    print("\nTotal Shopping Cost:", total)

except Exception as e:
    print("Error:", e)
