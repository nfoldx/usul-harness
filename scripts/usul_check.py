#!/usr/bin/env python3
"""Usul local checks (standard library only).

  trace     Bidirectional traceability between docs/lineage.md and the code,
            prompts, and tests that implement or witness each entry.
  manifest  Structural validation of plugin.json, skills, agents, rules, and
            hooks.json against the published Antigravity plugin format.
  show ID   Forward trace: purpose -> inspiration -> decision -> component ->
            witness -> limitation.
  from-test FILE::TEST
            Reverse trace: from a test back to the decision and the purpose
            it protects.

A passing trace check proves connectivity, not fidelity: it cannot tell
whether a mechanism still serves the purpose its entry describes. That needs
a human reading the entry and the code together.

why: docs/lineage.md#mech-trace
why: docs/lineage.md#mech-manifest
"""

import argparse
import ast
import json
import os
import re
import sys

PREFIX_KIND = {
    "COMMIT": "commitment",
    "MAXIM": "maxim",
    "METHOD": "method",
    "MECH": "mechanism",
    "SKILL": "skill",
    "AGENT": "agent",
}
PREFIX_ALT = "|".join(PREFIX_KIND)
ID_RE = r"(?:" + PREFIX_ALT + r")-[A-Z0-9]+(?:-[A-Z0-9]+)*"
ANCHOR_LINE = re.compile(r'^<a id="([a-z0-9-]+)"></a>\s*$')
INLINE_HEADING = re.compile(r'^(#{2,4})\s+<a id="([a-z0-9-]+)"></a>\s*(' + ID_RE + r')\s+[—-]\s+(.+?)\s*$')
HEADING = re.compile(r"^(#{2,4})\s+(" + ID_RE + r")\s+[—-]\s+(.+?)\s*$")
DEFAULTS_LINE = re.compile(r"^<!--\s*defaults:\s*(.+?)\s*-->$")
TABLE_ROW = re.compile(r'^\|\s*<a id="([a-z0-9-]+)"></a>\s*(' + ID_RE + r')\s*\|(.+)\|\s*$')
FIELD = re.compile(r"^- \*\*([A-Za-z ]+):\*\*\s*(.*)$")
LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)")
WITNESS_TOKEN = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)|`([A-Za-z_][\w.]*)`")
REF_ANCHOR = re.compile(r"lineage\.md#([a-z0-9-]+)")
REF_WITNESS = re.compile(r"Witness for (" + ID_RE + r")")
BRACKET_ID = re.compile(r"\[(" + ID_RE + r")\]")
GENERIC_REF = re.compile(r"lineage\.md(?!#)")

STATUS_KINDS = {"mechanism", "skill", "agent"}
STATUSES = {"enforced", "advisory", "planned", "unsupported"}
IMPLEMENTED = {"enforced", "advisory"}
SKIP_DIRS = {".git", ".jj", "__pycache__", "node_modules", ".venv", "venv"}
NO_COMMENT_FORMATS = (".json",)


class Finding(object):
    def __init__(self, code, where, message):
        self.code, self.where, self.message = code, where, message

    def __str__(self):
        return "%s %s: %s" % (self.code, self.where, self.message)


def _read(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def _rel(root, path):
    return os.path.relpath(path, root).replace("\\", "/")


def slugify(heading):
    text = re.sub(r"<[^>]+>", "", heading).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def anchors_of(text):
    found = set(m.group(1) for m in re.finditer(r'<a id="([^"]+)"', text))
    seen = {}
    in_code = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
            continue
        m = re.match(r"^#{1,6}\s+(.*)$", line)
        if m and not in_code:
            slug = slugify(m.group(1))
            n = seen.get(slug, 0)
            found.add(slug if n == 0 else "%s-%d" % (slug, n))
            seen[slug] = n + 1
    return found


def _kind_of(eid):
    return PREFIX_KIND.get(eid.split("-", 1)[0], "")


def _parse_defaults(raw):
    out = {}
    for part in raw.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip().lower()] = v.strip()
    return out


# ---------------------------------------------------------------- lineage

