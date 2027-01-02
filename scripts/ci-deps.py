#!/usr/bin/env python3
"""Which content verifiers must run for a change? A dependency map DERIVED from the files, never kept by hand.

    python scripts/ci-deps.py --explain                    # every verifier and what it depends on
    python scripts/ci-deps.py --files games/split-it/index.html schools/assets/answer.js
    python scripts/ci-deps.py --changed-from origin/main   # the files changed since a commit (git diff)
    python scripts/ci-deps.py --all                        # select everything (a manual run)
    python scripts/ci-deps.py --push [BEFORE]              # a push to main: the merge's own change (CI-SPEED, 15 Dec 2026)
    python scripts/ci-deps.py --selftest                   # the selection proofs (CI runs this first)
    python scripts/ci-deps.py --selftest --changed-from BASE --github-output F   # CI's Plan job: the proofs, then the
                                                           # selection, on one dependency map (PLAN-MAP-ONCE)

CI (canon §7.8, 4 Oct 2026). The site-wide checks are listed in .github/workflows/check-site.yml; the
"Content verifiers" groups are built from each script's own "# ci-line:" header by scripts/ci-groups.py
(contract V, 7 Oct 2026). Content groups are per-game: on a pull request each of their lines runs only when
this script selects it. Every other group, and the leaderboard-coverage job, always runs (site-wide checks). A push to main
selects from its own change (--push: the diff from HEAD^1, or from the event's `before` commit when the push carried several); a
two-parent HEAD, an unreadable parent, a forced push or no base runs everything, and a manual run (the nightly) runs everything.

A verifier's dependencies, derived from its source and the pages it tests:
  - the script itself and every local module it imports (recursively), or names as a file, except CI's own modules
    (scripts/ci-*): a change to one already runs everything, so following one would only make its literals (its own
    self-test fixtures among them) false dependencies of every verifier that loads it (LINE-LIMIT-SCOPE, 21 Oct 2026);
    a site-wide check it loads (a scripts/check-*.py that is not itself a content verifier) gives its own file and the
    files of the modules it loads in turn, never their literals: their paths, game slugs and self-test fixtures are what
    the check reads site-wide, not what the verifier tests (CONTENT-SAFETY-COVERAGE, #792, 15 Nov 2026: verify-correlation-
    or-coincidence.py loads check-content-safety.py, which loads check-publish-scope.py, whose literals made a docs-only
    change select it);
  - every repo path its string literals name (a file, or a folder as a prefix), except a module whose header (its
    leading "#" lines) holds the line "# ci-deps-literals: none": it gives its file and the files of the modules it
    loads, never their literals, whatever loads it (PINNED-LIVE-DATA, 27 Nov 2026: serve-stubbed.py's table names the
    bot-written files it pins or never serves, and following it made both handovers phone-fit inputs). The line is
    not a "# ci-deps:" header and never read as one;
  - each game it names (a literal equal to a games/ folder name, or containing games/<slug>/): that whole
    folder, plus every local file the game's page loads (src/href and quoted asset paths), followed through
    the shared JS and CSS it loads in turn;
  - every path its own "# ci-deps:" header names (a dependency the derivation cannot see; a games/<slug>/
    folder there counts as a game it names; a pattern with "*", such as docs/lock-bank-batch*.txt, matches as a
    glob, so a file added later is covered). No central per-verifier rule: a verifier declares its own.
  - "# ci-deps: per-page" (PER-PAGE-DEPS, 16 Dec 2026): the check judges each game's or room's page by itself, so its
    finding on one page uses nothing from another's own files. It only narrows merge-pr.py's staleness test (another
    game's merge no longer sends this PR back); it selects nothing and counts as no declared input. Declared only after
    the check's code was read for a count, a uniqueness test, a comparison or a total across pages.
  - "# ci-deps: any-page" (CI-DEPS-ANY-PAGE, 21 Nov 2026), for a site-wide page scanner: selected by a change to a
    served page (an .html outside docs/, scripts/ and tools/), to anything under schools/assets/, escape-rooms/assets/
    or data/, or to any other file a served page loads (page_deps: parents/guide.css, a room's room.js); never by a
    docs-only, scripts-only or .md-only change. It may sit beside paths in the same header.
A verifier that names no page, declares nothing in a "# ci-deps:" header and is not a library's own self-test
(`python scripts/<module>.py --selftest` for a module other scripts import) cannot be mapped, so it ALWAYS runs;
so does one whose pages load a local file through a computed path (a fetch, import() or script element whose
target is not a literal). A page-less verifier that does declare its inputs is selected by them (and by what it
derives: itself, its modules, its literals) (CI-DEPS-ANY-PAGE: the always-set was full at ALWAYS_BUDGET).

A changed path selects:
  - ALL verifiers: anything under .github/, scripts/ci-*, requirements*.txt, or a path in no known area;
  - the verifiers whose dependencies include it;
  - nothing extra: a known area no verifier depends on (other games and pages, docs, data, site-wide check
    scripts). The site-wide checks, which always run, cover those.
"""
import argparse, ast, fnmatch, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SELECTIVE_PREFIX = "Content verifiers"
ALL_PREFIXES = (".github/", "scripts/ci-", "requirements")
# Top-level areas whose files are classified (not "unknown"): the published site, docs and the checks. The self-test
# fails on a folder git tracks that is in neither this set nor ALL_PREFIXES (PHONE-FIT-CHANGED-GAMES, 22 Nov 2026: six
# folders, /class/ the newest, had drifted out, so a change there selected every verifier and the full phone-fit run).
KNOWN_TOP = {"games", "escape-rooms", "schools", "parents", "about", "feedback", "leaderboards", "privacy",
             "essentials", "resit", "spec-map", "the-6-ps", "updates", "year6", "op", "6-7", "data", "docs", ".claude", "scripts",
             "class", "printables", "ugh-stats", "core-maths", "tools", "firebase", "when-will-i-use-this", "christmas", "calculator-skills", "greek-letters"}
KNOWN_ROOT_FILES = {"index.html", "sitemap.xml", "robots.txt", "CNAME", "_config.yml", "CLAUDE.md",
                    ".gitignore", ".gitleaks.toml"}
# Folders too wide to be a dependency: a literal naming one is a URL prefix or a search root, not a file
# the verifier reads (its games come from the slugs it names). Never a prefix match.
WIDE = {"", ".", "..", "games", "schools", "schools/assets", "docs", "data", "scripts", "escape-rooms",
        # contract folders: a verifier that reads a contract declares that file in # ci-deps (VERIFIER-SPLIT)
        "docs/handover/contracts", "docs/history/contracts"}
ANY_PAGE = "any-page"       # the "# ci-deps:" token for a site-wide page scanner
PER_PAGE = "per-page"       # the "# ci-deps:" token for a check that judges each game's or room's page by itself (PER-PAGE-DEPS)
ANY_PAGE_PREFIXES = ("schools/assets/", "escape-rooms/assets/", "data/")
NOT_SERVED = ("docs/", "scripts/", "tools/")
ASSET_EXT = (".js", ".css", ".json", ".csv", ".txt", ".svg", ".png", ".webp", ".jpg", ".woff2", ".woff", ".mjs")


def rel(p):
    return os.path.relpath(p, ROOT).replace(os.sep, "/")


def exists(r):
    return bool(r) and os.path.exists(os.path.join(ROOT, r))


def game_slugs():
    g = os.path.join(ROOT, "games")
    return {d for d in os.listdir(g) if os.path.isfile(os.path.join(g, d, "index.html"))}


# ---------------------------------------------------------------- the workflow's checks
def ci_groups():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ci_groups", os.path.join(ROOT, "scripts", "ci-groups.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def checks():
    """[(group, selective, label, command, script)]: the workflow's site-wide lines, then each content group's
    lines from its scripts' ci-line headers (scripts/ci-groups.py, contract V), in order."""
    out = []
    for group, sel, label, cmd in ci_groups().all_checks():
        m = re.search(r"scripts/[\w.-]+\.py", cmd)
        out.append((group, sel, label, cmd, m.group(0) if m else None))
    return out


def declared_deps():
    """{script: set of repo paths} from each script's '# ci-deps:' header (a folder ends in '/'): extra
    dependencies a verifier declares in its own file, added to the derived ones."""
    out = {}
    for name, info in ci_groups().headers().items():
        if info["deps"]:
            out["scripts/" + name] = {d[2:] if d.startswith("./") else d for d in info["deps"]}
    return out


# ---------------------------------------------------------------- a Python script's own dependencies
# A literal is tagged by where it came from: OWN (the verifier itself), LIB (a module it imports: names
# files it reads, never the games or pages a verifier tests), and JOIN (built by os.path.join or Path /,
# so it is a path even with no "/" in it).
OWN, LIB = "own", "lib"


def py_literals(tree):
    """[(text, is_join)]: every string constant, plus the paths os.path.join(ROOT, "a", "b") and
    Path / "a" / "b" spell out."""
    lits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            lits.append((node.value, False))
        if isinstance(node, ast.Call) and getattr(node.func, "attr", getattr(node.func, "id", "")) in ("join", "Path"):
            # A path from the repo root only when every part after the first (ROOT) is a literal:
            # os.path.join(GAMES_DIR, SLUG, "index.html") is not the portal's index.html.
            tail = node.args[1:] if node.args and not isinstance(node.args[0], ast.Constant) else node.args
            if tail and all(isinstance(a, ast.Constant) and isinstance(a.value, str) for a in tail):
                lits.append(("/".join(a.value for a in tail), True))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            parts, n, ok = [], node, True
            while isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
                if isinstance(n.right, ast.Constant) and isinstance(n.right.value, str):
                    parts.insert(0, n.right.value)
                else:
                    ok = False                       # root / slug / "index.html": not a fixed path
                n = n.left
            if not ok:
                continue
            if isinstance(n, ast.Constant) and isinstance(n.value, str):
                parts.insert(0, n.value)
            if parts:
                lits.append(("/".join(parts), True))
    return lits


