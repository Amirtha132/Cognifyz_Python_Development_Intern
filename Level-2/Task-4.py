def fibonacci(n):
    a = 0
    b = 1

    print("Fibonacci Sequence:")

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

terms = int(input("Enter the number of terms: "))
fibonacci(terms)