def parse_lineage(path):
    entries, findings, order = {}, [], []
    lines = _read(path).splitlines()
    section_defaults = {}
    table_cols = []
    i = 0

    def record(eid, anchor, title, fields, where):
        kind = _kind_of(eid)
        if kind and "kind" not in fields:
            fields["kind"] = kind
        if "status" not in fields and "status" in section_defaults and kind in STATUS_KINDS:
            fields["status"] = section_defaults["status"]
        if "witness" in section_defaults and kind in STATUS_KINDS:
            existing = fields.get("witnesses", "")
            fields["witnesses"] = (section_defaults["witness"] + "; " + existing).strip("; ")
        if anchor != eid.lower():
            findings.append(Finding("E001", where, "anchor %r does not match ID %s" % (anchor, eid)))
        if eid in entries:
            findings.append(Finding("E001", where, "duplicate ID %s (first at %s)" % (eid, entries[eid]["where"])))
        else:
            entries[eid] = {"id": eid, "anchor": anchor, "title": title, "fields": fields, "where": where}
            order.append(eid)

    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section_defaults = {}
            table_cols = []
            i += 1
            continue
        dm = DEFAULTS_LINE.match(line.strip())
        if dm:
            section_defaults.update(_parse_defaults(dm.group(1)))
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            table_cols = [c.strip().lower() for c in line.strip().strip("|").split("|")]
            i += 2
            continue
        tm = TABLE_ROW.match(line)
        if tm and table_cols:
            anchor, eid = tm.group(1), tm.group(2)
            cells = [c.strip() for c in tm.group(3).split("|")]
            fields = {}
            title = eid
            for col, val in zip(table_cols[1:], cells):
                if col in ("title", "purpose", "summary"):
                    title = val
                elif col == "component":
                    fields["components"] = val
                elif col == "eval":
                    fields["witnesses"] = val
                elif col in ("key limit", "limit"):
                    fields["limits"] = val
                else:
                    fields[col] = val
            record(eid, anchor, title, fields, "docs/lineage.md:%d" % (i + 1))
            i += 1
            continue
        im = INLINE_HEADING.match(line)
        if im:
            level, anchor, eid, title = len(im.group(1)), im.group(2), im.group(3), im.group(4)
            j = i
        else:
            am = ANCHOR_LINE.match(line)
            if not am:
                i += 1
                continue
            anchor = am.group(1)
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            hm = HEADING.match(lines[j]) if j < len(lines) else None
            if not hm:
                i += 1
                continue
            level, eid, title = len(hm.group(1)), hm.group(2), hm.group(3)
        fields = {}
        k = j + 1
        while (k < len(lines) and not ANCHOR_LINE.match(lines[k]) and not INLINE_HEADING.match(lines[k])
               and not re.match(r"^#{1,%d}\s" % level, lines[k])):
            f = FIELD.match(lines[k])
            if f:
                fields[f.group(1).strip().lower()] = f.group(2).strip()
            k += 1
        record(eid, anchor, title, fields, "docs/lineage.md:%d" % (j + 1))
        i = k

    anchors = re.findall(r'<a id="([a-z0-9-]+)"></a>', _read(path))
    for a in sorted(set(x for x in anchors if anchors.count(x) > 1)):
        findings.append(Finding("E001", "docs/lineage.md", "duplicate anchor id %r" % a))
    return entries, order, findings


def parse_witnesses(text):
    groups, current = [], None
    for m in WITNESS_TOKEN.finditer(text or ""):
        if m.group(1):
            current = {"path": m.group(1), "names": []}
            groups.append(current)
        elif current is not None:
            current["names"].append(m.group(2))
    return groups


def _derive_evidence(fields):
    if fields.get("evidence"):
        return fields["evidence"]
    groups = parse_witnesses(fields.get("witnesses", ""))
    parts = []
    if any(g["path"].endswith(".py") for g in groups):
        parts.append("automated")
    if any(g["path"].endswith(".md") for g in groups):
        parts.append("manual rubric in evals/")
    return "; ".join(parts)


def _ids_in(text, by_anchor):
    ids = set(REF_WITNESS.findall(text))
    for a in REF_ANCHOR.findall(text):
        ids.add(by_anchor.get(a, "?" + a))
    return ids


def _policy_ids(path):
    """IDs bound to every Rule(...) and Verdict(...) in a policy module."""
    ids, missing = set(), []
    try:
        tree = ast.parse(_read(path))
    except (OSError, SyntaxError):
        return ids, missing
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("Rule", "Verdict"):
            idx = 2 if node.func.id == "Rule" else 1
            arg = node.args[idx] if len(node.args) > idx else None
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and re.match(ID_RE + "$", arg.value):
                ids.add(arg.value)
            elif isinstance(arg, ast.Attribute) and arg.attr == "why":
                pass  # forwarded from a Rule, whose own ID is checked above
            else:
                missing.append(node.lineno)
    return ids, missing


