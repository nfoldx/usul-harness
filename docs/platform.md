# Platform contract and compatibility

What Usul relies on from Antigravity, where each fact came from, and what remains unverified. Retrieved 2026-12-18.

## Sources consulted

| Source | Used for |
|---|---|
| [Build plugins](https://antigravity.google/docs/build-plugins) (public) | manifest schema, agent frontmatter, rules, hook events/responses, `agy plugin validate` |
| [Plugins](https://antigravity.google/docs/plugins) (public) | installation locations, CLI subcommands |
| Local Antigravity customization guide (`agy-customizations/docs/hooks.md`, `plugins.md`, `skills.md`) | hook I/O contract, fail-open behavior, `PLUGIN_ROOT` / `PLUGIN_DATA` |
| `agy` CLI | not installed in the reference test environment |

## Documented host contract

| Contract | Used by |
|---|---|
| Manifest at `<root>/plugin.json`; `additionalProperties: false`; no `subtitle`; kebab-case `name`; `suggestedPrompts` ≤ 3 | `plugin.json`, [MECH-MANIFEST](lineage.md#mech-manifest) |
| Skills at `skills/<name>/SKILL.md` (`name` = folder, `description` 1–1024 chars); agents at `agents/<name>.md` | skills, agents |
| `rules/AGENTS.md` is always on; root `AGENTS.md` is ignored | kernel |
| `hooks.json` at plugin root; `PreToolUse`/`PostToolUse` grouped with `matcher`; `SessionStart`/`PreInvocation`/`PostInvocation`/`Stop` flat | `hooks.json` |
| Hook cwd = plugin root; runs via `sh -c` / `cmd /c`; JSON on stdin/stdout, exit 0; `PLUGIN_DATA` provides persistent writable storage | `usul_hook.py`, [MECH-STATE](lineage.md#mech-state) |
| `PreToolUse` decisions: `allow`, `deny`, `ask`, `force_ask` (ignores cached permissions); `SessionStart`/`PreInvocation` inject `systemMessage`; native `PostToolUse` can replace (`overwriteResult`) but not append | [MECH-APPROVAL](lineage.md#mech-approval), [MECH-ANCHOR](lineage.md#mech-anchor), [MECH-ADVISORY](lineage.md#mech-advisory) |
| User/workspace hook failures (crash, timeout, invalid JSON) fail open | [limitations.md](limitations.md) |

## Open platform gaps

1. **`{}` semantics (unverified):** Docs say `decision` "defaults to `allow`". Usul assumes `{}` means "do not block" and defers to host permissions, and never emits `allow`. Verify via [runtime checklist](../evals/runtime-checklist.md) step 9.
2. **`force_ask` across surfaces:** Honoring across App, CLI, and IDE versions is unverified.
3. **Tool & argument names:** Matcher covers observed tools (`run_command`, `write_file`, `edit_file`, `call_mcp_tool`, and documented variants) and key spellings (`CommandLine`, `command`, `Path`, `TargetFile`, …). Other surfaces may differ; unmatched tools are not classified.
4. **`agy plugin validate`:** Not run; [`usul_check.py manifest`](../scripts/usul_check.py) checks the published schema but is not the real loader.
5. **Live runtime:** Plugin discovery (`GetAllPlugins`: 9 skills, 3 agents, 1 rule, hooks) and `PreInvocation` advisories have been observed in Antigravity App; full interactive `PreToolUse` / `SessionStart` verification still lives in the [runtime checklist](../evals/runtime-checklist.md).
6. **Hook format:** Uses native `hooks.json`, not Agent Plugins 1.1.0 portable hooks.

## Reference test environment

Windows; Python 3.10.11 (`python3` and `python`); Git 2.37.2.windows.2; jj 0.33.0; `agy` CLI and `rg` absent.
