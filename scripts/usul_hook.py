#!/usr/bin/env python3
"""Usul lifecycle hook entry point (standard library only).

Usage (from hooks.json, cwd = plugin root):
    python3 -B scripts/usul_hook.py session-start | pre-tool | post-tool | pre-invocation

Contract with the host (verified against the public hook documentation; see
docs/platform.md): JSON on stdin, one JSON object on stdout, exit code 0.

Invariants:
  * Never emits {"decision": "allow"}. The strongest "yes" is an empty object,
    which leaves the host's own permission system in charge.
  * Consequential actions get "ask" or "force_ask" with an informed-choice reason.
  * A malformed PreToolUse event is treated as unknown and gets "ask".
  * State holds only advisory kinds per hashed conversation id; never raw
    commands, file paths, file contents, or transcripts.

why: docs/lineage.md#mech-approval
why: docs/lineage.md#mech-unknown
why: docs/lineage.md#mech-anchor
why: docs/lineage.md#mech-advisory
why: docs/lineage.md#mech-state
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

STATE_TTL_SECONDS = 7 * 24 * 3600
MAX_SCAN_BYTES = 256 * 1024

ADVISORIES = {
    "mock-test": ("A test file that uses mocks or patches was edited in this session. Before treating "
                  "a passing run as evidence, confirm some test exercises the real boundary, e.g. "
                  "`python3 -B {root}/scripts/usul_witness.py mock-scan --target <module.func> --tests <dir>`."),
    "contract": ("A formal contract or harness configuration file was edited in this session. Before "
                 "relying on it, list its other consumers and any migration or rollback it requires, e.g. "
                 "`python3 -B {root}/scripts/usul_witness.py callers --symbol <name> --root <dir>`."),
}


def _read_event():
    try:
        raw = sys.stdin.read()
    except (OSError, ValueError):
        return None
    if not raw or not raw.strip():
        return None
    try:
        event = json.loads(raw)
    except ValueError:
        return None
    return event if isinstance(event, dict) else None


# --------------------------------------------------------------------- state
# why: docs/lineage.md#mech-state

def state_dir():
    for key in ("USUL_STATE_DIR", "PLUGIN_DATA"):
        value = os.environ.get(key)
        if value:
            return os.path.join(value, "state") if key == "PLUGIN_DATA" else value
    base = (os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_STATE_HOME")
            or os.path.join(os.path.expanduser("~"), ".local", "state"))
    return os.path.join(base, "usul-harness", "state")


def _state_path(conversation_id):
    import hashlib
    digest = hashlib.sha256(str(conversation_id).encode("utf-8")).hexdigest()[:24]
    return os.path.join(state_dir(), "conv-%s.json" % digest)


def load_state(conversation_id):
    try:
        with open(_state_path(conversation_id), "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return {"pending": [], "delivered": []}
    if not isinstance(data, dict):
        return {"pending": [], "delivered": []}
    return {"pending": [k for k in data.get("pending", []) if k in ADVISORIES],
            "delivered": [k for k in data.get("delivered", []) if k in ADVISORIES]}


def save_state(conversation_id, state):
    path = _state_path(conversation_id)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump({"pending": sorted(set(state["pending"])),
                   "delivered": sorted(set(state["delivered"]))}, fh)
    os.replace(tmp, path)


def prune_state(now=None):
    import time
    now = now or time.time()
    directory = state_dir()
    try:
        names = os.listdir(directory)
    except OSError:
        return 0
    removed = 0
    for name in names:
        if not (name.startswith("conv-") and name.endswith(".json")):
            continue
        full = os.path.join(directory, name)
        try:
            if now - os.path.getmtime(full) > STATE_TTL_SECONDS:
                os.remove(full)
                removed += 1
        except OSError:
            pass
    return removed


# -------------------------------------------------------------------- events

def session_start(event):
    """why: docs/lineage.md#mech-anchor"""
    import usul_vcs
    event = event or {}
    paths = event.get("workspacePaths") or []
    start = paths[0] if paths else event.get("cwd")
    prune_state()
    text = usul_vcs.format_anchor(usul_vcs.anchor(start))
    return {"injectSteps": [{"systemMessage": {"systemMessage": text}}]}


