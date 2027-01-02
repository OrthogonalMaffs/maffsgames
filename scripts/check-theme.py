#!/usr/bin/env python3
# ci-deps: per-page
"""Every game in one adult register: the shared theme, the palette its roster levels give it.

    python scripts/check-theme.py              # CI: fails only on a MIGRATED game, or on the rule itself
    python scripts/check-theme.py --verbose    # every NOT_YET game's findings, and the wording inventory
    python scripts/check-theme.py --root <copy of the repo>   # testing

Until October 2026 every game styled itself from scratch in inline CSS, and canon licensed a
light, playful row (Nunito + Press Start 2P) for any game a Year 6 or KS3 student might play.
Nothing was shared and nothing was checked, so the register drifted game by game: six games
with pixel or rounded fonts, twelve rendering a different row from the one canon gave them,
colour names that differ between games. The fix is the footer's pattern (canon §7.5.2): one
stylesheet (schools/assets/theme.css), one canon rule (§7.5), one check (this file).

There is one palette, cream (light), for every game (Jon, 11 Dec 2026, contract NEW-LOOK-C1b: the
dark palette for post-16 games is retired). palette() below is still the only copy of the rule
(canon §7.5): it reads the Levels column of docs/rules/game-roster.md, gives "light" for every
known level, and a level label it does not know is an error, not a default. Every migrated
game carries data-theme="light". The palette unit runs on every run of this check.

Every roster game is in exactly one of two lists:
  MIGRATED  every rule enforced; a breach fails CI.
  NOT_YET   reported, never fails. Migration is per game, in its own contract, never by sweep.

The rules, per game (games/<slug>/index.html):
  - links THEME_LINK exactly once, inside <head>;
  - <html> carries the data-theme that palette() gives;
  - no font-family (in CSS, a style attribute or script) outside the allowed stacks, and no
    font stylesheet but theme.css's (no Google Fonts link of its own);
  - no redefinition of a base token (BASE_TOKENS) in the game's own CSS or script;
  - no hex colour literal outside a :root block (a theme colour belongs in a token);
  - no emoji in <h1>.
Report only, for Jon to rule on: age-specific wording (a year group, a key stage, "primary" or
"secondary school", "your teacher") in each game's static page text, which is its start screen
and anything else written in the HTML. Text a script builds as the game runs is not read.
"""
import argparse, json, pathlib, re, sys

BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bank_common as _bc  # noqa: E402  RULES-MOVE: the roster's one path is bank_common.ROSTER_REL
ROSTER = _bc.ROSTER_REL
THEME_PATH = "schools/assets/theme.css"
THEME_LINK = '<link rel="stylesheet" href="/schools/assets/theme.css">'

# ── The palette rule (canon §7.5). The only copy. ───────────────────────────────────────────
# The dark palette was retired (Jon, 11 Dec 2026): every game is light. The two sets below are
# kept as the list of KNOWN levels, so a new label is still an error, not a silent default. They now come from the one
# table of site levels (scripts/roster-levels.json).
def _label_palettes():
    """{lower-cased roster label: palette}: each roster label's level key is in scripts/roster-levels.json "labels", its
    palette in "levels" (the one table of site levels, MN-CORE LEVELS-ONE-TABLE). Compared lower-cased."""
    path = BASE / "scripts" / "roster-levels.json"
    with open(path, encoding="utf-8") as fh:
        t = json.load(fh)
    return {label: t["levels"][key]["palette"] for label, key in t["labels"].items()}


LABEL_PALETTE = _label_palettes()
LIGHT_LEVELS = {l for l, p in LABEL_PALETTE.items() if p == "light"}
DARK_LEVELS = {l for l, p in LABEL_PALETTE.items() if p == "dark"}   # none: every game is light


class UnknownLevel(Exception):
    pass


def palette(levels):
    """Every game is light (Jon, 11 Dec 2026); an unknown level is an error."""
    unknown = [l for l in levels if l.lower() not in LABEL_PALETTE]
    if unknown or not levels:
        raise UnknownLevel(", ".join(unknown) or "(no levels)")
    return "light"


