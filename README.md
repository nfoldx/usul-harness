# Usul — Evidence-First Engineering Harness

*Epistemic, dialectical, and jurisprudential methods for disciplined agentic engineering.*

`usul-harness` · version 0.1.0 · **experimental** · local-first · standard-library Python · no API key, no daemon, no telemetry

Trace claims to source, challenge designs with counterexamples, and check
whether passing tests exercise the behavior that matters. Keep consequential
decisions in human hands.

## What it does

Usul is an [Antigravity](https://antigravity.google/docs/plugins) plugin that
makes an AI coding agent work from evidence and stop before consequential
actions.

- **Pauses before consequential actions.** A `PreToolUse` hook classifies
  shell commands, file edits, and MCP calls. Reads and ordinary local work pass
  without friction. Pushes, publishes, deploys, and external messages stop with
  a prompt that states the exact action, scope, consequence, alternative, and
  reversibility; declining has no effect. Destructive operations and secrets
  always prompt. Unknown commands ask rather than pass.
- **Anchors each session** in the real repository state: jj first (including
  colocated Git), then Git, read without rewriting anything.
- **Exposes tests that prove nothing.** `usul_witness.py` finds tests that mock
  the code under review (static scan and a runtime count of real calls) and lists
  every caller of a shared function before you change it.
- **Prepares releases without publishing.** `usul_release.py preview` checks the
  tree and shows exactly what would leave the machine; it has no publish command.
- **Nine on-demand skills** (stress-test, type-map, untangle, spec-gates,
  stack-plan, seam-tdd, diff-vet, witness-crew, backpass) and **three read-only
  roles** (evidence-pathfinder, design-challenger, independent-verifier).
- **Respects learning.** Ask for hints and it gives hints, not the answer.

Try: *"Which assumption in this design is least supported?"* ·
*"Show me a passing test that could conceal a broken contract."* ·
*"Trace this value from input to output, including the fallback."*

## Why I am building this

I intend the work of building and maintaining Usul as *ʿibādah* — worship of
Allah through sincere intention, beneficial knowledge, truthful service, and
excellent craftsmanship. The machine can perform tasks. It cannot form my
intention, bear my moral accountability, or determine whether my worship is
accepted.

The design commitment follows from that: **the harness itself is an expression
of intention; the user-facing interface is an expression of service.**
*Constrain the machine, automate the toil, free the human* — freed not only
*from* drudgery, but *for* worship, knowledge, family, judgment, and service.

You do not need to share these beliefs to use or evaluate Usul. Its findings
are ordinary engineering findings in plain English, and every claim it makes
about itself is backed by a test you can run or a scenario you can repeat. The
reasons behind each choice — the four commitments, five maxims, the classical
methods that inspired them, and their limits — are in the authorial charter and
design record, [docs/lineage.md](docs/lineage.md). Why this section is here, and
why routine output stays plain: [D-PURPOSE](docs/lineage.md#d-purpose).

## The four commitments

| | Commitment | In practice |
|---|---|---|
| [P1](docs/lineage.md#p1) | **Hard System Constraints** | Destructive operations and secrets always prompt; state never holds commands or contents; hooks never authorize. |
| [P2](docs/lineage.md#p2) | **Zero Mechanical Toil** | Reads pass silently; checks and evidence gathering are scripted; advisories appear once. |
| [P3](docs/lineage.md#p3) | **Deliberate Friction** | Publication stops for an informed choice; cached consent does not carry over; refusal is free. |
| [P4](docs/lineage.md#p4) | **Evidence Over Opaque Answers** | File-and-line evidence, scoped negative results, no invented probabilities. |

Five engineering maxims ([M1–M5](docs/lineage.md#five-engineering-maxims)) sit
under them: verify the caller's contract; reproduce before repairing; check other
callers; never let derived state overwrite the source; prerequisites belong to
the change.

## Install locally

Nothing here installs itself, publishes, or changes your settings. Choose one:

> [!WARNING]
> A plugin named `usul-harness` is already installed globally on the machine this
> was built on (`~/.gemini/config/plugins/usul-harness`, version 1.0.0). Plugin
> names share one namespace; when two collide, one is dropped silently. Disable or
> remove the existing one first, or evaluate this edition in a separate profile.
> Copying over that directory would replace it — back it up first if you choose that.

1. **Workspace-scoped (recommended for evaluation).** In a disposable project,
   create `.agents/plugins/` and copy this directory into it as
   `.agents/plugins/usul-harness/`. It activates only in that project.
2. **CLI.** Where the Antigravity CLI is installed: `agy plugin validate --strict ./usul-harness`
   then `agy plugin install ./usul-harness`. (The CLI was not available where
   this edition was built; see [docs/platform.md](docs/platform.md).)
3. **Global, manual.** Copy to `~/.gemini/config/plugins/usul-harness/`
   (`%USERPROFILE%\.gemini\config\plugins\usul-harness\` on Windows).

Requirements: Python 3.8+ as `python3` or `python` on `PATH`. `jj` and `git` are
optional and detected. Hooks run with the plugin directory as working directory.
After installing, run the [runtime checklist](evals/runtime-checklist.md).

## Check it yourself

```text
python3 -B -m unittest discover -s tests -v      # 50+ automated tests, disposable temp repos
python3 -B scripts/usul_check.py all             # traceability + manifest checks
python3 -B scripts/usul_check.py show D-APPROVAL # forward trace: purpose -> test -> limits
python3 -B scripts/usul_check.py from-test tests/test_witness.py::test_masked_converter_end_to_end
python3 -B scripts/usul_bench.py 21 --shell      # hook latency as the host pays it
```

The trace check proves that every decision links to its code, tests, and
rationale and back. It does not prove that the code still serves its purpose:
that requires reading the entry and the code together.

## Layout

```text
plugin.json            manifest (published schema; no extra fields)
hooks.json             SessionStart, PreToolUse, PostToolUse, PreInvocation
rules/AGENTS.md        compact always-on kernel
agents/                evidence-pathfinder, design-challenger, independent-verifier
skills/                nine on-demand skills
scripts/               usul_hook, usul_policy, usul_vcs, usul_witness, usul_release, usul_check, usul_bench
examples/              masked-converter (P4), shared-boundary (M3)
tests/                 unittest suite (stdlib only)
evals/                 manual behavioral scenarios and the runtime checklist
docs/                  lineage (charter + design record), sources, architecture, platform, limitations
```

## Limitations

Hooks are not a sandbox, and a hook that crashes or times out fails open in the
host. Skills, agents, and the kernel are prompts and therefore advisory. The
runtime behavior in a live Antigravity session has **not yet been verified**.
Full list: [docs/limitations.md](docs/limitations.md). Architecture:
[docs/architecture.md](docs/architecture.md).

## License

No license has been chosen. The author will choose one before any distribution.
Two common options:

- **MIT** — short and permissive; requires keeping the copyright and license notice.
- **Apache-2.0** — permissive with an explicit patent grant and a notice/changes
  requirement; longer.
