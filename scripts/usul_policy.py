"""Usul action classifier: pure functions, no I/O, standard library only.

Classifies a proposed tool call as a harmless read, an ordinary local action,
or a consequential action that deserves an informed human choice.

The classifier never authorizes anything. Its strongest "yes" is *no opinion*,
which defers to the host's own permission system.

why: docs/lineage.md#mech-read
why: docs/lineage.md#mech-approval
why: docs/lineage.md#mech-destructive
why: docs/lineage.md#mech-rewrite
why: docs/lineage.md#mech-sensitive
why: docs/lineage.md#mech-contract
why: docs/lineage.md#mech-charter
why: docs/lineage.md#mech-unknown
why: docs/lineage.md#mech-state   (credential redaction in pause reasons)
"""

import re

ASK = "ask"
FORCE_ASK = "force_ask"

# Severity order: the most consequential segment of a compound command wins.
SEVERITY = {
    "read": 0, "preview": 0, "local": 1, "contract": 3, "unknown": 3,
    "rewrite": 4, "external": 8, "sensitive": 7, "charter": 7,
    "destructive": 8, "publish": 9,
}

DECISION = {
    "read": None, "preview": None, "local": None,
    "contract": ASK, "unknown": ASK, "rewrite": ASK,
    "sensitive": FORCE_ASK, "charter": FORCE_ASK, "destructive": FORCE_ASK,
    "external": FORCE_ASK, "publish": FORCE_ASK,
}


class Verdict(object):
    __slots__ = ("kind", "why", "action", "scope", "consequence",
                 "alternative", "reversibility")

    def __init__(self, kind, why, action="", scope="", consequence="",
                 alternative="", reversibility=""):
        self.kind = kind
        self.why = why
        self.action = action
        self.scope = scope
        self.consequence = consequence
        self.alternative = alternative
        self.reversibility = reversibility

    @property
    def decision(self):
        return DECISION[self.kind]

    def reason(self):
        """Informed-choice text: action, scope, consequence, alternative,
        reversibility, and an explicit statement that declining is safe."""
        if self.decision is None:
            return ""
        parts = [
            "Usul pause (%s)." % self.kind,
            "Action: %s." % self.action,
            "Scope: %s." % (self.scope or "not determinable from the call"),
            "Consequence: %s." % self.consequence,
            "Alternative: %s." % self.alternative,
            "Reversibility: %s." % self.reversibility,
            "Declining has no effect; nothing has run yet. [%s]" % self.why,
        ]
        return " ".join(parts)


class Rule(object):
    __slots__ = ("pattern", "kind", "why", "consequence", "alternative",
                 "reversibility", "exempt")

    def __init__(self, pattern, kind, why, consequence, alternative,
                 reversibility, exempt=None):
        self.pattern = re.compile(pattern, re.IGNORECASE)
        self.kind = kind
        self.why = why
        self.consequence = consequence
        self.alternative = alternative
        self.reversibility = reversibility
        self.exempt = re.compile(exempt, re.IGNORECASE) if exempt else None


GIT = r"\bgit(?:\.exe)?(?:\s+(?:-[Cc]\s+\S+|--[\w-]+(?:=\S+)?))*\s+"
JJ = r"\bjj(?:\.exe)?(?:\s+(?:-R\s+\S+|--repository\s+\S+|--[\w-]+(?:=\S+)?))*\s+"
DRY_RUN = r"--dry-run\b|(?:^|\s)-n(?:\s|$)|--what-if\b|-WhatIf\b"

PUBLISH_REVERSIBILITY = ("hard to reverse once others have seen or fetched it; "
                         "retraction is itself another public action")

