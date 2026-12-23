---
name: seam-tdd
description: >-
  Implement a feature or fix test-first: RED, GREEN, REFACTOR, then WITNESS
  AUDIT. Tests exercise presence, absence, and a boundary at the real seam, and
  the failing test's intent is preserved during GREEN. Use for production code
  changes and reproducible bugs. Not for documentation-only edits or read-only
  investigation. If the user is learning, offer hints instead of the solution.
---

# seam-tdd

Make the test prove the behavior at the real boundary, then prove the test is honest.
Rationale: [S-SEAM-TDD](../../docs/lineage.md#s-seam-tdd).

## When to use
- New behavior, or a bug that can be reproduced.

## When not to use
- Docs-only edits; read-only questions.
- The user said they are learning or practicing: switch to hint mode (below).

## Inputs
The contract (caller's need), the seam where behavior is observable, the test runner.

## Steps
1. RED. Write the smallest tests at the real seam: presence (the behavior
   happens), absence (it does not happen when it should not), boundary (the
   edge value or state). Run them; they must fail for the expected reason.
   For a bug, reproduce at the parent revision first (M2).
2. GREEN. Change production code only. Do not weaken, skip, or rewrite the RED
   tests; if a test is wrong, stop and say why before changing it.
3. REFACTOR. Improve structure with all tests green.
4. WITNESS AUDIT. Check that the tests would fail without the change (revert the
   production change in a scratch copy, or reason line by line), that no double
   replaces the code under test (`usul_witness.py mock-scan` / `exercise`), and
   that assertions are not shallow. Prefer `independent-verifier` for this step.

## Hint mode (learning)
Offer the next step only: which seam to test, which failing assertion to write,
or a question to check understanding. Do not write the solution unless asked.
Why: [D-LEARN](../../docs/lineage.md#d-learn).

## Output
The tests, the change, the exact commands with RED and GREEN results, and the
witness-audit result.

## Verification
RED output shows the intended failure; GREEN output shows it passing; audit shows
the test fails without the change.

## Stop when
All three test kinds pass and the audit finds no mask.

## Bounded fallback
If the real seam cannot be exercised locally (external service), say so, use a
contract test at the nearest boundary, and record the remaining `[UNWIRED GAP]`.
