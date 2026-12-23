#!/usr/bin/env python3
"""Measure hook latency as the host would pay it: a fresh interpreter per event.

"Cold" is the first invocation in this run (new state directory, interpreter
and scripts possibly not in the OS file cache). It is not a guaranteed
cold-boot measurement. "Warm" is the median and p90 of the following runs.

why: docs/lineage.md#mech-latency
"""

import json
import os
import statistics
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HOOK = os.path.join(HERE, "usul_hook.py")

CASES = {
    "pre-tool/read": ("pre-tool", {"toolCall": {"name": "run_command", "args": {"CommandLine": "git status"}}}),
    "pre-tool/publish": ("pre-tool", {"toolCall": {"name": "run_command", "args": {"CommandLine": "git push origin main"}}}),
    "pre-tool/edit": ("pre-tool", {"toolCall": {"name": "edit_file", "args": {"Path": "src/app.py"}}}),
    "pre-invocation/idle": ("pre-invocation", {"conversationId": "bench", "invocationNum": 1}),
    "session-start": ("session-start", {"workspacePaths": [os.path.dirname(HERE)]}),
}


def repo_cases(tmp):
    """SessionStart inside disposable Git and colocated jj repositories, when the tools exist."""
    import shutil
    cases = {}
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.path.join(tmp, "gitconfig"), GIT_CONFIG_NOSYSTEM="1")
    open(env["GIT_CONFIG_GLOBAL"], "w").close()
    if shutil.which("git"):
        repo = os.path.join(tmp, "git-repo")
        subprocess.run(["git", "init", "-q", repo], env=env, check=True)
        cases["session-start/git"] = ("session-start", {"workspacePaths": [repo]})
    if shutil.which("jj"):
        repo = os.path.join(tmp, "jj-repo")
        subprocess.run(["jj", "git", "init", "--colocate", repo], env=env, check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cases["session-start/jj"] = ("session-start", {"workspacePaths": [repo]})
    return cases


def hook_commands():
    """The exact command strings from hooks.json, keyed by our event argument."""
    with open(os.path.join(os.path.dirname(HERE), "hooks.json"), "r", encoding="utf-8") as fh:
        spec = json.load(fh)
    out = {}
    for events in spec.values():
        for handlers in events.values():
            for h in handlers if isinstance(handlers, list) else []:
                for inner in h.get("hooks", [h]):
                    cmd = inner.get("command", "")
                    out[cmd.split("usul_hook.py ", 1)[-1].split()[0]] = cmd
    return out


def run_once(event, payload, env, shell_cmd=None):
    data = json.dumps(payload).encode("utf-8")
    start = time.perf_counter()
    if shell_cmd:  # as the host runs it: via cmd /c or sh -c, cwd = plugin root
        proc = subprocess.run(shell_cmd, shell=True, cwd=os.path.dirname(HERE), input=data, env=env,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    else:
        proc = subprocess.run([sys.executable, "-B", HOOK, event], input=data, env=env,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    elapsed = (time.perf_counter() - start) * 1000.0
    json.loads(proc.stdout.decode("utf-8"))  # must always be valid JSON
    return elapsed


def main(runs=21, shell=False):
    env = dict(os.environ, USUL_STATE_DIR=tempfile.mkdtemp(prefix="usul-bench-"))
    commands = hook_commands() if shell else {}
    print("python %s on %s; %d runs per case; mode=%s" % (
        sys.version.split()[0], sys.platform, runs, "hooks.json command via shell" if shell else "direct interpreter"))
    print("%-22s %9s %11s %9s" % ("case", "cold ms", "warm p50", "warm p90"))
    results = {}
    cases = dict(CASES)
    cases.update(repo_cases(env["USUL_STATE_DIR"]))
    for name, (event, payload) in cases.items():
        samples = [run_once(event, payload, env, commands.get(event)) for _ in range(runs)]
        warm = sorted(samples[1:])
        p90 = warm[int(round(0.9 * (len(warm) - 1)))]
        results[name] = {"cold": samples[0], "p50": statistics.median(warm), "p90": p90}
        print("%-22s %9.1f %11.1f %9.1f" % (name, samples[0], results[name]["p50"], p90))
    return results


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--shell"]
    main(int(args[0]) if args else 21, shell="--shell" in sys.argv)
