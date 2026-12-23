---
name: spec-gates
description: >-
  Write an executable engineering spec organized by priority tiers (HARD
  INVARIANTS, CORE GOALS, POLISH) with explicit gates for each state change:
  trigger, precondition, blocker, bounded fallback, and anticipated downstream
  harm. Use when drafting a spec, RFC, PRD, or implementation contract. Not for
  single-file bug fixes or post-hoc review.
---

# spec-gates

A spec a reviewer can test: what must never break, what must work, and how each change is gated.
Rationale: [S-SPEC-GATES](../../docs/lineage.md#s-spec-gates).

## When to use
- Requirements exist and need to become a contract before implementation.

## When not to use
- One-file fixes (just fix and test). Reviewing a finished diff (`diff-vet`).

## Inputs
Requirements, the relevant code, and terms pinned by `type-map` where available.

## Steps
1. Tiers. HARD INVARIANTS: safety, integrity, confidentiality, data loss,
   explicit failure boundaries. CORE GOALS: what the feature is for. POLISH:
   everything else. A lower tier never justifies breaking a higher one.
2. Gates. For each state transition, a row: trigger (what starts it),
   precondition (what must hold), blocker (what forbids it), bounded fallback
   (what happens instead, with a limit on retries or time).
3. Downstream harm. For each gate, one pre-mortem line: how could this cause
   harm two steps later (data overwritten by a default, a retry storm, a
   notification sent twice)? Add a gate or invariant that prevents it.
4. Prerequisites (M5): migrations, flags, rollback, observability, tests.
5. Acceptance: each invariant and goal gets a test idea that exercises the real
   boundary, including the absent and boundary cases.

## Output
A Markdown spec with the tier lists, the gate table, the harm pre-mortem,
prerequisites, and acceptance tests. Open questions listed separately.

## Verification
Every invariant has at least one acceptance test idea; every gate has a fallback.

## Stop when
All transitions in scope have gates and the human has the open questions.

## Bounded fallback
If requirements conflict, record both and the trade-off; do not choose silently.
