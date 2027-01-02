#!/usr/bin/env python3
# ci-shards: Large-screen layer (schools/assets/large-screen.js: every MIGRATED page carries the layer's tag once, written from data/large-screen.json; each page's zoom at 1920x955, 2560x1310, 1366x650 and 390x844 equal to this script's own reading of rules a-f; a session played on each page at each size, and in Aa at the two large sizes, with the answer controls and Next above the fold, no sideways scroll and every media query answering as on the unzoomed page; the zoom following Aa switched during play and the page told when the zoom changes; planted faults caught) | | 12
# ci-deps: docs/rules/game-roster.md schools/assets/large-screen.js data/large-screen.json scripts/apply-large-screen.py scripts/measure-large-screen.py scripts/measure-phone-fit.py scripts/check-site.py scripts/check-answer-lock.py scripts/plant_common.py games/maffscards/ games/factor-race/ games/surd-simplifier/ games/negative-number-line/ games/bearing-blitz/ games/bigger-bit/ schools/assets/inequality-line.js games/core-maths-paper1/ games/its-just-base-60-bruv/ games/d-by-dx-why/ schools/assets/plot.js games/its-on-sale/ games/equatle/ games/3-gon-line-up/ games/six-sevens-bruv/ games/like-terms-collector/ games/prime-or-composite/ games/free-daily-pizza/ games/sums-in-disguise/ games/higher-power/ games/some-thingies/ games/venn-diagrams-again/ games/as-you-can-see/ games/y-so-steep/
"""The large-screen layer: who loads it, what each page's zoom must be, and that a zoomed page still works
(SR-34's goal; contract LARGE-SCREEN-LAYER, 26 Nov 2026).

    python -X utf8 scripts/check-large-screen.py                 # everything: static, every page in the browser, the plants
    python -X utf8 scripts/check-large-screen.py --static        # the lists, the tags and data/large-screen.json only
    python -X utf8 scripts/check-large-screen.py --only base-60  # browser units whose name holds this text (no plants)
    python -X utf8 scripts/check-large-screen.py --selftest      # the planted faults only
    python -X utf8 scripts/check-large-screen.py --shots DIR     # also save a screenshot of each screen (1920x955, 1366x650)
    python -X utf8 scripts/check-large-screen.py --engines chromium,firefox,webkit   # the default in CI

schools/assets/large-screen.js scales a page up with CSS zoom on a large window, choosing the zoom for that page and
that window (its header has the rule, a to f). A page gets it from one tag before </head>, written by
scripts/apply-large-screen.py from the lists below and from data/large-screen.json, which
scripts/measure-large-screen.py writes (never a hand):

    <script src="/schools/assets/large-screen.js" data-need="742" data-need-aa="790" data-pointer="none"></script>

STATIC (unit "static"). Fails when:
  1. a MIGRATED page does not carry the tag exactly once, inside <head>, after every stylesheet the head names (the
     layer reads the page's breakpoints as the tag runs); or any page not on MIGRATED carries it;
  2. a MIGRATED page has no entry in data/large-screen.json, or the entry is not current: its thresholds are not the
     ones this script reads from the page and its stylesheets today, its need or its need_aa (the need measured in
     Aa; contract LARGE-SCREEN-AA-REFRESH, 2 Dec 2026) is not a positive whole number, or the tag's data-need is not
     the entry's need, or its data-need-aa not the entry's need_aa;
  3. the tag's data-pointer is not what this script works out: "none" for a page whose scripts never read clientX,
     clientY, pageX or pageY; "verified" for one that does and is on POINTER_VERIFIED; "held" for one that does and
     is not. A POINTER_VERIFIED page that reads no pointer, or is not MIGRATED, fails too;
  4. a page carries <html data-large-screen="off"> without an OPT_OUT entry and reason, or an OPT_OUT entry's page
     does not carry it, is not MIGRATED or does not exist;
  5. a size condition in a page's media queries is one this script cannot read (the layer would refuse to zoom);
  6. THE RULE (canon 7.5.9; contract LARGE-SCREEN-RULE, 1 Dec 2026): every game page (games/<slug>/index.html for a
     numbered roster row, any section, unlisted included) is on exactly one of MIGRATED and NOT_YET. A page on
     neither, or on both, fails; so does a NOT_YET entry that is not a roster game page, or one listed twice. OPT_OUT
     pages are MIGRATED pages that carry data-large-screen="off" (rule 4), so they count as MIGRATED here;
  7. NOT_YET only shrinks: an entry that is not on the base's NOT_YET fails (the pull request's base commit, read
     with git show as check-look-signoff.py reads its base; locally the merge base with origin/main). A base with no
     NOT_YET is the baseline. So a new game page is MIGRATED (or OPT_OUT, with its reason) in the PR that adds it, and
     the roster is one of this check's ci-deps so that PR runs it;
  8. ONE CONVERSION (canon 7.5.9; contract LARGE-SCREEN-ZOOM-HELPER, 2 Dec 2026): a game page (games/*/index.html,
     on the layer or not) or a verifier (scripts/verify-*.py) reads the root's zoom by itself: getComputedStyle(...)
     .zoom (or ["zoom"], or getPropertyValue("zoom")), the root's style.zoom (document.documentElement, or a name the
     file gives it), currentCSSZoom, or the --maffs-large-zoom property. Under zoom a box and the window are in screen
     px and a CSS length in the page's own; the one conversion is the layer's, MaffsLargeScreen.toPage(px) or
     MaffsLargeScreen.zoom() ((window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : 1) on a page that may be off the
     layer). The layer and this script are not scanned: theirs are the reads the rule sends everyone to.
NOT_YET is a block of slugs in one string, not a list of paths: ci-deps.py reads every literal that names a game as a
game this check tests, which would put all of NOT_YET's games on this browser check's selection. Only rules 1, 6 and 7
read it; no browser unit plays a NOT_YET page.

IN THE BROWSER. At 1920x955 and 2560x1310 (real 1080p and 1440p browser windows) and at 1366x650 and 390x844 (both
must stay unzoomed), each page is played with the game's own lock-hint (canon 7.6.0; ROUTES below for what a hint
does not say), a wrong answer every time, on a seed the measurement never used. Three kinds of unit:
  "<slug> <engine>"        in Chromium, Firefox and WebKit, at all four sizes: the start screen, the first question
                           and Next after a wrong answer;
  "<slug> session WxH"     in Chromium, at the two large sizes: a whole session to the results screen (the two sizes
                           the layer leaves alone are not played through: CHECK-ROOM, 1 Jan 2027);
  "<slug> session aa WxH"  in Chromium, at the two large sizes: a whole session in Aa, entered as a student enters it
                           (the page's own Aa toggle pressed once after it loads, <body> then carrying class
                           "accessible"; ROUTES' "aa" for a toggle that is not #a11yToggle; a page that shows its
                           toggle only once play begins has it pressed then, before the first question is read).
(A whole session in every engine at every size is 84 sessions of up to 90 s, and one CI line has about 110 s, canon
7.8.1; at zoom 1 the layer changes nothing on the page.) On every screen reached:
  - the page's zoom is the one THIS script works out from rules a-f: its own parse of the page's media queries
    (never the layer's), the need from data/large-screen.json (need_aa in Aa) and the pointer scan;
  - where the page is zoomed: the answer controls on every question, and Next after every answer, end above the
    fold; no screen scrolls sideways unless the unzoomed page at the effective size does too; the layer's own
    account of the engine is "vh zoomed" or "vh not zoomed";
  - where the page is zoomed, before anything is pressed: every media query in the page's readable sheets answers
    as it does on an unzoomed window of the effective size (the page loaded with the layer not served at
    window / zoom, rounded down and rounded up: one of the two); and 100vh still ends at the bottom of the screen
    (the body is no taller than the window unless it is on the unzoomed page too);
  - a POINTER_VERIFIED page passes its measured pointer test under zoom (POINTER_TESTS), in every engine.
AFTER LOAD (contract LARGE-SCREEN-AA-REFRESH, 2 Dec 2026), two Chromium units:
  "aa-switch"    the first MIGRATED page whose need_aa sets a lower zoom than its need at 1920x955 and which shows its
                 Aa toggle during a question, loaded in normal mode and played to its first question, then Aa pressed: the zoom becomes the Aa reading, the answer
                 controls end above the fold, and the window got exactly one resize event (the layer's; the window
                 itself is never resized); a run of the layer that keeps the zoom fires none; Aa pressed off again
                 brings the normal zoom back the same way;
  "zoom-change"  Higher Power's Pairs at 2560x1310, the window resized to 1920x955 with the grid up (across a zoom
                 step), then back: each time, once the zoom has changed, the grid ends above the fold and is as a
                 fresh layout leaves it (a resize event sent by this check afterwards moves no card).
The start and results screens are reported, not judged against the fold (start screens are report-only, canon 7.6.1).
An engine whose zoom the layer refuses (state().by starts "engine") leaves the page unzoomed and working: that is
reported loudly on every run, never failed, because no rule is then broken, only unused.

PLANTS (unit "plants"; each must FAIL; plant_common, so a plant that did not apply fails the run):
  rule c removed from the layer (a page zooms across one of its own height breakpoints);
  rule d removed (a page's zoom ignores its height need);
  rule e removed (a page that reads clientX zooms without being on POINTER_VERIFIED);
  the layer ignoring data-need-aa (aa-switch: the zoom stays the normal reading in Aa);
  the layer not dispatching resize after a zoom change (zoom-change: the grid is not laid out under the new zoom);
  a MIGRATED page without the tag;
  and the static faults: the tag twice, an unlisted page with the tag, an unlisted opt-out, a tag whose need is not
  the data's, a tag whose data-need-aa is not the data's, a tag marked "verified" for a page not on the list, a stale entry (a breakpoint added to the page),
  a game page on neither MIGRATED nor NOT_YET, and a page added to NOT_YET (both planted in this script's own source);
  rule 8: a game page given getComputedStyle(document.documentElement).zoom; and every form rule 8 names read as a
  fault from a line of text, with the layer's own two calls read as none.
"""
import argparse
import asyncio
import importlib.util
import json
import math
import os
import pathlib
import re
import shutil
import sys
import tempfile

BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts"))
import plant_common as pc  # noqa: E402

LAYER = "schools/assets/large-screen.js"
LAYER_URL = "/" + LAYER
DATA = "data/large-screen.json"

# Pages that load the layer: the pilot's seven (contract LARGE-SCREEN-LAYER), and d by dx? Why? (contract D-BY-DX-GRAPH,
# 27 Nov 2026: Jon's "bigger answer boxes" on a 2560 px screen). The rest join in the rollout (todo
# LARGE-SCREEN-ROLLOUT), through this list and apply-large-screen.py, never by hand.
MIGRATED = [
    "games/maffscards/index.html",
    "games/factor-race/index.html",
    "games/surd-simplifier/index.html",
    "games/negative-number-line/index.html",
    "games/bearing-blitz/index.html",
    "games/core-maths-paper1/index.html",
    "games/its-just-base-60-bruv/index.html",
    "games/d-by-dx-why/index.html",
    # The first batch of contract LARGE-SCREEN-RULE (1 Dec 2026), joined from NOT_YET.
    "games/its-on-sale/index.html",
    "games/equatle/index.html",
    "games/3-gon-line-up/index.html",
    "games/six-sevens-bruv/index.html",
    "games/like-terms-collector/index.html",
    "games/prime-or-composite/index.html",
    "games/free-daily-pizza/index.html",
    "games/sums-in-disguise/index.html",
    # Contract LARGE-SCREEN-ZOOM-HELPER (2 Dec 2026), joined from NOT_YET once its Pairs grid was sized in the page's own px.
    "games/higher-power/index.html",
    # Contract LARGE-SCREEN-AA-REFRESH (2 Dec 2026), joined from NOT_YET once the layer read a need measured in Aa.
    "games/some-thingies/index.html",
    # Contract VENN-DIAGRAMS-AGAIN-REBUILD (2 Dec 2026): a rebuilt game joins in its own build (canon 7.5.9).
    "games/venn-diagrams-again/index.html",
    # Contract AS-YOU-CAN-SEE-FIX-LIST (2 Dec 2026), joined from NOT_YET in the build that listed it (canon 7.5.9).
    "games/as-you-can-see/index.html",
    # Contract Y-SO-STEEP-REDESIGN (2 Dec 2026): a rebuilt game joins in its own build (canon 7.5.9).
    "games/y-so-steep/index.html",
    # Contract FREE-TEXT (15 Dec 2026): The Bracket Factor joins in the build that gave it a typed answer box (canon 7.5.9).
    "games/bracket-factor/index.html",
    # Contract LEND-ME-A-FIVER (18 Dec 2026): a new game joins the layer in the PR that adds it (canon 7.5.9).
    "games/lend-me-a-fiver/index.html",
    # Contract MAFFS-IT-PLOT-IT (22 Dec 2026): a new game joins the layer in the PR that adds it (canon 7.5.9).
    "games/maffs-it-then-plot-it-bruv/index.html",
    # Contract BIGGER-BIT (29 Dec 2026): a new game joins the layer in the PR that adds it (canon 7.5.9).
    "games/bigger-bit/index.html",
    # Contract RTFQ (29 Dec 2026).
    "games/rtfq/index.html",
    # Contract WALKED-ON-THE-BUS (29 Dec 2026).
    "games/walked-on-the-bus/index.html",
    # Contract ITS-ALL-GREEK (29 Dec 2026).
    "games/its-all-greek-to-me/index.html",
    # Contract BIG-SCREENS, batch 1 (29 Dec 2026).
    "games/split-it/index.html",
    "games/think-of-a-number/index.html",
    # Contract BIG-SCREENS, batch 2 (30 Dec 2026).
    "games/sequence-solver/index.html",
    "games/formula-plug-in/index.html",
    "games/circle-theorem-spotter/index.html",
    "games/index-laws/index.html",
    "games/correlation-or-coincidence/index.html",
    "games/unit-converter/index.html",
    # Contract BIG-SCREENS, batch 3 (30 Dec 2026).
    "games/percentage-flip/index.html",
    "games/fraction-equivalence/index.html",
    "games/formula-forge/index.html",
    # Contract BIG-SCREENS, batch 4 (30 Dec 2026).
    "games/standard-form-blitz/index.html",
    "games/formula-unlocked/index.html",
    "games/estimation-engine/index.html",
    "games/prime-factorisation/index.html",
    "games/graph-transformer/index.html",
    # Contract BIG-SCREENS, batch 6 (30 Dec 2026).
    "games/quadratic-factoriser/index.html",
    "games/i-dropped-my-ice-cream/index.html",
    "games/word-problem-decoder/index.html",
    "games/angle-ace/index.html",
    # Contract BIG-SCREENS, batch 5 (30 Dec 2026).
    "games/integration-duel/index.html",
    "games/terrible-advice/index.html",
    "games/linear-equation-solver/index.html",
    "games/maths-court/index.html",
    "games/distinctly-average/index.html",
    # Contract BIG-SCREENS, batch 8 (30 Dec 2026).
    "games/its-a-sine/index.html",
    "games/growth-and-decay/index.html",
    "games/squared-squirrel/index.html",
    "games/eigenvector-engine/index.html",
    "games/52dle/index.html",
    "games/simultaneous-solver/index.html",
    # Contract BIG-SCREENS, batch 7 (30 Dec 2026).
    "games/differentiation-duel/index.html",
    "games/spot-the-muppet/index.html",
    "games/how-many-parts/index.html",
    "games/proof-builder/index.html",
    "games/expected-damage/index.html",
    # Contract BIG-SCREENS, batch 9 (30 Dec 2026).
    "games/probability-paradox/index.html",
    "games/matrix-crunch/index.html",
    "games/better-value/index.html",
    "games/coordinate-geometry-dash/index.html",
    # Contract BIG-SCREENS, batch 10 (30 Dec 2026).
    "games/force-resolver/index.html",
    "games/equation-builder/index.html",
    "games/log-laws/index.html",
    "games/binomial-blaster/index.html",
    # Contract BIG-SCREENS, batch 11 (30 Dec 2026).
    "games/normal-navigator/index.html",
    "games/proportion-blaster/index.html",
    "games/trig-identity-duel/index.html",
    "games/screening-room/index.html",
    "games/trig-worms/index.html",
    # Contract BIG-SCREENS, batch 12 (31 Dec 2026).
    "games/eigenvalue-extractor/index.html",
    "games/test-the-claim/index.html",
    "games/dimension-checker/index.html",
    "games/characteristic-quest/index.html",
    "games/moments-master/index.html",
    "games/partial-fractions-duel/index.html",
    # Contract BIG-SCREENS, batch 13 (31 Dec 2026).
    "games/gradient-hunter/index.html",
    # Contract BIG-SCREENS, batch 14 (31 Dec 2026): the three calculator papers, once check-calc-dock reads the layer's own rule.
    "games/core-maths-paper2a/index.html",
    "games/core-maths-paper2b/index.html",
    "games/core-maths-paper2c/index.html",
    # Contract BIG-SCREENS, driver gaps (31 Dec 2026): a ROUTES entry lets the driver play the page to the end.
    "games/truth-buster/index.html",
    "games/wrong-on-the-internet/index.html",
    # Contract BIG-SCREENS, driver gaps 2 (31 Dec 2026).
    "games/fermi-lab/index.html",
    "games/factor-theorem/index.html",
    # Contract BIG-SCREENS, driver gaps 4 (31 Dec 2026).
    "games/probability-pioneer/index.html",
    "games/take-a-walk/index.html",
    "games/who-ate-all-the-pies/index.html",
    "games/possibly-maybe/index.html",
    "games/expectation-station/index.html",
]

