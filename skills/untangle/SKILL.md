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
Rationale: [SKILL-UNTANGLE](../../docs/lineage.md#skill-untangle).

## Inputs
Candidate implementations or design descriptions, their callers, and their tests.

## Steps
1. Align candidates side by side; strip lines identical in effect.
2. Classify remaining differences as incidental (naming, no-op ordering) or consequential (contract, errors, units, concurrency, caller expectations) with file:line.
3. Find the caller or test behind each consequential difference (`usul_witness.py callers`). Unused differences can unify; used ones are hard divergences.
4. For rival designs, apply `[RIVAL DESIGN]` both ways and rank HARD INVARIANTS > CORE GOALS > POLISH.

## Output
Two lists—Shared kernel (unify) and Hard divergence (keep separate)—with evidence, plus a recommendation naming any caller broken by naive unification.

**Done when:** Every difference is classified with evidence and every hard divergence names a dependent caller or test.
**Fallback:** If callers cannot be enumerated (dynamic dispatch, external consumers), treat the difference as a hard divergence and say why.
