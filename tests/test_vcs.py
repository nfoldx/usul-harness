"""Workspace-anchor witnesses across Git, jj, colocated, and degraded states."""

import os
import unittest
from unittest import mock

from _util import HAVE_GIT, HAVE_JJ, TempDir, git_repo, isolated_env, run, write
import usul_vcs


def anchor(path, env, **kw):
    with mock.patch.dict(os.environ, env, clear=True):
        return usul_vcs.anchor(path, **kw)


def jj_op_count(repo, env):
    out = run(["jj", "--ignore-working-copy", "op", "log", "--no-graph", "-T", 'id.short() ++ "\\n"'], repo, env)
    return len(out.stdout.splitlines())


@unittest.skipUnless(HAVE_GIT, "git not on PATH")
class GitOnly(unittest.TestCase):
    def test_clean_dirty_detached_unborn(self):
        """Witness for MECH-VCS: Git-only states are reported without assuming a branch name."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            repo = git_repo(tmp, env)
            info = anchor(repo, env)
            self.assertEqual((info["vcs"], info["git"]["branch"], info["git"]["tracked_changes"]), ("git", "main", 0))
            write(os.path.join(repo, "f.txt"), "changed\n")
            self.assertEqual(anchor(repo, env)["git"]["tracked_changes"], 1)
            run(["git", "checkout", "-q", "--", "f.txt"], repo, env)
            run(["git", "checkout", "-q", "--detach"], repo, env)
            self.assertTrue(anchor(repo, env)["git"]["detached"])
            unborn = git_repo(tmp, env, name="unborn", commit=False)
            info = anchor(unborn, env)
            self.assertTrue(info["git"]["unborn"])
            self.assertIn("no commits yet", usul_vcs.format_anchor(info))

    def test_conflicted_merge(self):
        """Witness for MECH-VCS: conflicted paths and an in-progress merge are surfaced."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            repo = git_repo(tmp, env)
            run(["git", "checkout", "-q", "-b", "side"], repo, env)
            write(os.path.join(repo, "f.txt"), "side\n")
            run(["git", "commit", "-qam", "side"], repo, env)
            run(["git", "checkout", "-q", "main"], repo, env)
            write(os.path.join(repo, "f.txt"), "main\n")
            run(["git", "commit", "-qam", "main"], repo, env)
            run(["git", "merge", "side"], repo, env, check=False)
            info = anchor(repo, env)
            self.assertEqual(info["git"]["conflicts"], 1)
            self.assertEqual(info["git"]["operation"], "merge")
            self.assertIn("CONFLICTED", usul_vcs.format_anchor(info))

    def test_anchor_does_not_touch_the_index(self):
        """Witness for MECH-VCS: `git status` runs without optional locks, so the index
        file is not rewritten by the anchor."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            repo = git_repo(tmp, env)
            index = os.path.join(repo, ".git", "index")
            os.utime(index, (1000000000, 1000000000))
            write(os.path.join(repo, "f.txt"), "touched\n")
            anchor(repo, env)
            self.assertEqual(os.path.getmtime(index), 1000000000)


@unittest.skipUnless(HAVE_JJ, "jj not on PATH")
class Jujutsu(unittest.TestCase):
    def test_jj_backed_and_colocated(self):
        """Witness for MECH-VCS: jj-backed and colocated repositories are both recognized,
        and a change ID is reported separately from the commit ID."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            plain = os.path.join(tmp, "plain")
            run(["jj", "git", "init", "--no-colocate", plain], tmp, env)
            info = anchor(plain, env)
            self.assertEqual((info["vcs"], info["colocated"]), ("jj", False))
            self.assertTrue(info["jj"]["change"] and info["jj"]["commit"])
            self.assertNotEqual(info["jj"]["change"], info["jj"]["commit"])
            colo = os.path.join(tmp, "colo")
            run(["jj", "git", "init", "--colocate", colo], tmp, env)
            info = anchor(colo, env)
            self.assertEqual((info["vcs"], info["colocated"]), ("jj", True))
            self.assertIn("git", info)
            self.assertIn("not a Git commit SHA", usul_vcs.format_anchor(info))

    def test_jj_conflict_reported_and_op_log_untouched(self):
        """Witness for MECH-VCS: a conflicted jj change is reported, and the anchor adds
        no operation to the jj operation log (no snapshot)."""
        with TempDir() as tmp:
            env = isolated_env(tmp)
            repo = os.path.join(tmp, "r")
            run(["jj", "git", "init", "--colocate", repo], tmp, env)
            f = os.path.join(repo, "f.txt")
            write(f, "base\n")
            run(["jj", "commit", "-m", "base"], repo, env)
            write(f, "left\n")
            run(["jj", "commit", "-m", "left"], repo, env)
            run(["jj", "new", "description(base)"], repo, env)
            write(f, "right\n")
            run(["jj", "commit", "-m", "right"], repo, env)
            run(["jj", "new", "description(left)", "description(right)"], repo, env)
            run(["jj", "status"], repo, env)
            write(f, "unsnapshotted edit\n")
            before = jj_op_count(repo, env)
            info = anchor(repo, env)
            self.assertTrue(info["jj"]["conflict"])
            self.assertIn("CONFLICT", usul_vcs.format_anchor(info))
            self.assertEqual(jj_op_count(repo, env), before)


class Degraded(unittest.TestCase):
    def test_non_repository(self):
        """Witness for MECH-VCS: outside a repository the anchor says so and advises
        against initializing one without consent."""
        with TempDir() as tmp:
            if usul_vcs.find_roots(tmp) != (None, None, None):
                self.skipTest("temporary directory is inside a repository")
            info = anchor(tmp, isolated_env(tmp))
            self.assertEqual(info["vcs"], "none")
            self.assertIn("without consent", usul_vcs.format_anchor(info))

    def test_missing_tools(self):
        """Witness for MECH-VCS: a repository with the tool missing degrades to a note."""
        with TempDir() as tmp:
            os.makedirs(os.path.join(tmp, "r", ".jj"))
            os.makedirs(os.path.join(tmp, "g", ".git"))
            jj = usul_vcs.anchor(os.path.join(tmp, "r"), which=lambda name: None)
            git = usul_vcs.anchor(os.path.join(tmp, "g"), which=lambda name: None)
            self.assertIn("`jj` is not on PATH", " ".join(jj["notes"]))
            self.assertIn("`git` is not on PATH", " ".join(git["notes"]))
            self.assertIn("workspace path unavailable", usul_vcs.anchor(os.path.join(tmp, "missing"))["notes"])

    def test_file_uri_and_bad_paths(self):
        """Witness for MECH-ANCHOR: file:// URIs are accepted and absent paths degrade."""
        with TempDir() as tmp:
            uri = "file:///" + tmp.replace("\\", "/").lstrip("/")
            self.assertEqual(os.path.normcase(usul_vcs.anchor(uri)["path"]), os.path.normcase(tmp))
        self.assertEqual(usul_vcs.anchor(None)["vcs"], "none")


if __name__ == "__main__":
    unittest.main()
