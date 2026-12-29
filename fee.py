RATES: dict[str, int] = {"standard": 100, "priority": 150, "express": 200}


def calculate_fee(kind: str, quantity: int) -> int:
    """Return the total fee. Raise ValueError for invalid input."""
    if kind not in RATES:
        raise ValueError(f"Unknown parcel type: {kind}")
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    return RATES[kind] * quantity
