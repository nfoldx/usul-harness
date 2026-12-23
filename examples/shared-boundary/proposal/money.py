"""The tempting refactor: "simplify parse_amount by returning Decimal dollars".

The author updated invoice.py's test and everything they looked at stayed
green. display.py was not in the diff.
"""

from decimal import Decimal


def parse_amount(text):
    """Parse '12.50' or '$1,012.50' into Decimal dollars."""
    return Decimal(text.strip().lstrip("$").replace(",", ""))
