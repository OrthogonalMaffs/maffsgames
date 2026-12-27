#!/usr/bin/env python3
# ci-line: Game width (schools/assets/theme.css holds the one game-column rule; a page that opts in with data-game-width on <html> links theme.css and sets no max-width of its own on its container or panel; six plants) | --selftest && --check
"""The game column is decided once, in schools/assets/theme.css (canon §7.5.10; Jon, 16 Dec 2026; contract GAME-WIDTH).

    python scripts/check-game-width.py --check
    python scripts/check-game-width.py --selftest   # six planted faults, each caught

ROOT CAUSE it guards. Each game page used to set its own column width (.container max-width: 720px on one, 760px on
another, a 600px .panel inside), so a laptop or a classroom screen got a strip about half the window wide. The rule now
lives in theme.css, behind <html data-game-width>:

  :root[data-game-width] { --game-width: min(1100px, 100%); --reading-measure: 70ch; }
  :root[data-game-width] .container { max-width: var(--game-width); margin-inline: auto; }
  :root[data-game-width] .panel { max-width: none; }
  :root[data-game-width] .screen, .game-area { max-width: var(--game-width); margin-inline: auto; }
  :root[data-game-width] .menu-info p, .qtext, .fb-line, .worked { max-width: var(--reading-measure); }

WHAT --check HOLDS
  1. theme.css still holds those four rules (the token and its two lengths, the container, the panel, the reading text).
  2. Every game page whose <html> carries data-game-width: links theme.css, and its own CSS (its <style> blocks) sets
     no max-width on .container, .panel, .screen or .game-area. A width of its own beside the shared one is the bug this check exists for:
     it would win on one page, and the next page would copy it.
  Reported, never failing: how many MIGRATED games have adopted the rule (the migration is per game, in its own PR,
  canon §7.5.1, so a game not yet on it keeps the width it has).
"""
import argparse, pathlib, re, sys

BASE = pathlib.Path(__file__).resolve().parent.parent
THEME = "schools/assets/theme.css"

HTML_TAG = re.compile(r"<html\b[^>]*>", re.I)
OPTS_IN = re.compile(r"\sdata-game-width(?=[\s=>])", re.I)
STYLE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.S | re.I)
RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")
COMMENT = re.compile(r"/\*.*?\*/", re.S)
MAX_WIDTH = re.compile(r"(?<![\w-])max-width\s*:")
OWN_WIDTH_SEL = re.compile(r"(?:^|[\s>+~])\.(?:container|panel|screen|game-area)$")   # the selector's own subject, not "\.container h1"
THEME_LINK = '<link rel="stylesheet" href="/schools/assets/theme.css">'

# What theme.css must keep (whitespace-insensitive substrings).
THEME_NEEDS = [
    (":root[data-game-width]{--game-width:min(1100px,100%);--reading-measure:70ch;}", "the --game-width and --reading-measure tokens"),
    (":root[data-game-width].container{max-width:var(--game-width);margin-inline:auto;}", "the container rule"),
    (":root[data-game-width].panel{max-width:none;}", "the panel rule"),
    (":root[data-game-width].screen,:root[data-game-width].game-area{width:100%;max-width:var(--game-width);margin-inline:auto;}", "the screen and game-area rule"),
    ("max-width:var(--reading-measure);}", "the reading-text cap"),
]


def squash(s):
    return re.sub(r"\s+", "", COMMENT.sub("", s))


def theme_problems(css):
    flat = squash(css)
    return ["theme.css lost %s: %s" % (what, need) for need, what in THEME_NEEDS if need not in flat]


def own_widths(html):
    """Every .container / .panel rule in the page's <style> blocks that sets max-width."""
    out = []
    for css in STYLE.findall(html):
        for sel, body in RULE.findall(COMMENT.sub("", css)):
            if not MAX_WIDTH.search(body):
                continue
            for part in sel.split(","):
                part = " ".join(part.split())
                if OWN_WIDTH_SEL.search(part):
                    out.append(part + " { max-width }")
    return out