def pre_tool(event):
    """why: docs/lineage.md#mech-approval"""
    if event is None:
        return {"decision": "ask",
                "reason": "Usul pause (unknown). The tool event could not be parsed, so Usul cannot "
                          "tell what this action changes. Declining has no effect. [MECH-UNKNOWN]"}
    import usul_policy
    verdict = usul_policy.classify_tool_call(event.get("toolCall"))
    if verdict.decision is None:
        return {}
    return {"decision": verdict.decision, "reason": verdict.reason()}


def _advisory_kinds(tool_call):
    import usul_policy
    if not isinstance(tool_call, dict) or str(tool_call.get("name", "")).lower() not in usul_policy.EDIT_TOOLS:
        return []
    args = tool_call.get("args") if isinstance(tool_call.get("args"), dict) else {}
    path = next((args[k] for k in usul_policy.PATH_KEYS if args.get(k)), None)
    if not path:
        return []
    kinds = []
    norm = str(path).replace("\\", "/")
    base = norm.rsplit("/", 1)[-1].lower()
    if usul_policy.CONTRACT_PATH.search(norm):
        kinds.append("contract")
    is_test = (base.startswith("test_") or base.endswith("_test.py") or base.endswith("_test.go")
               or ".test." in base or ".spec." in base or "/tests/" in norm.lower())
    if is_test:
        try:
            with open(path, "rb") as fh:
                blob = fh.read(MAX_SCAN_BYTES).decode("utf-8", "replace")
        except OSError:
            blob = ""
        if any(tok in blob for tok in ("mock", "Mock", "patch(", "monkeypatch", "jest.fn", "sinon", "gomock")):
            kinds.append("mock-test")
    return kinds


def post_tool(event):
    """Record advisory kinds only; the native PostToolUse contract can replace
    a tool result but cannot append to it, so delivery happens at PreInvocation.
    why: docs/lineage.md#mech-advisory"""
    if not event or event.get("error"):
        return {}
    kinds = _advisory_kinds(event.get("toolCall"))
    conv = event.get("conversationId")
    if not kinds or not conv:
        return {}
    state = load_state(conv)
    fresh = [k for k in kinds if k not in state["delivered"] and k not in state["pending"]]
    if fresh:
        state["pending"].extend(fresh)
        save_state(conv, state)
    return {}


def pre_invocation(event):
    """Deliver each advisory kind at most once per conversation.
    why: docs/lineage.md#mech-advisory"""
    if not event or not event.get("conversationId"):
        return {}
    conv = event["conversationId"]
    if not os.path.exists(_state_path(conv)):
        return {}
    state = load_state(conv)
    if not state["pending"]:
        return {}
    root = os.environ.get("PLUGIN_ROOT") or os.path.dirname(HERE)
    text = "Usul advisory: " + " ".join(ADVISORIES[k].format(root=root) for k in sorted(state["pending"]))
    text += " [MECH-ADVISORY]"
    state["delivered"].extend(state["pending"])
    state["pending"] = []
    save_state(conv, state)
    return {"injectSteps": [{"systemMessage": {"systemMessage": text}}]}


HANDLERS = {
    "session-start": session_start,
    "pre-tool": pre_tool,
    "post-tool": post_tool,
    "pre-invocation": pre_invocation,
}


def main(argv):
    name = argv[1] if len(argv) > 1 else ""
    event = _read_event()
    handler = HANDLERS.get(name)
    try:
        out = handler(event) if handler else {}
    except Exception:  # a hook must always answer with valid JSON
        out = ({"decision": "ask", "reason": "Usul pause (unknown). The Usul hook hit an internal "
                "error while classifying this action. Declining has no effect. [MECH-UNKNOWN]"}
               if name == "pre-tool" else {})
    sys.stdout.write(json.dumps(out))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
