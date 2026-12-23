"""Worked examples: the masked converter (COMMIT-EVIDENCE) and the tempting refactor (MAXIM-CALLERS)."""

import io
import os
import shutil
import subprocess
import sys
import unittest
from contextlib import redirect_stdout

from _util import ROOT, TempDir
import usul_witness

EXAMPLES = os.path.join(ROOT, "examples")


def copy_example(name, tmp):
    dest = os.path.join(tmp, name)
    shutil.copytree(os.path.join(EXAMPLES, name), dest,
                    ignore=shutil.ignore_patterns("__pycache__"))
    return dest


def unittest_run(project):
    proc = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-t", "."],
                          cwd=project, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return proc.returncode, proc.stdout.decode("utf-8", "replace")


def witness(argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = usul_witness.main(argv)
    return code, buf.getvalue()


class MaskedConverter(unittest.TestCase):
    def test_masked_converter_end_to_end(self):
        """Witness for MECH-MOCK: a green test that mocks the converter is exposed by two
        independent checks (static and runtime), and the real-boundary test that
        resolves it fails on the defect and passes once it is fixed."""
        with TempDir() as tmp:
            proj = copy_example("masked-converter", tmp)
            tests = os.path.join(proj, "tests")
            code, out = unittest_run(proj)
            self.assertEqual(code, 0, out)                      # the suite is green...
            code, out = witness(["mock-scan", "--target", "converter.c_to_f", "--tests", tests])
            self.assertEqual(code, 2, out)                      # ...but only through a double
            self.assertIn("[MOCK-MASKED]", out)
            data = usul_witness.exercise("converter.c_to_f", proj, "tests")
            self.assertEqual((data["failures"], data["real_calls"]), (0, 0))
            shutil.copy(os.path.join(proj, "resolution", "test_converter_boundary.py"), tests)
            code, out = unittest_run(proj)
            self.assertNotEqual(code, 0, "the real-boundary test must expose the defect")
            shutil.copy(os.path.join(proj, "resolution", "converter.py"), os.path.join(proj, "converter.py"))
            code, out = unittest_run(proj)
            self.assertEqual(code, 0, out)
            code, out = witness(["mock-scan", "--target", "converter.c_to_f", "--tests", tests])
            self.assertEqual(code, 0, out)
            self.assertIn("[VERIFIED]", out)
            self.assertGreater(usul_witness.exercise("converter.c_to_f", proj, "tests")["real_calls"], 0)

    def test_fixed_point_is_a_shallow_assertion(self):
        """Witness for MECH-MOCK: -40 is a fixed point of both the defective and the
        correct formula, so asserting only that value cannot tell them apart."""
        defective = lambda c: (c - 32) * 5 / 9
        correct = lambda c: c * 9 / 5 + 32
        self.assertAlmostEqual(defective(-40), correct(-40))
        self.assertNotAlmostEqual(defective(100), correct(100))

    def test_zero_matches_names_query_and_scope(self):
        """Witness for MECH-MOCK: absence is reported as scoped negative evidence."""
        with TempDir() as tmp:
            proj = copy_example("masked-converter", tmp)
            code, out = witness(["mock-scan", "--target", "converter.k_to_f", "--tests", os.path.join(proj, "tests")])
            self.assertEqual(code, 3)
            self.assertIn("[0 MATCHES IN", out)
            self.assertIn("k_to_f", out)


class TemptingRefactor(unittest.TestCase):
    def test_refactor_that_breaks_another_caller(self):
        """Witness for MECH-CALLERS: the caller scan finds both consumers before the
        change; applying the 'simplifying' refactor keeps the author's test green
        and breaks the caller that was not in the diff."""
        with TempDir() as tmp:
            proj = copy_example("shared-boundary", tmp)
            code, out = witness(["callers", "--symbol", "parse_amount", "--root", proj])
            self.assertEqual(code, 0)
            self.assertIn("invoice.py", out)
            self.assertIn("display.py", out)
            self.assertEqual(unittest_run(proj)[0], 0)
            shutil.copy(os.path.join(proj, "proposal", "money.py"), os.path.join(proj, "money.py"))
            shutil.copy(os.path.join(proj, "proposal", "test_invoice.py"), os.path.join(proj, "tests", "test_invoice.py"))
            code, out = unittest_run(proj)
            self.assertNotEqual(code, 0)
            self.assertIn("test_price_label", out)
            self.assertNotIn("test_total_in_cents", out.split("Ran ")[0].replace("ok", ""))

    def test_callers_zero_matches_are_scoped(self):
        """Witness for MECH-CALLERS: no call sites is reported with query and scope,
        and says what was not searched."""
        with TempDir() as tmp:
            proj = copy_example("shared-boundary", tmp)
            code, out = witness(["callers", "--symbol", "parse_amount_v2", "--root", proj])
            self.assertEqual(code, 3)
            self.assertIn("[0 MATCHES IN", out)
            self.assertIn("not searched", out)


if __name__ == "__main__":
    unittest.main()
