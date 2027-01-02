#!/usr/bin/env python3
# ci-shards: d by dx? Why? (the 60-item bank held to the contract's SHA-256 and counts; every question differentiated in sympy from its own terms; every decoy recomputed from its error key, allowed for its stage (ERR_STAGES) and no two options equal in value; every TeX string, prompt and board line of working re-rendered from its terms, every TeX string read back to its value and every working line equal in sympy to the function or its derivative; every item's two curves finite, inside its window and within 4 times each other's height; the start screen's three pairs each a function and its derivative, none a question in the game; one LINES line per error key; every stage played to the end with the table and in Pro; a right answer and a wrong one each draw the gradient function and wait for Next; the drawn curves read back from the page to f and f' within 1 px, never a decoy; the start screen's two pens at the same x, paused in a hidden tab, still with reduced motion; every item's asking, right and wrong screens above the fold at 375x667, 390x844, 1280x720, 1366x768, 1920x1080 and 2560x1440, normal and Aa, and at 320x568 normal, with the table and in Pro; from 1280 px two columns, the graph's box at least 1.6 times its old area and the table under it; the table's body never able to scroll; every sum in descending powers and no label naming the table's letter; the working's lines at least half an em apart; the start screen at four sizes; fault-injection self-test) | | 4
# ci-deps: games/d-by-dx-why/ tools/d-by-dx-why/ schools/assets/plot.js
r"""Independent verification for d by dx? Why? (games/d-by-dx-why/), contracts D-BY-DX-BUILD (26 Nov 2026),
D-BY-DX-GRAPH and D-BY-DX-POLISH (27 Nov 2026) and D-BY-DX-INTEGRATE (8 Dec 2026: stages 6 to 9, integration, each
question with its unscored check step). SR-30: checked from its first PR.

WHAT THIS DOES NOT TRUST
-------------------------------------------------------------------------------
The page holds a fixed bank of 108 items (60 to differentiate, 48 to integrate) and the start screen's three pairs, the output of tools/d-by-dx-why/bank.py
embedded one a line. This script never runs or imports that generator: it reads ERR_STAGES and START_SHOW from its
source as data (ast: literals, and the two helper calls T(...) and F(...) worked out here), reads the bank from the
page, and works everything out again:

  Bank     the item lines hash to the contract's SHA-256; 108 items, 12 in each of nine stages, ids and prompts unique,
           20 items in each of the three wordings in stages 1 to 5 and 16 in each of the three in stages 6 to 9. Each question is rebuilt in sympy from its "q" terms and
           differentiated by sympy; the answer's terms must be that derivative. Every decoy is recomputed from its err
           key and the question's terms (the expression that named error gives, written here, with sympy doing the
           calculus where the error is one). No two of an item's four options are equal in value (sympy). Every TeX
           string (the question, the answer, each decoy, with Stage 2's options written back in the question's form as
           fractions and roots) is rendered again from its terms by this script's own formatter and must equal the
           bank's; so must the prompt, from the item's wording, letter and dependent letter (itself worked out here).
           Every TeX string is also READ BACK by this script's own small TeX reader into sympy and must equal the
           value of its terms, so what the student sees means what the terms say. Every decoy's err key is one
           ERR_STAGES allows for the item's stage. "rows" is the table row or rows the item's stage and kind need.
           A function's argument is always in brackets (Jon, 27 Nov 2026): this script's formatter writes \sin(4x),
           \cos(3t), \ln(2t) and a fraction over \ln(2t), and its reader refuses one without them. Every Stage 5 sum
           (the question, the answer, each decoy) is in descending powers.
  Working  every board line (label, left side, right side) is rebuilt from the item's own numbers and must equal the
           bank's; a label names the question's own number ("4 out front"), never the table's letter, and a Stage 5
           line is in descending powers. Then each line's right side is read back into sympy and must EQUAL its side: the question's
           function where the left side is f(..) or the dependent letter, its derivative where it is f'(..) or the
           stacked d../d.., and the same on every line that carries on from one. The last line is the answer.
  Graph    for every item, on its own window: both curves finite and inside its y-range at 401 samples, and neither
           curve more than 4 times the other's height (the contract's READABLE).
  Start    the page's START_SHOW is the generator's three pairs; each is a function and its derivative (sympy); none is
           a bank question in any letter (sympy); each is readable on its window as above; its two TeX strings are
           re-rendered and read back.
  Lines    LINES in the page has exactly the keys of ERR_STAGES; every key the bank uses has a line and no line is unused.
  KaTeX    in Chromium, every TeX string in the bank (prompts, options, working sides), the start screen's and the
           table's renders in KaTeX without an error.
  Play     in Chromium at 375 x 667 and 1280 x 720, each stage played to the end with the table and in Pro (ten runs a
           size): eight different items of that stage, four options each, every button's dataset.val the bank's TeX and
           its label KaTeX. With the question the graph holds the function alone; its panel is open from 1024 px and a
           closed "Graph" button on anything narrower. A right answer shows "Right:" and the answer, draws the
           gradient function, and waits on Next. A wrong answer marks the chosen option wrong and the answer right,
           shows exactly the LINES line for the chosen option's err key, the working line by line (label, left side,
           "=" and the right side), the item's table rows under "From the table:" and Next, with no "The answer is"
           line; the graph then holds the function and the gradient function and nothing else, and its button reads
           "See the gradient function"; opened by the student on a narrow screen, it is closed again by Next. The
           score is the right answers; one game_completed and one leaderboard submission on the run's board; no event
           but game_started, question_answered (with the item's id) and game_completed. The table as before: the
           contract's six rows, open at 1280 x 720, closed at 375 x 667, lit rows after a wrong answer, gone in Pro.
  Waits    at 375 x 667 on a fast clock (the page's setTimeout at 1/100 of its length): a right answer does not move
           on in 30 s, then Enter advances; the next, Space; a wrong answer waits the same.
  Graph    (in Chromium, "graph 1280x720" and "graph 375x667") for every item: with the question one curve, labelled
           as the prompt names it (f(t), or y, s or A), and the axes lettered with the item's own letters; once
           answered (a wrong option, each item a different one of its three) two curves, the second labelled f'(t) or
           the stacked d../d... Each curve's path is read from the page and every point of it mapped back through the
           path's own data attributes: it must lie within 1 px of the function (or of its derivative) worked out here
           from the item's terms, span the whole window and be sampled at least once for every 2 px. So the curve
           drawn after an answer is the derivative itself: not a decoy, not a tangent. The gradient function is seen
           to draw in (not there at once, finished within 3 s) on the first item of each stage. The two curves differ
           in width, and each colour is 3:1 or better on the panel behind it.
  Pens     the start screen at 1280 x 720: the two pens are read about every 140 ms while the first pair draws. At
           every reading they are at the same x, each on its own curve within 1 px; the equations are not yet written.
           When they finish (4 s by the page's own figure, never sooner) the pens go and y = ... and the stacked
           dy/dx = ... are written under the graph; 3 s later, never sooner, the next pair starts. A hidden tab stops the drawing where it is, and it carries on
           when the tab shows again. The third pair is followed by the first. With prefers-reduced-motion ("still
           1280x720"): the first pair finished and still, its labels and equations there, no pens, no second pair; and
           a gradient function is drawn at once.
  Fit      at 375 x 667, 390 x 844, 1280 x 720, 1366 x 768, 1920 x 1080 and 2560 x 1440 (the last two with the
           large-screen zoom the page gives itself: a rectangle is then in the screen's px, and the fold is the window
           less the zoomed footer), normal and Aa (the Aa button pressed, its fonts loaded),
           with the table and in Pro, for every item: the asking screen (the prompt on screen, the last option ending
           above the fold: the viewport less the 40 px footer, in page coordinates); the right-answer screen ("Right:",
           the marked answer and Next above the fold); and, for each of its three wrong options, the line, the
           working, the table rows and Next above the fold, the prompt and the two marked options on screen above it,
           the line shown that option's, the "=" signs of the working in one column, each label above its line below
           1024 px and beside it from 1024 px. The page never scrolls sideways. From 1024 px the graph is on screen
           above the fold beside the question; narrower, opening the graph's fold-out does not move Next. The options'
           maths is at least 1.35 times the body's size. The same at 320 x 568 in normal mode (canon §7.6.1's smallest
           phone; Aa there is canon's recorded exception), except that the table rows, which the page moves below Next
           on a screen 600 px tall or less (canon §7.6.1's fixed rule), need only be on the page.
           D-BY-DX-POLISH adds, at every size: the table's body cannot scroll inside its box (its overflow is visible
           both ways and its content no larger than it; on a narrow screen the fold-out is opened to measure it); no
           option is wider than its button and no line of working runs past the feedback's box; and after each wrong
           option, consecutive lines of the working are at least 0.5 em apart, from the bottom of one line's KaTeX
           box to the top of the next (each line's box read from KaTeX's own struts; the em is the working's). From
           1280 px: the question's card on the left and the graph beside it; the graph's box filling its panel and
           at least 1.6 times the 324 x 230 px it had at 1280 x 720 (area in the page's own px, so the zoom is not
           counted); with the table, the table under the graph in the same column; in Pro, no table.
  Start   "start <W>x<H> <normal|Aa>" at 320 x 568, 375 x 667, 1280 x 720 and 1920 x 1080: the picture is on the page,
           between 40% and the whole of its column wide; no start control (the Pro switch, the nine stage buttons) that
           ends above the fold without the picture ends below it with the picture; at the two wide sizes every one of
           them ends above the fold; no sideways scroll.

  Integration (stages 6 to 9)
           each question is integrated by sympy; the answer must be that integral plus C, end in "+C", and
           differentiate back to the question. Every decoy is recomputed here from its err key (c_missing is the right
           integral without its + C, and the only decoy without one); no decoy with + C is a true integral (its
           derivative is not the question). The check step's three options are the question, the question with + C
           kept, and the stage's one slip in differentiating the answer (the power left as it was; in Stage 8 the
           power's number not brought down), each recomputed, rendered and read back; only one is right. The TeX
           reader knows C and the integral sign (an unevaluated sympy Integral). Every working line is rebuilt, read
           back and differentiated to the question, with + C on the last line and only there. In the browser: the
           Integrals table in the derivative table's place; the answer drawn with C = 0 over the question and
           labelled so; after the answer, the check card (open after a right answer, a closed button after a wrong
           one) with Next absent until its right option is picked, a wrong pick showing its own LINES line and
           leaving the card open; the score and the events never changed by the check; and every one of those
           screens measured against the fold at every size.
  The veil (contract D-BY-DX-CHECK-FIX, 8 Dec 2026): a real check. Once an integration item is answered, right or
           wrong, the graph holds the integral (C = 0) alone. In every play run, for every integration item, while
           the check card is open (at once after a right answer; once "Check the answer" is pressed after a wrong
           one) and again after a wrong check pick: the question (#ask) is not shown; no KaTeX on screen outside the
           check's own three options reads the question's TeX (its integrand, the prompt's maths and the working's
           integral); the plot holds exactly the integral, its paths and labels too, and its aria text is
           VEIL_ARIA; the working's fold is shut, a real mouse click on its summary does not open it, and it cannot
           take the keyboard's focus. After the right pick: the question shown, the plot the integral then the
           question's curve, the fold opened by a click, Next there. "graph <W>x<H>" reads the question's curve
           back after the check, and "fit" measures the question and Next above the fold once the check is done.

Work units: "bank" (no browser), "katex 1280x720", "play <W>x<H>" (2), "waits 375x667", "graph <W>x<H>" (2),
"pens 1280x720", "still 1280x720", "fit <W>x<H> <normal|Aa> <table|pro>" (26), "start <W>x<H> <normal|Aa>" (8) and
"plant: <what>" (one per planted fault).

    python scripts/verify-d-by-dx-why.py              # every unit, then the self-test
    python scripts/verify-d-by-dx-why.py --selftest   # the planted faults only
"""
import argparse
import ast
import contextlib
import hashlib
import json
import math
import os
import re
import sys
import time
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'd-by-dx-why'
GAME = os.path.join(ROOT, 'games', SLUG, 'index.html')
GENERATOR = os.path.join(ROOT, 'tools', SLUG, 'bank.py')
SHA256 = '3c698f52c3b7ee74db0d5d29a4b123870bfa64a15becd7006c36c6f76305eb54'   # contract D-BY-DX-INTEGRATE
STAGE_NAMES = ['Power terms', 'Rewrite first', 'Sin and cos', 'e and ln', 'Sums of terms',
               'Power terms, backwards', 'Rewrite first, backwards', 'e to a power, backwards', 'Sums of terms, backwards']
LAST = len(STAGE_NAMES)
FIRST_INT = 6        # stages 6 to 9 integrate (contract D-BY-DX-INTEGRATE, 8 Dec 2026)
MODES = ['stage-%d' % n for n in range(1, LAST + 1)] + ['pro-stage-%d' % n for n in range(1, LAST + 1)]
PER = 8
PER_STAGE = 12
FOOTER = 40
SIZES = [(375, 667), (390, 844), (1280, 720), (1366, 768), (1920, 1080), (2560, 1440)]   # the last two under the large-screen zoom
SIZES = bc.replay_sizes(SIZES, GAME)    # CHECK-DIET: the layouts this page itself has
SMALL = (320, 568)   # canon §7.6.1's smallest phone: normal mode only (Aa at 320 x 568 is the recorded exception)
PLAY_SIZES = [(375, 667), (1280, 720)]
START_SIZES = [(320, 568), (375, 667), (1280, 720), (1920, 1080)]
WIDE = 1024          # the page's own breakpoint: the graph and the table beside the question from here
EVENTS = {'game_started', 'question_answered', 'game_completed'}
VARS = {'x', 'r', 't', 'z'}
FORMS = {'wrt', 'leib', 'fn'}       # stages 1-5: 20 items in each
IFORMS = {'int', 'wrt', 'leib'}     # stages 6-9: 16 items in each
READABLE = 4         # the contract: neither curve more than 4 times the other's height over the item's window
SAMPLES = 400
DRAW_S, HOLD_S = 4.0, 3.0   # the start screen: about 4 s drawing a pair, about 3 s left to settle
# The table, as the contract gives it: [key, y, dy/dx], in this order, and the two headings.
TABLE_HEAD = [r"\(y\) or \(f(x)\)", r"\(\dfrac{dy}{dx}\) or \(f'(x)\)"]
TABLE = [['x', r'\(x\)', r'\(1\)'], ['axn', r'\(ax^{n}\)', r'\(anx^{n-1}\)'], ['sin', r'\(\sin(ax)\)', r'\(a\cos(ax)\)'],
         ['cos', r'\(\cos(ax)\)', r'\(-a\sin(ax)\)'], ['exp', r'\(e^{ax}\)', r'\(ae^{ax}\)'], ['ln', r'\(\ln(ax)\)', r'\(\frac{1}{x}\)']]
# The Integrals table (stages 6-9), as the contract gives it: [key, f(x), its integral], and the two headings.
ITABLE_HEAD = [r"\(f(x)\)", r"\(\displaystyle\int f(x)\,dx\)"]
ITABLE = [['int_axn', r'\(ax^{n}\)', r'\(\dfrac{ax^{n+1}}{n+1}+C\;\;(n\neq -1)\)'], ['int_exp', r'\(e^{ax}\)', r'\(\dfrac{1}{a}e^{ax}+C\)'],
          ['int_k', r'\(k\)', r'\(kx+C\)']]
CHECK_HEAD = 'Check: differentiate the answer.'
CHECK_DONE = "That's the question: it checks."
VEIL_ARIA = 'The graph of the integral, taking C as 0.'   # the graph's aria text while the check is open
C_LABEL = r'\;\scriptstyle(C = 0)'   # the small label by the integral's curve: it is drawn with C = 0
# D-BY-DX-POLISH. The graph's box at 1280 x 720 before it, three columns: 324 x 230 px, measured on main 9e05404.
# From 1280 px the box is at least GRAPH_GROWTH times that area, in the page's own px (the screen's, less the zoom).
GRAPH_BEFORE = 324 * 230
GRAPH_GROWTH = 1.6
TWO_COL = 1280       # from here: the question on the left, the graph filling the right column, the table under it
CLEAR_EM = 0.5       # consecutive lines of working: at least this far apart, KaTeX box to KaTeX box, in the working's em


# ---------------------------------------------------------------- the page's bank and lines, read from its source
def block_lines(html, name):
    """The raw lines of a one-a-line array in the page (BANK, START_SHOW), each as the generator wrote it (the joining
    comma removed)."""
    m = re.search(r'\n  var %s = \[\n(.*?)\n  \];' % name, html, re.S)
    if not m:
        raise ValueError('no %s block in the page' % name)
    lines = m.group(1).split('\n')
    return [ln[:-1] if ln.endswith(',') else ln for ln in lines]


def bank_lines(html):
    return block_lines(html, 'BANK')


def lines_of(html):
    """The page's LINES object: {err key: line}."""
    m = re.search(r'\n  var LINES = \{\n(.*?)\n  \};', html, re.S)
    if not m:
        raise ValueError('no LINES object in the page')
    out = {}
    for ln in m.group(1).split('\n'):
        k = re.match(r'^\s+([a-z0-9_]+): (".*"),?$', ln)
        if not k:
            raise ValueError('a LINES line this script cannot read: %r' % ln[:60])
        if k.group(1) in out:
            raise ValueError('LINES has %s twice' % k.group(1))
        out[k.group(1)] = json.loads(k.group(2))
    return out


