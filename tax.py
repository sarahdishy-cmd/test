"""tax.py  1 Simple sales tax helper

Provides:
- total_price(price, tax_rate, round_cents=True): returns the total price after applying sales tax.

Example:
    >>> total_price(100.0, 7.5)
    107.5
    >>> total_price(19.99, 8.25)
    21.61
"""
from __future__ import annotations

def total_price(price: float, tax_rate: float, round_cents: bool = True) -> float:
    """
    Calculate the total price after applying sales tax.

    Args:
        price: Pre-tax price (must be >= 0).
        tax_rate: Sales tax rate as a percentage (e.g. 7.5 for 7.5%). Must be >= 0.
        round_cents: If True, round the result to 2 decimal places (typical for currency).

    Returns:
        The total price including sales tax.

    Raises:
        ValueError: if price or tax_rate is negative.
    """
    if price < 0:
        raise ValueError("price must be non-negative")
    if tax_rate < 0:
        raise ValueError("tax_rate must be non-negative")

    total = price * (1 + tax_rate / 100)
    return round(total, 2) if round_cents else total