COMMAND_RULES = (
    # --- external effects: publication, pushes, shared merges, deploys ---
    Rule(GIT + r"push\b", "publish", "MECH-APPROVAL",
         "makes local commits or ref changes visible on a shared remote and may trigger CI or deploys",
         "preview with the same command plus --dry-run, or inspect `git log @{u}..HEAD`",
         PUBLISH_REVERSIBILITY + "; a force push also overwrites remote history",
         exempt=DRY_RUN),
    Rule(JJ + r"git\s+push\b", "publish", "MECH-APPROVAL",
         "pushes jj bookmarks to a shared Git remote",
         "preview with `jj git push --dry-run`",
         PUBLISH_REVERSIBILITY, exempt=DRY_RUN),
    Rule(r"\bgh\s+(?:pr\s+(?:create|merge|close|comment|review|edit|ready)|"
         r"release\s+(?:create|upload|edit|delete)|repo\s+(?:create|delete|edit|rename|archive)|"
         r"issue\s+(?:create|comment|close|edit|delete)|gist\s+create|workflow\s+run|"
         r"api\b.*(?:-X|--method)\s*(?:POST|PUT|PATCH|DELETE))\b",
         "publish", "MECH-APPROVAL",
         "creates or changes content on GitHub that other people can see",
         "draft locally first, or use the read-only `gh ... view` / `gh ... list` form",
         PUBLISH_REVERSIBILITY),
    Rule(r"\b(?:npm|yarn|pnpm|poetry|uv|flit|vsce|ovsx)\s+publish\b|\btwine\s+upload\b|"
         r"\bcargo\s+publish\b|\bgem\s+push\b|\bdocker\s+push\b|\bdotnet\s+nuget\s+push\b",
         "publish", "MECH-APPROVAL",
         "publishes a package or image to a public or shared registry",
         "build and inspect the artifact locally (e.g. `npm pack`, `cargo package`) or add --dry-run",
         "registries often forbid re-publishing a version; yanking does not erase copies",
         exempt=DRY_RUN),
    Rule(r"\b(?:firebase|netlify|vercel|fly|wrangler)\s+deploy\b|\bvercel\s+--prod\b|"
         r"\bterraform\s+(?:apply|destroy)\b|\bkubectl\s+(?:apply|delete|create|replace|patch|scale|rollout|drain)\b|"
         r"\bhelm\s+(?:install|upgrade|uninstall|delete|rollback)\b|"
         r"\b(?:aws|gcloud|az)\b[^\n]*\b(?:deploy|create|delete|update|put|cp|sync|rm|mv)\b",
         "publish", "MECH-APPROVAL",
         "changes shared infrastructure or a running service",
         "use the planning form (`terraform plan`, `kubectl diff`, `helm diff`) and review it",
         "depends on the service; some changes are irreversible"),
    Rule(r"\bcurl\b[^\n]*(?:-X\s*(?:POST|PUT|PATCH|DELETE)|--request\s+(?:POST|PUT|PATCH|DELETE)|"
         r"\s-d\s|\s--data|\s-F\s|--form|--upload-file|-T\s)|"
         r"\b(?:Invoke-WebRequest|Invoke-RestMethod|iwr|irm)\b[^\n]*(?:-Method\s+(?:Post|Put|Patch|Delete)|-Body\b|-InFile\b)|"
         r"\bwget\b[^\n]*--post|\bSend-MailMessage\b|\bsendmail\b|\bmail\s+-s\b",
         "external", "MECH-APPROVAL",
         "sends data to an external service or person",
         "print the request locally and review the payload first",
         "a sent message or request cannot be recalled"),
    Rule(r"(?:^|\s)(?:ssh|scp|sftp)\s|\brsync\b[^\n]*\s\S+:\S*",
         "external", "MECH-APPROVAL",
         "acts on or copies data to a remote machine",
         "describe the remote action and run a read-only check first",
         "remote effects are outside local version control"),

    # --- destructive local operations ---
    Rule(r"\brm\s+(?:-\w*[rRf]\w*|--recursive|--force)\b|"
         r"\b(?:Remove-Item|ri|rm|del|erase|rd|rmdir)\b[^\n]*(?:-Recurse|-Force|\s/s\b|\s/q\b)",
         "destructive", "MECH-DESTRUCTIVE",
         "recursively or forcibly deletes files",
         "list the targets first (e.g. `ls`/`Get-ChildItem`) or move them aside",
         "untracked or ignored files cannot be recovered from version control"),
    Rule(GIT + r"(?:reset\s+--hard|clean\s+-\w*f|checkout\s+(?:--\s+)?\.(?:\s|$)|"
         r"restore\s+(?!--staged)(?:--worktree\s+)?\S|branch\s+-D\b|stash\s+(?:drop|clear)|"
         r"filter-(?:branch|repo)|reflog\s+expire|update-ref\s+-d|gc\b[^\n]*--prune)",
         "destructive", "MECH-DESTRUCTIVE",
         "discards uncommitted work or deletes Git history references",
         "inspect with `git status` / `git stash list` first, or stash instead of discarding",
         "uncommitted changes discarded this way are generally unrecoverable"),
    Rule(JJ + r"(?:abandon|restore|op\s+(?:restore|abandon)|operation\s+(?:restore|abandon)|"
         r"bookmark\s+(?:delete|forget)|b\s+(?:d|delete|forget))\b",
         "destructive", "MECH-DESTRUCTIVE",
         "abandons changes, restores file contents, or edits the operation log",
         "inspect with `jj log` / `jj diff` first",
         "usually reversible with `jj op undo`, except after `jj op abandon`"),
    Rule(r"\bDROP\s+(?:TABLE|DATABASE|SCHEMA)\b|\bTRUNCATE\s+TABLE\b|"
         r"\bDELETE\s+FROM\s+\w+\s*(?:;|$|\")|\bmkfs\b|\bformat\s+[a-z]:|\bdd\s+if=|"
         r"\bshred\b|\bdiskpart\b|\bfind\b[^\n]*\s-delete\b",
         "destructive", "MECH-DESTRUCTIVE",
         "irreversibly removes data",
         "run the equivalent SELECT / listing first and take a backup",
         "irreversible without a backup"),

    # --- history rewrites, merges, persistent environment and settings ---
    Rule(GIT + r"(?:rebase|commit\b[^\n]*--amend|branch\s+-[fm]\b|tag\s+-[df]\b|"
         r"merge(?![\w-])(?![^\n]*--abort)|pull\b|replace\b)",
         "rewrite", "MECH-REWRITE",
         "rewrites or merges history in the local repository",
         "inspect with `git log --graph` first; create a backup branch",
         "usually recoverable through `git reflog` until it expires"),
    Rule(JJ + r"(?:rebase|squash|split|absorb|unsquash|diffedit|backout|undo|"
         r"op\s+undo|operation\s+undo|bookmark\s+(?:set|move|create|rename|track|untrack)|"
         r"b\s+(?:s|set|m|move|c|create))\b",
         "rewrite", "MECH-REWRITE",
         "rewrites jj changes or moves bookmarks that decide what gets pushed",
         "inspect with `jj log` first",
         "reversible with `jj op undo`"),
    Rule(GIT + r"init\b|" + JJ + r"(?:git\s+)?init\b|" + GIT
         + r"config\s+(?:--global|--system)\b(?![^\n]*--(?:get|list))|" + JJ
         + (r"config\s+(?:set|edit)\s+--user\b|\bpip3?\s+install\b|\bpython3?\s+-m\s+pip\s+install\b|"
            r"\bnpm\s+(?:install|i)\s+(?:-g|--global)\b|\bagy\s+plugin\s+(?:install|uninstall|enable|disable)\b|"
            r"\b(?:winget|choco|scoop|brew|apt|apt-get|dnf|yum)\s+(?:install|uninstall|remove|upgrade)\b|"
            r"\bsetx\b|SetEnvironmentVariable|\breg\s+(?:add|delete)\b"),
         "rewrite", "MECH-REWRITE",
         "initializes a repository or changes persistent tools, packages, or settings",
         "state the exact change and confirm it is wanted in this project",
         "reversible with effort; may affect other projects on this machine",
         exempt=r"--dry-run\b"),
)

