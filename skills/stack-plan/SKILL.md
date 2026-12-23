---
name: stack-plan
description: >-
  Cut a spec, refactor, or large feature into dependency-ordered, end-to-end
  slices, each independently testable and small enough for one reviewable
  change (a jj change or a Git commit/PR). Use when breaking work into tickets,
  stacked changes, or parallel tasks. Not for edits that fit in one change.
---

# stack-plan

Partition work so every step is whole, ordered, and checkable.
Rationale: [SKILL-STACK-PLAN](../../docs/lineage.md#skill-stack-plan).

## Inputs
Approved spec (ideally from `spec-gates`), repository, and test runners.

## Steps
1. Map paths as Origin → Routing → Transform → Sink.
2. Cut into end-to-end slices (no type-only slices without a caller), each with its own tests and leaving the system working.
3. Order by dependency; mark parallel-safe slices with disjoint write sets.
4. List prerequisites (MAXIM-PREREQS) and a runnable verification command per slice.
5. Map to the VCS (`jj new` per slice or one Git commit/branch per slice). Present the plan; create or push nothing.

## Output
Ordered table (slice, purpose, files, tests, verification command, depends-on, parallel-safe), plus any slice that cannot be end-to-end and why.

**Done when:** Slices cover the spec, are ordered, and each has a runnable verification command.
**Fallback:** If a slice cannot be independent, merge it with its neighbor rather than shipping a half-wired slice.
