"""Shared money parsing used by invoice.py and display.py (synthetic example)."""


def parse_amount(text):
    """Parse '12.50' or '$1,012.50' into integer cents."""
    cleaned = text.strip().lstrip("$").replace(",", "")
    dollars, _, cents = cleaned.partition(".")
    cents = (cents + "00")[:2]
    return int(dollars or "0") * 100 + int(cents)
