---
name: stress-test
description: >-
  Stress-test a feature idea, plan, or design against the actual codebase before
  asking the human anything. Use when the user asks which assumption is least
  supported, wants a plan grilled or poked at, or wants requirements clarified
  before building. Not for reviewing an existing diff (use diff-vet).
---

# stress-test

Ground assumptions in reality first; ask the human only what the code cannot answer.
Rationale: [S-STRESS-TEST](../../docs/lineage.md#s-stress-test).

## When to use
- A proposal, design note, ticket, or plan exists and has not been built yet.
- The user asks "what's weakest here", "poke holes", "grill this".

## When not to use
- The code is already written: use `diff-vet`. A single-line fix: just check it.

## Inputs
The proposal text or file; the repository; any stated constraints.

## Steps
1. List the proposal's premises as short claims (each one sentence).
2. For each premise, search the code and tests for evidence (`rg -n`, `git grep -n`,
   `jj file show`). Mark it established (file:line), contradicted (file:line), or
   unresolved. Delegate long traces to `evidence-pathfinder`.
3. Apply the three moves to what survives: `[UNPROVEN PREMISE]`,
   `[COUNTEREXAMPLE]`, `[RIVAL DESIGN]` (or delegate to `design-challenger`).
4. Rank by HARD INVARIANTS > CORE GOALS > POLISH.
5. Ask the human only about unresolved premises that are genuine trade-offs or
   facts outside the repository. Offer choices, not open-ended questions.

## Output
A table: premise, status, evidence, tier. Then the single least-supported
assumption, the smallest probe that would settle it, and at most three questions.

## Verification
Every "established" or "contradicted" row cites a location a human can open.

## Stop when
Each premise is established, contradicted, or explicitly handed to the human.

## Bounded fallback
If the repository is unavailable or too large to search in reasonable time,
state the searched scope as `[0 MATCHES IN <scope>]` and ask for the relevant paths.
