"""Formats sensor readings for display (synthetic example)."""

import converter


def format_reading(celsius):
    return "%.1f F" % converter.c_to_f(celsius)
