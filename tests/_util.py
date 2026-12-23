"""Shared helpers for Usul tests: disposable repositories with isolated config.

Every repository is created under a fresh temporary directory, with Git and
jj configuration redirected to temporary files so tests never read or write
the user's own settings.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
HOOK = os.path.join(SCRIPTS, "usul_hook.py")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

HAVE_GIT = shutil.which("git") is not None
HAVE_JJ = shutil.which("jj") is not None


def isolated_env(tmp):
    gitconfig = os.path.join(tmp, "gitconfig")
    jjconfig = os.path.join(tmp, "jjconfig.toml")
    if not os.path.exists(gitconfig):
        with open(gitconfig, "w", encoding="utf-8") as fh:
            fh.write("[init]\n\tdefaultBranch = main\n[core]\n\tautocrlf = false\n")
    if not os.path.exists(jjconfig):
        with open(jjconfig, "w", encoding="utf-8") as fh:
            fh.write('[user]\nname = "Usul Test"\nemail = "usul@example.invalid"\n')
    env = dict(os.environ)
    env.update({
        "GIT_CONFIG_GLOBAL": gitconfig, "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Usul Test", "GIT_AUTHOR_EMAIL": "usul@example.invalid",
        "GIT_COMMITTER_NAME": "Usul Test", "GIT_COMMITTER_EMAIL": "usul@example.invalid",
        "JJ_CONFIG": jjconfig, "JJ_USER": "Usul Test", "JJ_EMAIL": "usul@example.invalid",
        "USUL_STATE_DIR": os.path.join(tmp, "usul-state"),
    })
    return env


def run(argv, cwd, env, check=True):
    proc = subprocess.run(argv, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and proc.returncode != 0:
        raise AssertionError("%s failed (%d): %s" % (argv, proc.returncode,
                                                     proc.stderr.decode("utf-8", "replace")))
    return proc


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def read(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def git_repo(tmp, env, name="repo", commit=True):
    repo = os.path.join(tmp, name)
    os.makedirs(repo)
    run(["git", "init", "-q", "-b", "main"], repo, env)
    if commit:
        write(os.path.join(repo, "f.txt"), "base\n")
        run(["git", "add", "f.txt"], repo, env)
        run(["git", "commit", "-q", "-m", "base"], repo, env)
    return repo


def run_hook(event, payload, env, raw=None):
    data = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run([sys.executable, "-B", HOOK, event], input=data.encode("utf-8"), env=env,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=ROOT)
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")
    return json.loads(proc.stdout.decode("utf-8"))


class TempDir(object):
    def __enter__(self):
        self.path = tempfile.mkdtemp(prefix="usul-test-")
        return self.path

    def __exit__(self, *exc):
        def onerror(func, path, _):
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(self.path, onerror=onerror)
