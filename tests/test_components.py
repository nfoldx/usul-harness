"""Prompt-component witnesses: structure only. Behavior is judged in evals/."""

import os
import re
import unittest

from _util import ROOT, read
import usul_check

SKILLS = ["stress-test", "type-map", "untangle", "spec-gates", "stack-plan", "seam-tdd",
          "diff-vet", "witness-crew", "backpass"]
SECTIONS = ["## Inputs", "## Steps", "## Output", "**Done when:**", "**Fallback:**"]
WRITE_TOOLS = {"write_file", "edit_file", "write_to_file", "replace_file_content", "multi_replace_file_content"}
CLOSING = ("The machine is constrained so that the human may remain free to exercise responsibility.")


class Skills(unittest.TestCase):
    def test_every_skill_has_the_required_contract(self):
        """Witness for SKILL-STRESS-TEST. Witness for SKILL-TYPE-MAP. Witness for SKILL-UNTANGLE.
        Witness for SKILL-SPEC-GATES. Witness for SKILL-STACK-PLAN. Witness for SKILL-SEAM-TDD.
        Witness for SKILL-DIFF-VET. Witness for SKILL-WITNESS-CREW. Witness for SKILL-BACKPASS.
        Each skill states activation and exclusion criteria, inputs, steps, output,
        verification, a stopping rule, a bounded fallback, its specific rationale,
        and has a behavioral scenario in evals/."""
        found = sorted(d for d in os.listdir(os.path.join(ROOT, "skills")))
        self.assertEqual(found, sorted(SKILLS))
        for name in SKILLS:
            text = read(os.path.join(ROOT, "skills", name, "SKILL.md"))
            for section in SECTIONS:
                self.assertIn(section, text, "%s lacks %s" % (name, section))
            self.assertIn("lineage.md#skill-%s" % name, text)
            self.assertTrue(os.path.exists(os.path.join(ROOT, "evals", name + ".md")), name)

    def test_backpass_never_self_edits(self):
        """Witness for MECH-CHARTER: the retrospective skill only proposes, requires two
        independent observations, and leaves the charter to its author."""
        text = read(os.path.join(ROOT, "skills", "backpass", "SKILL.md"))
        for phrase in ("never edits", "at least two", "independent", "No edits", "author"):
            self.assertIn(phrase, text)

    def test_seam_tdd_respects_learning_mode(self):
        """Witness for MECH-LEARN: test-first work offers hints instead of solutions when
        the user says they are learning, and the kernel states the same rule."""
        self.assertIn("## Hint mode (learning)", read(os.path.join(ROOT, "skills", "seam-tdd", "SKILL.md")))
        self.assertIn("offer a hint or a verification exercise", read(os.path.join(ROOT, "rules", "AGENTS.md")))


class Agents(unittest.TestCase):
    def test_roles_are_separated_and_least_privileged(self):
        """Witness for AGENT-EVIDENCE-PATHFINDER. Witness for AGENT-DESIGN-CHALLENGER.
        Witness for AGENT-INDEPENDENT-VERIFIER. Witness for MECH-ROLES.
        No role has file-edit tools, each runs commands in the sandbox policy, and
        each says it cannot prove read-only execution."""
        for name in ("evidence-pathfinder", "design-challenger", "independent-verifier"):
            text = read(os.path.join(ROOT, "agents", name + ".md"))
            fm = usul_check.frontmatter(text)
            self.assertEqual(fm["name"], name)
            self.assertFalse(set(fm["tools"]) & WRITE_TOOLS, name)
            self.assertEqual(fm["commandExecutionPolicy"], "sandbox")
            self.assertRegex(text, r"cannot prove|can still write")
        verifier = " ".join(read(os.path.join(ROOT, "agents", "independent-verifier.md")).split())
        self.assertIn("must not fix", verifier)
        self.assertIn("before and after", verifier)


class Kernel(unittest.TestCase):
    def test_kernel_is_compact_and_complete(self):
        """Witness for MECH-KERNEL: the always-on kernel carries the four commitments, the
        five maxims, evidence discipline, and permission boundaries in under 8 KB,
        without theological vocabulary in routine instructions."""
        text = read(os.path.join(ROOT, "rules", "AGENTS.md"))
        self.assertLess(len(text.encode("utf-8")), 8192)
        for label in ("COMMIT-CONSTRAINTS Hard System Constraints", "COMMIT-TOIL Zero Mechanical Toil", "COMMIT-FRICTION Deliberate Friction",
                      "COMMIT-EVIDENCE Evidence Over Opaque Answers", "**MAXIM-INTENT**", "**MAXIM-BASELINE**", "**MAXIM-CALLERS**", "**MAXIM-DERIVED**", "**MAXIM-PREREQS**",
                      "## Evidence discipline", "## Permission boundaries"):
            self.assertIn(label, text)
        for word in ("amānah", "ʿibādah", "niyyah", "sharia", "fiqh"):
            self.assertNotIn(word, text.lower())

    def test_evidence_vocabulary(self):
        """Witness for MECH-EVIDENCE: the kernel defines every evidence label and the
        three-part report shape, and forbids invented probabilities."""
        text = read(os.path.join(ROOT, "rules", "AGENTS.md"))
        for label in ("[VERIFIED]", "[CORROBORATED]", "[UNWIRED GAP]", "[MOCK-MASKED]", "[OUTLIER]",
                      "[0 MATCHES IN <scope>]", "Verbatim Evidence", "Open Unknowns", "invent probabilities"):
            self.assertIn(label, text)

    def test_no_numeric_confidence_scores(self):
        """Witness for MECH-NOSCORE: no shipped prompt asks for numeric confidence bands."""
        for base in ("rules", "agents", "skills"):
            for root, _, files in os.walk(os.path.join(ROOT, base)):
                for name in files:
                    text = read(os.path.join(root, name))
                    self.assertIsNone(re.search(r"P\s*>=\s*0\.\d|confidence\s*[=:]\s*0\.\d", text), name)


class Charter(unittest.TestCase):
    def test_charter_closing_and_approval_rule(self):
        """Witness for MECH-CHARTER: the lineage closes with the authorial intention,
        marked as the author's words, and states that substantive charter changes
        need explicit author approval."""
        text = read(os.path.join(ROOT, "docs", "lineage.md"))
        self.assertIn(CLOSING, text)
        self.assertIn("That is the intention behind Usul.", text)
        tail = " ".join(text[text.index(CLOSING) - 400:text.index(CLOSING)].split())
        self.assertIn("not a quotation", tail)
        self.assertIn("explicit author approval", text)
        self.assertIn("What human good does this mechanism protect", text)

    def test_readme_gives_purpose_a_visible_place(self):
        """Witness for MECH-PURPOSE: the README opens practically, then states the
        devotional purpose near the beginning with a direct link to the lineage."""
        text = read(os.path.join(ROOT, "README.md"))
        purpose = text.index("## Why I am building this")
        self.assertLess(purpose, len(text) // 3)
        self.assertGreater(purpose, text.index("## What it does"))
        self.assertIn("(docs/lineage.md)", text[purpose:purpose + 2500])


if __name__ == "__main__":
    unittest.main()
