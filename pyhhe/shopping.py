cart = []
prices = []

while True:
    item = input("Enter item name (or 'done' to finish): ")
    if item.lower() == 'done':
        break
    price = float(input(f"Enter price of {item}: "))
    cart.append(item)
    prices.append(price)

print("\n--- Your Cart ---")
total = 0
for i in range(len(cart)):
    print(f"{cart[i]} - ${prices[i]:.2f}")
    total += prices[i]

print(f"Total: ${total:.2f}")
