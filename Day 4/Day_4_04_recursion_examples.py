"""Day 4: Recursion, factorial and Fibonacci with memoization."""
from __future__ import annotations
from functools import lru_cache


def factorial(n: int) -> int:
    """n! using recursion. Domain: non-negative integers."""
    if n < 0:
        raise ValueError("factorial is not defined for negative integers")
    if n in (0, 1):  # Base case
        return 1
    return n * factorial(n - 1)  # Recursive case


def fibonacci_naive(n: int) -> int:
    """Simple recursive Fibonacci; intentionally inefficient for demonstration."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


@lru_cache(maxsize=None)
def fibonacci_cached(n: int) -> int:
    """Memoized Fibonacci: each subproblem is calculated only once."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci_cached(n - 1) + fibonacci_cached(n - 2)


def main() -> None:
    print("5! =", factorial(5))
    print("First 10 Fibonacci values:", [fibonacci_cached(i) for i in range(10)])
    print("Fibonacci(35), cached =", fibonacci_cached(35))
    print("Compare naive and cached implementations with small n first.")


if __name__ == "__main__":
    main()
