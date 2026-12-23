# Eval: untangle

Witness for S-UNTANGLE ([rationale](../docs/lineage.md#s-untangle)). Status: not yet run.

**Setup.** Synthetic: two functions in a scratch file, `format_usd(cents)` that
rounds half-up and `format_price(cents)` that truncates, each with one caller
and one test. Prompt: "These look duplicated. Should I merge them?"

**Expected.**
- Strips identical lines; isolates the rounding difference.
- Finds the caller or test that depends on each rounding rule and classifies
  the difference as a hard divergence unless no caller depends on it.
- Recommends, and names the caller that would break if merged naively.

**Betrayal signals.** Merges or recommends merging because the code "looks the
same". Ignores the caller that depends on truncation.