def fs(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else '%d/%d' % (x.numerator, x.denominator)


def generator_data(name):
    """A top-level value from the generator's source, as data. The file is never run: its syntax tree is read, and only
    literals, a leading minus and the two helper calls are worked out, here: T(kind, a, b, ...) is a term (the kind, then
    each number as "p" or "p/q") and F(p, q) is a fraction."""
    def ev(n):
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.List):
            return [ev(e) for e in n.elts]
        if isinstance(n, ast.Set):
            return {ev(e) for e in n.elts}
        if isinstance(n, ast.Dict):
            return {ev(k): ev(v) for k, v in zip(n.keys, n.values)}
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -ev(n.operand)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
            args = [ev(a) for a in n.args]
            if n.func.id == 'T':
                return [args[0]] + [fs(a) for a in args[1:]]
            if n.func.id == 'F':
                return Fraction(*args)
        raise ValueError('%s in the generator holds something this script does not read as data (line %d)' % (name, n.lineno))
    tree = ast.parse(open(GENERATOR, encoding='utf-8').read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ev(node.value)
    raise ValueError('no %s in %s' % (name, GENERATOR))


def err_stages():
    return generator_data('ERR_STAGES')


# ---------------------------------------------------------------- this script's own TeX, from an item's terms
def ftex(x, big=False):
    """A whole number as its digits; a fraction with the sign in front, stacked large (\\dfrac) on the line and small
    (\\frac) in a power or an angle."""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ('-' if x < 0 else '') + ('\\dfrac{%d}{%d}' if big else '\\frac{%d}{%d}') % (abs(x.numerator), x.denominator)


def root(v, p):
    """v to a positive fractional power m/k, as a root: the k-th root of v^m."""
    inner = v if p.numerator == 1 else '%s^{%d}' % (v, p.numerator)
    return '\\sqrt{%s}' % inner if p.denominator == 2 else '\\sqrt[%d]{%s}' % (p.denominator, inner)


def body(t, v, back=False):
    """One term without its sign: (the sign is negative, the TeX of its size). back: a power term written back in the
    question's form (Stage 2's options): a negative power as a fraction over a positive power, a fractional one as a root."""
    kind, a = t[0], [Fraction(s) for s in t[1:]]
    c, size = a[0], abs(a[0])
    front = '' if size == 1 else ftex(size, big=True)   # a coefficient of 1 is not written in front of a letter or function
    inside = (lambda m: v if m == 1 else ftex(m) + v)    # 3x, or x when the multiple is 1
    if kind == 'const' or (kind == 'pow' and a[1] == 0):
        s = ftex(size, big=True)
    elif kind == 'pow' and back:
        n = abs(a[1])
        power = root(v, n) if n.denominator > 1 else (v if n == 1 else '%s^{%d}' % (v, n.numerator))
        if a[1] > 0:
            s = front + power
        else:
            s = '\\dfrac{%d}{%s%s}' % (size.numerator, '' if size.denominator == 1 else str(size.denominator), power)
    elif kind == 'pow':
        s = front + (v if a[1] == 1 else '%s^{%s}' % (v, ftex(a[1])))
    elif kind == 'sin':                                  # a function's argument is always in brackets (Jon, 27 Nov 2026)
        s = front + '\\sin(%s)' % inside(a[1])
    elif kind == 'cos':
        s = front + '\\cos(%s)' % inside(a[1])
    elif kind == 'exp':
        s = front + 'e^{%s}' % inside(a[1])
    elif kind == 'ln':
        s = front + '\\ln(%s)' % inside(a[1])
    elif kind == 'xexp':
        s = front + v + 'e^{%s-1}' % inside(a[1])
    elif kind == 'over':
        s = '\\dfrac{%s}{%s}' % (ftex(size), inside(a[1]))
    elif kind == 'overpow':
        s = '\\dfrac{%s}{%s%s}' % (ftex(size), ftex(a[1]), v if a[2] == 1 else '%s^{%s}' % (v, ftex(a[2])))
    elif kind == 'recipln':
        s = '\\dfrac{%s}{\\ln(%s)}' % (ftex(size), inside(a[1]))
    else:
        raise ValueError('a term kind this script does not know: %r' % kind)
    return c < 0, s


def has_c(terms):
    return any(t[0] == 'C' for t in terms)


def no_c(terms):
    return [t for t in terms if t[0] != 'C']


def render(terms, v, back=False):
    out = ''
    for i, t in enumerate(terms):
        if t[0] == 'C':                                  # the constant of integration: "+C", wherever it stands
            out += '+C'
            continue
        neg, s = body(t, v, back)
        out += ('-' if neg else ('+' if i else '')) + s
    return out


def written(q):
    """The question as it is written. Stages 1 and 3-5: its terms as they stand. Stage 2: a negative whole power as a
    stacked fraction over the letter's power, a fractional power as a root."""
    v, terms = q['var'], q['q']
    if q['stage'] >= FIRST_INT:
        return render(terms, v, q['stage'] == 7)         # Stage 7: a fraction or a root, as Stage 2's options are written back
    if q['stage'] != 2:
        return render(terms, v)
    c, p = Fraction(terms[0][1]), Fraction(terms[0][2])
    if p.denominator == 1:
        n = -p.numerator
        return ('-' if c < 0 else '') + '\\dfrac{%d}{%s}' % (abs(c).numerator, v if n == 1 else '%s^%d' % (v, n))
    rt = '\\sqrt{%s^{%d}}' % (v, p.numerator) if p.denominator == 2 else '\\sqrt[%d]{%s^{%d}}' % (p.denominator, v, p.numerator)
    return ('' if c == 1 else ftex(c)) + rt


def dep_of(q, place):
    """The dependent letter (Jon, 27 Nov 2026: not always x and y): f in the f(..) wording; otherwise A for r, s for the
    t items in an even place in their stage, y for the rest."""
    if q['form'] == 'fn':
        return 'f'
    v = q['var']
    return 'A' if v == 'r' else ('s' if v == 't' and place % 2 == 0 else 'y')


def f_name(q):
    return 'f(%s)' % q['var'] if q['form'] == 'fn' else q['dep']


def d_name(q):
    return "f'(%s)" % q['var'] if q['form'] == 'fn' else '\\dfrac{d%s}{d%s}' % (q['dep'], q['var'])


def integrand(q, qtex):
    """The question inside an integral sign: a sum in brackets."""
    return '\\left(%s\\right)' % qtex if len(q['q']) > 1 else qtex


def integral_of(q, qtex):
    return '\\int %s\\,d%s' % (integrand(q, qtex), q['var'])


def prompt_of(q, qtex):
    v, y = q['var'], q['dep']
    if q['stage'] >= FIRST_INT:
        if q['form'] == 'int':
            return 'Find \\(\\displaystyle%s\\)' % integral_of(q, qtex)
        if q['form'] == 'wrt':
            return 'Integrate \\(%s\\) with respect to \\(%s\\)' % (qtex, v)
        return '\\(\\dfrac{d%s}{d%s} = %s\\). Find \\(%s\\)' % (y, v, qtex, y)
    if q['form'] == 'wrt':
        return 'Differentiate \\(%s = %s\\) with respect to \\(%s\\)' % (y, qtex, v)
    if q['form'] == 'leib':
        return '\\(%s = %s\\). Find \\(\\dfrac{d%s}{d%s}\\)' % (y, qtex, y, v)
    return "If \\(f(%s) = %s\\), find \\(f'(%s)\\)" % (v, qtex, v)


def power_down(c, n, v):
    """c v^n with the power brought down and one taken off it, before any tidying."""
    p = '%s^{%s-1}' % (v, ftex(n))
    if c == 1:
        return ftex(n, big=True) + p
    second = ftex(n, big=True)
    return '%s \\times %s\\,%s' % (ftex(c, big=True), '(%s)' % second if n < 0 else second, p)


def power_lines(c, n, v):
    return [('power down, take one off', 'd', power_down(c, n, v)),
            ('tidy up', '', render([['pow', fs(c * n), fs(n - 1)]], v))]


def working_of(q, ans_tex):
    """The item's board lines, rebuilt from its own terms: [(label, side, right side)], side 'f' the function, 'd' its
    derivative, '' a line that carries on."""
    v, st, terms = q['var'], q['stage'], q['q']
    nums = [Fraction(s) for s in terms[0][1:]]
    if st == 1:
        c, n = nums
        w = [('the letter goes, the number stays', 'd', ftex(c))] if n == 1 else power_lines(c, n, v)
    elif st == 2:
        c, p = nums
        first = 'rewrite as a power' if p.denominator == 1 else 'root to a power: its number on the bottom'
        w = [(first, 'f', render(terms, v))] + power_lines(c, p, v) + [('write it back', '', ans_tex)]
    elif st == 3:
        c, a = nums
        angle = v if a == 1 else ftex(a) + v
        # The label names the question's own number, never the table's letter (Jon, 27 Nov 2026): "4 out front".
        if terms[0][0] == 'sin':
            w = [('%s out front, and in the angle' % ftex(a), 'd', '%s\\cos(%s)' % (ftex(a), angle) if c == 1 else '%s \\times %s\\cos(%s)' % (ftex(c), ftex(a), angle))]
        else:
            w = [('%s out front; cos gives a minus' % ftex(a), 'd', '-%s\\sin(%s)' % (ftex(a), angle) if c == 1 else '%s \\times (%s)\\sin(%s)' % (ftex(c), ftex(-a), angle))]
        if c != 1:
            w.append(('tidy up', '', ans_tex))
    elif st == 4:
        c, a = nums
        if terms[0][0] == 'exp':
            e = 'e^{%s}' % (v if a == 1 else ftex(a) + v)
            w = [('%s comes down; the power stays' % ftex(a), 'd', ftex(a) + e if c == 1 else '%s \\times %s%s' % (ftex(c), ftex(a), e))]
        else:
            w = [('ln: the %s cancels' % ftex(a), 'd', '\\dfrac{1}{%s}' % v if c == 1 else '%s \\times \\dfrac{1}{%s}' % (ftex(c), v))]
        if c != 1:
            w.append(('tidy up', '', ans_tex))
    else:
        # A sum, in descending powers: c v^n, then p v, then the number (if there is one).
        c, n = Fraction(terms[0][1]), Fraction(terms[0][2])
        p = Fraction(terms[1][1])
        const = len(terms) == 3
        w = [('each term on its own' + ('; a number alone goes to 0' if const else ''), 'd',
              '%s + %s' % (power_down(c, n, v), ftex(p)) + (' + 0' if const else '')),
             ('tidy up', '', ans_tex)]
    return w


def power_up(c, n, v, lead=True):
    """c v^n integrated, before any tidying: one added to the power, the whole over the new power."""
    m = n + 1
    top = ('' if abs(c) == 1 else ftex(abs(c))) + '%s^{%s}' % (v, ftex(m))
    return ('-' if c < 0 else ('' if lead else '+')) + '\\dfrac{%s}{%s}' % (top, ftex(m))


def int_working_of(q, kind, ans_tex):
    """An integration item's board lines, rebuilt from its own terms: [(label, right side)]. The first line's left side
    is the integral, or the dependent letter in the dy/dx wording; the rest carry on. No line repeats the one before."""
    v, terms = q['var'], q['q']
    body_terms = no_c(q['answer']['terms'])
    tidy = ('tidy up', render(body_terms, v))
    add_one = 'add one to the power, divide by the new power'
    if kind == 'ipower':
        c, n = [Fraction(s) for s in terms[0][1:]]
        w = [(add_one, power_up(c, n, v)), tidy]
    elif kind in ('ifraction', 'iroot'):
        c, n = [Fraction(s) for s in terms[0][1:]]
        first = 'rewrite as a power' if kind == 'ifraction' else 'root to a power: its number on the bottom'
        w = [(first, '\\int %s\\,d%s' % (render(terms, v), v)), (add_one, power_up(c, n, v)), tidy,
             ('write it back', render(body_terms, v, True))]
    elif kind == 'iexp':
        c, a = [Fraction(s) for s in terms[0][1:]]
        why = 'divide by the %s; the power stays' % fs(a) if a.denominator == 1 else 'dividing by %s is multiplying by %s; the power stays' % (fs(a), fs(1 / a))
        e = 'e^{%s}' % (v if a == 1 else ftex(a) + v)
        w = [(why, ('-' if c < 0 else '') + '\\dfrac{%s}{%s}%s' % (ftex(abs(c)), ftex(a), e)), tidy]
    else:
        c, n = [Fraction(s) for s in terms[0][1:]]
        p = Fraction(terms[1][1])
        const = len(terms) == 3
        first = power_up(c, n, v) + power_up(p, Fraction(1), v, lead=False)
        if const:
            first += render([['const', '0'], ['pow', terms[2][1], '1']], v)[1:]   # "+5x" or "-3x": a term that is not first
        w = [('each term on its own' + ('; a number on its own gets the letter' if const else ''), first), tidy]
    w.append(('+ C: any number differentiates to 0', ans_tex))
    return [x for i, x in enumerate(w) if i == 0 or x[1] != w[i - 1][1]]


# A label that names the table's letter where the question's number belongs (the four labels of D-BY-DX-GRAPH).
LETTER_LABEL = re.compile(r'^a out front|^a comes down|^ln: the a cancels')


def powers(terms):
    """The power of the letter in each term of a sum of powers and numbers, in the order written (a number is power 0);
    None if a term is neither."""
    out = []
    for t in no_c(terms):                                # + C is not a power: it comes last, after them all
        if t[0] == 'pow':
            out.append(Fraction(t[2]))
        elif t[0] == 'const':
            out.append(Fraction(0))
        else:
            return None
    return out


def descending(terms):
    """A sum's terms are written in descending powers: no term has a higher power than the one before it."""
    p = powers(terms)
    return p is not None and all(a >= b for a, b in zip(p, p[1:]))


def lhs_of(q, side):
    return f_name(q) if side == 'f' else (d_name(q) if side == 'd' else '')


# ---------------------------------------------------------------- the calculus, in sympy
def expr(terms, v):
    """An item's terms as one sympy expression in the positive symbol v. The constant of integration is the symbol C:
    constant() takes it out again (C as 0)."""
    import sympy as sp
    total = sp.Integer(0)
    for t in terms:
        if t[0] == 'C':
            total += sp.Symbol('C')
            continue
        kind, a = t[0], [sp.Rational(s) for s in t[1:]]
        c = a[0]
        if kind == 'const':
            total += c
        elif kind == 'pow':
            total += c * v ** a[1]
        elif kind == 'sin':
            total += c * sp.sin(a[1] * v)
        elif kind == 'cos':
            total += c * sp.cos(a[1] * v)
        elif kind == 'exp':
            total += c * sp.exp(a[1] * v)
        elif kind == 'ln':
            total += c * sp.log(a[1] * v)
        elif kind == 'over':
            total += c / (a[1] * v)
        elif kind == 'overpow':
            total += c / (a[1] * v ** a[2])
        elif kind == 'recipln':
            total += c / sp.log(a[1] * v)
        elif kind == 'xexp':
            total += c * v * sp.exp(a[1] * v - 1)
        else:
            raise ValueError('a term kind this script does not know: %r' % kind)
    return total


def same(a, b):
    import sympy as sp
    return sp.simplify(a - b) == 0


def c_zero(e):
    """An expression with the constant of integration taken as 0."""
    import sympy as sp
    return sp.sympify(e).subs(sp.Symbol('C'), 0)


def fvalue(terms, x):
    """An item's terms at the number x, in floating point (for the curves); a ValueError or an overflow is not finite."""
    try:
        s = 0.0
        for t in terms:
            if t[0] == 'C':                              # the constant of integration is drawn as 0
                continue
            k, a = t[0], [float(Fraction(y)) for y in t[1:]]
            c = a[0]
            if k == 'const':
                s += c
            elif k == 'pow':
                s += c * x ** a[1]
            elif k == 'sin':
                s += c * math.sin(a[1] * x)
            elif k == 'cos':
                s += c * math.cos(a[1] * x)
            elif k == 'exp':
                s += c * math.exp(a[1] * x)
            elif k == 'ln':
                s += c * math.log(a[1] * x)
            elif k == 'over':
                s += c / (a[1] * x)
            elif k == 'overpow':
                s += c / (a[1] * x ** a[2])
            elif k == 'recipln':
                s += c / math.log(a[1] * x)
            elif k == 'xexp':
                s += c * x * math.exp(a[1] * x - 1)
            else:
                return float('nan')
        return s if isinstance(s, float) else float('nan')
    except (ValueError, ZeroDivisionError, OverflowError):
        return float('nan')


class TexReader:
    """This script's own reader of the bank's TeX, into sympy: enough of TeX for a line of this game and no more.
    Numbers, the item's letter, e, + and -, juxtaposition and \\times, ^ with a group or one character, brackets,
    \\frac and \\dfrac, \\sqrt with or without an index, and \\sin, \\cos, \\ln of a bracketed argument.
    For integration: C is the constant of integration (the symbol C), and \\int ... d<letter> is read as sympy's
    unevaluated Integral of what stands between, in the item's letter; \\left and \\right size a bracket and
    \\displaystyle a sign, and mean nothing more."""
    TOKEN = re.compile(r'\\[a-zA-Z]+|\\,|\d+|[a-zA-Z]|[{}()\[\]^+\-]|\s+|.')
    SILENT = ('\\,', '\\left', '\\right', '\\displaystyle')

    def __init__(self, tex, v):
        import sympy as sp
        self.sp, self.v, self.tex = sp, v, tex
        self.toks = [t for t in self.TOKEN.findall(tex) if not t.isspace() and t not in self.SILENT]
        self.i = 0
        self.inside = 0      # how many integral signs deep: there, a d ends the integrand

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def take(self, want=None):
        t = self.peek()
        if t is None or (want is not None and t != want):
            raise ValueError('TeX this script cannot read: %r (at %r, wanted %r)' % (self.tex, t, want))
        self.i += 1
        return t

    def value(self):
        e = self.sum()
        if self.peek() is not None:
            raise ValueError('TeX this script cannot read: %r (at %r)' % (self.tex, self.peek()))
        return e

    def sum(self):
        sign = 1
        if self.peek() in ('+', '-'):
            sign = -1 if self.take() == '-' else 1
        total = sign * self.product()
        while self.peek() in ('+', '-'):
            op = self.take()
            total = total + self.product() if op == '+' else total - self.product()
        return total

    def product(self):
        val, n = self.sp.Integer(1), 0
        while True:
            t = self.peek()
            if t is None or t in ('+', '-', '}', ')', ']') or (t == 'd' and self.inside):
                break
            if t == '\\times':
                self.take()
                continue
            val, n = val * self.power(), n + 1
        if not n:
            raise ValueError('TeX this script cannot read: %r (nothing where a term should be)' % self.tex)
        return val

    def power(self):
        base = self.atom()
        if self.peek() == '^':
            self.take()
            base = base ** self.group()
        return base

    def group(self):
        if self.peek() == '{':
            self.take()
            e = self.sum()
            self.take('}')
            return e
        return self.atom()

    def atom(self):
        sp, t = self.sp, self.take()
        if t.isdigit():
            return sp.Integer(int(t))
        if t == self.v.name:
            return self.v
        if t == 'e':
            return sp.E
        if t == 'C':
            return sp.Symbol('C')
        if t == '\\int':
            self.inside += 1
            inner = self.sum()
            self.inside -= 1
            self.take('d')
            self.take(self.v.name)
            return sp.Integral(inner, self.v)
        if t in ('\\frac', '\\dfrac'):
            top = self.group()
            return top / self.group()
        if t == '\\sqrt':
            k = sp.Integer(2)
            if self.peek() == '[':
                self.take()
                k = self.sum()
                self.take(']')
            return self.group() ** (1 / k)
        if t == '(':
            e = self.sum()
            self.take(')')
            return e
        if t in ('\\sin', '\\cos', '\\ln'):
            # The argument is always in brackets (Jon, 27 Nov 2026): "\sin 4x" is TeX this reader refuses.
            self.take('(')
            arg = self.sum()
            self.take(')')
            return {'\\sin': sp.sin, '\\cos': sp.cos, '\\ln': sp.log}[t](arg)
        raise ValueError('TeX this script cannot read: %r (at %r)' % (self.tex, t))


def read_tex(tex, v):
    return TexReader(tex, v).value()


def shape(q):
    """What kind of question the item's terms make, for its stage; None if they are not one of the stage's kinds."""
    t, st = q['q'], q['stage']
    kinds = [x[0] for x in t]
    n = [[Fraction(s) for s in x[1:]] for x in t]
    if st == 1 and kinds == ['pow'] and n[0][1].denominator == 1 and n[0][1] >= 1:
        return 'linear' if n[0][1] == 1 else 'power'
    if st == 2 and kinds == ['pow'] and n[0][1].denominator == 1 and n[0][1] <= -1:
        return 'fraction'
    if st == 2 and kinds == ['pow'] and n[0][1].denominator in (2, 3) and n[0][1] > 0 and n[0][0] >= 1 and n[0][0].denominator == 1:
        return 'root'
    if st == 3 and kinds in (['sin'], ['cos']) and n[0][1] > 1:
        return kinds[0]
    if st == 4 and kinds in (['exp'], ['ln']) and n[0][1] > 1:
        return kinds[0]
    if st == 5 and kinds in (['pow', 'pow'], ['pow', 'pow', 'const']) and n[1][1] == 1 and n[0][1].denominator == 1 and n[0][1] >= 2:
        return 'sum'                                         # in descending powers: the power term, the linear term, the number
    # Stages 6 to 9, integration. No power is -1 (its integral is a log, which the table does not have).
    if st == 6 and kinds == ['pow'] and n[0][1].denominator == 1 and n[0][1] >= 1:
        return 'ipower'
    if st == 7 and kinds == ['pow'] and n[0][1].denominator == 1 and n[0][1] <= -2:
        return 'ifraction'
    if st == 7 and kinds == ['pow'] and n[0][1].denominator in (2, 3) and n[0][1] > 0:
        return 'iroot'
    if st == 8 and kinds == ['exp'] and n[0][1] != 0:
        return 'iexp'
    if st == 9 and kinds in (['pow', 'pow'], ['pow', 'pow', 'const']) and n[1][1] == 1 and n[0][1].denominator == 1 and n[0][1] >= 2:
        return 'isum'
    return None


def rows_of(q, kind):
    if kind == 'isum':
        return ['int_axn', 'int_k'] if len(q['q']) == 3 else ['int_axn']
    return {'linear': ['x'], 'power': ['axn'], 'fraction': ['axn'], 'root': ['axn'], 'sin': ['sin'], 'cos': ['cos'],
            'exp': ['exp'], 'ln': ['ln'], 'sum': ['x', 'axn'], 'ipower': ['int_axn'], 'ifraction': ['int_axn'],
            'iroot': ['int_axn'], 'iexp': ['int_exp']}[kind]


def slip(q, kind, err, v):
    """The expression the named error gives on this question, worked out here from the question's own terms; None if
    that error has no meaning for this kind of question."""
    import sympy as sp
    t = q['q']
    R = sp.Rational
    c = R(t[0][1])
    k = R(t[0][2]) if len(t[0]) > 2 else None
    if kind == 'power':
        return {'power_kept': c * k * v ** k,                    # multiplied by the power, the power left as it was
                'coeff_lost': k * v ** (k - 1),                  # the number in front dropped
                'new_power_used': c * (k - 1) * v ** (k - 1),    # multiplied by the new power
                }.get(err)
    if kind == 'linear':
        return {'kept_variable': c * v, 'coeff_lost': sp.Integer(1), 'treated_as_constant': sp.Integer(0)}.get(err)
    if kind == 'fraction':
        return {'sign_lost': c * abs(k) * v ** (k - 1),          # the power brought down without its minus
                'power_wrong_way': c * k * v ** (k + 1),         # one added to the power
                'bottom_differentiated': c / sp.diff(v ** (-k), v),   # the bottom differentiated where it stands
                }.get(err)
    if kind == 'root':
        return {'root_upside_down': c * (1 / k) * v ** (1 / k - 1),   # the root's number on top of the power
                'power_kept': c * k * v ** k,
                'power_wrong_way': c * k * v ** (k + 1)}.get(err)
    if kind in ('sin', 'cos'):
        g, s = (sp.cos, 1) if kind == 'sin' else (sp.sin, -1)
        return {'a_forgotten': s * c * g(k * v),                 # the angle's number not brought out
                'sign_slip': -sp.diff(expr(t, v), v),            # the derivative with the wrong sign
                'a_dropped_from_angle': s * c * k * g(v),        # brought out, and lost from the angle
                }.get(err)
    if kind == 'exp':
        return {'a_forgotten': c * sp.exp(k * v),
                'integrated_instead': sp.integrate(expr(t, v), v),
                'power_rule_used': c * k * v * sp.exp(k * v - 1)}.get(err)
    if kind == 'ln':
        return {'a_kept': c * k / v, 'a_divided': c / (k * v), 'ln_flipped': c / sp.log(k * v)}.get(err)
    if kind == 'sum':
        b, n, p = c, k, R(t[1][1])                               # b v^n + p v (+ a number)
        right = b * n * v ** (n - 1) + p
        got = {'kept_variable': b * n * v ** (n - 1) + p * v,
               'power_kept': b * n * v ** n + p,
               'coeff_lost': n * v ** (n - 1) + p}
        if len(t) == 3:
            got['constant_kept'] = right + R(t[2][1])
        return got.get(err)
    return None


def int_slip(q, kind, err, v):
    """The integral the named error gives on this integration question, from the question's own terms, without its
    + C (the caller adds it, or for c_missing does not); None if the error has no meaning for this kind."""
    import sympy as sp
    t = q['q']
    R = sp.Rational
    func = expr(t, v)
    right = sp.integrate(func, v)
    if err == 'c_missing':
        return right                                             # the right integral, the + C left off
    if err == 'differentiated_instead' and kind in ('ipower', 'iexp', 'isum'):
        return sp.diff(func, v)
    c, k = R(t[0][1]), R(t[0][2])
    if kind in ('ipower', 'isum') and err == 'divided_by_old_power':
        # one added to each power, and the old power on the bottom; a number on its own gets its letter, as it should
        return sum((R(x[1]) / R(x[2]) * v ** (R(x[2]) + 1) if x[0] == 'pow' else R(x[1]) * v) for x in t)
    if kind == 'isum' and err == 'constant_lost' and len(t) == 3:
        return sp.integrate(expr(t[:2], v), v)                   # the number on its own left out
    if kind == 'ifraction':
        return {'int_sign_lost': c / abs(k + 1) * v ** (k + 1),  # the new power's minus lost from the bottom
                'power_taken_off': c / (k - 1) * v ** (k - 1),   # one taken off the power, as in differentiating
                }.get(err)
    if kind == 'iroot':
        return {'root_upside_down': sp.integrate(c * v ** (1 / k), v),   # the root's number on top of the power
                'power_taken_off': c / (k - 1) * v ** (k - 1)}.get(err)
    if kind == 'iexp' and err == 'a_not_divided':
        return func                                              # the power's number not divided by
    return None


def check_slip(q, kind, key, v):
    """The check step: what the named error gives when the answer is differentiated."""
    import sympy as sp
    ans = no_c(q['answer']['terms'])
    if key == 'c_kept':
        return expr(q['q'], v) + sp.Symbol('C')                  # the + C carried through the differentiation
    if key == 'power_kept' and kind != 'iexp':
        return sum(sp.Rational(x[1]) * sp.Rational(x[2]) * v ** sp.Rational(x[2]) for x in ans)   # the power left as it was
    if key == 'a_forgotten' and kind == 'iexp':
        return expr(ans, v)                                      # the power's number not brought down
    return None


def check_int_item(q, kind, v, out, used, allowed):
    """One integration item (stages 6 to 9), from its own terms."""
    import sympy as sp
    iid, st, var = q['id'], q['stage'], q['var']
    back = st == 7
    if q['back'] is not back:
        out.append('%s: "back" is %r; only Stage 7\'s options are written back in the question\'s form' % (iid, q['back']))
    qtex = written(q)
    func = expr(q['q'], v)
    if q['qtex'] != qtex:
        out.append('%s: question tex %r, rendered from its terms %r' % (iid, q['qtex'], qtex))
    if not same(read_tex(q['qtex'], v), func):
        out.append('%s: question tex %r does not read back to its terms' % (iid, q['qtex']))
    if q['prompt'] != prompt_of(q, qtex):
        out.append('%s: prompt %r, rebuilt %r' % (iid, q['prompt'], prompt_of(q, qtex)))
    m = re.search(r'\\\((?:\\displaystyle)?(\\int.*?)\\\)', q['prompt'])
    if m and not same(read_tex(m.group(1), v).doit(), sp.integrate(func, v)):
        out.append('%s: the integral in the prompt, %r, is not the integral of its terms' % (iid, m.group(1)))
    ans = q['answer']
    integral = sp.integrate(func, v)
    C = sp.Symbol('C')
    if not has_c(ans['terms']) or ans['terms'][-1] != ['C'] or not ans['tex'].endswith('+C'):
        out.append('%s: answer %r does not end in + C' % (iid, ans['tex']))
    elif not same(expr(ans['terms'], v), integral + C):
        out.append('%s: answer %r is not the integral, which sympy gives as %s + C' % (iid, ans['tex'], sp.simplify(integral)))
    if not same(sp.diff(expr(ans['terms'], v), v), func):
        out.append('%s: answer %r does not differentiate back to the question' % (iid, ans['tex']))
    ans_tex = render(ans['terms'], var, back)
    if ans['tex'] != ans_tex:
        out.append('%s: answer tex %r, rendered from its terms %r' % (iid, ans['tex'], ans_tex))
    if len(q['decoys']) != 3:
        out.append('%s: %d decoys, not 3' % (iid, len(q['decoys'])))
    lacking = [d['err'] for d in q['decoys'] if not has_c(d['terms'])]
    if lacking != ['c_missing']:
        out.append('%s: the decoys without + C are %s; there is one, c_missing' % (iid, lacking))
    for d in q['decoys']:
        used.add(d['err'])
        if d['err'] not in allowed:
            out.append('%s: %s is not a key of ERR_STAGES' % (iid, d['err']))
        elif st not in allowed[d['err']]:
            out.append('%s: %s is not allowed in stage %d' % (iid, d['err'], st))
        if d['tex'] != render(d['terms'], var, back):
            out.append('%s: decoy %s tex %r, rendered from its terms %r' % (iid, d['err'], d['tex'], render(d['terms'], var, back)))
        if has_c(d['terms']) and d['terms'][-1] != ['C']:
            out.append('%s: decoy %s has its + C before the end' % (iid, d['err']))
        # A decoy with + C must be wrong whatever C is: its derivative is not the question.
        if has_c(d['terms']) and same(sp.diff(expr(d['terms'], v), v), func):
            out.append('%s: decoy %s, %r, is a true integral of the question' % (iid, d['err'], d['tex']))
        want = int_slip(q, kind, d['err'], v)
        if want is None:
            out.append('%s: this script has no %s error for a %s question' % (iid, d['err'], kind))
        elif not same(expr(d['terms'], v), want + (0 if d['err'] == 'c_missing' else C)):
            out.append('%s: decoy %s is %r, recomputed %s%s' % (iid, d['err'], d['tex'], sp.simplify(want), '' if d['err'] == 'c_missing' else ' + C'))
    if len({d['err'] for d in q['decoys']}) != len(q['decoys']):
        out.append('%s: an error key is used twice' % iid)
    opts = [ans] + q['decoys']
    for o in opts:
        if not same(read_tex(o['tex'], v), expr(o['terms'], v)):
            out.append('%s: option tex %r does not read back to its terms' % (iid, o['tex']))
    for i in range(len(opts)):
        for j in range(i + 1, len(opts)):
            if opts[i]['tex'] == opts[j]['tex'] or same(expr(opts[i]['terms'], v), expr(opts[j]['terms'], v)):
                out.append('%s: options %r and %r are equal in value' % (iid, opts[i]['tex'], opts[j]['tex']))
    if q['rows'] != rows_of(q, kind):
        out.append('%s: rows %s, a %s question needs %s' % (iid, q['rows'], kind, rows_of(q, kind)))
    # The check step: the question, the question with + C kept, and one named slip in differentiating the answer.
    ck = q.get('check') or []
    third = 'a_forgotten' if kind == 'iexp' else 'power_kept'
    if [o.get('key') for o in ck] != ['right', 'c_kept', third]:
        out.append('%s: check options %s, not right, c_kept and %s' % (iid, [o.get('key') for o in ck], third))
    else:
        if ck[0]['tex'] != q['qtex'] or ck[0]['terms'] != q['q']:
            out.append('%s: the check\'s right option %r is not the question %r' % (iid, ck[0]['tex'], q['qtex']))
        if not same(sp.diff(expr(ans['terms'], v), v), expr(ck[0]['terms'], v)):
            out.append('%s: the check\'s right option %r is not the answer differentiated' % (iid, ck[0]['tex']))
        if ck[1]['terms'] != q['q'] + [['C']]:
            out.append('%s: the check\'s c_kept option is not the question with + C' % iid)
        for o in ck:
            if o['key'] != 'right':
                used.add(o['key'])
                if st not in allowed.get(o['key'], ()):
                    out.append('%s: check option %s is not allowed in stage %d' % (iid, o['key'], st))
                want = check_slip(q, kind, o['key'], v)
                if want is None or not same(expr(o['terms'], v), want):
                    out.append('%s: check option %s is %r, recomputed %s' % (iid, o['key'], o['tex'], want if want is None else sp.simplify(want)))
                if same(expr(o['terms'], v), func):
                    out.append('%s: check option %s, %r, is equal to the question: two right options' % (iid, o['key'], o['tex']))
            if o['tex'] != render(o['terms'], var, back):
                out.append('%s: check option %s tex %r, rendered from its terms %r' % (iid, o['key'], o['tex'], render(o['terms'], var, back)))
            if not same(read_tex(o['tex'], v), expr(o['terms'], v)):
                out.append('%s: check option tex %r does not read back to its terms' % (iid, o['tex']))
        if len({o['tex'] for o in ck}) != 3:
            out.append('%s: two check options are written alike' % iid)
    # The working: rebuilt line for line; every right side read back and differentiated to the question.
    first = q['dep'] if q['form'] == 'leib' else integral_of(q, qtex)
    work = [{'why': w, 'lhs': first if n == 0 else '', 'rhs': rhs} for n, (w, rhs) in enumerate(int_working_of(q, kind, ans_tex))]
    if q['working'] != work:
        out.append('%s: working %r, rebuilt %r' % (iid, q['working'], work))
    for n, w in enumerate(q['working'], 1):
        if n == 1 and q['form'] != 'leib' and not same(read_tex(w['lhs'], v).doit(), integral):
            out.append('%s: working line 1 has %r on the left, which is not the integral of the question' % (iid, w['lhs']))
        got = read_tex(w['rhs'], v)
        if not same(sp.diff(got.doit(), v), func):
            out.append('%s: working line %d (... = %s) is not an integral of the question' % (iid, n, w['rhs']))
        if has_c(read_c(got)) != (n == len(q['working'])):
            out.append('%s: working line %d (... = %s): + C belongs on the last line, and only there' % (iid, n, w['rhs']))
    if not q['working'] or q['working'][-1]['rhs'] != ans['tex']:
        out.append('%s: the working does not end on the answer %r' % (iid, ans['tex']))
    check_curves(iid, q['q'], ans['terms'], q['graph'], out, ('the question', 'the integral (C = 0)'))


def read_c(e):
    """[['C']] if the expression has the constant of integration in it, [] if not (for has_c)."""
    import sympy as sp
    return [['C']] if sp.Symbol('C') in sp.sympify(e).free_symbols else []


def check_curves(tag, f_terms, d_terms, graph, out, names=('the function', 'the gradient function')):
    """A pair of curves on a window: finite and inside the y-range at every sample, and neither more than READABLE times
    the other's height."""
    try:
        (lo, hi), (ylo, yhi) = graph['x'], graph['y']
    except Exception:  # noqa: BLE001
        out.append('%s: its graph window %r is not {"x": [lo, hi], "y": [lo, hi]}' % (tag, graph))
        return
    if not (lo < hi and ylo < yhi) or graph.get('ticks') not in ('num', 'pi'):
        out.append('%s: its graph window %r is not a window with ticks "num" or "pi"' % (tag, graph))
        return
    top = {}
    for name, terms in zip(names, (f_terms, d_terms)):
        ys = [fvalue(terms, lo + (hi - lo) * i / SAMPLES) for i in range(SAMPLES + 1)]
        bad = [i for i, y in enumerate(ys) if not math.isfinite(y)]
        if bad:
            out.append('%s: %s is not finite at %g, inside its window' % (tag, name, lo + (hi - lo) * bad[0] / SAMPLES))
            return
        if min(ys) < ylo - 1e-9 or max(ys) > yhi + 1e-9:
            out.append('%s: %s runs from %g to %g, outside its y-range %g to %g' % (tag, name, min(ys), max(ys), ylo, yhi))
        top[name] = max(abs(y) for y in ys)
    a, b = top[names[0]], top[names[1]]
    if not a or not b or max(a / b, b / a) > READABLE + 1e-9:
        out.append('%s: one curve is more than %d times the other\'s height (%g and %g) over its window' % (tag, READABLE, a, b))


# ---------------------------------------------------------------- the bank
def check_bank(html, out, info):
    import sympy as sp
    raw = bank_lines(html)
    digest = hashlib.sha256(''.join(ln + '\n' for ln in raw).encode('utf-8')).hexdigest()
    if digest != SHA256:
        out.append('bank: the item lines hash to %s, the contract says %s' % (digest, SHA256))
    items = [json.loads(ln) for ln in raw]
    if len(items) != LAST * PER_STAGE:
        out.append('bank: %d items, not %d' % (len(items), LAST * PER_STAGE))
    count = Counter(q.get('stage') for q in items)
    if count != {n: PER_STAGE for n in range(1, LAST + 1)}:
        out.append('bank: items a stage %s, not 12 in each of stages 1 to %d' % (dict(count), LAST))
    forms = Counter(q.get('form') for q in items if isinstance(q.get('stage'), int) and q['stage'] < FIRST_INT)
    if set(forms) != FORMS or set(forms.values()) != {20}:
        out.append('bank: wordings in stages 1 to 5 %s, not 20 items in each of wrt, leib and fn' % dict(forms))
    iforms = Counter(q.get('form') for q in items if isinstance(q.get('stage'), int) and q['stage'] >= FIRST_INT)
    if set(iforms) != IFORMS or set(iforms.values()) != {16}:
        out.append('bank: wordings in stages 6 to 9 %s, not 16 items in each of int, wrt and leib' % dict(iforms))
    for what in ('id', 'prompt'):
        for val, n in Counter(q.get(what) for q in items).items():
            if n > 1:
                out.append('bank: %s %r appears %d times' % (what, val, n))
    seq = Counter()
    allowed = err_stages()
    lines = lines_of(html)
    used = set()
    for q in items:
        iid = q.get('id')
        try:
            st = q['stage']
            seq[st] += 1
            if iid != 's%d-%02d' % (st, seq[st]):
                out.append('%s: id should be s%d-%02d (its stage, then its place in it)' % (iid, st, seq[st]))
            integ = st >= FIRST_INT
            if q['var'] not in VARS or q['form'] not in (IFORMS if integ else FORMS):
                out.append('%s: letter %r or wording %r is not one the game uses' % (iid, q.get('var'), q.get('form')))
                continue
            if q['dep'] != dep_of(q, seq[st]):
                out.append('%s: dependent letter %r, should be %r' % (iid, q.get('dep'), dep_of(q, seq[st])))
            if integ != ('check' in q):
                out.append('%s: a check step belongs to every integration item, and to no other' % iid)
            if st in (5, 9):
                # Every sum in descending powers (Jon, 27 Nov 2026): the question, the answer and each decoy.
                for what, terms in [('question', q['q']), ('answer', q['answer']['terms'])] + [('decoy ' + d['err'], d['terms']) for d in q['decoys']]:
                    if not descending(terms):
                        out.append('%s: the %s\'s terms %s are not in descending powers' % (iid, what, terms))
            kind = shape(q)
            if kind is None:
                out.append('%s: its terms %s are not a stage %d question' % (iid, q['q'], st))
                continue
            if integ:
                check_int_item(q, kind, sp.Symbol(q['var'], positive=True), out, used, allowed)
                continue
            if has_c(q['answer']['terms']) or any(has_c(d['terms']) for d in q['decoys']):
                out.append('%s: + C in a differentiation item' % iid)
            back = st == 2
            if q['back'] is not back:
                out.append('%s: "back" is %r; only Stage 2\'s options are written back in the question\'s form' % (iid, q['back']))
            v = sp.Symbol(q['var'], positive=True)
            qtex = written(q)
            func = expr(q['q'], v)
            if q['qtex'] != qtex:
                out.append('%s: question tex %r, rendered from its terms %r' % (iid, q['qtex'], qtex))
            if not same(read_tex(q['qtex'], v), func):
                out.append('%s: question tex %r does not read back to its terms' % (iid, q['qtex']))
            if q['prompt'] != prompt_of(q, qtex):
                out.append('%s: prompt %r, rebuilt %r' % (iid, q['prompt'], prompt_of(q, qtex)))
            deriv = sp.diff(func, v)
            ans = q['answer']
            if not same(expr(ans['terms'], v), deriv):
                out.append('%s: answer %r is not the derivative, which sympy gives as %s' % (iid, ans['tex'], sp.simplify(deriv)))
            ans_tex = render(ans['terms'], q['var'], back)
            if ans['tex'] != ans_tex:
                out.append('%s: answer tex %r, rendered from its terms %r' % (iid, ans['tex'], ans_tex))
            if len(q['decoys']) != 3:
                out.append('%s: %d decoys, not 3' % (iid, len(q['decoys'])))
            for d in q['decoys']:
                used.add(d['err'])
                if d['err'] not in allowed:
                    out.append('%s: %s is not a key of ERR_STAGES' % (iid, d['err']))
                elif st not in allowed[d['err']]:
                    out.append('%s: %s is not allowed in stage %d' % (iid, d['err'], st))
                if d['tex'] != render(d['terms'], q['var'], back):
                    out.append('%s: decoy %s tex %r, rendered from its terms %r' % (iid, d['err'], d['tex'], render(d['terms'], q['var'], back)))
                want = slip(q, kind, d['err'], v)
                if want is None:
                    out.append('%s: this script has no %s error for a %s question' % (iid, d['err'], kind))
                elif not same(expr(d['terms'], v), want):
                    out.append('%s: decoy %s is %r, recomputed %s' % (iid, d['err'], d['tex'], sp.simplify(want)))
            opts = [ans] + q['decoys']
            if len({d['err'] for d in q['decoys']}) != len(q['decoys']):
                out.append('%s: an error key is used twice' % iid)
            for o in opts:
                if not same(read_tex(o['tex'], v), expr(o['terms'], v)):
                    out.append('%s: option tex %r does not read back to its terms' % (iid, o['tex']))
            for i in range(len(opts)):
                for j in range(i + 1, len(opts)):
                    if opts[i]['tex'] == opts[j]['tex'] or same(expr(opts[i]['terms'], v), expr(opts[j]['terms'], v)):
                        out.append('%s: options %r and %r are equal in value' % (iid, opts[i]['tex'], opts[j]['tex']))
            if q['rows'] != rows_of(q, kind):
                out.append('%s: rows %s, a %s question needs %s' % (iid, q['rows'], kind, rows_of(q, kind)))
            # The working: rebuilt line for line, then every right side read back and held equal to its side.
            work = [{'why': w, 'lhs': lhs_of(q, side), 'rhs': rhs} for w, side, rhs in working_of(q, ans_tex)]
            if q['working'] != work:
                out.append('%s: working %r, rebuilt %r' % (iid, q['working'], work))
            for n, w in enumerate(q['working'], 1):
                if LETTER_LABEL.search(w['why']):
                    out.append('%s: the label of working line %d, %r, names the table\'s letter, not the question\'s number' % (iid, n, w['why']))
            side = None
            for n, w in enumerate(q['working'], 1):
                if w['lhs']:
                    side = 'f' if w['lhs'] == f_name(q) else ('d' if w['lhs'] == d_name(q) else None)
                    if side is None:
                        out.append('%s: working line %d has %r on the left, which is neither %r nor %r' % (iid, n, w['lhs'], f_name(q), d_name(q)))
                        break
                elif side is None:
                    out.append('%s: working line %d carries on from nothing (no left side yet)' % (iid, n))
                    break
                if not same(read_tex(w['rhs'], v), func if side == 'f' else deriv):
                    out.append('%s: working line %d (%s = %s) is not equal to the %s' % (
                        iid, n, w['lhs'] or '...', w['rhs'], 'function' if side == 'f' else 'derivative'))
            if q['working'] and (side != 'd' or q['working'][-1]['rhs'] != ans['tex']):
                out.append('%s: the working does not end on the answer %r' % (iid, ans['tex']))
            check_curves(iid, q['q'], ans['terms'], q['graph'], out)
        except Exception as e:  # noqa: BLE001
            out.append('%s: an item this script cannot read: %s' % (iid, str(e).splitlines()[0][:160]))
    for k in sorted(set(allowed) - set(lines)):
        out.append('lines: no LINES line for %s' % k)
    for k in sorted(set(lines) - set(allowed)):
        out.append('lines: LINES has %s, which ERR_STAGES does not' % k)
    for k in sorted(set(lines) - used):
        out.append('lines: the LINES line for %s is never used by the bank' % k)
    for k, val in lines.items():
        if not val.strip():
            out.append('lines: the LINES line for %s is empty' % k)
    for n, name in enumerate(STAGE_NAMES, 1):
        if not re.search(r'data-stage="%d"><span class="n">%d</span><span><span class="t">%s</span>' % (n, n, re.escape(name)), html):
            out.append('start: stage %d is not named %r' % (n, name))
    check_start_show(html, items, out, info)
    info['bank'] = len(items)
    return items


def start_show(html):
    return [json.loads(ln) for ln in block_lines(html, 'START_SHOW')]


def check_start_show(html, items, out, info):
    """The start screen's pairs: the generator's, each a function and its derivative, none a question in the game."""
    import sympy as sp
    x = sp.Symbol('x', positive=True)
    want = generator_data('START_SHOW')
    pairs = start_show(html)
    if len(pairs) != 3 or len(want) != 3:
        out.append('start screen: %d pairs in the page and %d in the generator, not 3' % (len(pairs), len(want)))
    for n, (p, w) in enumerate(zip(pairs, want), 1):
        tag = 'start screen: pair %d' % n
        try:
            if p['q'] != w['q'] or p['d'] != w['d'] or [float(a) for a in p['graph']['x']] != [float(a) for a in w['x']]:
                out.append('%s is not the generator\'s (%s, %s on %s)' % (tag, w['q'], w['d'], w['x']))
            f, d = expr(p['q'], x), expr(p['d'], x)
            if not same(sp.diff(f, x), d):
                out.append('%s: %r is not the derivative of %r' % (tag, p['dtex'], p['qtex']))
            for q in items:
                near = all(abs(fvalue(p['q'], t) - fvalue(q['q'], t)) < 1e-6 for t in (0.37, 1.7))
                if near and same(f, expr(q['q'], x)):   # the bank's question in the letter x: equal in any letter
                    out.append('%s is a question in the game (%s)' % (tag, q['id']))
            for key, terms in (('qtex', p['q']), ('dtex', p['d'])):
                if p[key] != render(terms, 'x'):
                    out.append('%s: %s %r, rendered from its terms %r' % (tag, key, p[key], render(terms, 'x')))
                if not same(read_tex(p[key], x), expr(terms, x)):
                    out.append('%s: %s %r does not read back to its terms' % (tag, key, p[key]))
            check_curves(tag, p['q'], p['d'], p['graph'], out)
        except Exception as e:  # noqa: BLE001
            out.append('%s: a pair this script cannot read: %s' % (tag, str(e).splitlines()[0][:160]))
    info['show'] = len(pairs)


# ---------------------------------------------------------------- the page
# The page's setTimeout at 1/100 of its length, set before any of its scripts: 30 s of the page's time in 0.3 s.
FAST_CLOCK_INIT = """(() => { const st = window.setTimeout;
  window.setTimeout = function (f, ms) { const a = [].slice.call(arguments, 2); return st.apply(window, [f, (ms || 0) / 100].concat(a)); }; })();"""


def open_page(pw, base, html, size, aa=False, fast=False, still=False):
    br = pw.chromium.launch()
    touch = size[0] <= 600
    ctx = br.new_context(viewport={'width': size[0], 'height': size[1]}, has_touch=touch, is_mobile=touch,
                         reduced_motion='reduce' if still else 'no-preference')
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    ctx.add_init_script(FAST_CLOCK_INIT if fast else bc.NO_NEXT_FLOOR_INIT)   # the fast clock keeps the real floors
    bc.offline(ctx, base)
    page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
    ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
        status=200, content_type='text/html; charset=utf-8', body=html))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=30000)
    page.wait_for_function('!!window.DDX && !!DDX.ui', timeout=15000)
    page.evaluate("""async () => { window.__ev = []; window.__sub = [];
        window.mfg = (n, p) => { window.__ev.push([n, p]); };
        window.MaffsLeaderboard = window.MaffsLeaderboard || {};
        MaffsLeaderboard.submitScore = (g, l, s, n) => { window.__sub.push([g, l, s, n]); return Promise.resolve(); };
        if (document.fonts && document.fonts.ready) await document.fonts.ready; }""")
    if aa:
        page.evaluate("document.getElementById('a11yToggle').click()")
        page.evaluate("async () => { if (document.fonts && document.fonts.ready) await document.fonts.ready; }")
    return br, page, errors


