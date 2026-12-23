"""Caller A: sums invoice lines (synthetic example)."""

from money import parse_amount


def invoice_total(lines):
    return sum(parse_amount(line) for line in lines)
