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

Check that the change serves its callers and harms nothing else.
Rationale: [SKILL-DIFF-VET](../../docs/lineage.md#skill-diff-vet).

## Inputs
Diff obtained without rewriting state (`jj diff -r <rev>` / `jj log`, or `git diff` / `git diff <base>...HEAD`) and stated intent.

## Steps
1. **Intent (MAXIM-INTENT):** Compare stated purpose with actual behavior.
2. **Defect hunt** (describe observed behavior): Cross-Path Overwrite, View Drift, Hollow Mock, Shallow Assertion, Broken Predicate, Unwired Gap, Symptom Bloat.
3. **Collateral (MAXIM-CALLERS):** Check callers of every changed shared boundary (`usul_witness.py callers`).
4. **Derived state (MAXIM-DERIVED):** Check caches, projections, or defaults overwriting authoritative values.
5. **Prerequisites (MAXIM-PREREQS):** migrations, rollback, dependencies, docs.
6. Run the repo's tests; report exact commands and results.

## Output
Findings ranked HARD INVARIANTS > CORE GOALS > POLISH, each with evidence label, file:line, and confirming probe, plus what was not checked.

**Done when:** All changed boundaries and tests are examined, with every finding citing a line and a reproducible probe.
**Fallback:** For very large diffs, vet shared boundaries and tests first and list unreviewed files explicitly.