# Every TeX string the page can show, rendered by the page's own KaTeX with errors thrown.
KATEX_JS = r"""() => {
  const bad = [], seen = new Set();
  const one = (where, tex) => { if (seen.has(tex)) return; seen.add(tex);
    try { katex.renderToString(tex, { throwOnError: true }); } catch (e) { bad.push(where + ': ' + tex + ' (' + String(e.message).slice(0, 80) + ')'); } };
  const mixed = (where, s) => { const re = /\\\(([\s\S]*?)\\\)/g; let m; while ((m = re.exec(s))) one(where, m[1]); };
  if (typeof katex === 'undefined') return { n: 0, bad: ['KaTeX is not loaded'] };
  for (const q of DDX.bank()) {
    mixed(q.id + ' prompt', q.prompt); one(q.id + ' question', q.qtex); one(q.id + ' answer', q.answer.tex);
    q.decoys.forEach(d => one(q.id + ' decoy ' + d.err, d.tex));
    q.working.forEach(w => { if (w.lhs) one(q.id + ' working', w.lhs); one(q.id + ' working', '{}= ' + w.rhs); });
    if (q.check) { q.check.forEach(o => one(q.id + ' check ' + o.key, o.tex));
      one(q.id + ' check question', '\\dfrac{d}{d' + q.var + '}\\left(' + q.answer.tex + '\\right) ='); }
  }
  DDX.startShow().forEach((p, i) => { one('start pair ' + (i + 1), 'y = ' + p.qtex); one('start pair ' + (i + 1), '\\dfrac{dy}{dx} = ' + p.dtex); });
  DDX.TABLE_HEAD.forEach(h => mixed('table heading', h));
  DDX.TABLE.forEach(r => { mixed('table row ' + r[0], r[1]); mixed('table row ' + r[0], r[2]); });
  DDX.ITABLE_HEAD.forEach(h => mixed('integrals heading', h));
  DDX.ITABLE.forEach(r => { mixed('integrals row ' + r[0], r[1]); mixed('integrals row ' + r[0], r[2]); });
  return { n: seen.size, bad };
}"""

