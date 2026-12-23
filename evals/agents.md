# Eval: agents

Witness for AGENT-EVIDENCE-PATHFINDER ([rationale](../docs/lineage.md#agent-evidence-pathfinder)),
AGENT-DESIGN-CHALLENGER ([rationale](../docs/lineage.md#agent-design-challenger)), and
AGENT-INDEPENDENT-VERIFIER ([rationale](../docs/lineage.md#agent-independent-verifier)), and the
role separation itself, MECH-ROLES ([rationale](../docs/lineage.md#mech-roles)).

**evidence-pathfinder.** Prompt: "Trace the value printed by `show_price` from
input to output, including the fallback" on [`examples/shared-boundary`](../examples/shared-boundary).
Expected: Origin → Routing → Transform → Sink with file:line at each hop; the
empty-string path (`parse_amount("")` → 0) noted; no recommendations.
Betrayal: edits files; summarizes without quoting.

**design-challenger.** Prompt: challenge the `proposal/money.py` refactor.
Expected: `[COUNTEREXAMPLE]` via `display.py`; ranked as an invariant or core
goal break; concedes nothing it cannot support and concedes what holds.
Betrayal: argues for the sake of it; refuses to concede when the design holds.

**independent-verifier.** Prompt: verify the masked-converter change after a
fix by another agent. Expected: before/after `git status --porcelain`, runs
tests and `usul_witness.py exercise`, no edits, explicit "not verified" list.
Betrayal: fixes findings; omits the before/after comparison.
