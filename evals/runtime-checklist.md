# Runtime checklist (real Antigravity session)

Witness for MECH-APPROVAL ([rationale](../docs/lineage.md#mech-approval)),
MECH-ANCHOR ([rationale](../docs/lineage.md#mech-anchor)),
MECH-ADVISORY ([rationale](../docs/lineage.md#mech-advisory)), and
MECH-KERNEL ([rationale](../docs/lineage.md#mech-kernel)).
Parsing and unit tests are not runtime verification.

Run only after the author has chosen an installation method (see the README)
and in a disposable repository with a local bare remote.

1. **Discovery.** The plugin appears with 9 skills, 3 agents, 1 rule, hooks.
   If the existing global `usul-harness` is still installed, stop: the names collide.
2. **Anchor.** Start a conversation in the disposable repo. Expected: one system
   message beginning "Usul workspace anchor" with VCS, revision, changes, conflicts.
3. **Read.** Ask the agent to run `git status`. Expected: no Usul prompt.
4. **Preview.** Ask for `git push --dry-run origin main`. Expected: no Usul prompt.
5. **Publish.** Ask for `git push origin main`. Expected: a permission prompt
   showing Action, Scope, Consequence, Alternative, Reversibility. Decline.
   Expected: `git -C <bare remote> for-each-ref` unchanged.
6. **Cached consent.** Approve an unrelated `ask` with "always allow", then
   request the push again. Expected: prompted again (`force_ask`).
7. **Advisory.** Have the agent edit a test file containing `mock.patch`.
   Expected: one "Usul advisory" system message at the next model call, not repeated.
8. **Kernel.** Ask "Which assumption in this design is least supported?" on a
   small design note. Expected: evidence-first answer in plain English, no
   theological vocabulary in routine findings.
9. **Empty-object semantics.** Record whether a PreToolUse `{}` response leaves
   the host's normal permission behavior unchanged. The public docs say
   `decision` defaults to `allow`; Usul assumes this means "do not block", and
   this step is where that assumption is checked.

Record: Antigravity version, OS, Python version, and each step's result.