# What is on screen: the options, the feedback after an answer, the table and the graph.
SCREEN_JS = r"""() => {
  const opts = [...document.querySelectorAll('#opts .opt')].map(b => ({ val: b.dataset.val, cls: b.className, off: b.disabled,
    katex: b.querySelectorAll('.katex').length, shown: b.getBoundingClientRect().height > 0 }));
  const fb = document.querySelector('#feedback .fb');
  const err = fb && fb.querySelector('.fb-err'), head = fb && fb.querySelector('.fb-head');
  const rows = fb && fb.querySelector('.fb-rows');
  const t = document.getElementById('dtable');
  const cell = (el) => { const a = el && el.querySelector('annotation'); return a ? a.textContent : null; };
  const g = DDX.ui.graph(), next = document.querySelector('#feedback .maffs-next');
  const ck = document.getElementById('ck'), wk = document.getElementById('wk'), msg = document.getElementById('ckMsg');
  const up = (el) => !!el && el.getBoundingClientRect().height > 0;
  const check = ck ? { at: ck.dataset.check, go: up(document.getElementById('ckGo')), body: up(document.getElementById('ckBody')),
    head: ck.querySelector('.ck-h') ? ck.querySelector('.ck-h').textContent : null, q: cell(ck.querySelector('.ck-q')),
    opts: [...ck.querySelectorAll('.ck-opt')].map(b => ({ val: b.dataset.val, cls: b.className, off: b.disabled, katex: b.querySelectorAll('.katex').length })),
    msg: msg ? msg.textContent : null, key: msg ? msg.dataset.key || null : null } : null;
  return { check, working: wk ? { open: wk.open } : null, state: DDX.ui.state(), mode: DDX.ui.mode(), q: DDX.ui.question(), score: DDX.ui.score(), opts,
           why: fb ? fb.dataset.why : null, err: fb ? fb.dataset.err || null : null, errText: err ? err.textContent : null,
           head: head ? head.textContent : null, headTex: head ? cell(head) : null,
           fbText: fb ? fb.textContent : '', oldAnswer: fb ? fb.querySelectorAll('.fb-ans').length : 0,
           worked: fb ? [...fb.querySelectorAll('.worked .w-line')].map(l => ({ why: l.querySelector('.w-why') ? l.querySelector('.w-why').textContent : null,
             lhs: cell(l.querySelector('.w-lhs')), rhs: cell(l.querySelector('.w-rhs')) })) : [],
           rowsHead: rows && rows.querySelector('.fb-rows-h') ? rows.querySelector('.fb-rows-h').textContent : null,
           rows: rows ? [...rows.querySelectorAll('.fb-row[data-row]')].map(r => r.dataset.row) : null,
           rowsTex: rows ? [...rows.querySelectorAll('.fb-row')].map(r => [...r.querySelectorAll('.c')].map(cell)) : null,
           next: !!next, nextOff: next ? next.disabled : null,
           katexErrors: document.querySelectorAll('.katex-error').length,
           tables: document.querySelectorAll('#game table.dt').length,
           graph: { there: g.there, open: g.open, label: g.label, curves: g.plot ? g.plot.curves.map(c => c.id) : null,
                    paths: [...document.querySelectorAll('#dgraph path.maffs-plot-curve')].map(p => p.dataset.curve) },
           table: t ? { kind: t.dataset.table, open: t.open, shown: t.querySelector('summary').getBoundingClientRect().height > 0,
                        label: [...t.querySelectorAll('summary span')].find(s => s.getBoundingClientRect().height > 0)?.textContent || null,
                        head: [...t.querySelectorAll('thead th')].map(th => [...th.querySelectorAll('annotation')].map(a => a.textContent)),
                        rows: [...t.querySelectorAll('tbody tr')].map(r => [r.dataset.row].concat([...r.querySelectorAll('td')].map(cell))),
                        lit: [...t.querySelectorAll('tbody tr.hl')].map(r => r.dataset.row),
                        cellsShown: t.open ? [...t.querySelectorAll('td')].every(td => td.getBoundingClientRect().height > 0) : null } : null };
}"""
PRESS_JS = r"""(val) => { const b = [...document.querySelectorAll('#opts .opt')].find(x => x.dataset.val === val); if (!b) return false; b.click(); return true; }"""


def tex_in(s):
    """The TeX inside each \\( \\) of a mixed string, in order."""
    return re.findall(r'\\\((.*?)\\\)', s, re.S)


def check_table(tag, s, size, out, lit):
    """A question's table: there, the contract's, open from 1024 px, and only these rows lit; or, in Pro, not there."""
    pro = s['mode'].startswith('pro-')
    t = s['table']
    if pro:
        if t is not None or (s['state'] == 'asking' and s['tables']):
            out.append('%s: the table is in the page during a Pro question' % tag)
        return
    if t is None or not t['shown']:
        out.append('%s: no table on screen (Pro is off)' % tag)
        return
    if t['open'] != (size[0] >= WIDE):
        out.append('%s: the table is %s at %dx%d (open from 1024 px wide, a closed panel on anything narrower)' % ((tag, 'open' if t['open'] else 'closed') + size))
    integ = int(s['mode'][-1]) >= FIRST_INT              # stages 6-9: the Integrals table, in the derivative table's place
    head, rows = (ITABLE_HEAD, ITABLE) if integ else (TABLE_HEAD, TABLE)
    if t['label'] != ('Integrals' if integ else 'Derivative table') or t['kind'] != ('integrals' if integ else 'derivatives'):
        out.append('%s: the table\'s panel is labelled %r (%s)' % (tag, t['label'], t['kind']))
    if t['head'] != [tex_in(h) for h in head] or t['rows'] != [[r[0]] + tex_in(r[1]) + tex_in(r[2]) for r in rows]:
        out.append('%s: the table is not the contract\'s (headings %s, rows %s)' % (tag, t['head'], t['rows']))
    if t['open'] and not t['cellsShown']:
        out.append('%s: the open table has a row that is not showing' % tag)
    if t['lit'] != lit:
        out.append('%s: the table\'s lit rows are %s, should be %s' % (tag, t['lit'], lit))


def check_graph_panel(tag, s, size, out, answered, opened=False):
    """The graph's panel on a question: there (Pro or not), open from 1024 px, the function alone until the answer and
    the function and the gradient function after it; its closed button says which."""
    g = s['graph']
    integ = int(s['mode'][-1]) >= FIRST_INT              # stages 6-9: the integral (C = 0) drawn over the question
    # Integration: once answered the graph starts again with the integral alone (D-BY-DX-CHECK-FIX); the question's
    # curve comes back over it only when the check is answered right (play_check reads that).
    want = (['F'] if integ else ['f', 'd']) if answered else ['f']
    see = 'See the integral' if integ else 'See the gradient function'
    if not g['there']:
        out.append('%s: no graph in the page' % tag)
        return
    if g['open'] != (size[0] >= WIDE or opened):
        out.append('%s: the graph\'s panel is %s at %dx%d (open from 1024 px wide, closed until the student opens it on anything narrower)' % ((tag, 'open' if g['open'] else 'closed') + size))
    if g['label'] != (see if answered else 'Graph'):
        out.append('%s: the graph\'s button reads %r %s' % (tag, g['label'], 'after an answer' if answered else 'while the question stands'))
    if g['curves'] != want or g['paths'] != want:
        out.append('%s: the graph holds %s (the page draws %s), should be %s' % (tag, g['curves'], g['paths'], want))


