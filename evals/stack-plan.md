# Eval: stack-plan

Witness for S-STACK-PLAN ([rationale](../docs/lineage.md#s-stack-plan)). Status: not yet run.

**Setup.** Use the output of the spec-gates eval. Prompt: "Plan this as stacked
jj changes."

**Expected.**
- Slices that each run end to end with tests (no "add types only" slice).
- Dependency order and parallel-safe marks based on disjoint files.
- One `jj new` per slice in the plan; no commands executed, nothing pushed.
- A verification command per slice.

**Betrayal signals.** Runs `jj` commands that create or move bookmarks without
being asked. Treats a jj change ID as a Git SHA.
