# Platform contract and compatibility

What Usul relies on from Antigravity, where each fact came from, and what has
not been verified. Retrieved 2026-12-18.

## Sources consulted

| Source | What was used |
|---|---|
| [Build plugins](https://antigravity.google/docs/build-plugins) (public) | manifest schema, agent frontmatter, rules, hook events and responses, `agy plugin validate` |
| [Plugins](https://antigravity.google/docs/plugins) (public) | installation locations, CLI subcommands |
| Bundled customization guide in the local Antigravity installation (`agy-customizations/docs/hooks.md`, `plugins.md`, `skills.md`) | hook input/output contract, fail-open behavior, `PLUGIN_ROOT` / `PLUGIN_DATA` |
| Local CLI help | **unavailable**: no `agy` executable on `PATH` on the build machine |

## Facts relied on (as documented)

| Fact | Used by |
|---|---|
| Manifest at `<root>/plugin.json`; schema has `additionalProperties: false`; no subtitle field; `name` kebab-case; `suggestedPrompts` ≤ 3 | `plugin.json`, [D-MANIFEST](lineage.md#d-manifest) |
| Skills at `skills/<name>/SKILL.md`; frontmatter `name` equals directory; `description` 1–1024 chars | skills |
| Agents at `agents/<name>.md`; frontmatter `name`, `description`, `model`, `subagent`, `mainAgent`, `tools`, `commandExecutionPolicy`, `skills`, `inheritMcp`, `inheritCustomizations` | agents |
| `rules/AGENTS.md` is always on; root `AGENTS.md` is ignored | kernel |
| `hooks.json` at plugin root; named groups; `PreToolUse`/`PostToolUse` grouped with `matcher`; `SessionStart`/`PreInvocation`/`PostInvocation`/`Stop` flat | `hooks.json` |
| Hook cwd is the plugin root; commands run via `sh -c` / `cmd /c`; JSON on stdin, JSON on stdout, exit 0 | `usul_hook.py` |
| PreToolUse decisions `allow`, `deny`, `ask`, `force_ask`; `force_ask` ignores cached permissions | [D-APPROVAL](lineage.md#d-approval) |
| SessionStart / PreInvocation return `injectSteps` with `systemMessage.systemMessage` | [D-ANCHOR](lineage.md#d-anchor), [D-ADVISORY](lineage.md#d-advisory) |
| Native PostToolUse can return `overwriteResult` but cannot append | [D-ADVISORY](lineage.md#d-advisory) |
| User/workspace hook failures (non-zero exit, timeout, invalid JSON) fail open | limitations |
| `PLUGIN_DATA` is a persistent writable directory for installed plugins | [D-STATE](lineage.md#d-state) |

## Gaps and assumptions

1. **`{}` semantics.** The docs state that `decision` is optional and "defaults
   to `allow`". Usul assumes an empty object means "this hook does not block",
   leaving the host's own permission system in charge, and never emits `allow`
   itself. If the default instead bypasses the host's permission prompts, every
   "no opinion" result would auto-approve. **Unverified**; runtime checklist step 9.
2. **`force_ask` honoring** across App, CLI, and IDE surfaces and versions: unverified.
3. **Tool names.** The matcher uses tool names observed in this environment
   (`run_command`, `write_file`, `edit_file`, `call_mcp_tool`) plus documented
   variants. Other surfaces may name tools differently; unmatched tools are not classified.
4. **Argument keys.** The classifier accepts several key spellings
   (`CommandLine`, `command`, `Path`, `TargetFile`, …). The exact payload per
   surface is unverified.
5. **`agy plugin validate`** could not be run. [`usul_check.py manifest`](../scripts/usul_check.py)
   transcribes the published rules; it is not the real loader.
6. **Portable (Agent Plugins 1.1.0) hooks** are not used; Usul uses the native format.
7. **Name collision** with an existing global `usul-harness` plugin on the build machine.
8. **Runtime verification:** not performed. The plugin was not installed into a
   live Antigravity session, because that requires the author's choice about the
   existing plugin of the same name.

## Versions on the build machine

Windows; Python 3.10.11 (`python3` and `python`); Git 2.37.2.windows.2;
jj 0.33.0; Antigravity App installed (version not queried); `agy` CLI absent;
`rg` absent (tests do not need it).
