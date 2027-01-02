#!/usr/bin/env python3
"""Whole-site checker: does every page actually RUN?

WHY THIS EXISTS
---------------
`check-leaderboard-coverage.js` verifies that code *exists*. It cannot tell you
whether that code *runs*. Two site-wide sweeps (96381d74 and 76514c70, both
2026-03-22) left `chart-interrogator` and `modular-battle` unable to start at
all, and both games passed the coverage check every time it ran for the six
months they were dead. `modular-battle` additionally shipped a rejection-sampling
loop that froze the tab outright on ~25% of questions (1a407fe); expectation-station
had a latent one of the same shape.

So this script adds the missing layer, in two tiers:

  Tier 1 (browser)  Load every page in headless Chromium and fail on anything
                    that proves the page is broken: an uncaught exception, a
                    console.error, a 404 on a local asset, or a main thread that
                    stops answering (an infinite loop). Then press every game's
                    every level button in a fresh page and fail unless the game
                    starts (see "Tier 1, level controls" below).

  Tier 2 (static)   Read every inline <script> and every room.js and flag the
                    rejection-sampling shape that caused the freeze: a loop whose
                    exit depends on a collection growing, whose body draws random
                    values, and which has no counter that advances regardless of
                    the draw. Such a loop terminates only by luck.

THE NETWORK GUARD
-----------------
Mandatory in every mode, including --live. Every request to the Apps Script
endpoint, to Google Analytics/gtag collect, and to Firebase is aborted before it
leaves the machine, over HTTP and WebSocket alike. Checking a page must never
write a row into the production Events sheet or a score into the live
leaderboard. Every blocked request is logged, and the run FAILS if even one
request to a write host completes.

USAGE
-----
    python scripts/check-site.py                 # tiers 1 + 2 against a local stub server
    python scripts/check-site.py --tier 2        # static scan only, no browser
    python scripts/check-site.py --live          # tier 1 against the deployed site
    python scripts/check-site.py --only modular-battle
    python scripts/check-site.py --workers 8

Exit code 0 = no FAILs. Exit code 1 = at least one FAIL. WARNs never fail a run.

Node is not installed on the Windows machine, so this is Python + Playwright.
Install once with:  pip install playwright && python -m playwright install chromium
"""
import argparse
import asyncio
import contextlib
import importlib.util
import io
import json
import os
import random
import re
import sys
import time
from urllib.parse import urlparse, urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402  (roster level table; no esprima needed to import it)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ci_shards  # noqa: E402  (which games a change's tier 3 plays: CHECK-DIET)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWLIST_PATH = os.path.join(ROOT, "scripts", "checker-allowlist.json")
LIVE_ORIGIN = "https://maffsgames.co.uk"

# ---------------------------------------------------------------------------
# Network guard
# ---------------------------------------------------------------------------

# Read-only CDNs the pages legitimately need. Checked BEFORE the block list, so
# www.gstatic.com (the Firebase SDK bundle) loads while the database hosts below
# stay blocked -- we want the real SDK to run and then find the door shut, which
# is a truer test than never loading it.
ALLOW_HOST_SUFFIXES = (
    "cdn.jsdelivr.net",
    "cdnjs.cloudflare.com",
    "fonts.googleapis.com",
    "fonts.gstatic.com",
    "www.gstatic.com",
    "unpkg.com",
)

# Anything that could write. Host suffix match.
BLOCK_HOST_SUFFIXES = (
    "script.google.com",              # the Apps Script endpoint in analytics.js
    "script.googleusercontent.com",
    "google-analytics.com",
    "analytics.google.com",
    "googletagmanager.com",
    "doubleclick.net",
    "firebaseio.com",
    "firebasedatabase.app",
    "firebaseapp.com",
    "firebasestorage.app",
    "firebaseinstallations.googleapis.com",
    "firebaseremoteconfig.googleapis.com",
    "identitytoolkit.googleapis.com",
    "securetoken.googleapis.com",
)

# Collect endpoints that live on otherwise-innocent hosts.
BLOCK_PATH_SUBSTRINGS = ("/ccm/collect", "/g/collect", "/gtag/js", "/gtm.js")

LOCAL_HOSTS = ("127.0.0.1", "localhost")


def host_of(url):
    try:
        return (urlsplit(url).hostname or "").lower()
    except ValueError:
        return ""


def suffix_match(host, suffixes):
    return any(host == s or host.endswith("." + s) for s in suffixes)


def block_reason(url):
    """Return a reason string if this URL must not leave the machine, else None."""
    scheme = urlsplit(url).scheme.lower()
    if scheme in ("data", "blob", "about", "chrome-extension"):
        return None
    host = host_of(url)
    if not host or host in LOCAL_HOSTS:
        return None
    if suffix_match(host, ALLOW_HOST_SUFFIXES):
        return None
    if suffix_match(host, BLOCK_HOST_SUFFIXES):
        return "write host " + host
    path = urlsplit(url).path or ""
    for frag in BLOCK_PATH_SUBSTRINGS:
        if frag in path:
            return "telemetry path " + frag
    return None


# TEST-ASSETS-LOCAL (22 Dec 2026): a browser check does not fetch KaTeX or the Google fonts from the internet. The live
# files used to be let through (the allowed hosts above), so a page's load waited on jsdelivr and Google (FLAKE-CONN-CLOSED:
# four ERR_CONNECTION_CLOSED hits in a month, always on a request to an outside file) and a font that arrived late showed
# or hid a timing fault by chance. The copies are in scripts/fonts/ (bank_common.real_font_response: the bytes the CDNs
# serve), and kept current by test-real-fonts.py and `fetch-fonts.py --compare`. The three routes in this file (tier 1,
# tier 3, open_guarded_page) answer such a request through answer_font_cdn, and count every one that is let through
# to the network anyway: the NETWORK GUARD report fails on any (note_font_cdn_network). A live run (--live) is the one
# use of the real files, and is not counted.
FONT_CDN_HOSTS = ("cdn.jsdelivr.net", "fonts.googleapis.com", "fonts.gstatic.com")
FONT_CDN_STATS = {"pinned": 0, "unpinned": [], "network": []}


async def answer_font_cdn(route, live=False):
    """"pinned" or "unpinned" when `route` is a request for KaTeX's CDN or Google Fonts and it was answered here (from
    its pinned copy; a URL with no copy is aborted and listed, for the caller to report); None for any other request,
    and for every request of a live run."""
    url = route.request.url
    if live or not bc.is_font_cdn(url):
        return None
    got = bc.real_font_response(url)
    if got:
        FONT_CDN_STATS["pinned"] += 1
    else:
        FONT_CDN_STATS["unpinned"].append(url)
    try:
        await (route.fulfill(**got) if got else route.abort())
    except Exception:
        pass
    return "pinned" if got else "unpinned"


def note_font_cdn_network(url, live=False):
    """Call where a route is about to let `url` through to the network: a request for KaTeX's CDN or Google Fonts that
    gets there is counted, and the NETWORK GUARD report fails on it."""
    if not live and suffix_match(host_of(url), FONT_CDN_HOSTS):
        FONT_CDN_STATS["network"].append(url)


async def pass_or_pin(route, live, on_unpinned):
    """The branch of a route handler for a request the guard does not block: a request for KaTeX's CDN or Google Fonts
    is answered from its pinned copy (`on_unpinned(url)` when there is none: aborted, and the caller reports it);
    any other goes on, and one that goes on to KaTeX's CDN or Google Fonts is counted. One function for tier 1, tier
    3 and the self-test (FakeRoute), so what the self-test plants is what the checks run."""
    url = route.request.url
    kind = await answer_font_cdn(route, live)
    if kind:
        if kind == "unpinned":
            on_unpinned(url)
        return
    note_font_cdn_network(url, live)
    try:
        await route.continue_()
    except Exception:
        pass


def font_cdn_report(stats=None, live=False):
    """Print the KaTeX and Google Fonts line of the NETWORK GUARD report; return the number of FAILs (requests that went
    to the network). A URL with no pinned copy is a WARN naming it and the command that refreshes the copies."""
    s = FONT_CDN_STATS if stats is None else stats
    net, unp = sorted(set(s["network"])), sorted(set(s["unpinned"]))
    if live:
        print("  KaTeX and Google Fonts: a live run, the live files used (not counted)")
        return 0
    print("  KaTeX and Google Fonts: %d request(s) answered from scripts/fonts/, %d reached the network, %d with no pinned copy"
          % (s["pinned"], len(s["network"]), len(s["unpinned"])))
    for u in net[:10]:
        print("    FAIL  went to the network: %s" % u)
    for u in unp[:10]:
        print("    WARN  no pinned copy, aborted: %s (python scripts/fonts/fetch-fonts.py fetches it)" % u)
    return len(net)


def is_write_host(url):
    """Used to prove nothing escaped: did a request to a write host COMPLETE?"""
    host = host_of(url)
    if suffix_match(host, ALLOW_HOST_SUFFIXES):
        return False
    if suffix_match(host, BLOCK_HOST_SUFFIXES):
        return True
    path = urlsplit(url).path or ""
    return any(frag in path for frag in BLOCK_PATH_SUBSTRINGS)


# ---------------------------------------------------------------------------
# JavaScript source hygiene -- strip comments and string bodies
# ---------------------------------------------------------------------------

def strip_js_noise(src):
    """Blank out comments, string and template bodies, and regex literals.

    Replaces them with spaces rather than deleting them, so every byte offset --
    and therefore every line number -- in the result still matches the original.

    This matters more than it looks. expectation-station carries a comment that
    quotes the very loop this scanner hunts ("while (distractors.length < target)")
    as a note explaining why it was removed. Scanning raw text flags the comment
    and calls a fixed file broken.
    """
    out = list(src)
    i, n = 0, len(src)
    # Tracks whether a '/' starts a regex literal or is a division sign.
    prev_significant = ""

    def blank(start, end):
        for k in range(start, min(end, n)):
            if out[k] != "\n":
                out[k] = " "

    while i < n:
        c = src[i]
        nxt = src[i + 1] if i + 1 < n else ""

        if c == "/" and nxt == "/":
            j = src.find("\n", i)
            j = n if j == -1 else j
            blank(i, j)
            i = j
            continue

        if c == "/" and nxt == "*":
            j = src.find("*/", i + 2)
            j = n if j == -1 else j + 2
            blank(i, j)
            i = j
            continue

        if c in ("'", '"'):
            j = i + 1
            while j < n:
                if src[j] == "\\":
                    j += 2
                    continue
                if src[j] == c or src[j] == "\n":
                    break
                j += 1
            blank(i + 1, j)
            i = min(j + 1, n)
            prev_significant = "x"
            continue

        if c == "`":
            # Template literal. Keep ${...} expressions -- they are real code and
            # can hold real loops -- but blank the literal text around them.
            j = i + 1
            seg = j
            depth = 0
            while j < n:
                if src[j] == "\\":
                    j += 2
                    continue
                if depth == 0 and src[j] == "$" and j + 1 < n and src[j + 1] == "{":
                    blank(seg, j)
                    depth = 1
                    j += 2
                    continue
                if depth > 0:
                    if src[j] == "{":
                        depth += 1
                    elif src[j] == "}":
                        depth -= 1
                        if depth == 0:
                            seg = j + 1
                    j += 1
                    continue
                if src[j] == "`":
                    break
                j += 1
            if depth == 0:
                blank(seg, j)
            i = min(j + 1, n)
            prev_significant = "x"
            continue

        if c == "/" and prev_significant in ("", "=", "(", ",", ":", "[", "!", "&",
                                             "|", "?", "{", "}", ";", "+", "-",
                                             "*", "%", "~", "^", "<", ">", "\n"):
            # Regex literal.
            j = i + 1
            in_class = False
            while j < n:
                if src[j] == "\\":
                    j += 2
                    continue
                if src[j] == "[":
                    in_class = True
                elif src[j] == "]":
                    in_class = False
                elif src[j] == "/" and not in_class:
                    break
                elif src[j] == "\n":
                    break
                j += 1
            blank(i, min(j + 1, n))
            i = min(j + 1, n)
            prev_significant = "x"
            continue

        if not c.isspace():
            prev_significant = c
        i += 1

    return "".join(out)


def extract_inline_scripts(html):
    """Yield (js_source_padded, ) for each inline <script> block.

    The source is returned padded with spaces to the full length of the document
    so that offsets -- and line numbers -- stay true to the original file.
    """
    padded = [" " if ch != "\n" else "\n" for ch in html]
    for m in re.finditer(r"<script\b([^>]*)>(.*?)</script\s*>", html,
                         re.IGNORECASE | re.DOTALL):
        attrs = m.group(1)
        if re.search(r'\bsrc\s*=', attrs, re.IGNORECASE):
            continue  # external file, not inline
        t = re.search(r'\btype\s*=\s*["\']?([^"\'\s>]+)', attrs, re.IGNORECASE)
        if t and t.group(1).lower() not in ("text/javascript", "module",
                                            "application/javascript"):
            continue  # a data block or template, not code
        body = m.group(2)
        start = m.start(2)
        for k, ch in enumerate(body):
            padded[start + k] = ch
    return "".join(padded)


# ---------------------------------------------------------------------------
# Function-scope resolution -- so the allowlist can key on a name, not a line
# ---------------------------------------------------------------------------