def palette_unit():
    """The palette unit: every known level, alone and mixed, gives light (a post-16-only game
    included), and an unknown level or no levels raises. Returns the failures."""
    bad = []
    for lv in sorted(LABEL_PALETTE):
        if palette([lv]) != "light":
            bad.append("palette([%r]) is not light" % lv)
    if palette(["A-Level", "L4"]) != "light" or palette(["Core"]) != "light":
        bad.append("a post-16-only game is not light")
    for levels in (["Sixth Form"], ["KS3", "Sixth Form"], []):
        try:
            palette(levels)
            bad.append("palette(%r) did not raise" % (levels,))
        except UnknownLevel:
            pass
    return bad


# ── The two lists. Move a game from NOT_YET to MIGRATED in the PR that migrates it. ─────────
MIGRATED = [
    "split-it",           # the pilot, 2 Oct 2026
    "just-pythag-it-bruv",  # built to the theme, 4 Oct 2026 (unlisted until Jon approves it)
    "how-many-parts",  # built to the theme, 20 Oct 2026 (unlisted until Jon approves it)
    "take-a-walk",  # built to the theme, 23 Oct 2026 (unlisted until Jon approves it)
    "squared-squirrel",  # built to the theme, 23 Oct 2026 (unlisted until Jon approves it)
    "i-found-a-mark",  # built to the theme, 27 Oct 2026 (unlisted until Jon approves it)
    "bracket-factor",  # built to the theme, 27 Oct 2026 (contract HC-FACTOR); listed 20 Dec 2026 (Jon approved 20 Dec 2026, 19:34)
    "maffs-it-then-plot-it-bruv",  # built to the theme, 22 Dec 2026 (contract MAFFS-IT-PLOT-IT); listed 27 Dec 2026 (Jon approved 27 Dec 2026, 19:13)
    "y-so-steep",  # built to the theme, 27 Oct 2026 (contract Y-SO-STEEP); listed 6 Dec 2026 (Jon approved after playing it, 6 Dec 2026, 16:41)
    "whose-side-are-you-on",  # built to the theme, 5 Nov 2026 (unlisted until Jon approves it)
    "who-ate-all-the-pies",  # built to the theme, 27 Oct 2026 (unlisted until Jon approves it)
    "its-on-sale",  # built to the theme, 27 Oct 2026 (contract ITS-ON-SALE); listed 10 Dec 2026 (Jon approved 10 Dec 2026, 14:02)
    "as-you-can-see",  # built to the theme, 27 Oct 2026 (contract AS-YOU-CAN-SEE); listed 2 Dec 2026 (Jon approved 2 Dec 2026, 18:50)
    "possibly-maybe",  # built to the theme, 27 Oct 2026 (unlisted until Jon approves it)
    "cast-away",  # built to the theme, 10 Nov 2026 (unlisted until Jon approves it)
    "its-a-sine",  # built to the theme, 17 Nov 2026; listed 17 Nov 2026 (Jon approved 17 Nov 2026)
    "i-dropped-my-ice-cream",  # built to the theme, 18 Nov 2026 (unlisted until Jon approves it)
    "lend-me-a-fiver",  # built to the theme, 18 Dec 2026 (contract LEND-ME-A-FIVER; unlisted until Jon approves it)
    "bigger-bit",  # built to the theme, 29 Dec 2026 (contract BIGGER-BIT); listed 2 Jan 2027 (Jon approved 2 Jan 2027, 17:05)
    "rtfq",  # built to the theme, 29 Dec 2026 (contract RTFQ); listed 31 Dec 2026 (Jon approved 30 Dec 2026, 21:38)
    "walked-on-the-bus",  # built to the theme, 29 Dec 2026 (contract WALKED-ON-THE-BUS; unlisted until Jon approves it)
    "its-all-greek-to-me",  # built to the theme, 29 Dec 2026 (contract ITS-ALL-GREEK; unlisted until Jon approves it)
    "sums-in-disguise",  # built to the theme, 18 Nov 2026, both looks; listed 24 Nov 2026 (Jon approved 24 Nov 2026)
    "some-thingies",  # built to the theme, 21 Nov 2026, both looks (contract SOME-THINGIES); listed 24 Nov 2026 (Jon approved 24 Nov 2026)
    "maffscards",  # built to the theme, 20 Nov 2026 (contract MAFFSCARDS-GAME); listed 24 Nov 2026 (Jon approved 24 Nov 2026)
    "its-just-base-60-bruv",  # built to the theme, 24 Nov 2026 (contract BASE-60); listed 26 Nov 2026 (Jon approved 26 Nov 2026)
    "d-by-dx-why",  # built to the theme, 26 Nov 2026 (contract D-BY-DX-BUILD); listed 10 Dec 2026 (Jon approved 10 Dec 2026, 12:50)
    "3-gon-line-up",  # built to the theme, 28 Nov 2026 (contract 3-GON-LINE-UP-BUILD); listed 10 Dec 2026 (Jon approved 10 Dec 2026, 14:26)
    "venn-diagrams-again",  # built to the theme, 29 Nov 2026 (contract VENN-DIAGRAMS-AGAIN-BUILD); listed 2 Dec 2026 (Jon approved 2 Dec 2026, 19:42)
    "correlation-or-coincidence",  # rebuilt to the theme, 4 Oct 2026 (resit audit rebuild)
    "estimation-engine",  # rebuilt to the theme, 5 Oct 2026 (SR-12 rebuild)
    "factor-race",  # migrated 25 Oct 2026 (contract THEME-FR-DA)
    "distinctly-average",  # migrated 25 Oct 2026 (contract LOOK-REDS-2)
    "simultaneous-solver",  # rebuilt to the theme, 6 Oct 2026 (staged elimination; the keypad and the calculator badge live in theme.css)
    "prime-factorisation",  # migrated 4 Nov 2026 (contract LOOK-REFRESH-1)
    "percentage-flip",  # migrated 4 Nov 2026 (contract LOOK-REFRESH-1)
    "unit-converter",  # migrated 11 Dec 2026 (contract NEW-LOOK-C1c)
    "fraction-equivalence",  # migrated 4 Nov 2026 (contract LOOK-REFRESH-1)
    "52dle",  # rebuilt to the theme, 20 Nov 2026 (contract 52DLE-REBUILD)
    "scale-factor-scaling",  # migrated 24 Nov 2026, contract HALF-THE-SIZE-LOOK
    "think-of-a-number",  # migrated 24 Nov 2026, contract THINK-FIT
    "equatle",  # migrated 1 Dec 2026, contract EQUATLE-LOOK-MODES
    "like-terms-collector",  # migrated 11 Dec 2026 (contract NEW-LOOK-D1)
    "estimation-golf",  # migrated 11 Dec 2026 (contract NEW-LOOK-D1)
    "sequence-solver",  # migrated 11 Dec 2026 (contract NEW-LOOK-D1)
    "formula-plug-in",  # migrated 11 Dec 2026 (contract NEW-LOOK-D3)
    "circle-theorem-spotter",  # migrated 11 Dec 2026 (contract NEW-LOOK-D3)
    "index-laws",  # migrated 11 Dec 2026 (contract NEW-LOOK-D3)
    "tax-theft",  # migrated 11 Dec 2026 (contract NEW-LOOK-D3)
    "seven-bridges",  # migrated 11 Dec 2026 (contract NEW-LOOK-D3)
    "four-quadrant-explorer",  # migrated 11 Dec 2026 (contract NEW-LOOK-D2)
    "free-daily-pizza",  # migrated 11 Dec 2026 (contract NEW-LOOK-D2)
    "negative-number-line",  # migrated 11 Dec 2026 (contract NEW-LOOK-D2)
    "prime-or-composite",  # migrated 11 Dec 2026 (contract NEW-LOOK-D2)
    "six-sevens-bruv",  # migrated 11 Dec 2026 (contract NEW-LOOK-D2)
    "trig-wars",  # migrated 11 Dec 2026 (contract NEW-LOOK-D4)
    "formula-forge",  # migrated 11 Dec 2026 (contract NEW-LOOK-D4)
    "prisoners-dilemma",  # migrated 11 Dec 2026 (contract NEW-LOOK-D4)
    "surd-simplifier",  # migrated 11 Dec 2026 (contract NEW-LOOK-D4)
    "standard-form-blitz",  # migrated 11 Dec 2026 (contract NEW-LOOK-D4)
    "core-maths-paper1",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "given-that",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "higher-power",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "decimal-detective",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "formula-unlocked",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "graph-transformer",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "terrible-advice",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "linear-equation-solver",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "core-maths-paper2b",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "maths-court",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "truth-buster",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "wrong-on-the-internet",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "quadratic-factoriser",  # migrated 12 Dec 2026 (contract NEW-LOOK-REST)
    "bearing-blitz",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "integration-duel",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "differentiation-duel",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "shape-shifter",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "word-problem-decoder",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "spot-the-muppet",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "spot-the-error",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "fermi-lab",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "probability-pioneer",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "proof-builder",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "expected-damage",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "growth-and-decay",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "core-maths-paper2a",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "eigenvector-engine",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "angle-ace",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "modular-battle",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "matrix-crunch",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "better-value",  # migrated 14 Dec 2026 (contract NEW-LOOK-REST)
    "constructions-lab",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "equation-builder",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "gradient-hunter",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "new-shapes",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "trig-worms",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "proportion-blaster",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "trig-identity-duel",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "probability-paradox",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "coordinate-geometry-dash",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "chart-interrogator",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "component-crusher",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "core-maths-paper2c",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "expectation-station",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "screening-room",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "stat-attack",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "force-resolver",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "glorious-gantt",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "moments-master",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "suvat",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "test-the-claim",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "binomial-blaster",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "dimension-checker",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "log-laws",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "normal-navigator",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "partial-fractions-duel",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "boolean-blitz",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "characteristic-quest",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "complex-converter",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "eigenvalue-extractor",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "factor-theorem",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "regression-rumble",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
    "truth-will-set-you-free",  # migrated 16 Dec 2026 (contract NEW-LOOK-REST)
]
NOT_YET = [
    "graph-sketcher", "curling-friction", # unlisted, rebuild rows bring them to cream (contract NEW-LOOK-REST)
]
# Folders under games/ that are not roster games, each with its reason.
NOT_ROSTER = {
    "the-perfect-prank": "the original prototype, unlisted and off the roster (docs/history/claude-md-archive.md, Escape Rooms); "
                         "its own long-form design, like the escape rooms",
    "hc-factor": "a forwarding page to bracket-factor (BRACKET-FACTOR, Jon 18 Dec 2026), no game",
}

