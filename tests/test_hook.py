"""Hook I/O witnesses: the real entry point, fed synthetic host events."""

import json
import os
import unittest

from _util import HAVE_GIT, ROOT, TempDir, git_repo, isolated_env, read, run, run_hook, write

PRE_TOOL_KEYS = {"decision", "reason", "permissionOverrides", "overwrite"}
INJECT_KEYS = {"injectSteps", "terminationBehavior"}


def tool(name, **args):
    return {"conversationId": "c-1", "hookEventName": "PreToolUse", "toolCall": {"id": "t1", "name": name, "args": args}}


class PreToolUse(unittest.TestCase):
    def test_publish_request_stops_for_informed_choice(self):
        """Witness for MECH-APPROVAL: a publish request returns force_ask with the
        informed-choice fields, through the real hook entry point."""
        with TempDir() as tmp:
            out = run_hook("pre-tool", tool("run_command", CommandLine="git push origin main"), isolated_env(tmp))
        self.assertEqual(out["decision"], "force_ask")
        for label in ("Action:", "Scope:", "Consequence:", "Alternative:", "Reversibility:", "Declining has no effect"):
            self.assertIn(label, out["reason"])
        self.assertLessEqual(set(out), PRE_TOOL_KEYS)

    def test_read_only_preview_proceeds(self):
        """Witness for MECH-APPROVAL: a read-only preview produces no decision at all."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            self.assertEqual(run_hook("pre-tool", tool("run_command", CommandLine="git push --dry-run origin main"), env), {})
            self.assertEqual(run_hook("pre-tool", tool("run_command", CommandLine="git status"), env), {})

    def test_hook_never_emits_allow(self):
        """Witness for MECH-READ: the strongest yes is an empty object, which leaves
        the host's own permission system in charge."""
        payloads = [tool("run_command", CommandLine=c) for c in
                    ("git status", "ls", "npm test", "git push", "rm -rf x", "weird-tool")]
        payloads += [tool("edit_file", Path=p) for p in ("a.py", ".env", "docs/lineage.md")]
        payloads += [tool("read_file", Path="x"), tool("call_mcp_tool", ServerName="s", ToolName="get_x")]
        with TempDir() as tmp:
            env = isolated_env(tmp)
            for p in payloads:
                out = run_hook("pre-tool", p, env)
                self.assertNotEqual(out.get("decision"), "allow", p)
                self.assertLessEqual(set(out), PRE_TOOL_KEYS)

    def test_malformed_events_ask_rather_than_pass(self):
        """Witness for MECH-UNKNOWN: unparsable or incomplete PreToolUse events ask."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            for raw in ("not json", "", "[1,2]", json.dumps({"toolCall": "x"}), json.dumps({})):
                out = run_hook("pre-tool", None, env, raw=raw)
                self.assertEqual(out.get("decision"), "ask", raw)

    def test_refusal_causes_no_external_effect(self):
        """Witness for MECH-APPROVAL: when publication is declined nothing reaches the
        remote; the preview that does run leaves the remote unchanged too."""
        if not HAVE_GIT:
            self.skipTest("git not on PATH")
        with TempDir() as tmp:
            env = isolated_env(tmp)
            remote = os.path.join(tmp, "remote.git")
            run(["git", "init", "-q", "--bare", remote], tmp, env)
            repo = git_repo(tmp, env)
            run(["git", "remote", "add", "origin", remote], repo, env)
            before = run(["git", "for-each-ref"], remote, env).stdout
            push = "git push origin main"
            decision = run_hook("pre-tool", tool("run_command", CommandLine=push), env)
            self.assertEqual(decision["decision"], "force_ask")
            # The human declines: the host does not run the command. Nothing else to do.
            preview = "git push --dry-run origin main"
            self.assertEqual(run_hook("pre-tool", tool("run_command", CommandLine=preview), env), {})
            run(preview.split(), repo, env)
            self.assertEqual(run(["git", "for-each-ref"], remote, env).stdout, before)


class OtherEvents(unittest.TestCase):
    def test_session_start_emits_a_valid_anchor(self):
        """Witness for MECH-ANCHOR: SessionStart injects one system message with the
        workspace anchor and nothing else."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            out = run_hook("session-start", {"workspacePaths": [tmp], "conversationId": "c"}, env)
            self.assertLessEqual(set(out), INJECT_KEYS)
            text = out["injectSteps"][0]["systemMessage"]["systemMessage"]
            self.assertIn("Usul workspace anchor", text)
            garbage = run_hook("session-start", None, env, raw="{{{")
            self.assertLessEqual(set(garbage), INJECT_KEYS)

    def test_post_edit_advisory_is_delivered_once(self):
        """Witness for MECH-ADVISORY: editing a mocked test queues one advisory that is
        injected once at the next model call and never repeated."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            test_file = os.path.join(tmp, "tests", "test_report.py")
            write(test_file, "from unittest import mock\n@mock.patch('converter.c_to_f')\ndef test_x(m): pass\n")
            event = {"conversationId": "conv-A", "toolCall": {"name": "edit_file", "args": {"Path": test_file}}}
            self.assertEqual(run_hook("post-tool", event, env), {})
            first = run_hook("pre-invocation", {"conversationId": "conv-A", "invocationNum": 1}, env)
            self.assertIn("mock", first["injectSteps"][0]["systemMessage"]["systemMessage"])
            self.assertEqual(run_hook("pre-invocation", {"conversationId": "conv-A", "invocationNum": 2}, env), {})
            run_hook("post-tool", event, env)
            self.assertEqual(run_hook("pre-invocation", {"conversationId": "conv-A", "invocationNum": 3}, env), {})

    def test_state_is_isolated_minimal_and_outside_the_repository(self):
        """Witness for MECH-STATE: state is per hashed conversation, holds only advisory
        kinds, and never stores raw paths, commands, or contents."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            secret_path = os.path.join(tmp, "tests", "test_secret_name.py")
            write(secret_path, "import mock\n")
            run_hook("post-tool", {"conversationId": "conv-B", "toolCall": {"name": "write_file",
                                                                          "args": {"Path": secret_path}}}, env)
            self.assertEqual(run_hook("pre-invocation", {"conversationId": "conv-C"}, env), {})
            state_dir = env["USUL_STATE_DIR"]
            files = os.listdir(state_dir)
            self.assertEqual(len(files), 1)
            blob = read(os.path.join(state_dir, files[0]))
            self.assertNotIn("secret_name", blob)
            self.assertNotIn("conv-B", blob)
            self.assertEqual(set(json.loads(blob)), {"pending", "delivered"})
            self.assertFalse(os.path.commonpath([state_dir, ROOT]) == ROOT)

    def test_pre_invocation_is_quiet_without_state(self):
        """Witness for MECH-LATENCY: the per-model-call path returns immediately when
        there is nothing to say."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            self.assertEqual(run_hook("pre-invocation", {"conversationId": "none", "invocationNum": 0}, env), {})
            self.assertEqual(run_hook("pre-invocation", None, env, raw="garbage"), {})
            self.assertFalse(os.path.exists(env["USUL_STATE_DIR"]))


if __name__ == "__main__":
    unittest.main()
