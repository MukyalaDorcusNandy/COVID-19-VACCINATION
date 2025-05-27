# Assignment 1: find the factorial of the number 5 (five), 5! using recursion

def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

# User input
num = int(input("Enter a number to find its factorial: "))
print(f"Factorial of {num} is {factorial_recursive(num)}")