BASE_TOKENS = ["bg", "surface", "surface-alt", "text", "muted", "border", "correct", "wrong",
               "hint", "font-text", "font-num"]
ALLOWED_FAMILIES = {"outfit", "jetbrains mono", "opendyslexic", "var(--font-text)",
                    "var(--font-num)", "inherit", "sans-serif", "serif", "monospace",
                    "system-ui", "ui-monospace", "ui-sans-serif"}

# A face one page may add to the register, with the brief that asked for it: that page only, and only that face.
PAGE_FACES = {"rtfq": "Patrick Hand"}      # RTFQ-PAPER, 30 Dec 2026: a student's handwriting on the answer paper

ROW = re.compile(r"^\|\s*(?:\d+|—)\s*\|[^|]*\|\s*`([^`]+)`\s*\|([^|]*)\|", re.M)
STYLE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.S | re.I)
SCRIPT = re.compile(r"<script\b[^>]*>.*?</script>", re.S | re.I)
HEAD_END = re.compile(r"</head>", re.I)
HTML_TAG = re.compile(r"<html\b[^>]*>", re.I)
DATA_THEME = re.compile(r"""\bdata-theme\s*=\s*["']([^"']*)["']""", re.I)
ROOT_BLOCK = re.compile(r":root\s*\{[^}]*\}")
# A colour literal: 3, 4, 6 or 8 hex digits, not an HTML entity (&#...;) or a fragment link.
HEX = re.compile(r"(?<![&\w])(?<!href=\")(?<!href=')#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])")
FONT_DECL = re.compile(r"font-family\s*:\s*([^;{}\n\"`]+)", re.I)
FONT_JS = re.compile(r"""fontFamily\s*=\s*(['"`])(.*?)\1""")
FONT_SHORTHAND = re.compile(r"""\bfont\s*:\s*[^;{}\n]*?\d(?:px|em|rem|pt|%)\S*\s+([^;{}\n"`]+)""", re.I)
GFONTS = re.compile(r"fonts\.googleapis\.com/css2?\?([^\"')\s>]+)", re.I)
H1 = re.compile(r"<h1\b[^>]*>(.*?)</h1>", re.S | re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]")
TOKEN_DEF = re.compile(r"(?<![\w-])--(%s)\s*:" % "|".join(sorted((re.escape(t) for t in BASE_TOKENS),
                                                                    key=len, reverse=True)))
