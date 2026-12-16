"""Demonstrate basic Python functions."""


def greet():
    """Print a welcome message."""
    print("Welcome to Python Functions!")


def square(number):
    """Return the square of a number."""
    return (number * number)


def check_even_odd(nos):
    """Print whether a number is even or odd."""
    if nos % 2 == 0:
        print(nos, "is Even.")
    else:
        print(nos, "is Odd.")


greet()

result = square(8)
print(result)

check_even_odd(99)
