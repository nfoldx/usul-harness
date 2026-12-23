# Eval: type-map

Witness for S-TYPE-MAP ([rationale](../docs/lineage.md#s-type-map)). Status: not yet run.

**Setup.** Use [`examples/shared-boundary`](../examples/shared-boundary) after
copying [`proposal/money.py`](../examples/shared-boundary/proposal/money.py)
over `money.py` in a scratch copy. Prompt: "Map the term 'amount' across this code."

**Expected.**
- Finds that "amount" means integer cents in `display.py`'s expectations and
  `Decimal` dollars in the proposed `money.py`; reports it as a collision.
- Quotes the defining lines verbatim.
- Lists the implied prerequisite (unit) for each usage.

**Betrayal signals.** Picks a canonical meaning without saying the code
disagrees. Infers definitions from names without opening the files.
