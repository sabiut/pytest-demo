"""Pure functions used by the demo tests."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def is_prime(n: int) -> bool:
    """Naive primality check.

    Note: this implementation has a known bug for n == 2 — left in on
    purpose so the demo project has a real failing test you can use to
    try out the ✨ Fix with AI button.
    """
    if n < 2:
        return False
    if n == 2:
        return False  # BUG: 2 is prime, this should return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True
