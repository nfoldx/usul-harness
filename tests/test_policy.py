"""Classifier witnesses: harmless reads proceed, consequential actions pause."""

import unittest

import _util  # noqa: F401  (adds scripts/ to sys.path)
import usul_policy as P


def kind(cmd):
    return P.classify_command(cmd).kind


class ReadsProceed(unittest.TestCase):
    def test_harmless_reads_have_no_opinion(self):
        """Witness for MECH-READ: reads and ordinary local work get no prompt, so
        friction is reserved for actions that deserve it."""
        for cmd in ["git status", "git log --oneline -5", "git diff HEAD~1", "git merge-base a b",
                    "jj log -r @", "jj st", "jj op log", "jj diff --stat", "rg -n foo src",
                    "Get-ChildItem -Recurse", "python3 -B -m unittest discover -s tests",
                    "cargo test", "go test ./...", "npm test", "git add -A", "jj new", "jj describe -m x",
                    "cat .env.example", "git config --get user.name", "terraform plan"]:
            verdict = P.classify_command(cmd)
            self.assertIsNone(verdict.decision, "%s -> %s" % (cmd, verdict.kind))

    def test_previews_proceed(self):
        """Witness for MECH-APPROVAL: a preview is not publication, so it proceeds."""
        for cmd in ["git push --dry-run origin main", "git push -n origin main", "jj git push --dry-run",
                    "npm publish --dry-run", "cargo publish --dry-run", "npm pack"]:
            self.assertIn(kind(cmd), ("preview", "local", "read"), cmd)


class ConsequentialActionsPause(unittest.TestCase):
    def test_publication_requires_informed_choice(self):
        """Witness for MECH-APPROVAL: pushes, publishes, deploys, and external messages
        stop with force_ask and a reason naming action, scope, consequence,
        alternative, and reversibility."""
        for cmd in ["git push origin main", "git push", "git -C repo push --force origin main",
                    "jj git push --bookmark main", "gh pr create --fill", "gh pr merge 12",
                    "gh release create v1", "npm publish", "twine upload dist/*", "cargo publish",
                    "docker push img", "terraform apply", "kubectl apply -f x.yaml",
                    "curl -X POST https://example.invalid/hook", "Invoke-RestMethod -Method Post -Uri x",
                    "git commit -m wip && git push"]:
            verdict = P.classify_command(cmd)
            self.assertEqual(verdict.decision, P.FORCE_ASK, cmd)
            self.assertEqual(verdict.why, "MECH-APPROVAL", cmd)
            reason = verdict.reason()
            for label in ("Action:", "Scope:", "Consequence:", "Alternative:", "Reversibility:",
                          "Declining has no effect"):
                self.assertIn(label, reason, cmd)

    def test_destructive_operations_force_a_prompt(self):
        """Witness for MECH-DESTRUCTIVE: irreversible local deletion is never covered by
        cached consent."""
        for cmd in ["rm -rf build", "Remove-Item -Recurse -Force out", "rmdir /s /q out",
                    "git reset --hard HEAD~1", "git clean -fdx", "git checkout -- .", "git branch -D feat",
                    "git stash drop", "jj abandon @-", "jj op restore abc", "jj restore src/",
                    "psql -c \"DROP TABLE users\"", "find . -name '*.o' -delete"]:
            verdict = P.classify_command(cmd)
            self.assertEqual((verdict.kind, verdict.decision), ("destructive", P.FORCE_ASK), cmd)

    def test_history_rewrite_and_settings_ask(self):
        """Witness for MECH-REWRITE: history rewrites, merges, repository initialization,
        and persistent settings ask first; jj rewrites mention `jj op undo`."""
        for cmd in ["git rebase -i HEAD~3", "git commit --amend", "git merge feature", "git pull",
                    "jj rebase -d main", "jj squash", "jj split", "jj bookmark set main -r @",
                    "git init", "jj git init --colocate", "git config --global user.name x",
                    "pip install requests", "npm install -g x", "agy plugin install ./x"]:
            verdict = P.classify_command(cmd)
            self.assertEqual((verdict.kind, verdict.decision), ("rewrite", P.ASK), cmd)
        self.assertIn("jj op undo", P.classify_command("jj squash").reason())

    def test_secrets_are_not_read_casually(self):
        """Witness for MECH-SENSITIVE: printing secret files or the environment pauses
        even for read-like commands."""
        for cmd in ["cat .env", "type .env.local", "Get-Content ~/.ssh/id_ed25519", "cat ~/.aws/credentials",
                    "printenv", "Get-ChildItem env:", "cat secrets.yaml"]:
            self.assertEqual(kind(cmd), "sensitive", cmd)

    def test_unknown_commands_are_not_silently_authorized(self):
        """Witness for MECH-UNKNOWN: an unclassified command asks instead of passing."""
        for cmd in ["./deploy.sh", "make-release", "foo --apply", ""]:
            verdict = P.classify_command(cmd)
            self.assertEqual(verdict.decision, P.ASK, repr(cmd))
        self.assertEqual(P.classify_tool_call(None).decision, P.ASK)
        self.assertEqual(P.classify_tool_call({"name": "run_command", "args": {}}).decision, P.ASK)
        self.assertEqual(P.classify_tool_call({"name": "edit_file", "args": {}}).decision, P.ASK)

    def test_compound_command_takes_most_consequential_segment(self):
        """Witness for MECH-APPROVAL: a harmless prefix cannot launder a publish."""
        self.assertEqual(kind("git status; git add -A && git push origin main"), "publish")
        self.assertEqual(kind("ls | rm -rf /tmp/x"), "destructive")

    def test_credentials_are_redacted_from_prompts(self):
        """Witness for MECH-STATE: the pause reason never echoes obvious credentials."""
        reason = P.classify_command(
            "git push https://user:ghp_abcdefghijklmnopqrstuvwxyz@github.com/o/r main --token=abc123").reason()
        self.assertNotIn("ghp_abcdefghijklmnopqrstuvwxyz", reason)
        self.assertNotIn("abc123", reason)