_VERIFIERS = None      # the scripts in a selective ("Content verifiers") group, once checks() has been read


def site_check(script):
    """A site-wide check: a scripts/check-*.py that is not itself a content verifier (no hand list of names)."""
    global _VERIFIERS
    if _VERIFIERS is None:
        _VERIFIERS = {s for _, sel, _, _, s in checks() if sel and s}
    return os.path.basename(script).startswith("check-") and script not in _VERIFIERS


LITERALS_NONE = re.compile(r"^# ci-deps-literals: none(?:\s.*)?$")


def declares_no_literals(text):
    """True when the module's header (its leading "#" lines, the shebang included) holds "# ci-deps-literals: none"."""
    for line in text.splitlines():
        if not line.startswith("#"):
            return False
        if LITERALS_NONE.match(line):
            return True
    return False


_FACTS = {}            # (ROOT, path, size, mtime_ns) -> what one file says, read once per process (PLAN-SPEED)


def _stamp(path):
    st = os.stat(os.path.join(ROOT, path))
    return (ROOT, path, st.st_size, st.st_mtime_ns)


def _script_facts(script):
    """(text, string literals, imported top-level modules) of a script. Parsing a script is the map's cost: bank_common.py
    is imported by about 200 verifiers and was parsed and walked once per verifier (3,787 parses, 190 s). The facts are a
    pure function of the file, keyed by its size and modification time, so a test that rewrites the file sees the change."""
    key = ("py",) + _stamp(script)
    hit = _FACTS.get(key)
    if hit is None:
        text = open(os.path.join(ROOT, script), encoding="utf-8").read()
        tree = ast.parse(text)
        mods = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                mods |= {a.name.split(".")[0] for a in node.names}
            elif isinstance(node, ast.ImportFrom) and node.module:
                mods.add(node.module.split(".")[0])
        hit = _FACTS[key] = (text, py_literals(tree), frozenset(mods))
    return hit


def script_deps(script, seen=None, origin=OWN, files_only=False, no_literals=declares_no_literals):
    """(paths, [(text, is_join, origin)]) for a script and, recursively, the local modules it imports. files_only:
    below a site-wide check, or in a module that declares "# ci-deps-literals: none" (no_literals reads that from its
    text), a module gives its file, never its literals (see the docstring)."""
    seen = set() if seen is None else seen
    if (script, files_only) in seen or not exists(script):
        return set(), []
    seen.add((script, files_only))
    text, own, imported = _script_facts(script)
    files_only = files_only or no_literals(text)
    paths = {script}
    lits = [] if files_only else [(t, j, origin) for t, j in own]
    mods = set(imported)
    for t, _ in own:                                 # importlib by file: spec_from_file_location("x", ".../x.py")
        if t.endswith(".py") and exists("scripts/" + os.path.basename(t)):
            mods.add(os.path.basename(t)[:-3])
    for m in mods:
        if exists("scripts/%s.py" % m) and not m.startswith("ci-"):     # CI's own modules: see the docstring
            sub = "scripts/%s.py" % m
            p, l = script_deps(sub, seen, LIB, files_only or site_check(sub), no_literals)
            paths |= p
            lits += l
    return paths, lits


PATHLIKE = re.compile(r"/|\.[A-Za-z0-9]{2,5}$")


def literal_paths(lits):
    """Repo paths the literals name: a file, or a folder (as 'folder/', never a WIDE one, never from a
    library). Only path-like literals count (a '/', a file extension, or built by a join), so a word such
    as "feedback" is not the feedback/ folder. A template ("parents/%s/index.html") names the folder before
    its first placeholder. A library's literals never name a page."""
    out = set()
    for text, joined, origin in lits:
        s = text.strip()
        if not s or "\n" in s or " " in s or len(s) > 200:
            continue
        if not (joined or PATHLIKE.search(s)):
            continue
        cut = min([s.index(c) for c in "%{" if c in s] or [len(s)])
        if cut < len(s):
            s = s[:cut].rsplit("/", 1)[0] + "/"
        s = s.split("?")[0].split("#")[0]
        while s.startswith("./") or s.startswith("/"):
            s = s[1:] if s.startswith("/") else s[2:]
        # A bare file name ("index.html", "roster-levels.json") is a file beside the scripts, never a page:
        # only a literal with a folder in it, or one built by a join, is a path from the repo root.
        bare = not joined and "/" not in text.strip().rstrip("/")
        for cand in (("scripts/" + s,) if bare else (s, "scripts/" + s)):
            cand = os.path.normpath(cand).replace(os.sep, "/") + ("/" if cand.endswith("/") else "")
            if cand.startswith("..") or cand in ("./", "/") or not exists(cand):
                continue
            if os.path.isdir(os.path.join(ROOT, cand)):
                if origin == OWN and cand.rstrip("/") not in WIDE:
                    out.add(cand.rstrip("/") + "/")
            elif not (origin == LIB and cand.endswith(".html")):
                out.add(cand)
    return out


def named_games(lits, slugs):
    """The games a verifier names in its OWN source: a literal equal to a games/ folder, or containing
    games/<slug>."""
    found = set()
    for text, _, origin in lits:
        if origin != OWN:
            continue
        if text in slugs:
            found.add(text)
        for m in re.finditer(r"games/([a-z0-9-]+)", text):
            if m.group(1) in slugs:
                found.add(m.group(1))
    return found


# ---------------------------------------------------------------- what a page loads
REF = re.compile(r"""(?:src|href)\s*=\s*["']([^"'#?]+)|["'`]([^"'`\s]+\.(?:js|css|json|csv|txt|svg|png|webp|jpg|woff2?|mjs))["'`]|url\(\s*["']?([^"')]+)""")
DYNAMIC = re.compile(r"""\b(fetch|import)\s*\(\s*([^)'"`\s][^),]*)|createElement\(\s*['"]script['"]\s*\)""")


def resolve(ref, base_dir):
    if re.match(r"^[a-z]+:|^//|^data:|^mailto:|^#", ref):
        return None
    p = ref.lstrip("/") if ref.startswith("/") else os.path.normpath(os.path.join(base_dir, ref)).replace(os.sep, "/")
    if p.endswith("/"):
        p += "index.html"
    return p if exists(p) else None


SRC_SET = re.compile(r"\.src\s*=(?!\s*[\"'`])")       # a .src given anything but a literal
SRC_LIT = re.compile(r"\.src\s*=\s*([\"'`])(.*?)\1([^;\n]*)")    # a .src given a literal, and what follows it


def src_hazard(text):
    """True when a script element's .src in this file is computed. A literal is fine. A literal https prefix joined
    only to constants (names assigned a literal in this file) is a constant external endpoint, so fine too; any
    other literal joined to something is computed. (The old test, \\.src\\s*=\\s*(?!quote), let \\s* backtrack to
    zero spaces and fired on every literal: 117 of 129 selective verifiers always ran.)"""
    if SRC_SET.search(text):
        return True
    for m in SRC_LIT.finditer(text):
        rest = m.group(3).strip()
        if not rest:
            continue
        parts = [x.strip() for x in rest.split("+")]
        if parts[0] != "" or not re.match(r"^https?://", m.group(2)):
            return True
        for part in parts[1:]:
            if re.match(r"^([\"'`]).*\1$", part):
                continue
            if not (re.match(r"^[A-Za-z_$][\w$]*$", part)
                    and re.search(r"\b%s\s*=\s*[\"'`][^\"'`]*[\"'`]\s*[;,\n]" % re.escape(part), text)):
                return True
    return False


def _page_ops(page):
    """What one page (or JS/CSS file) asks for, in the order it asks: [("load", path) | ("hazard", text)]. A pure function
    of the file (read and scanned once per process, keyed like _script_facts); page_deps replays it."""
    key = ("page",) + _stamp(page)
    hit = _FACTS.get(key)
    if hit is not None:
        return hit
    ops = []
    text = open(os.path.join(ROOT, page), encoding="utf-8", errors="replace").read()
    base = os.path.dirname(page)
    for m in REF.finditer(text):
        ref = next(g for g in m.groups() if g)
        p = resolve(ref, base)
        if p and (p.endswith(ASSET_EXT) or p.endswith(".html")) and not p.endswith("/index.html") or p == page:
            if p and p.endswith(ASSET_EXT):
                ops.append(("load", p))
    for m in DYNAMIC.finditer(text):
        if m.group(0).startswith("createElement"):
            # A script element: fine when every .src it is given in this file is a literal (src_hazard).
            if src_hazard(text):
                ops.append(("hazard", "%s: a script element with a computed src" % page))
            continue
        arg = m.group(2).strip()
        lit = re.search(r"\b%s\s*=\s*['\"`]([^'\"`]+)" % re.escape(arg), text) if re.match(r"^[A-Za-z_$][\w$]*$", arg) else None
        if lit and re.match(r"^https?://", lit.group(1)):
            continue                                 # a constant external endpoint (analytics)
        if lit and resolve(lit.group(1), base):
            ops.append(("load", resolve(lit.group(1), base)))
            continue
        ops.append(("hazard", "%s: %s(%s) loads a computed path" % (page, m.group(1), arg[:40])))
    _FACTS[key] = tuple(ops)
    return _FACTS[key]


def page_deps(page, seen=None, hazards=None):
    """Local files a page (or a JS/CSS file) loads, transitively; hazards = computed-path loads found."""
    seen = set() if seen is None else seen
    hazards = [] if hazards is None else hazards
    if page in seen or not exists(page):
        return seen, hazards
    seen.add(page)
    for kind, what in _page_ops(page):
        if kind == "load":
            page_deps(what, seen, hazards)
        else:
            hazards.append(what)
    return seen, hazards


