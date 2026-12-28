#!/usr/bin/env python3
# ci-shards: Maffs It, Then Plot It, Bruv (every item of the four stages recomputed from its own printed formula with exact fractions: every table value, every read-off answer and its interval, every named slip; the page played at 375 and 1366 px: the table typed on the keypad, the points tapped on the grid, the curve read back from plot.js; fault-injection self-test) | | 2
# ci-deps: games/maffs-it-then-plot-it-bruv/ schools/assets/plot-it-gen.js schools/assets/plot.js
r"""Independent verification for Maffs It, Then Plot It, Bruv (games/maffs-it-then-plot-it-bruv/), contract MAFFS-IT-PLOT-IT
(22 Dec 2026). SR-30: checked from its first PR.

WHAT THIS DOES NOT TRUST
-------------------------------------------------------------------------------
Every item comes from schools/assets/plot-it-gen.js (the bank-first source, canon 8.2.1). This script loads that file in the
page, asks it for each stage's bank, and works everything out again from the item's PRINTED formula (item.eq, TeX), read by a
reader of its own into exact Fractions, never from the generator's parameters (item.fn):

  Table     every y is the formula's value at its x, a whole number; 7 values in Stages 1, 2 (and most of 4), 5 or more in
            every item; 2 or 3 y-values given, never the whole table; every point inside the window the graph is drawn in.
  Read-off  the one question read from the graph is answered again from the formula: y at an x, the x where y has a value
            (only where that x is the only answer in the window), the y-intercept, the smaller root, the turning point's x
            or y, the greatest height and when. The accepted interval is the answer plus and minus the stored half-width, at
            most half a small square (0.5), and holds the true value; the marks drawn for the answer (the dashed legs and the
            ring) are on the curve and on the axes.
  Slips     the values each named slip gives in every cell, worked out here from the formula's coefficients: (-2)^2 taken as
            -4, -x^2 taken as (-x)^2, the sign lost on m times a negative x, a negative cube, k over x with its sign lost;
            the line for each slip names the working on the cell's own numbers.
  Bank      48 or more items a stage, no item twice, a session of 6 never repeats a formula and is easiest first.
  Page      one full round of every stage at 375 x 667 on the touch keypad (the table typed on the keys, each point tapped on
            the grid and snapped, the curve read back) and at 1366 x 768; a right answer marked for each step, a wrong table
            cell its slip, a wrong point its column (a point as (y, x), a point one square out), a wrong read-off the guides
            and the answer; one question_answered a step with its question_id, level and mode, one game_completed, one board
            entry a round (stage-1..stage-4); the curve drawn only at the read-off step, through every table point; no
            sideways scroll; a grid square never under 22 px across at 375 px in every item of every bank, the graph scrolling
            instead; every control at least 44 px.
  Self-test planted faults, each caught: a slip's value or line missing, the read-off interval missing the true value, a
            read-off answer wrong, a point checked against the wrong thing, a wrong table cell accepted, a wrong read-off
            accepted, a mark for a wrong step, the curve drawn early, a tap not snapped, the question_id dropped, the board lost,
            the grid squeezed.

    python scripts/verify-maffs-it-then-plot-it-bruv.py             # everything
    python scripts/verify-maffs-it-then-plot-it-bruv.py --selftest  # the planted faults only
"""
import argparse
import contextlib
import json
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SLUG = 'maffs-it-then-plot-it-bruv'
GAME = ROOT / 'games' / SLUG / 'index.html'
GEN = ROOT / 'schools' / 'assets' / 'plot-it-gen.js'
PHONE, DESK = (375, 667), (1366, 768)
MIN_PX = 22
FLOORS = {1: 48, 2: 48, 3: 48, 4: 48}


# ---------------------------------------------------------------- the formula, read here
def reader(eq, xv):
    """The right-hand side of a TeX formula as a function of x, in exact fractions (\\frac, ^, juxtaposition)."""
    rhs = eq.split('=', 1)[1].strip()
    rhs = re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}', r'((\1)/(\2))', rhs)
    rhs = rhs.replace('^', '**')
    rhs = re.sub(r'(\d+(?:\.\d+)?)', r"F('\1')", rhs)
    rhs = re.sub(r"(\)|'\))\s*(%s|\()" % re.escape(xv), r'\1*\2', rhs)
    rhs = re.sub(r"(F\('[\d.]+'\))\s*(%s)" % re.escape(xv), r'\1*\2', rhs)
    code = compile(rhs, '<eq>', 'eval')

    def f(x):
        return eval(code, {'__builtins__': {}}, {'F': Fr, xv: Fr(x)})
    return f


def whole(v):
    return v.denominator == 1


def num(n):
    n = Fr(n)
    return ('\u2212' if n < 0 else '') + (str(abs(n.numerator)) if n.denominator == 1 else str(float(abs(n))))


def solutions(f, win, v):
    """x on a grid of a quarter inside the window with f(x) = v (x = 0 skipped where f is undefined there)."""
    out = []
    x = Fr(win['x'][0])
    while x <= win['x'][1]:
        try:
            if f(x) == v:
                out.append(x)
        except ZeroDivisionError:
            pass
        x += Fr(1, 4)
    return out


def quad(f):
    c = f(0)
    a = (f(1) + f(-1)) / 2 - c
    b = (f(1) - f(-1)) / 2
    return a, b, c


def number_in(ask):
    ask = ask.replace('\u00a3', '').replace('\u20ac', '')
    m = re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?', ask.replace('\u00a7', ' '))
    return Fr(m[0]) if m else None


def expected_ro(it, f):
    """(answer, geo) for the item's read-off, from its printed question; None for the choice question."""
    ro, k, ask, win = it['ro'], it['ro']['kind'], it['ro']['ask'], it['win']
    if k == 'choice':
        return None
    n = number_in(ask.split('?')[0]) if k in ('yat', 'xat', 'half', 'hat') else None
    if k in ('yat', 'half', 'hat'):
        return f(n), (n, f(n)), 'legs'
    if k == 'xat':
        # the question gives y; the x is the table's one where the curve has that value, and the only one in the window
        sol = solutions(f, win, n)
        return (sol[0], (sol[0], n), 'legs') if len(sol) == 1 else ('ambiguous: %s' % [str(s) for s in sol], None, None)
    if k == 'yint':
        return f(0), (Fr(0), f(0)), 'pt'
    if k == 'roots':
        r = solutions(f, win, 0)
        return min(r), (min(r), Fr(0)), 'pt'
    a, b, c = quad(f)
    tx = -b / (2 * a)
    if k in ('tp', 'tmax'):
        return tx, (tx, f(tx)), 'pt'
    if k in ('tpy', 'top'):
        return f(tx), (tx, f(tx)), 'pt'
    return 'unknown kind %s' % k, None, None


def scale_of(it):
    return tuple(it.get('sc') or (1, 1))


RO_AXIS = {'yat': 1, 'hat': 1, 'half': 1, 'yint': 1, 'tpy': 1, 'top': 1, 'xat': 0, 'roots': 0, 'tmax': 0}

# the crossings within two squares of each table point of a scaled item, with what the page's marking says of each
TAP_JS = """() => { const out = {}; for (let s = 1; s <= 4; s++) for (const it of MaffsPlotIt.bank(s)) { if (!it.sc) continue;
    const [gx, gy] = it.sc; out[it.key] = it.xs.map((x, i) => { const y = it.ys[i], rows = [];
      for (let a = -2; a <= 2; a++) for (let b = -3; b <= 3; b++) { const p = [x + a * gx, (Math.floor(y / gy) + b) * gy];
        rows.push([p[0], p[1], MaffsPlotIt.tapOk(it, x, y, p), MaffsPlotIt.tapSlip(it, x, y, p)]); }
      return rows; }); } return out; }"""


