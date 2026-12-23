# Shared boundary (worked example for MAXIM-CALLERS)

Synthetic. A tempting refactor keeps the author's test green and breaks a
caller that was not in the diff. Rationale: [MECH-CALLERS](../../docs/lineage.md#mech-callers).

- [`money.py`](money.py) — `parse_amount` returns integer cents.
- [`invoice.py`](invoice.py) — caller A sums cents.
- [`display.py`](display.py) — caller B formats cents as dollars.
- [`proposal/money.py`](proposal/money.py) — "simplify: return `Decimal` dollars".
- [`proposal/test_invoice.py`](proposal/test_invoice.py) — the author updated
  caller A's test to match.

```text
python3 -B ../../scripts/usul_witness.py callers --symbol parse_amount --root .
```

lists both callers before the change. Apply both proposal files in a scratch
copy and run `python3 -B -m unittest discover -s tests -t .`: the invoice test
passes and `test_price_label` fails (`$0.12` instead of `$12.50`).
