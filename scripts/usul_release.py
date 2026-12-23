#!/usr/bin/env python3
"""Release preview: prepare and check a publication, then hand the decision back.

This tool automates the toil of checking (clean tree, no conflicts, tests pass,
exactly which commits would leave the machine) and shows the result. It has no
publish, push, or tag command. Publication stays a human act.

It makes no network calls: "ahead/behind" is computed from remote-tracking refs
recorded at the last fetch, and the preview says so.

why: docs/lineage.md#mech-release
"""

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import usul_vcs  # noqa: E402


def _git(root, *args):
    proc = subprocess.run(["git", "--no-optional-locks", "-C", root] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL,
                          env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
    return proc.returncode, proc.stdout.decode("utf-8", "replace").strip()


def _jj(root, *args):
    proc = subprocess.run(["jj", "--ignore-working-copy", "--no-pager", "--color=never", "-R", root] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
    return proc.returncode, proc.stdout.decode("utf-8", "replace").strip()


def preview(repo, remote="origin", branch=None, test_cmd=None):
    info = usul_vcs.anchor(repo)
    plan = {"vcs": info["vcs"], "blockers": [], "commits": [], "notes": [
        "Based on remote-tracking refs from the last fetch; Usul made no network call."]}
    if info["vcs"] == "none":
        plan["blockers"].append("no jj or Git repository at %s" % info["path"])
        return plan
    root = info["root"]
    git = info.get("git") or {}
    jj = info.get("jj") or {}
    if git.get("conflicts"):
        plan["blockers"].append("%d conflicted path(s)" % git["conflicts"])
    if git.get("operation"):
        plan["blockers"].append("%s in progress" % git["operation"])
    if jj.get("conflict"):
        plan["blockers"].append("jj working-copy change has conflicts")
    if info["vcs"] == "git":
        if git.get("unborn"):
            plan["blockers"].append("no commits yet")
            return plan
        if git.get("tracked_changes"):
            plan["blockers"].append("%d uncommitted tracked change(s) would not be published" % git["tracked_changes"])
        branch = branch or git.get("branch")
        if not branch:
            plan["blockers"].append("detached HEAD: pass --branch explicitly")
            return plan
        local_ref = branch
        upstream = "%s/%s" % (remote, branch)
        has_upstream = _git(root, "rev-parse", "--verify", "--quiet", "refs/remotes/" + upstream)[0] == 0
        rng = ("%s..%s" % (upstream, local_ref)) if has_upstream else local_ref
        code, out = _git(root, "log", "--oneline", "--no-decorate", rng)
        plan["commits"] = out.splitlines() if code == 0 and out else []
        if has_upstream:
            behind = _git(root, "rev-list", "--count", "%s..%s" % (local_ref, upstream))[1]
            if behind and behind != "0":
                plan["blockers"].append("local %s is %s commit(s) behind %s; publishing would need a merge or force"
                                        % (branch, behind, upstream))
        else:
            plan["notes"].append("%s has no record of %r; publishing would create it." % (remote, branch))
        plan["action"] = "git push %s %s" % (remote, branch)
        plan["alternative"] = "keep the commits local, or push to a personal draft branch you can delete"
    else:
        if not branch:
            plan["blockers"].append("jj: pass --branch <bookmark> to preview what that bookmark would publish")
            return plan
        code, out = _jj(root, "log", "--no-graph", "-r", "%s@%s..%s" % (branch, remote, branch),
                        "-T", 'commit_id.short(12) ++ " " ++ description.first_line() ++ "\\n"')
        if code != 0:
            code, out = _jj(root, "log", "--no-graph", "-r", "::%s ~ ::remote_bookmarks()" % branch,
                            "-T", 'commit_id.short(12) ++ " " ++ description.first_line() ++ "\\n"')
            plan["notes"].append("%s@%s not found; publishing would create it." % (branch, remote))
        plan["commits"] = [l for l in out.splitlines() if l.strip()] if code == 0 else []
        plan["action"] = "jj git push --bookmark %s --remote %s" % (branch, remote)
        plan["alternative"] = "keep the bookmark local; `jj git push --dry-run` shows the same plan"
    if not plan["commits"]:
        plan["blockers"].append("nothing to publish")
    if test_cmd:
        proc = subprocess.run(test_cmd, shell=True, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        plan["tests"] = "passed" if proc.returncode == 0 else "FAILED (exit %d)" % proc.returncode
        if proc.returncode != 0:
            plan["blockers"].append("verification command failed: %s" % test_cmd)
    plan["consequence"] = "the listed commits become visible on %r and may trigger CI or deploys" % remote
    plan["reversibility"] = "hard to reverse after others fetch; retraction is another public action"
    return plan


def render(plan):
    lines = ["Usul release preview (%s). Nothing has been published." % plan["vcs"]]
    if plan.get("action"):
        lines.append("- Action you would run: `%s`" % plan["action"])
    lines.append("- Scope: %d commit(s)" % len(plan["commits"]))
    lines += ["    %s" % c for c in plan["commits"][:20]]
    if len(plan["commits"]) > 20:
        lines.append("    ... %d more" % (len(plan["commits"]) - 20))
    for key in ("consequence", "alternative", "reversibility", "tests"):
        if plan.get(key):
            lines.append("- %s: %s" % (key.capitalize(), plan[key]))
    for b in plan["blockers"]:
        lines.append("- BLOCKER: %s" % b)
    for n in plan["notes"]:
        lines.append("- Note: %s" % n)
    lines.append("- Decision: yours. Usul has no publish command; declining requires no action.")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="usul_release", description="Preview a publication; never perform it.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("preview")
    p.add_argument("--repo", default=".")
    p.add_argument("--remote", default="origin")
    p.add_argument("--branch")
    p.add_argument("--test-cmd", help="verification command chosen by the human, e.g. 'python3 -B -m unittest'")
    args = parser.parse_args(argv)
    plan = preview(args.repo, args.remote, args.branch, args.test_cmd)
    print(render(plan))
    return 3 if plan["blockers"] else 0


if __name__ == "__main__":
    sys.exit(main())
