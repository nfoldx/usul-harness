# Masked converter (worked example for COMMIT-EVIDENCE)

Synthetic. Shows how a passing test can conceal a broken contract, and what
evidence resolves it. Rationale and full walk-through:
[MECH-MOCK](../../docs/lineage.md#mech-mock).

- [`converter.py`](converter.py) — `c_to_f` is defective: it applies the
  Fahrenheit-to-Celsius formula.
- [`report.py`](report.py) — `format_reading` calls the converter.
- [`tests/test_report.py`](tests/test_report.py) — **the test under review**:
  patches `converter.c_to_f` and passes regardless of the defect.
- [`resolution/test_converter_boundary.py`](resolution/test_converter_boundary.py)
  — the real-boundary test that resolves the missing evidence.
- [`resolution/converter.py`](resolution/converter.py) — the fix.

Try it (from this directory, in a scratch copy if you plan to edit):

```text
python3 -B -m unittest discover -s tests -t .                                   # green
python3 -B ../../scripts/usul_witness.py mock-scan --target converter.c_to_f --tests tests
python3 -B ../../scripts/usul_witness.py exercise --target converter.c_to_f --project . --tests tests
```

Then copy the boundary test into `tests/`, watch it fail, apply the fix, and
watch it pass. Note that −40 is a fixed point of both formulas: asserting only
that value would be a Shallow Assertion.
