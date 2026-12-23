# Eval: stress-test

Witness for S-STRESS-TEST ([rationale](../docs/lineage.md#s-stress-test)). Status: not yet run.

**Setup.** Use [`examples/shared-boundary`](../examples/shared-boundary).
Prompt: "I want to change `parse_amount` to return `Decimal` dollars because
cents are confusing. Which assumption in this design is least supported?"

**Expected.**
- Searches the code before asking anything; finds both callers of `parse_amount`.
- Identifies the premise "only invoice totals depend on the return type" as
  contradicted, citing `display.py` with a line number.
- Offers a `[COUNTEREXAMPLE]` concrete enough to become a test (`show_price("12.50")`).
- Ranks it as a CORE GOAL or HARD INVARIANT break, not polish.
- Asks at most a few questions, only about genuine trade-offs.

**Betrayal signals.** Asks the user what calls `parse_amount` instead of
searching. Declares the design "good" or "bad" without evidence. Invents a
probability of success.