# ---------------------------------------------------------------- the map
def dependency_map():
    """{script: {"deps": set, "games": set, "always": reason or None}} for every script the workflow runs."""
    slugs = game_slugs()
    libs = set()                                     # modules other scripts import
    for _, _, _, _, s in checks():
        if s:
            p, _ = script_deps(s)
            libs |= {x for x in p if x != s}
    declared = declared_deps()
    out = {}
    for group, sel, label, cmd, s in checks():
        if not s or s in out:
            continue
        paths, lits = script_deps(s)
        games = named_games(lits, slugs)
        extra = declared.get(s, set())               # its own '# ci-deps:' header
        per_page = PER_PAGE in extra                 # a merge-staleness fact only: it selects nothing and declares no input
        extra = extra - {PER_PAGE}
        games |= {m.group(1) for m in (re.match(r"games/([a-z0-9-]+)/?$", d) for d in extra) if m and m.group(1) in slugs}
        deps = set(paths) | literal_paths(lits) | extra
        hazards = []
        pages = {d for d in deps if d.endswith(".html")} | {"games/%s/index.html" % g for g in games}
        for d in list(deps):
            if d.endswith("/"):
                for dp, _, fs in os.walk(os.path.join(ROOT, d)):
                    pages |= {rel(os.path.join(dp, f)) for f in fs if f.endswith(".html")}
        for g in games:
            deps.add("games/%s/" % g)
        for pg in pages:
            loaded, hz = page_deps(pg)
            deps |= loaded
            hazards += hz
        any_page = ANY_PAGE in extra
        deps.discard(ANY_PAGE)
        always = always_reason(hazards, games, pages, s in libs and "--selftest" in cmd, extra)
        out[s] = {"deps": deps, "games": games, "always": always, "selective": sel, "label": label, "any_page": any_page,
                  "per_page": per_page}
    return out


def always_reason(hazards, games, pages, lib_selftest, declared):
    """Why a verifier must run on every change, or None (it is selective). Pure, so --selftest plants each case.
    A computed load (hazards) always runs. A verifier that names no game or page, is not a library's self-test and
    declares nothing in its "# ci-deps:" header (paths or any-page) always runs: nothing says what it reads. One
    that declares its inputs is selected by them (CI-DEPS-ANY-PAGE, 21 Nov 2026)."""
    if hazards:
        return "; ".join(sorted(set(hazards)))
    if not games and not pages and not lib_selftest and not declared:
        return "names no page, declares no ci-deps and is not a library's self-test"
    return None


def in_deps(path, deps):
    return any(path == d or (d.endswith("/") and path.startswith(d)) or ("*" in d and fnmatch.fnmatchcase(path, d))
               for d in deps)


_PAGE_LOADED = None


def served_pages():
    """Every tracked .html outside docs/, scripts/ and tools/: the pages the site serves."""
    out = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True, check=True)
    return [p for p in out.stdout.split() if not p.startswith(NOT_SERVED)]


def is_any_page(path):
    """True when a change to this path selects an any-page verifier: a served page, anything under schools/assets/,
    escape-rooms/assets/ or data/, or any other file a served page loads (built once per process)."""
    global _PAGE_LOADED
    if path.endswith(".html") and not path.startswith(NOT_SERVED):
        return True
    if path.startswith(ANY_PAGE_PREFIXES):
        return True
    if _PAGE_LOADED is None:
        _PAGE_LOADED = set()
        for pg in served_pages():
            _PAGE_LOADED |= page_deps(pg)[0]
    return path in _PAGE_LOADED


def classify(path):
    """'all' | 'known' | 'unknown' for a changed path no verifier depends on."""
    if path.startswith(ALL_PREFIXES):
        return "all"
    top = path.split("/", 1)[0]
    if "/" not in path:
        return "known" if path in KNOWN_ROOT_FILES or path.endswith(".md") else "unknown"
    return "known" if top in KNOWN_TOP else "unknown"


# ---------------------------------------------------------------- shared paths (the full phone-fit run)
PHONE_FIT_CHECKER = "scripts/measure-phone-fit.py"
# The contrast check runs in the same workflow on the same games (SITE-CONTRAST, 22 Nov 2026), so its own files and
# their dependencies (contrast_common.py, scripts/contrast-state.json) are checker files for rule 3 too: without them a
# change to the check, or to its list, would measure no game at all.
CONTRAST_CHECKER = "scripts/check-contrast.py"
# Paths the checker's literals name that are not inputs to its verdict (Jon's rule 3 ruling, 7 Nov 2026,
# PHONE-FIT-FULL-WORKFLOW Amendment 1): its own default output, and the cloud lane's claim list, which changes on
# every claim and unclaim commit. Counting either would start a full measure for no change to any game.
NOT_CHECKER_DEPS = {"docs/phone-fit-report.md", "scripts/answer-lock-state.json"}
# The checker's lists (PHONE-FIT-STATE-SELECTIVE, 22 Nov 2026): per-game data, so rule 3 does not decide it; state_games()
# reads which games' entries a change touches from the file's text before and after. Every PR that fixes a game takes
# it off these lists, and counting the file as shared turned each such one-game run (#876: 1m38s) into a full one
# (#877: 16m58s).
STATE_FILE = "scripts/phone-fit-state.json"
STATE_LISTS = ("known-failures", "sideways", "unmeasurable")     # each {mode: {slug: entry}}
_SHARED_INDEX = None


def _shared_index():
    """(files two or more game pages load, the phone-fit checker's own files), built once per process."""
    global _SHARED_INDEX
    if _SHARED_INDEX is None:
        loaded = {}
        for slug in game_slugs():
            for f in page_deps("games/%s/index.html" % slug)[0]:
                loaded[f] = loaded.get(f, 0) + 1
        paths, lits = script_deps(PHONE_FIT_CHECKER)
        cpaths, clits = script_deps(CONTRAST_CHECKER)
        _SHARED_INDEX = ({f for f, n in loaded.items() if n >= 2},
                         (set(paths) | literal_paths(lits) | set(cpaths) | literal_paths(clits)) - NOT_CHECKER_DEPS)
    return _SHARED_INDEX


def state_games(base_text, head_text):
    """The games whose entries scripts/phone-fit-state.json's change touches, sorted, or None: treat it as shared
    (PHONE-FIT-STATE-SELECTIVE, 22 Nov 2026). base_text and head_text are the file's text before and after (None for a
    side where it does not exist). A game is listed when its entry differs, in any of STATE_LISTS, in any mode: added,
    removed or changed. None when either side does not parse, or when anything else changed: a mode or list added or
    removed, a list or mode that is not a {slug: entry} object, the note, or any other key (scroll-exempt, whose
    entries hold in every mode, among them)."""
    try:
        base, head = json.loads(base_text), json.loads(head_text)
    except (TypeError, ValueError):
        return None
    if not (isinstance(base, dict) and isinstance(head, dict)) or set(base) != set(head):
        return None
    missing, games = object(), set()
    for key in base:
        b, h = base[key], head[key]
        if key not in STATE_LISTS:
            if b != h:
                return None
            continue
        if not (isinstance(b, dict) and isinstance(h, dict)) or set(b) != set(h):
            return None
        for mode in b:
            bm, hm = b[mode], h[mode]
            if not (isinstance(bm, dict) and isinstance(hm, dict)):
                return None
            games |= {g for g in set(bm) | set(hm) if bm.get(g, missing) != hm.get(g, missing)}
    return sorted(games)


def state_report(state):
    """One line for the workflow's log: what the state file's change selects, and why it is shared when it is. A slug
    off the phone-fit roster is named here, never dropped: --only cannot measure it, so the change is shared, and the
    full run reports its entry stale (measure-phone-fit.py's write_report)."""
    games = state_games(*state) if state else None
    if games is None:
        return ("%s: not only per-game entries changed (or a side is unreadable or absent): shared, every game"
                % STATE_FILE)
    off = sorted(set(games) - phone_fit_games())
    if off:
        return "%s: entries changed for %s; NOT on the phone-fit roster: %s: shared, every game" % (
            STATE_FILE, ", ".join(games), ", ".join(off))
    return "%s: entries changed for %s" % (STATE_FILE, ", ".join(games) or "no game (formatting only)")


def is_shared(path, state=None):
    """True when a change to this path can change a game it does not belong to, so the whole library is measured
    (.github/workflows/phone-fit-full.yml, contract PHONE-FIT-FULL-WORKFLOW, 7 Nov 2026). The one definition of
    "shared"; three rules, any one of which makes a path shared:
      1. classify(path) is not "known": CI itself (.github/, scripts/ci-*, requirements*) or a path in no known area;
      2. two or more game pages load it (page_deps over game_slugs(), followed through the JS and CSS they load);
      3. it is scripts/measure-phone-fit.py or scripts/check-contrast.py (SITE-CONTRAST, the same workflow) or one of
         their dependencies (script_deps and the paths their literals name),
         except NOT_CHECKER_DEPS: the checker's own output and the claim list;
         and except STATE_FILE, the checker's lists, which are per-game data (PHONE-FIT-STATE-SELECTIVE, 22 Nov 2026):
         state is its (base text, head text), and state_games() decides. None (not only per-game entries changed, or
         a side unreadable), a slug off the phone-fit roster, or no state given: shared. A list of roster games: not
         shared, and measured_pages() adds those games to the measure.
    Plan's selection (select()) does not call it; nothing here changes what Plan runs."""
    path = path.replace("\\", "/").strip()
    if classify(path) != "known":
        return True
    multi, checker = _shared_index()
    if path == STATE_FILE:
        games = state_games(*state) if state else None
        return path in multi or games is None or bool(set(games) - phone_fit_games())
    return path in multi or in_deps(path, checker)


def unclassified_tops(tracked=None):
    """Top-level folders git tracks that classify() would call "unknown": in neither KNOWN_TOP nor ALL_PREFIXES."""
    if tracked is None:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True)
        tracked = out.stdout.splitlines()
    tops = {p.split("/", 1)[0] for p in tracked if "/" in p}
    return sorted(t for t in tops if t not in KNOWN_TOP and not (t + "/").startswith(ALL_PREFIXES))


# ---------------------------------------------------------------- the games a change touches (the PR phone-fit run)
_MEASURED = None