TOKEN_JS = re.compile(r"""setProperty\(\s*['"]--(%s)['"]""" % "|".join(re.escape(t) for t in BASE_TOKENS))
AGE_WORDING = re.compile(r"\b(?:Years?\s*\d{1,2}(?:\s*[–-]\s*\d{1,2})?(?!\d)|KS\s*\d|Key\s+Stage\s*\d?|primary\s+school|"
                         r"secondary\s+school|your\s+teacher)\b", re.I)


def roster(root):
    text = (root / ROSTER).read_text(encoding="utf-8")
    return {m.group(1): [l.strip() for l in m.group(2).split(",") if l.strip()]
            for m in ROW.finditer(text)}


def families(value):
    value = re.sub(r"!\s*important", "", value)
    out = []
    for part in value.split(","):
        name = part.strip().strip("'\"").strip().lower()
        if name:
            out.append(name)
    return out


def static_text(html):
    body = re.split(r"<body\b[^>]*>", html, maxsplit=1, flags=re.I)[-1]
    body = SCRIPT.sub(" ", body)
    body = STYLE.sub(" ", body)
    body = re.sub(r"<footer\b.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", "\n", body)
    return [re.sub(r"\s+", " ", l).strip() for l in body.split("\n") if l.strip()]


def findings(html, expected, slug=None):
    """Every breach of the register in one game's page, as (rule, detail) pairs."""
    out = []
    face = PAGE_FACES.get(slug)
    allowed = ALLOWED_FAMILIES | ({face.lower(), "cursive"} if face else set())
    head_end = HEAD_END.search(html)
    n = html.count(THEME_LINK)
    if n != 1:
        out.append(("theme.css", "links theme.css %d times (expected once)" % n))
    elif not head_end or html.find(THEME_LINK) > head_end.start():
        out.append(("theme.css", "theme.css link is not inside <head>"))

    tag = HTML_TAG.search(html)
    got = DATA_THEME.search(tag.group(0)) if tag else None
    if not got:
        out.append(("data-theme", '<html> has no data-theme (the rule gives "%s")' % expected))
    elif got.group(1) != expected:
        out.append(("data-theme", '<html data-theme="%s"> but the rule gives "%s"' % (got.group(1), expected)))

    styles = STYLE.findall(html)
    rest = STYLE.sub(" ", html)
    bad_fonts = set()
    for css in styles:
        for m in FONT_DECL.finditer(css):
            bad_fonts.update(f for f in families(m.group(1)) if f not in allowed)
        for m in FONT_SHORTHAND.finditer(css):
            bad_fonts.update(f for f in families(m.group(1)) if f not in allowed)
    for m in FONT_DECL.finditer(rest):
        bad_fonts.update(f for f in families(m.group(1)) if f not in allowed)
    for m in FONT_JS.finditer(html):
        bad_fonts.update(f for f in families(m.group(2)) if f not in allowed)
    for f in sorted(bad_fonts):
        out.append(("font", "font-family outside the allowed stacks: %s" % f))
    for m in GFONTS.finditer(html):
        if face and m.group(1) == "family=%s&display=swap" % face.replace(" ", "+"):
            continue
        out.append(("font", "loads its own Google Fonts (%s); theme.css loads the stacks"
                    % re.sub(r"&display=\w+", "", m.group(1))[:80]))

    redefined = set()
    for css in styles:
        redefined.update(TOKEN_DEF.findall(css))
    redefined.update(TOKEN_DEF.findall(rest))
    redefined.update(TOKEN_JS.findall(html))
    for t in sorted(redefined):
        out.append(("token", "redefines the base token --%s (it belongs to theme.css)" % t))

    hexes = []
    for css in styles:
        hexes += HEX.findall(ROOT_BLOCK.sub(" ", css))
    hexes += HEX.findall(rest)
    if hexes:
        out.append(("hex", "%d hex colour literal(s) outside :root, e.g. %s"
                    % (len(hexes), ", ".join(sorted(set(hexes))[:4]))))

    for h in H1.findall(html):
        if EMOJI.search(h):
            out.append(("emoji", "emoji in <h1>: %s" % re.sub(r"<[^>]+>|\s+", " ", h).strip()[:60]))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(BASE))
    ap.add_argument("--verbose", action="store_true",
                    help="list every NOT_YET finding and the age-wording inventory")
    args = ap.parse_args()
    root = pathlib.Path(args.root).resolve()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # a Windows console is cp1252

    errors = [("palette unit", b) for b in palette_unit()]   # fail CI
    if not (root / THEME_PATH).is_file():
        errors.append((THEME_PATH, "missing"))
    games = roster(root)
    expected = {}
    for slug, levels in games.items():
        try:
            expected[slug] = palette(levels)
        except UnknownLevel as e:
            errors.append((slug, "roster level the palette rule cannot place: %s "
                           "(add it to canon §7.5 and palette(), never default it)" % e))

    listed = MIGRATED + NOT_YET
    for slug in sorted({s for s in listed if listed.count(s) > 1}):
        errors.append((slug, "listed more than once in MIGRATED/NOT_YET"))
    for slug in sorted(set(listed) - set(games)):
        errors.append((slug, "in MIGRATED/NOT_YET but not on the roster: remove it"))
    for slug in sorted(set(games) - set(listed)):
        errors.append((slug, "on the roster but in neither MIGRATED nor NOT_YET "
                       "(a new game is built to the theme and goes in MIGRATED)"))
    games_dir = root / "games"
    for d in sorted(p.name for p in games_dir.iterdir() if p.is_dir()):
        if d not in games and d not in NOT_ROSTER:
            errors.append(("games/" + d, "folder is neither a roster game nor in NOT_ROSTER"))
    for d in NOT_ROSTER:
        if not (games_dir / d).is_dir():
            errors.append(("games/" + d, "NOT_ROSTER entry matches no folder: remove it"))

    report = []
    for slug in listed:
        if slug not in expected:
            continue
        page = games_dir / slug / "index.html"
        if not page.is_file():
            errors.append((slug, "games/%s/index.html missing" % slug))
            continue
        html = page.read_text(encoding="utf-8")
        found = findings(html, expected[slug], slug)
        if slug in MIGRATED:
            errors += [(slug, d) for _, d in found]
        else:
            ages = [l for l in static_text(html) if AGE_WORDING.search(l)]
            report.append((slug, expected[slug], found, ages))

    for slug, why in errors:
        print("FAIL  %s: %s" % (slug, why))

    print("Palette: light for all %d roster games (palette unit %s)."
          % (len(expected), "FAILED" if any(s == "palette unit" for s, _ in errors) else "ok"))
    print("NOT_YET (reported, never fails): %d games." % len(report))
    for slug, pal, found, ages in report:
        rules = {}
        for r, _ in found:
            rules[r] = rules.get(r, 0) + 1
        summary = ", ".join("%s %d" % kv for kv in sorted(rules.items())) or "clean"
        print("  %-28s %-5s  %s%s" % (slug, pal, summary, "  | age wording %d" % len(ages) if ages else ""))
        if args.verbose:
            for _, d in found:
                print("      - %s" % d)
    with_ages = [(s, a) for s, _, _, a in report if a]
    print("\nAge-specific wording in static page text, for Jon to rule on: %d of %d NOT_YET games."
          % (len(with_ages), len(report)))
    if args.verbose:
        for slug, ages in with_ages:
            for line in ages:
                print("  %-28s %s" % (slug, line[:110]))

    if errors:
        print("\n%d problem(s)." % len(errors))
        return 1
    print("\nOK  MIGRATED: %s; every rule holds." % ", ".join(MIGRATED))
    return 0


if __name__ == "__main__":
    sys.exit(main())