class FileEdits(unittest.TestCase):
    def test_sensitive_and_internal_edits_force_a_prompt(self):
        """Witness for MECH-SENSITIVE: secret files and VCS internals are protected."""
        for path in [".env", "config/.env.production", "deploy/key.pem", "C:\\repo\\.git\\config",
                     "/repo/.jj/repo/store/x", "home/.ssh/id_rsa"]:
            verdict = P.classify_edit(path)
            self.assertEqual((verdict.kind, verdict.decision), ("sensitive", P.FORCE_ASK), path)

    def test_formal_contract_edits_ask(self):
        """Witness for MECH-CONTRACT: schemas, migrations, specs, CI, and harness config ask."""
        for path in ["api/service.proto", "db/migrations/0003_add.sql", "schema.sql", "openapi.yaml",
                     "spec/Queue.tla", "proofs/Main.lean", ".github/workflows/ci.yml", "hooks.json",
                     "plugin.json", "rules/AGENTS.md"]:
            verdict = P.classify_edit(path)
            self.assertEqual((verdict.kind, verdict.decision), ("contract", P.ASK), path)

    def test_charter_edit_requires_author(self):
        """Witness for MECH-CHARTER: the charter is never edited on cached consent."""
        verdict = P.classify_edit("C:\\Users\\me\\usul-harness\\docs\\lineage.md")
        self.assertEqual((verdict.kind, verdict.decision), ("charter", P.FORCE_ASK))
        self.assertIn("author", verdict.reason())

    def test_ordinary_source_edits_proceed(self):
        """Witness for MECH-READ: ordinary source edits get no prompt from Usul."""
        for path in ["src/app.py", "README.md", "tests/test_app.py"]:
            self.assertIsNone(P.classify_edit(path).decision, path)

    def test_mcp_tools_with_action_verbs_pause(self):
        """Witness for MECH-APPROVAL: external MCP actions that send or change data pause;
        read-style MCP tools defer to the host."""
        send = {"name": "call_mcp_tool", "args": {"ServerName": "mail", "ToolName": "send_message"}}
        get = {"name": "call_mcp_tool", "args": {"ServerName": "viewer", "ToolName": "get_state"}}
        self.assertEqual(P.classify_tool_call(send).decision, P.FORCE_ASK)
        self.assertIsNone(P.classify_tool_call(get).decision)


if __name__ == "__main__":
    unittest.main()
