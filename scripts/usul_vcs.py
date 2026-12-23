"""Workspace anchor: detect jj / Git repository state without rewriting it.

Read-only by construction:
  * jj runs with --ignore-working-copy, so it does not snapshot the working
    copy or add an operation to the operation log;
  * git runs with --no-optional-locks, so `git status` does not refresh the
    index or take index.lock.
The cost is that jj reports the working copy as of its last snapshot; the
anchor says so instead of hiding it.

why: docs/lineage.md#mech-vcs
why: docs/lineage.md#mech-anchor
"""

import os
import shutil
import subprocess

CONFLICT_CODES = frozenset(["DD", "AU", "UD", "UA", "DU", "AA", "UU"])
JJ_TEMPLATE = ('change_id.shortest(8) ++ "\\t" ++ commit_id.short(12) ++ "\\t" ++ '
               'if(conflict, "conflict", "") ++ "\\t" ++ if(empty, "empty", "changed") ++ "\\t" ++ '
               'local_bookmarks.map(|b| b.name()).join(",") ++ "\\t" ++ if(divergent, "divergent", "")')


def _normalize(path):
    if not path:
        return None
    path = str(path)
    if path.startswith("file://"):
        path = path[7:]
        if len(path) > 2 and path[0] == "/" and path[2] == ":":
            path = path[1:]
    return os.path.abspath(path)


