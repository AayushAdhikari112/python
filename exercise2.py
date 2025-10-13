#exercise 2 shopping cart program

item = input("What item would you like to buy?:")
price = float(input("What is the price?:"))
quantity =int(input("Hoow many would you like?:"))
total = price * quantity
print(f"you have bought {quantity} x {item}/s")
print(f"your total is :{total}")