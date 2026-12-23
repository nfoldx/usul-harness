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

Separate the roles so no single agent both makes a claim and confirms it.
Rationale: [S-WITNESS-CREW](../../docs/lineage.md#s-witness-crew).

## When to use
- The question is large enough that independent investigation adds value.
- A build has several slices and an independent verifier is warranted.

## When not to use
- One file, one question, one quick edit.

## Inputs
The question or the `stack-plan` slices; the repository.

## Steps
1. Investigate: `evidence-pathfinder` traces facts. Give it the question only,
   not your hypothesis.
2. Challenge: `design-challenger` challenges the design or the findings.
3. Implement (builds only): the main agent or a dedicated author implements one
   slice at a time, in an isolated workspace when available.
4. Verify: `independent-verifier` checks each slice. It did not write the code
   and must not fix it.
5. Reconcile. For conflicting findings: first check whether they concern
   different revisions, environments, or scopes. If they truly conflict, weigh
   current code and live state over older reports, recent over stale, specific
   over general, and show the reasoning. Agents that read the same source count
   as one witness.

## Output
Each role's findings, kept separate, then a reconciliation table: claim,
witnesses, agreement, resolution, remaining doubt. Decisions stay with the human.

## Verification
Every reconciled claim lists its independent witnesses.

## Stop when
All claims are reconciled or explicitly left contested.

## Bounded fallback
If subagents are unavailable, run the roles sequentially yourself, label the
loss of independence, and keep each role's output separate.