SENSITIVE_PATH = re.compile(
    r"(?:^|[\\/\s\"'=])(?:\.env(?!\.(?:example|sample|template)\b)(?:\.[\w.-]+)?|id_rsa|id_ed25519|id_ecdsa|"
    r"[\w.-]*\.pem|[\w.-]*\.p12|[\w.-]*\.pfx|[\w-]*\.key|\.npmrc|\.pypirc|\.netrc|"
    r"\.git-credentials|credentials(?:\.json)?|secrets?\.(?:json|ya?ml|toml|env)|kubeconfig|"
    r"\.ssh[\\/][^\s\"']+|\.aws[\\/]credentials)(?=$|[\s\"'\\/;|])",
    re.IGNORECASE)

ENV_DUMP = re.compile(r"^(?:env|printenv|set)$|^(?:get-childitem|gci|ls|dir)\s+env:", re.IGNORECASE)

READ_COMMANDS = frozenset("""
ls dir cat type echo pwd cd set-location sl get-childitem gci get-content gc select-string sls
rg grep findstr head tail wc which where where.exe get-command gcm test-path get-item gi
get-location resolve-path measure-object select-object sort-object format-table format-list
out-string write-output write-host convertfrom-json convertto-json tree stat file du df date
get-date whoami hostname get-filehash diff fc more less get-process jq
""".split())

