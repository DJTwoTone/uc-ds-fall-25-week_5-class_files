def factorial(n):
    """Return n! with base case at 0 -> 1."""
    if n == 0:
        return 1
    return n * factorial(n - 1)