FUNC_PATTERNS = (
    re.compile(r"\bfunction\s*\*?\s*([A-Za-z_$][\w$]*)\s*\("),
    re.compile(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?function\b"),
    re.compile(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?\([^()]*\)\s*=>"),
    re.compile(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?[A-Za-z_$][\w$]*\s*=>"),
    re.compile(r"\b([A-Za-z_$][\w$]*)\s*:\s*(?:async\s*)?function\b"),
    re.compile(r"^\s{2,}(?:async\s+)?([A-Za-z_$][\w$]*)\s*\([^()]*\)\s*\{", re.MULTILINE),
)


def match_brace(src, open_idx):
    depth = 0
    for k in range(open_idx, len(src)):
        if src[k] == "{":
            depth += 1
        elif src[k] == "}":
            depth -= 1
            if depth == 0:
                return k
    return len(src)


def build_scopes(src):
    """Return [(start, end, name)] for every function-ish body found in src."""
    scopes = []
    for pat in FUNC_PATTERNS:
        for m in pat.finditer(src):
            name = m.group(1)
            brace = src.find("{", m.end() - 1)
            if brace == -1 or brace - m.end() > 200:
                continue
            end = match_brace(src, brace)
            scopes.append((brace, end, name))
    return scopes


def enclosing_function(scopes, pos):
    """Innermost named function containing pos, or '(top level)'."""
    best = None
    for start, end, name in scopes:
        if start <= pos <= end:
            if best is None or (end - start) < (best[1] - best[0]):
                best = (start, end, name)
    return best[2] if best else "(top level)"


# ---------------------------------------------------------------------------
# Tier 2 -- the rejection-sampling scan
# ---------------------------------------------------------------------------

RANDOM_CALL = re.compile(r"\bMath\s*\.\s*random\s*\(")
SIZE_IN_COND = re.compile(r"\.\s*(?:length|size)\b")
UPDATE_VARS = re.compile(r"([A-Za-z_$][\w$]*)\s*(?:\+\+|--)|(?:\+\+|--)\s*([A-Za-z_$][\w$]*)"
                         r"|([A-Za-z_$][\w$]*)\s*(?:\+=|-=|\*=|/=)")


def random_helpers(src):
    """Names of functions in this file whose own body reaches Math.random.

    Resolved transitively, because modular-battle's loop drew through randInt
    rather than calling Math.random directly -- a scanner that only looks for
    the literal call misses the exact bug it was written to catch.
    """
    scopes = build_scopes(src)
    bodies = {}
    for start, end, name in scopes:
        body = src[start:end]
        # Keep the smallest body for a given name (innermost definition).
        if name not in bodies or len(body) < len(bodies[name]):
            bodies[name] = body
    direct = {n for n, b in bodies.items() if RANDOM_CALL.search(b)}
    changed = True
    while changed:
        changed = False
        for name, body in bodies.items():
            if name in direct:
                continue
            for cand in direct:
                if re.search(r"\b" + re.escape(cand) + r"\s*\(", body):
                    direct.add(name)
                    changed = True
                    break
    return direct


def body_draws_random(body, helpers):
    if RANDOM_CALL.search(body):
        return "Math.random"
    for h in helpers:
        if re.search(r"\b" + re.escape(h) + r"\s*\(", body):
            return h + "() -> Math.random"
    return None


def split_for_header(header):
    """Split a for(...) header on top-level semicolons."""
    parts, depth, cur = [], 0, []
    for ch in header:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == ";" and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return parts


def paren_span(src, open_idx):
    depth = 0
    for k in range(open_idx, len(src)):
        if src[k] == "(":
            depth += 1
        elif src[k] == ")":
            depth -= 1
            if depth == 0:
                return k
    return -1


def body_span(src, after_idx):
    """Extent of a loop body starting at/after after_idx."""
    k = after_idx
    while k < len(src) and src[k].isspace():
        k += 1
    if k < len(src) and src[k] == "{":
        return k, match_brace(src, k)
    end = src.find(";", k)
    return k, (len(src) if end == -1 else end)


def has_fixed_bound(cond, update):
    """True if a counter advances every iteration regardless of the random draw.

    This is the whole discriminator, and getting it wrong in either direction
    defeats the check. A Fisher-Yates shuffle reads `arr.length` in its condition
    and calls Math.random in its body -- identical on the surface to the loop that
    froze modular-battle. What separates them is that the shuffle's `i--` runs on
    every pass, so the loop is bounded no matter what the draw returns, whereas
    `while (choices.size < 4)` advances only when the draw happens to be new.
    """
    if not update.strip():
        return False
    names = set()
    for m in UPDATE_VARS.finditer(update):
        names.update(g for g in m.groups() if g)
    return any(re.search(r"\b" + re.escape(nm) + r"\b", cond) for nm in names)


def scan_source(src, relpath):
    """Find rejection-sampling loops. src must already be comment/string-stripped."""
    helpers = random_helpers(src)
    scopes = build_scopes(src)
    hits = []

    for m in re.finditer(r"\b(while|for|do)\b", src):
        kw = m.group(1)
        if kw == "do":
            bstart, bend = body_span(src, m.end())
            wm = re.compile(r"\s*while\s*\(").match(src, bend + 1)
            if not wm:
                continue
            popen = src.find("(", bend)
            pclose = paren_span(src, popen)
            if pclose == -1:
                continue
            cond, update = src[popen + 1:pclose], ""
        else:
            popen = src.find("(", m.end())
            if popen == -1 or src[m.end():popen].strip():
                continue
            pclose = paren_span(src, popen)
            if pclose == -1:
                continue
            header = src[popen + 1:pclose]
            if kw == "for":
                parts = split_for_header(header)
                if len(parts) != 3:
                    continue  # for..of / for..in: bounded by the collection itself
                cond, update = parts[1], parts[2]
            else:
                cond, update = header, ""
            bstart, bend = body_span(src, pclose + 1)

        if not SIZE_IN_COND.search(cond):
            continue
        body = src[bstart:bend]
        draw = body_draws_random(body, helpers)
        if not draw:
            continue
        if has_fixed_bound(cond, update):
            continue  # a counter advances every pass -- bounded, e.g. Fisher-Yates

        hits.append({
            "file": relpath,
            "function": enclosing_function(scopes, m.start()),
            "line": src.count("\n", 0, m.start()) + 1,
            "loop": kw,
            "condition": " ".join(cond.split())[:90],
            "draws": draw,
        })
    return hits


# ---------------------------------------------------------------------------
# Tier 2 -- the clock-seed scan (contract TAKE-A-WALK-SEED, Jon's option A, 12 Nov 2026)
# ---------------------------------------------------------------------------
#
# The Gate fixes Math.random (PHONE_SEED) so that every check sees the same session. A page that mixes
# the clock into a seed escapes that: take-a-walk's newSeed was Math.random() ^ Date.now(), so each run
# dealt different questions and main's phone-fit-full went red at random. This scan fails any page
# under games/ or escape-rooms/ where Date.now(), a no-argument new Date() or performance.now() reaches
# a value passed to a seeded generator or named *seed*, through any number of variables and helpers.
#   Value taint: a variable (resolved to the function that declares it) or a property becomes tainted
#   when it is assigned an expression holding a clock read, a tainted name, or a call to a function that
#   returns one. Timers, elapsed time and timestamps are tainted too, and never matter unless they reach
#   a sink.
#   Sinks: a call to a seeded generator (GENERATOR_NAME) or to anything named *seed*; an assignment or
#   object key named *seed*; a *seed* function returning a tainted value; and, to a fixed point, any
#   function whose parameter reaches a sink (free-daily-pizza's dailySet(date) -> seedOf -> mulberry32).
# A finding is allowed only by CLOCK_SEED_ALLOW, which names file, functions and reason; it is allowed
# when one of the entry's functions lies on its chain (where the finding is, the sinks it reaches, the
# helpers its value came through). An entry whose function no longer exists in its file fails (stale), and
# so does an entry that allows no finding (unused exception).
# No daily game has an entry (contract UK-DAY, Jon, 14 Dec 2026): the day reaches a daily seed only through
# schools/assets/uk-day.js (MaffsDay, canon 7.1.6), which the scan does not read because it lies outside
# games/ and escape-rooms/. A daily page that reads the clock for itself is a finding like any other.

CLOCK_READ = re.compile(r"\bDate\s*\.\s*now\s*\(|\bnew\s+Date\s*\(\s*\)|\bperformance\s*\.\s*now\s*\(")
GENERATOR_NAME = re.compile(r"^(?:mulberry32|srng|seededRng|seededRandom|makeRng|rng|sfc32|xorshift\w*|splitmix\w*)$")
SEED_NAME = re.compile(r"seed", re.IGNORECASE)
CLOCK_SEED_ALLOW = []   # {"file", "functions", "reason"}; none for a daily game (contract UK-DAY)
JS_WORDS = {"var", "let", "const", "function", "return", "if", "else", "for", "while", "do", "switch", "case",
            "break", "continue", "new", "typeof", "instanceof", "in", "of", "this", "null", "true", "false",
            "undefined", "void", "delete", "try", "catch", "finally", "throw", "async", "await", "yield",
            "class", "extends", "super", "default", "with"}
IDENT = r"[A-Za-z_$][\w$]*"


def expr_end(src, i):
    """End offset of the expression starting at i: the first ';' or ',' at depth 0, an unmatched closing
    bracket, or a line break at depth 0 that does not continue the expression."""
    depth, n = 0, len(src)
    j = i
    while j < n:
        c = src[j]
        if c in "([{":
            depth += 1
        elif c in ")]}":
            if depth == 0:
                return j
            depth -= 1
        elif depth == 0 and c in ";,":
            return j
        elif depth == 0 and c == "\n":
            before = src[i:j].rstrip()
            after = src[j:].lstrip()
            if before and before[-1] not in "+-*/%&|^=<>?:,.(" and not (after[:1] and after[0] in "+-*/%&|^?:.)"):
                return j
        j += 1
    return n


def find_functions(src):
    """[{name, params, start, end, block}] for every function and arrow function in src (comment- and
    string-stripped). An anonymous one takes the name it is assigned to (H.newSeed = function () ...)."""
    out = []

    def name_before(k):
        m = re.search(r"(" + IDENT + r")\s*[=:]\s*(?:async\s*)?$", src[max(0, k - 120):k])
        return m.group(1) if m else None

    def body(k):
        k2 = k
        while k2 < len(src) and src[k2].isspace():
            k2 += 1
        if k2 < len(src) and src[k2] == "{":
            return k2, match_brace(src, k2), True
        return k2, expr_end(src, k2), False

    def params(text):
        return [p.split("=")[0].strip().lstrip(".") for p in text.split(",")
                if re.fullmatch(r"\s*\.{0,3}" + IDENT + r"\s*(?:=.*)?", p, re.S)]

    for m in re.finditer(r"\bfunction\b\s*\*?\s*(" + IDENT + r")?\s*\(", src):
        close = paren_span(src, m.end() - 1)
        if close == -1:
            continue
        s, e, block = body(close + 1)
        out.append({"name": m.group(1) or name_before(m.start()), "params": params(src[m.end():close]),
                    "start": s, "end": e, "block": block})
    for m in re.finditer(r"(?:\(([^()]*)\)|\b(" + IDENT + r"))\s*=>", src):
        if m.group(2) in JS_WORDS:
            continue
        s, e, block = body(m.end())
        out.append({"name": name_before(m.start()),
                    "params": params(m.group(1) if m.group(1) is not None else m.group(2)),
                    "start": s, "end": e, "block": block})
    for m in re.finditer(r"(?:^|(?<=[{,;}\n]))\s*(?:async\s+)?(" + IDENT + r")\s*\(([^()]*)\)\s*\{", src):
        if m.group(1) in JS_WORDS:
            continue
        brace = src.find("{", m.end() - 1)
        out.append({"name": m.group(1), "params": params(m.group(2)), "start": brace,
                    "end": match_brace(src, brace), "block": True})
    for k, f in enumerate(out):
        f["id"] = k
    return out


def clock_seed_scan(src, relpath):
    """Findings [{file, line, function, detail, chain}] for one comment- and string-stripped source."""
    funcs = find_functions(src)
    by_size = sorted(funcs, key=lambda g: g["end"] - g["start"])
    parent = {f["id"]: next((g for g in by_size if g is not f and g["start"] <= f["start"] and f["end"] <= g["end"]
                             and g["end"] - g["start"] > f["end"] - f["start"]), None) for f in funcs}
    memo = {}

    def enclosing(pos):
        if pos not in memo:
            memo[pos] = next((f for f in by_size if f["start"] <= pos <= f["end"]), None)
        return memo[pos]

    def chain_of(pos):
        out, f = [], enclosing(pos)
        while f is not None:
            out.append(f)
            f = parent[f["id"]]
        return out

    # Declarations, each owned by the innermost function holding it; every assignment with its value.
    decls = {}                                   # function id -> declared names
    assigns = []                                 # (target, is_property, value_start, value_end, pos)
    seen = set()
    for m in re.finditer(r"\b(?:var|let|const)\s+", src):
        k = m.end()
        while True:
            dm = re.compile(r"(" + IDENT + r")\s*").match(src, k)
            if not dm:
                break
            f = enclosing(dm.start())
            decls.setdefault(f["id"] if f else None, set()).add(dm.group(1))
            k = dm.end()
            if src[k:k + 1] == "=" and src[k:k + 2] not in ("==", "=>"):
                e = expr_end(src, k + 1)
                assigns.append((dm.group(1), False, k + 1, e, dm.start()))
                seen.add(dm.start())
                k = e
            if src[k:k + 1] != ",":
                break
            k += 1
    for m in re.finditer(r"(?<![\w$.])((?:" + IDENT + r"\s*\.\s*)*(" + IDENT + r"))\s*(?:[+\-*/%|&^]|<<|>>>?)?=(?![=>])", src):
        if m.start(1) in seen or m.group(2) in JS_WORDS:
            continue
        e = expr_end(src, m.end())
        assigns.append((m.group(2), "." in m.group(1), m.end(), e, m.start(1)))

    def resolve(name, pos):
        for f in chain_of(pos):
            if name in f["params"] or name in decls.get(f["id"], ()):
                return (f["id"], name)
        return (None, name)

    def is_fn_value(text):
        t = text.lstrip()
        return t.startswith("function") or t.startswith("async") or bool(
            re.match(r"(?:\([^()]*\)|" + IDENT + r")\s*=>", t))

    taint, clock_fns = {}, {}                   # key -> origin function names; function name -> origins

    def tainted(a, b):
        """The origins if src[a:b] carries a clock value, else None."""
        text = src[a:b]
        hit = bool(CLOCK_READ.search(text))
        origins = set()
        for t in re.finditer(r"(\.\s*)?(" + IDENT + r")(\s*\()?", text):
            nm = t.group(2)
            if nm in JS_WORDS:
                continue
            if t.group(3):
                origins.add(nm)
                if nm in clock_fns:
                    hit = True
                    origins |= clock_fns[nm]
                    continue
            key = (".", nm) if t.group(1) else resolve(nm, a + t.start(2))
            if key in taint:
                hit = True
                origins |= taint[key]
        if not hit:
            return None
        return origins | {f["name"] for f in chain_of(a) if f["name"]}

    def returns(f):
        if not f["block"]:
            return [(f["start"], f["end"])]
        out = []
        for r in re.finditer(r"\breturn\b", src[f["start"]:f["end"]]):
            p = f["start"] + r.end()
            if enclosing(p) is f:
                out.append((p, expr_end(src, p)))
        return out

    changed = True
    while changed:
        changed = False
        for target, prop, a, b, pos in assigns:
            if is_fn_value(src[a:b]):
                continue
            o = tainted(a, b)
            key = (".", target) if prop else resolve(target, pos)
            if o and not o <= taint.get(key, set()):
                taint[key] = taint.get(key, set()) | o
                changed = True
        for f in funcs:
            if not f["name"]:
                continue
            for a, b in returns(f):
                o = tainted(a, b)
                if o and not o <= clock_fns.get(f["name"], set()):
                    clock_fns[f["name"]] = clock_fns.get(f["name"], set()) | o | {f["name"]}
                    changed = True

    # Sinks: generators and *seed* names, then every function a parameter of which reaches one.
    sinks = {}                                    # function name -> the chain of sink names it reaches

    def sink_name(nm):
        if nm in sinks:
            return sinks[nm]
        if GENERATOR_NAME.match(nm) or SEED_NAME.search(nm):
            return {nm}
        return None

    calls = []                                    # (callee, args_start, args_end, pos)
    for m in re.finditer(r"(" + IDENT + r")\s*\(", src):
        if m.group(1) in JS_WORDS or re.search(r"\bfunction\s*\*?\s*$", src[max(0, m.start() - 12):m.start()]):
            continue
        close = paren_span(src, m.end() - 1)
        if close != -1:
            calls.append((m.group(1), m.end(), close, m.start()))
    changed = True
    while changed:
        changed = False
        for f in funcs:
            if not f["name"] or not f["params"] or f["name"] in sinks:
                continue
            ps = set(f["params"])
            for target, prop, a, b, pos in assigns:          # locals carried from a parameter
                if f["start"] <= pos <= f["end"] and not prop and re.search(
                        r"(?<![\w$.])(?:" + "|".join(map(re.escape, ps)) + r")\b", src[a:b]):
                    ps.add(target)
            pat = re.compile(r"(?<![\w$.])(?:" + "|".join(map(re.escape, sorted(ps))) + r")\b")
            hit = None
            for callee, a, b, pos in calls:
                if f["start"] <= pos <= f["end"] and callee != f["name"] and sink_name(callee) and pat.search(src[a:b]):
                    hit = sink_name(callee)
                    break
            if hit is None:
                for target, prop, a, b, pos in assigns:
                    if f["start"] <= pos <= f["end"] and SEED_NAME.search(target) and pat.search(src[a:b]):
                        hit = {target}
                        break
            if hit is not None:
                sinks[f["name"]] = {f["name"]} | hit
                changed = True

    findings = []

    def add(pos, detail, chain):
        f = enclosing(pos)
        findings.append({"file": relpath, "line": src.count("\n", 0, pos) + 1,
                         "function": f["name"] if f and f["name"] else "(top level)",
                         "detail": detail, "chain": sorted(c for c in chain if c)})

    for callee, a, b, pos in calls:
        s = sink_name(callee)
        o = s and tainted(a, b)
        if o:
            add(pos, "a clock value is passed to %s(), which reaches %s" % (callee, " -> ".join(sorted(s))), s | o)
    for target, prop, a, b, pos in assigns:
        if SEED_NAME.search(target) and not is_fn_value(src[a:b]):
            o = tainted(a, b)
            if o:
                add(pos, "%s is assigned a clock value" % target, o | {target})
    for m in re.finditer(r"(?<![\w$.])(" + IDENT + r")\s*:(?!:)", src):
        if SEED_NAME.search(m.group(1)):
            e = expr_end(src, m.end())
            o = tainted(m.end(), e)
            if o:
                add(m.start(), "the key %s holds a clock value" % m.group(1), o | {m.group(1)})
    for f in funcs:
        if f["name"] and SEED_NAME.search(f["name"]):
            for a, b in returns(f):
                o = tainted(a, b)
                if o:
                    add(a, "%s() returns a clock value" % f["name"], o | {f["name"]})
    defined = {f["name"] for f in funcs if f["name"]}
    return findings, defined


def clock_seed_targets():
    out = []
    for top in ("games", "escape-rooms"):
        for dirpath, _, files in os.walk(os.path.join(ROOT, top)):
            for fn in files:
                if fn.endswith((".html", ".js")):
                    out.append(os.path.relpath(os.path.join(dirpath, fn), ROOT).replace(os.sep, "/"))
    return sorted(out)


def clock_seed_check(texts, allow):
    """(failures, allowed) over {relpath: raw text}: findings no entry allows, stale entries and unused ones."""
    failures, allowed, defined, used = [], [], {}, set()
    for rel, raw in sorted(texts.items()):
        js = extract_inline_scripts(raw) if rel.endswith(".html") else raw
        found, defined[rel] = clock_seed_scan(strip_js_noise(js), rel)
        for h in found:
            entry = next((e for e in allow if e["file"] == rel and set(e["functions"]) & set(h["chain"])), None)
            if entry:
                used.add(id(entry))
                h["reason"] = entry["reason"]
                allowed.append(h)
            else:
                failures.append(h)
    for e in allow:
        gone = [fn for fn in e["functions"] if fn not in defined.get(e["file"], set())]
        if gone:
            failures.append({"file": e["file"], "line": 0, "function": ", ".join(gone), "chain": [],
                             "detail": "stale exception: CLOCK_SEED_ALLOW names %s, which %s no longer defines"
                                       % (", ".join(gone), e["file"])})
        elif id(e) not in used:
            failures.append({"file": e["file"], "line": 0, "function": ", ".join(e["functions"]), "chain": [],
                             "detail": "unused exception: CLOCK_SEED_ALLOW entry for %s allows no finding"
                                       % ", ".join(e["functions"])})
    return failures, allowed


def read_texts(rels):
    out = {}
    for rel in rels:
        with open(os.path.join(ROOT, rel.replace("/", os.sep)), "r", encoding="utf-8", errors="replace") as fh:
            out[rel] = fh.read()
    return out


# Plants (Jon's option A): each must fail the check. Run with every scan, so a check that stops catching
# them fails the Gate rather than passing quietly.
CLOCK_SEED_PLANTS = [
    ("take-a-walk's old newSeed restored", "games/take-a-walk/index.html", None,
     [("H.newSeed = function () { return (Math.floor(Math.random() * 4294967296)) >>> 0; };",
       "H.newSeed = function () { return (Math.floor(Math.random() * 4294967296) ^ Date.now()) >>> 0; };")]),
    ("a new unlisted date seed, through a variable and a helper, in a scratch copy of cast-away",
     "games/cast-away/index.html", None,
     [("  function startStage(n) {",
       "  function dayNumber(d) { return d.getFullYear() * 400 + d.getMonth() * 32 + d.getDate(); }\n"
       "  function startStage(n) {"),
      ("    qs = session(n, Math.floor(Math.random() * 4294967296));",
       "    var today = new Date(); qs = session(n, dayNumber(today));")]),
    ("an allow-list entry whose function no longer exists", "games/equatle/index.html",
     {"file": "games/equatle/index.html", "functions": ["dailyTargetGone"], "reason": "plant"}, []),
    ("equatle's dailyTarget seed read from the device's clock again, in a scratch copy", "games/equatle/index.html", None,
     [("const p=MaffsDay.ukParts(), seed=p.y*10000+p.m*100+p.d;",
       "const d=new Date(), seed=d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate();")]),
    ("an allow-list entry that allows nothing", "games/equatle/index.html",
     {"file": "games/equatle/index.html", "functions": ["dailyTarget"], "reason": "plant"}, []),
]


def clock_seed_selftest(texts):
    """[what] for each plant the check failed to catch."""
    missed = []
    for what, rel, extra, edits in CLOCK_SEED_PLANTS:
        raw = texts.get(rel)
        if raw is None or any(raw.count(o) != 1 for o, _ in edits):
            missed.append(what + " (cannot plant: the page changed)")
            continue
        for o, n in edits:
            raw = raw.replace(o, n)
        fails, _ = clock_seed_check({rel: raw}, [e for e in CLOCK_SEED_ALLOW if e["file"] == rel] + ([extra] if extra else []))
        if not fails:
            missed.append(what)
    return missed


def clock_seed_report(verbose=True):
    """Failures (findings no entry allows, stale entries, missed plants) over games/ and escape-rooms/."""
    texts = read_texts(clock_seed_targets())
    failures, allowed = clock_seed_check(texts, CLOCK_SEED_ALLOW)
    missed = clock_seed_selftest(texts)
    if verbose:
        print("\n" + "=" * 78)
        print("TIER 2 - clock-seed scan (no seed reads the clock; contract TAKE-A-WALK-SEED)")
        print("=" * 78)
        for h in allowed:
            print("  ALLOWED  %s :: %s  (line %d): %s" % (h["file"], h["function"], h["line"], h["detail"]))
            print("           reason: %s" % h["reason"])
        for h in failures:
            print("  FAIL     %s :: %s  (line %d): %s" % (h["file"], h["function"], h["line"], h["detail"]))
        for what, *_ in CLOCK_SEED_PLANTS:
            print("  self-test %-90s %s" % (what, "*** MISSED ***" if any(m.startswith(what) for m in missed) else "caught"))
        if not failures and not missed:
            print("  PASS - no seed reads the clock in %d files (%d allowed by CLOCK_SEED_ALLOW)." % (len(texts), len(allowed)))
    return failures + [{"missed": m} for m in missed]


def load_config():
    if not os.path.exists(ALLOWLIST_PATH):
        return {}
    with open(ALLOWLIST_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_allowlist():
    data = load_config()
    return {(e["file"], e["function"]): e.get("reason", "") for e in data.get("allow", [])}


def roster_gaps():
    """Games the roster does not list, split by whether that absence is known.

    The roster is where tier 1 reads each game's levels, so a game missing from it is
    only ever loaded bare. For a deliberately unlisted game that is full coverage; for
    one somebody forgot to add, it is a silent hole in the check. Reporting both keeps
    the difference visible and stops the exceptions list quietly becoming a lie about
    what is actually covered.
    """
    levels = roster_levels()
    known = {e["path"]: e.get("reason", "")
             for e in load_config().get("roster_exceptions", [])}
    expected, unexpected = [], []
    for rel in rel_glob("games", "index.html"):
        slug = rel.split("/")[1]
        if slug in levels:
            continue
        path = "games/" + slug
        (expected if path in known else unexpected).append(path)
    return expected, unexpected, known


def tier2(targets, verbose=True):
    allow = load_allowlist()
    flagged, allowed = [], []
    for relpath in targets:
        path = os.path.join(ROOT, relpath.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            raw = fh.read()
        js = extract_inline_scripts(raw) if relpath.endswith(".html") else raw
        for hit in scan_source(strip_js_noise(js), relpath):
            key = (hit["file"], hit["function"])
            if key in allow:
                hit["reason"] = allow[key]
                allowed.append(hit)
            else:
                flagged.append(hit)

    if verbose:
        print("\n" + "=" * 78)
        print("TIER 2 - rejection-sampling scan")
        print("=" * 78)
        for h in allowed:
            print("  ALLOWED  %s :: %s  (line %d)" % (h["file"], h["function"], h["line"]))
            print("           reason: %s" % h["reason"])
        if not flagged:
            print("  PASS - no unlisted rejection-sampling loops in %d files." % len(targets))
        for h in flagged:
            print("  FAIL     %s :: %s  (line %d)" % (h["file"], h["function"], h["line"]))
            print("           %s (%s) draws %s, no counter advances per pass"
                  % (h["loop"], h["condition"], h["draws"]))
    return flagged, allowed


# ---------------------------------------------------------------------------
# Page inventory
# ---------------------------------------------------------------------------

def roster_levels():
    """slug -> [level query values]. The table and the parser are bank_common's:
    scripts/roster-levels.json is the one place a roster label becomes a key."""
    if not os.path.exists(bc.ROSTER_PATH):
        return {}
    return bc.roster_levels()[0]


def rel_glob(subdir, name):
    base = os.path.join(ROOT, subdir)
    if not os.path.isdir(base):
        return []
    found = []
    for entry in sorted(os.listdir(base)):
        p = os.path.join(base, entry, name)
        if os.path.isfile(p):
            found.append("%s/%s/%s" % (subdir, entry, name))
    return found


# What GitHub Pages serves, as one rule. This repo is published by Pages' Jekyll build
# (there is no .nojekyll), and Jekyll leaves out of the site any file or folder whose
# name starts with "_", ".", "#" or "~" or ends in "~", anything in its default exclude
# list, and symlinks (Pages builds in safe mode); a folder left out takes everything in
# it. Everything else is published as it stands, so docs/, scripts/ and data/ are served
# too: an .html file there would be a live page. Until Oct 2026 tier 1 loaded only files
# named index.html, which is how games/sequence-solver/index-original.html, a served
# page, went unloaded (todo §4 item 12), while games/regression-rumble/_withdrawn.html is
# rightly never loaded: Jekyll does not publish it.
JEKYLL_SPECIAL_LEAD = ("_", ".", "#", "~")
JEKYLL_DEFAULT_EXCLUDE = ("Gemfile", "Gemfile.lock", "node_modules", "gemfiles",
                          ".sass-cache", ".jekyll-cache", "vendor/bundle", "vendor/cache",
                          "vendor/gems", "vendor/ruby")


def jekyll_serves(rel):
    """True if GitHub Pages publishes the repo path `rel` (file or folder, '/'-separated)."""
    if os.path.exists(os.path.join(ROOT, ".nojekyll")):
        return rel.split("/")[0] != ".git"   # no Jekyll build: every file is served
    parts = rel.split("/")
    for i, name in enumerate(parts):
        if name.startswith(JEKYLL_SPECIAL_LEAD) or name.endswith("~"):
            return False
        if "/".join(parts[:i + 1]) in JEKYLL_DEFAULT_EXCLUDE:
            return False
    return not os.path.islink(os.path.join(ROOT, rel.replace("/", os.sep)))


def discover_pages(skip=()):
    """Every .html file GitHub Pages serves (jekyll_serves), minus the paths in `skip`
    (games and rooms, already listed with their own labels)."""
    found = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        reldir = os.path.relpath(dirpath, ROOT).replace(os.sep, "/")
        reldir = "" if reldir == "." else reldir + "/"
        dirnames[:] = sorted(d for d in dirnames if jekyll_serves(reldir + d))
        for name in filenames:
            rel = reldir + name
            if name.endswith(".html") and rel not in skip and jekyll_serves(rel):
                found.append(rel)
    return sorted(found)


def page_label(rel):
    """'page:' plus the folder of an index.html ('root' at the top), else the path
    without .html, so games/sequence-solver/index-original.html is not mistaken for
    the folder's own page."""
    if rel == "index.html":
        return "page:root"
    if rel.endswith("/index.html"):
        return "page:" + rel[:-len("/index.html")]
    return "page:" + rel[:-len(".html")]


def build_page_list(only=None):
    """[(label, path, [query strings])] covering every page that must run."""
    levels = roster_levels()
    pages = []

    for rel in rel_glob("games", "index.html"):
        slug = rel.split("/")[1]
        queries = [""] + ["?level=%s" % lv for lv in levels.get(slug, [])]
        pages.append(("game:" + slug, rel, queries))

    for rel in rel_glob("escape-rooms", "index.html"):
        pages.append(("room:" + rel.split("/")[1], rel, [""]))
    for rel in rel_glob("escape-rooms", "teacher.html"):
        pages.append(("room-teacher:" + rel.split("/")[1], rel, [""]))

    # Every other page the site serves, discovered rather than listed. Until Oct 2026
    # this was a hard-coded list of 13, so a new page was never loaded unless someone
    # remembered to add it here: the 21 parent guides went unchecked that way. Until
    # 2 Oct 2026 it found index.html files only (see jekyll_serves).
    for rel in discover_pages(skip={p[1] for p in pages}):
        pages.append((page_label(rel), rel, [""]))

    if only:
        pages = [p for p in pages if only in p[0] or only in p[1]]
    return pages


def tier2_targets():
    targets = [rel for _, rel, _ in build_page_list() if rel.endswith(".html")]
    targets += rel_glob("escape-rooms", "room.js")
    return sorted(set(targets))


# ---------------------------------------------------------------------------
# Shards (canon §7.8, 7 Oct 2026)
# ---------------------------------------------------------------------------
#
# CI runs tier 1 as four parallel jobs, `--shard 1/4` .. `--shard 4/4`. Each page (with all its
# ?level= loads, its level controls and its phone-width measurements) goes to exactly one shard:
# page k of build_page_list()'s order to shard (k mod n) + 1. That order is stable (games sorted by
# folder, then rooms, then every other served page, sorted), so dealing round-robin spreads the
# games, which cost the most, evenly. Whatever cannot be split runs once, in shard 1 only: tier 2
# (a static scan of every page), the roster-gap notes, and the tier1_phone_overflow entries that
# name no page at all. Every other verdict belongs to one page, so it fails in that page's shard
# exactly as it failed in the unsharded run. One message moves: a redirect stub whose target is in
# another shard is not re-checked from the stub's shard; the target is measured in its own shard,
# and fails there if it does not load.

def parse_shard(text):
    """'i/n' -> (i, n) with 1 <= i <= n."""
    m = re.match(r"^\s*(\d+)\s*/\s*(\d+)\s*$", text or "")
    if not m or not 1 <= int(m.group(1)) <= int(m.group(2)):
        raise ValueError("--shard wants i/n with 1 <= i <= n, got %r" % text)
    return int(m.group(1)), int(m.group(2))


def shard_pages(pages, shard):
    """The pages one shard loads. shard None (unsharded) keeps them all."""
    if shard is None:
        return list(pages)
    i, n = shard
    return [p for k, p in enumerate(pages) if k % n == i - 1]


def site_wide_here(shard):
    """True where the parts that cannot be split run: unsharded, or shard 1."""
    return shard is None or shard[0] == 1


def shard_union_faults(full, parts):
    """What is wrong with `parts` (one page list per shard) as a split of `full`: [] if nothing."""
    fails, seen = [], {}
    want = {(label, rel): q for label, rel, q in full}
    for i, part in enumerate(parts, 1):
        if not part:
            fails.append("shard %d loads no page" % i)
        for label, rel, queries in part:
            if (label, rel) in seen:
                fails.append("%s is in shard %d and shard %d" % (label, seen[(label, rel)], i))
            seen[(label, rel)] = i
            if want.get((label, rel)) != queries:
                fails.append("%s: shard %d's level loads differ from the unsharded run's" % (label, i))
    dropped = [label for label, rel, _ in full if (label, rel) not in seen]
    if dropped:
        fails.append("%d page(s) in no shard: %s" % (len(dropped), ", ".join(dropped[:8])))
    return fails


def shard_selftest(n, workflow=os.path.join(ROOT, ".github", "workflows", "check-site.yml")):
    """The n shards together load every page exactly once, and the workflow runs all n of them."""
    full = build_page_list()
    parts = [shard_pages(full, (i, n)) for i in range(1, n + 1)]
    fails = shard_union_faults(full, parts)
    print("  shard self-test: %d pages (%d loads) in %d shards: %s"
          % (len(full), sum(len(q) for _, _, q in full), n,
             ", ".join("%d/%d: %d pages, %d loads" % (i, n, len(p), sum(len(q) for _, _, q in p))
                       for i, p in enumerate(parts, 1))))
    # The workflow must run every shard once, and no unsharded copy alongside them.
    if os.path.exists(workflow):
        with open(workflow, encoding="utf-8") as fh:
            runs = re.findall(r"python scripts/check-site\.py\b([^\n|&]*)", fh.read())
        # Tier 3's own lines (its shards and its KaTeX self-test, contract KATEX-ERRORS) are not tier 1's, nor is the
        # font-CDN self-test (it loads no page: TEST-ASSETS-LOCAL).
        runs = [r for r in runs if "--tier 3" not in r and "--tier3-" not in r and "--font-cdn-selftest" not in r and "--run-start-selftest" not in r]
        shards = sorted(m.group(1) for m in (re.search(r"--shard (\d+/\d+)", r) for r in runs) if m)
        unsharded = [r.strip() for r in runs if "--shard" not in r]
        want = sorted("%d/%d" % (i, n) for i in range(1, n + 1))
        if shards != want:
            fails.append("the workflow runs shards %s, not %s" % (shards, want))
        if unsharded:
            fails.append("the workflow also runs check-site.py unsharded: %s" % unsharded)
        print("  workflow runs shards: %s" % (", ".join(shards) or "none"))
    # Planted faults, each must be caught: a page dropped, a page in two shards.
    caught_drop = bool(shard_union_faults(full, [parts[0][1:]] + parts[1:]))
    caught_dup = bool(shard_union_faults(full, [parts[0] + parts[-1][:1]] + parts[1:]))
    for name, caught in (("a page dropped from shard 1", caught_drop),
                         ("a page in two shards", caught_dup)):
        print("  planted: %-30s %s" % (name, "caught" if caught else "*** MISSED ***"))
        if not caught:
            fails.append("self-test: %s was not caught" % name)
    for f in fails:
        print("  FAIL  " + f)
    print("  shard self-test: %s" % ("FAILED" if fails else "PASS"))
    return 1 if fails else 0


# ---------------------------------------------------------------------------
# Tier 1 -- load every page in a real browser
# ---------------------------------------------------------------------------

GUARD_NOISE = (
    "stubbed",                 # serve-stubbed.py's window.fetch replacement
    "net::err_failed",
    "net::err_blocked",
    "failed to fetch",
    "err_aborted",
    "load failed",
)


def is_guard_noise(text, blocked_urls):
    """True if this console error is our own network guard, not a page defect."""
    low = text.lower()
    if any(is_write_host(u) and host_of(u) and host_of(u) in low for u in blocked_urls):
        return True
    for suffix in BLOCK_HOST_SUFFIXES:
        if suffix in low:
            return True
    return any(tok in low for tok in GUARD_NOISE)


async def check_one(context, base, label, rel, query, live, timeout_ms):
    blocked, escaped, console_errs, page_errs, missing, ext_fail = [], [], [], [], [], []

    page = await context.new_page()

    def on_response(resp):
        try:
            if resp.status in (404, 403, 500) and resp.request.resource_type != "document":
                if host_of(resp.url) in LOCAL_HOSTS or (live and LIVE_ORIGIN in resp.url):
                    missing.append("%d %s" % (resp.status, resp.url))
                else:
                    ext_fail.append("%d %s" % (resp.status, resp.url))
        except Exception:
            pass

    def on_requestfinished(req):
        if is_write_host(req.url):
            escaped.append(req.url)

    page.on("console", lambda m: console_errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: page_errs.append(str(e)))
    page.on("response", on_response)
    page.on("requestfinished", on_requestfinished)
    page.on("requestfailed", lambda r: ext_fail.append("failed %s" % r.url)
            if not is_write_host(r.url) and host_of(r.url) not in LOCAL_HOSTS else None)

    async def route_handler(route):
        url = route.request.url
        reason = block_reason(url)
        if reason:
            blocked.append(url)
            try:
                await route.abort()
            except Exception:
                pass
        else:
            await pass_or_pin(route, live, lambda u: ext_fail.append("no pinned copy of %s" % u))

    await page.route("**/*", route_handler)

    sep = "&" if "?" in query else "?"
    cb = "%scb=%d%d" % (sep, int(time.time() * 1000), random.randint(1000, 9999))
    url = base + "/" + rel + query + cb

    status, detail = "PASS", ""
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
        await page.wait_for_timeout(900)
        # If the main thread is stuck in an infinite loop, this never returns.
        await asyncio.wait_for(page.evaluate("1 + 1"), timeout=timeout_ms / 1000.0)
    except asyncio.TimeoutError:
        status, detail = "FAIL", "main thread unresponsive (probable infinite loop)"
    except Exception as exc:
        msg = str(exc).split("\n")[0]
        if "Timeout" in msg:
            status, detail = "FAIL", "page load timed out: " + msg[:120]
        else:
            status, detail = "FAIL", "navigation error: " + msg[:120]

    real_console = [t for t in console_errs if not is_guard_noise(t, blocked)]
    real_pageerr = [t for t in page_errs if not is_guard_noise(t, blocked)]

    if status == "PASS":
        if real_pageerr:
            status, detail = "FAIL", "uncaught exception: " + real_pageerr[0][:160]
        elif real_console:
            status, detail = "FAIL", "console.error: " + real_console[0][:160]
        elif missing:
            status, detail = "FAIL", "missing local asset: " + missing[0][:160]
        elif ext_fail:
            status, detail = "WARN", "external resource: " + ext_fail[0][:120]

    try:
        await page.close()
    except Exception:
        pass

    return {
        "label": label, "url": rel + query, "status": status, "detail": detail,
        "blocked": blocked, "escaped": escaped,
    }


async def tier1(pages, live, workers, timeout_ms, site_wide=True):
    from playwright.async_api import async_playwright

    base = LIVE_ORIGIN if live else None
    server = None
    if not live:
        # A free port chosen per run; raises bc.StubServerError if the server cannot start.
        server, base = bc.start_stub_server()

    jobs = [(label, rel, q) for label, rel, queries in pages for q in queries]
    results, all_blocked, all_escaped = [], [], []
    done = 0

    print("\n" + "=" * 78)
    print("TIER 1 - page load (%s) - %d page loads across %d targets"
          % ("LIVE " + LIVE_ORIGIN if live else "local stub server", len(jobs), len(pages)))
    print("=" * 78)

    expected, unexpected, known = roster_gaps() if site_wide else ([], [], {})
    for path in expected:
        print("  bare-load only  %s  (declared roster exception)" % path)
        print("                  %s" % known[path])
    for path in unexpected:
        print("  NOTE            %s is not in game-roster.md, so it is only loaded bare."
              % path)
        print("                  Add it to the roster, or record it under roster_exceptions")
        print("                  in scripts/checker-allowlist.json if that is deliberate.")

    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            sem = asyncio.Semaphore(workers)
            contexts = [await browser.new_context() for _ in range(workers)]
            for ctx in contexts:
                # Firebase RTDB talks over WebSocket, which HTTP routing does not
                # touch. Without this the guard has a hole exactly where the
                # leaderboard writes go -- and the first full run proved it, with
                # a wss:// connection to the live database on every page carrying
                # the ticker.
                #
                # The predicate intercepts ONLY blocked hosts, so any other
                # WebSocket is left alone rather than needing to be proxied back
                # to its server. Reaching this handler means Playwright took the
                # socket over before it was opened: that is a block, not an escape.
                async def ws_handler(ws):
                    all_blocked.append(ws.url)
                    await ws.close()
                await ctx.route_web_socket(
                    lambda url: block_reason(url) is not None, ws_handler)
            pool = asyncio.Queue()
            for ctx in contexts:
                pool.put_nowait(ctx)

            async def run(label, rel, q):
                nonlocal done
                async with sem:
                    ctx = await pool.get()
                    try:
                        res = await check_one(ctx, base, label, rel, q, live, timeout_ms)
                    finally:
                        pool.put_nowait(ctx)
                results.append(res)
                all_blocked.extend(res["blocked"])
                all_escaped.extend(res["escaped"])
                done += 1
                if res["status"] != "PASS":
                    print("  %-5s %-34s %s" % (res["status"], label, res["detail"]))
                if done % 50 == 0:
                    print("  ... %d/%d" % (done, len(jobs)))

            await asyncio.gather(*(run(*j) for j in jobs))

            lc = await level_controls(browser, base, pages, live, workers, timeout_ms)
            results.extend(lc)
            for res in lc:
                all_blocked.extend(res["blocked"])
                all_escaped.extend(res["escaped"])

            pw_res = await phone_width(browser, base, pages, workers, timeout_ms, site_wide)
            results.extend(pw_res)
            for res in pw_res:
                all_blocked.extend(res["blocked"])
                all_escaped.extend(res["escaped"])
            await browser.close()
    finally:
        if server:
            server.terminate()

    return results, all_blocked, all_escaped


# ---------------------------------------------------------------------------
# Tier 1, level controls -- press every level button
# ---------------------------------------------------------------------------
#
# Tier 1 loads every game bare and once per ?level= in the roster, and tier 3
# plays from the same URLs. Neither ever presses a level button, so a button
# whose key the game's banks do not have was invisible to both.
# regression-rumble's Level 4 button set 'l4', beginGame() read SCENARIOS['l4'],
# which does not exist, and threw on Start -- while ?level=l4 and ?level=level4
# were both mapped to 'level4' and passed every run.
#
# So for every game, every level control is pressed in a fresh page, the rest of
# the setup screen is filled in with its first choice, Start is pressed, and the
# game has to say it began: `game_started`, read through TIER3_INIT's mfg
# accessor, as tier 3 does.
#
#   FAIL  an uncaught exception after the press   (the dead-key signature)
#   FAIL  the main thread stops answering
#   FAIL  neither: the game never said it started
#   PASS  game_started fired
#
# "Options on screen" is deliberately NOT a start. The level picker is itself a
# group of options, so the first draft of this check read regression-rumble's
# crash as a pass.
#
# WHAT COUNTS AS A LEVEL CONTROL (outside header/footer/nav)
#   1. any [data-level]
#   2. an onclick calling a function with a level-key literal, as split-it's
#      startGame('ks3') does. 'higher' is NOT in that list: higher-power's
#      in-game guess('higher') would match it. quadratic-factoriser's 'higher'
#      level is reached by rule 3 instead.
#   3. a <button> inside a level container -- the rule that reaches pickers built
#      in JavaScript with no key in the markup (quadratic-factoriser,
#      distinctly-average).
# Controls are indexed in document order, including hidden ones, so a fresh page
# can press the same one.
#
# GETTING PAST THE REST OF THE SETUP SCREEN
#   * A control hidden on load is revealed by choosing the first mode: split-it
#     asks for a mode before it shows its level buttons.
#   * After the level, the first visible element of every other picker attribute
#     is pressed (glorious-gantt wants a data-mode before Start will go).
#   * Then up to three passes of: Start if there is one, else the first entry of
#     the largest clickable group -- prisoners-dilemma shows opponents after the
#     level, proof-builder shows modes. Level controls are left out before the
#     groups are compared, because choosing a DIFFERENT level would start the game
#     and read a dead button as a pass.
# Measured 30 Sep 2026: 125 controls across 47 games, and every one reached a
# started game except regression-rumble's Level 4, before its fix.

LEVEL_INIT = r"""
(() => {
  const KEY_RE = /\(\s*['"](ks3|gcse|alevel|alevel2|further|level3|level4|l3|l4|core|year6|formula|foundation)['"]/i;
  const CONTAINER = '[id*=level i], [class*=level-select i], [class*=level-row i], ' +
                    '[class*=levelselect i], [class*=level-grid i], [id*=lvl i]';
  const OTHER = ['data-type', 'data-mode', 'data-stage', 'data-topic', 'data-count',
                 'data-length', 'data-tier'];
  const REVEAL = '[data-mode], [class*=mode-card i], [class*=mode-btn i]';

  function vis(el) {
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return false;
    const cs = getComputedStyle(el);
    return cs.display !== 'none' && cs.visibility !== 'hidden' && cs.opacity !== '0';
  }

  function controls() {
    const out = [];
    document.querySelectorAll('body *').forEach(function (el) {
      if (el.closest('header, footer, nav')) return;
      const oc = el.getAttribute('onclick') || '';
      if (el.hasAttribute('data-level')) {
        out.push({ el: el, key: el.getAttribute('data-level') });
      } else if (KEY_RE.test(oc)) {
        out.push({ el: el, key: oc.match(KEY_RE)[1] });
      } else if (el.tagName === 'BUTTON' && el.parentElement &&
                 el.parentElement.closest(CONTAINER)) {
        out.push({ el: el, key: '' });
      }
    });
    return out;
  }

  window.__mfgLevelControls = function () {
    return controls().map(function (c, i) {
      return { i: i, key: c.key,
               text: (c.el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 30) };
    });
  };

  window.__mfgLevelPress = function (i) {
    const steps = [];
    const c = controls()[i];
    if (!c) return ['no control ' + i];
    if (!vis(c.el)) {
      const r = Array.prototype.find.call(document.querySelectorAll(REVEAL), vis);
      if (r) { r.click(); steps.push('reveal'); }
      if (!vis(c.el)) { steps.push('unreached'); return steps; }
    }
    c.el.click(); steps.push('level');
    const levelEls = new Set(controls().map(function (x) { return x.el; }));
    OTHER.forEach(function (a) {
      const el = Array.prototype.find.call(document.querySelectorAll('[' + a + ']'),
        function (e) { return vis(e) && !levelEls.has(e); });
      if (el) { el.click(); steps.push(a); }
    });
    if (window.__mfgClickStart()) steps.push('start');
    return steps;
  };

  window.__mfgLevelMenuStep = function () {
    const levelEls = new Set(controls().map(function (x) { return x.el; }));
    window.__mfgProbe(levelEls);
    const g = window.__mfgGroup || [];
    if (!g.length) return false;
    g[0].click();
    return true;
  };
})();
"""


async def open_guarded_page(ctx, base, rel, timeout_ms, settle_ms=800, fonts=None):
    """A fresh page in `ctx` behind the network guard, loaded cache-busted and given
    `settle_ms` to settle. Returns (page, rec): rec collects blocked and escaped
    requests and uncaught exceptions. fonts="real" serves KaTeX and Google Fonts from
    their pinned copies in scripts/fonts/ (bank_common.real_font_response; a font URL
    with no pinned copy is aborted), so the page is drawn in the faces students see
    with no network; fonts="fallback" is the old way: the Google Fonts hosts
    (PHONE_FONT_HOSTS) aborted, KaTeX still real (from its pinned copy, the same bytes
    the CDN served). Neither is recorded in rec: font hosts are not write hosts."""
    page = await ctx.new_page()
    rec = {"blocked": [], "escaped": [], "errs": []}
    page.on("pageerror", lambda e: rec["errs"].append(str(e)))
    page.on("requestfinished",
            lambda r: rec["escaped"].append(r.url) if is_write_host(r.url) else None)

    async def route_handler(route):
        if block_reason(route.request.url):
            rec["blocked"].append(route.request.url)
            try:
                await route.abort()
            except Exception:
                pass
        elif bc.is_font_cdn(route.request.url) and not (
                fonts == "fallback" and suffix_match(host_of(route.request.url), PHONE_FONT_HOSTS)):
            kind = await answer_font_cdn(route)       # TEST-ASSETS-LOCAL: fonts=None used to reach the network
            if kind == "unpinned":
                rec.setdefault("unpinned", []).append(route.request.url)
        elif fonts == "fallback" and suffix_match(host_of(route.request.url), PHONE_FONT_HOSTS):
            try:
                await route.abort()
            except Exception:
                pass
        else:
            note_font_cdn_network(route.request.url)
            try:
                await route.continue_()
            except Exception:
                pass
    await page.route("**/*", route_handler)
    cb = "?cb=%d%d" % (int(time.time() * 1000), random.randint(1000, 9999))
    await page.goto(base + "/" + rel + cb, wait_until="domcontentloaded",
                    timeout=timeout_ms)
    if settle_ms:
        await page.wait_for_timeout(settle_ms)
    return page, rec


async def drive_to_start(page, ev, rec, steps, before):
    """After a level control (or nothing) has been pressed: up to three rounds of
    waiting 2s for game_started, then pressing Start, else the first entry of the
    menu group (LEVEL_INIT's __mfgLevelMenuStep). Stops early on a new uncaught
    exception or an unreached control. True if the game said it started."""
    started = False
    for _ in range(3):
        for _ in range(10):
            await page.wait_for_timeout(200)
            if (await ev("window.__mfgStats()"))["started"]:
                started = True
                break
        if started or len(rec["errs"]) > before or "unreached" in steps:
            break
        if await ev("window.__mfgHasStart()"):
            await ev("window.__mfgClickStart()")
            steps.append("start")
        elif await ev("window.__mfgLevelMenuStep()"):
            steps.append("menu")
        else:
            break
    return started


async def level_controls(browser, base, pages, live, workers, timeout_ms):
    """Press every level control of every game; one result per control."""
    games = [(lbl, rel) for lbl, rel, _ in pages if lbl.startswith("game:")]
    if not games:
        return []

    contexts = []
    for _ in range(workers):
        ctx = await browser.new_context()
        await ctx.add_init_script(TIER3_INIT)
        await ctx.add_init_script(LEVEL_INIT)

        async def ws_handler(ws):
            await ws.close()
        await ctx.route_web_socket(lambda url: block_reason(url) is not None, ws_handler)
        contexts.append(ctx)
    pool = asyncio.Queue()
    for ctx in contexts:
        pool.put_nowait(ctx)

    async def open_page(ctx, rel):
        return await open_guarded_page(ctx, base, rel, timeout_ms)

    async def discover(label, rel):
        ctx = await pool.get()
        try:
            page, _ = await open_page(ctx, rel)
            try:
                return [(label, rel, c)
                        for c in await page.evaluate("window.__mfgLevelControls()")]
            finally:
                await page.close()
        except Exception:
            return []   # a page that will not load is already a tier 1 FAIL
        finally:
            pool.put_nowait(ctx)

    async def press(label, rel, c):
        name = c["key"] or c["text"]
        res = {"label": "level:" + label.split(":", 1)[1],
               "url": "%s [%s]" % (rel, name), "status": "PASS", "detail": ""}
        ctx = await pool.get()
        page, rec = None, {"blocked": [], "escaped": [], "errs": []}
        try:
            page, rec = await open_page(ctx, rel)

            async def ev(expr):
                # Bounded, so a click that loops forever FAILs this control
                # instead of hanging the whole run.
                return await asyncio.wait_for(page.evaluate(expr),
                                              timeout=timeout_ms / 1000.0)

            before = len(rec["errs"])
            steps = await ev("window.__mfgLevelPress(%d)" % c["i"])
            started = await drive_to_start(page, ev, rec, steps, before)
            errs = rec["errs"][before:]
            if errs:
                res["status"] = "FAIL"
                res["detail"] = ascii_safe("level button '%s' throws: %s"
                                           % (name, errs[0][:140]))
            elif not started:
                res["status"] = "FAIL"
                res["detail"] = ascii_safe(
                    "level button '%s' never reached a started game (%s)"
                    % (name, " > ".join(steps)))
        except asyncio.TimeoutError:
            res["status"] = "FAIL"
            res["detail"] = ascii_safe("level button '%s': main thread unresponsive" % name)
        except Exception as exc:
            res["status"] = "FAIL"
            res["detail"] = ascii_safe("level button '%s': %s"
                                       % (name, str(exc).split("\n")[0][:140]))
        finally:
            if page is not None:
                try:
                    await page.close()
                except Exception:
                    pass
            pool.put_nowait(ctx)
        res["blocked"], res["escaped"] = rec["blocked"], rec["escaped"]
        return res

    found = await asyncio.gather(*(discover(l, r) for l, r in games))
    jobs = [j for per_game in found for j in per_game]
    results = await asyncio.gather(*(press(*j) for j in jobs))
    for ctx in contexts:
        await ctx.close()

    n_games = len({lbl for lbl, _, _ in jobs})
    print("\n  level controls: %d pressed across %d games" % (len(jobs), n_games))
    for res in results:
        if res["status"] != "PASS":
            print("  %-5s %-34s %s" % (res["status"], res["label"], res["detail"]))
    return list(results)


# ---------------------------------------------------------------------------
# Tier 1, phone width -- does any page scroll sideways on a 320px phone?
# ---------------------------------------------------------------------------
#
# Nothing checked page width on a phone, so sideways scrolling was found only by
# accident: 15 pages on 2 Oct 2026, while measuring the footer (todo §1.34), and
# measure-phone-fit.py is a report, not a gate. So every page tier 1 loads is
# loaded once more at 320x568, bare URL, and every game is then started through
# its first level control (tier 1's own method, LEVEL_INIT, the same as
# level_controls) or its Start button, and measured again: a game's start screen
# can fit while its first question does not.
#
#   width    document.documentElement.scrollWidth against window.innerWidth, as
#            measure-phone-fit.py reads it. 1px over is a FAIL.
#   fonts    the faces students see (FONT-FIT, 10 Oct 2026): KaTeX 0.16.9 and every
#            Google Fonts stylesheet and file the pages ask for are served from their
#            pinned copies in scripts/fonts/ (bank_common.real_font_response), never
#            the network, so the verdict is the same every run and is taken in Outfit,
#            not the runner's fallback (DejaVu, pinned in CI). Until 10 Oct Google
#            Fonts were blocked here, because loading Outfit live made the verdict
#            depend on a third-party fetch (Jon, 2 Oct 2026: 12 of the 44 overflows
#            found in fallback fitted in Outfit). --phone-fonts fallback still runs
#            the old measure, for comparison.
#   settle   no fixed pause: the page is measured once its load event has fired,
#            KaTeX has arrived where the page asks for it, document.fonts.ready
#            has resolved and two animation frames have passed (PHONE_SETTLE); the
#            same after a game starts.
#   known    scripts/checker-allowlist.json "tier1_phone_overflow", one entry per
#            path and "at" ("load" or "start"), with the width measured when it
#            was recorded and the to-do item that owns its fix. A known overflow
#            passes; a known entry that no longer overflows FAILs as stale, so the
#            fixing PR removes it -- the same two ways check-banks.py's ledger fails.
#   start    a game that will not start at 320x568 is tried again at desktop
#            size. Starting there and not on a phone FAILs as "phone start
#            unreachable" (itself a phone defect) unless recorded with reason
#            "unreachable"; starting at neither size is not a phone fact, and is
#            noted, not failed.
#   seed     Math.random is replaced, before any page script runs, by a seeded
#            generator (PHONE_SEED: mulberry32, seeded with the FNV-1a hash of
#            the page's own location.pathname, e.g. /games/moments-master/). So
#            every run draws the same first question, the same option order and
#            the same everything else, and the verdict cannot flip between runs
#            of one commit (todo §4 item 16: moments-master's start passed one CI
#            run and failed the next, §1.40). Only this pass is seeded; the other
#            tier 1 passes keep the real Math.random. A seed shows one draw, not
#            a game's worst question: a game whose width depends on the draw is
#            swept on its own (moments-master: §1.40).
#
# The outermost elements past the right edge are named in a FAIL, skipping any
# inside a fixed-position or overflow-clipped ancestor: those cannot scroll the
# page (the footer's links overrun a 320px phone inside a fixed bar).

PHONE_SIZE = (320, 568)
PHONE_FONT_HOSTS = ("fonts.googleapis.com", "fonts.gstatic.com")
# "real" (FONT-FIT, 10 Oct 2026): the phone pass draws every page in KaTeX and the Google faces it asks for, served
# from scripts/fonts/. "fallback" is the old measure (Google Fonts blocked), kept for comparison: --phone-fonts.
PHONE_FONTS = "real"

# Resolves when the page has settled enough to measure; bounded at 8s inside the
# page so a font that never arrives cannot hold the run.
PHONE_SETTLE = r"""
async () => {
  const settle = (async () => {
    if (document.readyState !== 'complete') {
      await new Promise(function (r) { window.addEventListener('load', r, { once: true }); });
    }
    const wantsKatex = Array.prototype.some.call(document.scripts,
      function (s) { return /katex/i.test(s.src || ''); });
    while (wantsKatex && typeof window.katex === 'undefined') {
      await new Promise(function (r) { setTimeout(r, 25); });
    }
    await document.fonts.ready;
    await new Promise(function (r) {
      requestAnimationFrame(function () { requestAnimationFrame(r); });
    });
    return true;
  })();
  return Promise.race([settle, new Promise(function (r) { setTimeout(function () { r(false); }, 8000); })]);
}
"""

# Added to the phone pass's contexts before any other init script, so it runs before
# every page script, in every frame. See "seed" above.
PHONE_SEED = r"""
(() => {
  let h = 0x811c9dc5;
  const p = location.pathname;
  for (let i = 0; i < p.length; i++) {
    h ^= p.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  let s = h;
  Math.random = function () {
    s = (s + 0x6D2B79F5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
})();
"""

PHONE_INIT = r"""
(() => {
  window.__mfgWidth = function () {
    const vw = window.innerWidth;
    const sw = document.documentElement.scrollWidth;
    const out = [];
    if (sw > vw) {
      const over = function (el) { return el.getBoundingClientRect().right > vw + 0.5; };
      const contained = function (el) {
        for (let a = el; a && a !== document.documentElement; a = a.parentElement) {
          const cs = getComputedStyle(a);
          if (cs.position === 'fixed') return true;
          if (a !== el && cs.overflowX !== 'visible' && !over(a)) return true;
        }
        return false;
      };
      document.querySelectorAll('body *').forEach(function (el) {
        if (out.length >= 3 || !over(el) || !el.getBoundingClientRect().width) return;
        const p = el.parentElement;
        if (p && p !== document.body && over(p)) return;      // outermost only
        if (contained(el)) return;
        const cls = String(el.className && el.className.baseVal !== undefined
                           ? el.className.baseVal : el.className || '').trim().split(/\s+/)[0];
        out.push(el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
                 (cls ? '.' + cls : '') + ' to ' + Math.round(el.getBoundingClientRect().right) + 'px');
      });
    }
    return { sw: sw, vw: vw, culprits: out };
  };
})();
"""


async def phone_settle(page, timeout_ms):
    """Wait for PHONE_SETTLE, following a redirect stub to its target first: a meta
    refresh fires only after load, and location.replace() destroys the context
    PHONE_SETTLE is running in, so both are waited out rather than raced."""
    for _ in range(4):
        try:
            if await page.locator('meta[http-equiv="refresh" i]').count():
                was = urlsplit(page.url).path
                await page.wait_for_url(lambda u: urlsplit(u).path != was, timeout=timeout_ms)
                await page.wait_for_load_state("domcontentloaded")
                continue
            await asyncio.wait_for(page.evaluate(PHONE_SETTLE), timeout=timeout_ms / 1000.0)
            return
        except asyncio.TimeoutError:
            raise
        except Exception as exc:
            if "destroyed" not in str(exc) and "navigat" not in str(exc).lower():
                raise
            await page.wait_for_load_state("domcontentloaded")


def landed_rel(url):
    """The repo path a served URL comes from: /spec-map/ -> spec-map/index.html."""
    path = urlsplit(url).path.lstrip("/")
    return path + "index.html" if path == "" or path.endswith("/") else path


def phone_known():
    """(path, at) -> its tier1_phone_overflow entry."""
    return {(e["path"], e.get("at", "load")): e
            for e in load_config().get("tier1_phone_overflow", [])}


async def phone_width(browser, base, pages, workers, timeout_ms, site_wide=True):
    """One result per page at load and one per game start, at PHONE_SIZE."""
    t_start = time.time()
    known = phone_known()
    w, h = PHONE_SIZE
    size = "%dx%d" % PHONE_SIZE

    async def new_ctx(viewport):
        ctx = await browser.new_context(viewport=viewport) if viewport \
            else await browser.new_context()
        await ctx.add_init_script(PHONE_SEED)
        await ctx.add_init_script(TIER3_INIT)
        await ctx.add_init_script(LEVEL_INIT)
        await ctx.add_init_script(PHONE_INIT)

        async def ws_handler(ws):
            await ws.close()
        await ctx.route_web_socket(lambda url: block_reason(url) is not None, ws_handler)
        return ctx

    contexts = [await new_ctx({"width": w, "height": h}) for _ in range(workers)]
    desktop = await new_ctx(None)
    pool = asyncio.Queue()
    for ctx in contexts:
        pool.put_nowait(ctx)

    judged, loaded, known_hits, notes, redirects = set(), set(), [], [], []

    def judge(label, rel, at, m):
        key = (rel, at)
        judged.add(key)
        entry = known.get(key)
        res = {"label": ("phone:" + label) if at == "load"
               else "phone-start:" + label.split(":", 1)[1],
               "url": "%s [%s%s]" % (rel, size, ", after start" if at == "start" else ""),
               "status": "PASS", "detail": "", "blocked": [], "escaped": [],
               "width": m["sw"]}
        excess = m["sw"] - m["vw"]
        if entry and entry.get("reason") == "unreachable":
            res["status"] = "FAIL"
            res["detail"] = ("stale: recorded as phone start unreachable, but it started "
                             "at %s; remove its tier1_phone_overflow entry" % size)
        elif excess >= 1 and entry:
            known_hits.append((rel, at, m["sw"], entry))
        elif excess >= 1:
            res["status"] = "FAIL"
            res["detail"] = ascii_safe(
                "scrolls sideways at %s%s: %dpx wide (+%d); %s"
                % (size, " after start" if at == "start" else "", m["sw"], excess,
                   "; ".join(m["culprits"]) or "no single element found"))
        elif entry:
            res["status"] = "FAIL"
            res["detail"] = ("stale: recorded at %spx in tier1_phone_overflow (%s), now fits "
                             "at %s; remove the entry" % (entry.get("width"),
                                                          entry.get("todo", ""), size))
        return res

    async def start(page, rec):
        async def ev(expr):
            return await asyncio.wait_for(page.evaluate(expr), timeout=timeout_ms / 1000.0)
        before = len(rec["errs"])
        if (await ev("window.__mfgStats()"))["started"]:
            return True, ["at load"]
        if await ev("window.__mfgLevelControls().length"):
            steps = await ev("window.__mfgLevelPress(0)")
        else:
            steps = ["start"] if await ev("window.__mfgClickStart()") else []
        return await drive_to_start(page, ev, rec, steps, before), steps

    async def starts_on_desktop(rel):
        page = None
        try:
            page, rec = await open_guarded_page(desktop, base, rel, timeout_ms)
            return (await start(page, rec))[0]
        except Exception:
            return False
        finally:
            if page is not None:
                try:
                    await page.close()
                except Exception:
                    pass

    async def one(label, rel):
        """Load, settle and measure one page; start and measure it again if a game."""
        out = []
        ctx = await pool.get()
        page, rec = None, {"blocked": [], "escaped": [], "errs": []}
        try:
            page, rec = await open_guarded_page(ctx, base, rel, timeout_ms,
                                                settle_ms=0, fonts=PHONE_FONTS)

            async def ev(expr):
                return await asyncio.wait_for(page.evaluate(expr), timeout=timeout_ms / 1000.0)
            await phone_settle(page, timeout_ms)
            # A redirect stub (the /schools/ pages, index-original.html) has no layout
            # of its own: what loads is its target, which must be measured as its own
            # page -- asserted after the run.
            landed = landed_rel(page.url)
            if landed != rel:
                redirects.append((rel, landed))
            else:
                out.append(judge(label, rel, "load", await ev("window.__mfgWidth()")))
                loaded.add(rel)
            if label.startswith("game:") and rel in loaded:
                started, steps = await start(page, rec)
                if started:
                    await phone_settle(page, timeout_ms)
                    out.append(judge(label, rel, "start", await ev("window.__mfgWidth()")))
                else:
                    out.append((label, rel, steps))     # settled below, off the pool
        except asyncio.TimeoutError:
            out.append({"label": "phone:" + label, "url": rel, "status": "FAIL",
                        "detail": "main thread unresponsive at %s" % size,
                        "blocked": [], "escaped": []})
        except Exception as exc:
            out.append({"label": "phone:" + label, "url": rel, "status": "FAIL",
                        "detail": ascii_safe("did not load at %s: %s"
                                             % (size, str(exc).split("\n")[0][:140])),
                        "blocked": [], "escaped": []})
        finally:
            if page is not None:
                try:
                    await page.close()
                except Exception:
                    pass
            pool.put_nowait(ctx)

        for i, r in enumerate(out):
            if isinstance(r, tuple):
                lbl, rl, steps = r
                slug = lbl.split(":", 1)[1]
                key = (rl, "start")
                entry = known.get(key)
                res = {"label": "phone-start:" + slug, "url": "%s [%s, after start]" % (rl, size),
                       "status": "PASS", "detail": "", "blocked": [], "escaped": []}
                if await starts_on_desktop(rl):
                    judged.add(key)
                    if entry and entry.get("reason") == "unreachable":
                        known_hits.append((rl, "start", None, entry))
                    else:
                        res["status"] = "FAIL"
                        res["detail"] = ascii_safe("phone start unreachable: %s (%s)"
                                                   % (slug, " > ".join(steps) or "no control"))
                else:
                    notes.append("%s: starts at neither %s nor desktop size by this method; "
                                 "start not measured" % (slug, size))
                out[i] = res
        if not out:
            out.append({"label": "phone:" + label, "url": rel, "status": "PASS",
                        "detail": "redirect stub", "blocked": [], "escaped": []})
        out[0]["blocked"], out[0]["escaped"] = rec["blocked"], rec["escaped"]
        return out

    found = await asyncio.gather(*(one(label, rel) for label, rel, _ in pages))
    results = [r for per_page in found for r in per_page]
    for ctx in contexts + [desktop]:
        await ctx.close()

    # Recorded entries this run should have measured and did not: the page is gone,
    # it is not a game (so has no start), or its start was not reached at any size.
    in_run = {rel for _, rel, _ in pages}
    for (rel, at), entry in sorted(known.items()):
        if (rel, at) in judged:
            continue
        gone = not os.path.isfile(os.path.join(ROOT, rel.replace("/", os.sep)))
        # An entry naming no page belongs to no shard: reported once, where site-wide parts run.
        if (gone and site_wide) or (rel in in_run and rel in loaded):
            results.append({"label": "phone-known:" + rel, "url": "%s [%s]" % (rel, at),
                            "status": "FAIL", "blocked": [], "escaped": [],
                            "detail": "stale: tier1_phone_overflow entry (%s) %s; remove it"
                                      % (at, "names no page" if gone else "was not measured")})

    # Every redirect stub's target must itself be measured, or the stub hides a page
    # from this check. A target outside an --only run is only noted.
    every = {rel for _, rel, _ in build_page_list()}
    for rel, landed in sorted(redirects):
        problem = ("lands on /%s, which is not a page tier 1 loads" % landed
                   if landed not in every
                   else "lands on /%s, which was not measured" % landed
                   if landed in in_run and landed not in loaded else "")
        if problem:
            results.append({"label": "phone-redirect:" + rel, "url": rel, "status": "FAIL",
                            "detail": "redirect stub " + problem,
                            "blocked": [], "escaped": []})

    n_start = sum(1 for r in results if r["label"].startswith("phone-start:"))
    n_measured = sum(1 for _, landed in redirects if landed in loaded)
    print("\n  phone width (%s, %s): %d pages, %d game starts, %.0fs; "
          "%d redirect stubs, %d with their target measured; %d known overflow(s)"
          % (size, "real fonts, pinned" if PHONE_FONTS == "real" else "web fonts blocked", len(pages), n_start,
             time.time() - t_start, len(redirects), n_measured, len(known_hits)))
    for res in results:
        if res["status"] != "PASS":
            print("  %-5s %-34s %s" % (res["status"], res["label"], res["detail"]))
    for rel, at, sw, entry in sorted(known_hits, key=lambda k: (k[0], k[1])):
        print("  known %-44s %-5s %s  (recorded %s; %s)"
              % (rel, at, "unreachable" if sw is None else "%dpx" % sw,
                 entry.get("reason") if entry.get("reason") == "unreachable"
                 else "%spx" % entry.get("width"), entry.get("todo", "")))
    for n in notes:
        print("  note  " + n)
    for rel, landed in sorted(redirects):
        print("  note  %s redirects to /%s; not measured itself%s"
              % (rel, landed, "" if landed in loaded else " (target outside this run)"
                 if landed not in in_run else ""))
    return results


# ---------------------------------------------------------------------------
# Tier 3 -- play every game
# ---------------------------------------------------------------------------
#
# Tier 1 proves a page loads. It says nothing about what happens on the second
# question, which is exactly where modular-battle froze: its parse error was
# fixed, and behind it sat a rejection-sampling loop that hung the tab on ~25%
# of questions. A page-load check can never see that, because question 1 was
# usually fine.
#
# So tier 3 plays. For each game it finds the answer options, clicks one,
# waits for the question to change, and repeats. It asserts the things that are
# true of every multiple-choice question regardless of topic:
#
#   * options are actually rendered            (a dead bank renders none)
#   * there are at least two of them           (nothing to choose is not a question)
#   * no two options are the same              (Trig Worms shipped -5.1 twice)
#   * the click is accepted and the game moves (a stuck question is unplayable)
#   * the main thread still answers            (the hang class)
#   * nothing new appears in the console       (a mid-play throw)
#
# What it deliberately does NOT do is check whether the maths is right. Clicking
# an option and seeing the game move on proves the machinery runs, not that the
# marked answer is true. That is tier 4, it needs a per-game answer key, and it
# is the tier that would have caught es_gcse_005.
#
# UNSUPPORTED IS NOT A FAILURE
# ----------------------------
# Tier 3 drives multiple-choice games. A drag game, a keypad, a canvas or a
# free-text entry has no option group to click, and reporting those as broken
# would be a lie that costs the checker its credibility -- and a checker nobody
# trusts is worse than no checker. Those games come back UNSUPPORTED, are
# listed by name at the end of the run, and never fail it. Recording one in
# scripts/checker-allowlist.json under "tier3_exceptions" is how you say the
# classification has been read and is correct.
#
# HOW AN OPTION IS RECOGNISED
# ---------------------------
# Not by class name or id -- the 94 games do not agree on either. 27 use
# id="options", 8 use a class containing "option", and 60 use neither. It is
# done by behaviour instead: an element is a candidate if it is visible and has
# a click handler, found either as an `onclick` property (which is how
# index-laws, modular-battle, trig-worms and suvat bind) or through
# addEventListener (angle-ace, matrix-crunch), which the init script wraps
# before any page script runs. Candidates are then grouped by their parent
# element, and the largest same-tag group of two or more is the option group.
#
# Grouping is by parent alone, never by parent+class: prime-or-composite's two
# buttons are `ans-prime` and `ans-composite` and a class-aware key splits the
# pair into two groups of one, which then reads as "only one option".
#
# HOW AN OPTION IS IDENTIFIED (for the duplicate check)
# ----------------------------------------------------
# In the site's own order of preference, which is canon: `dataset.val` first,
# because that is where tile identity belongs and suvat moved its matching there
# when KaTeX started rewriting textContent underneath it; then the KaTeX
# `<annotation encoding="application/x-tex">`, which is the source TeX; and only
# then the rendered text, with the duplicated `.katex-mathml` subtree stripped
# so a KaTeX option does not read as its own content twice over.
#
# TIMERS ARE NOT THROTTLED HERE
# -----------------------------
# docs/game-integrity-2026-09-21.md warns that an automation tab reports
# document.hidden, so timers throttle to ~1.5/sec and a poll-based driver
# stalls, and recommends draining the game's own setTimeout callbacks by hand.
# That is true of the Chrome-extension automation tab. It is NOT true of
# headless Playwright: measured here, document.hidden is false and three
# chained 200ms timeouts complete in ~620ms, which is full speed. So this
# driver waits on the game's real timers rather than reaching into them, which
# keeps it honest about the delays a student actually sits through.

TIER3_INIT = r"""
(() => {
  // Record every element that takes a click listener, before any page script runs.
  // The onclick-property bindings do not come through here; they are read directly
  // off the element at probe time.
  window.__mfgClicky = new WeakSet();
  const origAdd = EventTarget.prototype.addEventListener;
  EventTarget.prototype.addEventListener = function (type, fn, opts) {
    if (type === 'click' && this && this.nodeType === 1) {
      try { window.__mfgClicky.add(this); } catch (e) { /* cross-realm node */ }
    }
    return origAdd.call(this, type, fn, opts);
  };

  // Every game already narrates itself. 94 of the 95 game folders call
  // mfg('question_answered', {question_index: n}), 94 call mfg('game_completed'),
  // and docs/rules/analytics.md is the contract for both. That is a far better
  // progress signal than watching the DOM for a change, because "the options are
  // different now" is simply false for a binary game: prime-or-composite renders
  // the same two buttons, PRIME and COMPOSITE, for every question it ever asks,
  // so an option-diff driver reads a game working perfectly as a game stuck on
  // question 1.
  //
  // mfg is captured through an accessor rather than by wrapping a function,
  // because analytics.js (and serve-stubbed.py's no-op version of it) ASSIGNS
  // window.mfg long after this init script has run. The setter keeps whatever
  // the page assigns and still delegates to it, so the page's own behaviour is
  // unchanged and nothing here suppresses a real call -- the network guard, not
  // this, is what stops an event reaching the sheet.
  window.__mfgEvents = [];
  let _mfgReal = null;
  try {
    Object.defineProperty(window, 'mfg', {
      configurable: true,
      get: function () {
        return function () {
          try {
            window.__mfgEvents.push({
              e: arguments[0],
              i: (arguments[1] && arguments[1].question_index)
            });
          } catch (err) { /* never let bookkeeping break the game */ }
          if (typeof _mfgReal === 'function') {
            try { return _mfgReal.apply(this, arguments); } catch (err) {}
          }
        };
      },
      set: function (v) { _mfgReal = v; }
    });
  } catch (err) { /* a page that defines mfg non-configurably keeps its own */ }

  window.__mfgStats = function () {
    let started = 0, answered = 0, completed = 0;
    (window.__mfgEvents || []).forEach(function (r) {
      if (r.e === 'game_started') started++;
      else if (r.e === 'question_answered') answered++;
      else if (r.e === 'game_completed') completed++;
    });
    return { started: started, answered: answered, completed: completed };
  };

  const CHROME_ID = ['a11yToggle'];
  const CHROME_TEXT = [
    'back to games', 'all games', 'leaderboard', 'leaderboards', 'about', 'privacy',
    'feedback', 'contact', 'buy me a coffee', 'home', 'skip', 'aa', 'share',
    'submit score', 'submit', 'close', 'how to play', 'instructions', 'help'
  ];
  // Controls that mean the run is over rather than that a question is waiting.
  const END_TEXT = ['play again', 'play again?', 'restart', 'try again', 'again',
                    'new game', 'start again', 'back to start'];

  function visible(el) {
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return false;
    const cs = getComputedStyle(el);
    return cs.display !== 'none' && cs.visibility !== 'hidden' && cs.opacity !== '0';
  }

  function textOf(el) {
    return (el.textContent || '').trim().replace(/\s+/g, ' ');
  }

  function isChrome(el) {
    if (CHROME_ID.indexOf(el.id) !== -1) return true;
    if (el.closest('header, footer, nav')) return true;
    const t = textOf(el).toLowerCase();
    if (CHROME_TEXT.indexOf(t) !== -1) return true;
    // A link that leaves the page is chrome, never an answer.
    if (el.tagName === 'A') {
      const h = el.getAttribute('href') || '';
      if (h && h !== '#' && !h.startsWith('#')) return true;
    }
    return false;
  }

  // Option identity, in the site's own order of preference. See canon:
  // never mark by re-parsing a displayed value.
  window.__mfgOptKey = function (el) {
    if (el.dataset && el.dataset.val !== undefined && el.dataset.val !== '') {
      return 'v:' + el.dataset.val;
    }
    const ann = el.querySelector('annotation[encoding="application/x-tex"]');
    if (ann) return 'x:' + (ann.textContent || '').trim();
    const c = el.cloneNode(true);
    c.querySelectorAll('.katex-mathml').forEach(function (n) { n.remove(); });
    return 't:' + (c.textContent || '').trim().replace(/\s+/g, ' ');
  };

  function candidates() {
    const out = [];
    document.querySelectorAll('*').forEach(function (el) {
      const clicky = (typeof el.onclick === 'function') || window.__mfgClicky.has(el);
      if (!clicky) return;
      if (!visible(el)) return;
      if (isChrome(el)) return;
      if (el.disabled) return;
      out.push(el);
    });
    return out;
  }

  // The option group is the largest set of same-tag candidates sharing a parent.
  // Parent alone -- adding the class name splits prime-or-composite's
  // ans-prime / ans-composite pair into two groups of one.
  window.__mfgProbe = function (skip) {
    // skip: elements left out before the groups are compared (LEVEL_INIT's level controls)
    const cands = candidates().filter(function (e) { return !skip || !skip.has(e); });
    const byParent = new Map();
    cands.forEach(function (el) {
      const p = el.parentElement;
      if (!p) return;
      const key = p;
      if (!byParent.has(key)) byParent.set(key, []);
      byParent.get(key).push(el);
    });

    let best = null;
    byParent.forEach(function (els) {
      const tag = els[0].tagName;
      const same = els.filter(function (e) { return e.tagName === tag; });
      if (same.length < 2) return;
      if (!best || same.length > best.length) best = same;
    });

    window.__mfgGroup = best || [];

    const endBtn = cands.filter(function (e) {
      return END_TEXT.indexOf(textOf(e).toLowerCase()) !== -1;
    });

    return {
      n: window.__mfgGroup.length,
      keys: window.__mfgGroup.map(window.__mfgOptKey),
      texts: window.__mfgGroup.map(function (e) { return textOf(e).slice(0, 40); }),
      parent: best && best[0].parentElement
        ? (best[0].parentElement.id || String(best[0].parentElement.className).slice(0, 40) || best[0].parentElement.tagName)
        : '',
      hasNext: !!document.querySelector('.maffs-next'),
      atEnd: endBtn.length > 0 && (!best || best.length === 0),
      candidates: cands.length
    };
  };

  // seven-bridges builds its options as SVG nodes, and an SVGElement has no
  // .click() in Chromium -- the driver died with "g[i].click is not a function"
  // on four runs before this fallback existed. A dispatched MouseEvent reaches
  // the same listeners.
  function fire(el) {
    if (typeof el.click === 'function') { el.click(); return; }
    el.dispatchEvent(new MouseEvent('click', {
      bubbles: true, cancelable: true, view: window
    }));
  }

  window.__mfgClickOpt = function (i) {
    const g = window.__mfgGroup || [];
    if (!g[i]) return false;
    fire(g[i]);
    return true;
  };

  // The control that submits an answer the student has BUILT rather than
  // picked. prime-factorisation puts 2, 3, 5, 7, 11, 13 on screen and expects
  // several presses and then a submit; expectation-station fills a table from a
  // tile bank and then presses "Check Table". One click into either of those is
  // not a wrong answer, it is an unfinished one, and nothing is marked.
  const SUBMIT_RE = /^(check|submit|answer|enter|go|calculate|confirm|done|finish)\b/;

  window.__mfgClickSubmit = function () {
    const grp = window.__mfgGroup || [];
    let hit = null;
    candidates().forEach(function (c) {
      if (hit || grp.indexOf(c) !== -1) return;
      const t = textOf(c).toLowerCase();
      if (END_TEXT.indexOf(t) !== -1) return;
      if (SUBMIT_RE.test(t)) hit = c;
    });
    if (!hit) return '';
    const label = textOf(hit).slice(0, 24);
    fire(hit);
    return label;
  };

  // Not every question is a row of buttons. suvat is two-phase -- pick the
  // equation from a choice group, then TYPE the value -- so a driver that only
  // clicks gets one phase in and then reports a game Jon plays regularly as
  // dead. Its question_answered does not fire until the typed phase is marked.
  function typeableInputs() {
    const out = [];
    document.querySelectorAll('input, [contenteditable="true"]').forEach(function (el) {
      // MaffsKeypad's box is read-only with inputmode="none" on touch, and the student's keys still type into it (KEYPAD-LAST).
      const keypad = el.readOnly && el.getAttribute('inputmode') === 'none';
      if (el.disabled || (el.readOnly && !keypad) || !visible(el)) return;
      const t = (el.getAttribute('type') || 'text').toLowerCase();
      if (el.tagName === 'INPUT' && ['text', 'number', 'tel', ''].indexOf(t) === -1) return;
      out.push(el);
    });
    return out;
  }

  window.__mfgHasInput = function () { return typeableInputs().length > 0; };

  // What else is on the page that a click-and-type driver cannot work. Used to
  // tell "this game is broken" apart from "this game is not the shape tier 3
  // drives" -- the second must never be reported as a failure.
  window.__mfgModalities = function () {
    const vis = function (sel) {
      return [...document.querySelectorAll(sel)].filter(visible).length;
    };
    return {
      canvas: vis('canvas'),
      range: vis('input[type="range"]'),
      draggable: vis('[draggable="true"]'),
      svg: vis('svg'),
      inputs: typeableInputs().length
    };
  };

  window.__mfgTypeAnswer = function (value) {
    const els = typeableInputs();
    if (!els.length) return '';
    const el = els[0];
    if (el.tagName === 'INPUT') {
      el.focus();
      el.value = String(value);
      el.dispatchEvent(new Event('input', { bubbles: true }));
      el.dispatchEvent(new Event('change', { bubbles: true }));
    } else {
      el.focus();
      el.textContent = String(value);
      el.dispatchEvent(new Event('input', { bubbles: true }));
    }
    // Submit the way the game expects: its own button if it has one, otherwise
    // Enter, which several of these games bind instead.
    const submitted = window.__mfgClickSubmit();
    if (submitted) return 'button:' + submitted;
    ['keydown', 'keypress', 'keyup'].forEach(function (type) {
      el.dispatchEvent(new KeyboardEvent(type, {
        key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true
      }));
    });
    const form = el.closest('form');
    if (form) { try { form.requestSubmit ? form.requestSubmit() : form.submit(); } catch (e) {} }
    return 'enter';
  };

  // The control that carries on after an answer has been marked.
  //
  // canon 7.6's `.maffs-next` is the one to press where it exists, but only a
  // handful of games are on it. The rest hand-rolled the same idea years
  // earlier and their button says whatever the author felt like: angle-ace
  // renders `<button class="next-btn" onclick="closeSol()">Got it -- next
  // question</button>` and does not auto-advance from a wrong answer at all,
  // so a driver that waits for the question to change on its own sits there
  // until it times out and calls a perfectly good game broken.
  //
  // Members of the current option group are excluded, so an answer that happens
  // to read "next" is never mistaken for the continue control, and END_TEXT is
  // excluded so "play again" does not restart a finished run.
  const CONTINUE_RE = /^(got it|next|continue|carry on|onward|ok|okay)\b/;

  window.__mfgClickContinue = function () {
    const mn = document.querySelector('.maffs-next');
    if (mn) { mn.click(); return 'maffs-next'; }
    const grp = window.__mfgGroup || [];
    let hit = null;
    candidates().forEach(function (el) {
      if (hit || grp.indexOf(el) !== -1) return;
      const t = textOf(el).toLowerCase();
      if (END_TEXT.indexOf(t) !== -1) return;
      if (CONTINUE_RE.test(t) || t.indexOf('next question') !== -1) hit = el;
    });
    if (!hit) return '';
    const label = textOf(hit).slice(0, 30);
    hit.click();
    return label;
  };

  // The control that begins the NEXT run once this one is over (RUN-START, 23 Dec 2026): "Play again", "Next puzzle",
  // "New game". Pressed after the run has ended, to see whether a second run says it began. A start control on a title
  // screen is not this (the page has already started); neither is a link to another page or the site chrome.
  const AGAIN_RE = /^(play again|play again\?|again|try again|start again|new game|new puzzle|next puzzle|next game|another (game|go|puzzle)|restart|replay|play (once )?more|go again|one more)\b/;

  window.__mfgClickEnd = function () {
    let hit = null;
    candidates().forEach(function (el) {
      if (hit || isChrome(el)) return;
      if (el.tagName === 'A' && el.getAttribute('href') && !/^(#|javascript:)/i.test(el.getAttribute('href')) &&
          new URL(el.href, location.href).pathname !== location.pathname) return;
      if (AGAIN_RE.test(textOf(el).toLowerCase())) hit = el;
    });
    if (!hit) return '';
    const label = textOf(hit).slice(0, 30);
    hit.click();
    return label;
  };

  // A start control, for games that open on a title screen rather than a question.
  //
  // A visible start control has to be pressed BEFORE anything is read as an
  // option group, not only when no group was found. angle-ace opens on a title
  // screen holding both a #levelSelect pair (Year 6 / GCSE, whose handlers only
  // set a variable) and a separate "Start" button. Take the largest clickable
  // group on that screen and you answer the level picker, wait the full advance
  // window for a question that was never coming, and report a working game as
  // broken -- which is exactly what the first run of this tier did.
  //
  // END_TEXT is excluded deliberately: "Play again" matches /^play\b/, so
  // without that guard the driver would restart a finished game instead of
  // stopping, and every short game would report the full question count.
  // Matched on id and class as well as text, because the text is often the
  // game's own joke: spot-the-muppet's start button reads "Spot the Muppets"
  // and no word list will ever catch that, while its id is plainly `startBtn`
  // and its class `start-btn`. The markup says what the button IS; the label
  // says what the author thought was funny.
  function startEls() {
    const words = ['start', 'start game', 'play', 'begin', "let's go", 'go'];
    const els = [];
    document.querySelectorAll('button, a, [role="button"]').forEach(function (el) {
      if (!visible(el)) return;
      // A link to another page is never this game's start: the Core Maths papers' "Play Fermi Lab" signpost
      // reads "Play ..." and took the driver away from the game (F1 batch 7, 8 Oct 2026).
      if (el.tagName === 'A' && el.getAttribute('href') && !/^(#|javascript:)/i.test(el.getAttribute('href')) &&
          new URL(el.href, location.href).pathname !== location.pathname) return;
      const t = (el.textContent || '').trim().toLowerCase().replace(/\s+/g, ' ');
      if (END_TEXT.indexOf(t) !== -1) return;
      const marker = (el.id + ' ' + String(el.className || '')).toLowerCase();
      if (/\bstart|start-?btn|btn-?start/.test(marker)) { els.push(el); return; }
      if (words.indexOf(t) !== -1 || /^start\b/.test(t) || /^play\b/.test(t)) els.push(el);
    });
    return els;
  }

  window.__mfgHasStart = function () { return startEls().length > 0; };
  window.__mfgStartEls = function () { return startEls(); };   // read by measure-phone-fit.py's start-screen report

  window.__mfgClickStart = function () {
    const els = startEls();
    if (!els.length) return false;
    els[0].click();
    return true;
  };
})();
"""


def ascii_safe(text):
    """Printable on a Windows console, which is cp1252 and raises on an arrow.

    Tier 3 is the first tier that prints text taken off the page, and maths
    options are full of characters cp1252 has no room for: angle-ace's level
    names carry U+2192, degree signs and superscripts are everywhere, and the
    first debug run of this driver died on `print` rather than on anything to do
    with the site. A checker that crashes while reporting a real failure is
    worse than one that never found it.
    """
    return str(text).encode("ascii", "replace").decode("ascii")


# KaTeX the game cannot parse (contract KATEX-ERRORS, 23 Nov 2026). Every game renders with throwOnError:false, so a
# LaTeX mistake shows the student red raw source and throws nothing a console watch could see. Every tier 3 context
# carries bank_common.KATEX_HOOK_INIT, which parses each string handed to katex.render/renderToString again with the
# same options and throwOnError:true, recording each failure without changing what the page shows. A run whose game
# handed KaTeX a string it cannot parse FAILS, naming the game, the string and KaTeX's message, whether or not the
# run could otherwise be driven (a string rendered on load counts as much as one in question 7). Known failures, each
# with its reason, are "tier3_katex_known" in scripts/checker-allowlist.json: reported, never failed. One that does not
# recur is listed by the run (as met or not), never failed: a game change can move a string off the ten questions.
#
# A gate is repeatable (canon 7.8.4): tier 3 fixes Math.random in every context with PHONE_SEED, tier 1's phone-pass
# seed (mulberry32 from the page's path), so each run plays the same questions in the same order. --tier3-random
# leaves Math.random alone, for a local sweep of fresh draws (never in CI).


def tier3_katex_known():
    """{(slug, tex): reason}, from scripts/checker-allowlist.json."""
    return {(e.get("slug", ""), e.get("tex", "")): e.get("reason", "")
            for e in load_config().get("tier3_katex_known", [])}


def katex_verdict(slug, errors, known):
    """(new, known_hit): the KaTeX parse failures a run recorded, split into those no entry allows and those it does."""
    new, hit = [], []
    for e in errors or []:
        (hit if (slug, e.get("tex", "")) in known else new).append(e)
    return new, hit


def katex_detail(errors):
    e = errors[0]
    more = " (and %d more)" % (len(errors) - 1) if len(errors) > 1 else ""
    return ascii_safe("KaTeX cannot parse %s%r: %s%s" % ("display " if e.get("display") else "", e.get("tex", "")[:90],
                                                         e.get("message", "")[:150], more))


def tier3_exceptions():
    """slug -> reason, from scripts/checker-allowlist.json."""
    data = load_config()
    out = {}
    for e in data.get("tier3_exceptions", []):
        out[e.get("slug", "")] = e.get("reason", "")
    return out


async def play_one(context, base, label, rel, query, live, timeout_ms, n_questions,
                   advance_ms, katex_known=None):
    """Drive one game through n_questions and report what happened."""
    slug = label.split(":", 1)[-1]
    blocked, escaped, console_errs, page_errs = [], [], [], []

    page = await context.new_page()
    ext_failed = []     # external resources that never arrived: the network's, not the game's (FLAKE-CONN-CLOSED)

    def on_console(m):
        """Chromium's "Failed to load resource: net::ERR_..." names no URL; the message's location does. A resource
        fetched from outside this machine (a CDN) that does not arrive is the network's, not the game's: tier 1 reports
        it as a WARN naming the URL, and so does this tier. One fetched from the local server is the game's, and fails
        as before, now naming the URL."""
        if m.type != "error":
            return
        where = ((m.location or {}).get("url") or "") if m.text.startswith("Failed to load resource") else ""
        if where and host_of(where) not in LOCAL_HOSTS and not is_write_host(where):
            ext_failed.append("%s (%s)" % (m.text, where))
        else:
            console_errs.append(m.text + (" (%s)" % where if where else ""))

    page.on("console", on_console)
    page.on("pageerror", lambda e: page_errs.append(str(e)))
    page.on("requestfinished",
            lambda r: escaped.append(r.url) if is_write_host(r.url) else None)

    async def route_handler(route):
        url = route.request.url
        if block_reason(url):
            blocked.append(url)
            try:
                await route.abort()
            except Exception:
                pass
        else:
            await pass_or_pin(route, live, lambda u: ext_failed.append("no pinned copy of %s" % u))

    await page.route("**/*", route_handler)

    # TIER3_INIT is added once per context, in tier3() -- not here. Contexts are
    # pooled and reused across jobs, and add_init_script appends, so adding it
    # per page stacks another copy on every run through the pool.

    sep = "&" if "?" in query else "?"
    cb = "%scb=%d%d" % (sep, int(time.time() * 1000), random.randint(1000, 9999))
    url = base + "/" + rel + query + cb

    res = {"label": label, "url": rel + query, "status": "PASS", "detail": "",
           "played": 0, "warns": [], "blocked": blocked, "escaped": escaped}

    async def alive():
        """False if the main thread has stopped answering."""
        try:
            await asyncio.wait_for(page.evaluate("1 + 1"), timeout=timeout_ms / 1000.0)
            return True
        except Exception:
            return False

    def fail(detail):
        res["status"], res["detail"] = "FAIL", detail

    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
        await page.wait_for_timeout(800)
        if not await alive():
            fail("main thread unresponsive on load (probable infinite loop)")
            raise _Done()

        # Getting to question 1. A game may open straight on a question, on a
        # title screen with a Start button, or on a screen that wants a choice
        # made first -- angle-ace has a Year 6 / GCSE level pair AND a separate
        # Start, and chart-interrogator opens on a grid of chart types. Rather
        # than special-case each, press the most student-like thing available
        # and let the game say when it has begun: `game_started` is the signal,
        # not a guess about the markup.
        for _ in range(4):
            if (await page.evaluate("window.__mfgStats()"))["started"]:
                break
            if await page.evaluate("window.__mfgHasStart()"):
                await page.evaluate("window.__mfgClickStart()")
            elif (await page.evaluate("window.__mfgProbe()"))["n"] >= 2:
                # A setup screen's group is a menu, not a question. Take the
                # first entry and look for the Start control again next pass.
                await page.evaluate("window.__mfgClickOpt(0)")
            else:
                break
            await page.wait_for_timeout(700)

        # Last resort for a game with no visible control we recognise.
        if not (await page.evaluate("window.__mfgStats()"))["started"]:
            try:
                await page.evaluate(
                    "typeof window.startGame === 'function' && window.startGame()")
                await page.wait_for_timeout(700)
            except Exception:
                pass

        probe = await page.evaluate("window.__mfgProbe()")
        if probe["n"] < 2:
            try:
                await page.evaluate(
                    "typeof window.startGame === 'function' && window.startGame()")
                await page.wait_for_timeout(700)
                probe = await page.evaluate("window.__mfgProbe()")
            except Exception:
                pass

        async def undrivable(where):
            """Say why this game is not tier 3's shape, rather than calling it broken.

            The difference between UNSUPPORTED and FAIL is the whole credibility
            of this tier. A drag game, a canvas, a slider or a free-text box is
            not a defect, and the first full run of this driver reported 118 of
            them as failures -- which is precisely the kind of noise that gets a
            checker ignored, and then the one real failure in it goes with them.
            """
            m = await page.evaluate("window.__mfgModalities()")
            bits = [k for k in ("canvas", "range", "draggable", "inputs") if m.get(k)]
            res["status"] = "UNSUPPORTED"
            res["detail"] = ("%s; page has %s"
                             % (where, ", ".join(bits) if bits else "no input it knows"))
            raise _Done()

        if probe["n"] < 2 and not await page.evaluate("window.__mfgHasInput()"):
            await undrivable("no option group found after starting (%d clickable "
                             "candidates)" % probe["candidates"])

        seen_console = 0
        for q in range(n_questions):
            stats = await page.evaluate("window.__mfgStats()")
            marked_before = stats["answered"]
            before = list(probe["keys"])

            # Answer by whatever this question offers. A game can change shape
            # between phases -- suvat picks an equation from a group and then
            # wants the value typed -- so the choice is made per question, not
            # once per game.
            if probe["n"] >= 2:
                keys = probe["keys"]
                dupes = [k for k in set(keys)
                         if keys.count(k) > 1 and k not in ("t:", "v:", "x:")]
                if dupes and not res["warns"]:
                    # A WARN, not a FAIL, and the reason is expectation-station.
                    # Its stage 1 is a TILE BANK feeding several blanks, not four
                    # options with one right answer, so a repeat is authored on
                    # purpose: es_gcse_001 ships ['0.25','0.25','0.50','0.10']
                    # because two cells of its table are both 0.25, and
                    # es_gcse_003 ships '1/3' twice for the same reason.
                    # A repeat in a pick-one group IS a real defect -- Trig Worms
                    # shipped -5.1 twice -- but nothing here can reliably tell
                    # the two apart, so it is reported for a person to judge
                    # rather than used to fail a build.
                    shown = ", ".join(sorted(probe["texts"]))
                    res["warns"].append(ascii_safe(
                        "question %d showed the same option twice (%s) -- options: "
                        "%s. Real defect in a pick-one group; expected in a tile "
                        "bank." % (q + 1, dupes[0][:40], shown[:110])))
                if not await page.evaluate("(i) => window.__mfgClickOpt(i)", 0):
                    fail("question %d: the option could not be clicked" % (q + 1))
                    break
            elif await page.evaluate("window.__mfgHasInput()"):
                await page.evaluate("(v) => window.__mfgTypeAnswer(v)", "1")
            else:
                await undrivable("question %d offered neither options nor a "
                                 "typed answer (after %d played)"
                                 % (q + 1, res["played"]))

            # Two separate things have to happen, and they fail in different
            # ways, so they are waited for and reported separately.
            #
            # Stage 1 -- was the answer MARKED? The game says so itself, by
            # firing question_answered. If that never comes, the click reached
            # nothing: this is the es_gcse_005 shape, where a student picks the
            # right tile and the game refuses it.
            #
            # Stage 2 -- did the NEXT question render? A correct answer keeps
            # whatever brisk delay the game already had and advances on its own.
            # A wrong one waits for the student: canon 7.6 games show the `Next`
            # control, and the older hand-rolled ones do the same with a button
            # of their own. Press it: a wrong answer's Next waits for the
            # student with no timer (NEXT-NO-FALLBACK, #937), so nothing moves
            # the question on but the press.
            async def settle(stage, test):
                waited, step = 0, 250
                while waited < advance_ms:
                    await page.wait_for_timeout(step)
                    waited += step
                    if not await alive():
                        fail("question %d froze the main thread after a click "
                             "(probable infinite loop)" % (q + 1))
                        raise _Done()
                    if await test():
                        return True
                    if stage == 2:
                        await page.evaluate("window.__mfgClickContinue()")
                return False

            async def was_marked():
                s = await page.evaluate("window.__mfgStats()")
                if s["completed"]:
                    return True
                if s["answered"] > marked_before:
                    return True
                # The one game that narrates nothing still has a DOM to watch.
                p = await page.evaluate("window.__mfgProbe()")
                return p["atEnd"] or (p["n"] >= 2 and p["keys"] != before)

            if not await settle(1, was_marked):
                # Picking from the group may only have been half the question.
                # suvat's phase 1 chooses the equation and phase 2 wants the
                # value typed, and it does not fire question_answered until the
                # typed phase is marked -- so try that before concluding
                # anything, and only then decide between "not our shape" and
                # "genuinely unresponsive".
                got = False

                # An answer may be BUILT rather than picked -- several presses
                # and then a submit. One click into prime-factorisation's
                # 2/3/5/7/11/13 row is an unfinished answer, not a wrong one,
                # and nothing is marked until "Check" is pressed.
                if await page.evaluate("window.__mfgClickSubmit()"):
                    got = await settle(1, was_marked)
                if not got:
                    for extra in (1, 2):
                        await page.evaluate("(i) => window.__mfgClickOpt(i)", extra)
                    if await page.evaluate("window.__mfgClickSubmit()"):
                        got = await settle(1, was_marked)
                if not got and await page.evaluate("window.__mfgHasInput()"):
                    await page.evaluate("(v) => window.__mfgTypeAnswer(v)", "1")
                    got = await settle(1, was_marked)

                if not got:
                    # An unanswerable question is a COVERAGE limit, not a
                    # verdict -- even when earlier questions in the same run
                    # went through.
                    #
                    # The tempting rule is "it took two answers and then stopped,
                    # so it is broken". It is wrong, and better-value and
                    # spot-the-muppet are why: both answer question 1, advance
                    # cleanly, and then present a second phase of the same
                    # question that this driver has no way to complete. Calling
                    # either of them broken would be a false accusation against a
                    # working game, which is the one thing this tier must not do.
                    #
                    # So the run is recorded for what it was: N questions driven,
                    # then a shape we could not drive. The UNSUPPORTED list is
                    # the coverage ledger, it is meant to be read and recorded in
                    # checker-allowlist.json, and once a game is recorded there a
                    # game NEWLY arriving on the list is itself the signal -- the
                    # run prints which entries are unrecorded.
                    await undrivable(
                        "drove %d question(s), then question %d was never marked "
                        "by a click, a submit or a typed answer"
                        % (res["played"], q + 1))

            ended = False

            async def next_ready():
                nonlocal probe, ended
                s = await page.evaluate("window.__mfgStats()")
                probe = await page.evaluate("window.__mfgProbe()")
                if s["completed"] or probe["atEnd"]:
                    ended = True
                    return True
                return probe["n"] >= 2 and probe["keys"] != before

            if not await settle(2, next_ready):
                # A binary game reuses the same two buttons for every question,
                # so identical keys here are not evidence of a stall -- the
                # answer was marked, and that is the question turning over.
                probe = await page.evaluate("window.__mfgProbe()")
                if probe["n"] < 2 and not await page.evaluate("window.__mfgHasInput()"):
                    # Also coverage, not a verdict: the answer WAS marked, so
                    # the game is working; what came next is a screen this
                    # driver has no move for.
                    await undrivable(
                        "question %d was marked, then nothing this driver can "
                        "answer appeared within %dms" % (q + 1, advance_ms))

            real = [t for t in console_errs if not is_guard_noise(t, blocked)]
            real += [t for t in page_errs if not is_guard_noise(t, blocked)]
            if len(real) > seen_console:
                fail(ascii_safe("question %d threw: %s" % (q + 1, real[seen_console][:150])))
                break
            seen_console = len(real)

            res["played"] = q + 1
            if ended:
                res["detail"] = "game ended after %d question(s)" % res["played"]
                try:
                    state, why = await second_run_probe(page, advance_ms)
                except Exception as exc:
                    state, why = "none", "probe error: " + str(exc).split("\n")[0][:80]
                res["second_run"] = state
                if state == "fail":
                    fail(ascii_safe("RUN-START: " + why))
                break

    except _Done:
        pass
    except Exception as exc:
        msg = str(exc).split("\n")[0]
        if res["status"] == "PASS":
            # A crashed renderer is the game's verdict, not the driver's.
            # Restoring 1a407fe's `while (choices.size < 4)` to modular-battle
            # does not hang politely enough for the watchdog to notice: the loop
            # allocates until Chromium kills the tab, and Playwright surfaces
            # that as "Target crashed". Reporting it as a driver error would put
            # the blame on the checker for the one bug this tier exists to find.
            low = msg.lower()
            if "target crashed" in low or "target closed" in low:
                fail("the page crashed the browser tab while being played "
                     "(runaway loop or allocation) -- %d question(s) in"
                     % res["played"])
            else:
                fail(ascii_safe("driver error: " + msg[:150]))

    # KaTeX it could not parse, recorded by KATEX_HOOK_INIT (see tier3_katex_known): a FAIL whatever else happened.
    try:
        kx = await page.evaluate("() => window.__mfgKatexErrors || []")
    except Exception:
        kx = []
    new_kx, known_kx = katex_verdict(slug, kx, katex_known or {})
    res["katex_errors"], res["katex_known"] = new_kx, known_kx
    if new_kx:
        before = res["detail"] if res["status"] == "FAIL" else ""
        res["status"] = "FAIL"
        res["detail"] = katex_detail(new_kx) + ("; also " + before if before else "")

    if ext_failed:
        res["warns"].append(ascii_safe("external resource: " + ext_failed[0])[:170])
    if res["status"] == "PASS" and res["warns"]:
        res["status"] = "WARN"
        res["detail"] = res["warns"][0]
    if res["status"] == "PASS" and not res["detail"]:
        res["detail"] = "played %d question(s)" % res["played"]

    try:
        await page.close()
    except Exception:
        pass
    return res


def run_start_selftest():
    """The judgement fed events, no browser. The plants are the faults it must call: Equatle's old Next Puzzle (answers and
    completions with no start between), and a start that arrives only after the first answer. The browser plant for the
    same fault is verify-equatle.py's."""
    cases = [
        ("a new run that starts, then answers", ["game_started", "question_answered", "game_completed"], "ok"),
        ("Equatle's old Next Puzzle: an answer with no start", ["question_answered", "game_completed"], "fail"),
        ("a start that comes after the first answer", ["question_answered", "game_started", "question_answered"], "fail"),
        ("a new run nothing was answered in", ["game_started"], "none"),
        ("nothing sent at all", [], "none"),
    ]
    bad = 0
    for what, names, want in cases:
        got, why = second_run_verdict("Next puzzle", names)
        mark = "ok" if got == want else "*** WANTED %s ***" % want
        print("  self-test %-52s %-5s %s" % (what, got, mark))
        bad += got != want
    print("RUN-START self-test: %s" % ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


async def second_run_probe(page, advance_ms=6000):
    """RUN-START (23 Dec 2026): after a run has ended, begin the next one the way a student would and read what the page
    says. Returns (state, text): "ok" (the new run's first answer came after a game_started), "fail" (a question was
    answered in the new run with no game_started before it: Equatle's Next Puzzle, 1 start and 16 completions), or
    "none" (this driver has no end control, no next question, or no marked answer to judge: coverage, never a verdict).
    Events are read as the page sent them (`mfg`), so a start the shared layer renames later still counts as sent."""
    # Only a run that sent game_completed is over: an end-looking control mid-run is a retry (growth-and-decay's "Try Again"
    # reopens the same sub-question), and pressing it is no new run.
    if not (await page.evaluate("window.__mfgStats()"))["completed"]:
        return "none", "the run sent no game_completed"
    n0 = await page.evaluate("(window.__mfgEvents || []).length")
    label = await page.evaluate("window.__mfgClickEnd()")
    if not label:
        return "none", "no end control found"

    async def ready():
        p = await page.evaluate("window.__mfgProbe()")
        return p["n"] >= 2 or await page.evaluate("window.__mfgHasInput()")

    waited, pressed_start = 0, False
    while waited < 3000 and not await ready():
        await page.wait_for_timeout(250)
        waited += 250
        if not pressed_start and waited >= 500 and await page.evaluate("window.__mfgHasStart()"):
            pressed_start = bool(await page.evaluate("window.__mfgClickStart()"))
    if not await ready():
        return "none", "after '%s' no question appeared" % label
    p = await page.evaluate("window.__mfgProbe()")
    if p["n"] >= 2:
        await page.evaluate("(i) => window.__mfgClickOpt(i)", 0)
    else:
        await page.evaluate("(v) => window.__mfgTypeAnswer(v)", "1")
    waited = 0
    while waited < advance_ms:
        await page.wait_for_timeout(250)
        waited += 250
        names = await page.evaluate("(n) => (window.__mfgEvents || []).slice(n).map(r => r.e)", n0)
        if "question_answered" in names:
            break
        if waited == 1000:
            await page.evaluate("window.__mfgClickSubmit()")
    names = await page.evaluate("(n) => (window.__mfgEvents || []).slice(n).map(r => r.e)", n0)
    return second_run_verdict(label, names)


def second_run_verdict(label, names):
    """The judgement alone, so a plant can feed it events without a browser."""
    if "question_answered" not in names:
        return "none", "after '%s' no answer was marked" % label
    qa = names.index("question_answered")
    if "game_started" in names[:qa]:
        return "ok", "after '%s' the new run sent game_started" % label
    return "fail", ("after '%s' a question was answered in the new run with no game_started before it (events: %s)"
                    % (label, ", ".join(names[:6])))


class _Done(Exception):
    """Internal: stop driving this game, keep the status already set."""


async def tier3(pages, live, workers, timeout_ms, n_questions, advance_ms, seeded=True):
    from playwright.async_api import async_playwright

    exceptions = tier3_exceptions()
    katex_known = tier3_katex_known()
    games = [(lbl, rel, qs) for lbl, rel, qs in pages if lbl.startswith("game:")]
    jobs = [(lbl, rel, q) for lbl, rel, qs in games for q in qs]

    base = LIVE_ORIGIN if live else None
    server = None
    if not live:
        # A free port chosen per run; raises bc.StubServerError if the server cannot start.
        server, base = bc.start_stub_server()

    print("\n" + "=" * 78)
    print("TIER 3 - play-through (%s) - %d run(s) across %d games, %d question(s) each, Math.random %s"
          % ("LIVE " + LIVE_ORIGIN if live else "local stub server",
             len(jobs), len(games), n_questions, "seeded (PHONE_SEED)" if seeded else "unseeded (--tier3-random)"))
    print("=" * 78)

    results, all_blocked, all_escaped = [], [], []
    done = 0
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            sem = asyncio.Semaphore(workers)
            contexts = [await browser.new_context() for _ in range(workers)]
            for ctx in contexts:
                # Once per context, before any page exists. Playwright replays a
                # context's init scripts on every navigation, so this covers
                # every job the context later serves.
                if seeded:
                    await ctx.add_init_script(PHONE_SEED)
                await ctx.add_init_script(TIER3_INIT)
                await ctx.add_init_script(bc.KATEX_HOOK_INIT)
                # Contract TIER3-LOCK-FIX (24 Nov 2026; docs/audits/tier3-coverage-2026-11.md): MaffsLock's 300 ms fresh
                # window dropped the driver's tap on question 2 in 43 games. The lock is tested in check-answer-lock.py.
                await ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)

                async def ws_handler(ws):
                    all_blocked.append(ws.url)
                    await ws.close()
                await ctx.route_web_socket(
                    lambda url: block_reason(url) is not None, ws_handler)
            pool = asyncio.Queue()
            for ctx in contexts:
                pool.put_nowait(ctx)

            async def run(label, rel, q):
                nonlocal done
                async with sem:
                    ctx = await pool.get()
                    try:
                        r = await play_one(ctx, base, label, rel, q, live,
                                           timeout_ms, n_questions, advance_ms, katex_known)
                    finally:
                        pool.put_nowait(ctx)
                slug = label.split(":", 1)[-1]
                if r["status"] == "UNSUPPORTED" and slug in exceptions:
                    r["detail"] = "declared: " + exceptions[slug]
                results.append(r)
                all_blocked.extend(r["blocked"])
                all_escaped.extend(r["escaped"])
                done += 1
                if r["status"] in ("FAIL", "WARN"):
                    print("  %-5s %-34s %s"
                          % (r["status"], label, ascii_safe(r["detail"])))
                for e in (r.get("katex_errors") or [])[1:]:
                    print("        %-34s %s" % ("", katex_detail([e])))
                if done % 40 == 0:
                    print("  ... %d/%d" % (done, len(jobs)))

            await asyncio.gather(*(run(*j) for j in jobs))
            await browser.close()
    finally:
        if server:
            server.terminate()

    unsupported = sorted({r["label"].split(":", 1)[-1]: r for r in results
                          if r["status"] == "UNSUPPORTED"}.items())
    if unsupported:
        undeclared = [s for s, _ in unsupported if s not in exceptions]
        print("\n  UNSUPPORTED - no option group, so not driven (never a failure):")
        for slug, r in unsupported:
            mark = "   " if slug in exceptions else " * "
            print("  %s%-30s %s" % (mark, slug, ascii_safe(r["detail"])[:90]))
        if undeclared:
            print("\n  %d of those are not recorded in scripts/checker-allowlist.json"
                  % len(undeclared))
            print("  under \"tier3_exceptions\". Read each one, then either make it")
            print("  drivable or record why it cannot be. Marked * above.")

    kx_runs = [r for r in results if r.get("katex_errors")]
    kx_known = sorted({(r["label"].split(":", 1)[-1], e["tex"]) for r in results for e in r.get("katex_known", [])})
    print("\n  KaTeX parse check (contract KATEX-ERRORS): %d run(s) handed KaTeX a string it cannot parse; "
          "%d known failure(s) met (scripts/checker-allowlist.json \"tier3_katex_known\")" % (len(kx_runs), len(kx_known)))
    for slug, tex in kx_known:
        print("    known  %-30s %s -- %s" % (slug, ascii_safe(repr(tex))[:60], ascii_safe(katex_known.get((slug, tex), ""))[:60]))

    return results, all_blocked, all_escaped


# The plant (contract KATEX-ERRORS): tier 3's own play_one, on a real KaTeX game, three ways. In one context the
# game is untouched; in another an init script makes the page hand KaTeX "\\frac{1}{2" (an unclosed brace) once it
# has loaded, as a game does with a bad bank string; in the third the same plant is met with that string on the known
# list. The untouched game must not fail on KaTeX, the plant must FAIL naming the string and KaTeX's message, and the
# known one must be reported, not failed. What the planted page shows is checked unchanged: the hook only parses.
TIER3_KATEX_PLANT_GAME = "index-laws"
TIER3_KATEX_PLANT_TEX = "\\frac{1}{2"
TIER3_KATEX_PLANT = r"""
window.addEventListener('load', () => {
  try {
    const h = katex.renderToString('\\frac{1}{2', {throwOnError: false});
    window.__mfgPlantShown = /katex-error/.test(h);
  } catch (e) { window.__mfgPlantShown = 'threw: ' + e; }
});
"""


async def tier3_katex_selftest_async(timeout_ms=20000, advance_ms=6000):
    from playwright.async_api import async_playwright
    server, base = bc.start_stub_server()
    slug = TIER3_KATEX_PLANT_GAME
    label, rel = "game:" + slug, "games/%s/" % slug
    failures = []
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            for name, plant, known in (("untouched", False, {}), ("planted", True, {}),
                                       ("planted, on the known list", True,
                                        {(slug, TIER3_KATEX_PLANT_TEX): "the self-test's own entry"})):
                ctx = await browser.new_context()
                await ctx.add_init_script(PHONE_SEED)
                await ctx.add_init_script(TIER3_INIT)
                await ctx.add_init_script(bc.KATEX_HOOK_INIT)
                if plant:
                    await ctx.add_init_script(TIER3_KATEX_PLANT)
                r = await play_one(ctx, base, label, rel, "", False, timeout_ms, 2, advance_ms, known)
                kx = r.get("katex_errors") or []
                if not plant:
                    ok = not kx and r["status"] != "FAIL"
                elif known:
                    ok = not kx and [e["tex"] for e in r.get("katex_known", [])] == [TIER3_KATEX_PLANT_TEX] \
                        and r["status"] != "FAIL"
                else:
                    ok = (r["status"] == "FAIL" and [e["tex"] for e in kx] == [TIER3_KATEX_PLANT_TEX]
                          and TIER3_KATEX_PLANT_TEX in r["detail"] and "parse error" in r["detail"])
                print("  %-6s %-28s %s: %s" % ("caught" if ok and plant and not known else "OK" if ok else "FAILED",
                                              name, r["status"], ascii_safe(r["detail"])[:120]))
                if not ok:
                    failures.append(name)
                await ctx.close()
            # The hook never changes what a page shows: the planted string still renders as KaTeX's red error span.
            ctx = await browser.new_context()
            await bc.offline_async(ctx, base)
            await ctx.add_init_script(bc.KATEX_HOOK_INIT)
            await ctx.add_init_script(TIER3_KATEX_PLANT)
            page = await ctx.new_page()
            await page.goto(base + "/" + rel, wait_until="load", timeout=timeout_ms)
            await page.wait_for_timeout(300)
            shown = await page.evaluate("() => window.__mfgPlantShown")
            print("  %-6s %-28s renders as %s" % ("OK" if shown is True else "FAILED", "the page's own render",
                                                 ".katex-error, unchanged" if shown is True else repr(shown)))
            if shown is not True:
                failures.append("the page's own render changed")
            await browser.close()
    finally:
        server.terminate()
    return failures


def tier3_katex_selftest():
    print("tier 3 KaTeX parse check, self-test (%s)" % TIER3_KATEX_PLANT_GAME)
    failures = asyncio.run(tier3_katex_selftest_async())
    print("%s" % ("FAILED: " + ", ".join(failures) if failures else "OK: the plant was caught, the rest passed"))
    return 1 if failures else 0


# Tier 3 and the answer lock (contract TIER3-LOCK-FIX, 24 Nov 2026). One planted four-option page that loads the
# site's own answer-lock.js, marks a tap at once and shows its next question TIER3_LOCK_PLANT_GAP_MS later, calling
# MaffsLock.fresh() as every migrated game does. tier3() itself plays it, twice. As tier 3 runs, it must play every
# question. Planted, with bank_common.NO_LOCK_FRESH_INIT swapped for a script that does nothing (the same as tier3()
# without its add_init_script line), the tap on question 2 lands inside the 300 ms window, nothing marks it, and the
# run must come back UNSUPPORTED after one question: the self-test fails if the page was played, so it cannot pass on
# a page that never needed the line. Nothing is written to the repository: a server in this process stands in for the
# stub server for these two runs, serving the page and schools/assets/answer-lock.js and nothing else.
#
# The gap is not 0. The driver polls every 250 ms, once for the mark and once for the next question, so a question
# shown the instant the last was marked is tapped 500 ms or more after its fresh(), outside the window; real games
# are caught because their next question appears between two polls. At 460 ms the tap comes 40 ms or more after
# fresh(), with 260 ms of the window left, and the planted run passes only if all three later taps miss it.
TIER3_LOCK_PLANT_SLUG = "tier3-lock-plant"
TIER3_LOCK_PLANT_QUESTIONS = 4
TIER3_LOCK_PLANT_GAP_MS = 460
TIER3_LOCK_PLANT_PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>tier 3 lock self-test</title><link rel="icon" href="data:,"></head>
<body>
<div id="opts"></div>
<script src="/schools/assets/answer-lock.js"></script>
<script>
(function () {
  var q = 0, box = document.getElementById('opts');
  function show() {
    box.textContent = '';
    for (var i = 0; i < 4; i++) {
      var b = document.createElement('button');
      b.dataset.val = String(q * 4 + i);
      b.textContent = 'Option ' + (q * 4 + i);
      b.addEventListener('click', answer);
      box.appendChild(b);
    }
    MaffsLock.fresh(box);
  }
  function answer() {
    if (!MaffsLock.lock(box)) return;
    mfg('question_answered', {question_index: q});
    q++;
    setTimeout(show, %d);
  }
  mfg('game_started', {});
  show();
})();
</script>
</body></html>
""" % TIER3_LOCK_PLANT_GAP_MS


class _LockPlantServer:
    """The planted page's server: what tier3() uses of bc.start_stub_server()'s process is terminate()."""

    def __init__(self, page_html=None):
        import http.server
        import threading
        page = (page_html or TIER3_LOCK_PLANT_PAGE).encode("utf-8")
        with open(os.path.join(ROOT, "schools", "assets", "answer-lock.js"), "rb") as fh:
            lock_js = fh.read()
        served = {"/games/%s/" % TIER3_LOCK_PLANT_SLUG: (page, "text/html; charset=utf-8"),
                  "/schools/assets/answer-lock.js": (lock_js, "application/javascript; charset=utf-8")}

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                hit = served.get(self.path.split("?", 1)[0])
                if not hit:
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header("Content-Type", hit[1])
                self.send_header("Content-Length", str(len(hit[0])))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(hit[0])

            def log_message(self, *args):
                pass

        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.base = "http://127.0.0.1:%d" % self.httpd.server_address[1]
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def terminate(self):
        self.httpd.shutdown()
        self.httpd.server_close()


def tier3_lock_selftest():
    n = TIER3_LOCK_PLANT_QUESTIONS
    print("tier 3 and the answer lock, self-test (a planted page, %d questions, the next one %d ms after each mark)"
          % (n, TIER3_LOCK_PLANT_GAP_MS))
    pages = [("game:" + TIER3_LOCK_PLANT_SLUG, "games/%s/" % TIER3_LOCK_PLANT_SLUG, [""])]
    real_start, real_init = bc.start_stub_server, bc.NO_LOCK_FRESH_INIT
    lines, failures = [], []
    try:
        for name, plant in (("as tier 3 runs", False), ("tier 3 without NO_LOCK_FRESH_INIT", True)):
            server = _LockPlantServer()
            bc.start_stub_server = lambda *a, _s=server, **k: (_s, _s.base)
            bc.NO_LOCK_FRESH_INIT = "void 0;" if plant else real_init
            results, _blocked, _escaped = asyncio.run(tier3(pages, False, 1, 20000, n, 2000))
            r = results[0] if len(results) == 1 else {"status": "NO RESULT", "detail": "%d results" % len(results), "played": 0}
            if plant:
                ok = (r["status"] == "UNSUPPORTED" and r["played"] == 1
                      and "question 2 was never marked" in r["detail"])
            else:
                ok = r["status"] == "PASS" and r["played"] == n
            lines.append("  %-6s %-34s %s, %d of %d question(s) played: %s"
                         % ("caught" if ok and plant else "OK" if ok else "FAILED", name, r["status"], r["played"], n,
                            ascii_safe(r["detail"])[:110]))
            if not ok:
                failures.append(name + (" (the planted page was played, or was skipped for another reason)" if plant
                                        else " (the planted page was not played through)"))
    finally:
        bc.start_stub_server, bc.NO_LOCK_FRESH_INIT = real_start, real_init
    print("\n" + "\n".join(lines))
    print("%s" % ("FAILED: " + "; ".join(failures) if failures else "OK: tier 3 played the planted page, and the plant was caught"))
    return 1 if failures else 0


# Tier 3 and a resource that does not arrive (FLAKE-CONN-CLOSED, 21 Dec 2026). The same planted page, with one image
# added: from a host that cannot answer (a CDN that dropped the connection, as net::ERR_CONNECTION_CLOSED did on four
# runs in a month, always on question 1), and from this machine's own server, which has no such file. The first is the
# network's and must come back WARN naming the URL, the page still played to the end; the second is the game's and
# must still FAIL, naming the URL. A change that failed both, or neither, or named neither, fails this self-test.
TIER3_RESOURCE_PLANTS = (
    ("an external resource that never arrives", "https://cdn.mfg-selftest.invalid/missing.png",
     lambda r, n: r["status"] == "WARN" and r["played"] == n and "external resource" in r["detail"]
     and "cdn.mfg-selftest.invalid" in r["detail"]),
    ("a local resource that does not exist", "/schools/assets/mfg-selftest-missing.png",
     lambda r, n: r["status"] == "FAIL" and "mfg-selftest-missing.png" in r["detail"]),
)


def tier3_resource_selftest():
    n = TIER3_LOCK_PLANT_QUESTIONS
    print("tier 3 and a resource that does not arrive, self-test (the planted page with one image that cannot load)")
    pages = [("game:" + TIER3_LOCK_PLANT_SLUG, "games/%s/" % TIER3_LOCK_PLANT_SLUG, [""])]
    real_start = bc.start_stub_server
    lines, failures = [], []
    try:
        for name, src, want in TIER3_RESOURCE_PLANTS:
            html = TIER3_LOCK_PLANT_PAGE.replace("<div id=\"opts\"></div>", "<div id=\"opts\"></div><img src=\"%s\" alt=\"\">" % src)
            assert html != TIER3_LOCK_PLANT_PAGE, "the planted image did not land in the page"
            server = _LockPlantServer(html)
            bc.start_stub_server = lambda *a, _s=server, **k: (_s, _s.base)
            results, _blocked, _escaped = asyncio.run(tier3(pages, False, 1, 20000, n, 2000))
            r = results[0] if len(results) == 1 else {"status": "NO RESULT", "detail": "%d results" % len(results), "played": 0}
            ok = want(r, n)
            lines.append("  %-6s %-42s %s, %d of %d question(s) played: %s"
                         % ("OK" if ok else "FAILED", name, r["status"], r["played"], n, ascii_safe(r["detail"])[:120]))
            if not ok:
                failures.append(name)
    finally:
        bc.start_stub_server = real_start
    print("\n" + "\n".join(lines))
    print("%s" % ("FAILED: " + "; ".join(failures) if failures else "OK: an external resource that never arrives is a WARN, a local one still fails, each naming its URL"))
    return 1 if failures else 0


# ---------------------------------------------------------------------------

class _FakeRoute:
    """A Playwright Route that records what the handler did with it: fulfilled (the keyword arguments), aborted, or
    continued to the network. No browser, no network."""
    def __init__(self, url):
        self.request = type("Req", (), {"url": url})()
        self.did = None
        self.fulfilled = None

    async def fulfill(self, **kw):
        self.did, self.fulfilled = "fulfill", kw

    async def abort(self):
        self.did = "abort"

    async def continue_(self):
        self.did = "continue"


def font_cdn_selftest():
    """TEST-ASSETS-LOCAL: the routes answer KaTeX and Google Fonts from the pinned copies, and count a request that
    reaches the network anyway. Each plant is a fault the check must catch."""
    css = bc.KATEX_CDN + "katex.min.css"
    outfit = next(u for u in ("https://fonts.googleapis.com/css2?" + q for q in
                              json.load(open(os.path.join(bc.FONTS_DIR, "google", "manifest.json"), encoding="utf-8"))
                              if "family=Outfit" in q))
    nocopy = "https://fonts.googleapis.com/css2?family=Outfit:wght@400;900&family=No+Such+Family&display=swap"
    other = "https://example.test/x.png"

    async def run(url, live=False, answer=None):
        global answer_font_cdn
        FONT_CDN_STATS.update({"pinned": 0, "unpinned": [], "network": []})
        real, miss = answer_font_cdn, []
        if answer is not None:
            answer_font_cdn = answer
        try:
            r = _FakeRoute(url)
            await pass_or_pin(r, live, miss.append)
        finally:
            answer_font_cdn = real
        return r, dict(FONT_CDN_STATS), miss

    async def no_pin(route, live=False):          # the old behaviour: everything allowed through
        return None

    lines, failures = [], []
    quiet = io.StringIO()                       # font_cdn_report prints; its verdict is what is judged here

    def verdict(st):
        with contextlib.redirect_stdout(quiet):
            return font_cdn_report(st)

    def case(name, ok, detail):
        lines.append("  %-6s %-56s %s" % ("OK" if ok else "FAILED", name, detail))
        if not ok:
            failures.append(name)

    r, st, miss = asyncio.run(run(css))
    case("KaTeX's stylesheet is answered from scripts/fonts/", r.did == "fulfill" and st["pinned"] == 1 and not st["network"]
         and verdict(st) == 0, r.did)
    r, st, miss = asyncio.run(run(outfit))
    case("a Google Fonts stylesheet is answered from scripts/fonts/", r.did == "fulfill" and st["pinned"] == 1
         and not st["network"], r.did)
    r, st, miss = asyncio.run(run(nocopy))
    case("planted: a family with no copy is aborted, listed, a WARN", r.did == "abort" and miss == [nocopy]
         and st["unpinned"] == [nocopy] and not st["network"] and verdict(st) == 0, r.did)
    r, st, miss = asyncio.run(run(css, answer=no_pin))
    case("planted: the old route (KaTeX let through) is counted and fails", r.did == "continue" and st["network"] == [css]
         and verdict(st) == 1, "%s, %d to the network" % (r.did, len(st["network"])))
    r, st, miss = asyncio.run(run(outfit, answer=no_pin))
    case("planted: the old route (Google Fonts let through) fails", st["network"] == [outfit] and verdict(st) == 1,
         "%d to the network" % len(st["network"]))
    r, st, miss = asyncio.run(run(other))
    case("another outside host goes on, uncounted", r.did == "continue" and not st["network"] and not st["pinned"], r.did)
    r, st, miss = asyncio.run(run(css, live=True))
    case("a live run uses the live file, uncounted", r.did == "continue" and not st["network"] and not st["pinned"], r.did)
    print("Tier 1 and 3 KaTeX and Google Fonts from the pinned copies, self-test")
    print("\n".join(lines))
    print("%s" % ("FAILED: " + "; ".join(failures) if failures else
                  "OK: KaTeX and the fonts come from scripts/fonts/, a request that reaches the network is counted and fails"))
    return 1 if failures else 0


def site_nav_report():
    """The site-navigation static rule (contract SITE-NAV, 21 Nov 2026; scripts/check-site-nav.py holds it): every page
    with an a.back-link loads site-nav.js once, every page outside games/ that links to a game is one of its hubs, and
    the margin logo's opt-outs are listed with reasons. Here, in the site-wide part, so it runs on every pull request."""
    spec = importlib.util.spec_from_file_location("check_site_nav", os.path.join(ROOT, "scripts", "check-site-nav.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.static_report()


# The class names the child look has been used with (contract CLASS-PAGE, Jon 21 Nov 2026). A real class's name never
# enters a served file: it lives only in a link's fragment (#kids/<Name>, /class/#<Name>; schools/assets/kids-look.js).
# The real names are never written in the repo: they come only from MAFFS_CLASS_NAMES (comma-separated) when it is set.
# The documented example, "Example", is an invented name, not any real class's (contract CLASS-NAME-SCRUB, 26 Nov 2026).
# It is not held (Jon's ruling (a), 26 Nov 2026): an invented example needs no ban, and it is an ordinary word on many
# pages. Only the MAFFS_CLASS_NAMES names are held; hard-coded class links are refused whatever MAFFS_CLASS_NAMES says.
CLASS_NAME_EXAMPLE = "Example"
HARD_CODED_CLASS = re.compile(r'(?:#kids/|/class/#)[^\s"<>)\x27]*[^\W\d_]')
CLASS_PAGE_FILES = ("class/index.html", "schools/assets/kids-look.js")


def strip_comments(text):
    """text without HTML comments, /* */ comments and // line comments (a // after ':' is a URL, kept)."""
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    return re.sub(r"(?<![:\\'\"])//[^\n]*", " ", text)


def class_name_names():
    extra = [n.strip() for n in os.environ.get("MAFFS_CLASS_NAMES", "").split(",") if n.strip()]
    return [n for n in extra if n != CLASS_NAME_EXAMPLE]


def served_code():
    """{rel: text} for every published .html and .js file: tracked, under a SITE path, not excluded by _config.yml
    (scripts/check-publish-scope.py's definition, as check-analytics-loader.py reads it)."""
    import subprocess
    spec = importlib.util.spec_from_file_location("check_publish_scope", os.path.join(ROOT, "scripts", "check-publish-scope.py"))
    ps = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ps)
    with open(os.path.join(ROOT, "_config.yml"), encoding="utf-8") as fh:
        excl = ps.read_excludes(fh.read())
    tracked = subprocess.run(["git", "ls-files", "*.html", "*.js"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    out = {}
    for rel in sorted(tracked):
        if ps.is_site(rel) and not ps.excluded(rel, excl) and not ps.special(rel):
            with open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace") as fh:
                out[rel] = fh.read()
    return out


def class_name_faults(texts=None, names=None):
    """[fault]: a class name (whole word, case as written) outside comments in a served .html or .js file; and in the
    class page or kids-look.js, any hard-coded #kids/<name> or /class/#<name> outside comments."""
    texts = served_code() if texts is None else texts
    names = class_name_names() if names is None else names
    out = []
    for rel, text in sorted(texts.items()):
        code = strip_comments(text)
        for n in names:
            if re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", code):
                out.append("%s: names a class (from MAFFS_CLASS_NAMES) outside a comment: a class name lives only in a "
                           "link's fragment" % rel)
        if rel in CLASS_PAGE_FILES:
            m = HARD_CODED_CLASS.search(code)
            if m:
                out.append("%s: a hard-coded class link %r (only #kids and #YourClass-style placeholders)" % (rel, m.group(0)))
    return out


def class_name_report():
    """For the site-wide part: print the class-name rule's result, return the faults."""
    names = class_name_names()
    f = class_name_faults(names=names)
    print("  class names (contract CLASS-PAGE): %d name(s) held (%s), and no hard-coded class link; %s"
          % (len(names), "from MAFFS_CLASS_NAMES" if names else "MAFFS_CLASS_NAMES not set",
             "PASS" if not f else "%d fault(s)" % len(f)))
    for x in f:
        print("    FAIL  " + x)
    return f


def main():
    ap = argparse.ArgumentParser(description="Check that every page on the site runs.")
    ap.add_argument("--tier", choices=["1", "2", "3", "all"], default="all",
                    help="'all' is tiers 1+2, which is what CI runs. Tier 3 plays the "
                         "games and is opt-in: it is slower, and it is new.")
    ap.add_argument("--live", action="store_true",
                    help="run tier 1 against %s instead of a local server" % LIVE_ORIGIN)
    ap.add_argument("--only", help="substring filter on page label or path")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=20000, help="per-page ms")
    ap.add_argument("--questions", type=int, default=10,
                    help="tier 3: questions to play per run (default 10). "
                         "modular-battle froze on ~25%% of questions, which 10 "
                         "plays catches better than 94%% of the time.")
    ap.add_argument("--phone-widths", metavar="FILE",
                    help="tier 1: also write every phone-width measurement (label, url, "
                         "width) to FILE as JSON, to compare runs (todo §4 item 16)")
    ap.add_argument("--advance-ms", type=int, default=6000,
                    help="tier 3: how long to wait for a question to change after "
                         "answering (default 6000)")
    ap.add_argument("--phone-fonts", choices=("real", "fallback"), default="real",
                    help="tier 1 phone pass: real (default) draws pages in KaTeX and the Google faces "
                         "they ask for, from scripts/fonts/; fallback blocks Google Fonts, the old "
                         "measure in the runner's fallback font (for comparison only)")
    ap.add_argument("--shard", metavar="I/N",
                    help="tiers 1+2: load only shard I of N (each page in exactly one shard; tier 2 "
                         "and the other site-wide parts in shard 1 only). CI runs 1/4 .. 4/4. "
                         "Tier 3: play only shard I of N's games")
    ap.add_argument("--tier3-random", action="store_true",
                    help="tier 3: leave Math.random unseeded (fresh draws each run; a local sweep, never the gate)")
    ap.add_argument("--tier3-katex-selftest", action="store_true",
                    help="tier 3's KaTeX parse check on a planted game (contract KATEX-ERRORS); plays 2 questions")
    ap.add_argument("--tier3-lock-selftest", action="store_true",
                    help="tier 3 on a planted page that uses the answer lock (contract TIER3-LOCK-FIX): it must play "
                         "every question, and must not without NO_LOCK_FRESH_INIT")
    ap.add_argument("--font-cdn-selftest", action="store_true",
                    help="the routes answer KaTeX and Google Fonts from scripts/fonts/ and count a request that reaches "
                         "the network (contract TEST-ASSETS-LOCAL); no browser")
    ap.add_argument("--run-start-selftest", action="store_true",
                    help="tier 3's second-run judgement (contract RUN-START): a new run that answers a question with no "
                         "game_started is a FAIL; no browser")
    ap.add_argument("--shard-selftest", type=int, metavar="N",
                    help="prove that N shards load every page exactly once and that the workflow "
                         "runs all N; loads nothing")
    args = ap.parse_args()
    global PHONE_FONTS
    PHONE_FONTS = args.phone_fonts
    if args.shard_selftest:
        return shard_selftest(args.shard_selftest)
    if args.font_cdn_selftest:
        return font_cdn_selftest()
    if args.run_start_selftest:
        return run_start_selftest()
    if args.tier3_katex_selftest:
        return tier3_katex_selftest()
    if args.tier3_lock_selftest:
        return tier3_lock_selftest() or tier3_resource_selftest()
    try:
        shard = parse_shard(args.shard) if args.shard else None
    except ValueError as exc:
        ap.error(str(exc))
    site_wide = site_wide_here(shard)

    t0 = time.time()
    fails = 0
    t1_results, blocked, escaped = [], [], []

    if args.tier in ("1", "all"):
        pages = shard_pages(build_page_list(args.only), shard)
        if shard:
            print("shard %d/%d: %d pages, %d loads%s" % (shard[0], shard[1], len(pages),
                  sum(len(q) for _, _, q in pages), "; the site-wide parts run here" if site_wide else ""))
        t1_results, blocked, escaped = asyncio.run(
            tier1(pages, args.live, args.workers, args.timeout, site_wide))
        if args.phone_widths:
            with open(args.phone_widths, "w", encoding="utf-8", newline='') as fh:
                json.dump(sorted(({"label": r["label"], "url": r["url"], "width": r["width"]}
                                  for r in t1_results if "width" in r),
                                 key=lambda r: (r["url"], r["label"])), fh, indent=1)
        f = [r for r in t1_results if r["status"] == "FAIL"]
        w = [r for r in t1_results if r["status"] == "WARN"]
        fails += len(f)
        print("\n  tier 1: %d PASS, %d FAIL, %d WARN (of %d loads)"
              % (len(t1_results) - len(f) - len(w), len(f), len(w), len(t1_results)))

    if args.tier in ("2", "all") and not args.live and site_wide:
        flagged, _ = tier2(tier2_targets())
        fails += len(flagged)
        fails += len(clock_seed_report())
        fails += len(site_nav_report())
        fails += len(class_name_report())

    if args.tier == "3":
        # Sharded like tier 1 (contract KATEX-ERRORS: tier 3 in CI, in four jobs): page k to shard (k mod n) + 1.
        pages = build_page_list(args.only)
        games = ci_shards.selected_games()          # CHECK-DIET: on a PR and a push to main, the games the change touches
        if games is not None:
            pages = [p for p in pages if p[0] in {"game:" + g for g in games}]
            print("tier 3 plays the games this change touches: %s" % (", ".join(sorted(games)) or "none"))
        pages = shard_pages(pages, shard)
        if shard:
            print("tier 3 shard %d/%d: %d games" % (shard[0], shard[1], sum(1 for l, _r, _q in pages if l.startswith("game:"))))
        t3_results, t3_blocked, t3_escaped = asyncio.run(
            tier3(pages, args.live, args.workers, args.timeout,
                  args.questions, args.advance_ms, not args.tier3_random))
        blocked += t3_blocked
        escaped += t3_escaped
        f = [r for r in t3_results if r["status"] == "FAIL"]
        u = [r for r in t3_results if r["status"] == "UNSUPPORTED"]
        w = [r for r in t3_results if r["status"] == "WARN"]
        played = sum(r["played"] for r in t3_results)
        fails += len(f)
        print("\n  tier 3: %d PASS, %d FAIL, %d WARN, %d UNSUPPORTED (of %d runs); "
              "%d questions played"
              % (len(t3_results) - len(f) - len(u) - len(w), len(f), len(w), len(u),
                 len(t3_results), played))
        sr = {}
        for r in t3_results:
            if r.get("second_run"):
                sr.setdefault(r["second_run"], set()).add(r["label"].split(":", 1)[-1])
        print("  RUN-START: a second run played in %d game(s) (%d began with game_started, %d did not); no verdict on the "
              "others (no end control, no next question, or not tier 3's shape)"
              % (len(sr.get("ok", set()) | sr.get("fail", set())), len(sr.get("ok", set())), len(sr.get("fail", set()))))
        if sr.get("ok"):
            print("    ok: " + ", ".join(sorted(sr["ok"])))

    print("\n" + "=" * 78)
    print("NETWORK GUARD")
    print("=" * 78)
    hosts = {}
    for u in blocked:
        hosts[host_of(u)] = hosts.get(host_of(u), 0) + 1
    if hosts:
        for h, c in sorted(hosts.items(), key=lambda kv: -kv[1]):
            print("  blocked %5d  %s" % (c, h))
    else:
        print("  blocked     0  (no page attempted a write)")
    if escaped:
        print("  ESCAPED %d write request(s) -- the guard leaked:" % len(escaped))
        for u in sorted(set(escaped))[:20]:
            print("    %s" % u)
        fails += len(escaped)
    else:
        print("  escaped     0  - no write request reached the network.")
    fails += font_cdn_report(live=args.live)

    print("\n%s  (%.1fs)" % ("FAILED - %d problem(s)" % fails if fails else "OK", time.time() - t0))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
