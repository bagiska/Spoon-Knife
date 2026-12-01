def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers and handle division by zero."""
    if b == 0:
        return "Делить на ноль нельзя!"
    return a / b

def power(a, b):
    """Raise a to the power of b."""
    return a ** b

def modulo(a, b):
    """Return the remainder of division."""
    if b == 0:
        return "Делить на ноль нельзя!"
    return a % b