def _test_docs(path):
    """{test_name: (docstring, lineno)} for every test function in a file."""
    out = {}
    try:
        tree = ast.parse(_read(path))
    except (OSError, SyntaxError):
        return None
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
            out[node.name] = (ast.get_docstring(node) or "", node.lineno)
    return out


def _md_files(root, exclude):
    for base, dirs, files in os.walk(root):
        rel = _rel(root, base)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS
                         and not any((rel + "/" + d).lstrip("./").startswith(e) for e in exclude))
        for name in sorted(files):
            if name.endswith(".md"):
                yield os.path.join(base, name)


def check_links(root, exclude):
    findings, count = [], 0
    cache = {}
    for path in _md_files(root, exclude):
        text = _read(path)
        in_code = False
        for lineno, line in enumerate(text.splitlines(), 1):
            if line.startswith("```"):
                in_code = not in_code
            if in_code:
                continue
            line = re.sub(r"`[^`]*`", "", line)
            for m in LINK.finditer(line):
                target = m.group(2)
                if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                    continue
                count += 1
                where = "%s:%d" % (_rel(root, path), lineno)
                file_part, _, frag = target.partition("#")
                dest = os.path.normpath(os.path.join(os.path.dirname(path), file_part)) if file_part else path
                if not os.path.exists(dest):
                    findings.append(Finding("E002", where, "dangling link -> %s" % target))
                    continue
                if frag and dest.endswith(".md"):
                    if dest not in cache:
                        cache[dest] = anchors_of(_read(dest))
                    if frag not in cache[dest]:
                        findings.append(Finding("E003", where, "missing anchor #%s in %s" % (frag, _rel(root, dest))))
    return findings, count


