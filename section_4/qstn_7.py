# Iterative version
def fib_iterative(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    fib_numbers = [0, 1]
    for i in range(2, n):
        fib_numbers.append(fib_numbers[i - 1] + fib_numbers[i - 2])
    return fib_numbers

# Recursive version
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

terms = int(input("Enter number of terms: "))
print("Iterative:", fib_iterative(terms))
print("Recursive:", [fib_recursive(i) for i in range(terms)])