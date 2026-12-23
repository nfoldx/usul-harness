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
Rationale: [SKILL-STRESS-TEST](../../docs/lineage.md#skill-stress-test).

## Inputs
Proposal text or file, repository, stated constraints.

## Steps
1. List the proposal's premises as short one-sentence claims.
2. Search code/tests (`rg -n`, `git grep -n`, `jj file show`). Mark each premise established (file:line), contradicted (file:line), or unresolved. Delegate long traces to `evidence-pathfinder`.
3. Apply `[UNPROVEN PREMISE]`, `[COUNTEREXAMPLE]`, `[RIVAL DESIGN]` to surviving premises (or delegate to `design-challenger`).
4. Rank: HARD INVARIANTS > CORE GOALS > POLISH.
5. Ask the human only about unresolved trade-offs or facts outside the repo—offer choices, not open-ended questions.

## Output
Table (premise, status, evidence, tier), single least-supported assumption, smallest settling probe, and at most three questions.

**Done when:** Every premise is established (with file:line), contradicted (with file:line), or handed to the human.
**Fallback:** If the repo is unavailable or too large, report `[0 MATCHES IN <scope>]` and ask for paths.
