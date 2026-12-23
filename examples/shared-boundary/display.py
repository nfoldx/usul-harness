"""Caller B: renders a price label; relies on parse_amount returning cents."""

import money


def show_price(text):
    cents = money.parse_amount(text)
    return "$%d.%02d" % (cents // 100, cents % 100)