def page_problems(html):
    tag = HTML_TAG.search(html)
    if not tag or not OPTS_IN.search(tag.group(0)):
        return None                       # not on the shared width: nothing to hold
    out = []
    if html.count(THEME_LINK) != 1:
        out.append("carries data-game-width but does not link theme.css once")
    for w in own_widths(html):
        out.append("carries data-game-width but sets its own width: %s (the shared column decides)" % w)
    return out


def check():
    problems = []
    theme = BASE / THEME
    if not theme.is_file():
        return [(THEME, "missing")], 0, 0
    problems += [(THEME, p) for p in theme_problems(theme.read_text(encoding="utf-8"))]
    adopted = total = 0
    for page in sorted((BASE / "games").glob("*/index.html")):
        total += 1
        got = page_problems(page.read_text(encoding="utf-8"))
        if got is None:
            continue
        adopted += 1
        problems += [(page.parent.name, p) for p in got]
    return problems, adopted, total


GOOD_PAGE = ('<!DOCTYPE html><html lang="en" data-theme="light" data-game-width><head>'
             '<link rel="stylesheet" href="/schools/assets/theme.css">'
             '<style>.container{width:100%;padding:1rem}.panel{padding:1rem}.res-judges{max-width:20rem}</style>'
             '</head><body></body></html>')


def selftest():
    bad = []
    theme = (BASE / THEME).read_text(encoding="utf-8")
    if theme_problems(theme):
        bad.append("the real theme.css fails its own check: %s" % theme_problems(theme)[0])
    if page_problems(GOOD_PAGE) != []:
        bad.append("a clean opted-in page was not clean: %s" % page_problems(GOOD_PAGE))
    if page_problems(GOOD_PAGE.replace(" data-game-width", "").replace("padding:1rem}.panel", "padding:1rem;max-width:720px}.panel")) is not None:
        bad.append("a page that has not opted in was held to the rule")
    plants = {
        "a container width of its own beside the shared one": GOOD_PAGE.replace(".container{width:100%", ".container{max-width:720px;width:100%"),
        "a panel width of its own": GOOD_PAGE.replace(".panel{padding:1rem}", ".panel{padding:1rem;max-width:600px}"),
        "a width of its own inside a media query": GOOD_PAGE.replace("</style>", "@media (max-width:900px){.container{max-width:100%}}</style>"),
        "a screen width of its own": GOOD_PAGE.replace("</style>", ".screen{display:none;max-width:760px;margin:0 auto}</style>"),
        "a game-area width of its own": GOOD_PAGE.replace("</style>", ".game-area{width:100%;max-width:640px}</style>"),
        "an opted-in page that does not link theme.css": GOOD_PAGE.replace('<link rel="stylesheet" href="/schools/assets/theme.css">', ""),
    }
    for name, html in plants.items():
        if not page_problems(html):
            bad.append("planted fault not caught: %s" % name)
    broken = theme.replace("max-width: var(--game-width);", "max-width: 720px;")
    if not theme_problems(broken):
        bad.append("planted fault not caught: theme.css container rule changed to a fixed width")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not (args.check or args.selftest):
        ap.error("give --check or --selftest")
    rc = 0
    if args.selftest:
        bad = selftest()
        for b in bad:
            print("FAIL  selftest: %s" % b)
        print("selftest %s (clean page clean, unopted page ignored, 6 page plants and 1 theme.css plant caught)" % ("FAILED" if bad else "ok"))
        rc |= 1 if bad else 0
    if args.check:
        problems, adopted, total = check()
        for who, why in problems:
            print("FAIL  %s: %s" % (who, why))
        print("Game width: theme.css rule %s; %d of %d game pages are on it (the rest keep their own width until their PR)."
              % ("ok" if not any(w == THEME for w, _ in problems) else "BROKEN", adopted, total))
        rc |= 1 if problems else 0
    return rc


if __name__ == "__main__":
    sys.exit(main())
