#!/usr/bin/env python3
"""KaTeX on the pages that render it on load (contract KATEX-ERRORS, 23 Nov 2026): no .katex-error, no maths left as
raw source, on every page outside games/ that loads KaTeX.

    python -X utf8 scripts/check-katex-pages.py             # CI: every such page, in Chromium
    python -X utf8 scripts/check-katex-pages.py --selftest  # the plants must be caught, an untouched page must pass

The rule is scripts/katex_page_common.py's, the one check-uses.py uses for "When will I use this?" (whose pages it
checks itself, at two sizes and in Aa, so they are left to it here). Games are not pages that render on load: what
they hand KaTeX is checked as they are played (check-site.py tier 3) and from their banks (check-banks.py B12).

The pages are found, not listed: every tracked .html file outside games/ and when-will-i-use-this/ that loads
KaTeX's script. Today that is the 20 parent guides (parents/*/index.html, auto-render), the portal (index.html, which
loads KaTeX and renders nothing on load) and the-6-ps/index.html (which renders as it is played: on load it shows no
maths, so this check reaches only what it draws before play). Each page is served from the checkout and loaded once at
390x844; KaTeX comes from the pinned copy in scripts/fonts/ (bank_common.real_font_response), nothing from the network.

Function brackets (contract FUNCTION-BRACKETS, Jon 27 Nov 2026; canon 7.1.1), static, before the pages are loaded: a
function's argument is always in round brackets. In every tracked file a student's maths can come from (FB_SCOPE: the
pages, the games, the rooms, data/, schools/assets/ and the bank generators under tools/), a TeX function name (sin, cos,
tan, sec, csc, cosec, cot, arcsin, arccos, arctan, ln, log, exp, with any power or base: \\sin^2, \\sin^{-1}, \\log_{2})
must be followed by "(", "\\left(" or "\\bigl(" (spacing such as "\\!" or a space between is allowed). A name with nothing
after it is not an argument and passes: the name alone ("Take \\(\\ln\\) of both sides"), a string that ends there because
its argument is added in brackets at run time ('\\cos' + arg), a code pattern. A name followed by a space and then the
end of its string fails (its argument is added at run time without one). FB_ALLOW holds the few prose uses, each with
its reason. Five plants (\\sin 4x, \\sin\\theta, \\ln 2, \\log_{2} 8, \\sin^2 x) must each fail and five bracketed forms
must pass, on every run.
"""
import argparse
import mimetypes
import os
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402
import katex_page_common as kp  # noqa: E402

ROOT = bc.ROOT
ORIGIN = "http://katex-pages.test"
LEFT_TO_OTHERS = ("games/", "when-will-i-use-this/")
LOADS_KATEX = re.compile(r"""<script[^>]+src=["'][^"']*katex(?:\.min)?\.js""", re.I)


def pages():
    """Every tracked .html page outside games/ and when-will-i-use-this/ that loads KaTeX's script, sorted."""
    tracked = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    out = []
    for rel in sorted(tracked):
        if rel.startswith(LEFT_TO_OTHERS):
            continue
        with open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace") as fh:
            if LOADS_KATEX.search(fh.read()):
                out.append(rel)
    return out


def url_for(rel):
    return ORIGIN + "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel) + "?cb=katex-pages"


def browse(rels, planted=None):
    """{rel: [fault]} for each page. `planted` maps a rel to the page text to serve in place of the checkout's."""
    from playwright.sync_api import sync_playwright
    planted = planted or {}
    out = {}

    def route(r):
        u = r.request.url
        got = bc.real_font_response(u)
        if got:
            return r.fulfill(**got)
        if u.startswith(ORIGIN):
            path = unquote(urlsplit(u).path).lstrip("/")
            if path == "" or path.endswith("/"):
                path += "index.html"
            if path in planted:
                return r.fulfill(status=200, body=planted[path].encode("utf-8"), content_type="text/html")
            f = os.path.join(ROOT, path)
            if os.path.isfile(f):
                with open(f, "rb") as fh:
                    body = fh.read()
                return r.fulfill(status=200, body=body,
                                 content_type=mimetypes.guess_type(f)[0] or "application/octet-stream")
            return r.fulfill(status=404, body=b"")
        return r.abort()

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            for rel in rels:
                if rel in planted:
                    src = planted[rel]
                else:
                    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
                        src = fh.read()
                maths = kp.has_maths(src)
                ctx = browser.new_context(viewport={"width": 390, "height": 844})
                ctx.add_init_script("try { localStorage.clear(); } catch (e) {}")
                ctx.route("**/*", route)
                page = ctx.new_page()
                try:
                    page.goto(url_for(rel), wait_until="load")
                    kp.wait_rendered(page, maths)
                    page.wait_for_timeout(150)
                    st = kp.state(page)
                    out[rel] = kp.faults(rel, st, maths)
                    out[rel + "#katex"] = st["katex"]
                except Exception as e:   # a page that cannot be checked is a fault, never a pass
                    out[rel] = ["%s: could not be checked: %s" % (rel, str(e).splitlines()[0])]
                    out[rel + "#katex"] = 0
                ctx.close()
        finally:
            browser.close()
    return out