def accepted(x, y, sc):
    """The crossings within half a square of the true point on both axes (half way: both lines)."""
    gx, gy = sc
    out = set()
    for a in range(math.floor(Fr(x) / gx) - 1, math.ceil(Fr(x) / gx) + 2):
        for b in range(math.floor(Fr(y) / gy) - 1, math.ceil(Fr(y) / gy) + 2):
            if abs(a * gx - Fr(x)) <= Fr(gx, 2) and abs(b * gy - Fr(y)) <= Fr(gy, 2):
                out.add((a * gx, b * gy))
    return out


def check_scales(data, taps, out):
    """PLOT-SCALE: each scaled item's scale, grid and accepted crossings, worked out here from its formula."""
    n = 0
    for st in ('1', '2', '3', '4'):
        for rec in data[st]:
            it = rec['item']
            sc = scale_of(it)
            if 'sc' not in it:
                continue
            n += 1
            tag, (gx, gy) = it['key'], sc
            if st in ('1', '2'):
                out.append('%s: Stages 1 and 2 keep 1 a square' % tag)
            if gx not in (1, 2, 5, 10, 20, 50) or gy not in (1, 2, 5, 10, 20, 50):
                out.append('%s: the scale %s is not 1, 2, 5, 10, 20 or 50' % (tag, sc))
                continue
            win = it['win']
            if any(v % gx for v in win['x']) or any(v % gy for v in win['y']) or any(x % gx for x in it['xs']):
                out.append('%s: the window %s or a table x is not on a grid line at %s' % (tag, win, sc))
            f = reader(it['eq'], it['xv'])
            ys = [f(x) for x in it['xs']]
            for k in range(1, len(ys)):
                if ys[k] != ys[k - 1] and math.floor(ys[k] / gy + Fr(1, 2)) == math.floor(ys[k - 1] / gy + Fr(1, 2)):
                    out.append('%s: two neighbouring points, y = %s and %s, go on the same grid line at %s a square' % (tag, ys[k - 1], ys[k], gy))
                    break
            for i, (x, y) in enumerate(zip(it['xs'], ys)):
                want = accepted(x, y, sc)
                rows = taps[tag][i]
                got = {(r[0], r[1]) for r in rows if r[2]}
                if got != want:
                    out.append('%s: at x = %s the page accepts %s, within half a square are %s' % (tag, x, sorted(got), sorted(want)))
                    break
                bad = None
                for px, py, ok, slip in rows:
                    if (px, py) in want:
                        exp = ''
                    elif x != y and (px, py) in accepted(y, x, sc):
                        exp = 'swapped'
                    elif any(Fr(abs(px - a), gx) + Fr(abs(py - b), gy) == 1 for a, b in want):
                        exp = 'square'
                    else:
                        exp = ''
                    if slip != exp:
                        bad = '%s: the crossing (%s, %s) for (%s, %s) is named %r, it should be %r' % (tag, px, py, x, y, slip, exp)
                if bad:
                    out.append(bad)
                    break
    return n


# ---------------------------------------------------------------- the page
def open_page(pw, base, html, gen, size, aa=False, still=True):
    br = pw.chromium.launch()
    touch = size[0] <= 600
    ctx = br.new_context(viewport={'width': size[0], 'height': size[1]}, has_touch=touch, is_mobile=touch,
                         reduced_motion='reduce' if still else 'no-preference')
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
    bc.offline(ctx, base)
    page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
    ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
        status=200, content_type='text/html; charset=utf-8', body=html))
    ctx.route(lambda url: url.split('?')[0].endswith('/schools/assets/plot-it-gen.js'), lambda route: route.fulfill(
        status=200, content_type='application/javascript; charset=utf-8', body=gen))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=30000)
    page.wait_for_function('!!window.MPI && !!MPI.ui', timeout=15000)
    page.evaluate("""async () => { window.__ev = []; window.__sub = [];
        window.mfg = (n, p) => { window.__ev.push([n, p]); };
        window.MaffsLeaderboard = window.MaffsLeaderboard || {};
        MaffsLeaderboard.submitScore = (g, l, s, n) => { window.__sub.push([g, l, s, n]); return Promise.resolve(); };
        if (document.fonts && document.fonts.ready) await document.fonts.ready; }""")
    if aa:
        page.evaluate("document.getElementById('a11yToggle').click()")
    return br, page, errors


# ---------------------------------------------------------------- the bank
SLIP_JS = """() => { const out = {}; for (let s = 1; s <= 4; s++) out[s] = MaffsPlotIt.bank(s).map(it =>
    ({item: it, slips: it.xs.map((x, i) => MaffsPlotIt.cellSlips(it, i))})); return out; }"""
SESSION_JS = """() => { const out = []; for (let s = 1; s <= 4; s++) for (let seed = 1; seed <= 25; seed++)
    out.push([s, seed, MaffsPlotIt.session(s, seed, 6).map(i => [i.fkey, i.difficulty, i.key])]); return out; }"""


def expected_slips(co, den, x, right):
    """{value: name} for the slips a table cell can show, worked out here from the formula's coefficients."""
    c0, c1, c2, c3 = (list(co) + [0, 0, 0, 0])[:4]
    out = {}

    def put(v, name):
        v = Fr(v) / den
        if v != right and v.denominator == 1:
            out[int(v)] = name
    if x < 0 and c2 > 0:
        put(c0 + c1 * x - c2 * x * x + c3 * x ** 3, 'neg-square')
    if c2 < 0:
        put(c0 + c1 * x + abs(c2) * x * x + c3 * x ** 3, 'minus-square')
    if x < 0 and c1 and not c2 and not c3:
        put(c0 + c1 * abs(x), 'lost-sign')
    if x < 0 and c3:
        put(c0 + c1 * x + c2 * x * x - c3 * x ** 3, 'neg-cube')
    return out