# Pages that carry <html data-large-screen="off">, each with its reason.
OPT_OUT = {}

# Game pages not on the layer yet (rule 6), by slug, one string (the docstring says why). It may only shrink (rule 7):
# a page leaves it for MIGRATED, measured and tagged, in batches; nothing is ever added. Generated once by contract
# LARGE-SCREEN-RULE (1 Dec 2026) from the roster's pages that were not MIGRATED, sorted.
NOT_YET_SLUGS = """
boolean-blitz cast-away
complex-converter component-crusher constructions-lab

curling-friction decimal-detective
estimation-golf
four-quadrant-explorer
given-that glorious-gantt graph-sketcher
i-found-a-mark
just-pythag-it-bruv modular-battle
new-shapes
prisoners-dilemma
seven-bridges shape-shifter
spot-the-error stat-attack suvat tax-theft
trig-wars
truth-will-set-you-free whose-side-are-you-on scale-factor-scaling chart-interrogator
"""
NOT_YET = ["games/%s/index.html" % s for s in NOT_YET_SLUGS.split()]

# Pages that read the pointer's position and may be zoomed all the same: each has a measured test under zoom in
# POINTER_TESTS, run by this check. A page that reads the pointer and is not here is held at zoom 1 (rule e).
POINTER_VERIFIED = {
    "games/bigger-bit/index.html": "both pointer reads are fractions of an element's own box (the number line's nearest(): clientX - rect.left over "
                                   "rect.width; the graph tap: the same on the plot's root), so both are in screen px and zoom cancels; measured by "
                                   "bigger_bit_pointer: presses on three ticks put an end on each, presses on each region's letter select that region",
    "games/bearing-blitz/index.html": "the needle's bearing is worked out from the pointer as a fraction of the canvas's own "
                                      "box (clientX - rect.left over rect.width), so both are in screen px and zoom cancels; "
                                      "measured by bearing_blitz_pointer: 8 clicks and a drag, each within 1 degree",
}

MIN_W, EFF_W, EFF_H, MAX_Z, MIN_Z, STEPS, EPS = 1500, 1280, 720, 1.6, 1.1, 20, 1e-9
ZOOM_SIZES = [(1920, 955), (2560, 1310)]
FLAT_SIZES = [(1366, 650), (390, 844)]
SHOT_SIZES = [(1920, 955), (1366, 650)]
ENGINES = ["chromium", "firefox", "webkit"]
MAX_QUESTIONS = 60
CHECK_SEED = 7            # never one of measure-large-screen.py's seeds: the check plays a session the data did not see

# ---------------------------------------------------------------------------------------------------- reading a page
TAG_RE = re.compile(r'<script\b[^>]*\bsrc=["\']%s["\'][^>]*>\s*</script>' % re.escape(LAYER_URL), re.I)
ATTR_RE = lambda name: re.compile(r'\b%s=["\']([^"\']*)["\']' % re.escape(name))   # noqa: E731
OFF = re.compile(r"<html\b[^>]*\bdata-large-screen\s*=\s*[\"']off[\"']", re.I)
STYLE_RE = re.compile(r"<style\b([^>]*)>(.*?)</style>", re.S | re.I)
LINK_RE = re.compile(r"<link\b[^>]*>", re.I)
SCRIPT_RE = re.compile(r"<script\b([^>]*)>(.*?)</script>", re.S | re.I)
MEDIA_AT = re.compile(r"@media\b([^{;]*)\{")
IMPORT_AT = re.compile(r"@import\s+(?:url\()?\s*[\"']?([^\"')\s;]+)[\"']?\s*\)?([^;]*);")
COMMENT = re.compile(r"/\*.*?\*/", re.S)
POINTER = re.compile(r"\b(?:client|page)[XY]\b")
UNIT = {"px": 1, "em": 16, "rem": 16}
CLASSIC = re.compile(r"(min|max)-(?:device-)?(width|height)\s*:\s*([\d.]+)(px|r?em)?(?![\w.%])")
RANGE_A = re.compile(r"\b(?:device-)?(width|height)\s*(<=|>=|<|>)\s*([\d.]+)(px|r?em)\b")
RANGE_B = re.compile(r"([\d.]+)(px|r?em)\s*(<=|>=|<|>)\s*(?:device-)?(width|height)\b")
FEATURE = re.compile(r"(?:^|[^a-z-])((?:min-|max-)?(?:device-)?(?:width|height))\b")
KIND = {">=": "ge", "<=": "le", ">": "gt", "<": "lt"}
FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}
AA_CLASSES = ("accessible", "accessible-mode")      # the classes a page's Aa toggle may put on <body>
SKIP_DIRS = {".git", "node_modules", "_site", "vendor"}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def parse_media(text):
    """([(dim, kind, T)], problem or None) for one media query list. kind: ge (min-, >=), le (max-, <=), gt, lt."""
    t = text.lower()
    out, bad = [], None
    for m in CLASSIC.finditer(t):
        if not m.group(4) and float(m.group(3)) != 0:
            bad = "a length with no unit"
        out.append((m.group(2), "ge" if m.group(1) == "min" else "le", float(m.group(3)) * UNIT.get(m.group(4), 0)))
    for m in RANGE_A.finditer(t):
        out.append((m.group(1), KIND[m.group(2)], float(m.group(3)) * UNIT[m.group(4)]))
    for m in RANGE_B.finditer(t):
        out.append((m.group(4), KIND[FLIP[m.group(3)]], float(m.group(1)) * UNIT[m.group(2)]))
    if len(out) < len(FEATURE.findall(t)):
        bad = "a size condition this script cannot read"
    return out, bad


def local_path(root, rel, href):
    """The file a page's same-origin href names, or None for another origin."""
    href = href.split("#")[0].split("?")[0]
    if re.match(r"^(?:[a-z][a-z0-9+.-]*:)?//", href, re.I) or re.match(r"^[a-z][a-z0-9+.-]*:", href, re.I):
        return None
    if href.startswith("/"):
        return root / href.lstrip("/")
    return (root / rel).parent / href


def css_media(css, root, rel, seen, problems):
    """Every media query list in a stylesheet's text, following local @imports."""
    css = COMMENT.sub("", css)
    out = [m.group(1).strip() for m in MEDIA_AT.finditer(css)]
    for m in IMPORT_AT.finditer(css):
        if m.group(2).strip():
            out.append(m.group(2).strip())
        p = local_path(root, rel, m.group(1))
        if p is not None and p not in seen:
            seen.add(p)
            if p.is_file():
                out.extend(css_media(read(p), root, p.relative_to(root).as_posix(), seen, problems))
            else:
                problems.append("an @import of %s, which does not exist" % m.group(1))
    return out


def page_facts(root, rel):
    """What the layer's rule needs to know about a page, read from its source and its same-origin stylesheets and
    scripts: {"thresholds": sorted [[dim, kind, T]], "pointer": bool, "problems": [...], "media": [texts]}."""
    src = read(root / rel)
    media, problems, seen = [], [], set()
    for attrs, body in STYLE_RE.findall(src):
        m = ATTR_RE("media").search(attrs)
        if m:
            media.append(m.group(1))
        media.extend(css_media(body, root, rel, seen, problems))
    for tag in LINK_RE.findall(src):
        rel_attr = ATTR_RE("rel").search(tag)
        href = ATTR_RE("href").search(tag)
        if not rel_attr or "stylesheet" not in rel_attr.group(1).lower() or not href:
            continue
        p = local_path(root, rel, href.group(1))
        if p is None:
            continue                                   # another origin: the layer cannot read it and skips it too
        m = ATTR_RE("media").search(tag)
        if m:
            media.append(m.group(1))
        if p not in seen:
            seen.add(p)
            if p.is_file():
                media.extend(css_media(read(p), root, p.relative_to(root).as_posix(), seen, problems))
            else:
                problems.append("a stylesheet %s that does not exist" % href.group(1))
    th = set()
    for text in media:
        got, bad = parse_media(text)
        if bad:
            problems.append('%s in "@media %s"' % (bad, text))
        th.update(x for x in got if x[2] > 0)
    pointer = False
    for attrs, body in SCRIPT_RE.findall(src):
        s = ATTR_RE("src").search(attrs)
        if s:
            p = local_path(root, rel, s.group(1))
            if p is not None and p.resolve() == (root / LAYER).resolve():
                continue                               # the layer itself (its header names clientX)
            body = read(p) if p is not None and p.is_file() else ""
        if POINTER.search(body):
            pointer = True
    return {"thresholds": sorted([d, k, t] for d, k, t in th), "pointer": pointer, "problems": problems, "media": media}


def pointer_status(rel, facts):
    return "none" if not facts["pointer"] else ("verified" if rel in POINTER_VERIFIED else "held")


def steps(limit, strict):
    return math.ceil(limit * STEPS - EPS) - 1 if strict else math.floor(limit * STEPS + EPS)


def expected_zoom(W, H, facts, need, pointer, opted_out=False):
    """(zoom, the rule that limited it): this script's own reading of the layer's rules a-f."""
    if opted_out:
        return 1.0, "opt-out"
    if W < MIN_W:
        return 1.0, "a: window under %d px wide" % MIN_W
    if not need or need <= 0:
        return 1.0, "d: no measured height need"
    if pointer not in ("none", "verified"):
        return 1.0, "e: pointer use not verified"
    if facts["problems"]:
        return 1.0, "c: " + facts["problems"][0]
    best = (steps(MAX_Z, False), "f: upper limit %s" % MAX_Z)
    caps = [(steps(W / EFF_W, False), "b: effective width %d" % EFF_W),
            (steps(H / EFF_H, False), "b: effective height %d" % EFF_H),
            (steps(H / need, False), "d: height need %d" % need)]
    for dim, kind, t in facts["thresholds"]:
        v = W if dim == "width" else H
        name = {"ge": "min-%s:%gpx", "le": "max-%s:%gpx", "gt": "%s > %gpx", "lt": "%s < %gpx"}[kind] % (dim, t)
        if kind in ("ge", "lt") and v >= t:
            caps.append((steps(v / t, False), "c: breakpoint " + name))
        if kind in ("le", "gt") and v > t:
            caps.append((steps(v / t, True), "c: breakpoint " + name))
    for k, by in caps:
        if k < best[0]:
            best = (k, by)
    z = best[0] / STEPS
    if z < MIN_Z - EPS:
        return 1.0, best[1] + " (under %s: no zoom)" % MIN_Z
    return z, best[1]


def tag_for(need, need_aa, pointer):
    return '<script src="%s" data-need="%d" data-need-aa="%d" data-pointer="%s"></script>' % (LAYER_URL, need, need_aa, pointer)


def load_data(root):
    p = root / DATA
    if not p.is_file():
        return {}
    return json.loads(read(p)).get("pages", {})


FIXTURE_DIR = ("scripts", "fixtures")      # synthetic pages for other checks: not site pages (_config.yml leaves scripts/ out of the site)


def html_pages(root):
    for p in sorted(root.rglob("*.html")):
        rel = p.relative_to(root)
        if SKIP_DIRS & set(rel.parts) or rel.parts[:2] == FIXTURE_DIR:
            continue
        yield rel.as_posix(), p


# ---------------------------------------------------------------------------------------------------- the two lists
THIS = "scripts/check-large-screen.py"


def roster_pages():
    """games/<slug>/index.html for every numbered roster row, in roster order (bank_common's reader, the one every
    roster parser shares; the withdrawn row, numbered "—", is no game page)."""
    return ["games/%s/index.html" % s for s in mpf().bc.roster_levels()[1]]


def lists_from_source(text):
    """{"MIGRATED": [...], "NOT_YET": [...] or None} as a copy of this script's text assigns them (None: that text
    has no NOT_YET, as before LARGE-SCREEN-RULE)."""
    import ast
    got = {}
    for node in ast.parse(text).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in ("MIGRATED", "NOT_YET_SLUGS"):
                got[name] = ast.literal_eval(node.value)
    return {"MIGRATED": got.get("MIGRATED", []),
            "NOT_YET": None if "NOT_YET_SLUGS" not in got else ["games/%s/index.html" % s for s in got["NOT_YET_SLUGS"].split()]}