LOCAL_COMMANDS = frozenset("""
python python3 py pytest node npm npx pnpm yarn go cargo rustc make bazel bazelisk mvn gradle
dotnet deno bun ruby rake tsc eslint ruff black mypy flake8 pylint prettier jest vitest mkdir md
new-item ni touch cp copy copy-item mv move move-item code tox nox uv pre-commit
""".split())

GIT_READ = re.compile(
    r"^(?:status|log|diff|show|blame|rev-parse|ls-files|ls-tree|cat-file|describe|shortlog|grep|"
    r"remote(?:\s+(?:-v|show|get-url)\b.*)?$|branch(?:\s+(?:--list|-a|-r|-v|-vv|--show-current|--contains)\b[^\n]*)*$|"
    r"tag(?:\s+(?:-l|--list)\b[^\n]*)?$|config\s+(?:--get|--list|-l)\b|fetch\b|worktree\s+list|stash\s+list|"
    r"stash\s+show|reflog(?:\s+show)?\b|merge-base|for-each-ref|count-objects|version|help|--version)",
    re.IGNORECASE)
GIT_LOCAL = re.compile(r"^(?:add|commit|switch|checkout\s+-b|stash(?:\s+push)?\b|restore\s+--staged|"
                       r"cherry-pick|mv|rm\s+--cached|notes\s+add)", re.IGNORECASE)
JJ_READ = re.compile(
    r"^(?:status|st|log|diff|show|op\s+log|operation\s+log|evolog|obslog|file\s+(?:show|list|annotate)|"
    r"cat|files|bookmark\s+list|b\s+l(?:ist)?|branch\s+list|root|workspace\s+list|config\s+(?:list|get|path)|"
    r"git\s+fetch|git\s+remote\s+list|help|version|--version|tag\s+list|resolve\s+--list|interdiff)\b",
    re.IGNORECASE)
JJ_LOCAL = re.compile(r"^(?:new|commit|ci|describe|desc|edit|next|prev|fix|sparse)\b", re.IGNORECASE)

PLAN_COMMANDS = re.compile(r"^(?:terraform\s+(?:plan|validate|fmt\s+-check|show)|kubectl\s+(?:get|describe|diff|logs)|"
                           r"helm\s+(?:diff|list|status|template)|npm\s+pack|cargo\s+package)\b", re.IGNORECASE)

SEGMENT_SPLIT = re.compile(r"\s*(?:&&|\|\||;|\||\r?\n)\s*")
LEADING_NOISE = re.compile(r"^(?:&\s*|\.\s+|sudo\s+|env\s+(?:\w+=\S+\s+)+|(?:\w+=\S+\s+)+|"
                           r"cmd(?:\.exe)?\s+/c\s+|(?:powershell|pwsh)(?:\.exe)?\s+(?:-\w+\s+)*)",
                           re.IGNORECASE)
GIT_SUB = re.compile(r"^git(?:\.exe)?(?:\s+(?:-[Cc]\s+\S+|--[\w-]+(?:=\S+)?))*\s+(.*)$", re.IGNORECASE)
JJ_SUB = re.compile(r"^jj(?:\.exe)?(?:\s+(?:-R\s+\S+|--repository\s+\S+|--[\w-]+(?:=\S+)?))*\s+(.*)$", re.IGNORECASE)

