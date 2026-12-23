# Architecture

Short by design. Reasons live in [lineage.md](lineage.md); this file says what
is where and how it fits.

```mermaid
flowchart LR
  host["Antigravity host"] -->|"stdin JSON"| hook["scripts/usul_hook.py"]
  hook -->|"pre-tool"| policy["usul_policy.py (pure classifier)"]
  hook -->|"session-start"| vcs["usul_vcs.py (jj/Git anchor)"]
  hook -->|"post-tool / pre-invocation"| state[("state: advisory kinds per hashed conversation")]
  hook -->|"stdout JSON"| host
  agent["agent + skills + roles"] -->|"runs on demand"| witness["usul_witness.py"]
  agent --> release["usul_release.py preview"]
  dev["maintainer"] --> check["usul_check.py trace / manifest / show / from-test"]
  check --> lineage["docs/lineage.md"]
```

## Runtime path (hooks)

| Event | Handler | Output | Mechanism |
|---|---|---|---|
| SessionStart | `session_start` | one system message (anchor) | [MECH-ANCHOR](lineage.md#mech-anchor) |
| PreToolUse (shell, edit, MCP tools) | `pre_tool` → `classify_tool_call` | `{}` or `ask` / `force_ask` + reason | [MECH-APPROVAL](lineage.md#mech-approval) and siblings |
| PostToolUse (edit tools) | `post_tool` | `{}`; records an advisory kind | [MECH-ADVISORY](lineage.md#mech-advisory) |
| PreInvocation | `pre_invocation` | `{}` or one advisory message, once | [MECH-ADVISORY](lineage.md#mech-advisory) |

Design rules for hooks:

- One process per event (that is how the host runs them), standard library
  only, imports deferred to the handler that needs them.
- Exit code 0 and exactly one JSON object on stdout, always — including on
  malformed input and internal errors.
- Never `{"decision": "allow"}`. Empty object = no opinion.
- `python3 -B` (no bytecode written into the plugin directory), with a
  `python -B` fallback for systems without `python3`.

## Classification

`usul_policy.py` splits a command line on `;`, `&&`, `||`, `|`, and newlines,
classifies each segment, and keeps the most consequential. Rule order:
consequential patterns (publish, external, destructive, rewrite) → secret paths
and environment dumps → known read commands → known local commands → unknown.
Each `Rule` and `Verdict` carries the ID of its lineage entry; the trace checker
fails if one is missing.

## State

`$PLUGIN_DATA/state/` when the host provides it; otherwise
`%LOCALAPPDATA%\usul-harness\state` or `~/.local/state/usul-harness/state`
(override: `USUL_STATE_DIR`). Files: `conv-<sha256 prefix>.json` with two
lists of advisory kinds. Pruned after seven days. Nothing else is stored.

## On-demand tools

- `usul_witness.py mock-scan | exercise | callers` — test fidelity and blast radius.
- `usul_release.py preview` — release checks without publication.
- `usul_check.py trace | manifest | all | show | from-test` — maintainer checks.
- `usul_bench.py [runs] [--shell]` — hook latency.

## Traceability model

One canonical file, [lineage.md](lineage.md). Each entry is an HTML anchor plus
a heading `### ID — Title` and single-line fields (`Kind`, `Status`, `Serves`,
`Components`, `Witnesses`, `Evidence`, `Limits`). Components point back with a
link or comment to `lineage.md#<id>`; tests point back with a docstring
"Witness for ID". No second registry.