def check_bank(page, out, info):
    data = page.evaluate(SLIP_JS)
    n_items = n_slips = 0
    for st in ('1', '2', '3', '4'):
        items = data[st]
        if len(items) < FLOORS[int(st)]:
            out.append('stage %s: %d items, at least %d are needed' % (st, len(items), FLOORS[int(st)]))
        seen = set()
        for rec in items:
            it, slips = rec['item'], rec['slips']
            tag = it['key']
            n_items += 1
            ident = (it['eq'], tuple(it['xs']), it['ro']['ask'])
            if ident in seen:
                out.append('%s: the item (%s, %s) is in the bank twice' % (tag, it['eq'], it['ro']['ask'][:40]))
            seen.add(ident)
            try:
                f = reader(it['eq'], it['xv'])
                ys = [f(x) for x in it['xs']]
            except Exception as e:  # noqa: BLE001
                out.append('%s: the formula %r cannot be read here: %s' % (tag, it['eq'], e))
                continue
            if any(not whole(y) for y in ys) or [int(y) for y in ys] != it['ys']:
                out.append('%s: the table %s is not the values of %s, which are %s' % (tag, it['ys'], it['eq'], [str(y) for y in ys]))
                continue
            need = 7 if int(st) in (1, 2) else 5
            if len(it['xs']) < need:
                out.append('%s: %d table values, at least %d are needed in stage %s' % (tag, len(it['xs']), need, st))
            if not (2 <= len(it['given']) <= 3) or len(set(it['given'])) != len(it['given']) or max(it['given']) >= len(it['xs']):
                out.append('%s: given %s is not 2 or 3 distinct columns of the table' % (tag, it['given']))
            win = it['win']
            for x, y in zip(it['xs'], it['ys']):
                if not (win['x'][0] <= x <= win['x'][1] and win['y'][0] <= y <= win['y'][1]):
                    out.append('%s: the point (%s, %s) is outside the window %s' % (tag, x, y, win))
            ro = it['ro']
            if ro['kind'] != 'choice':
                got = expected_ro(it, f)
                if isinstance(got[0], str):
                    out.append('%s: read-off %s: %s' % (tag, ro['kind'], got[0]))
                else:
                    ans, pt, geo = got
                    if Fr(str(ro['ans'])) != ans:
                        out.append('%s: the read-off answer is %s, the formula gives %s (%s)' % (tag, ro['ans'], ans, ro['ask']))
                    tol = Fr(str(ro['tol']))
                    half = Fr(scale_of(it)[RO_AXIS.get(ro['kind'], 0)], 2)
                    if ('sc' in it and ro['kind'] != 'tp' and tol != half) or not (0 < tol <= max(half, Fr(1, 2))) or Fr(str(ro['lo'])) != ans - tol or Fr(str(ro['hi'])) != ans + tol:
                        out.append('%s: the interval [%s, %s] is not the answer %s plus and minus half a square (%s)' % (tag, ro['lo'], ro['hi'], ans, tol))
                    if not (Fr(str(ro['lo'])) <= ans <= Fr(str(ro['hi']))):
                        out.append('%s: the interval [%s, %s] misses the true value %s' % (tag, ro['lo'], ro['hi'], ans))
                    g = ro['geo']
                    if not g or Fr(str(g['pt'][0])) != pt[0] or Fr(str(g['pt'][1])) != pt[1]:
                        out.append('%s: the answer mark is at %s, the answer is at (%s, %s)' % (tag, g and g['pt'], pt[0], pt[1]))
                    elif geo == 'legs' and len(g['legs']) != 2:
                        out.append('%s: a read at a point needs its two legs, the item has %d' % (tag, len(g['legs'])))
                    for leg in (g['legs'] if g else []):
                        (ax, ay), (bx, by) = leg
                        if not ((ax == bx and Fr(str(ay)) == 0) or (ay == by and Fr(str(ax)) == 0)) or (Fr(str(bx)), Fr(str(by))) != pt:
                            out.append('%s: the leg %s does not run from an axis to the answer (%s, %s)' % (tag, leg, pt[0], pt[1]))
            else:
                texts = ro['options']
                if ro['right'] != 0 or 'never touches' not in texts[0] or len(texts) != 3 or '/x' in it['eq']:
                    if 'frac' not in it['eq']:
                        out.append('%s: a choice read-off only on k over x' % tag)
            # slips
            exp = {}
            if it['fn']['t'] == 'poly':
                for i, x in enumerate(it['xs']):
                    exp[i] = expected_slips(it['fn']['co'], it['fn']['den'], x, it['ys'][i])
            else:
                for i, x in enumerate(it['xs']):
                    exp[i] = {-it['ys'][i]: 'rec-sign'} if it['ys'][i] != 0 else {}
            for i, x in enumerate(it['xs']):
                got = {int(s['v']): s['name'] for s in slips[i]}
                if got != exp[i]:
                    out.append('%s: the slips in the column x = %s are %s, the formula gives %s' % (tag, x, got, exp[i]))
                for s in slips[i]:
                    n_slips += 1
                    line = s['line']
                    if s['name'] == 'neg-square' and not ('(%s)\u00b2 = %d' % (num(x), x * x) in line):
                        out.append('%s: the line for the square of a negative does not work on x = %s: %r' % (tag, x, line))
                    if s['name'] in ('minus-square',) and not ('%d' % (x * x) in line):
                        out.append('%s: the line for the minus sign on x squared does not give %d: %r' % (tag, x * x, line))
                    if s['name'] == 'lost-sign' and not ('(%s) = %s' % (num(x), num(it['fn']['co'][1] * x)) in line):
                        out.append('%s: the line for the lost sign does not work on x = %s: %r' % (tag, x, line))
    for st, seed, sess in page.evaluate(SESSION_JS):
        fk = [s[0] for s in sess]
        if len(sess) != 6 or len(set(fk)) != 6 or [s[1] for s in sess] != sorted(s[1] for s in sess):
            out.append('stage %d seed %d: a session of %d with %d formulas, easiest first: %s' % (st, seed, len(sess), len(set(fk)), [s[1] for s in sess]))
            break
    info['scaled'] = check_scales(data, page.evaluate(TAP_JS), out)
    info['bank'] = (n_items, n_slips)


# ---------------------------------------------------------------- the page: units
def to_xy(p, win, box):
    return win[0] + (p[0] - box[0]) / box[2] * (win[1] - win[0]), win[3] - (p[1] - box[1]) / box[3] * (win[3] - win[2])


READ_JS = """() => { const s = document.querySelector('#figPlot svg'); if (!s) return null;
  const q = (sel) => Array.from(s.querySelectorAll(sel));
  const box = (s.querySelector('[data-box]') || {getAttribute: () => null}).getAttribute('data-box');
  const w = (s.querySelector('[data-x0]') || {getAttribute: () => null});
  return { box: box && box.split(' ').map(Number), win: ['data-x0', 'data-x1', 'data-y0', 'data-y1'].map(a => w.getAttribute(a) == null ? null : Number(w.getAttribute(a))),
    curves: q('.maffs-plot-curve').map(c => ({id: c.getAttribute('data-curve'), d: c.getAttribute('d'), progress: Number(c.getAttribute('data-progress'))})),
    points: q('.maffs-plot-point').map(c => ({id: c.getAttribute('data-point'), cx: Number(c.getAttribute('cx')), cy: Number(c.getAttribute('cy')), hollow: c.getAttribute('fill') === 'none' || c.classList.contains('hollow')})),
    segs: q('.maffs-plot-seg').map(c => ({id: c.getAttribute('data-segment'), x1: Number(c.getAttribute('x1')), y1: Number(c.getAttribute('y1')), x2: Number(c.getAttribute('x2')), y2: Number(c.getAttribute('y2'))})) }; }"""


def read_plot(page):
    return page.evaluate(READ_JS)


def to_graph(pl, cx, cy):
    b = pl['box']
    x0, x1, y0, y1 = pl['win']
    return x0 + (cx - b[0]) / b[2] * (x1 - x0), y1 - (cy - b[1]) / b[3] * (y1 - y0)


def curve_samples(pl, cid):
    for c in pl['curves']:
        if c['id'] == cid:
            nums = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', c['d'] or '')]
            return [to_graph(pl, nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)], c['progress']
    return [], 0


def seg_dist(p, a, b):
    """The distance from point p to the segment ab (the drawn line is a polyline between its samples)."""
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax, by - ay
    t = 0.0 if dx == dy == 0 else max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - (ax + t * dx), p[1] - (ay + t * dy))


def wait_ready(page):
    page.wait_for_function("MPI.ui.state() === 'asking'", timeout=8000)
    page.wait_for_function("!MaffsLock.isFresh(document.getElementById('answer'))", timeout=8000)


