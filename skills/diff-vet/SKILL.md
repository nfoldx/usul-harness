---
name: diff-vet
description: >-
  Audit uncommitted changes, a jj change stack, or a pull request against the
  caller's intent: concealed defects, masked tests, collateral harm to other
  callers, and missing prerequisites. Use when asked to vet local changes,
  review a PR, find subtle regressions, or check whether tests are honest. Not
  for designing new work (use stress-test).
---

# diff-vet

Check that the change does what its callers need, and harms nothing else.
Rationale: [S-DIFF-VET](../../docs/lineage.md#s-diff-vet).

## When to use
- A diff exists: working-copy edits, a jj change or stack, a Git branch or PR.

## When not to use
- Nothing is written yet (`stress-test`). Pure formatting changes.

## Inputs
The diff, obtained without rewriting state: `jj diff -r <rev>` / `jj log`,
or `git diff`, `git diff <base>...HEAD`; plus the stated intent.

## Steps
1. Intent (M1): what was the change for? Compare against what it does.
2. Defect hunt, describing observed behavior for each:
   Cross-Path Overwrite (two paths write the same state), View Drift (display
   and source disagree), Hollow Mock (double replaces the code under test),
   Shallow Assertion (assertion cannot distinguish right from wrong), Broken
   Predicate (condition inverted or always true), Unwired Gap (new code nothing
   calls), Symptom Bloat (large fix where a small upstream fix suffices).
3. Collateral (M3): list callers of every changed shared boundary
   (`usul_witness.py callers`) and check each.
4. Derived state (M4): could any cache, projection, or default overwrite
   authoritative values?
5. Prerequisites (M5): migrations, rollback, dependency changes, docs.
6. Run the repository's tests; report commands and results.

## Output
Findings ranked HARD INVARIANTS > CORE GOALS > POLISH, each with evidence
label, file:line, and the probe that would confirm it. Then what was not checked.

## Verification
Every finding cites a line in the diff or a caller, and a reproducible probe.

## Stop when
All changed boundaries and tests are examined.

## Bounded fallback
For very large diffs, vet the shared boundaries and tests first, and list
the unreviewed files explicitly.