def base_not_yet(root=BASE, env=None):
    """The base's NOT_YET (rule 7), or None when the base has none. The base is the pull request's base commit (its
    event), else the merge base with origin/main (on main itself, HEAD: nothing to compare). Fails closed: a git
    error raises, and the static unit reports it (check-look-signoff.py's base_warn(), the same steps)."""
    import subprocess
    env = os.environ if env is None else env
    if env.get("GITHUB_EVENT_NAME") == "pull_request":
        with open(env["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
            base = json.load(f)["pull_request"]["base"]["sha"]
    else:
        base = subprocess.run(["git", "merge-base", "origin/main", "HEAD"], cwd=root, capture_output=True, text=True,
                              check=True).stdout.strip()
    if subprocess.run(["git", "cat-file", "-e", base + "^{commit}"], cwd=root, capture_output=True).returncode:
        subprocess.run(["git", "fetch", "--no-tags", "--depth=1", "origin", base], cwd=root, capture_output=True,
                       text=True, check=True)
    if not subprocess.run(["git", "ls-tree", "--name-only", base, "--", THIS], cwd=root, capture_output=True,
                          text=True, check=True).stdout.strip():
        return None
    src = subprocess.run(["git", "show", "%s:%s" % (base, THIS)], cwd=root, capture_output=True, text=True,
                         encoding="utf-8", check=True).stdout
    return lists_from_source(src)["NOT_YET"]


def list_faults(root, migrated, not_yet, base=None, roster=None):
    """Rules 6 and 7. roster: the game pages (default: the roster's); a page that does not exist under root is not
    judged (the self-test's partial copy). base: the base's NOT_YET, or None for no comparison."""
    roster = roster_pages() if roster is None else roster
    fails = []
    for rel in sorted(set(x for x in not_yet if not_yet.count(x) > 1)):
        fails.append("%s: on NOT_YET twice" % rel)
    for rel in roster:
        if not (root / rel).is_file():
            continue
        on = [n for n, lst in (("MIGRATED", migrated), ("NOT_YET", not_yet)) if rel in lst]
        if not on:
            fails.append("%s: a roster game page on neither MIGRATED nor NOT_YET: a new game joins the large-screen layer "
                         "in the PR that adds it (canon 7.5.9: measure-large-screen.py, then apply-large-screen.py)" % rel)
        elif len(on) == 2:
            fails.append("%s: on both MIGRATED and NOT_YET" % rel)
    for rel in not_yet:
        if rel not in roster:
            fails.append("%s: on NOT_YET but not a roster game page (take it off)" % rel)
    if base is not None:
        for rel in not_yet:
            if rel not in base:
                fails.append("%s: added to NOT_YET, which may only shrink (rule 7; canon 7.5.9): a game page joins "
                             "MIGRATED, or OPT_OUT with its reason" % rel)
    return fails


# ---------------------------------------------------------------------------------------------------- rule 8
# A reading of the root's zoom that is not the layer's own conversion. Each is (what it is, pattern).
ZOOM_READS = [
    ("getComputedStyle(...).zoom", re.compile(r"getComputedStyle\s*\([^()]*(?:\([^()]*\)[^()]*)*\)\s*"
                                              r"(?:\.\s*zoom\b|\[\s*[\"']zoom[\"']\s*\]|\.\s*getPropertyValue\s*\(\s*[\"']zoom[\"'])")),
    ("the root's style.zoom", re.compile(r"\bdocumentElement\s*\.\s*style\s*(?:\.\s*zoom\b|\[\s*[\"']zoom[\"']\s*\]"
                                         r"|\.\s*getPropertyValue\s*\(\s*[\"']zoom[\"'])")),
    ("currentCSSZoom", re.compile(r"\bcurrentCSSZoom\b")),
    ("the --maffs-large-zoom property", re.compile(r"--maffs-large-zoom\b")),
]
ROOT_ALIAS = re.compile(r"\b([A-Za-z_$][\w$]*)\s*=\s*document\s*\.\s*documentElement\b(?!\s*\.)")
ZOOM_SCANNED = ("games/*/index.html", "scripts/verify-*.py")


def zoom_reads(text):
    """[(line number, what)] for every reading of the root's zoom in a file's text that rule 8 forbids."""
    found = []
    pats = list(ZOOM_READS)
    for name in sorted(set(ROOT_ALIAS.findall(text))):
        pats.append(("the root's style.zoom (as %s)" % name,
                     re.compile(r"(?<![\w$.])%s\s*\.\s*style\s*(?:\.\s*zoom\b|\[\s*[\"']zoom[\"']\s*\]"
                                r"|\.\s*getPropertyValue\s*\(\s*[\"']zoom[\"'])" % re.escape(name))))
    for what, pat in pats:
        for m in pat.finditer(text):
            found.append((text.count("\n", 0, m.start()) + 1, what))
    return sorted(set(found))


def zoom_read_faults(root):
    """Rule 8, over every game page and verifier under root."""
    fails = []
    for pattern in ZOOM_SCANNED:
        for p in sorted(root.glob(pattern)):
            rel = p.relative_to(root).as_posix()
            for line, what in zoom_reads(read(p)):
                fails.append("%s:%d: rule 8: reads the zoom by itself (%s): convert screen px to the page's px with "
                             "MaffsLargeScreen.toPage(px), or divide by (window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : 1) "
                             "(canon 7.5.9)" % (rel, line, what))
    return fails


# ---------------------------------------------------------------------------------------------------- the static check
def check_static(root, migrated=None, not_yet=None, base=None, roster=None):
    """Every failure as a line of text; empty when the tree passes. base: the base's NOT_YET (rule 7), or None."""
    migrated = MIGRATED if migrated is None else migrated
    not_yet = NOT_YET if not_yet is None else not_yet
    fails = list_faults(root, migrated, not_yet, base, roster)
    if not (root / LAYER).is_file():
        return fails + ["%s does not exist" % LAYER]
    # Aa is on when <body> carries "accessible" or "accessible-mode" (boolean-blitz and truth-will-set-you-free use the
    # second, which opendyslexic.css honours): the layer's aaOn() must read both, or those pages are zoomed on the wrong need.
    m_aa = re.search(r"function aaOn\(\)\s*\{(.*?)\}", read(root / LAYER), re.S)
    for cls in AA_CLASSES:
        if not m_aa or "'%s'" % cls not in m_aa.group(1):
            fails.append('%s: aaOn() does not read class "%s" on <body>, so a page whose Aa toggle sets it is zoomed on the wrong need' % (LAYER, cls))
    data = load_data(root)
    pages = dict(html_pages(root))
    for rel in migrated:
        p = pages.get(rel)
        if p is None:
            fails.append("%s: on MIGRATED but does not exist" % rel)
            continue
        src = read(p)
        tags = TAG_RE.findall(src)
        if len(tags) != 1:
            fails.append("%s: carries the %s tag %d times (expected once)" % (rel, LAYER_URL, len(tags)))
            continue
        at, head_end = TAG_RE.search(src).start(), src.lower().find("</head>")
        if head_end < 0 or at > head_end:
            fails.append("%s: the %s tag is not inside <head>" % (rel, LAYER_URL))
        elif re.search(r"<style\b|<link\b[^>]*stylesheet", src[at:head_end], re.I):
            fails.append("%s: a stylesheet follows the %s tag inside <head> (the layer reads the page's breakpoints as "
                         "the tag runs)" % (rel, LAYER_URL))
        facts = page_facts(root, rel)
        for prob in facts["problems"]:
            fails.append("%s: %s (the layer would refuse to zoom)" % (rel, prob))
        entry = data.get(rel)
        need_attr, ptr_attr = ATTR_RE("data-need").search(tags[0]), ATTR_RE("data-pointer").search(tags[0])
        if entry is None:
            fails.append("%s: no entry in %s (run scripts/measure-large-screen.py)" % (rel, DATA))
        else:
            need = entry.get("need")
            if type(need) is not int or need <= 0:
                fails.append("%s: its need in %s is %r, not a positive whole number" % (rel, DATA, need))
            if entry.get("thresholds") != facts["thresholds"]:
                fails.append("%s: its entry in %s is not current: the page's breakpoints are now %s, measured with %s "
                             "(run scripts/measure-large-screen.py)" % (rel, DATA, facts["thresholds"], entry.get("thresholds")))
            if not need_attr or need_attr.group(1) != str(need):
                fails.append("%s: the tag's data-need is %s, the data's need is %r (run scripts/apply-large-screen.py)"
                             % (rel, need_attr.group(1) if need_attr else "missing", need))
            need_aa, aa_attr = entry.get("need_aa"), ATTR_RE("data-need-aa").search(tags[0])
            if type(need_aa) is not int or need_aa <= 0:
                fails.append("%s: its need_aa in %s is %r, not a positive whole number (run scripts/measure-large-screen.py)" % (rel, DATA, need_aa))
            if not aa_attr or aa_attr.group(1) != str(need_aa):
                fails.append("%s: the tag's data-need-aa is %s, the data's need_aa is %r (run scripts/apply-large-screen.py)"
                             % (rel, aa_attr.group(1) if aa_attr else "missing", need_aa))
        want = pointer_status(rel, facts)
        if not ptr_attr or ptr_attr.group(1) != want:
            fails.append('%s: the tag\'s data-pointer is %s, expected "%s" (%s)'
                         % (rel, '"%s"' % ptr_attr.group(1) if ptr_attr else "missing", want,
                            "its scripts read the pointer's position" if facts["pointer"] else "its scripts never read the pointer's position"))
    for rel, p in pages.items():
        src = read(p)
        if rel not in migrated and TAG_RE.search(src):
            fails.append("%s: carries the %s tag but is not on MIGRATED (the lists, then apply-large-screen.py)" % (rel, LAYER_URL))
        if OFF.search(src) and rel not in OPT_OUT:
            fails.append('%s: carries data-large-screen="off" with no OPT_OUT entry and reason' % rel)
    for rel, reason in OPT_OUT.items():
        if not str(reason).strip():
            fails.append("%s: OPT_OUT entry has no reason" % rel)
        if rel not in pages:
            fails.append("%s: on OPT_OUT but does not exist" % rel)
            continue
        if rel not in migrated:
            fails.append("%s: on OPT_OUT but not MIGRATED" % rel)
        if not OFF.search(read(pages[rel])):
            fails.append('%s: on OPT_OUT but its <html> does not carry data-large-screen="off"' % rel)
    for rel, reason in POINTER_VERIFIED.items():
        if rel not in migrated or rel not in pages:
            fails.append("%s: on POINTER_VERIFIED but not a MIGRATED page" % rel)
        elif not page_facts(root, rel)["pointer"]:
            fails.append("%s: on POINTER_VERIFIED but its scripts never read the pointer's position" % rel)
        if rel not in POINTER_TESTS:
            fails.append("%s: on POINTER_VERIFIED with no measured test in POINTER_TESTS" % rel)
    fails.extend(zoom_read_faults(root))
    return fails


# ---------------------------------------------------------------------------------------------------- playing a page
# How a page is played: the game's own maffs-lock-hint (canon 7.6.0: start, start_sel, ready, answer), with these
# additions for a page that has none or is not a question game. Keys: start (JS), starts (a list of them, one per
# stage or mode, for measure-large-screen.py to play each), ready (JS expression), answer (JS
# using i: 0 right, >= 1 wrong), controls (selector of the answer controls), marked (JS expression: an answer has
# been marked), next (selector of Next), cont (JS that carries on), done (JS expression: the results screen).
# The kids look (#kids, read from location.hash as the page loads; schools/assets/kids-look.js): the same page, stages and
# answers in the kid look's sizes, so it is played as a variant with the plain look's route.
KIDS = {"hash": "kids"}

# A route's keys: the lock-hint's, plus controls, marked, next, cont, done (below), starts, max_questions (a session longer
# than MAX_QUESTIONS), aa (the page's Aa toggle where it is not AA_TOGGLE) and variants ({name: keys over the route's}; a variant may add hash, a URL fragment, and min_width
# and min_height, the smallest window it is offered at).
AA_TOGGLE = "#a11yToggle"
ROUTES = {
    # Next refuses for five seconds after each answer (revealStartTime); the page's own lock-hint "each" line clears it, so
    # the driver does the same and clicks Next (BIG-SCREENS driver gaps, Project Claude 31 Dec 2026). The wait itself is
    # not changed.
    "games/probability-pioneer/index.html": {
        "cont": "revealStartTime = 0; document.querySelector('.next-btn.visible').click();",
    },
    # Its Aa toggle has its own id (BIG-SCREENS driver gaps, 31 Dec 2026).
    "games/factor-theorem/index.html": {
        "aa": "#a11yBtn",
    },
    # A chain is typed and marked on the results screen; its Next goes to the follow-up (a direction, Continue, an
    # explanation, Next) on the questions that have one, then the next question or the end screen (BIG-SCREENS driver gaps,
    # 31 Dec 2026). The follow-up is pressed through whole so its screens are read as part of the session.
    "games/fermi-lab/index.html": {
        "marked": "document.getElementById('resultsScreen').classList.contains('active')",
        "next": "#nextBtn",
        "cont": "return (async () => { const w = ms => new Promise(r => setTimeout(r, ms)); const on = id => document.getElementById(id).classList.contains('active'); document.getElementById('nextBtn').click(); await w(900); if (on('followScreen')) { document.querySelector('#fuDirBtns .fu-btn').click(); await w(900); document.getElementById('fuContBtn').click(); await w(900); document.querySelector('#fuExpBtns .fu-btn').click(); await w(900); document.getElementById('fuNextBtn').click(); await w(300); } })();",
        "done": "document.getElementById('endScreen').classList.contains('active')",
    },
    # Two stages per post, each retried until right: a wrong attempt waits on Try again (MaffsNext), a right one in stage 1
    # moves on by itself, a right one in stage 2 shows the explanation and its Next. The measurement answers wrong then
    # right, turn about, so every Try again, the stage change and the explanation's Next are read (BIG-SCREENS driver
    # gaps, 31 Dec 2026).
    "games/wrong-on-the-internet/index.html": {
        "answer": "window.__lsN = (window.__lsN || 0) + 1; i = window.__lsN % 2; const q = S.session[S.qIdx], bs = [...document.querySelectorAll('#optionsGrid .option-btn')].filter(b => !b.disabled); if (!bs.length) return; const right = S.stage === 1 ? (t => t === q.stage1CorrectAnswer) : (t => !!(q.stage2Options.find(o => o.text === t) || {}).correct); ((i === 0 ? bs.find(b => right(b.textContent)) : bs.find(b => !right(b.textContent))) || bs[0]).click();",
        "controls": "#optionsGrid .option-btn:not([disabled])",   # one option can be all that is left after a wrong try
        "marked": "!!document.querySelector('#bannerArea .banner')",
    },
    # Next shows three seconds after an answer (a timer), so the answer is marked once it has (BIG-SCREENS driver gaps,
    # 31 Dec 2026); nextQuestion() is the page's own move on.
    "games/truth-buster/index.html": {
        "controls": "#btnTrue, #btnFalse",
        "marked": "document.getElementById('nextBtn').classList.contains('visible')",
        "next": "#nextBtn.visible",
        "cont": "nextQuestion()",
    },
    # Six stages at most per level (Reception 6, Year 1 6, Year 2 5): nth(k) starts the k-th stage of the level in the URL.
    # A question is the bead rows and a tick, then numerals or odd/even buttons, so the controls are named (contract LEND-ME-A-FIVER).
    "games/lend-me-a-fiver/index.html": {
        "starts": ["LMF.ui.nth(%d)" % k for k in range(6)],
        "controls": "#tickBtn, #track .num, #oe button",
        "next": "#nextBtn",
        "done": "document.getElementById('results').classList.contains('active')",
    },
    # Every question is two steps and one question_answered, so a marked step is read from the page's state; all four
    # stages are played (contract RTFQ, 29 Dec 2026).
    "games/its-all-greek-to-me/index.html": {
        "starts": ["GREEK.ui.start(%d)" % n for n in (1, 2, 3)],
        "answer": "GREEK.ui.answer(i === 0);",
        "marked": "GREEK.ui.state() === 'marked'",
        "done": "GREEK.ui.state() === 'done'",
    },
    "games/rtfq/index.html": {
        "starts": ["RTFQ.ui.start(%d)" % n for n in (1, 2, 3, 4)],
        "answer": "RTFQ.ui.answer(i === 0);",
        "marked": "RTFQ.ui.state() === 'marked'",
        "done": "RTFQ.ui.state() === 'done'",
    },
    # A card game: no question_answered, no option group (phone-fit's unmeasurable list says the same).
    "games/maffscards/index.html": {
        "start": "MC.ui.start()",
        "ready": "!!window.MC && (MC.ui.state() === 'choosing' || MC.ui.state() === 'marvin')",
        "answer": "if (MC.ui.state() === 'choosing') { var r = document.querySelector('#yourCard .mc-row'); MC.ui.tap(r.dataset.key); } MC.ui.play();",
        "controls": "#yourCard .mc-row, #playBtn",
        "marked": "MC.ui.state() === 'reveal'",
        "next": "#nextBtn",
        "cont": "MC.ui.next()",
        "done": "MC.ui.state() === 'over'",
    },
    # Four stages, each its own mode: the lock-hint starts the first; the measurement plays all four ("starts").
    "games/its-just-base-60-bruv/index.html": {
        "starts": ["B60.ui.start('stage-1')", "B60.ui.start('stage-2')", "B60.ui.start('stage-3')", "B60.ui.start('stage-4')"],
    },
    # Nine stages, each with the table and in Pro (no table): the lock-hint starts the first; the measurement plays all
    # eighteen (stages 6-9 added by contract D-BY-DX-CHECK-FIX, 8 Dec 2026).
    # An integration item (stages 6-9) is not finished by its answer: the check step comes first and Next only after it
    # (state 'checking'), so the answer is pressed, the check opened and answered right, and the wait is the Next floor
    # (MaffsNext.FLOOR_MS, 3 s from the mark) so the driver finds Next (the generic press left question 2 unmarked).
    "games/d-by-dx-why/index.html": {
        "starts": ["DDX.ui.start('%sstage-%d')" % (p, n) for p in ("", "pro-") for n in range(1, 10)],
        "answer": "return (async () => { DDX.ui.answer(i === 0); if (DDX.ui.state() === 'checking') {"
                  " DDX.ui.openCheck(); DDX.ui.check('right'); await new Promise(r => setTimeout(r, 3300)); } })();",
    },
    # The first batch of contract LARGE-SCREEN-RULE (1 Dec 2026): each staged game's stages, by its own ui.start.
    # Five stages, the worked example skipped (true), as the lock-hint starts the first.
    "games/its-on-sale/index.html": {
        "starts": ["IOS.ui.start(%d, true)" % n for n in range(1, 6)],
    },
    # Five stages, the worked example skipped (ui.start(n) with no second argument), as the lock-hint starts the first.
    # The answer controls are named: the typed box with Check, or the option buttons of a choice question.
    "games/as-you-can-see/index.html": {
        "starts": ["ACS.ui.start(%d)" % n for n in range(1, 6)],
        "controls": "#answer input, #answer #checkBtn, #answer [data-opt]",
    },
    # Play all five pie-chart stages, including the multi-box angles questions.
    "games/who-ate-all-the-pies/index.html": {
        "starts": ["PIE.ui.start(%d)" % n for n in range(1, 6)],
        "controls": "#answer input, #answer #checkBtn, #answer [data-opt]",
    },
    # The five probability stages also mix typed and choice answers.
    "games/possibly-maybe/index.html": {
        "starts": ["PM.ui.start(%d)" % n for n in range(1, 6)],
        "controls": "#answer input, #answer #checkBtn, #answer [data-opt]",
    },
    # Each question plays all three stages. The table auto-advances; finish the retries in the other
    # stages before looking for Continue or Next so a reset between attempts is never treated as a new step.
    "games/expectation-station/index.html": {
        "start": "startGame()",
        "starts": ["startGame()"],
        "controls": "#probTable .missing, #stage1Tiles .tile, #checkStage1, #exFormula .ex-slot, #stage2Tiles .tile, "
                    "#checkStage2, #interpCards .interp-card:not(.disabled-interp), #checkStage3",
        "ready": "document.getElementById('gameScreen').classList.contains('active') && "
                 "document.getElementById('checkStage' + currentStage).getClientRects().length > 0",
        "answer": """
            return (async () => {
                const stage = currentStage;
                const wrap = document.getElementById('stage' + stage + 'Wrap');
                const check = document.getElementById('checkStage' + stage);
                const right = stage === 1 || i === 0;
                const tile = (bank, value, keyOf) => {
                    const available = [...document.querySelectorAll('#' + bank + ' .tile:not(.used)')];
                    const choice = available.find(b => (keyOf(b) === value) === right);
                    (choice || available[0]).click();
                };
                const fill = () => {
                    if (stage === 1) {
                        currentQ.table.forEach((row, k) => {
                            if (row.given || filledCells[k] !== undefined) return;
                            document.getElementById('cell_' + k).click();
                            tile('stage1Tiles', ratKey(completedTable[k].pr), b => ratKey(ratFromString(b.textContent)));
                        });
                    } else if (stage === 2) {
                        productRats().forEach((product, k) => {
                            if (filledSlots[k] !== undefined) return;
                            document.getElementById('slot_' + k).click();
                            tile('stage2Tiles', ratKey(product), b => b.dataset.val);
                        });
                    } else {
                        const k = currentQ._shuffledInterps.findIndex((option, n) => option.correct === right &&
                            !document.getElementById('interp_' + n).classList.contains('disabled-interp'));
                        document.getElementById('interp_' + k).click();
                    }
                    check.click();
                };
                fill();
                if (right) return;
                while (check.getClientRects().length && (MaffsLock.isLocked(wrap) || MaffsLock.isFresh(wrap))) {
                    await new Promise(requestAnimationFrame);
                }
                if (currentStage === stage && check.getClientRects().length) fill();
            })();
        """,
        "next": "#contStage2, #nextBtn",
        "cont": "const button = [...document.querySelectorAll('#contStage2, #nextBtn')]"
                ".find(b => b.getClientRects().length); if (button) button.click();",
        "done": "document.getElementById('resultsScreen').classList.contains('active')",
    },
    # Start each stage and step through its worked example, as the page's lock-hint does.
    "games/take-a-walk/index.html": {
        "starts": ["document.querySelector('.mode-btn[data-mode=stage-%d]').click(); document.getElementById('startBtn').click();" % n
                   for n in range(1, 5)],
        "ready": "(() => { if (!window.TAW || !TAW.ui) return false;"
                 " if (TAW.ui.state() === 'example') {"
                 " const b = document.getElementById('stepBtn'); if (b && !MaffsLock.isFresh(b)) b.click(); }"
                 " return ['asking', 'choose', 'tap'].includes(TAW.ui.state()); })()",
        "controls": "#choice button, #figure:has(.hit), #ansForm input, #ansForm button",
    },
    # Stage 3 is answered through ui.rule, as ui.answer's own Stage 3 branch does. (Until contract
    # LARGE-SCREEN-ZOOM-HELPER, 2 Dec 2026, ui.answer looked for a wrong pair before that branch and threw in Stage 3;
    # scripts/verify-3-gon-line-up.py now plays the hook there. The route is kept: the data was measured with it.)
    "games/3-gon-line-up/index.html": {
        "starts": ["G3.ui.start('stage-%d')" % n for n in range(1, 5)],
        "answer": "const q = G3.ui.question();"
                  " if (q && q.stage === 3) G3.ui.rule(i === 0 ? q.answer : (q.answer === 'SSS' ? 'SAS' : 'SSS'));"
                  " else G3.ui.answer(i === 0);",
    },
    # Four stages in each of two modes (the page's MODES). (Kept off the layer until contract LARGE-SCREEN-AA-REFRESH,
    # 2 Dec 2026: in Aa at 1920x955 a zoom chosen from the normal need left Next 5 to 24 px below the fold after six
    # Stage 3 items; the layer now reads the need measured in Aa.)
    "games/some-thingies/index.html": {
        "starts": ["ST.ui.start('%s-%d')" % (m, n) for m in ("main", "pro") for n in range(1, 5)],
        "variants": {"kids": KIDS},
    },
    # Five stages. Stages 1, 2 and 5 open behind the disguise, with no answer controls until it comes off: those starts
    # take it off, as the lock-hint's start does for Stage 1 (taking it off marks nothing), and so does every next item.
    "games/sums-in-disguise/index.html": {
        "starts": ["SID.ui.start('stage-%d');%s" % (n, " SID.ui.unmask();" if n in (1, 2, 5) else "") for n in range(1, 6)],
        # Next (the page's ui.next), then the new item's disguise off the same way.
        "cont": "SID.ui.next(); if (SID.ui.state() === 'mask') SID.ui.unmask();",
        "variants": {"kids": KIDS},
    },
    # A guess is a question: one wrong equation a turn (the lock-hint's list, a different one each guess), the keyboard
    # the answer controls, no Next. The lock-hint types all six at once, so a session would see no answered screen.
    "games/equatle/index.html": {
        "aa": "#a11yBtn",                                # this page's Aa toggle (its own id; it sets the same class)
        "answer": "if (G.status !== 'playing') return; window.__lsGuesses = G.guesses.length;"
                  " const eqs = ['12+34=46', '10+20=30', '11+22=33', '40+15=55', '25+25=50', '13+14=27', '30+31=61'];"
                  " for (const ch of eqs[(G.guesses.length + i) % eqs.length]) key(ch); key('ENTER');",
        "marked": "G.status !== 'playing' || G.guesses.length > window.__lsGuesses",
    },
    # Higher or Lower is the lock-hint's. Pairs is its other mode, offered only on a window at least 600 x 500
    # (pairsOffered()): a pair of flips is a question, the grid's cards its controls. Its first three tries are
    # wrong pairs (the cards turn back by themselves after 1.2 s; there is no Next), then right pairs to the end, so a
    # session reaches the results screen. Cards are matched by the page's own sameValue(), turned with pairsFlip().
    "games/higher-power/index.html": {
        "variants": {
            "pairs": {
                "min_width": 600, "min_height": 500,
                "start": "document.querySelector('.mode-btn[data-mode=\"pairs\"]').click(); startGame();",
                "ready": "document.getElementById('pairsGame').classList.contains('active')"
                         " && !MaffsLock.isLocked(document.getElementById('pairsGrid')) && pairsFirst === null",
                "controls": "#pairsGrid .pair-card",
                "answer": "window.__lsTries = pairsAttempts;"
                          " const free = pairsCards.map((c, k) => k).filter(k => !pairsState[k].matched && !pairsState[k].flipped);"
                          " const a = free[0], wrong = pairsAttempts < 3;"
                          " const b = free.find(k => k !== a && sameValue(pairsCards[a].card, pairsCards[k].card) !== wrong);"
                          " pairsFlip(a); pairsFlip(b);",
                "marked": "pairsAttempts > window.__lsTries",
                "next": "#large-screen-pairs-has-no-next",
                "done": "!document.getElementById('pairsGame').classList.contains('active')",
            },
        },
    },
    # Next (its onclick, nextQuestion()), then on through the screen between stages and Stage 3's checkpoint between
    # rounds by the handlers their buttons call (Continue, Keep going), so a session plays all three stages.
    "games/like-terms-collector/index.html": {
        "cont": "nextQuestion();"
                " if (document.getElementById('stageTransition').classList.contains('active')) continueToNextStage();"
                " else if (document.getElementById('checkpointScreen').classList.contains('active')) continueStage3();",
    },
    # Seven stages, each its own mode: the lock-hint starts the first; the measurement plays all seven. The answer
    # controls are the step in hand's: the tray's tiles and the three buttons under the diagram, the ladder's primes,
    # the HCF and LCM buttons, Stage 7's cards and its Check, the answer box and its Check.
    "games/venn-diagrams-again/index.html": {
        "starts": ["VD.ui.start('stage-%d')" % n for n in range(1, 8)],
        "controls": "#tray .tile, #regionBtns button, #vennCheck, #ladKeys button, #chooseStep button, #cards .card, #pickCheck,"
                    " #boxStep input, #boxCheck",
    },
    # Five stages offered (Stage 3 is off until fraction entry), each its own mode: the lock-hint starts the first; the
    # measurement plays all five.
    "games/y-so-steep/index.html": {
        "starts": ["YS.ui.start(%d)" % n for n in (1, 2, 4, 5, 6)],
    },
    # A session is the whole bank, 66 numbers (initQuestions()), more than MAX_QUESTIONS.
    "games/prime-or-composite/index.html": {"max_questions": 70},
    "games/how-many-parts/index.html": {
        "start": "document.getElementById('startBtn').click()",
        "ready": "(() => { if (!window.HMP || !HMP.ui) return false; if (HMP.ui.state() === 'example') {"
                 " const b = document.getElementById('stepBtn'); if (b && !MaffsLock.isFresh(b)) b.click(); }"
                 " return HMP.ui.state() === 'asking'; })()",
        "answer": "const q = HMP.ui.question(); if (q.typed) {"
                  " const k = q.keyParts, w = document.getElementById('tWhole'), n = document.getElementById('tNum'), d = document.getElementById('tDen');"
                  " if (q.form === 'mixed') { w.value = String(k.whole + (i === 0 ? 0 : 1)); n.value = k.num ? String(k.num) : ''; d.value = k.num ? String(k.den) : ''; }"
                  " else { n.value = String(i === 0 ? k.num : k.num + k.den); d.value = k.den === 1 ? '' : String(k.den); }"
                  " document.getElementById('typedForm').requestSubmit(); return; }"
                  " const bs = [...document.querySelectorAll('#options .opt')]; if (i === 0) { bs[0].click(); return; }"
                  " (bs.find(b => b.dataset.val !== q.keyVal) || bs[0]).click();",
    },
    # The answer is typed on the page's own number pad, then Enter (formula-plug-in has no input).
    "games/formula-plug-in/index.html": {"answer": "numInput('1'); submitAnswer();",
        "done": "['revealScreen', 'resultsScreen'].some(function (i) { return document.getElementById(i).classList.contains('active'); })"},
    "games/think-of-a-number/index.html": {"done": "['revealScreen', 'resultsScreen'].some(function (i) { return document.getElementById(i).classList.contains('active'); })"},   # the reveal after the last question is the end
    # Practice on each of the four stages (the menu's stage button, then Start), and today's pizza.
    "games/free-daily-pizza/index.html": {
        "starts": ["document.querySelector('.stage-btn[data-stage=\"%d\"]').click(); document.getElementById('startBtn').click();" % n
                   for n in range(1, 5)] + ["document.getElementById('dailyBtn').click();"],
    },
}

_mods = {}


def _load(name, file):
    if name not in _mods:
        spec = importlib.util.spec_from_file_location(name, BASE / "scripts" / file)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _mods[name] = mod
    return _mods[name]


def mpf():
    return _load("measure_phone_fit", "measure-phone-fit.py")


def route_for(root, rel, variant=None):
    """The page's lock-hint with ROUTES' additions over it, and the named variant's over those."""
    al = _load("check_answer_lock", "check-answer-lock.py")
    hint, faults = al.read_hint(read(root / rel))
    route = {} if faults else dict(hint)
    route.update({k: v for k, v in ROUTES.get(rel, {}).items() if k != "variants"})
    if variant is not None:
        route.update(variants_of(rel)[variant])
    return route


def variants_of(rel):
    """{name: the variant's keys}: the page's other screens a route plays as well (ROUTES' "variants")."""
    return ROUTES.get(rel, {}).get("variants", {})


def variant_fits(rel, variant, size):
    """A variant that the page offers only on a large enough window (its min_width and min_height) is played only there."""
    v = variants_of(rel).get(variant, {}) if variant else {}
    return size[0] >= v.get("min_width", 0) and size[1] >= v.get("min_height", 0)


def unit_page(token):
    """(page, variant) from a unit's first word: "<slug>" or "<slug>~<variant>"."""
    slug, _, variant = token.partition("~")
    return "games/%s/index.html" % slug, (variant or None)


def seed_js(seed):
    """Math.random from a seed and the page's path (check-site's PHONE_SEED with a seed mixed in), so a session is the
    same on every run and a different seed plays different questions."""
    return ("(() => { let h = 0x811c9dc5; const p = location.pathname + '#%d';"
            " for (let i = 0; i < p.length; i++) { h ^= p.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }"
            " let s = h; Math.random = function () { s = (s + 0x6D2B79F5) >>> 0; let t = s;"
            " t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61);"
            " return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; })();" % seed)


# One reading of the screen. Positions are from the top of the page (rect + scrollY) against the fold (the window less
# a pinned site footer), all in the units getBoundingClientRect and innerHeight share, which the layer holds the
# engine to; so the same reading serves zoomed and unzoomed.
SCREEN_JS = r"""(sel) => {
  const vis = el => { if (!el) return false; const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width >= 2 && r.height >= 2 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0'; };
  const bottom = el => el.getBoundingClientRect().bottom + window.scrollY;
  const f = document.querySelector('.site-footer');
  const pinned = f && getComputedStyle(f).position === 'fixed' && vis(f);
  const inset = pinned ? f.getBoundingClientRect().height : 0;
  const ls = window.MaffsLargeScreen ? window.MaffsLargeScreen.state() : null;
  const out = { fold: window.innerHeight - inset, inset: inset, ih: window.innerHeight, iw: window.innerWidth,
                sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
                zoom: ls ? ls.zoom : null, by: ls ? ls.by : null, units: ls ? ls.units : null,
                style: document.documentElement.style.zoom || '', bottom: null, n: 0,
                aa: !!document.body && (document.body.classList.contains('accessible') || document.body.classList.contains('accessible-mode')) };
  if (sel) {
    const els = [...document.querySelectorAll(sel)].filter(vis);
    out.n = els.length;
    out.bottom = els.length ? Math.max.apply(null, els.map(bottom)) : null;
  }
  const btn = [...document.querySelectorAll('button, [role="button"], a.btn')].filter(el => vis(el) && !el.closest('.site-footer, header, nav'));
  out.lowest = btn.length ? Math.max.apply(null, btn.map(bottom)) : null;
  return out;
}"""

MEDIA_JS = r"""() => {
  const out = [];
  const rules = list => { for (const r of list || []) {
    if (r.media && r.media.mediaText) out.push(r.media.mediaText);
    if (r.styleSheet) sheet(r.styleSheet);
    if (r.cssRules) rules(r.cssRules); } };
  const sheet = s => { if (s.media && s.media.mediaText) out.push(s.media.mediaText);
    let list = null; try { list = s.cssRules; } catch (e) {} rules(list); };
  for (const s of document.styleSheets) sheet(s);
  const uniq = [...new Set(out)].sort();
  return uniq.map(t => [t, matchMedia(t).matches]);
}"""

# The layout has stopped moving: fonts in, every visible control's box (phone-fit's signature) unchanged for `quiet` ms
# and, when `timers` is set, no timed change still due (a banner, a reveal). In the page, so a session costs no round
# trips while it waits. Timers are waited for only where a screen is about to change by itself (before the first
# question, and when a question shows no answer controls yet): MaffsScroll alone keeps a 4 s timer after every answer.
QUIET_JS = r"""async ([quiet, ceiling, timers]) => {
  if (document.fonts) { try { await document.fonts.ready; } catch (e) {} }
  const t0 = performance.now(); let last = null, since = t0;
  for (;;) {
    await new Promise(r => setTimeout(r, 50));
    const sig = window.__pfSig ? window.__pfSig() : '', pend = timers && window.__pfPending ? window.__pfPending() : 0;
    const now = performance.now();
    if (sig !== last) { last = sig; since = now; }
    if (now - since >= quiet && !pend) return true;
    if (now - t0 >= ceiling) return false;
  }
}"""

VH_JS = r"""() => { const p = document.createElement('div');
  p.style.cssText = 'position:absolute;left:0;top:0;width:1px;visibility:hidden;pointer-events:none';
  document.body.appendChild(p);
  const b = getComputedStyle(document.body).minHeight;
  const r = { body: document.body.getBoundingClientRect().height, ih: window.innerHeight, min: b,
              sh: document.documentElement.scrollHeight };
  p.remove(); return r; }"""


def aa_toggle(rel):
    """The selector of the page's own Aa toggle."""
    return ROUTES.get(rel, {}).get("aa", AA_TOGGLE)


async def press_aa(page, rel, on=True, wait=True):
    """Aa as a student switches it: the page's own toggle pressed once, and <body> then carrying class "accessible" (or
    not, for off). Raises where the page has no such toggle or the press does not switch the class. wait False: a
    toggle the page is not showing yet (a header that appears with the first question) is left alone, and False comes
    back; True once Aa is switched."""
    sel = aa_toggle(rel)
    if not await page.locator(sel).count():
        raise RuntimeError("Aa: the page has no toggle %s" % sel)
    if not wait and not await page.locator(sel).first.is_visible():
        return False
    try:
        await page.click(sel, timeout=5000)
    except Exception as e:  # noqa: BLE001
        raise RuntimeError("Aa: the page's toggle %s could not be pressed (%s)" % (sel, str(e).split("\n")[0][:80]))
    aa_now = "document.body.classList.contains('accessible') || document.body.classList.contains('accessible-mode')"
    if bool(await page.evaluate(aa_now)) != on:
        # A page that attaches its toggle's listener late (factor-theorem, once its content has loaded) can miss the
        # first press on a slow runner: wait, and if nothing changed press once more (a press that did nothing leaves
        # nothing to undo).
        await page.wait_for_timeout(1500)
        if bool(await page.evaluate(aa_now)) != on:
            await page.click(sel, timeout=5000)
            await page.wait_for_timeout(300)
    if bool(await page.evaluate(aa_now)) != on:
        raise RuntimeError('Aa: pressing %s left <body> %s class "accessible" or "accessible-mode"' % (sel, "without" if on else "with"))
    try:
        await asyncio.wait_for(page.evaluate("document.fonts.ready.then(() => 1)"), timeout=8)
    except Exception:
        pass
    return True


# Every resize event the window gets, counted before any script of the page runs (the after-load units read it).
RESIZES_INIT = "window.__lsResizes = 0; window.addEventListener('resize', function () { window.__lsResizes++; }, true);"


async def open_page(browser, base, rel, size, seed, layer=True, layer_body=None, html=None, level=None, variant=None, aa=False):
    """A context and page for one play. layer False: the layer's script is not served (the unzoomed page).
    layer_body: the layer's script replaced by this text (a plant). html: the page's own source replaced.
    level: a roster level key for ?level= (None: the page's default). variant: a ROUTES variant, whose "hash" is the
    URL's fragment (a look the page reads from location.hash as it loads, as #kids). aa: Aa switched on once the page
    has loaded (press_aa); where the page does not show its toggle until play begins (like-terms-collector and
    negative-number-line keep their header off the start screen), walk() presses it as soon as the game has started,
    before the first question is read."""
    m, cs, bc = mpf(), mpf().cs, mpf().bc
    ctx = await browser.new_context(viewport={"width": size[0], "height": size[1]}, reduced_motion="reduce")
    await ctx.add_init_script(seed_js(seed))
    await ctx.add_init_script(cs.TIER3_INIT)
    await ctx.add_init_script(m.CORRECT_INIT)
    await ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
    await ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    await ctx.add_init_script(RESIZES_INIT)
    page = await ctx.new_page()

    async def handle(r):
        url = r.request.url
        try:
            if url.split("?")[0].endswith(LAYER_URL):
                if not layer:
                    return await r.fulfill(status=200, content_type="application/javascript", body="/* layer off */")
                if layer_body is not None:
                    return await r.fulfill(status=200, content_type="application/javascript; charset=utf-8", body=layer_body)
                return await r.continue_()
            if html is not None and url.split("?")[0].endswith("/" + rel):
                return await r.fulfill(status=200, content_type="text/html; charset=utf-8", body=html)
            if bc.is_font_cdn(url):
                got = bc.real_font_response(url)
                return await (r.fulfill(**got) if got else r.abort())
            if not url.startswith(base) or cs.block_reason(url):
                return await r.abort()
            return await r.continue_()
        except Exception:
            pass
    await page.route("**/*", handle)
    frag = variants_of(rel).get(variant, {}).get("hash") if variant else None
    await page.goto(base + "/" + rel + "?cb=large-screen" + ("&level=" + level if level else "") + ("#" + frag if frag else ""),
                    wait_until="domcontentloaded", timeout=30000)
    try:
        await asyncio.wait_for(page.evaluate("document.fonts.ready.then(() => 1)"), timeout=8)
    except Exception:
        pass
    if aa:
        try:
            page._ls_aa = "on" if await press_aa(page, rel, wait=False) else "pending"
        except Exception:
            await ctx.close()
            raise
    return ctx, page


async def walk(page, root, rel, on_screen, max_questions=MAX_QUESTIONS, start=None, stop_after=None, variant=None):
    """Play one session to the results screen, calling on_screen(kind, reading, info) at each screen: 'start',
    'question', 'answered' (info["correct"]), 'results'. Returns a note on how far it got ('' for the whole way).
    start: this JS in place of the route's start. stop_after: stop, with '', once this many questions are answered.
    variant: play the ROUTES variant's route (open the page with the same variant)."""
    route = route_for(root, rel, variant)
    if start:
        route["start"] = start
    max_questions = max(max_questions, route.get("max_questions", 0))     # a session longer than the usual cap

    async def ev(js, arg=None):
        return await asyncio.wait_for(page.evaluate(js, arg), timeout=15)

    async def expr(js):
        try:
            return bool(await ev("() => { try { return !!(%s); } catch (e) { return false; } }" % js))
        except Exception:
            return False

    async def quiet(timers=False):
        try:
            await asyncio.wait_for(page.evaluate(QUIET_JS, [250, 5000, timers]), timeout=10)
        except Exception:
            pass

    async def reading(sel=None):
        await ev("window.scrollTo(0, 0)")
        return await ev(SCREEN_JS, sel)

    async def asking():
        """The answer controls: the route's selector, else phone-fit's reading of the page."""
        if route.get("controls"):
            return await reading(route["controls"])
        r = await reading()
        a = await ev("window.__pfAsking()")
        r["n"], r["bottom"] = a["n"], a["bottom"]
        return r

    async def started():
        if route.get("ready"):
            return await expr(route["ready"])
        return (await ev("window.__mfgStats()"))["started"] > 0

    async def done():
        if route.get("done"):
            return await expr(route["done"])
        st = await ev("window.__mfgStats()")
        if not (st["completed"] > 0 or (await ev("window.__mfgProbe()"))["atEnd"]):
            return False
        # A page may record the run at its last answer while that answer's reason and Next are still up (Higher
        # Power's wrong call): the session is not over while a MaffsNext is waiting to be read and pressed.
        return not await expr("[...document.querySelectorAll('.maffs-next')].some(b => b.getClientRects().length > 0)")

    await quiet()
    await on_screen("start", await reading(), {})

    # To the first question: the page's declared start, else the generic route (a level, then Start).
    if route.get("start"):
        try:
            await asyncio.wait_for(page.evaluate("async () => { %s }" % route["start"]), timeout=15)
        except Exception:
            pass
    elif route.get("start_sel"):
        try:
            await page.click(route["start_sel"], timeout=5000)
        except Exception:
            pass
    else:
        picked = False
        for _ in range(5):
            if (await ev("window.__mfgStats()"))["started"]:
                break
            if not picked and (await ev("window.__mfgProbe()"))["n"] >= 2:
                await ev("window.__mfgClickOpt(0)")
                picked = True
            elif await ev("window.__mfgHasStart()"):
                await ev("window.__mfgClickStart()")
            else:
                break
            await quiet()
    for _ in range(60):
        if await started():
            break
        await page.wait_for_timeout(100)
    else:
        return "the game did not start"
    if getattr(page, "_ls_aa", None) == "pending":       # Aa, on a page whose toggle shows only once play begins
        try:
            await press_aa(page, rel)
        except RuntimeError as e:
            return str(e)
        page._ls_aa = "on"

    for q in range(max_questions):
        for _ in range(100):                             # a banner or a deal between questions
            if await done() or not route.get("ready") or await expr(route["ready"]):
                break
            await page.wait_for_timeout(100)
        if await done():
            break
        await quiet(timers=(q == 0))
        if await done():
            break
        ask = await asking()
        if not ask["n"]:                                 # a banner over the question: wait it out, once
            await quiet(timers=True)
            ask = await asking()
        if not ask["n"]:
            return "question %d: no answer controls found" % (q + 1)
        await on_screen("question", ask, {"q": q + 1})

        # A wrong answer every time (Next after a wrong answer is what the fold rule is about): the page's declared
        # answer with i = 1, else the generic driver's press.
        before = (await ev("window.__pfLastAnswer()"))["n"]
        keys = (await ev("window.__mfgProbe()"))["keys"]
        if route.get("answer"):
            try:
                await ev("(i) => { %s }" % route["answer"], 1)
            except Exception as e:
                return "question %d: the declared answer failed: %s" % (q + 1, str(e).split("\n")[0][:80])
        else:
            p = await ev("window.__mfgProbe()")
            if p["n"] >= 2:
                await ev("(i) => window.__mfgClickOpt(i)", (q + 1) % p["n"])
            elif await ev("window.__mfgHasInput()"):
                await ev("(v) => window.__mfgTypeAnswer(v)", "1")
            else:
                return "question %d: nothing to answer with" % (q + 1)

        async def is_marked():
            if route.get("marked"):
                return await expr(route["marked"])
            return (await ev("window.__pfLastAnswer()"))["n"] > before
        marked = False
        for _ in range(60):
            await page.wait_for_timeout(100)
            marked = await is_marked()
            if marked or await done():
                break
        if not marked:
            if await done():
                break
            return "question %d: the answer was not marked" % (q + 1)
        correct = None if route.get("marked") else (await ev("window.__pfLastAnswer()"))["c"]
        await quiet()
        if await done():
            break

        # Next: the route's selector, else phone-fit's reading (.maffs-next, or a continue-like control). A game that
        # moves on by itself has none: two seconds after the layout went quiet, or a new question, settles that.
        async def find_next():
            if route.get("next"):
                return await reading(route["next"])
            r = await reading()
            got = await ev("window.__pfNext()")
            r["n"], r["bottom"] = (1 if got.get("found") else 0), got.get("bottom")
            return r
        nxt = await find_next()
        for _ in range(20):
            if nxt["n"] or await done():
                break
            p = await ev("window.__mfgProbe()")
            if (await ev("window.__pfLastAnswer()"))["n"] == before + 1 and p["n"] >= 2 and p["keys"] != keys:
                break                                    # the next question is already up
            await page.wait_for_timeout(100)
            nxt = await find_next()
        if nxt["n"]:
            await quiet()
            nxt = await find_next()
        await on_screen("answered", nxt, {"q": q + 1, "correct": correct})
        if stop_after and q + 1 >= stop_after:
            return ""
        if nxt["n"]:
            if route.get("cont"):
                await ev("() => { %s }" % route["cont"])
            else:
                await ev("window.__mfgClickContinue()")
            for _ in range(60):                          # Next has gone: the next question, or the end
                await page.wait_for_timeout(50)
                if await done() or not (await find_next())["n"]:
                    break
    else:
        return "no results screen after %d questions" % max_questions
    await quiet()
    await on_screen("results", await reading(), {})
    return ""


# ---------------------------------------------------------------------------------------------------- pointer tests
# A measured test under zoom for each POINTER_VERIFIED page: an async function (page) -> [failures].
async def bearing_blitz_pointer(page):
    """Real mouse presses on the compass at eight bearings, and a drag, at the page's zoom: the needle must read the
    bearing pressed, within a degree. Where to press comes from Playwright's own box of the canvas (screen px), never
    from the page's arithmetic."""
    import math as _m
    out = []
    await page.click(".start-btn", timeout=5000)
    await page.wait_for_function("gameActive === true", timeout=8000)
    await page.evaluate(QUIET_JS, [250, 5000, True])
    box = await page.locator("#compassCanvas").bounding_box()
    cx, cy = await page.evaluate("[CX / 320, CY / 320]")

    def at(deg, r=0.3):
        a = _m.radians(deg)
        return (box["x"] + (cx + r * _m.sin(a)) * box["width"], box["y"] + (cy - r * _m.cos(a)) * box["height"])

    async def needle():
        return await page.evaluate("currentAngle")

    def off(got, want):
        return min(abs(got - want), 360 - abs(got - want))
    for deg in (0, 45, 90, 135, 180, 225, 270, 315):
        x, y = at(deg)
        await page.mouse.move(x, y)
        await page.mouse.down()
        await page.mouse.up()
        got = await needle()
        if off(got, deg) > 1:
            out.append("a press at bearing %d set the needle to %s" % (deg, got))
    x, y = at(20)
    await page.mouse.move(x, y)
    await page.mouse.down()
    for deg in (60, 120, 200):
        await page.mouse.move(*at(deg), steps=4)
    got = await needle()
    await page.mouse.up()
    if off(got, 200) > 1:
        out.append("a drag from bearing 20 to 200 left the needle at %s" % got)
    return out


async def bigger_bit_pointer(page):
    """Real mouse presses on the page's two pointer reads, at the page's zoom. The number line (Stage 2's draw question):
    a press on a tick must put an end on that tick. The graph (Stage 5's region step): a press on a region's letter must
    select that region. Where to press comes from Playwright's own boxes of the page's elements (screen px), never from the
    page's arithmetic."""
    out = []
    await page.evaluate("() => { MaffsLock.timer = (fn) => setTimeout(fn, 20); }")      # the two-second hold after a right step
    await page.evaluate("() => BB.ui.start(2)")
    await page.evaluate("() => BB.ui.load(BB.gen.bank(2).find(i => i.kind === 'draw'))")
    await page.wait_for_function("BB.ui.state() === 'asking'", timeout=8000)
    await page.evaluate(QUIET_JS, [250, 5000, True])
    lo, hi = await page.evaluate("[BB.ui.question().window[0], BB.ui.question().window[1]]")
    for v in (lo + 2, (lo + hi) // 2, hi - 2):
        tick = await page.locator('.maffs-ineqline-svg line[data-tick="%d"]' % v).bounding_box()
        await page.evaluate("() => { const b = document.querySelector('[data-btn=clear]'); if (b) b.click(); }")
        x, y = tick["x"] + tick["width"] / 2, tick["y"] + tick["height"] / 2
        await page.mouse.click(x, y)
        ends = await page.evaluate("() => [...document.querySelectorAll('.maffs-ineqline-end')].map(e => { const r = e.getBoundingClientRect(); return r.left + r.width / 2; })")
        step_px = (await page.locator('.maffs-ineqline-svg').bounding_box())["width"] * (1 / (hi - lo)) * 0.8
        if not any(abs(e - x) <= step_px * 0.25 for e in ends):
            out.append("a press on the tick at %d (screen x %.0f) put the ends at %s" % (v, x, [round(e) for e in ends]))
    await page.evaluate("() => BB.ui.start(5)")
    await page.evaluate("() => BB.ui.load(BB.gen.bank(5).find(i => i.kind === 'region' && i.lines.some(L => L.kind !== 'x' && L.kind !== 'y')))")
    await page.wait_for_function("BB.ui.state() === 'asking'", timeout=8000)
    await page.evaluate(QUIET_JS, [250, 5000, True])
    # The line step: two real presses on two crossings of the line must place exactly those two points.
    async def press(gx, gy):
        g = await page.evaluate("() => BB.ui.graph()")
        st, r, w = g["state"], g["rect"], g["win"]
        vb, bx = st["viewBox"], st["box"]
        px = r["left"] + (bx[0] + (gx - w["x"][0]) / (w["x"][1] - w["x"][0]) * bx[2]) / vb[0] * r["width"]
        py = r["top"] + (bx[1] + (w["y"][1] - gy) / (w["y"][1] - w["y"][0]) * bx[3]) / vb[1] * r["height"]
        await page.mouse.click(px, py)
    await page.evaluate("() => document.querySelector('.maffs-plot').scrollIntoView({block: 'center'})")
    first = await page.evaluate("() => (c => [c[0], c[c.length - 1]])(BB.ui.question().lines[0].cross)")
    for gx, gy in first:
        await press(gx, gy)
    got = await page.evaluate("() => BB.ui.lineState().pts")
    if sorted(map(tuple, got)) != sorted(map(tuple, first)):
        out.append("presses on the crossings %s of the first line placed %s" % (first, got))
    for _ in range(12):
        if await page.evaluate("BB.ui.step()") == "region":
            break
        await page.evaluate("() => BB.ui.answer(true)")
        await page.wait_for_timeout(200)
        await page.evaluate("() => { const b = document.getElementById('carryBtn'); if (b) b.click(); }")
        await page.wait_for_function("BB.ui.state() === 'asking'", timeout=8000)
    await page.evaluate(QUIET_JS, [250, 5000, True])
    letters = await page.evaluate("() => BB.ui.question().regions.map(r => r.letter)")
    missed = []
    for L in letters:
        lab = await page.locator('#plotHolder :text-is("%s")' % L).first.bounding_box(timeout=5000)
        await page.mouse.click(lab["x"] + lab["width"] / 2, lab["y"] + lab["height"] / 2)
        got = await page.evaluate("() => { const b = document.querySelector('.tgl[aria-pressed=true]'); return b ? b.dataset.letter : null; }")
        if got != L:
            missed.append("%s (selected %s)" % (L, got))
    if missed:
        out.append("a press on the region letter must select its region every time; it did not for %s of %s" % (", ".join(missed), letters))
    return out


POINTER_TESTS = {"games/bearing-blitz/index.html": bearing_blitz_pointer, "games/bigger-bit/index.html": bigger_bit_pointer}


# ---------------------------------------------------------------------------------------------------- the browser check
def near(a, b, tol=1.5):
    return a is not None and b is not None and abs(a - b) <= tol


class Judge:
    """What one page at one size must show, screen by screen: the zoom this script works out, no sideways scroll the
    unzoomed page does not have, and under zoom the answer controls and Next above the fold."""

    def __init__(self, root, rel, engine, size, html=None, variant=None, aa=False):
        self.rel, self.engine, self.size, self.variant, self.aa = rel, engine, size, variant, aa
        self.slug = rel.split("/")[-2] + ("~" + variant if variant else "")
        self.tag = "%s %s%s %dx%d" % (self.slug, engine, " aa" if aa else "", size[0], size[1])
        facts = page_facts(root, rel)
        need = (load_data(root).get(rel) or {}).get("need_aa" if aa else "need")      # rule d: the need measured in Aa
        opted = bool(OFF.search(read(root / rel) if html is None else html))
        self.want, self.by = expected_zoom(size[0], size[1], facts, need, pointer_status(rel, facts), opted)
        # A screen is judged in the mode it is in: an Aa session's start screen is in normal mode where the page shows
        # its Aa toggle only once play begins.
        self.normal = expected_zoom(size[0], size[1], facts, (load_data(root).get(rel) or {}).get("need"), pointer_status(rel, facts), opted)
        self.fails, self.report, self.kinds, self.sideways = [], [], set(), []
        self.n, self.zoom, self.refused = 0, None, None

    async def screen(self, kind, r, info, page=None, shots=None):
        self.n += 1
        self.kinds.add(kind)
        where = "%s, %s%s" % (self.tag, kind, " %d" % info["q"] if info.get("q") else "")
        if r["zoom"] is None:
            self.fails.append("%s: the layer is not running (no MaffsLargeScreen)" % where)
            return
        refused = str(r["by"]).startswith("engine")
        if refused:
            self.refused = r["by"]
        want, by = (self.want, self.by) if r.get("aa") == self.aa else self.normal if not r.get("aa") else (None, "Aa is on in a session not played in Aa")
        if self.aa and not r.get("aa") and kind in ("question", "answered"):
            self.fails.append("%s: the session is not in Aa (<body> has neither class \"accessible\" nor \"accessible-mode\")" % where)
        if not near(r["zoom"], want, 0.001) and not (refused and r["zoom"] == 1):
            self.fails.append("%s: zoom %s (%s), this script's reading of the rule gives %s (%s)" % (where, r["zoom"], r["by"], want, by))
        if self.zoom is None or (self.aa and r.get("aa")):
            self.zoom = r["zoom"]
        if r["zoom"] > 1:
            if r["sw"] > r["cw"] + 1:
                self.sideways.append((where, kind, info.get("q"), r["sw"], r["cw"]))
            if r["units"] not in ("vh zoomed", "vh not zoomed"):
                self.fails.append("%s: zoomed, and the layer's account of the engine is %r" % (where, r["units"]))
            if kind in ("question", "answered") and r["n"] and r["bottom"] is not None and r["bottom"] > r["fold"] + 0.5:
                self.fails.append("%s: %s at %d px, %d px under the fold (%d) at zoom %s"
                                  % (where, "the answer controls end" if kind == "question" else "Next ends", r["bottom"], r["bottom"] - r["fold"], r["fold"], r["zoom"]))
        if kind in ("start", "results") and r.get("lowest") is not None:
            self.report.append("%s: the lowest button ends %d px %s the fold (zoom %s; reported, not judged)"
                               % (where, abs(r["lowest"] - r["fold"]), "under" if r["lowest"] > r["fold"] else "above", r["zoom"]))
        if shots and page is not None and (kind in ("start", "results") or info.get("q") == 1):
            name = "%s%s-%dx%d-%s.jpg" % (self.slug, "-aa" if self.aa else "", self.size[0], self.size[1], {"answered": "wrong-answer"}.get(kind, kind))
            await page.evaluate("window.scrollTo(0, 0)")
            await page.screenshot(path=os.path.join(shots, name), type="jpeg", quality=72)

    def summary(self):
        if self.refused:
            self.report.append("%s: *** THE LAYER REFUSED THIS ENGINE'S ZOOM: %s. The page stays unzoomed here (the rule would give %s). ***"
                               % (self.tag, self.refused, self.want))
        self.report.append("%s: zoom %s, limited by %s; %d screens" % (self.tag, self.zoom, self.by, self.n))


async def sideways_baseline(browser, base, root, j, html, stop_after):
    """A zoomed screen scrolls sideways: a fault only if the unzoomed page at the effective size does not."""
    eff = (int(j.size[0] / j.zoom), int(j.size[1] / j.zoom))
    flat = set()

    async def on(kind, r, info):
        if r["sw"] > r["cw"] + 1:
            flat.add((kind, info.get("q")))
    ctx, page = await open_page(browser, base, j.rel, eff, CHECK_SEED, layer=False, html=html, variant=j.variant, aa=j.aa)
    try:
        await walk(page, root, j.rel, on, stop_after=stop_after, variant=j.variant)
    finally:
        await ctx.close()
    for where, kind, q, sw, cw in j.sideways:
        if (kind, q) not in flat:
            j.fails.append("%s: scrolls sideways (%d px wide in a %d px window) and the unzoomed page at %dx%d does not" % (where, sw, cw, eff[0], eff[1]))


async def zoomed_facts(browser, base, root, j, page, html):
    """On a zoomed page, before anything is pressed: every media query answers as on the unzoomed page at the
    effective size (rule c, seen from outside), and 100vh still ends at the bottom of the screen."""
    W, H = j.size
    got = await page.evaluate(MEDIA_JS)
    vh = await page.evaluate(VH_JS)
    answers, flat_vh = [], None
    for rnd in (math.floor, math.ceil):
        eff = (int(rnd(W / j.zoom)), int(rnd(H / j.zoom)))
        c2, p2 = await open_page(browser, base, j.rel, eff, CHECK_SEED, layer=False, html=html, variant=j.variant, aa=j.aa)
        try:
            answers.append(dict(await p2.evaluate(MEDIA_JS)))
            if flat_vh is None:
                flat_vh = await p2.evaluate(VH_JS)
        finally:
            await c2.close()
    for text, matches in got:
        if all(a.get(text) is not None and a.get(text) != matches for a in answers):
            j.fails.append('%s: "@media %s" %s on the zoomed page and %s on an unzoomed %dx%d window (zoom %s)'
                           % (j.tag, text, "matches" if matches else "does not match", "does not" if matches else "does",
                              round(W / j.zoom), round(H / j.zoom), j.zoom))
    if vh["body"] > vh["ih"] + 2 and flat_vh["body"] <= flat_vh["ih"] + 2:
        j.fails.append("%s: the start screen's body is %d px tall on a %d px window at zoom %s, and fits the window unzoomed at the "
                       "effective size (100vh is not divided back)" % (j.tag, vh["body"], vh["ih"], j.zoom))


async def check_page(browser, base, root, rel, engine, size, whole, shots=None, layer_body=None, html=None, variant=None, aa=False):
    """(failures, report lines) for one page at one size in one engine. whole: a session to the results screen;
    otherwise the start screen, the first question and Next after a wrong answer. aa: in Aa, switched on by the page's
    own toggle once it has loaded."""
    j = Judge(root, rel, engine, size, html, variant, aa)
    stop_after = None if whole else 1

    async def on(kind, r, info):
        await j.screen(kind, r, info, page, shots if (size in SHOT_SIZES and engine == "chromium") else None)
    ctx, page = await open_page(browser, base, rel, size, CHECK_SEED, layer_body=layer_body, html=html, variant=variant, aa=aa)
    try:
        first = await page.evaluate(SCREEN_JS, None)
        j.zoom = first["zoom"]
        if first["zoom"] and first["zoom"] > 1:
            await zoomed_facts(browser, base, root, j, page, html)
        note = await walk(page, root, rel, on, stop_after=stop_after, variant=variant)
        want = {"start", "question", "answered"} | ({"results"} if whole else set())
        if note:
            j.fails.append("%s: the session stopped: %s" % (j.tag, note))
        elif not want <= j.kinds:
            j.fails.append("%s: the session did not reach %s" % (j.tag, ", ".join(sorted(want - j.kinds))))
    finally:
        await ctx.close()
    if j.sideways:
        await sideways_baseline(browser, base, root, j, html, stop_after)
    if rel in POINTER_VERIFIED and j.zoom and j.zoom > 1 and rel in POINTER_TESTS and not whole and variant is None:
        c3, p3 = await open_page(browser, base, rel, size, CHECK_SEED, layer_body=layer_body, html=html)
        try:
            bad = await POINTER_TESTS[rel](p3)
            j.fails.extend("%s: pointer test: %s" % (j.tag, f) for f in bad)
            j.report.append("%s: pointer test %s at zoom %s" % (j.tag, "FAILED" if bad else "passed", j.zoom))
        finally:
            await c3.close()
    j.summary()
    return j.fails, j.report


# The browser units. "<slug> <engine>": the page at all four sizes, start screen, first question and Next after a
# wrong answer (in every engine: what zoom is, and that the layer's rule and the engine agree). "<slug> session WxH":
# in Chromium, a whole session to the results screen at that size, for the ZOOM_SIZES only: at the FLAT_SIZES the zoom
# is 1, the engine units hold that, and a whole session there is what the games' own checks and phone-fit play. A whole
# session in every engine at every size would be 84 sessions of up to 90 s; one CI line may take about 110 s (canon 7.8.1).
def unit_names(engines):
    """Each page's units, then each of its ROUTES variants' ("<slug>~<variant>"), a variant's session only at the sizes it
    is offered at (variant_fits)."""
    pages = [(rel, v) for rel in MIGRATED for v in [None] + list(variants_of(rel))]
    tok = lambda rel, v: rel.split("/")[-2] + ("~" + v if v else "")  # noqa: E731
    out = ["%s %s" % (tok(rel, v), e) for rel, v in pages for e in engines]
    out += ["%s session %dx%d" % (tok(rel, v), w, h) for rel, v in pages for w, h in ZOOM_SIZES
            if variant_fits(rel, v, (w, h))]
    out += ["%s session aa %dx%d" % (tok(rel, v), w, h) for rel, v in pages for w, h in ZOOM_SIZES
            if variant_fits(rel, v, (w, h))]
    return out


# ---------------------------------------------------------------------------------------------------- after load
AFTER_LOAD = ["aa-switch", "zoom-change"]
PAIRS = ("games/higher-power/index.html", "pairs")


class _Reached(Exception):
    """Raised from a walk's on_screen to stop the session where it stands."""


async def play_to_question(page, root, rel, n=1, variant=None):
    """Play until question n is on screen, unanswered; '' or the walk's note on why it was not reached."""
    async def on(kind, r, info):
        if kind == "question" and info.get("q") == n:
            raise _Reached()
    try:
        note = await walk(page, root, rel, on, variant=variant)
    except _Reached:
        return ""
    return note or "the session ended before question %d" % n


async def controls_now(page, root, rel, variant=None):
    """The answer controls on the screen as it stands (walk's own reading), once the layout has gone quiet."""
    route = route_for(root, rel, variant)
    try:
        await asyncio.wait_for(page.evaluate(QUIET_JS, [250, 5000, False]), timeout=10)
    except Exception:
        pass
    await page.evaluate("window.scrollTo(0, 0)")
    r = await page.evaluate(SCREEN_JS, route.get("controls"))
    if not route.get("controls"):
        a = await page.evaluate("window.__pfAsking()")
        r["n"], r["bottom"] = a["n"], a["bottom"]
    return r


async def zoom_becomes(page, want, ms=3000):
    """The layer's zoom, once it is `want` or `ms` has passed."""
    got = None
    for _ in range(max(1, ms // 50)):
        got = await page.evaluate("window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : null")
        if near(got, want, 0.001):
            break
        await page.wait_for_timeout(50)
    return got


def aa_switch_pages(root=BASE):
    """[(page, zoom in normal mode, zoom in Aa)]: the MIGRATED pages whose need_aa sets a lower zoom than their need at
    1920x955, in MIGRATED's order."""
    data, size, out = load_data(root), ZOOM_SIZES[0], []
    for rel in MIGRATED:
        facts, entry = page_facts(root, rel), data.get(rel) or {}
        z = [expected_zoom(size[0], size[1], facts, entry.get(k), pointer_status(rel, facts))[0] for k in ("need", "need_aa")]
        if z[1] < z[0] - 0.001:
            out.append((rel, z[0], z[1]))
    return out


async def aa_switch(browser, base, root, layer_body=None):
    """(failures, report): Aa switched during play. The zoom follows it, the page is told once, the controls stay above
    the fold; nothing is told when the zoom stays."""
    size, fails, skipped = ZOOM_SIZES[0], [], []
    picks = aa_switch_pages(root)
    if not picks:
        return ["aa-switch: no MIGRATED page's need_aa sets a lower zoom than its need at %dx%d, so nothing proves the layer follows Aa" % size], []
    # The first of them that shows its Aa toggle during a question (bearing-blitz, the first, shows it on its start
    # screen only, so Aa cannot be switched there mid-question).
    ctx = None
    for rel, z_normal, z_aa in picks:
        tag = "aa-switch (%s, %dx%d)" % (rel.split("/")[-2], size[0], size[1])
        ctx, page = await open_page(browser, base, rel, size, CHECK_SEED, layer_body=layer_body)
        note = await play_to_question(page, root, rel)
        if note:
            await ctx.close()
            return ["%s: the first question was not reached: %s" % (tag, note)], []
        if await page.locator(aa_toggle(rel)).first.is_visible():
            break
        skipped.append(rel.split("/")[-2])
        await ctx.close()
        ctx = None
    if ctx is None:
        return ["aa-switch: none of %s shows its Aa toggle during a question, so nothing proves the layer follows Aa switched during "
                "play" % ", ".join(skipped)], []
    try:
        steps_ = [("Aa on", True, z_aa), ("Aa off again", False, z_normal)]
        got = await page.evaluate("MaffsLargeScreen.zoom()")
        if not near(got, z_normal, 0.001):
            fails.append("%s: zoom %s in normal mode, this script's reading of the rule gives %s" % (tag, got, z_normal))
        for name, on, want in steps_:
            before = await page.evaluate("window.__lsResizes")
            await press_aa(page, rel, on)
            got = await zoom_becomes(page, want, 1000)
            r = await controls_now(page, root, rel)
            events = (await page.evaluate("window.__lsResizes")) - before
            if not near(got, want, 0.001):
                fails.append("%s, %s: zoom %s (%s), this script's reading of the rule gives %s" % (tag, name, got, r["by"], want))
            if events != 1:
                fails.append("%s, %s: the window got %d resize events for one change of zoom (the layer sends exactly one; the window "
                             "was not resized)" % (tag, name, events))
            if not r["n"] or r["bottom"] is None:
                fails.append("%s, %s: no answer controls found" % (tag, name))
            elif r["bottom"] > r["fold"] + 0.5:
                fails.append("%s, %s: the answer controls end at %d px, %d px under the fold (%d) at zoom %s"
                             % (tag, name, r["bottom"], r["bottom"] - r["fold"], r["fold"], got))
            # a run that keeps the zoom tells the page nothing
            before = await page.evaluate("window.__lsResizes")
            await page.evaluate("MaffsLargeScreen.refresh()")
            await page.wait_for_timeout(100)
            extra = (await page.evaluate("window.__lsResizes")) - before
            if extra:
                fails.append("%s, %s: a run of the layer that kept the zoom sent %d resize events" % (tag, name, extra))
    except RuntimeError as e:
        fails.append("%s: %s" % (tag, e))
    finally:
        await ctx.close()
    return fails, ["%s: zoom %s in normal mode, %s in Aa; one resize event for each change%s"
                   % (tag, z_normal, z_aa, " (not %s: no Aa toggle on screen during a question)" % ", ".join(skipped) if skipped else "")]


CARDS_JS = r"""(sel) => [...document.querySelectorAll(sel)].map(el => { const r = el.getBoundingClientRect();
  return [r.left + window.scrollX, r.top + window.scrollY, r.width, r.height]; })"""


async def zoom_change(browser, base, root, layer_body=None):
    """(failures, report): the window resized across a zoom step with Higher Power's Pairs grid up, down and back. Each
    time, once the zoom has changed, the grid ends above the fold and is as a fresh layout leaves it."""
    rel, variant = PAIRS
    big, small = ZOOM_SIZES[1], ZOOM_SIZES[0]
    fails, report = [], []
    sel = route_for(root, rel, variant)["controls"]
    want = {s: Judge(root, rel, "chromium", s, variant=variant).want for s in (big, small)}
    tag = "zoom-change (%s~%s)" % (rel.split("/")[-2], variant)
    if not want[small] > 1 or not want[big] > want[small]:
        return ["%s: no zoom step between %dx%d (%s) and %dx%d (%s), so nothing proves the page is told"
                % ((tag,) + small + (want[small],) + big + (want[big],))], []
    ctx, page = await open_page(browser, base, rel, big, CHECK_SEED, layer_body=layer_body, variant=variant)
    try:
        note = await play_to_question(page, root, rel, n=2, variant=variant)
        if note:
            return ["%s: the grid was not reached: %s" % (tag, note)], []
        for frm, to in ((big, small), (small, big)):
            where = "%s, %dx%d to %dx%d" % ((tag,) + frm + to)
            await page.set_viewport_size({"width": to[0], "height": to[1]})
            got = await zoom_becomes(page, want[to])
            if not near(got, want[to], 0.001):
                fails.append("%s: zoom %s after the resize, this script's reading of the rule gives %s" % (where, got, want[to]))
                continue
            r = await controls_now(page, root, rel, variant)
            if not r["n"] or r["bottom"] is None:
                fails.append("%s: no grid found" % where)
                continue
            if r["bottom"] > r["fold"] + 0.5:
                fails.append("%s: the grid ends at %d px, %d px under the fold (%d) at zoom %s, with no further resize"
                             % (where, r["bottom"], r["bottom"] - r["fold"], r["fold"], got))
            # as a fresh layout leaves it: one more resize event, sent here, moves no card
            a = await page.evaluate(CARDS_JS, sel)
            await page.evaluate("window.dispatchEvent(new Event('resize'))")
            await controls_now(page, root, rel, variant)
            b = await page.evaluate(CARDS_JS, sel)
            moved = max([abs(x - y) for p, q in zip(a, b) for x, y in zip(p, q)] or [0])
            if len(a) != len(b) or moved > 0.5:
                fails.append("%s: the grid was not laid out under the new zoom %s: a further resize event moves or resizes a card by "
                             "%.1f px (the page was not told the zoom changed)" % (where, got, moved))
            report.append("%s: zoom %s, the grid ends %d px above the fold" % (where, got, r["fold"] - r["bottom"]))
    finally:
        await ctx.close()
    return fails, report


def launch_options(engine):
    """Firefox will not start as root when HOME belongs to another user, which is how a GitHub Actions container runs
    (HOME=/github/home, uid 0; Playwright's documented case): give it root's own home."""
    if engine == "firefox" and hasattr(os, "geteuid") and os.geteuid() == 0:
        return {"env": dict(os.environ, HOME="/root")}
    return {}


async def run_units(units, shots=None):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    bc = mpf().bc
    fails, report, missing = [], [], []
    proc, base = bc.start_stub_server()
    try:
        async with async_playwright() as pw:
            browsers = {}

            async def browser_for(engine):
                if engine not in browsers:
                    try:
                        browsers[engine] = await getattr(pw, engine).launch(**launch_options(engine))
                    except Exception as e:  # noqa: BLE001
                        browsers[engine] = None
                        missing.append("%s: %s" % (engine, " / ".join(x.strip() for x in str(e).split("\n") if x.strip())[:700]))
                return browsers[engine]
            for uid, shard_unit in units:
                if uid in AFTER_LOAD:
                    with shard_unit:
                        b = await browser_for("chromium")
                        if b is not None:
                            try:
                                f, r = await (aa_switch if uid == "aa-switch" else zoom_change)(b, base, BASE)
                            except Exception as e:  # noqa: BLE001
                                f, r = ["%s: the check itself failed: %s" % (uid, str(e).split("\n")[0][:200])], []
                            fails.extend(f)
                            report.extend(r)
                    continue
                parts = uid.split(" ")
                rel, variant = unit_page(parts[0])
                with shard_unit:
                    if parts[1] == "session":
                        aa = parts[2] == "aa"
                        w, h = (int(x) for x in parts[-1].split("x"))
                        jobs = [("chromium", (w, h), True, aa)]
                    else:
                        jobs = [(parts[1], size, False, False) for size in ZOOM_SIZES + FLAT_SIZES if variant_fits(rel, variant, size)]
                    for engine, size, whole, aa in jobs:
                        b = await browser_for(engine)
                        if b is None:
                            continue
                        try:
                            f, r = await check_page(b, base, BASE, rel, engine, size, whole, shots=shots, variant=variant, aa=aa)
                        except Exception as e:  # noqa: BLE001
                            f, r = ["%s: the check itself failed: %s" % (uid, str(e).split("\n")[0][:200])], []
                        fails.extend(f)
                        report.extend(r)
            for b in browsers.values():
                if b is not None:
                    await b.close()
    finally:
        proc.terminate()
    return fails, report, missing


# ---------------------------------------------------------------------------------------------------- the plants
def static_plants():
    """[(name, edit(root))]: each makes check_static fail on a temporary copy of the tree's pages."""
    def edit(rel, old, new, name, regex=False):
        def go(root):
            f = root / rel
            src = read(f)
            out = pc.apply_re_plant(src, old, new, name=name) if regex else pc.apply_plant(src, old, new, name=name)
            with open(f, "w", encoding="utf-8", newline="") as fh:
                fh.write(out)
        return go

    def tag_of(rel):
        return TAG_RE.search(read(BASE / rel)).group(0)
    a, b, c = MIGRATED[0], MIGRATED[1], MIGRATED[6]
    held = next((r for r in MIGRATED if pointer_status(r, page_facts(BASE, r)) == "held"), None)
    plants = [
        ("a MIGRATED page without the tag", edit(a, tag_of(a), "", "the tag removed")),
        ("a MIGRATED page carrying the tag twice", edit(b, tag_of(b), tag_of(b) + "\n" + tag_of(b), "the tag doubled")),
        ("an unlisted page carrying the tag", edit("games/seven-bridges/index.html", "</head>", tag_for(700, 700, "none") + "\n</head>", "a hand-linked page")),
        ("an unlisted opt-out", edit(b, r"<html\b", '<html data-large-screen="off"', "an unlisted opt-out", regex=True)),
        ("the layer's aaOn() not reading accessible-mode", edit(LAYER, "doc.body.classList.contains('accessible-mode')", "false", "accessible-mode dropped")),
        ("a tag whose need is not the data's", edit(c, r'data-need="(\d+)"', lambda m: 'data-need="%d"' % (int(m.group(1)) - 100), "the tag's need lowered", regex=True)),
        ("a tag whose data-need-aa is not the data's", edit(c, r'data-need-aa="(\d+)"', lambda m: 'data-need-aa="%d"' % (int(m.group(1)) - 100), "the tag's need in Aa lowered", regex=True)),
        ("a stale entry (a breakpoint added to the page)", edit(c, "</style>", "@media (min-height: 901px) { body { margin: 0; } }\n</style>", "a new breakpoint")),
    ]
    if held:
        plants.append(('a tag marked "verified" for a page not on POINTER_VERIFIED',
                       edit(held, 'data-pointer="held"', 'data-pointer="verified"', "the pointer status changed by hand")))
    return plants


def list_plants():
    """[(name, plant(root) -> check_static's keyword arguments, the failure expected)]: rules 6 and 7, each planted in
    this script's own source and read back with lists_from_source(), as the check reads the base's copy."""
    src = read(BASE / THIS)

    def neither(root):
        planted = pc.apply_re_plant(src, r"(?<=\s)seven-bridges(?=\s)", "", name="seven-bridges taken off NOT_YET")
        got = lists_from_source(planted)
        return {"migrated": got["MIGRATED"], "not_yet": got["NOT_YET"]}

    def added(root):
        # A MIGRATED page put back on NOT_YET, its tag taken off: a tree that passes every other rule.
        rel = MIGRATED[0]
        planted = pc.apply_plant(src, '    "%s",\n' % rel, "", name="%s taken off MIGRATED" % rel)
        planted = pc.apply_plant(planted, 'NOT_YET_SLUGS = """\n', 'NOT_YET_SLUGS = """\n%s\n' % rel.split("/")[1],
                                 name="%s added to NOT_YET" % rel)
        page = root / rel
        text = read(page)
        text = pc.apply_plant(text, TAG_RE.search(text).group(0), "", name="its tag removed")
        with open(page, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        got = lists_from_source(planted)
        return {"migrated": got["MIGRATED"], "not_yet": got["NOT_YET"], "base": NOT_YET}
    return [("a game page on neither MIGRATED nor NOT_YET", neither, "on neither MIGRATED nor NOT_YET"),
            ("a page added to NOT_YET (it may only shrink)", added, "added to NOT_YET")]


def zoom_read_plants(tmp):
    """Rule 8's plants: a game page given the zoom read the rule exists for must fail with rule 8's own message; each
    form the rule names must be read as a fault, and the layer's own two calls as none."""
    bad = []
    rel = MIGRATED[0]
    name = "rule 8: a game page that reads getComputedStyle(document.documentElement).zoom"
    root = copy_tree(tmp)
    try:
        text = pc.apply_plant(read(root / rel), "</body>",
                              "<script>var z = parseFloat(getComputedStyle(document.documentElement).zoom) || 1;</script>\n</body>",
                              name="a private reading of the zoom")
        with open(root / rel, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        found = [x for x in check_static(root) if "rule 8" in x and x.startswith(rel + ":")]
        print("  %-78s %s" % (name, "caught: " + found[0][:90] if found else "*** MISSED ***"))
        if not found:
            bad.append("plant not caught: " + name)
    except pc.StalePlant as e:
        bad.append(str(e))
        print("  %-78s *** %s ***" % (name, e))
    forms = ["z = parseFloat(getComputedStyle(document.documentElement).zoom) || 1",
             "var root = document.documentElement; z = getComputedStyle(root).zoom",
             "z = getComputedStyle(el.closest('html'))['zoom']",
             "z = window.getComputedStyle(document.documentElement).getPropertyValue('zoom')",
             "z = document.documentElement.style.zoom",
             "var html = document.documentElement;\nz = html.style.zoom",
             "z = document.documentElement.currentCSSZoom",
             "z = root.style.getPropertyValue('--maffs-large-zoom')",
             ".card { width: calc(200px / var(--maffs-large-zoom, 1)); }"]
    fine = ["var z = window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : 1;",
            "var room = MaffsLargeScreen.toPage(window.innerHeight - box.getBoundingClientRect().bottom);",
            "const zoom = (window.MaffsLargeScreen && MaffsLargeScreen.state().zoom) || 1;",
            "/* a phone zooms out to show what overflows */ card.style.zoom = 1;"]
    missed = [f for f in forms if not zoom_reads(f)]
    wrong = [f for f in fine if zoom_reads(f)]
    name = "rule 8: every form it names is a fault (%d), the layer's own calls are not (%d)" % (len(forms), len(fine))
    print("  %-78s %s" % (name, "caught" if not missed and not wrong else "*** MISSED %s; WRONGLY CAUGHT %s ***" % (missed, wrong)))
    bad.extend("rule 8 does not read this as a fault: " + f for f in missed)
    bad.extend("rule 8 reads the layer's own conversion as a fault: " + f for f in wrong)
    return bad


def copy_tree(tmp):
    dst = tmp / "tree"
    if dst.exists():
        shutil.rmtree(dst)
    for rel in MIGRATED + ["games/seven-bridges/index.html", LAYER, DATA]:
        (dst / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(BASE / rel, dst / rel)
    shutil.copytree(BASE / "schools" / "assets", dst / "schools" / "assets", dirs_exist_ok=True)
    return dst


def layer_plants():
    """[(name, layer text, page, size, the failure expected)]: a rule removed from the layer; the browser check on that
    page must fail. Each page and size is one where that rule is the one that limits the zoom."""
    src = read(BASE / LAYER)
    out = []
    spec = [
        ("rule c removed (a page zooms across its own height breakpoint)",
         [("      if ((x.kind === 'ge' || x.kind === 'lt') && v >= x.t) cap(", "      if (false) cap("),
          ("      if ((x.kind === 'le' || x.kind === 'gt') && v > x.t) cap(", "      if (false) cap(")], "c: "),
        ("rule d removed (a page's zoom ignores its height need)",
         [("    cap(steps(H / need, false), 'd: height need ' + need);", "")], "d: "),
        ("rule e removed (a page that reads clientX is zoomed, unverified)",
         [("    if (pointer !== 'none' && pointer !== 'verified') return { zoom: 1, by: 'e: pointer use not verified' };", "")], "e: "),
    ]
    data = load_data(BASE)
    for name, edits, rule in spec:
        body = src
        for old, new in edits:
            body = pc.apply_plant(body, old, new, name=name)
        # the page and size where this rule limits the zoom, by this script's own reading
        where = None
        for rel in MIGRATED:
            facts = page_facts(BASE, rel)
            for size in ZOOM_SIZES:
                z, by = expected_zoom(size[0], size[1], facts, (data.get(rel) or {}).get("need"), pointer_status(rel, facts))
                if by.startswith(rule) and where is None:
                    where = (rel, size)
        out.append((name, body, where, rule))
    return out


async def run_plants(engine="chromium"):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    bc = mpf().bc
    bad = []
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="large-screen-selftest-"))
    try:
        clean = check_static(copy_tree(tmp))
        if clean:
            bad.append("the clean copy fails the static check: %s" % clean[:3])
        for name, plant in static_plants():
            root = copy_tree(tmp)
            try:
                plant(root)
            except pc.StalePlant as e:
                bad.append(str(e))
                print("  %-78s *** %s ***" % (name, e))
                continue
            found = check_static(root)
            print("  %-78s %s" % (name, "caught: " + found[0][:90] if found else "*** MISSED ***"))
            if not found:
                bad.append("plant not caught: " + name)
        for name, plant, want in list_plants():
            root = copy_tree(tmp)
            try:
                kw = plant(root)
            except pc.StalePlant as e:
                bad.append(str(e))
                print("  %-78s *** %s ***" % (name, e))
                continue
            found = [x for x in check_static(root, **kw) if want in x]
            print("  %-78s %s" % (name, "caught: " + found[0][:90] if found else "*** MISSED ***"))
            if not found:
                bad.append("plant not caught: " + name)
        bad.extend(zoom_read_plants(tmp))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    proc, base = bc.start_stub_server()
    try:
        async with async_playwright() as pw:
            browser = await getattr(pw, engine).launch(**launch_options(engine))
            try:
                plants = layer_plants()
            except pc.StalePlant as e:
                bad.append(str(e))
                plants = []
            for name, body, where, rule in plants:
                if where is None:
                    bad.append("plant %r: no MIGRATED page is limited by rule %s at %s, so nothing proves the check for it" % (name, rule, ZOOM_SIZES))
                    print("  %-78s *** NO PAGE LIMITED BY THIS RULE ***" % name)
                    continue
                rel, size = where
                f, _ = await check_page(browser, base, BASE, rel, engine, size, False, layer_body=body)
                hit = [x for x in f if "this script's reading of the rule gives" in x]
                print("  %-78s %s" % (name, "caught: " + hit[0][:110] if hit else "*** MISSED ***"))
                if not hit:
                    bad.append("plant not caught: " + name)
            # after load: the layer ignoring data-need-aa, and the layer not telling the page its zoom changed
            src = read(BASE / LAYER)
            for name, old, new, unit, want in [
                ("the layer ignoring data-need-aa (aa-switch)", "n = aa ? needAa : need,", "n = need,", aa_switch, "this script's reading of the rule gives"),
                ("the layer not dispatching resize after a zoom change (zoom-change)", "      window.dispatchEvent(ev);\n", "", zoom_change, "the page was not told the zoom changed"),
            ]:
                try:
                    body = pc.apply_plant(src, old, new, name=name)
                except pc.StalePlant as e:
                    bad.append(str(e))
                    print("  %-78s *** %s ***" % (name, e))
                    continue
                f, _ = await unit(browser, base, BASE, layer_body=body)
                hit = [x for x in f if want in x]
                print("  %-78s %s" % (name, "caught: " + hit[0][:110] if hit else "*** MISSED ***"))
                if not hit:
                    bad.append("plant not caught: " + name)
            # a MIGRATED page without the layer, in the browser: the tag removed from the served page
            rel = MIGRATED[1]
            html = pc.apply_plant(read(BASE / rel), TAG_RE.search(read(BASE / rel)).group(0), "", name="the tag removed from the served page")
            f, _ = await check_page(browser, base, BASE, rel, engine, ZOOM_SIZES[0], False, html=html)
            hit = [x for x in f if "the layer is not running" in x]
            name = "a MIGRATED page served without the tag (in the browser)"
            print("  %-78s %s" % (name, "caught: " + hit[0][:110] if hit else "*** MISSED ***"))
            if not hit:
                bad.append("plant not caught: " + name)
            await browser.close()
    finally:
        proc.terminate()
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true", help="the planted faults only")
    ap.add_argument("--static", action="store_true", help="the static check only")
    ap.add_argument("--only", help="browser units whose name holds this text (local use; no plants)")
    ap.add_argument("--engines", default=None, help="comma-separated; default: all three in CI, those installed otherwise")
    ap.add_argument("--shots", metavar="DIR", help="save a screenshot of each screen at 1920x955 and 1366x650 (Chromium)")
    bc = mpf().bc
    bc.shard_args(ap)
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    in_ci = bool(os.environ.get("CI"))
    engines = args.engines.split(",") if args.engines else ENGINES
    shard = bc.Shard(__file__, args)
    all_units = ["static"] + unit_names(engines) + AFTER_LOAD + ["plants"]
    mine = shard.pick(all_units)
    if args.selftest:
        mine = ["plants"]
    elif args.static:
        mine = ["static"]
    elif args.only:
        mine = [u for u in all_units if args.only in u and u != "plants"]
    fails = []
    if "static" in mine:
        with shard.unit("static"):
            try:
                base, how = base_not_yet(), ""
            except Exception as e:  # noqa: BLE001
                base, how = None, "unreadable"
                fails.append("rule 7: the base's NOT_YET cannot be read (%s)" % str(e).split("\n")[0][:200])
            if base is None and not how:
                how = "the base has none: this NOT_YET is the baseline"
            fails.extend(check_static(BASE, base=base))
            print("check-large-screen: static %s (%d MIGRATED, %d NOT_YET, %d OPT_OUT, %d POINTER_VERIFIED; base NOT_YET: %s)"
                  % ("FAIL" if fails else "PASS", len(MIGRATED), len(NOT_YET), len(OPT_OUT), len(POINTER_VERIFIED),
                     how or "%d pages" % len(base)))
    browser_units = [(u, shard.unit(u)) for u in mine if u not in ("static", "plants")]
    if browser_units:
        if args.shots:
            os.makedirs(args.shots, exist_ok=True)
        f, report, missing = asyncio.run(run_units(browser_units, shots=args.shots))
        fails.extend(f)
        for line in report:
            print("  " + line)
        for line in missing:
            if in_ci or args.engines:
                fails.append("engine not available: " + line)
            else:
                print("  NOT RUN (engine not installed here; CI runs it): " + line)
    if "plants" in mine:
        with shard.unit("plants"):
            bad = asyncio.run(run_plants())
            fails.extend("self-test: " + b for b in bad)
            print("check-large-screen self-test: %s" % ("FAIL" if bad else "PASS, every plant caught"))
    for f in fails[:120]:
        print("FAIL:", f)
    if len(fails) > 120:
        print("FAIL: ... and %d more" % (len(fails) - 120))
    print("check-large-screen: %s" % ("FAIL" if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
