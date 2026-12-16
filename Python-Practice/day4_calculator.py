"""Perform basic arithmetic operations and demonstrate their use."""


def add(a, b):
    """Return the sum of two numbers."""
    return (a + b)


def subtarct(a, b):
    """Return the difference between two numbers."""
    return (a - b)


def multiply(a, b):
    """Return the product of two numbers."""
    return (a * b)


def divide(a, b):
    """Return the quotient of two numbers."""
    if b == 0:
        print("Cannot divide by zero!")
        return None

    return (a / b)


result = add(20, 10)
print("Addition =", result)

answer = subtarct(20, 10)
print("Subtraction =", answer)

multi_result = multiply(20, 10)
print("Multiplication = ", multi_result)

divi_result = divide(20, 10)
print("Division =", divi_result)
