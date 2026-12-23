---
name: witness-crew
description: >-
  Organize a multi-agent investigation or build in which investigation,
  challenge, implementation, and verification are done by separate agents, then
  reconcile conflicting findings for the human. Use for complex investigations,
  architecture comparisons, or multi-slice builds that benefit from independent
  witnesses. Not for single-file lookups or quick edits.
---

# witness-crew

Separate roles so no single agent both claims and confirms.
Rationale: [SKILL-WITNESS-CREW](../../docs/lineage.md#skill-witness-crew).

## Inputs
Question or `stack-plan` slices, and the repository.

## Steps
1. **Investigate:** `evidence-pathfinder` traces facts—pass the question only, not your hypothesis.
2. **Challenge:** `design-challenger` challenges the design or findings.
3. **Implement (builds only):** Author implements one slice at a time (isolated workspace when available).
4. **Verify:** `independent-verifier` checks each slice without fixing it.
5. **Reconcile:** First check if conflicts differ in revision, environment, or scope. Otherwise weigh current code/live state over older reports, recent over stale, specific over general. Same source read twice = one witness.

## Output
Each role's output kept separate, then a reconciliation table (claim, witnesses, agreement, resolution, remaining doubt). Decisions stay with the human.

**Done when:** Every reconciled claim lists independent witnesses and all claims are resolved or explicitly contested.
**Fallback:** If subagents are unavailable, run roles sequentially yourself, label the loss of independence, and keep outputs separate.
