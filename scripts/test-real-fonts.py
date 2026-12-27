#!/usr/bin/env python3
# ci-line: Real fonts for the phone checks (scripts/fonts/ pinned and complete; the phone pass measures in them, the old font-blocking planted and caught) |
# ci-deps: scripts/fonts/ scripts/bank_common.py any-page
"""The fonts the phone-fit checks draw pages in (contract FONT-FIT, 10 Oct 2026).

    python scripts/test-real-fonts.py

  pinned    every file in scripts/fonts/ matches SHA256SUMS, and SHA256SUMS names no missing file
  complete  every Google Fonts stylesheet a page in the repo asks for (each distinct css2 URL in .html, .js and
            .css) has a pinned copy, and so does every font file those copies name: a page that changed its link
            and was not re-fetched (scripts/fonts/fetch-fonts.py) would quietly be measured in the fallback font
  KaTeX     every KaTeX 0.16.9 file a page loads (katex.min.css, katex.min.js, contrib/auto-render.min.js) and every
            font file katex.min.css names is pinned
  version   every page, script and stylesheet that names a KaTeX CDN version names the pinned one, and so there is
            only one (TEST-ASSETS-LOCAL, 22 Dec 2026): a KaTeX upgrade must update the copy (fetch-fonts.py and
            bank_common.KATEX_CDN) in the same PR, or every check would load a version no student gets
  plants    the two keep-current checks above each catch their plant (a page naming katex@0.16.8; a page asking Google
            for Outfit 400 and 900 with a family no page asks for), and so does fetch-fonts.py --compare's (a SHA256SUMS entry
            altered, a file gone upstream; an upstream that cannot be reached is only a WARN). The nightly full run runs
            --compare against the live files (the workflow's "assets" job).
  decides   the fonts change what the phone pass measures: distinctly-average's title, set on one line in its own
            computed font at 320x568, is one width in the real fonts (Outfit) and another with Google Fonts blocked. The
            plant is the old font-blocking (Google Fonts aborted): the width must change, or the check is not measuring
            in the real fonts. (Until 26 Oct 2026 it measured the page's scroll width, which relied on the game
            overflowing 320px in Nunito; LOOK-REDS-2 fixed that overflow, so the check now measures the text itself.)
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

FONTS = bc.FONTS_DIR
CSS2 = re.compile(r"https://fonts\.googleapis\.com/css2\?[^\"'\s)<>]+")


def pinned(fails):
    listed = {}
    for line in open(os.path.join(FONTS, "SHA256SUMS"), encoding="utf-8"):
        digest, rel = line.rstrip("\n").split("  ", 1)
        listed[rel] = digest
    for rel, digest in listed.items():
        p = os.path.join(FONTS, rel)
        if not os.path.isfile(p):
            fails.append("pinned: %s is in SHA256SUMS but missing" % rel)
        elif hashlib.sha256(open(p, "rb").read()).hexdigest() != digest:
            fails.append("pinned: %s does not match its checksum" % rel)
    for d, _, files in os.walk(FONTS):
        for f in files:
            rel = os.path.relpath(os.path.join(d, f), FONTS).replace(os.sep, "/")
            if rel not in listed and rel not in ("SHA256SUMS", "README.md", "fetch-fonts.py") and not rel.startswith("licences/"):
                fails.append("pinned: %s is not in SHA256SUMS" % rel)
    return len(listed)


def page_texts():
    """{rel: text} for every .html, .js and .css file in the repo outside scripts/fonts/ (a page, a shared script, a stylesheet)."""
    out = {}
    for d, dirs, files in os.walk(bc.ROOT):
        dirs[:] = [x for x in dirs if not x.startswith(".") and x != "node_modules" and os.path.join(d, x) != FONTS]
        for f in files:
            if f.endswith((".html", ".js", ".css")):
                p = os.path.join(d, f)
                with open(p, encoding="utf-8", errors="replace") as fh:
                    out[os.path.relpath(p, bc.ROOT).replace(os.sep, "/")] = fh.read()
    return out


KATEX_VERSION = re.compile(r"katex@([0-9][0-9A-Za-z.+-]*)")
PINNED_VERSION = bc.KATEX_CDN.split("katex@", 1)[1].split("/", 1)[0]


def versions(fails, texts=None):
    """Every KaTeX CDN version a page, script or stylesheet names is the pinned one (so there is exactly one)."""
    texts = page_texts() if texts is None else texts
    seen = {}
    for rel, txt in texts.items():
        for v in KATEX_VERSION.findall(txt):
            seen.setdefault(v, set()).add(rel)
    for v in sorted(seen):
        if v != PINNED_VERSION:
            fails.append("version: %s names KaTeX %s, but the pinned copy in scripts/fonts/katex/ is %s. A KaTeX upgrade "
                         "updates the copy in the same PR: KATEX_TGZ in scripts/fonts/fetch-fonts.py, KATEX_CDN in "
                         "scripts/bank_common.py, then run python scripts/fonts/fetch-fonts.py"
                         % (", ".join(sorted(seen[v])[:3]) + (" and %d more" % (len(seen[v]) - 3) if len(seen[v]) > 3 else ""),
                            v, PINNED_VERSION))
    return sorted(seen)


def complete(fails, texts=None):
    urls = set()
    for txt in (page_texts() if texts is None else texts).values():
        urls.update(u.replace("&amp;", "&") for u in CSS2.findall(txt))
    for u in sorted(urls):
        css = bc.real_font_file(u)
        if not css:
            fails.append("complete: no pinned copy of %s (run scripts/fonts/fetch-fonts.py)" % u)
            continue
        for f in re.findall(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", open(css, encoding="utf-8").read()):
            if not bc.real_font_file(f):
                fails.append("complete: %s names %s, which is not pinned" % (u, f))
    for f in ("katex.min.css", "katex.min.js", "contrib/auto-render.min.js"):
        if not bc.real_font_file(bc.KATEX_CDN + f):
            fails.append("KaTeX: %s is not pinned" % f)
    css = open(bc.real_font_file(bc.KATEX_CDN + "katex.min.css"), encoding="utf-8").read()
    for f in sorted(set(re.findall(r"url\((fonts/[^)]+\.woff2)\)", css))):
        if not bc.real_font_file(bc.KATEX_CDN + f):
            fails.append("KaTeX: %s is not pinned" % f)
    return len(urls)


# The title on one line, in the page's own font: its width depends only on the face drawn, not on any layout.
WIDTH_JS = """() => { const h = document.querySelector('.header-title'); const c = h.cloneNode(true);
  c.style.cssText = 'position:absolute;left:0;top:0;white-space:nowrap;visibility:hidden';
  document.body.appendChild(c); const w = c.getBoundingClientRect().width; c.remove(); return Math.round(w); }"""


def width_at_320(fonts):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={"width": 320, "height": 568})
            ctx.route(lambda u: not u.startswith(base), lambda r: r.abort())
            if fonts == "real":
                ctx.route(lambda u: bc.is_font_cdn(u), bc.serve_real_font)
            else:   # the old way: Google Fonts blocked, KaTeX real
                ctx.route(lambda u: u.startswith(bc.KATEX_CDN), bc.serve_real_font)
            page = ctx.new_page()
            page.goto(base + "/games/distinctly-average/?cb=fonts", wait_until="load", timeout=20000)
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(200)
            loaded = page.evaluate("() => [...document.fonts].filter(f => f.status === 'loaded' && !/KaTeX/.test(f.family))"
                                   ".map(f => f.family.replace(/[\"']/g, '')).filter((x, k, a) => a.indexOf(x) === k).join(', ')")
            w = page.evaluate(WIDTH_JS)
            browser.close()
            return w, loaded
    finally:
        proc.terminate()
        proc.wait()


def plants(fails):
    """The keep-current checks, each against its plant: they must fail, naming what is wrong."""
    seen = []

    def caught(name, found, needle):
        ok = any(needle in f for f in found)
        seen.append("  self-test %-62s %s" % (name, "caught" if ok else "*** MISSED ***"))
        if not ok:
            fails.append("plants: %s was not caught" % name)

    page = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">'
    f = []
    versions(f, {"games/plant/index.html": page})
    caught("a page naming katex@0.16.8", f, "KaTeX 0.16.8")
    f = []
    versions(f, {"games/plant/index.html": page, "games/ok/index.html": page.replace("0.16.8", PINNED_VERSION)})
    caught("a second KaTeX version beside the pinned one", f, "games/plant/index.html")
    f = []
    n = len(versions(f, {"games/ok/index.html": page.replace("0.16.8", PINNED_VERSION)}))
    seen.append("  self-test %-62s %s" % ("a page naming the pinned version passes", "passes" if not f and n == 1 else "*** FAILED ***"))
    if f or n != 1:
        fails.append("plants: the pinned version was refused")
    wanted = "https://fonts.googleapis.com/css2?family=Outfit:wght@400;900&family=No+Such+Family&display=swap"
    f = []
    complete(f, {"games/plant/index.html": '<link href="%s" rel="stylesheet">' % wanted})
    caught("a page asking Google for a family and weight with no copy", f, "no pinned copy of " + wanted)
    return seen


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    fails = []
    n_files = pinned(fails)
    found_versions = versions(fails)
    n_css = complete(fails)
    for line in plants(fails):
        print(line)
    import importlib.util
    spec = importlib.util.spec_from_file_location("fetch_fonts", os.path.join(FONTS, "fetch-fonts.py"))
    ff = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ff)
    if ff.selftest():
        fails.append("plants: fetch-fonts.py --selftest (the nightly comparison's plants) failed")
    real_w, real_outfit = width_at_320("real")
    old_w, old_outfit = width_at_320("fallback")
    print("pinned: %d files match SHA256SUMS; complete: %d Google Fonts stylesheets and KaTeX 0.16.9 pinned; version: %s"
          % (n_files, n_css, ", ".join(found_versions) or "none named"))
    print("decides: distinctly-average's title at 320x568 is %dpx wide in the real fonts (Google faces loaded: %s), %dpx with "
          "Google Fonts blocked (loaded: %s)" % (real_w, real_outfit or "none", old_w, old_outfit or "none"))
    if not real_outfit:
        fails.append("decides: no Google face loaded from the pinned copies")
    if old_outfit:
        fails.append("decides: with Google Fonts blocked, %s still loaded: the plant did not take" % old_outfit)
    if real_w == old_w:
        fails.append("decides: the same width (%dpx) in the real fonts and with them blocked: the phone pass would not "
                     "see the fonts" % real_w)
    print("  self-test the old font-blocking (Google Fonts aborted)  %s" % (
        "caught: the width changes from %dpx to %dpx" % (real_w, old_w) if real_w != old_w else "*** MISSED ***"))
    for f in fails:
        print("FAIL  " + f)
    print("FAILED" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
