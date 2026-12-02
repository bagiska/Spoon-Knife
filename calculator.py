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


def minimum(a, b):
    """Return the minimum value"""
    if a < b:
        return a
    return b


def maximum(a, b):
    """Return the maximum value"""
    if a > b:
        return a
    return b


def average(a, b):
    """Return the average value"""
    return (a + b) / 2


def difference(a, b):
    """Return absolute difference"""
    return abs(a - b)


def discount(price: float, percent: float) -> float:
    """Calculate the price after applying a discount."""

    if price < 0:
        raise ValueError("Price cannot be negative")

    if not 0 <= percent <= 100:
        raise ValueError("Discount must be between 0 and 100")

    return price - price * percent / 100


def calculate_progress(completed: int, total: int) -> float:
    """Calculate the percentage of task completion"""

    if total <= 0:
        raise ValueError("The total number of tasks must be greater than zero")

    if completed < 0:
        raise ValueError("The number of completed tasks cannot be negative")

    if completed > total:
        raise ValueError("The number of completed tasks cannot exceed the total number")

    return completed / total * 100

