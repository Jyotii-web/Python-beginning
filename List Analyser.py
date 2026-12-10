numbers = list(map(
    int, input("Enter numbers separated by spaces: ").split()
))

if numbers:
    print("Numbers:", numbers)
    print("Sum:", sum(numbers))
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
    print("Average:", sum(numbers) / len(numbers))

    print("Sorted:", sorted(numbers))
else:
    print("No numbers entered.")