def type_keys(page, cell, text):
    """The table cell typed on the touch keypad as a player does: tap the box, Clear, the minus key, the digits."""
    page.tap('input.cell[data-i="%d"]' % cell)
    page.tap('#kpHolder .maffs-keypad-key[data-act="clear"]')
    if text.startswith('-'):
        page.tap('#kpHolder .maffs-keypad-key[data-act="minus"]')
        text = text[1:]
    for ch in text:
        page.tap('#kpHolder .maffs-keypad-key[data-val="%s"]' % ch)


def tap_crossing(page, x, y, off=(0.0, 0.0), touch=True):
    """Tap the grid at (x + off) and (y + off), in graph units, scrolling the graph to it first."""
    xy = page.evaluate("""([x, y, ox, oy]) => { const sc = document.getElementById('figScroll'), svg = document.querySelector('#figPlot svg');
        const cr = svg.querySelector('clipPath rect'), pl = ['x', 'y', 'width', 'height'].map(a => +cr.getAttribute(a)), vbw = svg.viewBox.baseVal.width, vbh = svg.viewBox.baseVal.height; const wa = ['data-x0', 'data-x1', 'data-y0', 'data-y1']; 
        const w = (MPI.ui.question().win); const vx = pl[0] + (x + ox - w.x[0]) / (w.x[1] - w.x[0]) * pl[2], vy = pl[1] + (w.y[1] - (y + oy)) / (w.y[1] - w.y[0]) * pl[3];
        const r0 = svg.getBoundingClientRect(); const sx = r0.width / vbw, sy = r0.height / vbh;
        const target = {left: vx * sx - sc.clientWidth / 2, top: vy * sy - sc.clientHeight / 2};
        sc.scrollLeft = Math.max(0, target.left); sc.scrollTop = Math.max(0, target.top);
        sc.scrollIntoView({block: 'center'});
        const r = svg.getBoundingClientRect(); return [r.left + vx * r.width / vbw, r.top + vy * r.height / vbh]; }""", [x, y, off[0], off[1]])
    if touch:
        page.touchscreen.tap(xy[0], xy[1])
    else:
        page.mouse.click(xy[0], xy[1])


def overflow(page):
    return page.evaluate("document.documentElement.scrollWidth - window.innerWidth")


def targets_ok(page, where, out):
    """Every control on screen at least 44 px each way (the table's boxes, Check, Next, the options)."""
    bad = page.evaluate("""() => Array.from(document.querySelectorAll('#answer button, #answer input.cell, #feedback button, .opt')).filter(e => e.offsetParent !== null)
        .map(e => [e.id || e.className, e.getBoundingClientRect()]).filter(([n, r]) => r.width < 43.5 || r.height < 43.5).map(([n, r]) => n + ' ' + Math.round(r.width) + 'x' + Math.round(r.height))""")
    if bad:
        out.append('%s: controls under 44 px: %s' % (where, bad[:4]))


