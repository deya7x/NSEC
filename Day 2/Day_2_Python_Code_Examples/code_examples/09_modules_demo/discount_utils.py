"""A small user-defined module for the module-import demonstration."""


def apply_discount(amount: float, rate: float = 0.10) -> float:
    """Return the amount after applying a discount rate between 0 and 1."""
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    if not 0 <= rate <= 1:
        raise ValueError("Rate must be between 0 and 1")
    return amount * (1 - rate)