def check_trace(root, exclude=("tests/fixtures",)):
    lineage = os.path.join(root, "docs", "lineage.md")
    if not os.path.exists(lineage):
        return [Finding("E002", "docs/lineage.md", "lineage file missing")], {}
    entries, order, findings = parse_lineage(lineage)
    by_anchor = {e["anchor"]: eid for eid, e in entries.items()}
    stats = {"entries": len(entries), "status": {}, "witnesses": 0, "reverse_refs": 0}
    link_findings, stats["links"] = check_links(root, exclude)
    findings += link_findings
    docs_dir = os.path.dirname(lineage)

    test_cache = {}
    for eid in order:
        e = entries[eid]
        f, where = e["fields"], e["where"]
        kind = f.get("kind", "")
        if kind not in PREFIX_KIND.values():
            findings.append(Finding("E011", where, "%s has unknown prefix/kind %r" % (eid, kind)))
        status = f.get("status", "").split()[0].strip(".;,") if f.get("status") else ""
        if kind in STATUS_KINDS:
            if status not in STATUSES:
                findings.append(Finding("E011", where, "%s has invalid or missing Status %r" % (eid, f.get("status"))))
            stats["status"][status] = stats["status"].get(status, 0) + 1
        for target in re.findall(r"\(#([a-z0-9-]+)\)", f.get("serves", "")):
            if target not in by_anchor:
                findings.append(Finding("E007", where, "%s serves unknown anchor #%s" % (eid, target)))
        for m in LINK.finditer(f.get("components", "")):
            comp = os.path.normpath(os.path.join(docs_dir, m.group(2).partition("#")[0]))
            if not os.path.exists(comp):
                continue
            if comp.endswith(NO_COMMENT_FORMATS):
                continue
            text = _read(comp)
            ids = _ids_in(text, by_anchor)
            if comp.endswith(".py"):
                ids |= _policy_ids(comp)[0]
            if eid not in ids:
                findings.append(Finding("E004", where, "component %s has no reverse reference to %s"
                                        % (_rel(root, comp), eid)))
        groups = parse_witnesses(f.get("witnesses", ""))
        if status in IMPLEMENTED and not groups:
            findings.append(Finding("E006", where, "%s is %s but names no witness" % (eid, status)))
        for g in groups:
            wpath = os.path.normpath(os.path.join(docs_dir, g["path"].partition("#")[0]))
            if not os.path.exists(wpath):
                findings.append(Finding("E005", where, "witness file missing: %s" % g["path"]))
                continue
            if wpath.endswith(".py"):
                if not g["names"]:
                    findings.append(Finding("E005", where, "witness %s names no test" % _rel(root, wpath)))
                if wpath not in test_cache:
                    test_cache[wpath] = _test_docs(wpath) or {}
                for name in g["names"]:
                    stats["witnesses"] += 1
                    doc = test_cache[wpath].get(name)
                    if doc is None:
                        findings.append(Finding("E005", where, "named witness %s::%s is absent"
                                                % (_rel(root, wpath), name)))
                    elif eid not in REF_WITNESS.findall(doc[0]):
                        findings.append(Finding("E004", "%s:%d" % (_rel(root, wpath), doc[1]),
                                                "test %s is named as witness for %s but its docstring does not say "
                                                "'Witness for %s'" % (name, eid, eid)))
            else:
                stats["witnesses"] += 1
                if eid not in _ids_in(_read(wpath), by_anchor):
                    findings.append(Finding("E004", where, "manual witness %s does not reference %s"
                                            % (_rel(root, wpath), eid)))

    def reverse(path, required, specific=None):
        text = _read(path)
        rel = _rel(root, path)
        ids = _ids_in(text, by_anchor)
        stats["reverse_refs"] += len(ids)
        for i in sorted(ids):
            if i.startswith("?"):
                findings.append(Finding("E007", rel, "reverse reference to unknown anchor #%s" % i[1:]))
        if required and not any(not i.startswith("?") for i in ids):
            findings.append(Finding("E008", rel, "no reverse reference to a lineage entry"))
        if specific and specific not in ids:
            findings.append(Finding("E010", rel, "must reference its own rationale entry %s, not only a generic one"
                                    % specific))
        if GENERIC_REF.search(text) and not ids:
            findings.append(Finding("E010", rel, "generic lineage link without a specific anchor"))
        return text

    skills_dir = os.path.join(root, "skills")
    for name in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
        p = os.path.join(skills_dir, name, "SKILL.md")
        if os.path.exists(p):
            reverse(p, True, "SKILL-" + name.upper())
    agents_dir = os.path.join(root, "agents")
    for name in sorted(os.listdir(agents_dir)) if os.path.isdir(agents_dir) else []:
        if name.endswith(".md"):
            reverse(os.path.join(agents_dir, name), True, "AGENT-" + name[:-3].upper())
    rules = os.path.join(root, "rules", "AGENTS.md")
    if os.path.exists(rules):
        text = reverse(rules, True)
        for section in re.split(r"(?m)^(?=## )", text)[1:]:
            title = section.splitlines()[0][3:].strip()
            if not REF_ANCHOR.search(section):
                findings.append(Finding("E008", "rules/AGENTS.md", "rule group %r has no rationale reference" % title))
    scripts_dir = os.path.join(root, "scripts")
    for name in sorted(os.listdir(scripts_dir)) if os.path.isdir(scripts_dir) else []:
        if name.endswith(".py"):
            p = os.path.join(scripts_dir, name)
            text = reverse(p, True)
            ids, missing = _policy_ids(p)
            for i in sorted(ids | set(BRACKET_ID.findall(text))):
                if i not in entries:
                    findings.append(Finding("E007", _rel(root, p), "script references unknown ID %s" % i))
            for line in missing:
                findings.append(Finding("E008", "%s:%d" % (_rel(root, p), line), "decision without a rationale ID"))
    tests_dir = os.path.join(root, "tests")
    for name in sorted(os.listdir(tests_dir)) if os.path.isdir(tests_dir) else []:
        if name.startswith("test_") and name.endswith(".py"):
            p = os.path.join(tests_dir, name)
            for test, (doc, line) in sorted((_test_docs(p) or {}).items()):
                ids = REF_WITNESS.findall(doc)
                where = "%s:%d" % (_rel(root, p), line)
                if not ids:
                    findings.append(Finding("E009", where, "test %s does not state which decision it witnesses" % test))
                for i in ids:
                    if i not in entries:
                        findings.append(Finding("E007", where, "test %s witnesses unknown ID %s" % (test, i)))
    return findings, stats


# ------------------------------------------------------------- show / from

def _chain(entries, by_anchor, eid, seen=None):
    seen = seen or set()
    if eid in seen or eid not in entries:
        return []
    seen.add(eid)
    out = [eid]
    for a in re.findall(r"\(#([a-z0-9-]+)\)", entries[eid]["fields"].get("serves", "")):
        if a in by_anchor:
            out += _chain(entries, by_anchor, by_anchor[a], seen)
    return out


