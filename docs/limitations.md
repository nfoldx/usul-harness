# Limitations

Stated plainly so that nothing here is mistaken for a guarantee.

## Enforcement

- **Hooks are not a sandbox.** They classify proposed tool calls and ask the
  host to pause. They do not isolate processes, files, or network
  ([D-SANDBOX](lineage.md#d-sandbox)).
- **Fail-open host behavior.** If a hook crashes before writing JSON, times out,
  or `python3`/`python` is missing, the host logs the error and proceeds as if
  there were no hook. Usul answers malformed input and internal errors with `ask`,
  but cannot answer if it never runs.
- **Pattern classification is evadable.** A script that pushes or deletes is
  invisible to command classification. Compound commands are split on shell
  separators, which over-matches quoted text (safe direction) and does not parse
  every shell's grammar.
- **Matcher scope.** Shell, file-edit, and MCP tools are classified. Browser
  actions and `read_file` are not.
- **`{}` semantics unverified.** See [platform.md](platform.md#gaps-and-assumptions), item 1.
- **Prompts are advisory.** Skills, agents, and the kernel instruct a model;
  they cannot compel one. Their behavioral scenarios in [`evals/`](../evals/README.md)
  have **not yet been run**.
- **Read-only roles are not provably read-only.** They lack file-edit tools but
  can run commands.

## Verification coverage

| Area | Automated | Manual | Not covered |
|---|---|---|---|
| Classifier and hook I/O | yes | runtime checklist (not run) | live host behavior |
| jj / Git anchor | Git 2.37.2, jj 0.33.0, Windows | — | Linux/macOS, other versions, submodules, worktrees |
| Masked converter, shared boundary | yes | skill scenarios (not run) | non-Python projects |
| Release preview | Git path | — | jj path (implemented, untested) |
| Traceability and manifest checks | yes, incl. deliberate breakage | — | real `agy plugin validate` loader |
| Skills, agents, kernel | structure only | scenarios (not run) | model behavior |
| Runtime in Antigravity | — | checklist written | **not performed** |

## Measured hook overhead

Measured on the build machine (Windows, Python 3.10.11) with
[`usul_bench.py`](../scripts/usul_bench.py), 21 runs per case. "Cold" is the
first run of the session, not a cold boot; "warm" is the remaining 20.
"Via shell" runs the exact `hooks.json` command through `cmd /c`, as the host does.

| Case | Direct cold | Direct warm p50 / p90 | Via shell cold | Via shell warm p50 / p90 |
|---|---|---|---|---|
| PreToolUse, read (`git status`) | 90.2 | 82.2 / 82.9 | 111.8 | 105.2 / 111.0 |
| PreToolUse, publish | 80.7 | 81.8 / 82.7 | 105.2 | 104.8 / 106.2 |
| PreToolUse, edit | 82.2 | 81.9 / 82.5 | 105.6 | 105.2 / 109.1 |
| PreInvocation, nothing pending | 72.1 | 70.3 / 70.9 | 99.8 | 93.6 / 97.4 |
| SessionStart, non-repository | 86.4 | 84.2 / 85.6 | 113.5 | 107.6 / 108.4 |
| SessionStart, Git repository | 158.5 | 128.7 / 132.0 | 178.9 | 152.2 / 153.7 |
| SessionStart, colocated jj | 183.6 | 172.3 / 181.3 | 197.4 | 196.5 / 199.1 |

All times in milliseconds. The per-call paths (PreToolUse, PreInvocation) meet
the 150 ms warm target via the shell. **SessionStart in a repository does not**:
about 152 ms with Git and 197 ms with colocated jj, dominated by the `git` and
`jj` processes themselves (they already run concurrently). It runs once per
session. Most of the per-call cost is Python interpreter start-up on Windows.

## Scholarship

The lineage distinguishes verified Qurʾān text, corroborated ḥadīth references
with paraphrased wording, and scholarly attributions still to verify. Ten
questions remain open ([list](lineage.md#open-research-questions)). The plugin
is not a religious authority.

## Traceability

The trace check proves that links, IDs, components, and witnesses connect in
both directions. It does not prove that a mechanism serves its stated purpose,
that a test asserts the right thing, or that a theological explanation is
sound. Those require a human reading the entry and the code together.