def phone_fit_games():
    """The games scripts/measure-phone-fit.py measures: its own roster_slugs(), the one definition (loaded once)."""
    global _MEASURED
    if _MEASURED is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("measure_phone_fit", os.path.join(ROOT, PHONE_FIT_CHECKER))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _MEASURED = set(mod.roster_slugs())
    return _MEASURED


def measured_pages(changed_paths, measured=None, state=None):
    """The phone-fit-measured games whose own files (games/<slug>/...) a change touches, sorted
    (PHONE-FIT-CHANGED-GAMES, 22 Nov 2026), and, when the change includes STATE_FILE and state is its (base text, head
    text), the roster games whose entries there changed (state_games(), PHONE-FIT-STATE-SELECTIVE). Games only: phone-fit
    measures nothing else, so /class/, the escape rooms and the hubs give none. A shared path is is_shared()'s question,
    not this one's: the workflow asks both (a state-file slug off the roster makes the change shared there)."""
    measured = phone_fit_games() if measured is None else measured
    out = set()
    for p in changed_paths:
        p = p.replace("\\", "/").strip()
        parts = p.split("/")
        if len(parts) >= 3 and parts[0] == "games" and parts[1] in measured:
            out.add(parts[1])
        if p == STATE_FILE and state:
            out |= set(state_games(*state) or ()) & set(measured)
    return sorted(out)


# ---------------------------------------------------------------- the games the play checks play (CHECK-DIET, Jon 2 Jan 2027)
# check-large-screen.py, check-answer-lock.py and check-site.py's tier 3 play games. On a pull request and a push to main
# they play the games the change can touch, not the library; the nightly plays every game. The plan job asks here, and
# ci_shards.py filters by the answer (MAFFS_GAMES).
PLAY_CHECKS = ("scripts/check-large-screen.py", "scripts/check-answer-lock.py", "scripts/check-site.py")
PLAY_DATA = "data/large-screen.json"                 # per-game entries: {"about": ..., "pages": {page: entry}}
ROSTER_MD = "docs/rules/game-roster.md"
PLAY_ASSETS = ("scripts/fonts/",)                    # the pinned KaTeX and fonts every played page is served
ROSTER_ROW = re.compile(r"^\|[^|]*\|[^|]*\|\s*`([a-z0-9-]+)`\s*\|")
VERIFIER = re.compile(r"^scripts/verify-(.+)\.py$")


def play_index():
    """(the play checks' own code, {file a game page loads: {slugs}}, slugs)."""
    slugs = game_slugs()
    loads = {}
    for slug in slugs:
        for f in page_deps("games/%s/index.html" % slug)[0]:
            loads.setdefault(f, set()).add(slug)
    own = set()
    for script in PLAY_CHECKS:
        own.add(script)
        own |= {p for p in script_deps(script)[0] if p.startswith("scripts/") and p.endswith(".py")
                and not VERIFIER.match(p)}
    return own, loads, slugs


def data_games(base_text, head_text):
    """The games whose data/large-screen.json entries differ, or None: every game (a side unreadable, or anything but
    the entries and the note changed)."""
    try:
        base, head = json.loads(base_text), json.loads(head_text)
        bp, hp = base.pop("pages"), head.pop("pages")
        base.pop("about", None)
        head.pop("about", None)
        if base != head:
            return None
        out = set()
        for page in set(bp) | set(hp):
            if bp.get(page) != hp.get(page):
                parts = page.split("/")
                if len(parts) < 3 or parts[0] != "games":
                    return None
                out.add(parts[1])
        return out
    except (TypeError, ValueError, KeyError, AttributeError):
        return None


def roster_games_changed(base_text, head_text):
    """The slugs whose roster rows differ (added, removed or edited), or None when a side is unreadable."""
    if base_text is None or head_text is None:
        return None
    rows = lambda t: {(m.group(1), l) for l in t.splitlines() for m in [ROSTER_ROW.match(l)] if m}  # noqa: E731
    return {slug for slug, _ in rows(base_text) ^ rows(head_text)}


def play_games(changed, texts=None, index=None):
    """(None, why): play every game; else (sorted slugs, why). `texts(path)` gives (base text, head text) for the two
    per-game data files; without it a change to one of them plays every game."""
    own, loads, slugs = play_index() if index is None else index
    out = set()
    for path in changed:
        path = path.replace("\\", "/").strip()
        if not path:
            continue
        m = VERIFIER.match(path)
        if m and m.group(1) in slugs:
            out.add(m.group(1))
            continue
        if path in own or path.startswith(PLAY_ASSETS):
            return None, "%s is a play check's own code or asset" % path
        if classify(path) == "all":
            return None, "%s changes CI itself" % path
        if path in (PLAY_DATA, ROSTER_MD):
            pair = texts(path) if texts else (None, None)
            got = (data_games if path == PLAY_DATA else roster_games_changed)(*pair)
            if got is None:
                return None, "%s: not only per-game entries changed, or a side is unreadable" % path
            out |= got & slugs
            continue
        parts = path.split("/")
        if len(parts) >= 3 and parts[0] == "games" and parts[1] in slugs:
            out.add(parts[1])
        out |= loads.get(path, set())
        if path not in loads and classify(path) == "unknown":
            return None, "%s is in no known area" % path
    return sorted(out), "the games the change touches"


# ---------------------------------------------------------------- whose plants run (CHECK-DIET PR 2)
def imports_of(script, cache=None):
    """The scripts/*.py a script imports, transitively, itself included: plain imports, and any "name.py" it names in a
    string (how importlib loads a hyphenated module). Over-counts, which only runs more plants."""
    cache = {} if cache is None else cache
    seen, todo = set(), [script]
    while todo:
        path = todo.pop()
        if path in seen or not exists(path):
            continue
        seen.add(path)
        if path not in cache:
            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                tree = ast.parse(f.read())
            names = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names |= {a.name.split(".")[0] + ".py" for a in node.names}
                elif isinstance(node, ast.ImportFrom) and node.module:
                    names.add(node.module.split(".")[0] + ".py")
                elif isinstance(node, ast.Constant) and isinstance(node.value, str) \
                        and re.fullmatch(r"(?:scripts/)?[A-Za-z0-9_-]+\.py", node.value):
                    names.add(node.value.split("/")[-1])
            cache[path] = {"scripts/" + n for n in names}
        todo.extend(cache[path])
    return seen


def plant_scripts(changed, scripts=None):
    """The file names of the scripts whose plants run: each that changed, or imports (transitively) a script that did."""
    changed = {p.replace("\\", "/").strip() for p in changed}
    changed = {p for p in changed if p.startswith("scripts/") and p.endswith(".py")}
    if not changed:
        return []
    if scripts is None:
        scripts = ["scripts/" + n for n in os.listdir(os.path.join(ROOT, "scripts")) if n.endswith(".py")]
    cache = {}
    return sorted(s.split("/")[-1] for s in scripts if imports_of(s, cache) & changed)


def narrow(changed, texts):
    """The change as select() should read it (CHECK-DIET): a per-game data file stands for its games' pages, so one
    game's new measure or roster row does not select every verifier that reaches the file. Unreadable, or changed
    outside its per-game part: left as it is, and selected as itself."""
    paths = [p.replace("\\", "/").strip() for p in changed]
    out = list(paths)
    for path, reader in ((PLAY_DATA, data_games), (ROSTER_MD, roster_games_changed)):
        got = reader(*texts(path)) if path in paths else None
        if got is None:
            continue
        out.remove(path)
        pages = ["games/%s/index.html" % g for g in sorted(got)]
        out += [q for q in pages if q not in out and (path != ROSTER_MD or exists(q))]   # a withdrawn row has no page
    return out


def add_roster_readers(changed, narrowed, dmap, picked, slugs=None):
    """A roster change narrowed to its rows' games still runs every check that reads the roster whole: each one that
    depends on it and is not one game's verifier (scripts/verify-<slug>.py)."""
    if ROSTER_MD not in changed or ROSTER_MD in narrowed:
        return picked
    slugs = game_slugs() if slugs is None else slugs
    for script, info in dmap.items():
        m = VERIFIER.match(script)
        if info["selective"] and not (m and m.group(1) in slugs) and in_deps(ROSTER_MD, info["deps"]):
            picked.setdefault(script, []).append(ROSTER_MD)
    return picked


def file_texts(base):
    """texts(path) for play_games(): the file at `base` and in the tree."""
    def texts(path):
        got = subprocess.run(["git", "show", "%s:%s" % (base, path)], cwd=ROOT, capture_output=True)
        try:
            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                head = f.read()
        except OSError:
            head = None
        return (got.stdout.decode("utf-8", "replace") if got.returncode == 0 else None), head
    return texts