def show(root, eid, out=sys.stdout):
    entries, order, _ = parse_lineage(os.path.join(root, "docs", "lineage.md"))
    by_anchor = {e["anchor"]: k for k, e in entries.items()}
    if eid not in entries:
        out.write("unknown ID %s\n" % eid)
        return 1
    e = entries[eid]
    f = e["fields"]
    chain = _chain(entries, by_anchor, eid)
    served_by = [k for k in order if e["anchor"] in re.findall(r"\(#([a-z0-9-]+)\)", entries[k]["fields"].get("serves", ""))]
    out.write("%s — %s  (%s)\n" % (eid, e["title"], e["where"]))
    out.write("  Purpose chain : %s\n" % "  <-  ".join("%s %s" % (c, entries[c]["title"]) for c in chain))
    if served_by:
        out.write("  Served by     : %s\n" % ", ".join(served_by))
    for key in ("kind", "status", "commitment", "statement", "inspiration", "decision",
                "components", "witnesses", "limits"):
        if f.get(key):
            out.write("  %-14s: %s\n" % (key.capitalize(), re.sub(r"\]\([^)]*\)", "]", f[key])))
    ev = _derive_evidence(f)
    if ev:
        out.write("  %-14s: %s\n" % ("Evidence", ev))
    return 0


def from_test(root, spec, out=sys.stdout):
    path, _, name = spec.partition("::")
    docs = _test_docs(os.path.join(root, path)) or {}
    if name not in docs:
        out.write("test %s not found\n" % spec)
        return 1
    ids = REF_WITNESS.findall(docs[name][0])
    out.write("%s\n  docstring: %s\n" % (spec, docs[name][0].splitlines()[0] if docs[name][0] else "(none)"))
    code = 0 if ids else 1
    for i in ids:
        out.write("\n")
        code |= show(root, i, out)
    out.write("\nMaintenance question: What human good does this mechanism protect, and what behavior would "
              "betray that purpose even if its tests stayed green?\n")
    return code


# ---------------------------------------------------------------- manifest

MANIFEST_KEYS = {"$schema", "name", "displayName", "description", "version", "disabled", "logo",
                 "suggestedPrompts", "skills", "author", "homepage", "repository", "license", "keywords",
                 "extensions"}
AGENT_KEYS = {"name", "description", "mainAgent", "subagent", "model", "tools", "commandExecutionPolicy",
              "skills", "inheritMcp", "inheritCustomizations"}