def play(page, errs, size, stages, out, info, touch, aa=False):
    where0 = '%dx%d%s' % (size[0], size[1], ' Aa' if aa else '')
    for st in stages:
        planned = []
        page.evaluate('window.__ev.length = 0; window.__sub.length = 0')
        page.evaluate('MPI.ui.start(%d)' % st)
        modes = {1: 'lines', 2: 'quadratics', 3: 'higher', 4: 'real-life'}
        for q in range(6):
            Q = page.evaluate('MPI.ui.question()')
            where = '%s stage %d question %d (%s)' % (where0, st, q + 1, Q['key'])
            win = Q['win']
            # ---- step 1: the table
            wait_ready(page)
            if overflow(page) > 0:
                out.append('%s: the page scrolls sideways at the table by %d px' % (where, overflow(page)))
            blanks = [i for i in range(len(Q['xs'])) if i not in Q['given']]
            if q == 0:
                targets_ok(page, where + ' table', out)
            wrong_mode = {1: 'slip', 2: 'offbyone'}.get(q, 'right')
            for i in blanks:
                v = Q['ys'][i]
                if wrong_mode in ('slip', 'offbyone') and i == blanks[0]:
                    slips = page.evaluate('([i]) => MaffsPlotIt.cellSlips(MPI.ui.question(), i)', [i])
                    if wrong_mode == 'slip' and slips:
                        v = slips[0]['v']
                    else:
                        v = v + 1
                        wrong_mode = 'offbyone'
                if touch and q == 0:
                    type_keys(page, i, str(v).replace('\u2212', '-'))
                else:
                    page.evaluate('([k, t]) => { const c = document.querySelectorAll("input.cell")[k]; c.value = t; c.dispatchEvent(new Event("input", {bubbles: true})); }', [blanks.index(i), str(v)])
            if page.evaluate('document.getElementById("checkBtn").disabled'):
                out.append('%s: Check is disabled with every blank filled' % where)
            page.evaluate('document.getElementById("checkBtn").click()')
            page.wait_for_function("['done', 'wrong'].includes(MPI.ui.state())", timeout=8000)
            st_now = page.evaluate('MPI.ui.state()')
            fb = page.inner_text('#feedback')
            if wrong_mode == 'right':
                if st_now != 'done' or not fb.startswith('Correct.'):
                    out.append('%s: a right table was %s: %r' % (where, st_now, fb[:60]))
            else:
                planned.append('table')
                if st_now != 'wrong':
                    out.append('%s: a wrong table cell (%s) was marked %s' % (where, wrong_mode, st_now))
                if wrong_mode == 'slip' and slips and slips[0]['line'] not in fb:
                    out.append('%s: the named slip %r is not shown after a wrong table: %r' % (where, slips[0]['name'], fb[:100]))
                if 'how it goes' not in fb.lower():
                    out.append('%s: no working after a wrong table' % where)
            go_next(page, st_now)
            # ---- step 2: the plot
            wait_ready(page)
            if overflow(page) > 0:
                out.append('%s: the page scrolls sideways at the plot by %d px' % (where, overflow(page)))
            pl = read_plot(page)
            if pl and pl['curves']:
                out.append('%s: the curve is drawn before the points are marked' % where)
            gx, gy = scale_of(Q)
            pts = [[x, int(math.floor(Fr(y, gy) + Fr(1, 2))) * gy] for x, y in zip(Q['xs'], Q['ys'])]   # the nearest crossings
            true_y = {x: y for x, y in zip(Q['xs'], Q['ys'])}
            plot_mode = {2: 'swapped', 3: 'out'}.get(q, 'right')
            if q == 0:
                targets_ok(page, where + ' plot', out)
            if plot_mode == 'swapped' and (gx, gy) != (1, 1):
                plot_mode = 'out'
            if plot_mode == 'swapped':
                cand = [p for p in pts if p[0] != p[1] and (p[1], p[0]) not in [tuple(r) for r in pts] and win['x'][0] <= p[1] <= win['x'][1] and win['y'][0] <= p[0] <= win['y'][1]]
                if not cand:
                    plot_mode = 'out'
            tapped = [list(p) for p in pts]
            lost = None
            if plot_mode == 'swapped':
                lost = cand[0]
                tapped[tapped.index(lost)] = [lost[1], lost[0]]
            elif plot_mode == 'out':
                lost = pts[len(pts) // 2]
                up = lost[1] + gy
                moved = [lost[0], up] if up <= win['y'][1] and (lost[0], up) not in accepted(lost[0], true_y[lost[0]], (gx, gy)) else [lost[0], lost[1] - gy]
                tapped[tapped.index(lost)] = moved
            offs = [(-0.3, 0.3), (0.3, -0.3), (0.0, 0.25), (-0.25, 0.0)]
            for k, p in enumerate(tapped):
                tap_crossing(page, p[0], p[1], (offs[k % 4][0] * gx, offs[k % 4][1] * gy) if q < 2 else (0, 0), touch)
            got = sorted(map(tuple, page.evaluate('MPI.ui.placed()')))
            if got != sorted(map(tuple, tapped)):
                out.append('%s: tapping %s placed %s: a tap is not snapped to the nearest crossing' % (where, sorted(map(tuple, tapped)), got))
                page.evaluate('([a]) => { MPI.ui.placed().forEach(p => MPI.ui.tap(p[0], p[1])); a.forEach(p => MPI.ui.tap(p[0], p[1])); }', [tapped])
            pl = read_plot(page)
            drawn = sorted((round(a, 2), round(b, 2)) for a, b in (to_graph(pl, p['cx'], p['cy']) for p in pl['points']))
            if drawn != sorted((float(a), float(b)) for a, b in tapped):
                out.append('%s: the points drawn %s are not the points tapped %s' % (where, drawn, sorted(map(tuple, tapped))))
            page.evaluate('document.getElementById("checkBtn").click()')
            page.wait_for_function("['done', 'wrong'].includes(MPI.ui.state())", timeout=8000)
            st_now = page.evaluate('MPI.ui.state()')
            fb = page.inner_text('#feedback')
            if plot_mode == 'right':
                if st_now != 'done':
                    out.append('%s: a right plot was %s' % (where, st_now))
            else:
                planned.append('plot')
                if st_now != 'wrong':
                    out.append('%s: a wrong plot (%s) was marked %s' % (where, plot_mode, st_now))
                shown = true_y[lost[0]] if (gx, gy) != (1, 1) else lost[1]
                if '(%s, %s)' % (num(lost[0]), num(shown)) not in fb:
                    out.append('%s: the column the wrong point belongs to, (%s, %s), is not named: %r' % (where, num(lost[0]), num(shown), fb[:140]))
                if plot_mode == 'swapped' and 'goes along first' not in fb:
                    out.append('%s: a point plotted as (y, x) is not named: %r' % (where, fb[:140]))
                if plot_mode == 'out' and 'one square out' not in fb:
                    out.append('%s: a point one square out is not named: %r' % (where, fb[:140]))
            pl = read_plot(page)
            if pl['curves']:
                out.append('%s: the curve is drawn before the read-off step' % where)
            go_next(page, st_now)
            # ---- step 3: the read-off
            wait_ready(page)
            if overflow(page) > 0:
                out.append('%s: the page scrolls sideways at the read-off by %d px' % (where, overflow(page)))
            try:
                page.wait_for_function("(() => { const c = document.querySelector('#figPlot .maffs-plot-curve'); return c && Number(c.getAttribute('data-progress')) >= 1; })()", timeout=6000)
            except Exception:  # noqa: BLE001
                out.append('%s: the curve is not drawn at the read-off' % where)
            pl = read_plot(page)
            samples, _ = curve_samples(pl, 'f')
            if samples:
                f = reader(Q['eq'], Q['xv'])
                for x, y in zip(Q['xs'], Q['ys']):
                    nearest = min(seg_dist((x, y), samples[k], samples[k + 1]) for k in range(len(samples) - 1))
                    if nearest > 0.03:
                        out.append('%s: the curve is %.2f from the table point (%s, %s)' % (where, nearest, x, y))
                        break
                bad = [(sx, sy) for sx, sy in samples if win['y'][0] - 0.01 <= sy <= win['y'][1] + 0.01 and abs(float(f(Fr(sx).limit_denominator(10 ** 6))) - sy) > 0.05] if Q['fn']['t'] == 'poly' else []
                if bad:
                    out.append('%s: the curve leaves y = f(x) at %s' % (where, bad[0]))
            ro = Q['ro']
            if q == 0:
                targets_ok(page, where + ' read', out)
            read_wrong = (q == 3)
            if ro['kind'] == 'choice':
                if page.evaluate('document.querySelectorAll(".opt").length') != 3:
                    out.append('%s: a choice question without three options' % where)
                page.evaluate('([v]) => document.querySelectorAll(".opt")[v].click()', [(ro['right'] + 1) % 3 if read_wrong else ro['right']])
            else:
                typed = ro['ans'] + max(3, 2 * ro['tol'] + 1) if read_wrong else ro['ans']   # outside the half square either side
                if not read_wrong and q % 2:
                    typed = ro['ans'] + ro['tol']          # the edge of the interval is right
                if not read_wrong and q == 4:
                    typed = ro['ans'] - ro['tol']
                page.evaluate('([t]) => { const c = document.getElementById("readBox"); c.value = t; c.dispatchEvent(new Event("input", {bubbles: true})); }', [str(typed)])
                page.evaluate('document.getElementById("checkBtn").click()')
            page.wait_for_function("['done', 'wrong'].includes(MPI.ui.state())", timeout=8000)
            st_now = page.evaluate('MPI.ui.state()')
            if read_wrong:
                planned.append('read')
                if st_now != 'wrong':
                    out.append('%s: a wrong read-off was marked %s' % (where, st_now))
                pl = read_plot(page)
                if ro.get('geo'):
                    if len(pl['segs']) != len(ro['geo']['legs']):
                        out.append('%s: %d guide legs drawn, %d expected' % (where, len(pl['segs']), len(ro['geo']['legs'])))
                    ring = [to_graph(pl, p['cx'], p['cy']) for p in pl['points'] if p['id'] == 'ans']
                    if not ring or abs(ring[0][0] - ro['geo']['pt'][0]) > 0.02 or abs(ring[0][1] - ro['geo']['pt'][1]) > 0.02:
                        out.append('%s: the answer ring is at %s, expected %s' % (where, ring, ro['geo']['pt']))
            elif st_now != 'done':
                out.append('%s: a right read-off (%s, interval %s to %s) was marked %s' % (where, typed if ro['kind'] != 'choice' else 'option', ro['lo'], ro['hi'], st_now))
            go_next(page, st_now)
        # ---- the round
        page.wait_for_selector('#results.active', timeout=8000)
        ev = page.evaluate('window.__ev')
        answered = [e for e in ev if e[0] == 'question_answered']
        if len(answered) != 18:
            out.append('%s stage %d: %d question_answered events, 18 expected (three steps, six questions)' % (where0, st, len(answered)))
        for n, p in answered:
            if not re.fullmatch(r's%d-\d{3}:(table|plot|read)' % st, str(p.get('question_id', ''))):
                out.append('%s stage %d: question_id %r is not <item>:<step>' % (where0, st, p.get('question_id')))
                break
            if p.get('level') not in ('ks3', 'gcse') or p.get('mode') != modes[st] or p.get('game_slug') != SLUG:
                out.append('%s stage %d: an event with level %r, mode %r, slug %r' % (where0, st, p.get('level'), p.get('mode'), p.get('game_slug')))
                break
        if sum(1 for _ in ev if _[0] == 'game_completed') != 1 or sum(1 for _ in ev if _[0] == 'game_started') != 1:
            out.append('%s stage %d: not one game_started and one game_completed' % (where0, st))
        right = sum(1 for e in answered if e[1].get('correct'))
        if right != 18 - len(planned):
            out.append('%s stage %d: %d steps right, %d expected (%d answered wrong on purpose: %s)' % (where0, st, right, 18 - len(planned), len(planned), planned))
        score = int(page.inner_text('#resScore'))
        if score != right:
            out.append('%s stage %d: the score %d is not the %d steps right' % (where0, st, score, right))
        sub = page.evaluate('window.__sub')
        if len(sub) != 1 or sub[0][0] != SLUG or sub[0][1] != 'stage-%d' % st or sub[0][2] != right:
            out.append('%s stage %d: board entries %s, one to stage-%d expected' % (where0, st, sub, st))
    info.setdefault('played', []).append(where0)
    out.extend('page error: %s' % e for e in errs if 'production host' not in e)


def play_scaled(page, size, out, info, touch):
    """One scaled item of each scale, at the plot step: the nearest crossings are right and the points are then drawn at
    their true places; the other line of a half-way value is right; a tap one full square out is refused."""
    items = page.evaluate("""() => { const seen = {}, out = []; for (let s = 3; s <= 4; s++) MaffsPlotIt.bank(s).forEach((it, i) => {
        if (it.sc && !seen[it.eq]) { seen[it.eq] = 1; out.push([s, i, it]); } }); return out; }""")
    moved_seen = half_seen = 0
    for st, idx, it in items:
        sc = scale_of(it)
        gx, gy = sc
        near = [[x, int(math.floor(Fr(y, gy) + Fr(1, 2))) * gy] for x, y in zip(it['xs'], it['ys'])]
        other = [[x, int(math.ceil(Fr(y, gy) - Fr(1, 2))) * gy] for x, y in zip(it['xs'], it['ys'])]
        far = [list(p) for p in near]
        k = len(far) // 2
        far[k][1] += gy if (far[k][0], far[k][1] + gy) not in accepted(it['xs'][k], it['ys'][k], sc) else -gy
        runs = [('nearest', near, True), ('one square out', far, False)]
        if other != near:
            runs.append(('the other line', other, True))
            half_seen += 1
        for what, pts, right in runs:
            where = '%dx%d %s (%s)' % (size[0], size[1], it['key'], what)
            page.evaluate('([s, i]) => MPI.ui.load(s, i, 1)', [st, idx])
            wait_ready(page)
            text = page.inner_text('#answer')
            if gy != 1 and 'Up: 1 square is' not in text:
                out.append('%s: the scale up is not said in words' % where)
            for n, p in enumerate(pts):
                tap_crossing(page, p[0], p[1], (0.3 * gx if n % 2 else -0.3 * gx, 0.0), touch)
            got = sorted(map(tuple, page.evaluate('MPI.ui.placed()')))
            if got != sorted(map(tuple, pts)):
                out.append('%s: tapping %s placed %s: a tap is not snapped to the nearest crossing' % (where, sorted(map(tuple, pts)), got))
                continue
            page.evaluate('document.getElementById("checkBtn").click()')
            page.wait_for_function("['done', 'wrong'].includes(MPI.ui.state())", timeout=8000)
            state = page.evaluate('MPI.ui.state()')
            fb = page.inner_text('#feedback')
            if (state == 'done') != right:
                out.append('%s: marked %s: %r' % (where, state, fb[:120]))
            if not right and 'one square out' not in fb:
                out.append('%s: a point one square out is not named: %r' % (where, fb[:140]))
            if right:
                pl = read_plot(page)
                drawn = sorted((round(a, 1), round(b, 1)) for a, b in (to_graph(pl, p['cx'], p['cy']) for p in pl['points'] if p['id'].startswith('c')))
                true = sorted((float(x), float(y)) for x, y in zip(it['xs'], it['ys']))
                if drawn != true:
                    out.append('%s: after marking the points are drawn at %s, their true places are %s' % (where, drawn[:4], true[:4]))
                if any(p[1] != y for p, y in zip(pts, it['ys'])):
                    moved_seen += 1
                    if not re.search(r'(under|over|half way between) the', fb):
                        out.append('%s: a point moved to its true place with no word why: %r' % (where, fb[:140]))
    if not items or not moved_seen or not half_seen:
        out.append('scaled: %d items, %d with a moved point, %d with a half-way value: the unit did not reach its cases' % (len(items), moved_seen, half_seen))
    info['scaled-play'] = len(items)


def go_next(page, st_now):
    if st_now == 'done':
        page.wait_for_function("!MaffsLock.isFresh(document.getElementById('nextBtn'))", timeout=8000)
        page.evaluate('document.getElementById("nextBtn").click()')
    else:
        page.wait_for_selector('.fb-next button:not([disabled])', timeout=8000)
        page.evaluate('document.querySelector(".fb-next button").click()')


SWEEP_JS = """() => { const out = [];
  for (let s = 1; s <= 4; s++) { const n = MaffsPlotIt.bank(s).length;
    for (let i = 0; i < n; i++) { MPI.ui.load(s, i, 1); const q = MPI.ui.question(), svg = document.querySelector('#figPlot svg');
      const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, gx = Array.from(svg.querySelectorAll('[data-grid="x"]')).map(l => +l.getAttribute('x1')), gy = Array.from(svg.querySelectorAll('[data-grid="y"]')).map(l => +l.getAttribute('y1'));
      out.push([q.key, r.width / vb.width * Math.abs(gx[1] - gx[0]), r.height / vb.height * Math.abs(gy[1] - gy[0]), document.documentElement.scrollWidth - window.innerWidth]); } }
  return out; }"""

# Every item at the plot step and the read step in a window the size of a laptop or a desktop: the picture does not scroll
# (the box that holds it, or the page sideways) and its grid squares are square.
FIT_JS = """() => { const out = []; const sc = document.getElementById('figScroll');
  for (let s = 1; s <= 4; s++) { const n = MaffsPlotIt.bank(s).length;
    for (const step of [0, 1, 2]) for (let i = 0; i < n; i++) { MPI.ui.load(s, i, step);
      if (document.getElementById('figure').getAttribute('data-state') === 'none') continue;
      const q = MPI.ui.question(), svg = document.querySelector('#figPlot svg');
      const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, gx = Array.from(svg.querySelectorAll('[data-grid="x"]')).map(l => +l.getAttribute('x1')), gy = Array.from(svg.querySelectorAll('[data-grid="y"]')).map(l => +l.getAttribute('y1'));
      out.push([q.key + ' step ' + (step + 1), r.width / vb.width * Math.abs(gx[1] - gx[0]), r.height / vb.height * Math.abs(gy[1] - gy[0]),
        sc.scrollWidth - sc.clientWidth, sc.scrollHeight - sc.clientHeight, document.documentElement.scrollWidth - window.innerWidth,
        r.bottom - window.innerHeight, document.getElementById('figKey').textContent]); } }
  return out; }"""

# Every item's table at the first step and, marked wrong, in the feedback: no cell cut off or out of view sideways, no scroll
# inside the table's wrapper, every box still 44 px.
TABLE_JS = """() => { const out = [];
  function look(where, key) { const wr = document.querySelector(where + ' .vt-wrap'); if (!wr) return;
    const bad = []; if (wr.scrollWidth > wr.clientWidth + 1) bad.push('scrolls sideways by ' + (wr.scrollWidth - wr.clientWidth));
    const wl = wr.getBoundingClientRect(); wr.querySelectorAll('th,td').forEach(c => { const r = c.getBoundingClientRect();
      if (r.right > window.innerWidth + 0.5 || r.left < -0.5 || r.right > wl.right + 0.5 || r.left < wl.left - 0.5) bad.push('a cell is cut off at ' + Math.round(r.right));
      const inp = c.querySelector('input.cell'); if (inp) { const ir = inp.getBoundingClientRect(); if (ir.width < 43.5 || ir.height < 43.5) bad.push('a box is ' + Math.round(ir.width) + ' x ' + Math.round(ir.height)); } });
    const want = MPI.ui.question().xs.length;
    if (wr.querySelectorAll('th:not(.rowh)').length !== want) bad.push('the table holds ' + wr.querySelectorAll('th:not(.rowh)').length + ' columns, not ' + want);
    if (bad.length) out.push([key + ' ' + where, bad[0]]); }
  for (let s = 1; s <= 4; s++) { const n = MaffsPlotIt.bank(s).length;
    for (let i = 0; i < n; i++) { MPI.ui.load(s, i, 0); const key = MPI.ui.question().key; look('#answer', key);
      MPI.ui.answer(false); look('#feedback', key); } }
  return out; }"""


def sweep(page, out, info):
    worst = 99
    for key, ux, uy, over in page.evaluate(SWEEP_JS):
        worst = min(worst, ux, uy)
        if min(ux, uy) < MIN_PX - 0.5:
            out.append('%s: a grid square is %.1f px across at 375 px, at least %d are needed' % (key, min(ux, uy), MIN_PX))
            break
        if over > 0:
            out.append('%s: the page scrolls sideways by %d px at the plot step at 375 px' % (key, over))
            break
    info['sweep'] = worst


def fit(page, size, out, info):
    worst = 999
    bad = 0
    for key, ux, uy, sw, sh, over, below, note in page.evaluate(FIT_JS):
        worst = min(worst, ux, uy)
        why = None
        if abs(ux - uy) > 0.6:
            why = 'its grid squares are %.1f px across and %.1f high' % (ux, uy)
        elif sw > 1 or sh > 1:
            why = 'the graph box scrolls (%d px sideways, %d px down)' % (sw, sh)
        elif over > 0:
            why = 'the page scrolls sideways by %d px' % over
        elif size[0] >= 1100 and below > 1:
            why = 'the picture runs %d px below the window' % below
        elif 'Scroll the graph' in note:
            why = 'it says "Scroll the graph" though nothing scrolls'
        if why:
            bad += 1
            if bad <= 3:
                out.append('%s at %dx%d: %s' % (key, size[0], size[1], why))
    info.setdefault('fit', []).append((size, worst))


def tables(page, size, out, info):
    for key_where, why in page.evaluate(TABLE_JS)[:3]:
        out.append('%s at %dx%d in Aa: %s' % (key_where, size[0], size[1], why))
    info.setdefault('tables', []).append(size)


def check(html, gen, units, out, sample=False):
    from playwright.sync_api import sync_playwright
    info = {}
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            for u in units:
                if u == 'bank':
                    br, page, errs = open_page(pw, base, html, gen, PHONE)
                    try:
                        check_bank(page, out, info)
                    finally:
                        br.close()
                elif u.startswith('fit ') or u.startswith('tables '):
                    size = tuple(int(v) for v in u.split()[1].split('x'))
                    br, page, errs = open_page(pw, base, html, gen, size, aa=u.endswith('Aa'))
                    try:
                        (fit if u.startswith('fit ') else tables)(page, size, out, info)
                    finally:
                        br.close()
                elif u.startswith('sweep'):
                    br, page, errs = open_page(pw, base, html, gen, PHONE)
                    try:
                        sweep(page, out, info)
                    finally:
                        br.close()
                elif u.startswith('scaled'):
                    br, page, errs = open_page(pw, base, html, gen, PHONE)
                    try:
                        play_scaled(page, PHONE, out, info, touch=True)
                    except Exception as e:  # noqa: BLE001
                        out.append('%s threw: %s' % (u, str(e).splitlines()[0][:220]))
                    finally:
                        br.close()
                elif u.startswith('play'):
                    size = PHONE if '375' in u else DESK
                    aa = u.endswith('Aa')
                    br, page, errs = open_page(pw, base, html, gen, size, aa=aa)
                    try:
                        play(page, errs, size, (1, 3) if sample else (1, 2, 3, 4) if not aa else (1, 4), out, info, touch=size[0] <= 600, aa=aa)
                    except Exception as e:  # noqa: BLE001
                        out.append('%s threw: %s' % (u, str(e).splitlines()[0][:220]))
                    finally:
                        br.close()
    finally:
        proc.terminate()
    return info


UNITS = ['bank', 'scaled 375x667', 'sweep 375x667', 'fit 1280x720', 'fit 1366x768', 'fit 1920x1080', 'fit 960x1040', 'tables 390x844 Aa', 'tables 360x780 Aa',
         'play 375x667', 'play 1366x768', 'play 375x667 Aa']

# (what, target, [(old, new)], the unit it needs, the pattern its finding must match)
PLANTS = [
    ('the square of a negative given no slip', 'gen',
     [("var v1 = (co[0] + co[1] * x - co[2] * x * x + (co[3] || 0) * x * x * x) / den;", "var v1 = (co[0] + co[1] * x + co[2] * x * x + (co[3] || 0) * x * x * x) / den;")],
     'bank', r'the slips in the column x = -\d are \{\}'),
    ('the minus on x squared kept as plus', 'gen',
     [("var v2 = (co[0] + co[1] * x + Math.abs(co[2]) * x * x + (co[3] || 0) * x * x * x) / den;", "var v2 = (co[0] + co[1] * x - Math.abs(co[2]) * x * x + (co[3] || 0) * x * x * x) / den;")],
     'bank', r'the slips in the column x = '),
    ('a lost sign that keeps its sign', 'gen',
     [("var v3 = (co[0] + co[1] * Math.abs(x)) / den;", "var v3 = (co[0] + co[1] * x) / den;")],
     'bank', r'the slips in the column x = '),
    ('k over x with its sign not lost', 'gen',
     [("add(Math.abs(right) * (right < 0 ? 1 : -1), 'rec-sign'", "add(right, 'rec-sign'")],
     'bank', r'the slips in the column x = '),
    ('the slip line naming the wrong square', 'gen',
     [("'A negative number squared is positive: (' + minus(x) + ')\\u00b2 = ' + (x * x) + ', not \\u2212' + (x * x) + '.'", "'A negative number squared is positive: (' + minus(x) + ')\\u00b2 = ' + (x * x + 1) + ', not \\u2212' + (x * x) + '.'")],
     'bank', r'the line for the square of a negative does not work on x = '),
    ('a read-off interval that misses the true value', 'gen',
     [("return { kind: kind, ask: ask, ans: ans, tol: tol, lo: ans - tol, hi: ans + tol,", "return { kind: kind, ask: ask, ans: ans, tol: tol, lo: ans + tol, hi: ans + 3 * tol,")],
     'bank', r'the interval \[.*\] is not the answer'),
    ('a read-off answer that is not the formula\'s', 'gen',
     [("'Where does the line cross the §y§-axis? Give the value of §y§.', c, 0.5, '', at(0, c))", "'Where does the line cross the §y§-axis? Give the value of §y§.', c + 1, 0.5, '', at(0, c))")],
     'bank', r'the read-off answer is .*, the formula gives'),
    ('a half-gradient constant printed as twice its value', 'gen',
     [("term = String(den === 2 ? a / 2 : a);", "term = String(a);")],
     'bank', r'the table .* is not the values of'),
    ('a table value that is not the formula\'s', 'gen',
     [("    if (ys.some(function (y) { return y === null; })) return null;", "    if (ys.some(function (y) { return y === null; })) return null;\n    if (spec.key === 's1-001') ys[2] = ys[2] + 1;")],
     'bank', r's1-001: the table .* is not the values of'),
    ('a wrong table cell accepted when one out', 'page',
     [("var idx = +c.dataset.i, r = A.exact(c.value, String(Q.ys[idx]));", "var idx = +c.dataset.i, r = A.exact(c.value, String(Q.ys[idx])); if (r === 'wrong' && Math.abs(A.parse(c.value) - Q.ys[idx]) === 1) r = 'correct';")],
     'play 375x667', r'a wrong table cell \(offbyone\) was marked done'),
    ('the swapped point not named', 'page',
     [("G.tapSlip(Q, m[0], m[1], e) === 'swapped'", "false")],
     'play 375x667', r'a point plotted as \(y, x\) is not named|is not named'),
    ('a point one square out not named', 'page',
     [("G.tapSlip(Q, m[0], m[1], e) === 'square'", "false")],
     'play 375x667', r'a point one square out is not named|is not named'),
    ('a wrong read-off accepted', 'page',
     [("ok = G.readOk(Q, x);", "ok = G.readOk(Q, x) || Math.abs(x - Q.ro.ans) <= 3.5;")],
     'play 375x667', r'a wrong read-off was marked done'),
    ('a mark for a wrong step', 'page',
     [("    addMark(ok);\n    guides();", "    addMark(true);\n    guides();")],
     'play 375x667', r'steps right, \d+ expected'),
    ('the curve drawn while the points are plotted', 'page',
     [("    $('figPlot').classList.add('tap');\n    plotClear();", "    $('figPlot').classList.add('tap');\n    plotClear();\n    plot.add('f', curveFn(), { tone: 1, label: '' });")],
     'play 375x667', r'the curve is drawn before the points are marked'),
    ('a tap not snapped to the nearest crossing', 'page',
     [("x = Math.round(gx / sc[0]) * sc[0], y = Math.round(gy / sc[1]) * sc[1];", "x = Math.floor(gx / sc[0]) * sc[0], y = Math.floor(gy / sc[1]) * sc[1];")],
     'play 375x667', r'is not snapped to the nearest crossing'),
    ('the question_id left out', 'page',
     [("question_id: qid(), ", "")],
     'play 375x667', r'question_id None is not'),
    ('no board entry', 'page',
     [("function boardOf(n) { return n >= 1 && n <= LAST ? 'stage-' + n : null; }", "function boardOf(n) { return null; }")],
     'play 375x667', r'board entries \[\], one to stage-'),
    ('the graph drawn without square squares', 'page',
     [("var o = { x: win.x, y: win.y, square: true,", "var o = { x: win.x, y: win.y,")],
     'fit 1280x720', r'grid squares are [\d.]+ px across and'),
    ('the picture not sized to the height left', 'page',
     [("availH = Math.max(240, Math.floor(toPage(window.innerHeight - top) - keyH - 28))", "availH = 99999")],
     'fit 1280x720', r'below the window|scrolls'),
    ('a table too wide left to scroll', 'page',
     [("    while (parts < cols.length && wrap.scrollWidth > wrap.clientWidth + 1) layout(++parts);", "")],
     'tables 360x780 Aa', r'scrolls sideways|cut off'),
    ('the grid squeezed below 22 px', 'page',
     [("var MIN_PX = 22;", "var MIN_PX = 6;")],
     'sweep 375x667', r'a grid square is \d+\.\d px across at 375 px'),
    ('a control under 44 px', 'page',
     [("input.cell{width:2.75rem;height:2.75rem;", "input.cell{width:2.75rem;height:1.9rem;")],
     'play 375x667', r'controls under 44 px'),
    ('a tap one full square out accepted', 'gen',
     [("Math.abs(p[1] - y) <= g[1] / 2 + 1e-9", "Math.abs(p[1] - y) <= g[1] + 1e-9")],
     'bank', r'the page accepts .*, within half a square are'),
    ('a tap half a square out refused', 'gen',
     [("Math.abs(p[1] - y) <= g[1] / 2 + 1e-9", "Math.abs(p[1] - y) < g[1] / 2 - 1e-9")],
     'bank', r'the page accepts .*, within half a square are'),
    ('two neighbouring points left on one grid line', 'gen',
     [("[1, 4, 5, 7].forEach(function (k) {", "[0, 1, 4, 5, 7].forEach(function (k) {"),
      ("Math.round(ys[i] / sc[1]) === Math.round(ys[i - 1] / sc[1]); })) return null;", "false; })) return null;")],
     'bank', r'go on the same grid line'),
    ('a point drawn at the tap and not at its true value', 'page',
     [("plot.point('c' + i, x, Q.ys[i], { tone: 1 });", "plot.point('c' + i, x, Math.round(Q.ys[i] / G.scale(Q)[1]) * G.scale(Q)[1], { tone: 1 });")],
     'scaled 375x667', r'their true places are'),
]


def selftest(html, gen, plants=None, shard=None):
    ok = True
    for what, target, edits, unit, want in (PLANTS if plants is None else plants):
        with (shard.unit('plant: ' + what) if shard is not None else contextlib.nullcontext()):
            h, g = html, gen
            try:
                for old, new in edits:
                    if target == 'gen':
                        g = pc.apply_plant(g, old, new, name=what)
                    else:
                        h = pc.apply_plant(h, old, new, name=what)
            except pc.StalePlant as e:
                print('  self-test %-62s *** %s ***' % (what, e))
                ok = False
                continue
            got, err = [], None
            try:
                check(h, g, [unit], got, sample=True)
            except Exception as e:  # noqa: BLE001
                err = e
            hit = [x for x in got if re.search(want, x)]
            caught = pc.is_caught(hit, err)
            print('  self-test %-62s %s' % (what, ('caught: ' + hit[0][:100]) if caught else '*** MISSED ***' + (' (other: %s)' % got[0][:90] if got else '') + (' (error: %s)' % err if err else '')))
            ok = caught and ok
    return ok


def main():
    ap = argparse.ArgumentParser()
    bc.shard_args(ap)
    ap.add_argument('--selftest', action='store_true', help='the planted faults only')
    args = ap.parse_args()
    shard = bc.Shard(__file__, args)
    units = [] if args.selftest else list(UNITS)
    mine = shard.pick(units + ['plant: ' + p[0] for p in PLANTS])
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    html = GAME.read_text(encoding='utf-8')
    gen = GEN.read_text(encoding='utf-8')
    out = []
    run = [u for u in units if u in mine]
    info = {}
    for u in run:
        with shard.unit(u):
            got = check(html, gen, [u], out)
            played = info.get('played', []) + got.pop('played', [])
            info.update(got)
            if played:
                info['played'] = played
    if 'bank' in info:
        print('%s: %d items of the four stages: every table value, read-off answer and interval, answer mark and named slip recomputed from the printed formula' % (SLUG, info['bank'][0]))
    if 'sweep' in info:
        print('%s: every item of every bank drawn at 375 x 667: the smallest grid square is %.1f px across (at least %d)' % (SLUG, info['sweep'], MIN_PX))
    for size, worst in info.get('fit', []):
        print('%s: every item at its plot and read steps at %dx%d: square grid squares (smallest %.1f px), no scrollbar on the graph or the page' % (SLUG, size[0], size[1], worst))
    for size in info.get('tables', []):
        print('%s: every item\'s table and its marked copy at %dx%d in Aa: no cell cut off, no scroll inside the table' % (SLUG, size[0], size[1]))
    for w in info.get('played', []):
        print('%s: a round of each stage played at %s (table typed, points tapped and snapped, curve read back, right and wrong marked)' % (SLUG, w))
    ok = selftest(html, gen, [p for p in PLANTS if 'plant: ' + p[0] in mine], shard)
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
