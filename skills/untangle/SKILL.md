---
name: untangle
description: >-
  Compare sibling implementations or rival designs by stripping shared
  boilerplate and exposing the real differences, then decide what to unify and
  what to keep separate. Use before consolidating duplicate code, extracting a
  shared helper, or choosing between architectures. Not for one-line renames.
---

# untangle

Unify what is truly shared; keep separate what differs in a way that matters.
Rationale: [S-UNTANGLE](../../docs/lineage.md#s-untangle).

## When to use
- Two or more similar functions, modules, or services are candidates for merging.
- Two or more designs compete for the same goal.

## When not to use
- Mechanical renames or formatting. A single implementation with no sibling.

## Inputs
The candidate implementations or design descriptions; their callers and tests.

## Steps
1. Align the candidates side by side. Remove lines that are identical in effect.
2. For each remaining difference, determine whether it is incidental (naming,
   ordering with no effect) or consequential (different contract, error
   handling, units, concurrency, callers' expectations). Cite file:line.
3. For consequential differences, find the caller or test that depends on each
   behavior (`usul_witness.py callers`). A difference no caller depends on is a
   candidate for unification; one a caller depends on is a hard divergence.
4. For rival designs, apply `[RIVAL DESIGN]` in both directions and compare
   against HARD INVARIANTS > CORE GOALS > POLISH.

## Output
Two lists: Shared kernel (unify), Hard divergence (keep separate), each with
evidence. Then a recommendation the human can accept or reject, with the
caller that would break if the divergence were erased.

## Verification
Every "hard divergence" names a dependent caller or test.

## Stop when
Every difference is classified with evidence.

## Bounded fallback
If callers cannot be enumerated (dynamic dispatch, external consumers), mark the
difference hard divergence by default and say why.
