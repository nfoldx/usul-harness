"""Release preview witnesses: automate the checking, leave publication to the human."""

import ast
import contextlib
import io
import os
import unittest
from contextlib import redirect_stdout

from _util import HAVE_GIT, SCRIPTS, TempDir, git_repo, isolated_env, read, run, write
import usul_release


def preview(argv, env):
    buf = io.StringIO()
    old = dict(os.environ)
    os.environ.update(env)
    try:
        with redirect_stdout(buf):
            code = usul_release.main(argv)
    finally:
        os.environ.clear()
        os.environ.update(old)
    return code, buf.getvalue()


@unittest.skipUnless(HAVE_GIT, "git not on PATH")
class ReleasePreview(unittest.TestCase):
    def _setup(self, tmp):
        env = isolated_env(tmp)
        remote = os.path.join(tmp, "remote.git")
        run(["git", "init", "-q", "--bare", remote], tmp, env)
        repo = git_repo(tmp, env)
        run(["git", "remote", "add", "origin", remote], repo, env)
        run(["git", "push", "-q", "origin", "main"], repo, env)   # test fixture setup, local bare remote
        write(os.path.join(repo, "g.txt"), "feature\n")
        run(["git", "add", "g.txt"], repo, env)
        run(["git", "commit", "-q", "-m", "add feature"], repo, env)
        return env, remote, repo

    def test_preview_shows_what_would_change_and_publishes_nothing(self):
        """Witness for MECH-RELEASE: the preview lists the exact action, scope,
        consequence and reversibility, runs the human's verification command, and
        leaves the remote untouched."""
        with TempDir() as tmp:
            env, remote, repo = self._setup(tmp)
            before = run(["git", "for-each-ref"], remote, env).stdout
            code, out = preview(["preview", "--repo", repo, "--test-cmd", "git --version"], env)
            self.assertEqual(code, 0, out)
            for text in ("git push origin main", "1 commit(s)", "add feature", "Consequence:",
                         "Reversibility:", "Tests: passed", "Nothing has been published", "no network call"):
                self.assertIn(text, out)
            self.assertEqual(run(["git", "for-each-ref"], remote, env).stdout, before)

    def test_blockers_stop_the_preview(self):
        """Witness for MECH-RELEASE: a dirty tree or failing verification is a blocker,
        reported rather than worked around."""
        with TempDir() as tmp:
            env, remote, repo = self._setup(tmp)
            write(os.path.join(repo, "f.txt"), "uncommitted\n")
            code, out = preview(["preview", "--repo", repo, "--test-cmd", "git definitely-not-a-command"], env)
            self.assertEqual(code, 3)
            self.assertIn("BLOCKER: 1 uncommitted tracked change(s)", out)
            self.assertIn("BLOCKER: verification command failed", out)


class NoPublishCapability(unittest.TestCase):
    def test_there_is_no_publish_command(self):
        """Witness for MECH-RELEASE: publication is structurally absent: no subcommand,
        and no VCS call in the module passes a publishing verb."""
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            usul_release.main(["publish"])
        tree = ast.parse(read(os.path.join(SCRIPTS, "usul_release.py")))
        verbs = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", "") in ("_git", "_jj"):
                verbs |= {a.value for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)}
        self.assertFalse(verbs & {"push", "publish", "tag", "release"}, verbs)


if __name__ == "__main__":
    unittest.main()