REDACTIONS = (
    (re.compile(r"(https?://)[^/\s:@]+:[^@\s]+@"), r"\1***@"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}\b"), "***"),
    (re.compile(r"(?i)(--?(?:token|password|passwd|secret|api-?key|auth)[=\s]+)\S+"), r"\1***"),
    (re.compile(r"(?i)(authorization:\s*bearer\s+)\S+"), r"\1***"),
)


def redact(text, limit=240):
    """Remove obvious credentials before echoing a command back to a person."""
    for pattern, repl in REDACTIONS:
        text = pattern.sub(repl, text)
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def _strip_noise(segment):
    previous = None
    while previous != segment:
        previous = segment
        segment = LEADING_NOISE.sub("", segment).strip()
    return segment.strip("'\"")


def _first_token(segment):
    token = segment.split(None, 1)[0] if segment else ""
    token = token.replace("\\", "/").rsplit("/", 1)[-1].lower()
    return token[:-4] if token.endswith(".exe") else token


def _classify_segment(segment):
    seg = _strip_noise(segment)
    if not seg:
        return Verdict("read", "MECH-READ")
    for rule in COMMAND_RULES:
        if rule.pattern.search(seg):
            if rule.exempt is not None and rule.exempt.search(seg):
                return Verdict("preview", "MECH-READ")
            return Verdict(rule.kind, rule.why, redact(seg), _scope(seg), rule.consequence,
                           rule.alternative, rule.reversibility)
    if SENSITIVE_PATH.search(seg) or ENV_DUMP.search(seg):
        return Verdict("sensitive", "MECH-SENSITIVE", redact(seg), "secret-bearing file or environment",
                       "may expose credentials to the model context or to logs",
                       "reference the variable name without printing its value",
                       "exposed secrets must be rotated; exposure cannot be undone")
    token = _first_token(seg)
    if token == "git":
        m = GIT_SUB.match(seg)
        rest = m.group(1) if m else ""
        if GIT_READ.match(rest):
            return Verdict("read", "MECH-READ")
        if GIT_LOCAL.match(rest):
            return Verdict("local", "MECH-READ")
    elif token == "jj":
        m = JJ_SUB.match(seg)
        rest = m.group(1) if m else ""
        if JJ_READ.match(rest):
            return Verdict("read", "MECH-READ")
        if JJ_LOCAL.match(rest):
            return Verdict("local", "MECH-READ")
    elif token == "find" and re.search(r"\s-exec\b", seg):
        pass
    elif PLAN_COMMANDS.match(seg):
        return Verdict("preview", "MECH-READ")
    elif token in READ_COMMANDS:
        return Verdict("read", "MECH-READ")
    elif token in LOCAL_COMMANDS:
        return Verdict("local", "MECH-READ")
    return Verdict("unknown", "MECH-UNKNOWN", redact(seg), "", "Usul cannot tell what this command changes",
                   "run a known read-only command first, or confirm what this one does",
                   "unknown")


def _scope(seg):
    m = re.search(r"\bpush\b\s*(.*)$", seg, re.IGNORECASE)
    if m:
        args = [a for a in m.group(1).split() if not a.startswith("-")]
        return redact("remote/refspec: %s" % (" ".join(args) if args else "configured upstream (implicit)"), 160)
    targets = [a for a in seg.split()[1:] if not a.startswith("-")]
    return redact(" ".join(targets[:6]), 120) if targets else ""


def classify_command(command_line):
    """Classify a shell command line. Returns the most consequential Verdict."""
    if not isinstance(command_line, str) or not command_line.strip():
        return Verdict("unknown", "MECH-UNKNOWN", "(empty or missing command)", "",
                       "the tool event did not contain a readable command",
                       "re-issue the command explicitly", "unknown")
    worst = None
    for segment in SEGMENT_SPLIT.split(command_line.strip()):
        verdict = _classify_segment(segment)
        if worst is None or SEVERITY[verdict.kind] > SEVERITY[worst.kind]:
            worst = verdict
    return worst


CONTRACT_PATH = re.compile(
    r"(?:\.proto|\.thrift|\.avsc|\.tla|\.lean|\.graphql|\.prisma)$|(?:^|/)migrations?/|"
    r"(?:^|/)schema\.(?:sql|json|ya?ml)$|(?:^|/)openapi\.(?:ya?ml|json)$|(?:^|/)\.github/workflows/|"
    r"(?:^|/)hooks\.json$|(?:^|/)plugin\.json$|(?:^|/)rules/agents\.md$", re.IGNORECASE)
