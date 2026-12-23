---
name: backpass
description: >-
  Run a retrospective over explicitly authorized local evidence (files the user
  names, test logs, notes) to find recurring friction and propose rule or skill
  changes. Requires repeated independent observations before proposing any
  persistent change. Only proposes; never edits rules, skills, or the charter
  itself. Use when the user asks for a retro or wants to tune Usul from real use.
---

# backpass

Look back honestly, propose carefully, and leave the decision with the human.
Rationale: [S-BACKPASS](../../docs/lineage.md#s-backpass); the charter rule is
[D-CHARTER](../../docs/lineage.md#d-charter).

## When to use
- The user asks for a retrospective, or to tune rules or skills from experience.

## When not to use
- No evidence has been provided. Do not go looking for transcripts.

## Inputs
Only evidence the user explicitly names for this purpose (paths or pasted text).
Usul does not collect transcripts; if none are given, ask which files may be read.

## Steps
1. Confirm scope: list the files you will read and wait for confirmation if any
   may contain private content.
2. Extract observations: a friction point, where it occurred, and its effect.
   Quote minimally; never copy secrets or personal data into the output.
3. Corroborate: an observation qualifies only if it recurs in at least two
   independent sessions or sources. Single occurrences are listed as notes.
4. Check enforcement: if a rule is already enforced by a hook or test, propose
   removing the prose duplicate rather than adding more.
5. Propose: for each qualifying observation, a specific change (file, old text,
   new text) with the evidence and what would show the change worked.
   Changes to `docs/lineage.md` (the charter) are proposals for the author only.

## Output
Observations with sources, qualifying proposals as diffs, and notes. No edits.

## Verification
Each proposal cites two or more independent observations.

## Stop when
All provided evidence is read and classified.

## Bounded fallback
If the evidence is insufficient for any proposal, say so; do not lower the bar.
