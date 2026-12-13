expenses = []

for i in range(5):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    if amount < 0:
        print("Amount cannot be negative.")
        continue

    expenses.append((name, amount))

print("\nEXPENSE REPORT")

for name, amount in expenses:
    print(name, ":", amount)

total = sum(amount for name, amount in expenses)

print("Total Expenses:", total)

if expenses:
    print("Average Expense:", total / len(expenses))