CHARTER_PATH = re.compile(r"(?:^|/)docs/lineage\.md$", re.IGNORECASE)
REPO_INTERNALS = re.compile(r"(?:^|/)\.(?:git|jj)/", re.IGNORECASE)

EDIT_TOOLS = frozenset(["write_file", "edit_file", "write_to_file", "replace_file_content",
                        "multi_replace_file_content", "create_file"])
PATH_KEYS = ("Path", "TargetFile", "AbsolutePath", "file_path", "path", "FilePath")
COMMAND_KEYS = ("CommandLine", "command", "Command", "commandLine")

MCP_MUTATING = re.compile(
    r"(?:^|[_\-.])(?:send|post|create|delete|remove|publish|merge|push|upload|update|write|reply|"
    r"comment|share|invite|transfer|pay|charge|deploy|approve|close|archive|rename|submit)(?:[_\-.]|$)",
    re.IGNORECASE)


def _norm_path(path):
    return str(path).replace("\\", "/")


def classify_edit(path):
    p = _norm_path(path)
    if REPO_INTERNALS.search(p):
        return Verdict("sensitive", "MECH-SENSITIVE", "edit %s" % redact(p, 160), redact(p, 160),
                       "writes directly into version-control internals and can corrupt the repository",
                       "use the VCS command that performs this change",
                       "may be unrecoverable")
    if SENSITIVE_PATH.search("/" + p):
        return Verdict("sensitive", "MECH-SENSITIVE", "edit %s" % redact(p, 160), redact(p, 160),
                       "writes a secret-bearing file; contents may enter the model context or history",
                       "edit it yourself, or use a template such as .env.example",
                       "secrets written into history must be rotated")
    if CHARTER_PATH.search(p):
        return Verdict("charter", "MECH-CHARTER", "edit %s" % redact(p, 160), redact(p, 160),
                       "changes the authorial charter, which only its author may approve",
                       "propose the wording in chat and let the author edit or approve it",
                       "reversible in version control, but silent drift of purpose is the harm")
    if CONTRACT_PATH.search(p):
        return Verdict("contract", "MECH-CONTRACT", "edit %s" % redact(p, 160), redact(p, 160),
                       "changes a formal contract or harness configuration that other components rely on",
                       "list affected callers and required migrations before editing",
                       "reversible in version control; downstream consumers may already depend on it")
    return Verdict("local", "MECH-READ")


def classify_tool_call(tool_call):
    """Entry point used by the PreToolUse hook. `tool_call` is the payload's
    `toolCall` object: {"name": ..., "args": {...}}."""
    if not isinstance(tool_call, dict):
        return Verdict("unknown", "MECH-UNKNOWN", "(unreadable tool event)", "",
                       "Usul could not read the proposed action", "retry the action", "unknown")
    name = str(tool_call.get("name") or "")
    args = tool_call.get("args")
    if not isinstance(args, dict):
        args = {}
    lname = name.lower()
    if lname == "run_command":
        for key in COMMAND_KEYS:
            if key in args:
                return classify_command(args.get(key))
        return classify_command(None)
    if lname in EDIT_TOOLS:
        for key in PATH_KEYS:
            if args.get(key):
                return classify_edit(args[key])
        return Verdict("unknown", "MECH-UNKNOWN", "%s without a path" % name, "",
                       "Usul could not determine which file would change",
                       "re-issue the edit with an explicit path", "unknown")
    if lname == "call_mcp_tool" or lname.startswith("mcp_"):
        target = "%s.%s" % (args.get("ServerName", ""), args.get("ToolName", name))
        if MCP_MUTATING.search(str(args.get("ToolName", name))):
            return Verdict("external", "MECH-APPROVAL", "MCP tool %s" % redact(target, 120), redact(target, 120),
                           "an external tool reports an action verb that may change data or notify people",
                           "use a read/list/get tool from the same server first",
                           "depends on the service")
        return Verdict("read", "MECH-READ")
    return Verdict("read", "MECH-READ")