def find_roots(start):
    """Walk upward from `start`; return (jj_root, git_root, git_dir)."""
    jj_root = git_root = git_dir = None
    cur = start
    while cur:
        if jj_root is None and os.path.isdir(os.path.join(cur, ".jj")):
            jj_root = cur
        dotgit = os.path.join(cur, ".git")
        if git_root is None and os.path.exists(dotgit):
            git_root = cur
            git_dir = dotgit
            if os.path.isfile(dotgit):
                try:
                    with open(dotgit, "r", encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().strip()
                    if line.startswith("gitdir:"):
                        git_dir = os.path.normpath(os.path.join(cur, line[7:].strip()))
                except OSError:
                    pass
        if jj_root and git_root:
            break
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return jj_root, git_root, git_dir


def _start(argv, cwd):
    """Start a read-only VCS command; commands run concurrently to keep the
    once-per-session anchor fast."""
    env = dict(os.environ)
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env.setdefault("LC_ALL", "C")
    env["GIT_TERMINAL_PROMPT"] = "0"
    try:
        return subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except OSError:
        return None


def _finish(proc, timeout=4.0):
    if proc is None:
        return None
    try:
        out, _ = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.communicate()
        return None
    if proc.returncode != 0:
        return None
    return out.decode("utf-8", "replace")


def _git_start(root, git_bin):
    status = _start([git_bin, "--no-optional-locks", "-C", root, "status", "--porcelain=v1",
                     "--branch", "--untracked-files=no"], root)
    sha = _start([git_bin, "--no-optional-locks", "-C", root, "rev-parse", "--short=12", "HEAD"], root)
    return status, sha


def _git_state(git_dir, procs):
    info = {"head": None, "branch": None, "detached": False, "unborn": False,
            "tracked_changes": None, "conflicts": None, "operation": None}
    out = _finish(procs[0])
    sha = _finish(procs[1])
    if out is None:
        info["error"] = "git status failed"
        return info
    lines = out.splitlines()
    changes = conflicts = 0
    for line in lines:
        if line.startswith("## "):
            head = line[3:]
            if head.startswith("No commits yet on "):
                info["unborn"] = True
                info["branch"] = head[len("No commits yet on "):].strip()
            elif head.startswith("HEAD (no branch)"):
                info["detached"] = True
            else:
                info["branch"] = head.split("...", 1)[0].strip()
            continue
        if len(line) >= 2:
            changes += 1
            if line[:2] in CONFLICT_CODES:
                conflicts += 1
    info["tracked_changes"] = changes
    info["conflicts"] = conflicts
    if not info["unborn"]:
        info["head"] = sha.strip() if sha else None
    if git_dir and os.path.isdir(git_dir):
        for marker, label in (("MERGE_HEAD", "merge"), ("rebase-merge", "rebase"),
                              ("rebase-apply", "rebase/am"), ("CHERRY_PICK_HEAD", "cherry-pick"),
                              ("REVERT_HEAD", "revert"), ("BISECT_LOG", "bisect")):
            if os.path.exists(os.path.join(git_dir, marker)):
                info["operation"] = label
                break
    return info


def _jj_start(root, jj_bin):
    return _start([jj_bin, "--ignore-working-copy", "--no-pager", "--color=never", "-R", root,
                   "log", "-r", "@", "--no-graph", "-T", JJ_TEMPLATE], root)


def _jj_state(proc):
    out = _finish(proc)
    if out is None:
        return {"error": "jj log failed"}
    fields = (out.strip().split("\t") + [""] * 6)[:6]
    return {"change": fields[0], "commit": fields[1], "conflict": fields[2] == "conflict",
            "empty": fields[3] == "empty", "bookmarks": [b for b in fields[4].split(",") if b],
            "divergent": fields[5] == "divergent"}


def anchor(start, which=shutil.which):
    """Return a dict describing the workspace; never raises for missing tools."""
    path = _normalize(start)
    result = {"path": path, "vcs": "none", "colocated": False, "notes": []}
    if not path or not os.path.isdir(path):
        result["notes"].append("workspace path unavailable")
        return result
    jj_root, git_root, git_dir = find_roots(path)
    jj_bin = which("jj") if jj_root else None
    git_bin = which("git") if git_root else None
    if jj_root:
        result["vcs"] = "jj"
        result["root"] = jj_root
        result["colocated"] = bool(git_root and os.path.normcase(git_root) == os.path.normcase(jj_root))
        jj_proc = _jj_start(jj_root, jj_bin) if jj_bin else None
        git_procs = _git_start(git_root, git_bin) if (result["colocated"] and git_bin) else None
        if jj_bin:
            result["jj"] = _jj_state(jj_proc)
            result["notes"].append("jj working-copy state is as of its last snapshot (not refreshed by Usul)")
        else:
            result["notes"].append("jj repository detected but `jj` is not on PATH")
        if git_procs:
            result["git"] = _git_state(git_dir, git_procs)
    elif git_root:
        result["vcs"] = "git"
        result["root"] = git_root
        if git_bin:
            result["git"] = _git_state(git_dir, _git_start(git_root, git_bin))
        else:
            result["notes"].append("Git repository detected but `git` is not on PATH")
    return result


def format_anchor(info):
    lines = ["Usul workspace anchor: %s" % (info.get("path") or "(unknown)")]
    vcs = info.get("vcs")
    if vcs == "none":
        lines.append("- VCS: no jj or Git repository detected; do not initialize one without consent.")
    else:
        kind = "jj (Git-backed, colocated)" if info.get("colocated") else ("jj" if vcs == "jj" else "Git")
        lines.append("- VCS: %s at %s" % (kind, info.get("root")))
    jj = info.get("jj")
    if jj and "error" not in jj:
        flags = [f for f, on in (("conflict", jj["conflict"]), ("divergent", jj["divergent"])) if on]
        lines.append("- jj @: change %s, commit %s, %s%s%s" % (
            jj["change"], jj["commit"], "empty" if jj["empty"] else "has changes",
            ("; bookmarks: " + ", ".join(jj["bookmarks"])) if jj["bookmarks"] else "",
            ("; " + ", ".join(flags).upper()) if flags else ""))
        lines.append("- A jj change ID is not a Git commit SHA; cite the commit ID for published links.")
    elif jj:
        lines.append("- jj: %s" % jj["error"])
    git = info.get("git")
    if git and "error" not in git:
        if git["unborn"]:
            head = "no commits yet on %s" % git["branch"]
        elif git["detached"]:
            head = "detached HEAD at %s%s" % (git["head"], " (normal for colocated jj)" if info.get("colocated") else "")
        else:
            head = "branch %s at %s" % (git["branch"], git["head"])
        extra = []
        if git["conflicts"]:
            extra.append("%d CONFLICTED path(s)" % git["conflicts"])
        if git["operation"]:
            extra.append("%s in progress" % git["operation"])
        lines.append("- Git: %s; %d tracked change(s)%s" % (
            head, git["tracked_changes"], ("; " + "; ".join(extra)) if extra else ""))
    elif git:
        lines.append("- Git: %s" % git["error"])
    for note in info.get("notes", []):
        lines.append("- Note: %s" % note)
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    print(format_anchor(anchor(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())))