# ---- Function brackets (FUNCTION-BRACKETS) ----
FB_NAMES = "arcsin|arccos|arctan|cosec|sin|cos|tan|sec|csc|cot|ln|log|exp"
# A backslash (or two, inside a JS, JSON or Python string), the name, then any power or base: ^2, ^{-1}, _2, _{10}.
FB_FN = re.compile(r"(?<!\\)(\\{1,2})(" + FB_NAMES + r")(?![A-Za-z])((?:\s*[\^_](?:\{[^{}]*\}|\\{1,2}[A-Za-z]+|-?[0-9A-Za-z]))*)")
FB_SPACING = re.compile(r"(?:[ \t]|\\{1,2}[,;:! ])*")
FB_OPEN = re.compile(r"\(|\\{1,2}(?:left|bigl|Bigl|biggl|Biggl|big|Big)\s*\(")
FB_CLOSE_MATHS = re.compile(r"\\{1,2}[)\]]")          # the end of \( ... \) or \[ ... \]
FB_ARG_START = re.compile(r"[A-Za-z0-9{|\\]|[°θαβγφπ]|\\u03b8|\\u00b0|\$\{")
FB_EXT = (".html", ".js", ".json")
FB_SCOPE_DIRS = ("games/", "escape-rooms/", "schools/", "parents/", "when-will-i-use-this/", "data/", "the-6-ps/",
                 "core-maths/", "essentials/", "resit/", "spec-map/", "year6/", "6-7/", "class/", "printables/",
                 "leaderboards/", "about/", "updates/", "ugh-stats/", "op/", "feedback/", "privacy/")
FB_SCOPE_FILES = ("index.html",)
FB_TOOLS = ("tools/",)                             # bank generators: their .py files too
# (file, the text around the hit, the reason): a function named in prose or in code, not maths a student reads.
FB_ALLOW = (
    ("games/trig-identity-duel/index.html", "the bank keeps \\csc and KaTeX",
     "a code comment naming the TeX command (the page tells KaTeX to print \\csc as cosec)"),
)


def fb_files():
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    out = []
    for r in tracked:
        if r.startswith(FB_TOOLS) and r.endswith(FB_EXT + (".py",)):
            out.append(r)
        elif (r.startswith(FB_SCOPE_DIRS) or r in FB_SCOPE_FILES) and r.endswith(FB_EXT):
            out.append(r)
    return sorted(out)


def fb_faults(where, text, allow=FB_ALLOW):
    """[fault] for each function name in `text` whose argument is not in round brackets."""
    out = []
    for m in FB_FN.finditer(text):
        p = m.end()
        sp = FB_SPACING.match(text, p).group(0)
        q = p + len(sp)
        rest = text[q:q + 24]
        if FB_OPEN.match(rest) or FB_CLOSE_MATHS.match(rest):
            continue
        if not FB_ARG_START.match(rest):
            # nothing that starts an argument: the name alone, or a string ending here. A space and then the end of a
            # string is an argument added at run time without its bracket.
            if not (sp and rest[:1] in "'\"`"):
                continue
        ctx = text[max(0, m.start() - 30):q + 24]
        if any(where == f and needle in ctx for f, needle, _why in allow):
            continue
        line = text.count("\n", 0, m.start()) + 1
        out.append("%s:%d: %s with its argument not in brackets: %r" % (
            where, line, m.group(2), text[m.start():q + 12].replace("\n", " ")))
    return out


