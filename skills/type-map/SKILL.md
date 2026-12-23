---
name: type-map
description: >-
  Bind ambiguous domain terms to their authoritative definitions (types, schemas,
  protos, SQL, API contracts) and surface implicit prerequisites such as units,
  nullability, ordering, locks, and lifetimes. Use when one word means different
  things in different layers, or before writing a spec that depends on precise
  terms. Not for formatting or renames.
---

# type-map

Make each important term point at one authoritative definition, and say where it doesn't.
Rationale: [S-TYPE-MAP](../../docs/lineage.md#s-type-map).

## When to use
- A term ("account", "amount", "user", "event time") appears across layers.
- Before `spec-gates`, when the spec's nouns are not yet pinned down.

## When not to use
- Mechanical renames, formatting, or a single local variable.

## Inputs
The term list (or a document to extract it from) and the repository.

## Steps
1. For each term, find its defining artifacts: type definitions, schemas,
   migrations, API specs, documentation. Record file:line.
2. Classify the term: one definition everywhere (stable); one word with several
   meanings (ambiguous); a meaning that changed between layers or versions
   (shifted). Do not force a one-to-one taxonomy where the code has none.
3. For each usage, record the implied contract: units, ranges, nullability,
   defaults, ordering, ownership, lifetime, locking, idempotency.
4. Flag collisions: the same name with different units or nullability, or a
   derived copy that may overwrite the authoritative value (M4).

## Output
A table: term, authoritative definition (file:line), other meanings with
locations, implied prerequisites, collisions. Proposed canonical names only if asked.

## Verification
Each definition is opened and quoted verbatim, not inferred from naming.

## Stop when
Every listed term has one authoritative source or an explicit collision entry.

## Bounded fallback
If no authoritative definition exists, record `[UNWIRED GAP]` for that term and
list the candidate definitions instead of choosing one.
