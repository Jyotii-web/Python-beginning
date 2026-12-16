balance = 1000

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = float(input("Deposit amount: "))

        if amount > 0:
            balance += amount
            print("Deposit successful!")
        else:
            print("Invalid amount")

    elif choice == "3":
        amount = float(input("Withdrawal amount: "))

        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice")