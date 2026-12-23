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

A testable contract: what must never break, what must work, and how each change is gated.
Rationale: [SKILL-SPEC-GATES](../../docs/lineage.md#skill-spec-gates).

## Inputs
Requirements, relevant code, and `type-map` definitions where available.

## Steps
1. **Tiers:** HARD INVARIANTS (safety, integrity, confidentiality, data loss, failure boundaries), CORE GOALS, POLISH. A lower tier never justifies breaking a higher one.
2. **Gates:** For each state transition, specify trigger, precondition, blocker, and bounded fallback (with retry/time limits).
3. **Downstream harm:** One pre-mortem line per gate (e.g., default overwrite, retry storm, duplicate notification); add a gate/invariant to prevent it.
4. **Prerequisites (MAXIM-PREREQS):** migrations, flags, rollback, observability, tests.
5. **Acceptance:** Real-boundary test ideas per invariant/goal, including absent and boundary cases.

## Output
Markdown spec with tiers, gate table, harm pre-mortem, prerequisites, acceptance tests, and separate open questions.

**Done when:** Every invariant has an acceptance test idea, every gate has a bounded fallback, and open questions are handed to the human.
**Fallback:** If requirements conflict, record both and the trade-off; do not choose silently.
