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
Rationale: [SKILL-BACKPASS](../../docs/lineage.md#skill-backpass); charter rule: [MECH-CHARTER](../../docs/lineage.md#mech-charter).

## Inputs
Only evidence the user explicitly names (paths or pasted text). Usul never collects transcripts; if none are given, ask which files may be read.

## Steps
1. Confirm scope: list files to read; wait for confirmation if any may hold private content.
2. Extract observations (friction, location, effect). Quote minimally; omit secrets/personal data.
3. Corroborate: require at least two independent sessions or sources; list single occurrences as notes.
4. Check enforcement: if a hook/test already enforces a rule, propose dropping the prose duplicate.
5. Propose diffs (file, old, new, evidence, how to verify). Never edit; changes to `docs/lineage.md` are proposals for the author only.

## Output
Observations with sources, qualifying proposals as diffs, and single-occurrence notes. No edits.

**Done when:** All provided evidence is classified and every proposal cites two or more independent observations.
**Fallback:** If evidence is insufficient for any proposal, say so; do not lower the bar.
