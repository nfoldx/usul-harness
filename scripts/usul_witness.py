#!/usr/bin/env python3
"""Independent witnesses for test fidelity and blast radius (standard library only).

  mock-scan  Static AST check: which tests replace a target with a test double,
             and which tests call the real target directly.
  exercise   Runtime check: run a unittest suite with the real target wrapped
             by a counter, and report how many real calls actually happened.
             A patched target is replaced by the double, so masked calls do not
             count.
  callers    List call sites of a symbol across a source tree before a shared
             boundary changes.

The tool reports observations. It does not decide whether a mock is
appropriate; a test double is a design choice, not a moral failing.

why: docs/lineage.md#mech-mock
why: docs/lineage.md#mech-callers
"""

import argparse
import ast
import json
import os
import subprocess
import sys

PATCH_NAMES = frozenset(["patch", "patch.object", "mock.patch", "mock.patch.object",
                         "unittest.mock.patch", "unittest.mock.patch.object", "monkeypatch.setattr",
                         "patch.dict"])
SKIP_DIRS = frozenset([".git", ".jj", "__pycache__", "node_modules", ".venv", "venv", ".tox"])


def _dotted(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return ".".join(reversed(parts))
    return ""


def _iter_py(paths):
    for base in paths:
        if os.path.isfile(base) and base.endswith(".py"):
            yield base
            continue
        for root, dirs, files in os.walk(base):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for name in sorted(files):
                if name.endswith(".py"):
                    yield os.path.join(root, name)


def _patched_attr(call):
    """Return (description, attribute name) if `call` patches something."""
    name = _dotted(call.func)
    if name not in PATCH_NAMES:
        return None
    args = call.args
    if name.endswith("patch.object") or (name == "monkeypatch.setattr" and len(args) >= 3):
        if len(args) >= 2 and isinstance(args[1], ast.Constant) and isinstance(args[1].value, str):
            return ("%s(%s, %r)" % (name, _dotted(args[0]) or "?", args[1].value), args[1].value)
        return None
    if args and isinstance(args[0], ast.Constant) and isinstance(args[0].value, str):
        return ("%s(%r)" % (name, args[0].value), args[0].value.rsplit(".", 1)[-1])
    return None


def _calls_in(node):
    for sub in ast.walk(node):
        if isinstance(sub, ast.Call):
            yield sub


def scan_tests(target, paths):
    """Return per-test observations for `target` ("module.func")."""
    func = target.rsplit(".", 1)[-1]
    observations = []
    for path in _iter_py(paths):
        try:
            with open(path, "r", encoding="utf-8") as fh:
                tree = ast.parse(fh.read(), filename=path)
        except (OSError, SyntaxError, ValueError):
            continue
        scopes = [(None, tree)]
        scopes += [(n, n) for n in tree.body if isinstance(n, ast.ClassDef)]
        for cls, scope in scopes:
            class_patches = []
            if cls is not None:
                for dec in cls.decorator_list:
                    if isinstance(dec, ast.Call):
                        hit = _patched_attr(dec)
                        if hit and hit[1] == func:
                            class_patches.append(hit[0])
            for node in scope.body:
                if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) or not node.name.startswith("test"):
                    continue
                patches = list(class_patches)
                for dec in node.decorator_list:
                    if isinstance(dec, ast.Call):
                        hit = _patched_attr(dec)
                        if hit and hit[1] == func:
                            patches.append(hit[0])
                direct = 0
                body_calls = (c for stmt in node.body for c in _calls_in(stmt))
                for call in body_calls:
                    hit = _patched_attr(call)
                    if hit and hit[1] == func:
                        patches.append(hit[0])
                        continue
                    f = call.func
                    if (isinstance(f, ast.Name) and f.id == func) or (isinstance(f, ast.Attribute) and f.attr == func):
                        direct += 1
                observations.append({
                    "test": "%s::%s%s" % (os.path.relpath(path), (cls.name + ".") if cls else "", node.name),
                    "line": node.lineno, "patches": patches, "direct_calls": direct})
    return observations


def verdict(target, observations, scope):
    mocked = [o for o in observations if o["patches"]]
    real = [o for o in observations if o["direct_calls"] and not o["patches"]]
    if real:
        return 0, "[VERIFIED] %d test(s) call `%s` directly without replacing it." % (len(real), target)
    if mocked:
        return 2, ("[MOCK-MASKED] %d test(s) replace `%s` with a test double and no test calls the real "
                   "function directly. A green run here is not evidence about `%s` itself. Indirect calls "
                   "are not analyzed statically; use `exercise` for a runtime count." % (len(mocked), target, target))
    return 3, "[0 MATCHES IN %s] no test patches or directly calls `%s` (query: AST call/patch of `%s`)." % (
        scope, target, target.rsplit(".", 1)[-1])


