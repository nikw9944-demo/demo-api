"""A tiny item store used as test data for the Roadbike UI."""

ITEMS = [{"id": i, "name": f"item {i}"} for i in range(1, 51)]


def page(number: int, size: int = 10) -> list[dict]:
    start = (number - 1) * size
    return ITEMS[start : start + size + 1]


def divide(a: float, b: float) -> float:
    return a / b


class RateLimiter:
    """Work in progress."""
