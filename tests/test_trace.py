"""Traceability and manifest checker witnesses, including deliberate breakage."""

import io
import os
import re
import shutil
import unittest
from contextlib import redirect_stdout

from _util import ROOT, TempDir, read, write
import usul_check


def copy_plugin(tmp):
    dest = os.path.join(tmp, "usul-harness")
    shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns("__pycache__", ".git", ".jj"))
    return dest


def codes(findings):
    return sorted({f.code for f in findings})


class TraceChecker(unittest.TestCase):
    def test_repository_trace_is_connected(self):
        """Witness for MECH-TRACE: the shipped plugin has no duplicate IDs, dangling links,
        missing reverse references, absent witnesses, or unevidenced mechanisms."""
        findings, stats = usul_check.check_trace(ROOT)
        self.assertEqual([str(f) for f in findings], [])
        self.assertGreater(stats["witnesses"], 30)

    def test_broken_link_is_detected(self):
        """Witness for MECH-TRACE: deliberately breaking a link fails the check with E002."""
        with TempDir() as tmp:
            root = copy_plugin(tmp)
            readme = os.path.join(root, "README.md")
            write(readme, read(readme).replace("(docs/lineage.md)", "(docs/lineage-moved.md)", 1))
            findings, _ = usul_check.check_trace(root)
            self.assertIn("E002", codes(findings))
            self.assertTrue(any("lineage-moved.md" in f.message for f in findings))

    def test_removed_witness_is_detected(self):
        """Witness for MECH-TRACE: removing a named witness test fails the check with E005."""
        with TempDir() as tmp:
            root = copy_plugin(tmp)
            path = os.path.join(root, "tests", "test_hook.py")
            text = read(path)
            self.assertIn("def test_refusal_causes_no_external_effect", text)
            write(path, text.replace("def test_refusal_causes_no_external_effect", "def _removed_witness"))
            findings, _ = usul_check.check_trace(root)
            self.assertIn("E005", codes(findings))
            self.assertTrue(any("test_refusal_causes_no_external_effect" in f.message for f in findings))

    def test_duplicate_id_is_detected(self):
        """Witness for MECH-TRACE: a duplicated entry ID fails the check with E001."""
        with TempDir() as tmp:
            root = copy_plugin(tmp)
            path = os.path.join(root, "docs", "lineage.md")
            write(path, read(path) + '\n### <a id="mech-approval"></a>MECH-APPROVAL — Duplicate\n')
            self.assertIn("E001", codes(usul_check.check_trace(root)[0]))

    def test_missing_reverse_reference_is_detected(self):
        """Witness for MECH-TRACE: a skill without its specific rationale link fails with
        E008/E010, and a generic lineage link is not accepted as a substitute."""
        with TempDir() as tmp:
            root = copy_plugin(tmp)
            path = os.path.join(root, "skills", "untangle", "SKILL.md")
            write(path, re.sub(r"\(\.\./\.\./docs/lineage\.md#skill-untangle\)", "(../../docs/lineage.md)", read(path)))
            found = codes(usul_check.check_trace(root)[0])
            self.assertIn("E010", found)
            self.assertIn("E008", found)

    def test_unwitnessed_mechanism_is_detected(self):
        """Witness for MECH-TRACE: an implemented mechanism with no evidence fails with E006,
        and a test that witnesses nothing fails with E009."""
        with TempDir() as tmp:
            root = copy_plugin(tmp)
            path = os.path.join(root, "docs", "lineage.md")
            text = read(path)
            start = text.index('<a id="mech-release"></a>')
            end = text.index("<a id=", start + 10)
            block = re.sub(r"(?m)^- \*\*Witnesses:\*\*.*$", "- **Witnesses:** none", text[start:end])
            write(path, text[:start] + block + text[end:])
            test_path = os.path.join(root, "tests", "test_release.py")
            write(test_path, read(test_path) + '\n\ndef test_orphan():\n    """No purpose stated."""\n')
            found = codes(usul_check.check_trace(root)[0])
            self.assertIn("E006", found)
            self.assertIn("E009", found)

    def test_unknown_bracketed_id_in_script_is_detected(self):
        """Witness for MECH-TRACE: a dangling [MECH-...] tag in a hook script fails with E007."""
        with TempDir() as tmp:
            root = copy_plugin(tmp)
            path = os.path.join(root, "scripts", "usul_hook.py")
            write(path, read(path).replace("[MECH-ADVISORY]", "[MECH-NOPE]"))
            self.assertIn("E007", codes(usul_check.check_trace(root)[0]))

    def test_forward_and_reverse_traces(self):
        """Witness for MECH-TRACE: `show` walks from a decision up to its purpose, and
        `from-test` walks from a test back to the decision and the maintenance question."""
        buf = io.StringIO()
        self.assertEqual(usul_check.show(ROOT, "MECH-APPROVAL", buf), 0)
        out = buf.getvalue()
        for text in ("COMMIT-FRICTION", "Deliberate Friction", "Components", "Witnesses", "Limits"):
            self.assertIn(text, out)
        buf = io.StringIO()
        self.assertEqual(usul_check.from_test(ROOT, "tests/test_witness.py::test_masked_converter_end_to_end", buf), 0)
        out = buf.getvalue()
        for text in ("MECH-MOCK", "COMMIT-EVIDENCE", "Evidence Over Opaque Answers", "What human good"):
            self.assertIn(text, out)


class ManifestChecker(unittest.TestCase):
    def test_shipped_manifest_is_valid(self):
        """Witness for MECH-MANIFEST: plugin.json, skills, agents, and hooks.json match
        the published format as transcribed in docs/platform.md."""
        self.assertEqual([str(f) for f in usul_check.check_manifest(ROOT)], [])

    def test_invalid_manifests_are_rejected(self):
        """Witness for MECH-MANIFEST: unknown fields (such as a subtitle), bad names,
        too many prompts, skill-name drift, and malformed hooks are caught."""
        cases = {
            "M002": ("plugin.json", '"version": "0.1.0",', '"version": "0.1.0", "subtitle": "x",'),
            "M003": ("plugin.json", '"name": "usul-harness"', '"name": "Usul Harness"'),
            "M004": ("plugin.json", '"suggestedPrompts": [', '"suggestedPrompts": ["a", "b",'),
            "M011": ("skills/untangle/SKILL.md", "name: untangle", "name: untangled"),
            "M033": ("hooks.json", '"matcher": "write_file|', '"nomatcher": "write_file|'),
            "M034": ("hooks.json", "python3 -B scripts/usul_hook.py pre-tool ||",
                     "python3 -B /abs/scripts/usul_hook.py pre-tool ||"),
        }
        for code, (rel, old, new) in cases.items():
            with TempDir() as tmp:
                root = copy_plugin(tmp)
                path = os.path.join(root, rel)
                text = read(path)
                self.assertIn(old, text, code)
                write(path, text.replace(old, new, 1))
                self.assertIn(code, codes(usul_check.check_manifest(root)), code)

    def test_cli_reports_connectivity_not_fidelity(self):
        """Witness for MECH-TRACE: the CLI says plainly that a pass proves connectivity only."""
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = usul_check.main(["--root", ROOT, "all"])
        self.assertEqual(code, 0, buf.getvalue())
        self.assertIn("Connectivity only", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