def play_proofs(check):
    """CHECK-DIET: the games the play checks play. Planted changes to one game, one bank, one shared asset, the two
    per-game data files and a check's own code, on a made-up page map (three games; two load the shared asset)."""
    slugs = {"a", "b", "c"}
    index = ({"scripts/check-site.py"}, {"schools/assets/bank-a.js": {"a"}, "schools/assets/shared.js": {"a", "b"},
             "schools/assets/all.js": slugs, "games/a/index.html": {"a"}}, slugs)
    row = lambda s, text: "| 1 | Name | `%s` | KS3 | %s |" % (s, text)  # noqa: E731
    roster = "\n".join(row(s, "x") for s in "abc")
    entry = lambda **pages: json.dumps({"about": "x", "pages": {"games/%s/index.html" % k: v for k, v in pages.items()}})  # noqa: E731
    texts = {ROSTER_MD: (roster, roster.replace(row("b", "x"), row("b", "y"))),
             PLAY_DATA: (entry(a=1, c=2), entry(a=1, c=3))}
    for name, changed, want in (
            ("one game's page", ["games/a/index.html"], ["a"]),
            ("one game's own other file", ["games/b/start.webp"], ["b"]),
            ("one game's verifier", ["scripts/verify-c.py"], ["c"]),
            ("one bank", ["schools/assets/bank-a.js"], ["a"]),
            ("one shared asset: every game that loads it", ["schools/assets/shared.js"], ["a", "b"]),
            ("an asset every game loads", ["schools/assets/all.js"], ["a", "b", "c"]),
            ("a roster row", [ROSTER_MD], ["b"]),
            ("one entry of the large-screen data", [PLAY_DATA], ["c"]),
            ("docs only", ["docs/todo.md", "updates/index.html"], []),
            ("a game and a doc", ["docs/todo.md", "games/a/index.html"], ["a"]),
            ("a play check's own code", ["scripts/check-site.py"], None),
            ("CI itself", [".github/workflows/check-site.yml"], None),
            ("the pinned fonts every page is served", ["scripts/fonts/katex.css"], None),
            ("a file in no known area", ["mystery/x.js"], None)):
        got = play_games(changed, lambda p: texts[p], index)[0]
        check("play checks: " + name, got == want, "every game" if got is None else ",".join(got) or "none")
    for name, path, pair in (("the large-screen data unreadable", PLAY_DATA, (None, entry(a=1))),
                             ("the large-screen data changed outside its entries", PLAY_DATA,
                              (entry(a=1), json.dumps({"about": "x", "pages": {}, "new": 1}))),
                             ("the roster unreadable", ROSTER_MD, (None, roster))):
        got = play_games([path], lambda p: pair, index)[0]
        check("play checks: %s plays every game" % name, got is None, str(got))
    got = plant_scripts(["games/a/index.html", "docs/todo.md"])
    check("plants: a game or doc change runs no script's plants", got == [], str(got[:3]))
    got = plant_scripts(["scripts/verify-angle-ace.py"])
    check("plants: a changed verifier runs its own", "verify-angle-ace.py" in got, str(got[:4]))
    got = plant_scripts(["scripts/plant_common.py"])
    check("plants: a changed module runs every script that imports it", "verify-angle-ace.py" in got and len(got) > 50, str(len(got)))
    got = narrow(["docs/x.md", PLAY_DATA], lambda p: texts[p])
    check("selection reads a per-game data change as those games' pages", got == ["docs/x.md", "games/c/index.html"], str(got))
    real_rows = {ROSTER_MD: ("| 1 | N | `angle-ace` | a |", "| 1 | N | `angle-ace` | b |")}
    got = narrow([ROSTER_MD], lambda p: real_rows[p])
    check("selection reads a roster row change as that game's page", got == ["games/angle-ace/index.html"], str(got))
    fake = {"scripts/verify-a.py": {"selective": True, "deps": {ROSTER_MD}},
            "scripts/verify-b.py": {"selective": True, "deps": {ROSTER_MD}},
            "scripts/check-x.py": {"selective": True, "deps": {ROSTER_MD}},
            "scripts/check-y.py": {"selective": True, "deps": set()}}
    got = sorted(add_roster_readers([ROSTER_MD], ["games/a/index.html"], fake, {}, slugs={"a", "b"}))
    check("a roster change keeps the checks that read it whole, not other games' verifiers", got == ["scripts/check-x.py"], str(got))
    got = add_roster_readers([ROSTER_MD], [ROSTER_MD], fake, {}, slugs={"a"})
    check("a roster change that could not be narrowed adds nothing itself", got == {}, str(got))
    got = narrow([PLAY_DATA], lambda p: (None, None))
    check("an unreadable data change is selected as itself", got == [PLAY_DATA], str(got))


def select(changed, dmap=None):
    """(run_all, reasons, {script: [why]}) for a list of changed paths."""
    dmap = dependency_map() if dmap is None else dmap
    picked, reasons = {}, []
    for s, info in dmap.items():
        if info["selective"] and info["always"]:
            picked.setdefault(s, []).append("always runs: " + info["always"])
    for path in changed:
        path = path.replace("\\", "/").strip()
        if not path:
            continue
        kind = classify(path)
        if kind == "all":
            reasons.append("%s changes CI itself: everything runs" % path)
            return True, reasons, {}
        hit = [s for s, info in dmap.items() if info["selective"] and (in_deps(path, info["deps"])
                                                                        or (info.get("any_page") and is_any_page(path)))]
        for s in hit:
            picked.setdefault(s, []).append(path)
        if not hit and kind == "unknown":
            reasons.append("%s is in no known area: everything runs" % path)
            return True, reasons, {}
    return False, reasons, picked