MODELS = {"inherit", "flash_lite", "flash", "pro"}
POLICIES = {"off", "auto", "eager", "sandbox"}
FLAT_EVENTS = {"SessionStart", "PreInvocation", "PostInvocation", "Stop"}
GROUPED_EVENTS = {"PreToolUse", "PostToolUse"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def frontmatter(text):
    """Minimal YAML subset: `key: value`, `key: >-` folded blocks, `- item` lists."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    data, key = {}, None
    for line in text[3:end].splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if m:
            key, value = m.group(1), m.group(2).strip()
            data[key] = [] if value == "" else ("" if value in (">-", ">", "|") else value.strip("'\""))
        elif key and line.lstrip().startswith("- ") and isinstance(data.get(key), list):
            data[key].append(line.strip()[2:].strip())
        elif key and isinstance(data.get(key), str):
            data[key] = (data[key] + " " + line.strip()).strip()
        elif key and data.get(key) == []:
            data[key] = line.strip()
    return data


def check_manifest(root):
    findings = []
    path = os.path.join(root, "plugin.json")
    try:
        manifest = json.loads(_read(path))
    except (OSError, ValueError) as exc:
        return [Finding("M001", "plugin.json", "unreadable: %s" % exc)]
    for key in sorted(set(manifest) - MANIFEST_KEYS):
        findings.append(Finding("M002", "plugin.json", "unknown top-level field %r is silently discarded" % key))
    if not NAME_RE.match(str(manifest.get("name", ""))):
        findings.append(Finding("M003", "plugin.json", "name must be lowercase kebab-case"))
    prompts = manifest.get("suggestedPrompts", [])
    if not isinstance(prompts, list) or len(prompts) > 3 or any(not str(p).strip() for p in prompts):
        findings.append(Finding("M004", "plugin.json", "suggestedPrompts must be <= 3 non-empty strings"))
    logo = manifest.get("logo")
    if logo and (os.path.isabs(logo) or "://" in logo or not os.path.exists(os.path.join(root, logo))):
        findings.append(Finding("M005", "plugin.json", "logo must be a bundled relative path"))
    if os.path.exists(os.path.join(root, "AGENTS.md")):
        findings.append(Finding("M006", "AGENTS.md", "root AGENTS.md is ignored; plugin rules live in rules/"))
    skills_dir = os.path.join(root, "skills")
    for name in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
        p = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.exists(p):
            continue
        fm = frontmatter(_read(p))
        where = _rel(root, p)
        if not fm:
            findings.append(Finding("M010", where, "missing YAML frontmatter"))
            continue
        if fm.get("name") != name:
            findings.append(Finding("M011", where, "frontmatter name %r must equal directory %r" % (fm.get("name"), name)))
        desc = fm.get("description") or ""
        if not (1 <= len(desc) <= 1024):
            findings.append(Finding("M012", where, "description must be 1-1024 characters (got %d)" % len(desc)))
    agents_dir = os.path.join(root, "agents")
    for name in sorted(os.listdir(agents_dir)) if os.path.isdir(agents_dir) else []:
        if not name.endswith(".md"):
            continue
        p = os.path.join(agents_dir, name)
        where = _rel(root, p)
        fm = frontmatter(_read(p))
        if not fm or not fm.get("name") or not fm.get("description"):
            findings.append(Finding("M020", where, "agent needs name and description frontmatter"))
            continue
        for key in sorted(set(fm) - AGENT_KEYS):
            findings.append(Finding("M021", where, "unrecognized agent field %r" % key))
        if fm.get("model") and fm["model"] not in MODELS:
            findings.append(Finding("M022", where, "model must be one of %s" % sorted(MODELS)))
        if fm.get("commandExecutionPolicy") and fm["commandExecutionPolicy"] not in POLICIES:
            findings.append(Finding("M023", where, "commandExecutionPolicy must be one of %s" % sorted(POLICIES)))
    hooks = os.path.join(root, "hooks.json")
    if os.path.exists(hooks):
        try:
            spec = json.loads(_read(hooks))
        except ValueError as exc:
            return findings + [Finding("M030", "hooks.json", "invalid JSON: %s" % exc)]
        for group, events in spec.items():
            if not isinstance(events, dict):
                findings.append(Finding("M031", "hooks.json", "%s must map event names to arrays" % group))
                continue
            for event, handlers in events.items():
                if event == "enabled":
                    continue
                if event not in FLAT_EVENTS | GROUPED_EVENTS:
                    findings.append(Finding("M032", "hooks.json", "unsupported event %r" % event))
                    continue
                for h in handlers:
                    inner = h.get("hooks") if event in GROUPED_EVENTS else [h]
                    if event in GROUPED_EVENTS and ("matcher" not in h or not isinstance(inner, list)):
                        findings.append(Finding("M033", "hooks.json", "%s needs {matcher, hooks[]} groups" % event))
                        continue
                    if event in FLAT_EVENTS and "hooks" in h:
                        findings.append(Finding("M033", "hooks.json", "%s takes a flat handler array" % event))
                        continue
                    for handler in inner:
                        cmd = handler.get("command", "")
                        if not cmd or "${PLUGIN_ROOT}" in cmd or re.search(r"(?:^|\s)(?:[A-Za-z]:\\|/)\S*scripts", cmd):
                            findings.append(Finding("M034", "hooks.json", "command must be a relative path: %r" % cmd))
                        for script in re.findall(r"(scripts/[\w./-]+\.py)", cmd):
                            if not os.path.exists(os.path.join(root, script)):
                                findings.append(Finding("M035", "hooks.json", "missing script %s" % script))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(prog="usul_check")
    parser.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("trace")
    sub.add_parser("manifest")
    sub.add_parser("all")
    p = sub.add_parser("show")
    p.add_argument("id")
    p = sub.add_parser("from-test")
    p.add_argument("spec", help="tests/test_x.py::test_name")
    args = parser.parse_args(argv)
    root = os.path.abspath(args.root)
    if args.cmd == "show":
        return show(root, args.id)
    if args.cmd == "from-test":
        return from_test(root, args.spec)
    findings = []
    if args.cmd in ("trace", "all"):
        tf, stats = check_trace(root)
        findings += tf
        print("trace: %d entries, %d links, %d named witnesses, %d reverse references, status=%s" % (
            stats.get("entries", 0), stats.get("links", 0), stats.get("witnesses", 0),
            stats.get("reverse_refs", 0), json.dumps(stats.get("status", {}), sort_keys=True)))
    if args.cmd in ("manifest", "all"):
        mf = check_manifest(root)
        findings += mf
        print("manifest: %d finding(s)" % len(mf))
    for f in findings:
        print(str(f))
    print("RESULT: %s (%d finding(s)). Connectivity only; fidelity to purpose needs human reading." % (
        "FAIL" if findings else "PASS", len(findings)))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
