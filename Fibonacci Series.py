n = int(input("Enter number of terms: "))

a, b = 0, 1
series = []

if n <= 0:
    print("Enter a positive number.")
else:
    for i in range(n):
        series.append(a)
        a, b = b, a + b

    print("Fibonacci Series:", series)