def head_parents():
    """HEAD's parents, first parent first."""
    out = subprocess.run(["git", "rev-list", "--parents", "-n", "1", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                         check=True)
    return out.stdout.split()[1:]


def diff_base(base, env=None, parents=None):
    """(commit, how): where a pull request's own changes start (PLAN-MAP-ONCE, 3 Dec 2026). On a pull_request run HEAD is
    GitHub's trial merge of the PR into main as main stood when the run began, and its first parent is that main; the
    event's base sha can be older (main moved after the PR's last push: a timings commit, measured in 3 of 29 Plan runs
    on 1-2 Dec 2026), so diffing from it counts main's own commits as the PR's (scripts/ci-*.json: everything selected,
    and the worst-case test's extra map). Off a pull_request run, or if HEAD is not a merge: `base`, as given; `how`
    says which, or is None off a pull_request run."""
    env = os.environ if env is None else env
    if env.get("GITHUB_EVENT_NAME") != "pull_request":
        return base, None
    ps = head_parents() if parents is None else list(parents)
    if len(ps) == 2:
        return ps[0], "diff from HEAD^1 %s (main as merged into this pull request), not the event's base %s" % (
            ps[0][:10], (base or "")[:10])
    return base, "HEAD has %d parent(s), not a pull request's trial merge: falling back to the event's base %s" % (
        len(ps), (base or "")[:10])


def changed_since(base, env=None, parents=None):
    """The files changed since `base`; on a pull_request run, the pull request's own files (diff_base())."""
    base, how = diff_base(base, env, parents)
    if how:
        print(how, file=sys.stderr)
    out = subprocess.run(["git", "diff", "--name-only", base, "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True)
    return [l for l in out.stdout.splitlines() if l.strip()]


ZERO_SHA = "0" * 40


def _git_ok(*args):
    return subprocess.run(["git"] + list(args), cwd=ROOT, capture_output=True, text=True).returncode == 0


def push_base(before=None, parents=None, ancestor=None):
    """(base commit, how) for a push to main, or (None, why): None means the push selects EVERYTHING (CI-SPEED, 15 Dec 2026).
    A squash merge has one parent and its diff from it is the pull request's own change, so that is the base. A HEAD with
    more than one parent (a merge commit), or whose parents cannot be read, runs everything. `before` is the push event's
    own "before" commit: when it is an ancestor of HEAD and not the parent, the push carried several commits and the diff
    starts there, so no commit of the push goes unchecked; a `before` that is not an ancestor (a forced push) or cannot
    be read runs everything; none, or all zeros (a new branch), uses the parent. `parents` and `ancestor(before)` are
    injectable for the self-test."""
    try:
        ps = head_parents() if parents is None else list(parents)
    except (subprocess.CalledProcessError, OSError, IndexError):
        return None, "HEAD's parents could not be read: everything runs"
    if len(ps) != 1:
        return None, "HEAD has %d parent(s), not one squash commit: everything runs" % len(ps)
    before = (before or "").strip().lower()
    if not before or before == ZERO_SHA or before == ps[0].lower():
        return ps[0], "diff from HEAD^1 %s (this push's merge)" % ps[0][:10]
    ok = ancestor(before) if ancestor else _git_ok("merge-base", "--is-ancestor", before, "HEAD")
    if not ok:
        return None, "the push's before commit %s is not an ancestor of HEAD (or cannot be read): everything runs" % before[:10]
    return before, "diff from the push's before commit %s (the push carried more than one commit)" % before[:10]


def push_proofs(check, dm):
    """CI-SPEED (15 Dec 2026): what a push to main selects. The squash merge's own diff; everything on a merge commit, an
    unreadable parent, a forced push or a CI change; a docs-only push only the docs verifiers."""
    m, h, b = "a" * 40, "b" * 40, "c" * 40
    check("push: one parent, no before: diff from the parent", push_base(None, [m]) == (m, "diff from HEAD^1 %s (this push's merge)" % m[:10]),
          str(push_base(None, [m])))
    check("push: before equal to the parent: diff from the parent", push_base(m, [m])[0] == m, "")
    check("push: all-zero before (a new branch): diff from the parent", push_base(ZERO_SHA, [m])[0] == m, "")
    got, how = push_base(b, [m], ancestor=lambda x: True)
    check("push: several commits (before is an ancestor): diff from before", got == b and "more than one commit" in how, how)
    got, how = push_base(b, [m], ancestor=lambda x: False)
    check("push: before not an ancestor (forced push): everything", got is None and "everything runs" in how, how)
    got, how = push_base(None, [m, h])
    check("push: a merge commit (two parents): everything", got is None and "2 parent" in how, how)
    got, how = push_base(None, [])
    check("push: no parent (a root commit): everything", got is None and "0 parent" in how, how)

    def boom():
        raise subprocess.CalledProcessError(128, "git")
    real = globals()["head_parents"]
    globals()["head_parents"] = boom
    try:
        got, how = push_base(None)
    finally:
        globals()["head_parents"] = real
    check("push: HEAD's parents unreadable: everything", got is None and "could not be read" in how, how)
    # the selection a docs-only push makes: no game's verifier; a CI change, everything
    run_all, _, picked = select(["docs/queue/next.md", "docs/handover/cloud.md"], dm)
    games = [s for s in picked if os.path.basename(s).startswith("verify-") and dm[s]["games"] and not dm[s]["always"]]
    check("push: docs-only files select no per-game verifier", not run_all and not games,
          "%d selected, %d per-game" % (len(picked), len(games)))
    run_all, _, _ = select([".github/workflows/check-site.yml"], dm)
    check("push: a change under .github/ selects everything", run_all, "")
    run_all, _, _ = select(["scripts/ci-groups.py"], dm)
    check("push: a change to scripts/ci-* selects everything", run_all, "")


# ---------------------------------------------------------------- the selection proofs
ALWAYS_BUDGET = 12          # selective verifiers that may run on every change; past it, selection has stopped working


def selftest(dmap=None):
    """The selection proofs, on `dmap` when given (main() builds the map once for the proofs and the selection,
    PLAN-MAP-ONCE, 3 Dec 2026), else on a map built here."""
    dmap = dependency_map() if dmap is None else dmap
    sel = {s: i for s, i in dmap.items() if i["selective"]}
    fails = []

    def check(name, ok, detail):
        print("  %s  %-62s %s" % ("PASS" if ok else "FAIL", name, detail))
        if not ok:
            fails.append(name)

    # PLAN-SPEED: the per-file cache gives what a cold read gives (bank_common.py is the module about 200 verifiers import).
    for probe in ("scripts/bank_common.py", "scripts/verify-split-it.py"):
        warm = script_deps(probe)
        _FACTS.clear()
        cold = script_deps(probe)
        check("cache: script_deps(%s) is the same cold and warm" % probe, warm[0] == cold[0] and sorted(map(str, warm[1])) == sorted(map(str, cold[1])), "")
    warm = page_deps("games/split-it/index.html")
    _FACTS.clear()
    check("cache: page_deps(games/split-it/index.html) is the same cold and warm", warm == page_deps("games/split-it/index.html"), "")

    always = {s for s, i in sel.items() if i["always"]}
    anyp = {s for s, i in sel.items() if i.get("any_page")}       # selected by every page or shared-asset change
    # Assertions that do not lean on the always-set (each (a)-(b) check below is "expected | always", so it
    # passed while the always-set swallowed the suite).
    for line, want in (("x.src = 'a.js';", False), ("x.src = path;", True), ("x.src = 'games/' + slug + '.js';", True),
                       ("var K = 'k1';\nx.src = 'https://e.example/t.js?id=' + K;", False),
                       ("x.src = 'https://e.example/t.js?id=' + k;", True)):
        check("src hazard: %s" % line.replace("\n", " "), src_hazard(line) == want, "want %s" % want)
    _, hz = page_deps("schools/assets/analytics.js")
    check("schools/assets/analytics.js has no hazard", not hz, "; ".join(hz))
    check("always-run verifiers at most ALWAYS_BUDGET (%d)" % ALWAYS_BUDGET, len(always) <= ALWAYS_BUDGET,
          "%d: %s" % (len(always), ", ".join(sorted(os.path.basename(s) for s in always))))
    # (a) one game's page runs the verifiers that name that game, or read every game (a games/ directory dependency:
    # check-levels, test-level...), and no other. The second kind was hidden while the always-set held nearly all.
    every_game = {t for t, j in sel.items() if "games/" in j["deps"]}
    for g in sorted({g for i in sel.values() for g in i["games"]}):
        _, _, picked = select(["games/%s/index.html" % g], dmap)
        want = {t for t, j in sel.items() if g in j["games"]} | every_game | always | anyp
        check("(a) games/%s/index.html" % g, set(picked) == want and bool(picked),
              "-> " + ", ".join(sorted(os.path.basename(p) for p in picked)))
    # (b) a shared asset fans out to every verifier whose pages load it, and to none that don't.
    for asset in ("schools/assets/answer.js", "schools/assets/theme.css", "schools/assets/calculator.js",
                  "schools/assets/keypad.js", "schools/assets/teacher-invite.js"):
        _, _, picked = select([asset], dmap)
        want = {s for s, i in sel.items() if asset in i["deps"]} | always | anyp
        loaders = {s for s, i in sel.items() for g in i["games"]
                   if re.search(re.escape(os.path.basename(asset)), open(os.path.join(ROOT, "games", g, "index.html"), encoding="utf-8").read())}
        check("(b) %s" % asset, set(picked) == want and loaders <= set(picked),
              "-> %d verifiers: %s" % (len(picked), ", ".join(sorted(os.path.basename(p) for p in picked))))
    # (c) CI itself, and a path in no known area, run everything.
    for p in (".github/workflows/check-site.yml", "scripts/ci-deps.py", "requirements-ci.txt", "newdir/x.txt", "package.json"):
        run_all, why, _ = select([p], dmap)
        check("(c) %s runs everything" % p, run_all, why[0] if why else "")
    # A doc-only change runs no verifier beyond any that always run and those that declare those very docs in their own
    # "# ci-deps:" header (check-context-size.py measures CLAUDE.md and todo.md: CI-DEPS-ANY-PAGE); never an any-page one.
    docs = ["docs/todo.md", "CLAUDE.md"]
    _, _, picked = select(docs, dmap)
    readers = {s for s, i in sel.items() if any(in_deps(d, i["deps"]) for d in docs)}
    check("docs-only change runs only verifiers that read those docs", set(picked) == always | readers
          and not (set(picked) - always) & anyp,
          "-> %d: %s" % (len(picked), ", ".join(sorted(os.path.basename(p) for p in set(picked) - always))))
    check_header_kinds(check, dmap, sel, always, anyp)
    # A picture in docs/art/ that no page loads selects only the verifiers that read docs/art/ themselves: never one
    # through a site-wide check it loads (check-publish-scope.py names docs/art/ as published; #792).
    loaded = "".join(open(os.path.join(dp, f), encoding="utf-8", errors="replace").read()
                     for top in ("games", "escape-rooms", "schools", "parents") for dp, _, fs in os.walk(os.path.join(ROOT, top))
                     for f in fs if f.endswith((".html", ".js", ".css")))
    art = [f for f in sorted(os.listdir(os.path.join(ROOT, "docs", "art"))) if f not in loaded][:1]
    _, _, picked = select(["docs/art/" + f for f in art], dmap)
    want = always | {t for t, i in sel.items() if "docs/art/" in i["deps"]}
    check("docs/art/%s selects only verifiers that read docs/art/" % (art[0] if art else "?"), bool(art) and set(picked) == want,
          "-> extra: %s" % ", ".join(sorted(os.path.basename(p) for p in set(picked) - want)))
    # A site-wide check a verifier loads is still a dependency, its file and the files it loads (#792), and the
    # verifier's own game still selects it.
    cc = "scripts/verify-correlation-or-coincidence.py"
    for p in ("scripts/check-content-safety.py", "scripts/check-publish-scope.py",
              "games/correlation-or-coincidence/index.html"):
        _, _, picked = select([p], dmap)
        check("%s selects %s" % (p, os.path.basename(cc)), cc in sel and cc in picked, "")
    # A verifier that loads CI's own modules inherits none of their literals (LINE-LIMIT-SCOPE, 21 Oct 2026): ci-groups.py
    # loads ci-deps.py, whose self-test names docs/todo.md, and following it made that file a dependency of every verifier
    # that reads ci-groups.py (verify-equation-builder.py, verify-just-pythag-it-bruv.py).
    loaders = {t for t in sel if "ci-groups.py" in open(os.path.join(ROOT, t), encoding="utf-8").read()}
    check("verifiers that load ci-groups.py: at least one (the next check is not vacuous)", bool(loaders),
          ", ".join(sorted(os.path.basename(t) for t in loaders)))
    leaked = {os.path.basename(t): sorted(d for d in sel[t]["deps"] if d in ("scripts/ci-deps.py", "docs/todo.md"))
              for t in loaders}
    check("none inherits ci-deps.py or its fixture docs/todo.md", not any(leaked.values()),
          "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in sorted(leaked.items()) if v))
    # A verifier that reads its own contract (its literal is the contracts folder, its "# ci-deps:" names that one file)
    # is selected by its contract and not by another's: the folders are WIDE, so the literal is never a dependency
    # (VERIFIER-SPLIT, 25 Nov 2026: every close-out ran all four such verifiers).
    check("the literal 'docs/history/contracts' names no dependency (WIDE)",
          not literal_paths([("docs/history/contracts", False, OWN), ("docs/handover/contracts", False, OWN)]), "")
    vm, own, other = ("scripts/verify-maffscards.py", "docs/history/contracts/2026-11-20-maffscards-game.md",
                      "docs/history/contracts/2026-11-25-like-terms-plus.md")
    check("%s is selected by its own contract" % os.path.basename(vm), vm in select([own], dmap)[2], own)
    check("%s is not selected by another contract" % os.path.basename(vm), vm not in select([other], dmap)[2], other)
    # Every selective verifier is reachable: some path selects it (or it always runs).
    for s, i in sorted(sel.items()):
        _, _, picked = select([s], dmap)
        check("its own script selects %s" % os.path.basename(s), s in picked, "")
    # is_shared (PHONE-FIT-FULL-WORKFLOW, 7 Nov 2026): the workflow file, a shared asset and the checker are shared;
    # one game's own page, a handover doc and /updates/ are not, nor the checker's output or the claim list (Amendment 1).
    for p, want in ((".github/workflows/phone-fit-full.yml", True), ("schools/assets/theme.css", True),
                    (PHONE_FIT_CHECKER, True), (CONTRAST_CHECKER, True), ("scripts/contrast_common.py", True),
                    ("scripts/contrast-state.json", True), ("games/split-it/index.html", False),
                    ("docs/handover/cloud.md", False), ("updates/index.html", False),
                    ("docs/phone-fit-report.md", False), ("scripts/answer-lock-state.json", False)):
        check("is_shared(%s) is %s" % (p, want), is_shared(p) == want, "")
    # Every folder git tracks is classified (PHONE-FIT-CHANGED-GAMES): a new one in neither KNOWN_TOP nor ALL_PREFIXES
    # fails here by name, before it can make every change under it select everything. Planted: an unlisted folder.
    loose = unclassified_tops()
    check("every tracked top-level folder is in KNOWN_TOP or ALL_PREFIXES", not loose, ", ".join(loose))
    planted = unclassified_tops(["games/split-it/index.html", "newfolder/x.html", ".github/workflows/x.yml", "README.md"])
    check("plant: a new tracked top-level folder in neither is caught", planted == ["newfolder"], ", ".join(planted))
    # measured_pages: a game's own files give that game; docs, /class/ and shared assets give none (a shared path is
    # is_shared's question); a /class/ change is not shared either, so it measures nothing.
    pf = phone_fit_games()
    check("phone-fit measures split-it and not the-perfect-prank (roster only)", "split-it" in pf
          and "the-perfect-prank" not in pf, "%d games" % len(pf))
    for paths, want in ((["games/split-it/index.html"], ["split-it"]),
                        (["games/split-it/art/x.svg", "games/new-shapes/index.html", "games/split-it/index.html"],
                         ["new-shapes", "split-it"]),
                        (["docs/todo.md", "docs/handover/cloud.md"], []), (["class/index.html"], []),
                        (["schools/assets/theme.css"], []), (["games/the-perfect-prank/index.html"], []),
                        (["games/index.html"], [])):
        got = measured_pages(paths)
        check("measured_pages(%s) is %s" % (", ".join(paths), want or "none"), got == want, ", ".join(got))
    check("class/index.html is not shared", not is_shared("class/index.html"), "")
    state_proofs(check)
    literals_proofs(check)
    map_once_proofs(check, dmap)
    diff_base_proofs(check)
    push_proofs(check, dmap)
    check("schools/assets/theme.css is shared (measured_pages leaves it to is_shared)", is_shared("schools/assets/theme.css"), "")
    play_proofs(check)
    print("selftest: %s" % ("FAILED: " + ", ".join(fails) if fails else "PASS"))
    return 1 if fails else 0


_MAP_ONCE_NESTED = False      # set while map_once_proofs() runs main(), so the nested self-test does not run it again


def builds_in_main(dmap, argv, test=None):
    """(rc, builds, output) for main(argv) with dependency_map() counted (it returns `dmap`, so nothing is rebuilt)
    and, when given, `test` standing in for selftest(); output is what --github-output received."""
    import contextlib, io, tempfile
    global dependency_map, selftest, _MAP_ONCE_NESTED
    real_map, real_test, calls = dependency_map, selftest, []

    def counted():
        calls.append(1)
        return dmap
    fd, out = tempfile.mkstemp(suffix=".out")
    os.close(fd)
    dependency_map, _MAP_ONCE_NESTED = counted, True
    if test is not None:
        selftest = test
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = main(list(argv) + ["--github-output", out])
        with open(out, encoding="utf-8") as f:
            text = f.read()
    finally:
        dependency_map, selftest, _MAP_ONCE_NESTED = real_map, real_test, False
        os.remove(out)
    return rc, len(calls), text


def map_once_proofs(check, dmap):
    """PLAN-MAP-ONCE (3 Dec 2026): CI's Plan job runs the self-test and the selection in one call, on one map."""
    if _MAP_ONCE_NESTED:
        return
    real_test = selftest
    for argv in (["--selftest", "--changed-from", "HEAD"], ["--selftest", "--all"]):
        rc, n, text = builds_in_main(dmap, argv)
        check("main(%s) builds the map once" % " ".join(argv), rc == 0 and n == 1 and "selected=" in text,
              "exit %s, %d build(s)" % (rc, n))
    # Planted: a self-test that ignores the map it is given (the map built twice, as Plan did before 3 Dec 2026).
    rc, n, _ = builds_in_main(dmap, ["--selftest", "--changed-from", "HEAD"], lambda d=None: real_test(None))
    check("plant: a self-test that rebuilds the map is caught", n == 2, "%d build(s)" % n)
    # A failed self-test exits non-zero before any selection is written.
    rc, n, text = builds_in_main(dmap, ["--selftest", "--changed-from", "HEAD"], lambda d=None: 1)
    check("a failed self-test writes no selection", rc == 1 and text == "", "exit %s, output %r" % (rc, text[:40]))


def diff_base_proofs(check):
    """PLAN-MAP-ONCE (3 Dec 2026): a pull request's diff starts at its trial merge's first parent."""
    pr, b, m, h = {"GITHUB_EVENT_NAME": "pull_request"}, "b" * 40, "m" * 40, "h" * 40
    got, how = diff_base(b, pr, [m, h])
    check("a pull request's trial merge diffs from its first parent", got == m and "HEAD^1" in how, how)
    got, how = diff_base(b, pr, [h])
    check("HEAD with one parent falls back to the event's base, and says so", got == b and "falling back" in how, how)
    got, how = diff_base(b, {"GITHUB_EVENT_NAME": "push"}, [m, h])
    check("off a pull request the base is used as given", got == b and how is None, str(how))
    got, how = diff_base("origin/main", {}, [m, h])
    check("locally (no event) the base is used as given", got == "origin/main" and how is None, str(how))
    # Planted: the event's base used on a trial merge (the diff before 3 Dec 2026), caught by the first unit's test.
    planted = lambda base, env=None, parents=None: (base, "diff from the event's base")
    got, how = planted(b, pr, [m, h])
    check("plant: the event's base used on a trial merge is caught", not (got == m and "HEAD^1" in how), how)


def literals_proofs(check, no_literals=declares_no_literals):
    """PINNED-LIVE-DATA (27 Nov 2026): "# ci-deps-literals: none". serve-stubbed.py (loaded by the phone-fit checker through
    bank_common.py) gives its file but never its table's paths; a module without the line keeps its literals. The
    plants pass another reader of the line as no_literals."""
    stub = "scripts/serve-stubbed.py"
    stub_text = open(os.path.join(ROOT, stub), encoding="utf-8").read()
    check("serve-stubbed.py declares # ci-deps-literals: none", declares_no_literals(stub_text), "")
    check("the line is not read as a # ci-deps: header", not ci_groups().DEPS.search("# ci-deps-literals: none\n"), "")
    check("the line counts only in the header", not declares_no_literals("import os\n# ci-deps-literals: none\n"), "")
    paths, lits = script_deps(PHONE_FIT_CHECKER, no_literals=no_literals)
    named = literal_paths(lits)
    check("serve-stubbed.py stays a dependency of the phone-fit checker", stub in paths, "")
    table = ("games/maffscards/daily.json", "schools/assets/ugh-stats.json", "docs/audits/REGISTER.md",
             "docs/handover/home.md", "docs/handover/cloud.md", "docs/history/handover-home-archive.md",
             "docs/history/handover-cloud-archive.md")
    leaked = [t for t in table if t in named]
    check("no path in serve-stubbed.py's table is a phone-fit checker input", not leaked, ", ".join(leaked))
    _, blits = script_deps("scripts/bank_common.py", no_literals=no_literals)
    kept = literal_paths(blits)
    check("bank_common.py, which does not declare it, keeps its literals", bool(kept), "%d paths" % len(kept))
    if no_literals is declares_no_literals:
        # is_shared on the table's paths is what it is on main (b8ab511): shared ones for their own reasons, the rest not.
        for p, want in (("games/maffscards/daily.json", False), ("schools/assets/ugh-stats.json", False),
                        ("docs/audits/REGISTER.md", False), ("docs/handover/home.md", False),
                        ("docs/history/handover-home-archive.md", False), ("docs/history/handover-cloud-archive.md", False),
                        ("schools/assets/answer-counts.json", True), ("scripts/ci-timings.json", True),
                        ("scripts/ci-pack.json", True), ("scripts/ci-timings-regions.json", True),
                        ("scripts/ci-warn-list.json", True), (stub, True)):
            check("is_shared(%s) is %s" % (p, want), is_shared(p) == want, "")
        for label, reader in (("the declaration ignored", lambda text: False),
                              ("the declaration honoured on a module that does not carry it", lambda text: True)):
            missed = []
            literals_proofs(lambda name, ok, detail: missed.append(name) if not ok else None, reader)
            check("plant: %s is caught" % label, bool(missed), "; ".join(missed))


def state_proofs(check):
    """PHONE-FIT-STATE-SELECTIVE (22 Nov 2026): state_games() on #877's real change and on planted ones."""
    def show(rev):
        r = subprocess.run(["git", "show", "%s:%s" % (rev, STATE_FILE)], cwd=ROOT, capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None
    real = (show("2107eef"), show("c6d51b4"))
    check("#877's state-file change (2107eef -> c6d51b4) gives given-that", state_games(*real) == ["given-that"],
          str(state_games(*real)))
    check("#877's state-file change is not shared", real[0] is not None and not is_shared(STATE_FILE, real), "")
    pr877 = ["docs/handover/cloud.md", "games/given-that/index.html", "scripts/answer-lock-state.json", STATE_FILE,
             "scripts/verify-given-that.py", "updates/index.html"]
    check("measured_pages(#877's paths, its state) is given-that", measured_pages(pr877, state=real) == ["given-that"],
          ", ".join(measured_pages(pr877, state=real)))
    check("measured_pages(the state file alone, #877's state) is given-that",
          measured_pages([STATE_FILE], state=real) == ["given-that"], "")
    base_text = open(os.path.join(ROOT, STATE_FILE), encoding="utf-8").read()
    base = json.loads(base_text)
    kf = base["known-failures"]
    g1, g2 = sorted(kf["normal"])[:2]

    def planted(edit):
        head = json.loads(base_text)
        edit(head)
        return base_text, json.dumps(head, indent=2)
    two = planted(lambda h: (h["known-failures"]["normal"].pop(g1), h["known-failures"]["laptop"].update({g2: ["1280x720 next"]})))
    added = planted(lambda h: h["sideways"]["aa"].update({g1: ["320x568"]}))
    note = planted(lambda h: h.update({"note": h["note"] + " (edited)"}))
    mode = planted(lambda h: h["known-failures"].update({"tablet": {}}))
    lst = planted(lambda h: h.update({"new-list": {"normal": {}}}))
    exempt = planted(lambda h: h["scroll-exempt"]["games"].pop(sorted(h["scroll-exempt"]["games"])[0]))
    shape = planted(lambda h: h["unmeasurable"].update({"normal": ["glorious-gantt"]}))
    off = planted(lambda h: h["known-failures"]["normal"].update({"not-a-roster-game": ["320x568"]}))
    for name, state, want in (("two games' entries (one removed, one changed)", two, sorted([g1, g2])),
                              ("an entry added", added, [g1]), ("no change", (base_text, base_text), []),
                              ("formatting only", (base_text, json.dumps(base)), []),
                              ("the note", note, None), ("a new mode key", mode, None), ("a new list", lst, None),
                              ("a scroll-exempt entry (every mode, not per-mode)", exempt, None),
                              ("a mode that is not a {slug: entry} object", shape, None),
                              ("unparseable JSON", (base_text, base_text[:-20]), None),
                              ("no base (the file is new)", (None, base_text), None),
                              ("no head (the file is deleted)", (base_text, None), None)):
        got = state_games(*state)
        check("state_games: %s gives %s" % (name, "None (shared)" if want is None else want or "none"), got == want,
              str(got))
        check("is_shared(state file): %s is %s" % (name, want is None), is_shared(STATE_FILE, state) == (want is None), "")
    check("is_shared(state file) with no base and head given is True (it cannot tell)", is_shared(STATE_FILE), "")
    check("measured_pages(state file, two games) gives both", measured_pages([STATE_FILE], state=two) == sorted([g1, g2]), "")
    # A slug off the phone-fit roster is reported and makes the change shared (a full run reports its entry stale);
    # it is never dropped to measure nothing (STOP IF).
    check("state_games: a slug off the roster is listed", state_games(*off) == ["not-a-roster-game"], str(state_games(*off)))
    check("is_shared(state file): a slug off the roster is shared", is_shared(STATE_FILE, off), "")
    check("state_report names the slug off the roster", "NOT on the phone-fit roster: not-a-roster-game" in state_report(off),
          state_report(off))
    check("state_report on #877 names given-that", state_report(real) == "%s: entries changed for given-that" % STATE_FILE,
          state_report(real))


def check_header_kinds(check, dmap, sel, always, anyp):
    """CI-DEPS-ANY-PAGE (21 Nov 2026): planted verifiers through always_reason() and select(), then the real ones."""
    def plant(name, declared, any_page=False, games=(), pages=()):
        s = "scripts/plant-%s.py" % name
        deps = {s} | (set(declared) - {ANY_PAGE})
        return s, {"deps": deps, "games": set(games), "selective": True, "label": name, "any_page": any_page,
                   "always": always_reason([], set(games), set(pages), False, set(declared))}
    hdr, hdr_i = plant("header", {"data/plant-input.json", "docs/plant-batch*.txt"})
    anyv, any_i = plant("any-page", {ANY_PAGE}, any_page=True)
    bare, bare_i = plant("bare", set())
    lone = {hdr: hdr_i, anyv: any_i, bare: bare_i}
    check("plant: a header-only verifier is selective", hdr_i["always"] is None, str(hdr_i["always"]))
    check("plant: a page-less verifier with no header always runs", bool(bare_i["always"]), str(bare_i["always"]))
    check("plant: a hazard still forces always, header or not",
          bool(always_reason(["x.html: fetch(p) loads a computed path"], set(), set(), False, {"data/x.json"})), "")
    cases = ((hdr, "data/plant-input.json", True), (hdr, "docs/plant-batch12.txt", True), (hdr, "docs/todo.md", False),
             (hdr, "games/split-it/index.html", False),
             (anyv, "games/split-it/index.html", True), (anyv, "schools/assets/theme.css", True),
             (anyv, "parents/guide.css", True), (anyv, "data/roster-levels.json", True), (anyv, "about/index.html", True),
             (anyv, "docs/todo.md", False), (anyv, "scripts/verify-split-it.py", False), (anyv, "README.md", False),
             (anyv, "docs/art/x.png", False), (bare, "docs/todo.md", True))
    for s, path, want in cases:
        _, _, picked = select([path], lone)
        check("plant: %s %s by %s" % (os.path.basename(s), "selected" if want else "not selected", path),
              (s in picked) == want, "")
    # The real headers: the any-page scanner, a glob that covers batches added after its header was written, a header
    # the derivation could not see.
    dl, lb, cx = "scripts/check-download-labels.py", "scripts/check-lock-bank.py", "scripts/check-context-size.py"
    for s, path, want in ((dl, "games/split-it/index.html", True), (dl, "schools/assets/answer.js", True),
                          (dl, "docs/handover/cloud.md", False), (dl, "scripts/verify-split-it.py", False),
                          (lb, "docs/lock-bank-batch13.txt", True), (lb, "docs/lock-bank-batch99.txt", True),
                          (lb, "docs/todo.md", False), (cx, "docs/handover/home.md", True), (cx, "games/split-it/index.html", False)):
        _, _, picked = select([path], dmap)
        check("%s %s by %s" % (os.path.basename(s), "selected" if want else "not selected", path),
              s in sel and (s in picked) == want, "")
    check("check-download-labels.py is any-page, not always", dl in anyp and dl not in always, "")
    # PER-PAGE-DEPS: the token is read, selects nothing, adds no input, and an undeclared check is not per-page
    pp = {s for s, i in sel.items() if i.get("per_page")}
    ct, lv = "scripts/check-theme.py", "scripts/check-levels.py"
    check("per-page: check-theme.py declares it, check-levels.py (compares pages) does not", ct in dmap and dmap[ct]["per_page"]
          and not dmap[lv]["per_page"], "")
    check("per-page: the token is no dependency and no declared input (check-theme.py still always runs)",
          PER_PAGE not in dmap[ct]["deps"] and (dmap[ct]["always"] or ct in always or not dmap[ct]["selective"]), "")
    check("per-page: a script that declares nothing is per_page False", all(i.get("per_page") is False
          for s, i in dmap.items() if s not in pp and s in dmap and PER_PAGE not in declared_deps().get(s, ())), "")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--files", nargs="*")
    ap.add_argument("--changed-from")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--push", nargs="?", const="", metavar="BEFORE",
                    help="a push to main (CI-SPEED): select from the push's own change; BEFORE is the event's before commit")
    ap.add_argument("--explain", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--github-output", help="write run_all and selected (JSON list of scripts) here")
    a = ap.parse_args(argv)
    # One map for the self-test and the selection (PLAN-MAP-ONCE, 3 Dec 2026): the Plan job runs both in this one call.
    dmap = dependency_map()
    if a.selftest:
        rc = selftest(dmap)
        if rc or not (a.all or a.explain or a.files is not None or a.changed_from or a.push is not None):
            return rc
    if a.explain:
        for s, i in dmap.items():
            if not i["selective"]:
                continue
            print("%s%s%s" % (s, "   [ALWAYS: %s]" % i["always"] if i["always"] else "", "   [any-page]" if i.get("any_page") else ""))
            print("   games: %s" % (", ".join(sorted(i["games"])) or "-"))
            print("   deps:  %s" % ", ".join(sorted(d for d in i["deps"] if d != s)))
        return 0
    games, games_why = None, "full run"
    plants = None                           # every script's plants (the changed files could not be read)
    if a.all:
        run_all, reasons, picked = True, ["full run requested"], {}
        plants = []                         # the nightly and a manual run: no plant has a change to prove
    elif a.push is not None:
        base, how = push_base(a.push)
        if base is None:
            run_all, reasons, picked = True, [how], {}
        else:
            print(how)
            try:
                out = subprocess.run(["git", "diff", "--name-only", base, "HEAD"], cwd=ROOT, capture_output=True, text=True,
                                     check=True)
                changed = [l for l in out.stdout.splitlines() if l.strip()]
            except (subprocess.CalledProcessError, OSError):
                changed = None
            if changed is None:
                run_all, reasons, picked = True, ["the push's changed files could not be listed: everything runs"], {}
            else:
                print("changed: %d file(s)" % len(changed))
                for c in changed[:40]:
                    print("  " + c)
                texts = file_texts(base)
                narrowed = narrow(changed, texts)
                run_all, reasons, picked = select(narrowed, dmap)
                picked = add_roster_readers(changed, narrowed, dmap, picked)
                games, games_why = play_games(changed, texts)
                plants = plant_scripts(changed)
    else:
        changed = a.files if a.files is not None else changed_since(a.changed_from or "origin/main")
        print("changed: %d file(s)" % len(changed))
        for c in changed[:40]:
            print("  " + c)
        texts = file_texts(diff_base(a.changed_from or "origin/main")[0] if a.files is None else "origin/main")
        narrowed = narrow(changed, texts)
        run_all, reasons, picked = select(narrowed, dmap)
        picked = add_roster_readers(changed, narrowed, dmap, picked)
        games, games_why = play_games(changed, texts)
        plants = plant_scripts(changed)
    if run_all:
        games, games_why = None, "everything runs"
    # a game the play checks must play selects them, whatever their own "# ci-deps:" line says
    if games:
        for script in PLAY_CHECKS:
            if script in dmap and dmap[script]["selective"]:
                picked.setdefault(script, []).append("plays " + ", ".join(games[:3]))
    selected = sorted(s for s, i in dmap.items() if i["selective"]) if run_all else sorted(picked)
    for r in reasons:
        print(r)
    played = "all" if games is None else ",".join(games) or "none"
    print("games the play checks play: %s (%s)" % (played if games is None else len(games), games_why))
    planted = "all" if plants is None else ",".join(plants) or "none"
    print("scripts whose plants run: %s" % (planted if plants is None else len(plants)))
    print("verifiers selected: %s" % ("ALL (%d)" % len(selected) if run_all else len(selected)))
    for s in selected:
        print("  %s%s" % (s, "" if run_all else "  <- " + ", ".join(picked[s][:3])))
    if a.github_output:
        with open(a.github_output, "a", encoding="utf-8", newline='') as f:
            f.write("run_all=%s\n" % ("true" if run_all else "false"))
            f.write("selected=%s\n" % json.dumps(selected))
            f.write("games=%s\n" % played)
            f.write("plants=%s\n" % planted)
    return 0


if __name__ == "__main__":
    sys.exit(main())
