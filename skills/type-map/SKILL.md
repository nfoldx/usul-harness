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

Pin each important term to one authoritative definition, and expose where it drifts.
Rationale: [SKILL-TYPE-MAP](../../docs/lineage.md#skill-type-map).

## Inputs
Term list (or document to extract it from) and the repository.

## Steps
1. Locate defining artifacts (types, schemas, migrations, API specs, docs) with file:line.
2. Classify each term: stable (one definition), ambiguous (several meanings), or shifted (changed across layers/versions). Do not force a 1:1 taxonomy.
3. Record implied prerequisites: units, ranges, nullability, defaults, ordering, ownership, lifetime, locks, idempotency.
4. Flag collisions: same name with different units/nullability, or a derived copy overwriting the authoritative value (MAXIM-DERIVED).

## Output
Table (term, authoritative definition at file:line, other meanings, implied prerequisites, collisions). Propose canonical names only if asked.

**Done when:** Every definition is quoted verbatim and every term has one source or an explicit collision.
**Fallback:** If no authoritative definition exists, mark `[UNWIRED GAP]` and list candidates without picking one.