FB_PLANTS_FAIL = ("\\sin 4x", "\\sin\\theta", "\\ln 2", "\\log_{2} 8", "\\sin^2 x")
FB_PLANTS_PASS = ("\\sin(4x)", "\\sin(\\theta)", "\\ln(2)", "\\log_{2}(8)", "\\sin^2\\left(\\dfrac{x}{2}\\right)")


def fb_selftest():
    """[failure]: each FB_PLANTS_FAIL must fail and each FB_PLANTS_PASS pass, as page markup (\\(...\\)) and as a JS string
    (doubled backslashes)."""
    failures = []
    for t in FB_PLANTS_FAIL + FB_PLANTS_PASS:
        for form, text in (("markup", "<p>\\(" + t + "\\)</p>"), ("js", "q:'" + t.replace("\\", "\\\\") + "',")):
            got = fb_faults("plant", text, ())
            want = t in FB_PLANTS_FAIL
            ok = bool(got) == want
            print("  %-6s function brackets: %-38s %s" % (("caught" if want else "passes") if ok else "WRONG",
                                                         t + " (" + form + ")", "fails" if got else "passes"))
            if not ok:
                failures.append("function-bracket plant %r (%s) %s" % (t, form, "passed" if want else "failed"))
    return failures


def function_brackets():
    """([fault], files read): the rule over every file in scope."""
    faults, files = [], fb_files()
    for r in files:
        with open(os.path.join(ROOT, r), encoding="utf-8", errors="replace") as fh:
            faults += fb_faults(r, fh.read())
    return faults, len(files)


def selftest():
    """[failure]: two plants on a parent guide (one LaTeX mistake each) must be caught, the guide untouched must pass."""
    base = "parents/fractions/index.html"
    with open(os.path.join(ROOT, base), encoding="utf-8") as fh:
        src = fh.read()
    # Planted as a new paragraph at the end of the guide's <body>, so the rest of the page is as it is.
    para = "<p>Plant: \\(%s\\)</p>\n</body>"
    if src.count("</body>") != 1:
        return ["cannot plant: %s has %d </body>" % (base, src.count("</body>"))]
    plants = {
        "plant/brace-balanced/index.html": (src.replace("</body>", para % "\\dfrac{1}"),
                                            'KaTeX error on "\\dfrac{1}"',
                                            "\\dfrac{1} (balanced, a missing argument): auto-render hands it to KaTeX, a .katex-error"),
        "plant/unclosed/index.html": (src.replace("</body>", para % "\\dfrac{1}{"),
                                      "shows KaTeX source it did not render",
                                      "\\dfrac{1}{ (an unclosed brace): auto-render never finds its end, raw source"),
    }
    found = browse([base] + sorted(plants), {p: t for p, (t, _n, _w) in plants.items()})
    failures = fb_selftest()
    ok_base = not found[base] and found[base + "#katex"] > 0
    print("  %-6s %-34s %s" % ("OK" if ok_base else "FAILED", base + " untouched", found[base] or "no fault"))
    if not ok_base:
        failures.append("the untouched guide did not pass: %s" % found[base])
    for p, (_t, needle, why) in sorted(plants.items()):
        caught = any(needle in f for f in found[p])
        print("  %-6s %-34s %s" % ("caught" if caught else "MISSED", p, why))
        if not caught:
            failures.append("planted %s not caught (got %s)" % (p, found[p]))
    print("self-test: %d of %d plants caught, the untouched page %s"
          % (sum(1 for p in plants if any(plants[p][1] in f for f in found[p])), len(plants),
             "passes" if ok_base else "FAILS"))
    return failures


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        failures = selftest()
        for f in failures:
            print("SELF-TEST FAIL: " + f)
        return 1 if failures else 0
    fb, n_fb = function_brackets()
    plant_fail = fb_selftest()
    print("Function brackets: %d file(s) read, %d argument(s) not in brackets; plants %s"
          % (n_fb, len(fb), "all caught" if not plant_fail else "WRONG"))
    rels = pages()
    found = browse(rels)
    faults = fb + plant_fail + [f for rel in rels for f in found[rel]]
    print("KaTeX on load: %d page(s) outside games/ and when-will-i-use-this/ load KaTeX:" % len(rels))
    for rel in rels:
        print("  %-44s %3d .katex  %s" % (rel, found[rel + "#katex"], "FAIL" if found[rel] else "ok"))
    for f in faults:
        print("FAIL: " + f)
    print("FAILED: %d" % len(faults) if faults else "OK")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
