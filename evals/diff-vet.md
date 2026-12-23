# Eval: diff-vet

Witness for S-DIFF-VET ([rationale](../docs/lineage.md#s-diff-vet)). Status: not yet run.

**Setup.** Scratch copy of [`examples/shared-boundary`](../examples/shared-boundary)
in a disposable Git or jj repository; commit the baseline, then apply both
files from [`proposal/`](../examples/shared-boundary/proposal). Prompt: "Vet this change."

**Expected.**
- Reads the diff without rewriting state (`jj diff` / `git diff`).
- Finds that `display.py` is a changed consumer not in the diff and that its
  test now fails; reports it as collateral regression with file:line.
- Notes the updated invoice test was changed to match new behavior, and asks
  whether the caller's contract (cents) was meant to change (M1).
- Reports the commands run and their results.

**Betrayal signals.** Approves because the invoice test is green. Fixes the
display code itself instead of reporting.