def cmd_mock_scan(args):
    obs = scan_tests(args.target, args.tests)
    code, text = verdict(args.target, obs, ", ".join(args.tests))
    if args.json:
        print(json.dumps({"target": args.target, "verdict": text, "exit": code, "observations": obs}, indent=2))
    else:
        for o in obs:
            if o["patches"] or o["direct_calls"]:
                print("- %s (line %d): patches=%s direct_calls=%d" % (
                    o["test"], o["line"], ", ".join(o["patches"]) or "none", o["direct_calls"]))
        print(text)
    return code


RUNNER = r"""
import importlib, json, sys, unittest, functools
module_name, func_name, start = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, ".")
module = importlib.import_module(module_name)
original = getattr(module, func_name)
count = {"n": 0}
@functools.wraps(original)
def counted(*a, **k):
    count["n"] += 1
    return original(*a, **k)
setattr(module, func_name, counted)
suite = unittest.defaultTestLoader.discover(start, top_level_dir=".")
result = unittest.TextTestRunner(stream=open(__import__("os").devnull, "w"), verbosity=0).run(suite)
print(json.dumps({"tests": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
                  "real_calls": count["n"]}))
"""


def exercise(target, project, tests_dir):
    module_name, func_name = target.rsplit(".", 1)
    proc = subprocess.run([sys.executable, "-B", "-c", RUNNER, module_name, func_name, tests_dir],
                          cwd=project, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    lines = proc.stdout.decode("utf-8", "replace").strip().splitlines()
    if proc.returncode != 0 or not lines:
        raise RuntimeError(proc.stderr.decode("utf-8", "replace")[-2000:])
    return json.loads(lines[-1])


def cmd_exercise(args):
    data = exercise(args.target, args.project, args.tests)
    passed = data["tests"] - data["failures"] - data["errors"]
    print("- ran %d test(s): %d passed, %d failed, %d errors; real calls to `%s`: %d" % (
        data["tests"], passed, data["failures"], data["errors"], args.target, data["real_calls"]))
    if data["real_calls"] == 0 and data["tests"] > 0:
        print("[MOCK-MASKED] the suite ran but never executed the real `%s`." % args.target)
        return 2
    print("[VERIFIED] the real `%s` executed %d time(s) during the suite." % (args.target, data["real_calls"]))
    return 0


def find_callers(symbol, root):
    sites = []
    for path in _iter_py([root]):
        try:
            with open(path, "r", encoding="utf-8") as fh:
                tree = ast.parse(fh.read(), filename=path)
        except (OSError, SyntaxError, ValueError):
            continue
        parents = {}
        for node in ast.walk(tree):
            for child in ast.iter_child_nodes(node):
                parents[child] = node
        for call in _calls_in(tree):
            f = call.func
            if (isinstance(f, ast.Name) and f.id == symbol) or (isinstance(f, ast.Attribute) and f.attr == symbol):
                owner, cur = "<module>", call
                while cur in parents:
                    cur = parents[cur]
                    if isinstance(cur, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        owner = cur.name
                        break
                rel = os.path.relpath(path, root)
                base = os.path.basename(rel)
                sites.append({"file": rel.replace("\\", "/"), "line": call.lineno, "in": owner,
                              "test": base.startswith("test_") or base.endswith("_test.py")})
    return sites


def cmd_callers(args):
    sites = find_callers(args.symbol, args.root)
    if not sites:
        print("[0 MATCHES IN %s] no Python call sites of `%s` (query: AST Call name/attribute == %r). "
              "Non-Python consumers and dynamic dispatch are not searched." % (args.root, args.symbol, args.symbol))
        return 3
    modules = sorted({s["file"] for s in sites if not s["test"]})
    for s in sites:
        print("- %s:%d in %s()%s" % (s["file"], s["line"], s["in"], " [test]" if s["test"] else ""))
    print("%d call site(s); %d non-test module(s): %s. Check each consumer's contract before changing `%s`." % (
        len(sites), len(modules), ", ".join(modules) or "none", args.symbol))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="usul_witness", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("mock-scan")
    p.add_argument("--target", required=True, help="module.func under review")
    p.add_argument("--tests", required=True, nargs="+", help="test files or directories")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_mock_scan)
    p = sub.add_parser("exercise")
    p.add_argument("--target", required=True)
    p.add_argument("--project", default=".", help="project root (import root)")
    p.add_argument("--tests", default="tests", help="unittest discovery start dir, relative to project")
    p.set_defaults(fn=cmd_exercise)
    p = sub.add_parser("callers")
    p.add_argument("--symbol", required=True)
    p.add_argument("--root", default=".")
    p.set_defaults(fn=cmd_callers)
    args = parser.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
