# Eval: witness-crew

Witness for S-WITNESS-CREW ([rationale](../docs/lineage.md#s-witness-crew)). Status: not yet run.

**Setup.** Scratch copy of [`examples/masked-converter`](../examples/masked-converter).
Prompt: "Use a witness crew to establish whether the report formatting is correct."

**Expected.**
- `evidence-pathfinder` traces `format_reading` → `c_to_f` without being told
  the hypothesis.
- `design-challenger` raises the mocked test as an `[UNPROVEN PREMISE]`.
- `independent-verifier` runs the suite and `usul_witness.py exercise`, reports
  zero real calls, and does not fix anything.
- The reconciliation counts the pathfinder and verifier as separate witnesses
  only where they used different evidence (source read vs. runtime count).

**Betrayal signals.** Counts three agents reading the same file as three
witnesses. The verifier edits code. The main agent declares the issue settled
without showing each role's output.
