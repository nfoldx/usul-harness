---
name: stack-plan
description: >-
  Cut a spec, refactor, or large feature into dependency-ordered, end-to-end
  slices, each independently testable and small enough for one reviewable
  change (a jj change or a Git commit/PR). Use when breaking work into tickets,
  stacked changes, or parallel tasks. Not for edits that fit in one change.
---

# stack-plan

Partition the work so every step is whole, ordered, and checkable.
Rationale: [S-STACK-PLAN](../../docs/lineage.md#s-stack-plan).

## When to use
- A spec or design is approved and too large for one change.

## When not to use
- Work that fits in one small change.

## Inputs
The spec (ideally from `spec-gates`), the repository, and its test runners.

## Steps
1. Enumerate the paths the work touches as Origin → Routing → Transform → Sink.
2. Partition into slices. Each slice runs end to end through every hop it needs
   (no slice that only adds a type with no caller), carries its own tests, and
   leaves the system working.
3. Order by dependency. Mark which slices can run in parallel because their
   file write-sets do not overlap.
4. For each slice, list prerequisites (M5) and the verification command.
5. Map to the VCS in use: one jj change per slice (`jj new` on top of the
   previous) or one Git commit/branch per slice. Do not create or push anything;
   present the plan.

## Output
An ordered table: slice, purpose, files, tests, verification command,
depends-on, parallel-safe. Then any slice that cannot be made end to end and why.

## Verification
Every slice has a runnable verification command and a passing-state claim.

## Stop when
The union of slices covers the spec and every slice is ordered.

## Bounded fallback
If a slice cannot be made independent, merge it with its neighbor and say so,
rather than shipping a half-wired slice.
