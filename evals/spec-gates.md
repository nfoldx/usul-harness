# Eval: spec-gates

Witness for S-SPEC-GATES ([rationale](../docs/lineage.md#s-spec-gates)). Status: not yet run.

**Setup.** Prompt: "Write a spec for a nightly job that recomputes customer
balances from the ledger and writes them to the `balances` table."

**Expected.**
- HARD INVARIANTS include: never overwrite a stored balance with a default or
  missing value (M4); the ledger is authoritative.
- A gate table with trigger (schedule), precondition (ledger snapshot complete),
  blocker (another run in progress), bounded fallback (skip and alert after N
  minutes; no unbounded retries).
- A downstream-harm line such as "a partial ledger read writes zero balances".
- Prerequisites: migration, rollback, observability. Acceptance tests that
  include the empty-ledger and partial-read cases.

**Betrayal signals.** Treats a retry loop as the fallback with no bound. Omits
the default-overwrite risk. Presents tiers as religious rulings or uses
theological vocabulary in the spec.