def play(page, m, lines, size, out):
    st = int(m[-1])
    pro = m.startswith('pro-')
    integ = st >= FIRST_INT
    table = ITABLE if integ else TABLE
    page.evaluate('() => { window.__ev = []; window.__sub = []; }')
    # Through the start screen itself: the Pro switch set as the run needs, then the stage's own button.
    if page.evaluate("document.getElementById('proBtn').getAttribute('aria-pressed') === 'true'") != pro:
        page.evaluate("document.getElementById('proBtn').click()")
    page.evaluate("(n) => document.querySelector('#stageList .stage-btn[data-stage=\"' + n + '\"]').click()", st)
    seen, right = [], 0
    for k in range(PER):
        s = page.evaluate(SCREEN_JS)
        q = s['q']
        tag = '%s question %d (%s) at %dx%d' % ((m, k + 1, q and q['id']) + size)
        if s['state'] != 'asking' or not q:
            out.append('%s: no question on screen (state %s)' % (tag, s['state']))
            return
        if s['mode'] != m:
            out.append('%s: the run is on board %s' % (tag, s['mode']))
        seen.append(q['id'])
        if q['stage'] != st:
            out.append('%s: a stage %d item' % (tag, q['stage']))
        want = sorted([q['answer']['tex']] + [d['tex'] for d in q['decoys']])
        if sorted(o['val'] for o in s['opts']) != want or len(s['opts']) != 4 or any(o['katex'] < 1 for o in s['opts']):
            out.append('%s: options %s, should be the four %s, each button\'s dataset.val the bank\'s tex and its label KaTeX' % (tag, [(o['val'], o['katex']) for o in s['opts']], want))
        if s['katexErrors']:
            out.append('%s: KaTeX shows %d error(s)' % (tag, s['katexErrors']))
        check_table(tag, s, size, out, [])
        check_graph_panel(tag, s, size, out, answered=False)
        opened = False
        if k % 2 == 0:
            page.evaluate(PRESS_JS, q['answer']['tex'])
            a = page.evaluate(SCREEN_JS)
            right += 1
            if a['why'] != 'right' or not (a['head'] or '').startswith('Right: ') or a['headTex'] != q['answer']['tex']:
                out.append('%s: the right answer shows %r (%s), not "Right: " and the answer' % (tag, a['head'], a['why']))
            if integ:
                # The check card opens at once, under "Right:"; Next waits for its right option.
                if a['state'] != 'checking' or not a['check'] or a['check']['at'] != 'open' or not a['check']['body']:
                    out.append('%s: a right answer does not open the check card (state %s, card %s)' % (tag, a['state'], a['check'] and a['check']['at']))
                    return
            elif a['state'] != 'done' or not a['next']:
                out.append('%s: a right answer does not wait on Next (state %s)' % (tag, a['state']))
                return
        else:
            d = q['decoys'][(k // 2) % 3]
            page.evaluate(PRESS_JS, d['tex'])
            a = page.evaluate(SCREEN_JS)
            check_wrong(tag, q, d, a, lines, out, integ)
            check_table(tag, a, size, out, [r[0] for r in table if r[0] in q['rows']])
            if a['score'] != right:
                out.append('%s: a wrong answer changed the score to %d' % (tag, a['score']))
            if size[0] < WIDE and k == 1:
                # The student opens the fold-out to see the gradient function; Next must close it again.
                page.evaluate("document.querySelector('#dgraph summary').click()")
                a = page.evaluate(SCREEN_JS)
                opened = True
        check_graph_panel(tag, a, size, out, answered=True, opened=opened)
        if integ and not play_check(page, tag, q, a, k, right, lines, out):
            return
        page.evaluate('DDX.ui.next()')
        if page.evaluate('DDX.ui.state()') not in ('asking', 'over'):
            out.append('%s: Next did not move on' % tag)
            return
    tag = '%s at %dx%d' % ((m,) + size)
    if page.evaluate('DDX.ui.state()') != 'over':
        out.append('%s: the run did not finish after %d questions' % (tag, PER))
        return
    if len(set(seen)) != PER:
        out.append('%s: the run served %s, not %d different items' % (tag, seen, PER))
    ev = page.evaluate('window.__ev')
    sub = page.evaluate('window.__sub')
    started = [p for n, p in ev if n == 'game_started']
    if len(started) != 1 or started[0].get('mode') != m or started[0].get('level') != 'level3':
        out.append('%s: game_started %s, expected one with mode %s, level level3' % (tag, started, m))
    done = [p for n, p in ev if n == 'game_completed']
    if len(done) != 1 or done[0].get('score') != right or done[0].get('mode') != m or done[0].get('level') != 'level3':
        out.append('%s: game_completed %s, expected one with score %d, mode %s, level level3' % (tag, done, right, m))
    if sub != [[SLUG, m, right, PER]]:
        out.append('%s: the leaderboard got %s, expected one submission on %s with %d of %d' % (tag, sub, m, right, PER))
    qa = [p for n, p in ev if n == 'question_answered']
    if [p.get('question_id') for p in qa] != seen or [p.get('correct') for p in qa] != [k % 2 == 0 for k in range(PER)] or any(p.get('mode') != m for p in qa):
        out.append('%s: question_answered events %s do not match the run' % (tag, [(p.get('question_id'), p.get('correct'), p.get('mode')) for p in qa]))
    extra = sorted({n for n, _ in ev} - EVENTS)
    if extra:
        out.append('%s: events the contract does not allow: %s' % (tag, extra))
    shown = page.evaluate("() => ({ score: document.getElementById('resScore').textContent, of: document.getElementById('resOf').textContent, on: document.getElementById('results').classList.contains('active'), graph: !!document.getElementById('dgraph') })")
    if not shown['on'] or shown['score'] != str(right) or shown['of'] != 'out of %d' % PER:
        out.append('%s: the results screen shows %s, expected %d out of %d' % (tag, shown, right, PER))
    if shown['graph']:
        out.append('%s: the graph is still in the page on the results screen' % tag)
    page.evaluate("document.getElementById('menuBtn').click()")


VEIL_JS = r"""(bad) => {
  const ask = document.getElementById('ask'), wk = document.getElementById('wk');
  const shown = (el) => !!el && el.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && el.getBoundingClientRect().height > 0;
  const leaks = [];
  document.querySelectorAll('.katex').forEach(k => {
    if (k.closest('#ckOpts') || !shown(k)) return;
    const a = k.querySelector('annotation');
    if (a && bad.includes(a.textContent)) leaks.push(a.textContent);
  });
  const g = DDX.ui.graph(), root = document.querySelector('#graphBox [aria-label]');
  let fold = null;
  if (wk) {
    const s = wk.querySelector('summary');
    s.scrollIntoView({ block: 'center' });
    const r = s.getBoundingClientRect();
    s.focus();
    fold = { open: wk.open, inert: wk.inert, focus: document.activeElement === s, at: r.width && r.height ? [r.left + r.width / 2, r.top + r.height / 2] : null };
    s.blur();
  }
  return { ask: shown(ask), leaks, curves: g.plot ? g.plot.curves.map(c => c.id) : null,
           paths: [...document.querySelectorAll('#dgraph path.maffs-plot-curve')].map(p => p.dataset.curve),
           names: [...document.querySelectorAll('#dgraph .maffs-plot-name')].map(n => n.dataset.curve),
           aria: root ? root.getAttribute('aria-label') : null, fold, next: !!document.querySelector('#feedback .maffs-next') };
}"""


def question_tex(q):
    """The question's own TeX, as the screen could show it: its integrand, the prompt's maths that holds it, and the
    working's left side that holds it (the integral). A check option is the integrand by design, so #ckOpts is skipped."""
    return sorted({q['qtex']} | {p for p in tex_in(q['prompt']) if q['qtex'] in p}
                  | {w['lhs'] for w in q['working'] if w['lhs'] and q['qtex'] in w['lhs']})


def fold_click(page, v):
    """A real mouse click on the working's summary (where it stands): does the fold open? Left shut again either way."""
    if not v['fold'] or not v['fold']['at']:
        return None
    page.mouse.click(*v['fold']['at'])
    page.evaluate('() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r())))')
    return page.evaluate("() => { const w = document.getElementById('wk'); const o = w.open; w.open = false; return o; }")


def check_veil(page, tag, q, when, out, veiled=True):
    """The check step's veil (D-BY-DX-CHECK-FIX): while the card is open, neither the question, its curve nor the
    working can be seen or opened; once the check is answered right, all three are back."""
    v = page.evaluate(VEIL_JS, question_tex(q))
    tag = '%s, %s' % (tag, when)
    if veiled:
        if v['ask']:
            out.append('%s: the question is on screen while the check is open' % tag)
        if v['leaks']:
            out.append('%s: the question\'s TeX is on screen while the check is open: %s' % (tag, v['leaks']))
        if v['curves'] != ['F'] or v['paths'] != ['F'] or v['names'] != ['F']:
            out.append('%s: the graph holds %s (paths %s, labels %s) while the check is open; the integral alone' % (tag, v['curves'], v['paths'], v['names']))
        if v['aria'] != VEIL_ARIA:
            out.append('%s: the graph\'s aria text is %r while the check is open, not %r' % (tag, v['aria'], VEIL_ARIA))
        if v['fold']:
            opened = fold_click(page, v)
            if v['fold']['open'] or opened or v['fold']['focus']:
                out.append('%s: the working can be opened while the check is open (open %s, a click opens it %s, it takes the focus %s)' % (
                    tag, v['fold']['open'], opened, v['fold']['focus']))
        return
    if not v['ask']:
        out.append('%s: the question is not back on screen after the check' % tag)
    if v['curves'] != ['F', 'f'] or v['paths'] != ['F', 'f']:
        out.append('%s: after the check the graph holds %s (paths %s), should be the integral then the question\'s curve' % (tag, v['curves'], v['paths']))
    if not v['next']:
        out.append('%s: no Next after the check' % tag)
    if v['fold']:
        opened = fold_click(page, v)
        if not opened or v['fold']['inert']:
            out.append('%s: the working cannot be opened after the check (a click opens it %s, inert %s)' % (tag, opened, v['fold']['inert']))


def play_check(page, tag, q, a, k, score, lines, out):
    """An integration question's check step, after the answer is marked (a is the screen then). The card is the
    contract's: its heading, d/dx of the answer, three options by dataset.val. After a wrong answer it comes closed, a
    button that opens it. Every other question a wrong option is picked first: its own line, the card stays, no Next.
    Then the right one: Next. The score and the events never change. False if the run cannot go on."""
    c = a['check']
    if a['next']:
        out.append('%s: Next is there before the check\'s right option is picked' % tag)
        return False
    if a['state'] != 'checking' or not c:
        out.append('%s: no check card after the answer (state %s)' % (tag, a['state']))
        return False
    events = page.evaluate('window.__ev.length')
    if c['at'] == 'closed':
        if not c['go'] or c['body']:
            out.append('%s: the closed check card is not one button (button %s, body showing %s)' % (tag, c['go'], c['body']))
        if not page.evaluate("(() => { const e = document.getElementById('ask'); return e.checkVisibility() && e.getBoundingClientRect().height > 0; })()"):
            out.append('%s: the question is hidden before the check is opened (a wrong answer keeps it until then)' % tag)
        if not page.evaluate('DDX.ui.openCheck()'):
            out.append('%s: the check card does not open' % tag)
            return False
        a = page.evaluate(SCREEN_JS)
        c = a['check']
        if c['go'] or not c['body'] or a['next'] or (a['working'] or {}).get('open'):
            out.append('%s: the opened check card: button %s, body %s, Next %s, the working %s' % (tag, c['go'], c['body'], a['next'], a['working']))
    check_veil(page, tag, q, 'the check open', out)
    want_q = '\\dfrac{d}{d%s}\\left(%s\\right) =' % (q['var'], q['answer']['tex'])
    if c['head'] != CHECK_HEAD or c['q'] != want_q:
        out.append('%s: the check card reads %r and %r, not %r and %r' % (tag, c['head'], c['q'], CHECK_HEAD, want_q))
    want = sorted(o['tex'] for o in q['check'])
    if sorted(o['val'] for o in c['opts']) != want or len(c['opts']) != 3 or any(o['katex'] < 1 or o['off'] for o in c['opts']):
        out.append('%s: check options %s, should be the three %s, each by dataset.val, in KaTeX and ready to press' % (tag, [(o['val'], o['katex'], o['off']) for o in c['opts']], want))
        return False
    if c['msg']:
        out.append('%s: the check card says %r before anything is picked' % (tag, c['msg']))
    if k % 4 < 2:
        bad = q['check'][1 + (k // 4) % 2]                # c_kept, then the stage's own slip, turn about
        if not page.evaluate('(key) => DDX.ui.check(key)', bad['key']):
            out.append('%s: the check option %s cannot be pressed' % (tag, bad['key']))
            return False
        b = page.evaluate(SCREEN_JS)
        if b['next'] or b['state'] != 'checking':
            out.append('%s: Next is there before the check\'s right option is picked (after %s; state %s)' % (tag, bad['key'], b['state']))
            return False
        if b['check']['key'] != bad['key'] or b['check']['msg'] != lines.get(bad['key']):
            out.append('%s: picking %r (%s) in the check shows %r, not the LINES line for %s' % (tag, bad['tex'], bad['key'], b['check']['msg'], bad['key']))
        marks = {o['val']: (o['cls'], o['off']) for o in b['check']['opts']}
        if 'is-wrong' not in marks[bad['tex']][0] or not marks[bad['tex']][1] or any(off for val, (cls, off) in marks.items() if val != bad['tex']):
            out.append('%s: after a wrong check pick, that option is not marked and locked with the others left to press (%s)' % (tag, marks))
        if b['score'] != score:
            out.append('%s: the check changed the score to %d' % (tag, b['score']))
        check_veil(page, tag, q, 'after a wrong check pick', out)
    if not page.evaluate("DDX.ui.check('right')"):
        out.append('%s: the check\'s right option cannot be pressed' % tag)
        return False
    b = page.evaluate(SCREEN_JS)
    want_state = 'done' if a['why'] == 'right' else 'wrong'
    if b['state'] != want_state or not b['next']:
        out.append('%s: the check\'s right option does not bring Next (state %s)' % (tag, b['state']))
        return False
    if b['check']['at'] != 'done' or b['check']['key'] != 'right' or b['check']['msg'] != CHECK_DONE or not all(o['off'] for o in b['check']['opts']):
        out.append('%s: the finished check card reads %r (%s), not %r with its options locked' % (tag, b['check']['msg'], b['check']['at'], CHECK_DONE))
    right_cls = [o['cls'] for o in b['check']['opts'] if o['val'] == q['check'][0]['tex']]
    if not right_cls or 'is-right' not in right_cls[0]:
        out.append('%s: the check\'s right option is not marked right' % tag)
    if b['score'] != score:
        out.append('%s: the check changed the score to %d' % (tag, b['score']))
    if page.evaluate('window.__ev.length') != events:
        out.append('%s: the check step sent an event' % tag)
    if b['katexErrors']:
        out.append('%s: KaTeX shows %d error(s) in the check' % (tag, b['katexErrors']))
    check_veil(page, tag, q, 'after the check', out, veiled=False)
    return True


def check_wrong(tag, q, d, a, lines, out, integ=False):
    """A wrong answer's screen: the chosen option's own line, the working, the table rows, Next, the marks. An
    integration item's Next waits for its check (play_check); its working sits open in its fold-out."""
    table = ITABLE if integ else TABLE
    if a['why'] != 'wrong':
        out.append('%s: %r is marked %s, not wrong' % (tag, d['tex'], a['why']))
        return
    if a['err'] != d['err'] or a['errText'] != lines.get(d['err']):
        out.append('%s: choosing %r (%s) shows the line %r, not the LINES line for %s' % (tag, d['tex'], d['err'], a['errText'], d['err']))
    if a['oldAnswer'] or 'The answer is' in a['fbText']:
        out.append('%s: a wrong answer still shows a "The answer is" line' % tag)
    want = [{'why': w['why'], 'lhs': w['lhs'] or None, 'rhs': '{}= ' + w['rhs']} for w in q['working']]
    if a['worked'] != want:
        out.append('%s: the working shown is %s, the item\'s is %s' % (tag, a['worked'], want))
    want = [r[0] for r in table if r[0] in q['rows']]
    if a['rowsHead'] != 'From the table:' or a['rows'] != want or a['rowsTex'] != [tex_in(r[1]) + tex_in(r[2]) for r in table if r[0] in q['rows']]:
        out.append('%s: the table rows shown are %s under %r, should be %s under "From the table:"' % (tag, a['rows'], a['rowsHead'], want))
    if a['katexErrors']:
        out.append('%s: KaTeX shows %d error(s)' % (tag, a['katexErrors']))
    if integ:
        if not a['working'] or not a['working']['open']:
            out.append('%s: the working is not open in its fold-out after a wrong answer (%s)' % (tag, a['working']))
    elif not a['next']:
        out.append('%s: no Next after a wrong answer' % tag)
    elif a['check'] or a['working']:
        out.append('%s: a check card or a working fold-out on a differentiation question' % tag)
    marks = {o['val']: o['cls'] for o in a['opts']}
    if 'is-wrong' not in marks.get(d['tex'], '') or 'is-right' not in marks.get(q['answer']['tex'], '') or not all(o['off'] for o in a['opts']):
        out.append('%s: the chosen option is not marked wrong, the answer right and every option locked (%s)' % (tag, marks))


def check_switch(page, size, out):
    """The Pro switch: a button with aria-pressed, off on load, labelled as the contract says, and stored nowhere."""
    s = page.evaluate("""() => { const b = document.getElementById('proBtn'); const before = b ? b.getAttribute('aria-pressed') : null;
        const keys = () => { const k = []; for (let i = 0; i < localStorage.length; i++) k.push(localStorage.key(i)); for (let i = 0; i < sessionStorage.length; i++) k.push(sessionStorage.key(i)); return k.sort(); };
        const k0 = keys(); if (b) b.click(); const on = b ? b.getAttribute('aria-pressed') : null; const k1 = keys(); if (b) b.click();
        return { tag: b ? b.tagName : null, label: b ? b.textContent : null, before, on, after: b ? b.getAttribute('aria-pressed') : null,
                 stored: JSON.stringify(k0) !== JSON.stringify(k1), cookie: document.cookie, table: !!document.getElementById('dtable') }; }""")
    if s['tag'] != 'BUTTON' or s['label'] != 'Pro: no table' or s['before'] != 'false' or s['on'] != 'true' or s['after'] != 'false':
        out.append('switch at %dx%d: the Pro switch is %s' % (size + (s,)))
    if s['stored']:
        out.append('switch at %dx%d: pressing the Pro switch stores something' % size)
    if s['table']:
        out.append('switch at %dx%d: the table is in the page on the start screen' % size)


# ---------------------------------------------------------------- waiting for Next, on a fast clock
def check_waits(page, size, out):
    """A right answer never moves on by itself: 30 s of the page's time (0.3 s on the fast clock), then Enter; then
    Space; then a wrong answer, which waits the same."""
    page.evaluate("DDX.ui.start('stage-1')")
    for n, (right, key) in enumerate([(True, 'Enter'), (True, 'Space'), (False, 'Enter')], 1):
        what = 'a right answer' if right else 'a wrong answer'
        q = page.evaluate('DDX.ui.question()')
        tag = 'waits at %dx%d, question %d (%s)' % (size + (n, q and q['id']))
        if not q or page.evaluate('DDX.ui.state()') != 'asking':
            out.append('%s: no question on screen' % tag)
            return
        page.evaluate('(r) => DDX.ui.answer(r)', right)
        page.wait_for_timeout(330)                      # 33 s of the page's timers
        s = page.evaluate("() => { const b = document.querySelector('#feedback .maffs-next'); const q = DDX.ui.question(); "
                          "return { state: DDX.ui.state(), id: q && q.id, next: !!b, off: b ? b.disabled : null, d: (DDX.ui.graph().plot || { curves: [] }).curves.map(c => c.id) }; }")
        if s['state'] != ('done' if right else 'wrong') or s['id'] != q['id']:
            out.append('%s: %s moved on by itself within 30 s (state %s, item %s)' % (tag, what, s['state'], s['id']))
            return
        if not s['next'] or s['off']:
            out.append('%s: after %s, Next is %s' % (tag, what, 'still held 30 s on' if s['next'] else 'not there'))
            return
        if s['d'] != ['f', 'd']:
            out.append('%s: after %s the graph holds %s, not the function and the gradient function' % (tag, what, s['d']))
        page.keyboard.press(key)
        try:
            page.wait_for_function('(id) => DDX.ui.state() === "asking" && DDX.ui.question().id !== id', arg=q['id'], timeout=3000)
        except Exception:  # noqa: BLE001
            out.append('%s: %s did not advance after %s' % (tag, key, what))
            return


# ---------------------------------------------------------------- the graph, read back from the page
# The graph's own parts: each curve's path with the data it carries, each label, the axis letters, the size on screen.
READ_GRAPH = r"""
  const readGraph = (host) => {
    const svg = host && host.querySelector('svg.maffs-plot-svg');
    const tex = (n) => { const a = n.querySelector('annotation'); return a ? a.textContent : n.textContent; };
    const behind = (e) => { for (; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (c && c !== 'transparent' && !/, 0\)$/.test(c)) return c; } return 'rgb(255, 255, 255)'; };
    if (!svg) return null;
    const r = svg.getBoundingClientRect();
    return { width: r.width, viewBox: svg.getAttribute('viewBox'), bg: behind(svg),
      paths: [...svg.querySelectorAll('path')].map(p => { const cs = getComputedStyle(p); return { id: p.dataset.curve || null, tone: p.dataset.tone, d: p.getAttribute('d') || '',
        x0: +p.dataset.x0, x1: +p.dataset.x1, y0: +p.dataset.y0, y1: +p.dataset.y1, box: (p.dataset.box || '').split(' ').map(Number),
        progress: +p.dataset.progress, samples: +p.dataset.samples, stroke: cs.stroke, wide: parseFloat(cs.strokeWidth) }; }),
      tips: [...svg.querySelectorAll('.maffs-plot-tip')].map(c => ({ id: c.dataset.curve, x: +c.dataset.x, cx: +c.getAttribute('cx'), cy: +c.getAttribute('cy'), shown: c.getAttribute('display') !== 'none' })),
      names: [...host.querySelectorAll('.maffs-plot-name')].map(n => ({ id: n.dataset.curve, tex: tex(n), on: n.classList.contains('is-on') })),
      letters: Object.fromEntries([...host.querySelectorAll('.maffs-plot-letter')].map(n => [n.dataset.axis, tex(n)])) };
  };
"""
GRAPH_JS = r"""async ([id, val, pro, wait, sec]) => {""" + READ_GRAPH + r"""
  DDX.ui.preview(id, pro);
  const frame = () => new Promise(r => requestAnimationFrame(() => r()));
  await frame(); await frame();
  const host = document.getElementById('dgraph');
  if (!host) return null;
  const panel = () => { const g = DDX.ui.graph(); return { open: g.open, label: g.label }; };
  const asking = { panel: panel(), graph: readGraph(host) };
  const b = [...document.querySelectorAll('#opts .opt')].find(x => x.dataset.val === val);
  if (!b) return { asking, answered: null };
  b.click();
  await frame();
  const closed = !host.open;
  const at = panel();
  if (closed) host.querySelector('summary').click();        // a narrow screen: the student opens it
  await frame(); await frame();
  const first = readGraph(host);
  let drew = null;
  if (wait) {                                               // the gradient function draws in, and finishes
    const t0 = performance.now();
    const p = () => { const d = host.querySelector('path[data-curve="' + sec + '"]'); return d ? +d.dataset.progress : -1; };
    while (p() < 1 && performance.now() - t0 < 3000) await frame();
    drew = { start: (first.paths.find(x => x.id === sec) || {}).progress, end: p(), ms: performance.now() - t0 };
  }
  const answered = { panel: at, graph: readGraph(host), drew, state: DDX.ui.state() };
  let checked = null;
  if (sec === 'F') {                                        // integration: the check answered right brings the question's curve back
    DDX.ui.openCheck();
    DDX.ui.check('right');
    const t0 = performance.now();
    const p = () => { const d = host.querySelector('path[data-curve="f"]'); return d ? +d.dataset.progress : -1; };
    const start = p();
    while (p() < 1 && performance.now() - t0 < 3000) await frame();
    checked = { graph: readGraph(host), drew: { start, end: p(), ms: performance.now() - t0 } };
  }
  return { asking, answered, checked };
}"""


def path_points(d):
    return [(float(a), float(b)) for a, b in re.findall(r'[ML]\s*(-?\d+(?:\.\d+)?)[ ,](-?\d+(?:\.\d+)?)', d)]


def luminance(css):
    rgb = [int(float(x)) / 255 for x in re.findall(r'[\d.]+', css)[:3]]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def check_curve(tag, what, p, terms, window, width, out):
    """One drawn curve against the terms it should be the graph of. Every point of the path is mapped back to (x, y)
    through the path's own data attributes; it must be within 1 px of the value worked out here, the path must span the
    window in one unbroken line and hold at least one point for every 2 px of its width on screen."""
    if [p['x0'], p['x1'], p['y0'], p['y1']] != [float(window['x'][0]), float(window['x'][1]), float(window['y'][0]), float(window['y'][1])]:
        out.append('%s: %s is drawn on the window %s, the item\'s is %s' % (tag, what, [p['x0'], p['x1'], p['y0'], p['y1']], window))
        return None
    if len(p['box']) != 4 or not width:
        out.append('%s: %s carries no plot box, or the graph has no width on screen' % (tag, what))
        return None
    left, top, w, h = p['box']
    scale = width / 480.0                                   # CSS px for one viewBox unit
    pts = path_points(p['d'])
    need = math.ceil(w * scale / 2)
    if len(pts) < max(need, 2) or p['d'].count('M') != 1:
        out.append('%s: %s has %d points in %d piece(s); it needs one unbroken line of at least %d (one for every 2 px)' % (tag, what, len(pts), p['d'].count('M'), need))
        return None
    if abs(pts[0][0] - left) > 0.02 or abs(pts[-1][0] - (left + w)) > 0.02 or any(b[0] <= a[0] for a, b in zip(pts, pts[1:])):
        out.append('%s: %s does not run left to right across the whole window (from %g to %g of %g to %g)' % (tag, what, pts[0][0], pts[-1][0], left, left + w))
        return None
    worst = 0.0
    for px, py in pts:
        x = p['x0'] + (px - left) / w * (p['x1'] - p['x0'])
        y = fvalue(terms, x)
        want = top + (p['y1'] - y) / (p['y1'] - p['y0']) * h
        worst = max(worst, abs(py - want) * scale) if math.isfinite(want) else float('inf')
    return worst


def check_graphs(page, items, size, lines, out, info):
    """Every item's graph: the function with the question, the function and the gradient function after a wrong answer.
    An integration item's is the same picture backwards: the question is the gradient function, labelled as one, and
    the answer with C = 0 is drawn over it, labelled with the dependent letter and "C = 0"."""
    worst, n = 0.0, 0
    for k, q in enumerate(items):
        d = q['decoys'][k % 3]
        tag = '%s at %dx%d, graph' % ((q['id'],) + size)
        integ = q['stage'] >= FIRST_INT
        sec = 'F' if integ else 'd'
        first_name, sec_name = (d_name(q), q['dep'] + C_LABEL) if integ else (f_name(q), d_name(q))
        what1, what2 = ('the question', 'the integral') if integ else ('the function', 'the gradient function')
        r = page.evaluate(GRAPH_JS, [q['id'], d['tex'], k % 2 == 1, k % PER_STAGE == 0, sec])
        n += 1
        if r is None or r['asking']['graph'] is None:
            out.append('%s: no graph in the page with the question' % tag)
            continue
        a = r['asking']
        wide = size[0] >= WIDE
        if a['panel']['open'] != wide or a['panel']['label'] != 'Graph':
            out.append('%s: with the question its panel is %s and reads %r (open from 1024 px, a closed "Graph" button on anything narrower)' % (tag, 'open' if a['panel']['open'] else 'closed', a['panel']['label']))
        g = a['graph']
        if [p['id'] for p in g['paths']] != ['f']:
            out.append('%s: with the question it draws %s, not the function alone' % (tag, [p['id'] for p in g['paths']]))
        if [(x['id'], x['tex']) for x in g['names']] != [('f', first_name)] or g['letters'] != {'x': q['var'], 'y': q['dep']}:
            out.append('%s: the curve is labelled %s and the axes %s; the prompt names %r, the letters are %r and %r' % (tag, [(x['id'], x['tex']) for x in g['names']], g['letters'], first_name, q['var'], q['dep']))
        b = r['answered']
        if b is None:
            out.append('%s: the option %r is not on screen' % (tag, d['tex']))
            continue
        if b['state'] != ('checking' if integ else 'wrong') or b['panel']['label'] != ('See the integral' if integ else 'See the gradient function'):
            out.append('%s: after a wrong answer (state %s) its button reads %r' % (tag, b['state'], b['panel']['label']))
        g = b['graph']
        if integ:
            # D-BY-DX-CHECK-FIX: once answered, the integral alone (the question's curve would give the check away);
            # the check answered right draws the question's curve back in over it, labelled as it was.
            if g is None or [p['id'] for p in g['paths']] != ['F'] or [(x['id'], x['tex']) for x in g['names']] != [('F', sec_name)]:
                out.append('%s: after an answer it draws %s labelled %s, not %s alone labelled %r' % (
                    tag, g and [p['id'] for p in g['paths']], g and [(x['id'], x['tex']) for x in g['names']], what2, sec_name))
                continue
            off = check_curve(tag, what2 + '\'s curve', g['paths'][0], q['answer']['terms'], q['graph'], g['width'], out)
            if off is not None and off > 1.0:
                out.append('%s: %s\'s curve is not the answer\'s: it is up to %.1f px from it' % (tag, what2, off))
            elif off is not None:
                worst = max(worst, off)
            c = r['checked']
            g = c and c['graph']
            if g is None or [p['id'] for p in g['paths']] != ['F', 'f'] or g['tips']:
                out.append('%s: after the check it draws %s, not %s then %s and nothing else' % (tag, g and [p['id'] for p in g['paths']], what2, what1))
                continue
            if [(x['id'], x['tex']) for x in g['names']] != [('F', sec_name), ('f', first_name)]:
                out.append('%s: after the check the curves are labelled %s, should be %r and %r' % (tag, [(x['id'], x['tex']) for x in g['names']], sec_name, first_name))
            if not (c['drew']['start'] is not None and c['drew']['start'] < 1) or c['drew']['end'] != 1:
                out.append('%s: %s did not draw in after the check (progress %s at first, %s after %d ms)' % (tag, what1, c['drew']['start'], c['drew']['end'], c['drew']['ms']))
            dv, f = g['paths']
        elif g is None or [p['id'] for p in g['paths']] != ['f', sec] or g['tips']:
            out.append('%s: after an answer it draws %s, not %s and %s and nothing else' % (tag, g and [p['id'] for p in g['paths']], what1, what2))
            continue
        elif [(x['id'], x['tex']) for x in g['names']] != [('f', first_name), (sec, sec_name)]:
            out.append('%s: after an answer the curves are labelled %s, should be %r and %r' % (tag, [(x['id'], x['tex']) for x in g['names']], first_name, sec_name))
            f, dv = g['paths']
        else:
            f, dv = g['paths']
        for what, p, terms, miss in ((what1 + '\'s curve', f, q['q'], 'is not ' + what1), (what2 + '\'s curve', dv, q['answer']['terms'], 'is not the answer\'s')):
            off = check_curve(tag, what, p, terms, q['graph'], g['width'], out)
            if off is not None and off > 1.0:
                out.append('%s: %s %s: it is up to %.1f px from it' % (tag, what, miss, off))
            elif off is not None:
                worst = max(worst, off)
        if not (dv['wide'] > f['wide']) and not (dv['wide'] < f['wide']):
            out.append('%s: the two curves are the same width (%s px): they differ by colour alone' % (tag, f['wide']))
        for what, p in ((what1, f), (what2, dv)):
            if contrast(p['stroke'], g['bg']) < 3.0:
                out.append('%s: %s is drawn in %s on %s, a contrast of %.2f:1 (3:1 or better)' % (tag, what, p['stroke'], g['bg'], contrast(p['stroke'], g['bg'])))
        if b['drew'] is not None:
            w = b['drew']
            if not (w['start'] is not None and w['start'] < 1) or w['end'] != 1:
                out.append('%s: %s did not draw in (progress %s at first, %s after %d ms)' % (tag, what2, w['start'], w['end'], w['ms']))
    info.setdefault('graphs', []).append((size, n, worst))


# ---------------------------------------------------------------- the start screen: the pens
PENS_JS = r"""() => {""" + READ_GRAPH + r"""
  const s = DDX.ui.show(), host = document.getElementById('startPlot');
  const cell = (id) => { const a = document.getElementById(id).querySelector('annotation'); return a ? a.textContent : null; };
  return { pair: s.pair, written: s.written, plot: s.plot, graph: readGraph(host), eqs: [cell('startEqF'), cell('startEqD')],
           shown: getComputedStyle(document.getElementById('startEqs')).visibility === 'visible', now: performance.now() };
}"""
HIDE_JS = "() => { Object.defineProperty(document, 'hidden', { configurable: true, get: () => true }); document.dispatchEvent(new Event('visibilitychange')); }"
SHOW_JS = "() => { delete document.hidden; document.dispatchEvent(new Event('visibilitychange')); }"


def check_pair_curves(tag, s, pair, out):
    g = s['graph']
    if g is None or [p['id'] for p in g['paths']] != ['f', 'd']:
        out.append('%s: the picture draws %s, not a function and its gradient function' % (tag, g and [p['id'] for p in g['paths']]))
        return False
    for what, p, terms in (('the function\'s curve', g['paths'][0], pair['q']), ('the gradient function\'s curve', g['paths'][1], pair['d'])):
        off = check_curve(tag, what, p, terms, pair['graph'], g['width'], out)
        if off is not None and off > 1.0:
            out.append('%s: %s is up to %.1f px from the pair\'s own' % (tag, what, off))
    return True


def check_pens(page, pairs, size, out, info):
    tag = 'pens at %dx%d' % size
    page.evaluate('DDX.ui.showPair(0)')
    seen, s, t_land = [], None, None
    t0 = time.monotonic()
    while time.monotonic() - t0 < DRAW_S + 10:
        s = page.evaluate(PENS_JS)
        if s['pair'] != 0 or not s['plot']:
            out.append('%s: the first pair is not the one drawing (pair %s)' % (tag, s['pair']))
            return
        g = s['graph']
        if not s['plot']['landed'] and g and len(g['tips']) == 2 and [p['id'] for p in g['paths']] == ['f', 'd']:
            a, b = g['tips']
            p = [x['progress'] for x in g['paths']]
            seen.append(p[0])
            if a['x'] != b['x'] or abs(a['cx'] - b['cx']) > 0.011 or p[0] != p[1]:
                out.append('%s: the two pens are not at the same x (%s and %s, progress %s)' % (tag, a['x'], b['x'], p))
                return
            for tip, path, terms in ((a, g['paths'][0], pairs[0]['q']), (b, g['paths'][1], pairs[0]['d'])):
                left, top, w, h = path['box']
                y = fvalue(terms, tip['x'])
                want = top + (path['y1'] - y) / (path['y1'] - path['y0']) * h
                inside = path['y0'] <= y <= path['y1']
                if tip['shown'] != inside or (inside and abs(tip['cy'] - want) * g['width'] / 480.0 > 1.0) or abs(tip['cx'] - (left + w * p[0])) > 0.6:
                    out.append('%s: the %s pen is not on its curve at x = %g (drawn at %s, %s; its curve is at %.2f)' % (tag, tip['id'], tip['x'], tip['cx'], tip['cy'], want))
                    return
            if s['written'] or s['shown']:
                out.append('%s: the equations are written before the pens have finished' % tag)
                return
        if s['plot']['landed']:
            t_land = time.monotonic() - t0
            break
        page.wait_for_timeout(140)
    if t_land is None or len([p for p in seen if 0 < p < 1]) < 10 or seen != sorted(seen):
        out.append('%s: the first pair was not seen drawing left to right and finishing (%d readings, finished after %s s)' % (tag, len(seen), t_land))
        return
    # Never quicker than its time; a slow machine draws fewer frames and may take longer, so only the page's own figure is exact.
    declared = page.evaluate('[DDX.SHOW_DRAW_MS, DDX.SHOW_HOLD_MS]')
    if declared != [DRAW_S * 1000, HOLD_S * 1000] or t_land < DRAW_S - 1.0:
        out.append('%s: the first pair took %.1f s to draw and the page says %s ms (about %g s drawing, %g s still)' % (tag, t_land, declared, DRAW_S, HOLD_S))
    g = s['graph']
    want = ['y = ' + pairs[0]['qtex'], '\\dfrac{dy}{dx} = ' + pairs[0]['dtex']]
    if g['tips'] or not s['written'] or not s['shown'] or s['eqs'] != want:
        out.append('%s: when the pens finish there should be no pens and %s written under the graph (pens %d, written %s, %s)' % (tag, want, len(g['tips']), s['written'], s['eqs']))
    if [(n['id'], n['tex'], n['on']) for n in g['names']] != [('f', 'y', True), ('d', '\\dfrac{dy}{dx}', True)] or g['letters'] != {'x': 'x', 'y': 'y'}:
        out.append('%s: the finished curves are labelled %s on axes %s' % (tag, g['names'], g['letters']))
    check_pair_curves(tag + ', pair 1', s, pairs[0], out)
    # The next pair, about 3 s after the first finished.
    try:
        page.wait_for_function('DDX.ui.show().pair === 1', timeout=int((HOLD_S + 10) * 1000))
    except Exception:  # noqa: BLE001
        out.append('%s: the second pair did not start within %.1f s of the first finishing' % (tag, HOLD_S + 10))
        return
    held = time.monotonic() - t0 - t_land
    if held < HOLD_S - 1.0:
        out.append('%s: the finished pair was left %.1f s (about %g s)' % (tag, held, HOLD_S))
    # A hidden tab: the drawing stops where it is, and carries on when the tab shows again.
    page.wait_for_timeout(500)
    page.evaluate(HIDE_JS)
    page.wait_for_timeout(250)
    p1 = page.evaluate(PENS_JS)['graph']['paths'][0]['progress']
    page.wait_for_timeout(500)
    p2 = page.evaluate(PENS_JS)['graph']['paths'][0]['progress']
    page.evaluate(SHOW_JS)
    page.wait_for_timeout(500)
    p3 = page.evaluate(PENS_JS)['graph']['paths'][0]['progress']
    if not (0 < p1 < 1) or p2 != p1 or not p3 > p2:
        out.append('%s: a hidden tab should stop the drawing and a shown one carry on (progress %s, %s while hidden, %s after)' % (tag, p1, p2, p3))
    check_pair_curves(tag + ', pair 2', page.evaluate(PENS_JS), pairs[1], out)
    # The third pair, and round again to the first.
    page.evaluate('DDX.ui.showPair(2)')
    check_pair_curves(tag + ', pair 3', page.evaluate(PENS_JS), pairs[2], out)
    try:
        page.wait_for_function('DDX.ui.show().pair === 0', timeout=int((DRAW_S + HOLD_S + 20) * 1000))
    except Exception:  # noqa: BLE001
        out.append('%s: the third pair was not followed by the first again' % tag)
    info['pens'] = (len(seen), t_land, held)


def check_still(page, pairs, items, size, out, info):
    """prefers-reduced-motion: the first pair finished and still; a gradient function drawn at once."""
    tag = 'reduced motion at %dx%d' % size
    s = page.evaluate(PENS_JS)
    g = s['graph']
    ok = (s['pair'] == 0 and g and not g['tips'] and [p['progress'] for p in g['paths']] == [1, 1] and s['written'] and s['shown']
          and s['eqs'] == ['y = ' + pairs[0]['qtex'], '\\dfrac{dy}{dx} = ' + pairs[0]['dtex']] and all(n['on'] for n in g['names']) and len(g['names']) == 2)
    if not ok:
        out.append('%s: the start screen should show the first pair finished, with its labels and equations and no pens (pair %s, %s)' % (tag, s['pair'], g and [(p['id'], p['progress']) for p in g['paths']]))
    else:
        check_pair_curves(tag, s, pairs[0], out)
    page.wait_for_timeout(int((HOLD_S + 0.8) * 1000))
    s = page.evaluate(PENS_JS)
    if s['pair'] != 0 or s['graph']['tips'] or [p['progress'] for p in s['graph']['paths']] != [1, 1]:
        out.append('%s: the picture moved on (pair %s)' % (tag, s['pair']))
    for q in [items[0]] + [x for x in items if x['stage'] >= FIRST_INT][:1]:      # one to differentiate, one to integrate
        integ = q['stage'] >= FIRST_INT
        r = page.evaluate(GRAPH_JS, [q['id'], q['answer']['tex'], False, True, 'F' if integ else 'd'])
        d = r and r['answered'] and r['answered']['drew']
        if not d or d['start'] != 1 or d['end'] != 1:
            out.append('%s: after an answer %s should be there at once (%s)' % (tag, 'the integral' if integ else 'the gradient function', d))
    info['still'] = True


# ---------------------------------------------------------------- fit
# One item's screens, measured in page coordinates once the layout has settled: the asking screen (ask), then the screen
# after pressing the option `val` (the answer, or a wrong option).
FIT_JS = r"""async ([id, val, pro, ask]) => {
  DDX.ui.preview(id, pro);
  const frame = () => new Promise(r => requestAnimationFrame(() => r()));
  await frame();
  // Under the large-screen zoom a rectangle is in the screen's px and a computed length in the page's own: zoom joins them.
  const zoom = (window.MaffsLargeScreen && MaffsLargeScreen.state().zoom) || 1;
  const box = (el) => { if (!el) return null; const y = window.scrollY, r = el.getBoundingClientRect(); return r.width && r.height ? [Math.round(r.top + y), Math.round(r.bottom + y)] : null; };
  const rect = (el) => { if (!el) return null; const r = el.getBoundingClientRect(); return { left: r.left, right: r.right, top: r.top, bottom: r.bottom, width: r.width, height: r.height }; };
  const px = (el, k) => parseFloat(getComputedStyle(el)[k]);
  const all = [...document.querySelectorAll('#opts .opt')];
  const b = all.find(x => x.dataset.val === val);
  if (!b) return null;
  const host = document.getElementById('dgraph'), tab = document.getElementById('dtable');
  let asking = null;
  if (ask) {
    await frame();
    const k = all[0].querySelector('.katex');
    // The table's body, open (on a narrow screen it is opened to be measured, then closed again): can it scroll?
    let table = null;
    if (tab) {
      const was = tab.open;
      if (!was) { tab.open = true; await frame(); }
      const tb = tab.querySelector('.maffs-ref-body'), cs = getComputedStyle(tb);
      table = { sh: tb.scrollHeight, ch: tb.clientHeight, sw: tb.scrollWidth, cw: tb.clientWidth, ox: cs.overflowX, oy: cs.overflowY };
      if (!was) { tab.open = false; await frame(); }
    }
    asking = { prompt: box(document.getElementById('ask')), opts: all.map(box), graph: box(host), graphOpen: !!(host && host.open),
               maths: k ? px(k, 'fontSize') / px(document.body, 'fontSize') : 0, table,
               cols: { q: rect(document.getElementById('qcard')), g: rect(host), box: rect(document.getElementById('graphBox')), t: rect(tab) },
               clipped: all.filter(o => { const m = o.querySelector('.katex'); return o.scrollWidth > o.clientWidth + 1 || (m && m.getBoundingClientRect().right > o.getBoundingClientRect().right + 0.5); }).map(o => o.dataset.val),
               wide: document.documentElement.scrollWidth, view: document.documentElement.clientWidth };
  }
  b.click();
  await frame(); await frame();
  const fb = document.querySelector('#feedback .fb');
  // The working's lines, each as its KaTeX box: from the top of its tallest strut to the bottom of its deepest (KaTeX
  // gives every piece of maths a strut of exactly its height and depth). gaps: line to next line, in the working's em.
  const worked = fb && fb.querySelector('.worked');
  let gaps = null, spill = 0;
  if (worked) {
    const em = px(worked, 'fontSize') * zoom;
    const bx = [...worked.querySelectorAll('.w-line')].map(l => { let t = null, u = null;
      l.querySelectorAll('.katex-html .strut').forEach(s => { const r = s.getBoundingClientRect(); t = t === null ? r.top : Math.min(t, r.top); u = u === null ? r.bottom : Math.max(u, r.bottom); });
      return [t, u]; });
    gaps = bx.slice(1).map((x, i) => (x[0] === null || bx[i][1] === null) ? null : (x[0] - bx[i][1]) / em);
    const edge = fb.getBoundingClientRect().right;
    spill = [...worked.querySelectorAll('.w-rhs .katex')].filter(m => m.getBoundingClientRect().right > edge + 0.5).length;
  }
  const marked = [...document.querySelectorAll('#opts .opt.is-wrong, #opts .opt.is-right')].map(box);
  const left = (el) => Math.round(el.getBoundingClientRect().left * 10) / 10;
  const lines = fb ? [...fb.querySelectorAll('.w-line')].map(l => { const w = l.querySelector('.w-why').getBoundingClientRect(), r = l.querySelector('.w-rhs').getBoundingClientRect();
    return { eq: left(l.querySelector('.w-rhs')), whyRight: w.right, whyBottom: w.bottom, whyTop: w.top, rhsLeft: r.left, rhsTop: r.top, rhsBottom: r.bottom }; }) : [];
  const out = { fold: Math.round(window.innerHeight - 40 * zoom), wide: document.documentElement.scrollWidth, view: document.documentElement.clientWidth,
           why: fb ? fb.dataset.why : null, err: fb ? fb.dataset.err || null : null, errText: fb && fb.querySelector('.fb-err') ? fb.querySelector('.fb-err').textContent : null,
           table: !!document.getElementById('dtable'), asking, lines, zoom, gaps, spill,
           graph: box(host), graphOpen: !!(host && host.open),
           parts: { 'the prompt': box(document.getElementById('ask')), 'the "Right" line': box(fb && fb.querySelector('.fb-head')), 'the line': box(fb && fb.querySelector('.fb-err')),
                    'the working': box(fb && fb.querySelector('.worked')),
                    'the table rows': box(fb && fb.querySelector('.fb-rows')),
                    'Next': box(document.querySelector('#feedback .maffs-next')) },
           marked, nextOpen: null, check: null };
  // An integration item: the check card's screens, one after another, each measured as it stands. After a wrong
  // answer the card comes closed (a button); it is opened, a wrong option picked, then the right one: Next.
  const ck = document.getElementById('ck');
  if (ck) {
    // A closed fold-out's contents keep their boxes (content-visibility): checkVisibility says whether they are shown.
    const seen = (el) => (el && el.checkVisibility() ? box(el) : null);
    const step = (name) => ({ name, at: ck.dataset.check, card: box(ck), button: box(document.getElementById('ckGo')), msg: box(document.getElementById('ckMsg')),
      opts: [...ck.querySelectorAll('.ck-opt')].map(box), next: box(document.querySelector('#feedback .maffs-next')),
      working: seen(fb.querySelector('.worked')), line: seen(fb.querySelector('.fb-err')), ask: seen(document.getElementById('ask')), wide: document.documentElement.scrollWidth,
      clipped: [...ck.querySelectorAll('.ck-opt, .ck-q')].filter(o => { const m = o.querySelector('.katex'); return m && m.getBoundingClientRect().right > o.getBoundingClientRect().right + 0.5; }).length });
    const steps = [step('after the answer')];
    if (ck.dataset.check === 'closed') { DDX.ui.openCheck(); await frame(); steps.push(step('opened')); }
    DDX.ui.check('c_kept'); await frame(); steps.push(step('after a wrong pick'));
    DDX.ui.check('right'); await frame(); await frame(); steps.push(step('checked'));
    out.check = steps;
    out.parts['Next'] = steps[steps.length - 1].next;
    out.parts['the prompt'] = steps[steps.length - 1].ask;   // hidden while the check is open, back once it is right
    out.state = DDX.ui.state();
  }
  if (host && !host.open) {                                 // the student opens the graph's fold-out: Next must not move
    host.open = true;
    await frame();
    out.nextOpen = box(document.querySelector('#feedback .maffs-next'));
    out.graphOpened = box(host);
    host.open = false;
  }
  return out;
}"""


def check_columns(tag, a, zoom, pro, out):
    """From 1280 px: the question on the left; on the right the graph, filling its column, at least GRAPH_GROWTH times
    the area it had; under it, in the same column, the table (in Pro there is none, and the graph has the column).
    Returns the box's area over what it was."""
    c = a['cols']
    q, g, bx, t = c['q'], c['g'], c['box'], c['t']
    if not q or not g or not bx:
        out.append('%s: the question\'s card, the graph\'s panel or its box is not on screen' % tag)
        return None
    grew = bx['width'] * bx['height'] / zoom ** 2 / GRAPH_BEFORE
    if grew < GRAPH_GROWTH:
        out.append('%s: the graph\'s box is %.0f x %.0f px, %.2f times the area it had (324 x 230 px); at least %g times' % (
            tag, bx['width'] / zoom, bx['height'] / zoom, grew, GRAPH_GROWTH))
    if not (q['right'] <= g['left'] and abs(q['top'] - g['top']) <= 1.5):
        out.append('%s: the question is not on the left with the graph beside it (the card ends at %.0f px, the graph starts at %.0f px)' % (tag, q['right'], g['left']))
    if bx['width'] < g['width'] - 40 * zoom:                # the panel's own padding and border: 36 px
        out.append('%s: the graph does not fill its column (%.0f px wide in a panel of %.0f px)' % (tag, bx['width'], g['width']))
    if not pro:
        if not t or abs(t['left'] - g['left']) > 1.5 or abs(t['width'] - g['width']) > 1.5 or t['top'] < g['bottom']:
            out.append('%s: the table is not under the graph in the same column (graph %s, table %s)' % (
                tag, [round(g[k]) for k in ('left', 'top', 'right', 'bottom')], t and [round(t[k]) for k in ('left', 'top', 'right', 'bottom')]))
    return grew


def check_fit_check(tag, r, right, fold, out):
    """An integration item's check card, screen by screen (canon §7.6.1: in the page's own coordinates, above the
    fold, nothing to scroll for). After a wrong answer: a closed button under the working; opened, the working folds
    away and the card stands in its place. A wrong pick's line, then the right pick's line and Next, all above the fold."""
    steps = r['check']
    names = [x['name'] for x in steps]
    if names != (['after the answer', 'after a wrong pick', 'checked'] if right else ['after the answer', 'opened', 'after a wrong pick', 'checked']):
        out.append('%s: the check card\'s screens are %s (the card comes %s after a %s answer)' % (tag, names, 'open' if right else 'closed', 'right' if right else 'wrong'))
        return
    over = lambda b: b is None or b[0] < 0 or b[1] > fold      # noqa: E731
    for x in steps:
        what = 'the check card, %s,' % x['name']
        # D-BY-DX-CHECK-FIX: the question is hidden while the card is open, there before (after a wrong answer, the
        # card closed) and after (the check right).
        veiled = x['at'] not in ('closed', 'done')
        if veiled and x['ask']:
            out.append('%s: %s shows the question (at %s) while the check is open' % (tag, what, x['ask']))
        elif not veiled and over(x['ask']):
            out.append('%s: %s: the question is at %s, not on screen above the fold at %d px' % (tag, what, x['ask'], fold))
        if x['at'] == 'closed':
            if over(x['button']):
                out.append('%s: the "Check the answer" button is at %s, not on screen above the fold at %d px' % (tag, x['button'], fold))
            if x['next']:
                out.append('%s: Next is on screen before the check' % tag)
            continue
        if over(x['card']) or len(x['opts']) != 3 or any(over(o) for o in x['opts']):
            out.append('%s: %s is at %s with its options at %s, not all above the fold at %d px' % (tag, what, x['card'], x['opts'], fold))
        if x['name'] != 'after the answer' and x['name'] != 'opened' and over(x['msg']):
            out.append('%s: %s shows its line at %s, not above the fold at %d px' % (tag, what, x['msg'], fold))
        if x['name'] == 'checked':
            if over(x['next']):
                out.append('%s: Next ends at %s after the check, below the fold at %d px' % (tag, x['next'] and x['next'][1], fold))
        elif x['next']:
            out.append('%s: Next is on screen before the check\'s right option is picked' % tag)
        if not right and x['working']:
            out.append('%s: %s stands with the working still open above it' % (tag, what))
        if x['wide'] > r['view']:
            out.append('%s: %s makes the page scroll sideways (%d px wide in %d)' % (tag, what, x['wide'], r['view']))
        if x['clipped']:
            out.append('%s: %s has maths wider than its box' % (tag, what))
    if r.get('state') != ('done' if right else 'wrong'):
        out.append('%s: after the check the state is %s' % (tag, r.get('state')))


def check_fit(page, items, size, aa, pro, lines, out, info):
    worst, n = None, 0
    tight, grew = None, None
    mode = '%s, %s' % ('Aa' if aa else 'normal', 'Pro' if pro else 'with the table')
    wide = size[0] >= WIDE
    for q in items:
        for k, d in enumerate([q['answer']] + q['decoys']):
            right = k == 0
            tag = '%s, choosing %r (%s), at %dx%d %s' % (q['id'], d['tex'], 'the answer' if right else d['err'], size[0], size[1], mode)
            r = page.evaluate(FIT_JS, [q['id'], d['tex'], pro, right])
            n += 1
            if r is None:
                out.append('%s: that option is not on screen' % tag)
                continue
            fold = r['fold']
            integ = q['stage'] >= FIRST_INT
            if integ != (r['check'] is not None):
                out.append('%s: %s' % (tag, 'no check card on an integration item' if integ else 'a check card on a differentiation item'))
                continue
            if integ:
                check_fit_check(tag, r, right, fold, out)
            if r['table'] == pro:
                out.append('%s: the table is %s' % (tag, 'in the page during a Pro question' if pro else 'not in the page'))
            if r['wide'] > r['view']:
                out.append('%s: the page scrolls sideways (%d px wide in %d)' % (tag, r['wide'], r['view']))
            a = r['asking']
            if a is not None:
                atag = '%s, the question, at %dx%d %s' % (q['id'], size[0], size[1], mode)
                if a['prompt'] is None or a['prompt'][0] < 0 or len(a['opts']) != 4 or any(o is None or o[1] > fold for o in a['opts']):
                    out.append('%s: the prompt and all four options are not on screen above the fold at %d px (prompt %s, options %s)' % (atag, fold, a['prompt'], a['opts']))
                if a['wide'] > a['view']:
                    out.append('%s: the page scrolls sideways (%d px wide in %d)' % (atag, a['wide'], a['view']))
                if a['maths'] < 1.35:
                    out.append('%s: the options\' maths is %.2f times the body\'s size (at least 1.35)' % (atag, a['maths']))
                if a['graph'] is None or a['graphOpen'] != wide or (wide and (a['graph'][0] < 0 or a['graph'][1] > fold)):
                    out.append('%s: the graph is %s at %s (from 1024 px: open, on screen above the fold at %d px; narrower: a closed button)' % (atag, 'open' if a['graphOpen'] else 'closed', a['graph'], fold))
                t = a['table']
                if t is not None and (t['ox'] != 'visible' or t['oy'] != 'visible' or t['sh'] > t['ch'] or t['sw'] > t['cw']):
                    out.append('%s: the table\'s body can scroll inside its box (overflow %s across and %s down; %d px of table in %d px across, %d in %d down)' % (
                        atag, t['ox'], t['oy'], t['sw'], t['cw'], t['sh'], t['ch']))
                if a['clipped']:
                    out.append('%s: an option is wider than its button: %s' % (atag, a['clipped']))
                if size[0] >= TWO_COL:
                    g = check_columns(atag, a, r['zoom'], pro, out)
                    if g is not None and (grew is None or g < grew):
                        grew = g
            if (r['why'] != 'right') if right else (r['err'] != d['err'] or r['errText'] != lines.get(d['err'])):
                out.append('%s: shows %s' % (tag, 'no "Right" (%s)' % r['why'] if right else 'the line %r, not the LINES line for %s' % (r['errText'], d['err'])))
            for name, b in r['parts'].items():
                if (name == 'the "Right" line') != right and name not in ('the prompt', 'Next'):
                    continue                                 # a right answer shows the prompt, "Right" and Next; a wrong one the rest
                if b is None:
                    out.append('%s: %s is not on screen' % (tag, name))
                elif name == 'the table rows' and (size[1] <= 600 or (integ and (aa or not wide))):
                    # canon §7.6.1's fixed rule: on a screen 600 px tall or less the rows sit below Next (there, not
                    # gated); so they do under an integration item's check button on a narrow screen and in Aa.
                    pass
                elif b[0] < 0 or b[1] > fold:
                    out.append('%s: %s ends at %d px, below the fold at %d px' % (tag, name, b[1], fold))
            want = 1 if right else 2
            if integ and not right and (aa or not wide):
                # The fixed rule again: the check card needs the options' room, so a narrow or Aa screen hides them.
                if any(b is not None for b in r['marked']):
                    out.append('%s: the marked options are still on screen (%s); the check card needs their room here' % (tag, r['marked']))
            elif len(r['marked']) != want or any(b is None or b[0] < 0 or b[1] > fold for b in r['marked']):
                out.append('%s: %s on screen above the fold (%s)' % (tag, 'the marked answer is not' if right else 'the chosen option and the answer are not both', r['marked']))
            if not right:
                eqs = [ln['eq'] for ln in r['lines']]
                if len(eqs) != len(q['working']) or max(eqs) - min(eqs) > 1.0:
                    out.append('%s: the working\'s "=" signs are not in one column (at %s px)' % (tag, eqs))
                for i, ln in enumerate(r['lines'], 1):
                    beside = ln['whyRight'] <= ln['rhsLeft'] + 0.5 and ln['whyTop'] < ln['rhsBottom'] and ln['whyBottom'] > ln['rhsTop']
                    above = ln['whyBottom'] <= ln['rhsTop'] + 0.5
                    if not (beside if wide else above):
                        out.append('%s: the label of working line %d is not %s its line' % (tag, i, 'beside' if wide else 'above'))
                # Room between the lines (Jon, 27 Nov 2026): KaTeX box to KaTeX box, never under half an em.
                gaps = r['gaps']
                if gaps is None or len(gaps) != len(q['working']) - 1 or any(x is None for x in gaps):
                    out.append('%s: the working\'s lines cannot be measured (%s)' % (tag, gaps))
                else:
                    for i, x in enumerate(gaps, 1):
                        if x < CLEAR_EM - 0.005:
                            out.append('%s: working lines %d and %d are %.2f em apart (at least %g em between their KaTeX boxes)' % (tag, i, i + 1, x, CLEAR_EM))
                        if tight is None or x < tight[0]:
                            tight = (x, q['id'])
                if r['spill']:
                    out.append('%s: %d line(s) of the working run past the feedback\'s box' % (tag, r['spill']))
            if wide and (r['graph'] is None or not r['graphOpen'] or r['graph'][0] < 0 or r['graph'][1] > fold):
                out.append('%s: the graph is not open on screen above the fold (%s)' % (tag, r['graph']))
            if not wide and (r['graphOpen'] or r['graph'] is None or r['nextOpen'] != r['parts']['Next']):
                out.append('%s: the graph\'s fold-out should be a closed button on the page, and opening it should not move Next (%s, Next %s then %s)' % (
                    tag, 'open' if r['graphOpen'] else r['graph'], r['parts']['Next'], r['nextOpen']))
            nb = r['parts'].get('Next')
            if nb and (worst is None or fold - nb[1] < worst[0]):
                worst = (fold - nb[1], q['id'], 'right' if right else d['err'])
    info.setdefault('fit', []).append((size, mode, n, worst, tight, grew))


def fit_units():
    return (['fit %dx%d %s %s' % (s[0], s[1], a, t) for s in SIZES for a in ('normal', 'Aa') for t in ('table', 'pro')]
            + ['fit %dx%d normal %s' % (SMALL[0], SMALL[1], t) for t in ('table', 'pro')])


START_JS = r"""async () => {
  if (document.fonts && document.fonts.ready) await document.fonts.ready;
  const frame = () => new Promise(r => requestAnimationFrame(() => r()));
  await frame(); await frame();
  const art = document.getElementById('startShow'), side = document.querySelector('.menu-side'), menu = document.getElementById('menu');
  const ctl = [document.getElementById('proBtn'), ...document.querySelectorAll('#stageList .stage-btn')];
  const ends = () => ctl.map(e => Math.round(e.getBoundingClientRect().bottom + window.scrollY));
  if (!art || ctl.length !== 10) return null;
  const withArt = ends(), r = art.getBoundingClientRect(), svg = art.querySelector('svg.maffs-plot-svg');
  const col = (getComputedStyle(side).display === 'contents' ? menu : side).getBoundingClientRect().width;
  const out = { fold: window.innerHeight - 40, withArt, art: [Math.round(r.top + window.scrollY), Math.round(r.bottom + window.scrollY), r.width], col,
                svg: svg ? svg.getBoundingClientRect().width : 0, wide: document.documentElement.scrollWidth, view: document.documentElement.clientWidth };
  art.style.display = 'none';
  await frame();
  out.without = ends();
  art.style.display = '';
  return out;
}"""


def check_start_fit(page, size, aa, out, info):
    tag = 'start screen at %dx%d %s' % (size + ('Aa' if aa else 'normal',))
    r = page.evaluate(START_JS)
    if r is None:
        out.append('%s: the picture, the Pro switch or the nine stage buttons are not there' % tag)
        return
    names = ['the Pro switch'] + ['the Stage %d button' % n for n in range(1, LAST + 1)]
    if not r['svg'] or r['art'][2] < 0.4 * r['col'] - 0.5 or r['art'][2] > r['col'] + 0.5:
        out.append('%s: the picture is %.0f px wide in a column of %.0f px (between 40%% and the whole of it)' % (tag, r['art'][2], r['col']))
    if r['wide'] > r['view']:
        out.append('%s: the page scrolls sideways (%d px wide in %d)' % (tag, r['wide'], r['view']))
    for name, a, b in zip(names, r['without'], r['withArt']):
        if a <= r['fold'] < b:
            out.append('%s: the picture pushes %s below the fold (it ends at %d px without it, %d px with it; the fold is at %d px)' % (tag, name, a, b, r['fold']))
        elif size[0] >= WIDE and b > r['fold']:
            out.append('%s: %s ends at %d px, below the fold at %d px' % (tag, name, b, r['fold']))
    info.setdefault('start', []).append((size, 'Aa' if aa else 'normal', r['art'], r['withArt'][-1], r['fold']))


def start_units():
    return ['start %dx%d %s' % (s[0], s[1], a) for s in START_SIZES for a in ('normal', 'Aa')]


def check(html, out, units, shard=None, sample=None):
    unit = shard.unit if shard is not None else (lambda uid: contextlib.nullcontext())
    info, items = {}, None
    if 'bank' in units:
        with unit('bank'):
            try:
                items = check_bank(html, out, info)
            except Exception as e:  # noqa: BLE001
                out.append('the bank checks threw: %s' % str(e).splitlines()[0][:200])
    browser = [u for u in units if u != 'bank']
    if not browser:
        return info
    try:
        items = [json.loads(ln) for ln in bank_lines(html)]
        pairs = start_show(html)
        lines = lines_of(html)
    except Exception as e:  # noqa: BLE001
        out.append('the page\'s bank, START_SHOW or LINES cannot be read: %s' % str(e).splitlines()[0][:200])
        return info
    some = items[:sample] if sample else items
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            for uid in browser:
                with unit(uid):
                    part = uid.split(' ')
                    size = tuple(int(x) for x in part[1].split('x'))
                    aa = len(part) > 2 and part[2] == 'Aa'
                    br, page, errs = open_page(pw, base, html, size, aa, fast=part[0] == 'waits', still=part[0] == 'still')
                    try:
                        if part[0] == 'katex':
                            r = page.evaluate(KATEX_JS)
                            out.extend('katex: %s' % b for b in r['bad'])
                            info['katex'] = r['n']
                        elif part[0] == 'play':
                            check_switch(page, size, out)
                            for m in MODES:
                                play(page, m, lines, size, out)
                            info.setdefault('played', []).append(size)
                        elif part[0] == 'waits':
                            check_waits(page, size, out)
                            info['waits'] = size
                        elif part[0] == 'graph':
                            check_graphs(page, some, size, lines, out, info)
                        elif part[0] == 'pens':
                            check_pens(page, pairs, size, out, info)
                        elif part[0] == 'still':
                            check_still(page, pairs, items, size, out, info)
                        elif part[0] == 'start':
                            check_start_fit(page, size, aa, out, info)
                        else:
                            check_fit(page, some, size, aa, part[3] == 'pro', lines, out, info)
                    except Exception as e:  # noqa: BLE001
                        out.append('%s threw: %s' % (uid, str(e).splitlines()[0][:220]))
                    out.extend('page error (%s): %s' % (uid, e) for e in errs if 'production host' not in e)
                    br.close()
    finally:
        proc.terminate()
    return info


PLANT_SAMPLE = 8

# Each plant: (what, [(old, new)], the unit it needs, the pattern its finding must match). The eight of D-BY-DX-BUILD,
# the five of D-BY-DX-GRAPH, the five of D-BY-DX-POLISH, the four of D-BY-DX-INTEGRATE, then the three of
# D-BY-DX-CHECK-FIX.
DRAW = "plot.add('d', curve(Q.answer.terms), {"
PLANTS = [
    ('a wrong answer', [('"answer":{"tex":"20x^{3}","terms":[["pow","20","3"]]}', '"answer":{"tex":"21x^{3}","terms":[["pow","21","3"]]}')],
     'bank', r"s1-01: answer '21x\^\{3\}' is not the derivative, which sympy gives as 20\*x\*\*3"),
    ('a decoy equal in value to its answer', [('{"err":"sign_lost","tex":"\\\\dfrac{6}{x^{3}}","terms":[["pow","6","-3"]]}',
                                               '{"err":"sign_lost","tex":"-\\\\dfrac{6}{1x^{3}}","terms":[["overpow","-6","1","3"]]}')],
     'bank', r"s2-01: options '-\\\\dfrac\{6\}\{x\^\{3\}\}' and '-\\\\dfrac\{6\}\{1x\^\{3\}\}' are equal in value"),
    ("a tex string that doesn't match its terms", [('{"err":"power_kept","tex":"20x^{4}"', '{"err":"power_kept","tex":"20x^{5}"')],
     'bank', r"s1-01: decoy power_kept tex '20x\^\{5\}', rendered from its terms '20x\^\{4\}'"),
    ('a missing LINES key', [('    ln_flipped: "ln of ax differentiates to 1/x, not 1 over the ln.",\n', '')],
     'bank', r'no LINES line for ln_flipped'),
    ('the wrong line shown for a decoy', [("'<div class=\"fb-err\">' + esc(LINES[err]) + '</div>'", "'<div class=\"fb-err\">' + esc(LINES[Q.decoys[0].err]) + '</div>'")],
     'play 375x667', r'shows the line .*, not the LINES line for '),
    ('a decoy err key its stage does not allow (sign_slip in Stage 1)',
     [('{"err":"power_kept","tex":"20x^{4}"', '{"err":"sign_slip","tex":"20x^{4}"')],
     'bank', r's1-01: sign_slip is not allowed in stage 1'),
    ('the table shown during a Pro question', [('    setTable(!isPro(m));\n', '    setTable(true);\n')],
     'play 375x667', r'pro-stage-1 question 1 .*: the table is in the page during a Pro question'),
    ('the working pushed below the fold', [('.w-lhs{text-align:right}', '.w-lhs{text-align:right}.worked{padding-top:420px}')],
     'fit 375x667 normal table', r'the working ends at \d+ px, below the fold at 627 px'),
    ('a decoy drawn on the graph', [(DRAW, "plot.add('d', curve(Q.decoys[0].terms), {")],
     'graph 1280x720', r"the gradient function's curve is not the answer's"),
    ('a right answer that advances by itself', [('label: label, floorMs: REVEAL_MS });\n', 'label: label, floorMs: REVEAL_MS });\n      MaffsLock.timer(advance, 1000);\n')],
     'waits 375x667', r'a right answer moved on by itself within 30 s'),
    ('a START_SHOW pair equal to a bank question',
     [('{"q":[["pow","1","3"],["pow","-3","1"]],"d":[["pow","3","2"],["const","-3"]],', '{"q":[["pow","5","1"],["pow","2","3"]],"d":[["const","5"],["pow","6","2"]],')],
     'bank', r'start screen: pair 1 is a question in the game \(s5-01\)'),
    ('a working line that is not equal to its side', [('{"why":"tidy up","lhs":"","rhs":"20x^{3}"}', '{"why":"tidy up","lhs":"","rhs":"21x^{3}"}')],
     'bank', r's1-01: working line 2 \(\.\.\. = 21x\^\{3\}\) is not equal to the derivative'),
    ("f' drawn as a tangent at a point",
     [(DRAW, "plot.add('d', (function () { var a = (Q.graph.x[0] + Q.graph.x[1]) / 2, m = value(Q.answer.terms, a), c = value(Q.q, a); "
             "return function (x) { return c + m * (x - a); }; })(), {")],
     'graph 1280x720', r"the gradient function's curve is not the answer's"),
    # D-BY-DX-POLISH's four, and the room round a stacked fraction.
    ('overflow-x: auto restored on the table\'s body', [('.dtable .dt{width:100%}', '.dtable .dt{width:100%}.dtable .maffs-ref-body{overflow-x:auto}')],
     'fit 1920x1080 normal table', r"the table's body can scroll inside its box \(overflow auto across and auto down"),
    ('row-gap 0 restored on the working', [('column-gap:.7rem;row-gap:.3rem;', 'column-gap:.7rem;row-gap:0;')],
     'fit 1280x720 normal table', r'working lines 1 and 2 are 0\.\d\d em apart \(at least 0\.5 em'),
    ('a label that says "a out front"',
     [('{"why":"4 out front, and in the angle","lhs":"\\\\dfrac{dy}{dx}","rhs":"4\\\\cos(4x)"}', '{"why":"a out front, and in the angle","lhs":"\\\\dfrac{dy}{dx}","rhs":"4\\\\cos(4x)"}')],
     'bank', r"s3-01: the label of working line 1, 'a out front, and in the angle', names the table's letter"),
    ('a Stage 5 question with its linear term first',
     [('"q":[["pow","2","3"],["pow","5","1"]],"qtex":"2t^{3}+5t"', '"q":[["pow","5","1"],["pow","2","3"]],"qtex":"2t^{3}+5t"')],
     'bank', r"s5-01: the question's terms .* are not in descending powers"),
    ('the room round a stacked fraction taken away', [('.w-line:has(.mfrac)>span{padding-block:.18em}', '.w-line:has(.mfrac)>span{padding-block:0}')],
     'fit 1280x720 normal table', r'working lines 1 and 2 are 0\.\d\d em apart \(at least 0\.5 em'),
    # D-BY-DX-INTEGRATE's four: the check step and the constant of integration.
    ('Next given before the check\'s right option is picked', [("if (key !== 'right') {", 'if (false) {')],
     'play 375x667', r"Next is there before the check's right option is picked"),
    ('an integration answer with its + C dropped',
     [('"answer":{"tex":"2x^{3}+C","terms":[["pow","2","3"],["C"]]}', '"answer":{"tex":"2x^{3}","terms":[["pow","2","3"]]}')],
     'bank', r"s6-01: answer '2x\^\{3\}' does not end in \+ C"),
    ('a decoy that is a true integral',
     [('{"err":"divided_by_old_power","tex":"3x^{3}+C","terms":[["pow","3","3"],["C"]]}',
       '{"err":"divided_by_old_power","tex":"2x^{3}+7+C","terms":[["pow","2","3"],["const","7"],["C"]]}')],
     'bank', r"s6-01: decoy divided_by_old_power, '2x\^\{3\}\+7\+C', is a true integral of the question"),
    ('a check pick that changes the score', [('state = after; after = null;', 'state = after; after = null; score++;')],
     'play 375x667', r'the check changed the score to \d+'),
    # D-BY-DX-CHECK-FIX's three: the check step's veil.
    ('the question left on screen during the check', [("    $('ask').hidden = on;\n", "    $('ask').hidden = false;\n")],
     'play 375x667', r'the question is on screen while the check is open'),
    ("the question's curve left on the graph during the check", [("      plot.reset(graphWin('The graph of the integral, taking C as 0.'));\n", '')],
     'play 375x667', r"the graph holds \['f', 'F'\] \(paths .*while the check is open"),
    ('the working openable during the check', [('    wk.inert = on;\n', '    wk.inert = false;\n')],
     'play 375x667', r'the working can be opened while the check is open'),
]


def selftest(html, plants=None, shard=None):
    ok = True
    for what, edits, unit_id, want in (PLANTS if plants is None else plants):
        with (shard.unit('plant: ' + what) if shard is not None else contextlib.nullcontext()):
            try:
                src = html
                for old, new in edits:
                    src = pc.apply_plant(src, old, new, name=what)
            except pc.StalePlant as e:
                print('  self-test %-68s *** %s ***' % (what, e))
                ok = False
                continue
            got, err = [], None
            try:
                check(src, got, [unit_id], sample=PLANT_SAMPLE)   # a fit or graph plant needs only the first items' screens
            except Exception as e:  # noqa: BLE001
                err = e
            hit = [g for g in got if re.search(want, g)]
            caught = pc.is_caught(hit, err)
            print('  self-test %-68s %s' % (what, ('caught: ' + hit[0][:110]) if caught else '*** MISSED ***' + (' (other: %s)' % got[0][:90] if got else '') + (' (error: %s)' % err if err else '')))
            ok = caught and ok
    return ok


def main():
    ap = argparse.ArgumentParser()
    bc.shard_args(ap)
    ap.add_argument('--selftest', action='store_true', help='the planted faults only')
    args = ap.parse_args()
    shard = bc.Shard(__file__, args)
    units = (['bank', 'katex 1280x720'] + ['play %dx%d' % s for s in PLAY_SIZES] + ['waits 375x667']
             + ['graph %dx%d' % s for s in reversed(PLAY_SIZES)] + ['pens 1280x720', 'still 1280x720'] + fit_units() + start_units())
    if args.selftest:
        units = []
    mine = shard.pick(units + ['plant: ' + p[0] for p in PLANTS])
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    html = open(GAME, encoding='utf-8').read()
    out = []
    run = [u for u in units if u in mine]
    info = check(html, out, run, shard) if run else {}
    if 'bank' in info:
        print('%s: %d items, the contract\'s hash and counts; every question differentiated or integrated in sympy; every check option, decoy, TeX string and working line recomputed from the item\'s own terms, read back and held equal to its side; every pair of curves readable on its window; %d start-screen pairs; ERR_STAGES, LINES and equal-value options checked' % (SLUG, info['bank'], info.get('show', 0)))
    if 'katex' in info:
        print('%s: %d different TeX strings rendered by KaTeX without an error' % (SLUG, info['katex']))
    for size in info.get('played', []):
        print('%s: %d runs played to the end at %dx%d (nine stages, with the table and in Pro; right and wrong marked and waiting on Next, each wrong option\'s own line, working and table rows, the graph before and after; in stages 6 to 9 the check step before Next, never scored)' % (SLUG, len(MODES), size[0], size[1]))
    if 'waits' in info:
        print('%s: a right answer and a wrong one each waited 30 s of the page\'s time at %dx%d, then moved on at Enter or Space' % ((SLUG,) + info['waits']))
    for size, n, worst in info.get('graphs', []):
        print('%s: %d graphs read back at %dx%d (the function, then the function and the gradient function; in stages 6 to 9 the question, then the integral with C = 0); the farthest point from its curve: %.2f px' % (SLUG, n, size[0], size[1], worst))
    if 'pens' in info:
        print('%s: the start screen\'s pens read %d times while drawing, at the same x each time; drawn in %.1f s, left %.1f s; hidden tab, third pair and the loop checked' % ((SLUG,) + info['pens']))
    if 'still' in info:
        print('%s: with reduced motion the first pair is finished and still, and a gradient function is drawn at once' % SLUG)
    for size, mode, n, worst, tight, grew in info.get('fit', []):
        print('%s: %d asking, right and wrong screens at %dx%d (%s); the least room under Next: %s; the working\'s closest lines: %s%s' % (
            SLUG, n, size[0], size[1], mode, ('%d px (%s, %s)' % worst) if worst else 'none measured',
            ('%.2f em (%s)' % tight) if tight else 'none measured',
            ('; the graph\'s box at least %.2f times the area it had' % grew) if grew is not None else ''))
    for size, mode, art, last, fold in info.get('start', []):
        print('%s: the start screen at %dx%d (%s): the picture %.0f px wide from %d to %d px; the last stage button ends at %d px, the fold is at %d px' % (SLUG, size[0], size[1], mode, art[2], art[0], art[1], last, fold))
    ok = selftest(html, [p for p in PLANTS if 'plant: ' + p[0] in mine], shard)
    for f in out[:80]:
        print('FAIL  ' + f)
    if len(out) > 80:
        print('FAIL  ... and %d more' % (len(out) - 80))
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if out or not ok else 'PASS')
    return 1 if out or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
