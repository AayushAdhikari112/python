balance = 0

while True:
    print("\n-Bank Menu-"d)
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        balance += amount
        print(f"${amount:.2f} deposited. New balance: ${balance:.2f}")
    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            print(f"${amount:.2f} withdrawn. New balance: ${balance:.2f}")
    elif choice == "3":
        print(f"Current balance: ${balance:.2f}")
    elif choice == "4":
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice. Try again.")
