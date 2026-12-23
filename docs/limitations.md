# Limitations

Stated plainly so nothing here is mistaken for a guarantee. Host-contract gaps live in [platform.md](platform.md#open-platform-gaps).

## Enforcement boundaries

- **Hooks are not a sandbox.** They classify proposed tool calls and ask the host to pause; they do not isolate processes, files, or network ([MECH-SANDBOX](lineage.md#mech-sandbox)).
- **Fail-open host behavior.** If a hook crashes before writing JSON, times out, or Python is missing, the host proceeds. Usul answers malformed input and internal errors with `ask`, but cannot answer if it never runs.
- **Pattern classification is evadable.** A script that pushes or deletes is invisible to command classification. Splitting on shell separators over-matches quoted text (safe direction) and does not parse full shell grammars.
- **Matcher scope.** Shell, file-edit, and MCP tools are classified; browser actions and `read_file` are not.
- **Prompts are advisory.** Skills, agents, and the kernel instruct a model; they cannot compel one. Behavioral rubrics live in [`evals/`](../evals/README.md).
- **Read-only roles are not provably read-only.** They omit file-edit tools but can still run commands.

## Verification coverage

| Area | Automated | Manual | Gaps |
|---|---|---|---|
| Classifier & hook I/O | yes | [runtime checklist](../evals/runtime-checklist.md) | full interactive `PreToolUse` / `{}` verification |
| jj / Git anchor | Git 2.37.2, jj 0.33.0, Windows | — | Linux/macOS, other versions, submodules, worktrees |
| Masked converter & shared boundary | yes | skill rubrics in `evals/` | non-Python projects |
| Release preview | Git path | — | jj path (implemented, untested) |
| Traceability & manifest checks | yes, incl. deliberate breakage | — | real `agy plugin validate` loader |
| Skills, agents, kernel | structure only | rubrics in `evals/` | model behavior |

## Measured hook overhead

Measured in the reference environment (Windows, Python 3.10.11) with [`usul_bench.py`](../scripts/usul_bench.py), 21 runs per case. "Cold" = first run of the session (not cold boot); "warm" = remaining 20; "via shell" = exact `hooks.json` command through `cmd /c`.

| Case | Direct cold | Direct warm p50 / p90 | Via shell cold | Via shell warm p50 / p90 |
|---|---:|---:|---:|---:|
| PreToolUse, read (`git status`) | 90.2 | 82.2 / 82.9 | 111.8 | 105.2 / 111.0 |
| PreToolUse, publish | 80.7 | 81.8 / 82.7 | 105.2 | 104.8 / 106.2 |
| PreToolUse, edit | 82.2 | 81.9 / 82.5 | 105.6 | 105.2 / 109.1 |
| PreInvocation, nothing pending | 72.1 | 70.3 / 70.9 | 99.8 | 93.6 / 97.4 |
| SessionStart, non-repository | 86.4 | 84.2 / 85.6 | 113.5 | 107.6 / 108.4 |
| SessionStart, Git repository | 158.5 | 128.7 / 132.0 | 178.9 | 152.2 / 153.7 |
| SessionStart, colocated jj | 183.6 | 172.3 / 181.3 | 197.4 | 196.5 / 199.1 |

All times in ms. Per-call hooks (`PreToolUse`, `PreInvocation`) stay under the 150 ms warm target via the shell. **SessionStart in a repo exceeds it** (~152 ms Git, ~197 ms colocated jj), dominated by `git` and `jj` process startup (already run concurrently); it runs once per session.

## Scholarship and traceability

- **Scholarship:** [lineage.md](lineage.md) distinguishes verified Qurʾān text, corroborated ḥadīth references with paraphrased wording, and unverified attributions ([10 open questions](lineage.md#open-research-questions)). The plugin is not a religious authority.
- **Traceability:** `usul_check.py` proves bidirectional link connectivity, not fidelity to purpose, test quality, or scholarly accuracy—those require human reading.
