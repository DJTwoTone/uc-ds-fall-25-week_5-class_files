def rec(n):
    """Warm-up scaffold showing base + recursive case."""
    if n == 0:
        return 0
    return 1 + rec(n - 1)
