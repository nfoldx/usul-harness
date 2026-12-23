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

Prove behavior at the real boundary, then prove the test is honest.
Rationale: [SKILL-SEAM-TDD](../../docs/lineage.md#skill-seam-tdd).

## Inputs
Caller contract, observable seam, and test runner.

## Steps
1. **RED:** Write minimal tests at the real seam for presence, absence, and boundary. Run them; verify they fail for the expected reason. For bugs, reproduce at the parent revision first (MAXIM-BASELINE).
2. **GREEN:** Edit production code only. Never weaken, skip, or rewrite RED tests; if a test is wrong, stop and say why first.
3. **REFACTOR:** Clean up structure with all tests green.
4. **WITNESS AUDIT:** Verify tests fail without the change (revert in scratch copy or trace line by line), no double replaces code under test (`usul_witness.py mock-scan` / `exercise`), and assertions are not shallow. Prefer `independent-verifier`.

## Hint mode (learning)
When the user says they are learning, offer only the next step (seam, failing assertion, or question)—do not write the solution unless asked. Why: [MECH-LEARN](../../docs/lineage.md#mech-learn).

## Output
Tests, change, exact RED/GREEN commands and results, and witness-audit result.

**Done when:** Presence, absence, and boundary pass, RED showed the intended failure, and the audit finds no mask.
**Fallback:** If the real seam requires an external service, test the nearest boundary and record `[UNWIRED GAP]`.
