#!/usr/bin/env python3
# ci-shards: Bigger Bit banks (all six stages' 288 items recomputed from each item's own numbers with exact fractions and code that shares nothing with the generator: keys, slips, regions, quadratics, sessions; eight planted faults caught) | | 4
# ci-deps: schools/assets/inequality-gen.js schools/assets/inequality-line.js games/bigger-bit/index.html
"""Independent verification of the "But They've Got a Bigger Bit!" question banks (spec docs/history/bigger-bit-spec.md,
Project Claude, 28 Dec 2026). SR-30: checked from its first PR.

WHY THIS READS THE MODULE AND NOTHING ELSE OF ITS
-------------------------------------------------------------------------------
schools/assets/inequality-gen.js makes every item. This script asks Node for each stage's bank, then recomputes every
answer HERE from the item's own numbers (its printed TeX, parsed by a reader of this file's own; its coefficients, ends
and lines), with Fractions, never from the module's answers, and never by calling anything of its.

  Stage 1   16 symbol items (the phrase read here, its symbol chosen from the four) and 32 listing items (the integers in
            lo < x <= hi counted here; 3 to 7 of them; at least half cross zero; all four mixes of < and <= at the ends; the
            strip at least 2 past each end); every slip a different answer from the key.
  Stage 2   24 read and 24 draw items, half one-sided and half two-sided, the key an inequality whose own key string
            matches the item, the window at least 2 past each end, no slip equal to the key.
  Stage 3   48 items: the printed inequality parsed, solved, the sign flipped exactly when a negative was divided by; the
            value and symbol equal the item's; a test value strictly inside the answer and true in the printed inequality;
            16 with a negative x term; halves in at most 8; every slip different from the key; the negative route (add the
            x term to both sides) arrives at the same answer.
  Stage 4   48 items: the printed two-sided inequality parsed and solved; ends, symbols and the integers listed; at most 8
            with a negative x term; every slip different from the key.
  Stage 5   48 items (24 with two lines, 24 with three): each line parsed from its printed form and equal to the item's
            A, B, C; crossing the window; no three through one point; the window cut by the lines in exact arithmetic and
            every region (its sign pattern, polygon, area, whole-number point strictly inside and off every line) equal to
            the item's; the required region the one the inequalities pick; the origin NOT in the required region in at
            least 16 items; the points asked (on the line, in the window, different x), the "wrong region" tests
            (the point inside that region, the first line it breaks, the numbers on each side, the statement false).
  Stage 6   48 items: the printed quadratic parsed, its roots found here, the answer set equal to the quadratic's truth at
            every probe point (the roots, halves, midpoints), exactly one option the key and no other option equal to it;
            half between the roots, half outside; 8 with -x^2; a "one statement" option really empty.
  Sessions  8 items, no repeats, easiest first (bucket, then difficulty), from the bank, the same for the same seed.
  Plants    eight faults, each caught by the check named for it (SELFTEST below).

SHARED PARTS (the same run, in Chromium at 390 px)
  inequality-line.js   show mode draws each end open or filled, the bar or the arrow the inequality needs; draw mode: a tap
            places an end on the nearest integer, a tap on the circle (and the button) changes it, the arrow and second-end
            buttons finish it, the arrow keys and the two step buttons move it, Clear starts again; get() is the inequality
            drawn; every control and every circle's hit area is at least 44 px; matches() marks each end through
            MaffsNumberLine.placementCorrect (counted) and a circle or an end one out is wrong.
  plot.js shade        plot.shade() draws a polygon whose corners map back to the plot's own coordinates, with a pattern as
            well as a tone, a label, under the curves, clipped to the box; the same id redraws, remove() takes it away; a
            plot that never shades has none; curves still draw.

Usage: python scripts/verify-bigger-bit.py [--no-selftest]
"""
import argparse
import copy
import itertools
import json
import os
import re
import subprocess
import tempfile
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402


def timed(f):
    def g(*a, **k):
        t = time.time()
        r = f(*a, **k)
        if os.environ.get('VT'):
            print('   [%s %.0fs]' % (f.__name__, time.time() - t), file=sys.stderr)
        return r
    g.__name__ = f.__name__
    return g


from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(os.path.dirname(HERE), 'schools', 'assets', 'inequality-gen.js')

LOAD = r"""
require(%s);
const M = globalThis.MaffsInequality, out = {banks: {}, sessions: {}};
for (let s = 1; s <= 6; s++) {
  out.banks[s] = M.bank(s);
  out.sessions[s] = [];
  for (let seed = 1; seed <= 25; seed++) out.sessions[s].push({seed: seed, keys: M.session(s, seed).map(i => i.key), again: M.session(s, seed).map(i => i.key)});
}
out.stages = M.STAGES;
console.log(JSON.stringify(out));
"""


def load_banks():
    js = LOAD % json.dumps(GEN)
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        sys.exit('node could not load the generator: ' + r.stderr[:600])
    return json.loads(r.stdout)


# ---------------------------------------------------------------- readers of this file's own
REL = {'\\le': 'le', '\\ge': 'ge', '<': 'lt', '>': 'gt'}


def split_rel(s):
    parts = re.split(r'\s*(\\le|\\ge|<|>)\s*', s.strip())
    return parts[0::2], [REL[o] for o in parts[1::2]]


def lin_terms(s):
    """Terms of a linear expression in x and y: returns (cx, cy, const), Fractions."""
    s = s.replace(' ', '')
    cx = cy = k = F(0)
    for m in re.finditer(r'([+-]?)(\d*)([xy]?)', s):
        sign, dig, var = m.groups()
        if not (dig or var):
            continue
        v = F(int(dig)) if dig else F(1)
        if sign == '-':
            v = -v
        if var == 'x':
            cx += v
        elif var == 'y':
            cy += v
        else:
            k += v
    return cx, cy, k


def side_px(s):
    """a side of a one-variable inequality as (p, q): p x + q. Reads a(x + b) as a bracket."""
    m = re.fullmatch(r'\s*(\d+)\(x\s*([+-])\s*(\d+)\)\s*', s)
    if m:
        a, b = int(m.group(1)), int(m.group(3)) * (1 if m.group(2) == '+' else -1)
        return F(a), F(a * b)
    cx, cy, k = lin_terms(s)
    assert cy == 0, s
    return cx, k


def holds(rel, lhs, rhs):
    return {'lt': lhs < rhs, 'gt': lhs > rhs, 'le': lhs <= rhs, 'ge': lhs >= rhs}[rel]


def flip(rel):
    return {'lt': 'gt', 'gt': 'lt', 'le': 'ge', 'ge': 'le'}[rel]


def fr(pair):
    return F(pair[0], pair[1])


def ineq_pair(q):
    """an inequality in one variable (as the module writes it) as comparable plain data."""
    def end(e):
        return None if e is None else (fr(e['v']), bool(e['strict']))
    return (end(q.get('lo')), end(q.get('hi')))


def in_ineq(q, x):
    (lo, hi) = ineq_pair(q)
    if lo is not None and not (x > lo[0] if lo[1] else x >= lo[0]):
        return False
    if hi is not None and not (x < hi[0] if hi[1] else x <= hi[0]):
        return False
    return True


def ints_in(q):
    (lo, hi) = ineq_pair(q)
    return [x for x in range(int(lo[0]) - 1, int(hi[0]) + 2) if in_ineq(q, F(x))]


def ineq_key(q):
    lo, hi = ineq_pair(q)

    def f(v):
        return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)
    a = ('(' if lo[1] else '[') + f(lo[0]) if lo else '(-inf'
    b = f(hi[0]) + (')' if hi[1] else ']') if hi else '+inf)'
    return a + ',' + b


# ---------------------------------------------------------------- Stage 1
PHRASES = [('a minimum of', 'ge'), ('a maximum of', 'le'), ('no more than', 'le'), ('no less than', 'ge'), ('no fewer than', 'ge'),
           ('fewer than', 'lt'), ('more than', 'gt'), ('less than', 'lt'), ('at least', 'ge'), ('at most', 'le'), ('up to', 'le'),
           ('over', 'gt'), ('under', 'lt')]


def check_stage1(bank):
    fails = []
    sym = [i for i in bank if i['kind'] == 'symbol']
    lst = [i for i in bank if i['kind'] == 'list']
    if len(bank) != 48 or len(sym) != 16 or len(lst) != 32:
        fails.append('stage 1: %d items (%d symbol, %d listing): wanted 48 (16 and 32)' % (len(bank), len(sym), len(lst)))
    for it in sym:
        stem = it['stem']
        got = [(p, s) for p, s in PHRASES if re.search(r'\b' + p + r'\b', stem)]
        if not got:
            fails.append('stage 1 %s: no reading of the phrase in "%s"' % (it['key'], stem))
            continue
        want = max(got, key=lambda g: len(g[0]))[1]
        nums = [int(n) for n in re.findall(r'\d+', stem)]
        if it['answer']['sym'] != want:
            fails.append('stage 1 %s: the symbol is %s, the phrase "%s" means %s' % (it['key'], it['answer']['sym'], got[0][0], want))
        if it['n'] not in nums:
            fails.append('stage 1 %s: the number %s is not in the stem' % (it['key'], it['n']))
        if sorted(it['options']) != ['ge', 'gt', 'le', 'lt']:
            fails.append('stage 1 %s: the four symbols are not the options' % it['key'])
        sl = sorted(s['sym'] for s in it['slips'])
        if sl != sorted(s for s in ('lt', 'gt', 'le', 'ge') if s != want):
            fails.append('stage 1 %s: the slips are not the three other symbols' % it['key'])
        for s in it['slips']:
            if not s.get('why'):
                fails.append('stage 1 %s: a slip names no mistake' % it['key'])
    mixes, cross = set(), 0
    for it in lst:
        q = it['ineq']
        lo, hi = ineq_pair(q)
        if lo is None or hi is None:
            fails.append('stage 1 %s: a listing item needs two ends' % it['key'])
            continue
        mixes.add((lo[1], hi[1]))
        want = ints_in(q)
        if it['answer']['list'] != want:
            fails.append('stage 1 %s: the integers listed are %s, the inequality %s has %s' % (it['key'], it['answer']['list'], ineq_key(q), want))
        if not 3 <= len(want) <= 7:
            fails.append('stage 1 %s: %d integers (3 to 7 wanted)' % (it['key'], len(want)))
        if lo[0] < 0 < hi[0]:
            cross += 1
        if it['strip']['from'] > lo[0] - 2 or it['strip']['to'] < hi[0] + 2:
            fails.append('stage 1 %s: the strip does not run 2 past each end' % it['key'])
        for s in it['slips']:
            if s['list'] == want or not s.get('why'):
                fails.append('stage 1 %s: a slip equals the answer or names no mistake: %s' % (it['key'], s['list']))
    if len(mixes) != 4:
        fails.append('stage 1: the four mixes of < and <= at the ends are not all there (%s)' % sorted(mixes))
    if lst and cross * 2 < len(lst):
        fails.append('stage 1: only %d of %d listing items cross zero' % (cross, len(lst)))
    return fails


# ---------------------------------------------------------------- Stage 2
def check_stage2(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 2: %d items, 48 wanted' % len(bank))
    count = {}
    for it in bank:
        q = it['answer']['ineq']
        lo, hi = ineq_pair(q)
        sides = 'two' if lo and hi else 'one'
        count[(it['kind'], sides)] = count.get((it['kind'], sides), 0) + 1
        if sides != it['sides']:
            fails.append('stage 2 %s: sides %s, the inequality has %s' % (it['key'], it['sides'], sides))
        if it['key'] != 's2:%s:%s' % (it['kind'], ineq_key(q)):
            fails.append('stage 2 %s: the key string does not say the answer (%s)' % (it['key'], ineq_key(q)))
        ends = [e[0] for e in (lo, hi) if e]
        w0, w1 = it['window']
        if w0 > min(ends) - 2 or w1 < max(ends) + 2:
            fails.append('stage 2 %s: the line does not run 2 past each end' % it['key'])
        if lo and hi and not lo[0] < hi[0]:
            fails.append('stage 2 %s: ends out of order' % it['key'])
        fails += line_grid(it, 'stage 2', [fr(e[0]) if isinstance(e[0], list) else F(e[0]) for e in (lo, hi) if e])
        for s in it['slips']:
            if ineq_key(s['ineq']) == ineq_key(q) or not s.get('why'):
                fails.append('stage 2 %s: a slip equals the answer or names no mistake' % it['key'])
    for k in [('read', 'one'), ('read', 'two'), ('draw', 'one'), ('draw', 'two')]:
        if count.get(k) != 12:
            fails.append('stage 2: %s %s-sided items: %s (12 wanted)' % (k[0], k[1], count.get(k)))
    return fails


# ---------------------------------------------------------------- Stage 3
def solve_side(L, R, rel):
    k, m = L[0] - R[0], R[1] - L[1]
    return (flip(rel) if k < 0 else rel), m / k, k


def line_grid(it, label, ends):
    """The line an item is drawn on (the shared line's min, max and step): every end the student must draw sits on the
    item's step and inside its window, and the step is 0.5 only where an end is a half (MaffsInequalityLine takes 1 or 0.5)."""
    out = []
    step, win = it.get('step'), it.get('window')
    if step not in (1, 0.5) or not win or len(win) != 2:
        return ['%s %s: no step (1 or 0.5) and window for the line' % (label, it['key'])]
    for e in ends:
        e = F(e)
        if (e / F(step).limit_denominator(2)).denominator != 1:
            out.append('%s %s: the end %s is not on the line\'s step of %s' % (label, it['key'], e, step))
        if e < win[0] + 1 or e > win[1] - 1:
            out.append('%s %s: the end %s is not inside the line\'s window %s' % (label, it['key'], e, win))
    if (step == 0.5) != any(e.denominator != 1 for e in map(F, ends)):
        out.append('%s %s: the step is %s but the ends are %s' % (label, it['key'], step, [str(F(e)) for e in ends]))
    return out


def plain_poly(lead, b, c):
    t = ('\u2212' if lead == -1 else '') + 'x\u00b2'
    if b != 0:
        t += (' \u2212 ' if b < 0 else ' + ') + ('' if abs(b) == 1 else str(abs(b))) + 'x'
    if c != 0:
        t += (' \u2212 ' if c < 0 else ' + ') + str(abs(c))
    return t


def ugly_tex(v, path=''):
    """Every string in a bank item that writes a coefficient of 1 as "1x" or a sum that starts "0 +"."""
    out = []
    if isinstance(v, str):
        if re.search(r'(?<![0-9.])1x', v) or re.search(r'(?<![0-9.])0 \+ ', v):
            out.append('%s: %r' % (path, v))
    elif isinstance(v, dict):
        for k, x in v.items():
            out += ugly_tex(x, path + '.' + k)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            out += ugly_tex(x, path + '[%d]' % i)
    return out


def check_stage3(bank):
    fails = []
    for it in bank:
        for u in ugly_tex(it.get('working'), it['key'] + '.working')[:2]:
            fails.append('stage 3 %s: a line writes "1x" or "0 +": %s' % (it['key'], u))
    if len(bank) != 48:
        fails.append('stage 3: %d items, 48 wanted' % len(bank))
    negs = halves = 0
    for it in bank:
        parts, ops = split_rel(it['tex'])
        if len(parts) != 2:
            fails.append('stage 3 %s: not one inequality' % it['key'])
            continue
        L, R, rel = side_px(parts[0]), side_px(parts[1]), ops[0]
        if (L[0], L[1]) != (it['L']['p'], it['L']['q']) or (R[0], R[1]) != (it['R']['p'], it['R']['q']) or rel != it['sym']:
            fails.append('stage 3 %s: the printed inequality is not the item\'s numbers' % it['key'])
        rel2, val, k = solve_side(L, R, rel)
        a = it['answer']
        if a['sym'] != rel2 or fr(a['value']) != val:
            fails.append('stage 3 %s: the key is x %s %s, the inequality gives x %s %s' % (it['key'], a['sym'], fr(a['value']), rel2, val))
        if k < 0:
            negs += 1
            if a['sym'] == rel:
                fails.append('stage 3 %s: the sign was not flipped after dividing by a negative' % it['key'])
        elif a['sym'] != rel:
            fails.append('stage 3 %s: the sign was flipped when nothing negative was divided by' % it['key'])
        if val.denominator != 1:
            halves += 1
            if val.denominator != 2:
                fails.append('stage 3 %s: a value with denominator %s (integers or halves)' % (it['key'], val.denominator))
        fails += line_grid(it, 'stage 3', [val])
        t = F(it['test']['x'])
        if not holds(rel, L[0] * t + L[1], R[0] * t + R[1]):
            fails.append('stage 3 %s: the test value %s does not satisfy the printed inequality' % (it['key'], t))
        if not holds(rel2, t, val):
            fails.append('stage 3 %s: the test value %s is not inside the answer' % (it['key'], t))
        for s in it['slips']:
            same = s['sym'] == rel2 and fr(s['value']) == val
            if same or not s.get('why'):
                fails.append('stage 3 %s: a slip equals the answer or names no mistake (%s %s)' % (it['key'], s['sym'], fr(s['value'])))
        if k < 0 and not any(s['sym'] == rel and fr(s['value']) == val for s in it['slips']):
            fails.append('stage 3 %s: the unflipped sign is not among the slips' % it['key'])
        r2 = it['working'].get('route2')
        if k < 0:
            if not r2 or not r2[-1].startswith('x ') or ftex_value(val) not in r2[-1]:
                fails.append('stage 3 %s: the second route does not end at the answer' % it['key'])
        elif r2:
            fails.append('stage 3 %s: a second route where nothing negative is divided by' % it['key'])
    if negs != 16:
        fails.append('stage 3: %d items with a negative x term, 16 wanted' % negs)
    if halves > 8:
        fails.append('stage 3: %d items with halves, at most 8' % halves)
    return fails


def ftex_value(v):
    return str(v.numerator) if v.denominator == 1 else '\\frac{%d}{%d}' % (abs(v.numerator), v.denominator)


# ---------------------------------------------------------------- Stage 4
def check_stage4(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 4: %d items, 48 wanted' % len(bank))
    negs = 0
    for it in bank:
        parts, ops = split_rel(it['tex'])
        if len(parts) != 3:
            fails.append('stage 4 %s: not a two-sided inequality' % it['key'])
            continue
        lowE, mid, highE = F(int(parts[0])), parts[1], F(int(parts[2]))
        cx, cy, b = lin_terms(mid)
        a = cx
        if (a, b) != (it['a'], it['b']):
            fails.append('stage 4 %s: the middle is not the item\'s a and b' % it['key'])
        lowStrict, highStrict = ops[0] == 'lt', ops[1] == 'lt'
        x1, x2 = (lowE - b) / a, (highE - b) / a
        if a > 0:
            want = ((x1, lowStrict), (x2, highStrict))
        else:
            negs += 1
            want = ((x2, highStrict), (x1, lowStrict))
        fails += line_grid(it, 'stage 4', [want[0][0], want[1][0]])
        got = ineq_pair(it['answer']['ineq'])
        if got != want:
            fails.append('stage 4 %s: the key is %s, the working gives %s' % (it['key'], ineq_key(it['answer']['ineq']), want))
        lst = [x for x in range(-60, 61) if (want[0][0] < x if want[0][1] else want[0][0] <= x) and (x < want[1][0] if want[1][1] else x <= want[1][0])]
        if it['answer']['list'] != lst or not 2 <= len(lst) <= 8:
            fails.append('stage 4 %s: the integers are %s, wanted %s (2 to 8)' % (it['key'], it['answer']['list'], lst))
        # every integer in the list satisfies the printed inequality; the neighbours outside it do not
        for x in lst:
            v = a * x + b
            if not (holds('lt' if lowStrict else 'le', lowE, v) and holds('lt' if highStrict else 'le', v, highE)):
                fails.append('stage 4 %s: %s is listed but does not satisfy the printed inequality' % (it['key'], x))
        for s in it['slips']:
            if ineq_pair(s['ineq']) == want or not s.get('why'):
                fails.append('stage 4 %s: a slip equals the answer or names no mistake' % it['key'])
        for s in it['listSlips']:
            if s['list'] == lst or not s.get('why'):
                fails.append('stage 4 %s: a listing slip equals the answer or names no mistake' % it['key'])
    if negs > 8:
        fails.append('stage 4: %d items with a negative x term, at most 8' % negs)
    return fails


# ---------------------------------------------------------------- Stage 5
def line_from_tex(tex):
    parts, ops = split_rel(tex)
    lx, ly, lk = lin_terms(parts[0])
    rx, ry, rk = lin_terms(parts[1])
    A, B, C = lx - rx, ly - ry, rk - lk          # A x + B y - C  REL  0
    return A, B, C, ops[0]


def clip(poly, A, B, C, s):
    out = []
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i + 1) % len(poly)]
        vp, vq = s * (A * P[0] + B * P[1] - C), s * (A * Q[0] + B * Q[1] - C)
        if vp >= 0:
            out.append(P)
        if (vp >= 0) != (vq >= 0):
            t = vp / (vp - vq)
            out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return out


def area(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def region_area(lines, win, skip=-1):
    """The area of the window cut by every inequality but the one at `skip`, in exact arithmetic."""
    poly = [(F(win[0]), F(win[0])), (F(win[1]), F(win[0])), (F(win[1]), F(win[1])), (F(win[0]), F(win[1]))]
    for i, (A, B, C, s_) in enumerate(lines):
        if i == skip:
            continue
        poly = clip(poly, A, B, C, s_)
        if len(poly) < 3:
            return F(0)
    return F(area(poly))


def region_rules(it, lines, key, win):
    """Jon's bank rules for Stage 5 (29 Dec 2026), from the item's lines alone: (a) leave out any one inequality and the region grows
    by at least 4 squares (every line matters); (b) the region is at least 8 squares; (c) it holds a whole-number point on no line and
    off the edge of the grid; (d) two inequalities on the same letter are allowed only as a band (opposite ways)."""
    fails = []
    full = region_area(lines, win)
    if full < 8:
        fails.append('stage 5 %s: the region is %s squares, too small (8 wanted)' % (key, full))
    for i in range(len(lines)):
        grow = region_area(lines, win, i) - full
        if grow < 4:
            fails.append('stage 5 %s: line %d does nothing: leaving it out grows the region by only %s squares (4 wanted)' % (key, i + 1, grow))
    inside = [(x, y) for x in range(win[0] + 1, win[1]) for y in range(win[0] + 1, win[1])
              if all(s_ * (A * x + B * y - C) > 0 for (A, B, C, s_) in lines)]
    if not inside:
        fails.append('stage 5 %s: no whole-number point on no line and off the edge of the grid: nothing to test' % key)
    for letter, zero in (('x', lambda A, B: B == 0), ('y', lambda A, B: A == 0)):
        same = [l for l in lines if zero(l[0], l[1])]
        if len(same) > 1 and not (len(same) == 2 and same[0][3] != same[1][3]):
            fails.append('stage 5 %s: two inequalities on the same letter (%s) that are not a band' % (key, letter))
    return fails


def check_stage5(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 5: %d items, 48 wanted' % len(bank))
    nl = {2: 0, 3: 0}
    origin_out = 0
    for it in bank:
        key = it['key']
        win = it['win']
        if win not in ([-6, 6], [0, 10]):
            fails.append('stage 5 %s: the window %s' % (key, win))
        n = len(it['lines'])
        nl[n] = nl.get(n, 0) + 1
        lines = []
        for L in it['lines']:
            A, B, C, rel = line_from_tex(L['tex'])
            if (A, B, C) != (L['A'], L['B'], L['C']):
                fails.append('stage 5 %s: the printed line %s is not the item\'s A, B, C' % (key, L['tex']))
            if rel != L['sym']:
                fails.append('stage 5 %s: the symbol of %s' % (key, L['tex']))
            want_side = 1 if rel in ('gt', 'ge') else -1
            if L['side'] != want_side:
                fails.append('stage 5 %s: the side of %s is %s, the symbol wants %s' % (key, L['tex'], L['side'], want_side))
            if L['dashed'] != (rel in ('lt', 'gt')):
                fails.append('stage 5 %s: %s is %s' % (key, L['tex'], 'dashed' if L['dashed'] else 'solid'))
            lines.append((F(A), F(B), F(C), want_side))
            corners = [A * x + B * y - C for x in win for y in win]
            if not (min(corners) < 0 < max(corners)):
                fails.append('stage 5 %s: %s does not cross the grid' % (key, L['tex']))
            # the crossings the student can tap: every whole-number point of the line in the grid, recomputed here
            cross = [[x, y] for x in range(win[0], win[1] + 1) for y in range(win[0], win[1] + 1) if A * x + B * y == C]
            if sorted(map(list, L['cross'])) != cross:
                fails.append('stage 5 %s: the crossings of %s are %s, not %s' % (key, L['tex'], L['cross'], cross))
            if L['kind'] in ('x', 'y'):
                k = C // A if L['kind'] == 'x' else C // B
                if not (win[0] < k < win[1]):
                    fails.append('stage 5 %s: %s is on the edge of the grid' % (key, L['tex']))
            elif len(cross) < 3:
                fails.append('stage 5 %s: %s passes through only %d crossings in the grid (3 wanted)' % (key, L['tex'], len(cross)))
        fails += region_rules(it, lines, key, win)
        # no three lines through one point
        for i, j, k in itertools.combinations(range(len(lines)), 3):
            A1, B1, C1, _ = lines[i]
            A2, B2, C2, _ = lines[j]
            det = A1 * B2 - A2 * B1
            if det != 0:
                px, py = (C1 * B2 - C2 * B1) / det, (A1 * C2 - A2 * C1) / det
                A3, B3, C3, _ = lines[k]
                if A3 * px + B3 * py == C3:
                    fails.append('stage 5 %s: three lines meet at (%s, %s)' % (key, px, py))
        # the cells, in exact arithmetic
        cells = []
        for signs in itertools.product((-1, 1), repeat=n):
            poly = [(F(win[0]), F(win[0])), (F(win[1]), F(win[0])), (F(win[1]), F(win[1])), (F(win[0]), F(win[1]))]
            for (A, B, C, _), s in zip(lines, signs):
                poly = clip(poly, A, B, C, s)
                if len(poly) < 3:
                    break
            if len(poly) >= 3 and area(poly) > 0:
                cells.append((signs, poly))
        wanted = tuple(l[3] for l in lines)
        if len(cells) != len(it['regions']):
            fails.append('stage 5 %s: %d regions, the lines make %d' % (key, len(it['regions']), len(cells)))
        letters = [r['letter'] for r in it['regions']]
        if letters != [chr(65 + i) for i in range(len(letters))]:
            fails.append('stage 5 %s: the letters %s' % (key, letters))
        required = [r for r in it['regions'] if r['required']]
        if len(required) != 1 or it['answer']['region'] != (required[0]['letter'] if required else None):
            fails.append('stage 5 %s: not exactly one required region, or the answer is another' % key)
        for r in it['regions']:
            mine = [c for c in cells if c[0] == tuple(r['signs'])]
            if not mine:
                fails.append('stage 5 %s: region %s (signs %s) is not a region of these lines' % (key, r['letter'], r['signs']))
                continue
            poly = mine[0][1]
            if abs(float(area(poly)) - r['area']) > 1e-4:
                fails.append('stage 5 %s: region %s has area %s, not %.4f' % (key, r['letter'], r['area'], float(area(poly))))
            have = sorted((round(x, 4), round(y, 4)) for x, y in r['poly'])
            wantv = sorted((round(float(x), 4), round(float(y), 4)) for x, y in poly)
            if have != wantv:
                fails.append('stage 5 %s: region %s has the wrong corners' % (key, r['letter']))
            if r['required'] != (tuple(r['signs']) == wanted):
                fails.append('stage 5 %s: region %s is %smarked required, the inequalities %s it' % (key, r['letter'], '' if r['required'] else 'not ', 'pick' if tuple(r['signs']) == wanted else 'do not pick'))
            px, py = r['point']
            vals = [A * px + B * py - C for A, B, C, _ in lines]
            if any(v == 0 for v in vals):
                fails.append('stage 5 %s: region %s\'s test point (%s, %s) is on a line' % (key, r['letter'], px, py))
            if tuple(1 if v > 0 else -1 for v in vals) != tuple(r['signs']):
                fails.append('stage 5 %s: region %s\'s point (%s, %s) is not inside it' % (key, r['letter'], px, py))
            if not (win[0] <= px <= win[1] and win[0] <= py <= win[1]):
                fails.append('stage 5 %s: region %s\'s point is outside the grid' % (key, r['letter']))
            origin_in = all(s * (-C) > 0 for (A, B, C, _), s in zip(lines, r['signs']))
            if r['originIn'] != origin_in:
                fails.append('stage 5 %s: region %s originIn is wrong' % (key, r['letter']))
            if r['required']:
                if origin_in:
                    pass
                else:
                    origin_out += 1
            else:
                w = r.get('wrong')
                bad = [i for i in range(n) if r['signs'][i] != wanted[i]]
                if not w or not bad or w['line'] != bad[0]:
                    fails.append('stage 5 %s: region %s breaks line %s first, the item says %s' % (key, r['letter'], bad[0] if bad else None, w and w['line']))
                else:
                    Lt = it['lines'][w['line']]
                    parts, ops = split_rel(Lt['tex'])
                    lx, ly, lk = lin_terms(parts[0])
                    rx, ry, rk = lin_terms(parts[1])
                    lhs, rhs = lx * px + ly * py + lk, rx * px + ry * py + rk
                    if (F(w['lhs']), F(w['rhs'])) != (lhs, rhs) or w['sym'] != ops[0] or [w['point'][0], w['point'][1]] != [px, py]:
                        fails.append('stage 5 %s: region %s\'s test says %s vs %s, the line gives %s vs %s' % (key, r['letter'], w['lhs'], w['rhs'], lhs, rhs))
                    if holds(ops[0], lhs, rhs):
                        fails.append('stage 5 %s: region %s\'s test point satisfies the line it is said to break' % (key, r['letter']))
    nx = sum(1 for it in bank for L in it['lines'] if L['kind'] == 'x')
    ny = sum(1 for it in bank for L in it['lines'] if L['kind'] == 'y')
    neg = sum(1 for it in bank for L in it['lines'] if L['kind'] in ('x', 'y') and L['C'] < 0)
    if nx < 12 or ny < 12 or neg < 8:
        fails.append('stage 5: %d lines x = a, %d lines y = b, %d of them negative (12, 12 and 8 wanted)' % (nx, ny, neg))
    for it in bank:
        if len(it['lines']) == 3 and sorted(L['kind'] == 'x' for L in it['lines']).count(True) + sorted(L['kind'] == 'y' for L in it['lines']).count(True) < 2:
            fails.append('stage 5 %s: a three-line question without both an x = a and a y = b' % it['key'])
    if nl.get(2) != 24 or nl.get(3) != 24:
        fails.append('stage 5: lines per item %s (24 with two, 24 with three wanted)' % nl)
    out_items = sum(1 for it in bank if not any(r['required'] and r['originIn'] for r in it['regions']))
    if out_items < 16:
        fails.append('stage 5: the origin is outside the required region in only %d items (16 wanted)' % out_items)
    return fails


# ---------------------------------------------------------------- Stage 6
def quad_from_tex(tex):
    parts, ops = split_rel(tex)
    s = parts[0].replace(' ', '')
    lead = F(-1) if s.startswith('-x^2') else F(1)
    s2 = s.replace('x^2', 'Q')
    b = c = F(0)
    for m in re.finditer(r'([+-]?)(\d*)([xQ]?)', s2):
        sign, dig, var = m.groups()
        if not (dig or var):
            continue
        v = F(int(dig)) if dig else F(1)
        if sign == '-':
            v = -v
        if var == 'Q':
            continue
        if var == 'x':
            b += v
        else:
            c += v
    rhs = F(int(parts[1]))
    return lead, b, c - rhs, ops[0]


def in_set(set_, x):
    if set_ is None:
        return False
    for iv in set_:
        lo_ok = iv['lo'] is None or (x > iv['lo'] if iv['loOpen'] else x >= iv['lo'])
        hi_ok = iv['hi'] is None or (x < iv['hi'] if iv['hiOpen'] else x <= iv['hi'])
        if lo_ok and hi_ok:
            return True
    return False


def check_stage6(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 6: %d items, 48 wanted' % len(bank))
    negs = between = 0
    for it in bank:
        key = it['key']
        lead, b, c, rel = quad_from_tex(it['tex'])
        if rel != it['sym']:
            fails.append('stage 6 %s: the symbol' % key)
        if lead == -1:
            negs += 1
        disc = b * b - 4 * lead * c
        roots = []
        if disc > 0:
            sq = F(int(round(float(disc) ** 0.5)))
            if sq * sq == disc:
                roots = sorted([(-b - sq) / (2 * lead), (-b + sq) / (2 * lead)])
        if [F(r) for r in it['roots']] != roots or len(roots) != 2:
            fails.append('stage 6 %s: roots %s, the quadratic has %s' % (key, it['roots'], roots))
            continue
        probes = set(F(k, 2) for k in range(-30, 31)) | set(roots) | {roots[0] - F(1, 2), roots[1] + F(1, 2), (roots[0] + roots[1]) / 2}
        truth = {x: holds(rel, lead * x * x + b * x + c, F(0)) for x in probes}
        keyopts = [o for o in it['options'] if o['id'] == 'key']
        if len(it['options']) != 4 or len(keyopts) != 1 or len(set(o['id'] for o in it['options'])) != 4:
            fails.append('stage 6 %s: not four options with exactly one key' % key)
            continue
        ans = it['answer']['set']
        norm = lambda s: [{'lo': None if iv['lo'] is None else F(iv['lo']), 'hi': None if iv['hi'] is None else F(iv['hi']),
                           'loOpen': iv['loOpen'], 'hiOpen': iv['hiOpen']} for iv in s]
        if any(in_set(norm(ans), x) != t for x, t in truth.items()):
            fails.append('stage 6 %s: the answer %s is not the quadratic\'s solution' % (key, it['answer']['tex']))
        mid_true = truth[(roots[0] + roots[1]) / 2]
        if it['between'] != mid_true:
            fails.append('stage 6 %s: keyed as %s, the solution is %s the roots' % (key, 'between' if it['between'] else 'outside', 'between' if mid_true else 'outside'))
        else:
            between += 1 if mid_true else 0
        if keyopts and keyopts[0]['set'] != ans:
            fails.append('stage 6 %s: the key option is not the answer' % key)
        for o in it['options']:
            if o['id'] == 'key':
                continue
            if not o.get('why'):
                fails.append('stage 6 %s: option %s names no mistake' % (key, o['id']))
            elif o['id'] == 'reverse':
                # the reason is the item's own: its curve, below or above the axis (read from the symbol and checked at a probe
                # point inside the answer), and between or outside the roots
                inside = (roots[0] + roots[1]) / 2 if it['between'] else roots[1] + 1
                value = lead * inside * inside + b * inside + c
                word = 'below' if value < 0 else 'above'
                if value == 0 or ('y = ' + plain_poly(lead, b, c) + ' is ' + word + ' the x-axis') not in o['why']:
                    fails.append('stage 6 %s: the reverse reason %r does not say the curve y = %s is %s the axis' % (key, o['why'], plain_poly(lead, b, c), word))
                if (('between the roots, not outside' in o['why']) != it['between']) or (('outside the roots, not between' in o['why']) == it['between']):
                    fails.append('stage 6 %s: the reverse reason names the wrong region: %r' % (key, o['why']))
            elif o['id'] == 'strictswap':
                key_open = ans[0]['loOpen'] if ans[0]['loOpen'] is not None else ans[0]['hiOpen']
                want = ('not in the answer, so the signs are < and >') if key_open else ('in the answer, so the signs are \u2264 and \u2265')
                if want not in o['why'] or 'this answer' in o['why']:
                    fails.append('stage 6 %s: the strict/or-equal reason %r does not say the roots are %s' % (key, o['why'], want))
            if o['set'] is None:
                if o['id'] == 'onestatement':
                    m = re.fullmatch(r'(-?\d+) (\\ge|>) x (\\ge|>) (-?\d+)', o['tex'])
                    if not m or int(m.group(1)) >= int(m.group(4)):
                        fails.append('stage 6 %s: the "one statement" option is not an impossible statement (%s)' % (key, o['tex']))
                elif o['id'] == 'pm':
                    if '\\pm' not in o['tex'] or it['type'] != 'square':
                        fails.append('stage 6 %s: a \u00b1 option off a squares item' % key)
                else:
                    fails.append('stage 6 %s: option %s has no set but is not a malformed statement' % (key, o['id']))
            else:
                same = all(in_set(norm(o['set']), x) == t for x, t in truth.items())
                if same:
                    fails.append('stage 6 %s: option %s (%s) is also correct' % (key, o['id'], o['tex']))
    if negs != 8:
        fails.append('stage 6: %d items with -x^2, 8 wanted' % negs)
    if not 20 <= between <= 28:
        fails.append('stage 6: %d of 48 are between the roots (half wanted)' % between)
    return fails


# ---------------------------------------------------------------- sessions
# Stage 5 is easiest first by its hardest line (BIGGER-BIT-REPLAY 3): read here from each line's own numbers, not the item's bucket.
RAMP5 = [0, 0, 1, 1, 2, 3, 3, 4]
RAMP_JS = '''
require(%s); const G = globalThis.MaffsInequality, out = [];
for (let s = 0; s < 500; s++) out.push(G.session(5, s, 8).map(i => i.key));
console.log(JSON.stringify(out));
'''


def level5(it):
    hard = 0
    for L in it['lines']:
        axis = not L['A'] or not L['B']
        hard = max(hard, 0 if axis else 1 if L['A'] % L['B'] == 0 and L['C'] % L['B'] == 0 else 2)
    return hard if len(it['lines']) == 2 else hard + 2


def ramp_fails(bank, deals):
    by = {i['key']: i for i in bank}
    bad = [n for n, ks in enumerate(deals) if [level5(by[k]) for k in ks] != RAMP5 or len(set(ks)) != 8]
    out = []
    if bad:
        out.append('stage 5: %d of %d deals are not the ramp %s (first: seed %d gives %s)' % (len(bad), len(deals), RAMP5, bad[0], [level5(by[k]) for k in deals[bad[0]]]))
    never = set(by) - {k for ks in deals for k in ks}
    if never:
        out.append('stage 5: %d items are never dealt, e.g. %s' % (len(never), sorted(never)[0]))
    return out


def ramp_deals(gen_src=None):
    path = GEN
    if gen_src is not None:
        fd, path = tempfile.mkstemp(suffix='.js')
        os.write(fd, gen_src.encode('utf-8'))
        os.close(fd)
    r = subprocess.run(['node', '-e', RAMP_JS % json.dumps(path)], capture_output=True, text=True, encoding='utf-8')
    if gen_src is not None:
        os.unlink(path)
    if r.returncode:
        sys.exit('node could not deal Stage 5: ' + r.stderr[:600])
    return json.loads(r.stdout)


def plant_ramp_old_ranking(bank):
    src = open(GEN, encoding='utf-8').read()
    a = 'bucket: level5(lines),'
    assert src.count(a) == 1
    b = 'if (stage === 5) {'
    assert src.count(b) == 1
    return ramp_fails(bank, ramp_deals(src.replace(a, 'bucket: lines.length - 2,').replace(b, 'if (false) {')))


def check_sessions(data):
    fails = ramp_fails(data['banks']['5'], ramp_deals())
    for s in range(1, 7):
        bank = {i['key']: i for i in data['banks'][str(s)]}
        keys = list(bank)
        if len(keys) != len(set(keys)):
            fails.append('stage %d: a key is used twice' % s)
        for sess in data['sessions'][str(s)]:
            ks = sess['keys']
            if len(ks) != 8 or len(set(ks)) != 8 or any(k not in bank for k in ks):
                fails.append('stage %d seed %d: %d items, repeats or items not in the bank' % (s, sess['seed'], len(ks)))
                continue
            order = [bank[k]['bucket'] if s == 5 else (bank[k]['bucket'], bank[k]['d']) for k in ks]    # Stage 5: by its ramp
            if order != sorted(order):
                fails.append('stage %d seed %d: not easiest first' % (s, sess['seed']))
            if ks != sess['again']:
                fails.append('stage %d seed %d: not the same twice' % (s, sess['seed']))
            if s == 5:
                kinds = {L['kind'] for k in ks for L in bank[k]['lines']}
                if 'x' not in kinds or 'y' not in kinds:
                    fails.append('stage 5 seed %d: a run of eight without both an x = a and a y = b line (%s)' % (sess['seed'], sorted(kinds)))
    return fails


TEST_PAGE = '<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><body style="margin:0"><div id="a" style="width:358px"></div>' \
            '<div id="b" style="width:358px"></div><div id="p" style="width:358px"></div>' \
            '<script src="/schools/assets/number-line.js"></script><script src="/schools/assets/inequality-line.js"></script>' \
            '<script src="/schools/assets/plot.js"></script></body>'


def check_shared():
    from playwright.sync_api import sync_playwright
    fails = []
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.route(base + '/__ineq.html', lambda r: r.fulfill(body=TEST_PAGE, content_type='text/html'))
            pg = ctx.new_page()
            errors = []
            pg.on('pageerror', lambda e: errors.append(str(e)))
            pg.goto(base + '/__ineq.html')
            pg.wait_for_function('window.MaffsInequalityLine && window.MaffsPlot && window.MaffsNumberLine')

            # show mode
            def shown(q):
                return pg.evaluate('''(q) => { const m = document.getElementById("a"); m.innerHTML = "";
                  MaffsInequalityLine.create(m, {min: -8, max: 8, mode: "show", ineq: q});
                  return {ends: [...m.querySelectorAll(".maffs-ineqline-end")].map(c => [+c.dataset.end, c.dataset.fill]),
                          bar: !!m.querySelector("[data-part=bar]"), arrow: (m.querySelector("[data-part=arrow]") || {dataset: {}}).dataset.dir || null,
                          buttons: m.querySelectorAll("button").length}; }''', q)
            two = {'lo': {'v': [-2, 1], 'strict': True}, 'hi': {'v': [3, 1], 'strict': False}}
            r = shown(two)
            if sorted(r['ends']) != [[-2, 'open'], [3, 'filled']] or not r['bar'] or r['arrow'] or r['buttons']:
                fails.append('inequality-line show -2 < x <= 3: %s' % r)
            r = shown({'lo': {'v': [1, 1], 'strict': False}, 'hi': None})
            if r['ends'] != [[1, 'filled']] or r['arrow'] != 'right':
                fails.append('inequality-line show x >= 1: %s' % r)
            r = shown({'lo': None, 'hi': {'v': [-1, 1], 'strict': True}})
            if r['ends'] != [[-1, 'open']] or r['arrow'] != 'left':
                fails.append('inequality-line show x < -1: %s' % r)

            # draw mode, by real taps
            pg.evaluate('''() => { const m = document.getElementById("b"); m.innerHTML = "";
              window.L = MaffsInequalityLine.create(m, {min: -8, max: 8, mode: "draw", aria: "Draw it"}); window.changes = 0; }''')
            pg.evaluate('window.L = (() => { const m = document.getElementById("b"); m.innerHTML = ""; return MaffsInequalityLine.create(m, {min: -8, max: 8, mode: "draw", onChange: () => { window.changes = (window.changes||0) + 1; }}); })()')

            def tap(v):
                box = pg.eval_on_selector('#b svg', 'e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }')
                x = box[0] + (22 + (v + 8) / 16 * 316) / 360 * box[2]
                pg.mouse.click(x, box[1] + 40 / 78 * box[3])

            def st():
                return pg.evaluate('window.L.state()')

            def got():
                return pg.evaluate('window.L.get()')
            tap(2)
            if st()['ends'] != [{'v': 2, 'strict': True}] or got() is not None:
                fails.append('inequality-line: a tap at 2 should place an open end and leave the drawing incomplete: %s' % st())
            pg.click('#b [data-btn=fill]')
            pg.click('#b [data-btn=arrow-right]')
            want = {'lo': {'v': [2, 1], 'strict': False}, 'hi': None}
            if got() != want:
                fails.append('inequality-line: x >= 2 drawn gave %s' % got())
            if not pg.evaluate('(w) => MaffsInequalityLine.matches(window.L.get(), w)', want):
                fails.append('inequality-line: matches() refused the inequality drawn')
            for bad in ({'lo': {'v': [2, 1], 'strict': True}, 'hi': None}, {'lo': {'v': [3, 1], 'strict': False}, 'hi': None},
                        {'lo': None, 'hi': {'v': [2, 1], 'strict': False}}, {'lo': {'v': [2, 1], 'strict': False}, 'hi': {'v': [5, 1], 'strict': False}}):
                if pg.evaluate('(w) => MaffsInequalityLine.matches(window.L.get(), w)', bad):
                    fails.append('inequality-line: matches() accepted %s for x >= 2' % bad)
            # the step buttons and the keys
            pg.click('#b [data-btn=right]')
            pg.focus('#b svg')
            pg.keyboard.press('ArrowRight')
            pg.keyboard.press('ArrowLeft')
            pg.keyboard.press('ArrowLeft')
            if st()['ends'][0]['v'] != 2:
                fails.append('inequality-line: step button and arrow keys should have moved 2 to 3 to 4 to 3 to 2: %s' % st())
            pg.keyboard.press('Enter')
            if st()['ends'][0]['strict'] is not True:
                fails.append('inequality-line: Enter should change the circle')
            # a tap on the circle changes it
            c = pg.eval_on_selector('#b [data-hit]', 'e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, r.width, r.height]; }')
            pg.mouse.click(c[0], c[1])
            if st()['ends'][0]['strict'] is not False:
                fails.append('inequality-line: a tap on the circle should change it')
            if c[2] < 44 or c[3] < 44:
                fails.append('inequality-line: the circle\'s hit area is %.1f x %.1f px at 390 wide (44 wanted)' % (c[2], c[3]))
            # two ends
            pg.click('#b [data-btn=clear]')
            tap(-3)
            pg.click('#b [data-btn=two]')
            tap(4)
            q = got()
            if not q or q['lo']['v'] != [-3, 1] or q['hi']['v'] != [4, 1] or not st()['complete']:
                fails.append('inequality-line: -3 and 4 drawn gave %s' % q)
            if not pg.evaluate('() => !!document.querySelector("#b [data-part=bar]") && !document.querySelector("#b [data-part=arrow]")'):
                fails.append('inequality-line: two ends should be joined by a bar with no arrow')
            sizes = pg.evaluate('() => [...document.querySelectorAll("#b button")].map(b => { const r = b.getBoundingClientRect(); return [b.dataset.btn, r.width, r.height]; })')
            for name, w, h in sizes:
                if w < 43.9 or h < 43.9:
                    fails.append('inequality-line: the %s button is %.1f x %.1f px (44 wanted)' % (name, w, h))
            # the marking goes through MaffsNumberLine.placementCorrect and nothing else
            calls = pg.evaluate('''() => { let n = 0; const o = MaffsNumberLine.placementCorrect;
              MaffsNumberLine.placementCorrect = (a) => { n++; return o(a); };
              const ok = MaffsInequalityLine.matches(window.L.get(), {lo: {v: [-3, 1], strict: true}, hi: {v: [4, 1], strict: true}});
              const off = MaffsInequalityLine.matches(window.L.get(), {lo: {v: [-3, 1], strict: true}, hi: {v: [5, 1], strict: true}});
              MaffsNumberLine.placementCorrect = o; return [ok, off, n]; }''')
            if calls != [True, False, 4]:
                fails.append('inequality-line: matches() through placementCorrect gave %s (wanted [true, false, 4 calls])' % calls)

            # a half step (Stage 3 has answers like x > 3/2): taps snap to halves, the step buttons and keys move by one half
            half = pg.evaluate('''() => {
              const m = document.getElementById("b"); m.innerHTML = "";
              const L2 = MaffsInequalityLine.create(m, {min: -4, max: 6, mode: "draw", step: 0.5});
              const out = {};
              try { MaffsInequalityLine.create(document.createElement("div"), {min: 0, max: 4, mode: "draw", step: 0.25}); out.bad = "no throw"; } catch (e) { out.bad = "throws"; }
              try { MaffsInequalityLine.create(document.createElement("div"), {min: 0, max: 4, mode: "draw", step: 2}); out.bad2 = "no throw"; } catch (e) { out.bad2 = "throws"; }
              out.halfTicks = m.querySelectorAll(".maffs-ineqline-tick-half").length; out.ticks = m.querySelectorAll(".maffs-ineqline-tick").length;
              out.labels = [...m.querySelectorAll(".maffs-ineqline-num")].map(t => t.textContent).join(",");
              window.L2 = L2; return out; }''')
            if half['bad'] != 'throws' or half['bad2'] != 'throws':
                fails.append('inequality-line: a step other than 1 or 0.5 should throw (%s, %s)' % (half['bad'], half['bad2']))
            if half['halfTicks'] != 10 or half['ticks'] != 21:
                fails.append('inequality-line step 0.5: ticks %s (half %s), labels %s (21 ticks, 10 of them halves, labels on whole numbers)' % (half['ticks'], half['halfTicks'], half['labels']))
            box = pg.eval_on_selector('#b svg', 'e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }')
            def tap_half(v):
                x = box[0] + (22 + (v + 4) / 10 * 316) / 360 * box[2]
                pg.mouse.click(x, box[1] + 40 / 78 * box[3])
            tap_half(1.5)
            pg.click('#b [data-btn=fill]')
            pg.click('#b [data-btn=arrow-right]')
            q = pg.evaluate('window.L2.get()')
            if q != {'lo': {'v': [3, 2], 'strict': False}, 'hi': None}:
                fails.append('inequality-line step 0.5: a tap at 1.5 drawn as x >= 3/2 gave %s' % q)
            if not pg.evaluate('() => MaffsInequalityLine.matches(window.L2.get(), {lo: {v: [3, 2], strict: false}, hi: null})') or \
                    pg.evaluate('() => MaffsInequalityLine.matches(window.L2.get(), {lo: {v: [1, 1], strict: false}, hi: null})') or \
                    pg.evaluate('() => MaffsInequalityLine.matches(window.L2.get(), {lo: {v: [2, 1], strict: false}, hi: null})'):
                fails.append('inequality-line step 0.5: 3/2 must match 3/2 and neither 1 nor 2')
            pg.click('#b [data-btn=right]')
            if pg.evaluate('window.L2.state().ends[0].v') != 2:
                fails.append('inequality-line step 0.5: the step button should move one half (1.5 to 2)')
            pg.focus('#b svg')
            pg.keyboard.press('ArrowLeft')
            pg.keyboard.press('ArrowLeft')
            pg.keyboard.press('ArrowLeft')
            if pg.evaluate('window.L2.state().ends[0].v') != 0.5:
                fails.append('inequality-line step 0.5: three arrow keys should move 2 to 0.5')
            tap_half(-2.2)
            if pg.evaluate('window.L2.state().ends[0].v') != -2:
                fails.append('inequality-line step 0.5: a tap at -2.2 should snap to -2')
            if pg.evaluate('window.L2.state().step') != 0.5:
                fails.append('inequality-line: state().step')

            # plot.js: the shaded region
            info = pg.evaluate('''() => {
              const m = document.getElementById("p"); m.innerHTML = "";
              const plain = MaffsPlot.create(m, {x: [-6, 6], y: [-6, 6], square: true, grid: 1});
              const noShade = { groups: m.querySelectorAll(".maffs-plot-shades").length, polys: m.querySelectorAll(".maffs-plot-shade").length };
              plain.add("f", x => x, {tone: 1});
              plain.shade("R", [[0, 0], [4, 0], [0, 4]], {tone: 3, pattern: "hatch", label: "R"});
              const first = m.querySelectorAll(".maffs-plot-shade").length;
              plain.shade("R", [[0, 0], [4, 0], [4, 4], [0, 4]], {tone: 3, pattern: "dots", label: "R"});
              const poly = m.querySelector(".maffs-plot-shade");
              const box = poly.getAttribute("data-box").split(" ").map(Number);
              const x0 = +poly.getAttribute("data-x0"), x1 = +poly.getAttribute("data-x1"), y0 = +poly.getAttribute("data-y0"), y1 = +poly.getAttribute("data-y1");
              const back = poly.getAttribute("points").trim().split(/ +/).map(Number);
              const pts = []; for (let i = 0; i < back.length; i += 2) pts.push([x0 + (back[i] - box[0]) / box[2] * (x1 - x0), y1 - (back[i + 1] - box[1]) / box[3] * (y1 - y0)]);
              const pat = m.querySelector("pattern[data-pattern=dots]");
              const order = [...m.querySelector("svg").children].map(c => c.getAttribute("class") || c.tagName);
              const out = { noShade, first, again: m.querySelectorAll(".maffs-plot-shade").length, pts, fill: poly.getAttribute("fill"),
                patChildren: pat ? [...pat.children].map(c => c.tagName) : null, label: (m.querySelector(".maffs-plot-shade-label") || {}).textContent,
                state: plain.state().shades, curves: plain.state().curves.length, order,
                clip: m.querySelector(".maffs-plot-shades").getAttribute("clip-path") };
              plain.remove("R");
              out.after = m.querySelectorAll(".maffs-plot-shade").length + m.querySelectorAll(".maffs-plot-shade-label").length + plain.state().shades.length;
              plain.shade("A", [[0, 0], [1, 1]], {});
              out.twoCorners = m.querySelectorAll(".maffs-plot-shade").length;
              plain.shade("B", [[0, 0], [2, 0], [0, 2]], {}); plain.clear();
              out.cleared = m.querySelectorAll(".maffs-plot-shade").length;
              return out; }''')
            if info['noShade'] != {'groups': 1, 'polys': 0}:
                fails.append('plot.js: a plot that never shades should have an empty shades group: %s' % info['noShade'])
            if info['first'] != 1 or info['again'] != 1:
                fails.append('plot.js: shade() with the same id should redraw one region (%s, %s)' % (info['first'], info['again']))
            want_pts = [[0, 0], [4, 0], [4, 4], [0, 4]]
            if len(info['pts']) != 4 or any(abs(a - b) > 0.02 for p, w in zip(info['pts'], want_pts) for a, b in zip(p, w)):
                fails.append('plot.js: the polygon\'s corners map back to %s, not %s' % (info['pts'], want_pts))
            if not info['fill'] or '-pat-3-dots' not in info['fill'] or not info['patChildren'] or 'circle' not in info['patChildren'] or info['patChildren'][0] != 'rect':
                fails.append('plot.js: a shade needs a pattern as well as a tone: fill %s, pattern %s' % (info['fill'], info['patChildren']))
            if info['label'] != 'R' or info['state'][0]['label'] != 'R' or info['state'][0]['pattern'] != 'dots':
                fails.append('plot.js: the shade\'s label or state: %s' % info['state'])
            if info['curves'] != 1:
                fails.append('plot.js: a curve should still draw beside a shade')
            order = info['order']
            sh = [i for i, c in enumerate(order) if c == 'maffs-plot-shades']
            cu = [i for i, c in enumerate(order) if c == 'maffs-plot-curves']
            if not sh or not cu or sh[0] > cu[0]:
                fails.append('plot.js: the shades should be drawn under the curves (%s)' % order)
            if not info['clip']:
                fails.append('plot.js: the shades group is not clipped to the box')
            if info['after'] != 0 or info['twoCorners'] != 0 or info['cleared'] != 0:
                fails.append('plot.js: remove(), clear() or a two-corner polygon left a shade behind: %s' % {k: info[k] for k in ('after', 'twoCorners', 'cleared')})
            if errors:
                fails.append('page errors: %s' % errors[:3])
            browser.close()
    finally:
        proc.terminate()
    return fails


# ---------------------------------------------------------------- the game page (BIGGER-BIT PRs 2 and 3, stages 1 to 6)
GAME_URL = '/games/bigger-bit/index.html'


def check_game(page_edit=None, quick=False, deep=(), part='all'):
    """Play stages 1 to 4 of the page itself: every stage finishes after 8 questions with one question_answered each,
    a wrong step names its slip and shows the working with Next, and the page marks answers that are typed or drawn by hand
    (9 - 5x >= 34 solves to x <= -5; the independent expectation is written here, not read from the item's key)."""
    from playwright.sync_api import sync_playwright
    fails = []
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            if page_edit:
                src = open(os.path.join(bc.ROOT, 'games', 'bigger-bit', 'index.html'), encoding='utf-8').read()
                src = page_edit(src)
                ctx.route(base + GAME_URL, lambda r: r.fulfill(body=src, content_type='text/html'))
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)       # the answer lock's quiet moment after a screen change (check-answer-lock.py keeps it)
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
            # the two-second hold after a right step is cut to 50 ms: the page's own timer, not the marking, is what it shortens
            ctx.add_init_script('(function(){var st=window.setTimeout;window.setTimeout=function(f,t){return st.apply(window,[f,(t>=1500&&t<=4000)?50:t].concat([].slice.call(arguments,2)));};})();')
            pg = ctx.new_page()
            errors = []
            pg.on('pageerror', lambda e: errors.append(str(e)))
            pg.goto(base + GAME_URL)
            pg.wait_for_function('window.BB')
            pg.evaluate('window.__ev = []; window.mfg = function (n, p) { window.__ev.push([n, p]); };')   # after analytics.js, which defines it
            if part == 'labels':       # only the labels and the wide layout, in their own CI unit
                fails += check_labels(pg, None)
                fails += check_wide(pg)
            elif part != 'play':       # 'checks' and 'all': the page's own checks; 'play': only the stages played through, below
                fails += check_colin(pg)       # first: its dealt decks have not been drawn from yet
                fails += check_fraction_box(pg)
                if 'replay' in deep or not quick:
                    fails += check_replay(pg)
                if 'hold' in deep or not quick:
                    fails += check_hold(pg)
                if 'lines' in deep or not quick:
                    fails += check_lines(pg)
                if 'tests' in deep or not quick:
                    fails += check_tests(pg)
                if 'labels' in deep or (not quick and part == 'all'):
                    fails += check_labels(pg, 3 if quick else None)
                    fails += check_wide(pg)
                if 'misses' in deep or not quick:
                    fails += check_misses(pg)
                if 'carried' in deep or (not quick and part != 'labels'):
                    fails += check_carried(pg)
                # a typed and a drawn answer, marked against numbers written here
                def mark_of(stage_item_filter, answer):
                    pg.evaluate('(f) => { BB.ui.load(BB.gen.bank(3).find(i => i.tex === f)); }', stage_item_filter)
                    pg.wait_for_function('BB.ui.state() === "asking"')
                    pg.evaluate('(a) => BB.ui.submit(a)', answer)
                    return pg.evaluate('BB.ui.state()')
                tex = None
                found = pg.evaluate('(BB.gen.bank(3).find(i => i.answer && i.answer.sym === "le" && i.answer.value[0] === -5 && i.answer.value[1] === 1) || {}).tex || null')
                if not found:
                    fails.append('game: no Stage 3 item solves to x <= -5 to mark by hand')
                else:
                    if mark_of(found, {'sym': 'le', 'value': [-5, 1]}) != 'right':
                        fails.append('game: the right typed answer x <= -5 was not marked right')
                    if mark_of(found, {'sym': 'ge', 'value': [-5, 1]}) != 'wrong':
                        fails.append('game: the wrong symbol (x >= -5) was marked right')
                    if mark_of(found, {'sym': 'le', 'value': [5, 1]}) != 'wrong':
                        fails.append('game: the wrong number (x <= 5) was marked right')
                # Stage 6 by hand: x^2 + 4x - 12 < 0 has roots -6 and 2 (factors (x + 6)(x - 2)); the roots typed either way round are right,
                # the roots with their signs swapped are wrong and say so.
                def quad(roots):
                    pg.evaluate('() => BB.ui.load(BB.gen.bank(6).find(i => i.tex === "x^2 + 4x - 12 < 0"))')
                    pg.wait_for_function('BB.ui.state() === "asking"')
                    pg.evaluate('(a) => BB.ui.submit(a)', {'roots': roots})
                    return pg.evaluate('BB.ui.state()'), pg.evaluate('(document.querySelector("[data-help=reason]") || {}).textContent || ""')
                if quad([2, -6])[0] != 'right' or quad([-6, 2])[0] != 'right':
                    fails.append('game: the roots -6 and 2 of x^2 + 4x - 12 were not marked right')
                st, why = quad([6, -2])
                if st != 'wrong' or 'wrong signs' not in why:
                    fails.append('game: the roots 6 and -2 were marked %s with %r (expected wrong, naming the signs)' % (st, why[:60]))
                # Stage 1's symbol questions as shown: no ".." anywhere in the question, the letter set as maths, and once marked the
                # right symbol stands where the ? was (in the stage's own right-answer class) with a spoken name.
                names = {'lt': 'less than', 'gt': 'greater than', 'le': 'less than or equal to', 'ge': 'greater than or equal to'}
                marks = {'lt': '<', 'gt': '>', 'le': '\u2264', 'ge': '\u2265'}
                for key in pg.evaluate('BB.gen.bank(1).filter(i => i.kind === "symbol").map(i => i.key)'):
                    pg.evaluate('(k) => BB.ui.load(BB.gen.bank(1).find(i => i.key === k))', key)
                    pg.wait_for_function('BB.ui.state() === "asking"')
                    shown = pg.evaluate('document.getElementById("ask").innerText')
                    if '..' in shown or '. .' in shown:
                        fails.append('game: stage 1 %s shows a double full stop: %r' % (key, shown))
                    if not pg.evaluate('!!document.querySelector("#ask .katex")') and pg.evaluate('!window.katex') is False:
                        fails.append('game: stage 1 %s: the letter in the question is not set as maths: %r' % (key, shown))
                    if 'needs under' in shown:
                        fails.append('game: stage 1 %s still says "needs under": %r' % (key, shown))
                    want = pg.evaluate('BB.ui.question().answer.sym')
                    pg.evaluate('(a) => BB.ui.submit(a)', {'sym': want})
                    slot = pg.evaluate('(() => { const e = document.querySelector("#work .qslot"); return e ? [e.textContent, e.getAttribute("aria-label"), e.classList.contains("is-answer")] : null; })()')
                    if slot != [marks[want], names[want], True] or not is_shown(pg, '#work .qslot'):
                        fails.append('game: stage 1 %s marked right left the question showing %r (wanted %s, %r, in the answer class)' % (key, slot, marks[want], names[want]))
                    go_on(pg)
                    pg.wait_for_function('BB.ui.state() !== "right"', timeout=5000)
                pg.evaluate('() => BB.ui.load(BB.gen.bank(1).find(i => i.kind === "symbol"))')
                pg.wait_for_function('BB.ui.state() === "asking"')
                pg.evaluate('(a) => BB.ui.submit(a)', {'sym': 'lt' if pg.evaluate('BB.ui.question().answer.sym') != 'lt' else 'gt'})
                slot = pg.evaluate('(document.querySelector("#work .qslot") || {}).textContent')
                if slot not in ('<', '>', '\u2264', '\u2265') or slot != marks[pg.evaluate('BB.ui.question().answer.sym')] or not is_shown(pg, '#work .qslot'):
                    fails.append('game: stage 1 marked wrong left the question showing %r, not the right symbol' % slot)
                fails += check_examples(pg)
                fails += check_hover(pg)
                if 'turn' in deep or not quick:
                    fails += check_turn_caption(pg)
                if 'shown' in deep or not quick:
                    fails += check_shown(pg)
                    fails += check_typed(pg)
            for stage in (() if quick or part in ('checks', 'labels') else (1, 2, 3, 4, 5, 6)):
                pg.evaluate('(n) => { window.__ev.length = 0; BB.ui.start(n); }', stage)
                for _ in range(400):
                    st = pg.evaluate('BB.ui.state()')
                    if st == 'done':
                        break
                    if st == 'asking':
                        pg.evaluate('BB.ui.answer(true)')
                    elif st in ('right', 'wrong'):
                        go_on(pg)
                    pg.wait_for_timeout(60 if st != 'right' else 150)
                n = pg.evaluate('window.__ev.filter(e => e[0] === "question_answered").length')
                c = pg.evaluate('window.__ev.filter(e => e[0] === "question_answered" && e[1].correct).length')
                if pg.evaluate('BB.ui.state()') != 'done' or n != 8 or c != 8:
                    fails.append('game: stage %d played right all through gave state=%s, %d answered, %d right (expected done, 8, 8)' % (stage, pg.evaluate('BB.ui.state()'), n, c))
                if stage == 4:
                    continue
            if errors:
                fails.append('game: page errors: %s' % errors[:3])
            browser.close()
    finally:
        proc.terminate()
    return fails


GO_ON = '() => { const b = document.querySelector("#carryBtn, #feedback .fb-next button"); if (b && !b.disabled) b.click(); }'


def go_on(pg):
    """What a student does after a right answer: Carry on after a step in the middle, Next after the last."""
    pg.wait_for_timeout(150)
    pg.evaluate(GO_ON)


def check_fraction_box(pg):
    """Stage 3's number is the shared fraction box (MaffsFractionInput), the same on every question; 3/2, 6/4 and 1.5 are right for
    6x < 9 (x < 3/2), 5/2 and 3 are not; Check reads what was typed, never the key."""
    fails = []
    pg.evaluate('() => { const o = document.getElementById("mfg-initials-overlay"); if (o) o.remove(); }')   # the finished stage's initials prompt
    keys = pg.evaluate('(() => { const b = BB.gen.bank(3); const h = b.find(i => i.tex === "6x < 9"), w = b.find(i => i.shape === 0); return [h && h.key, w && w.key]; })()')
    if not keys[0] or not keys[1]:
        return ['fraction box: no 6x < 9 (or no whole-number item) in the Stage 3 bank']

    def attempt(key, sym, typed):
        pg.evaluate('(k) => BB.ui.load(BB.gen.bank(3).find(i => i.key === k))', key)
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        pg.evaluate('(s) => document.querySelector(\'#work .symbols .sym[data-sym="\' + s + \'"]\').click()', sym)
        pg.click('#work .mfi-in')
        pg.keyboard.type(typed)
        pg.click('#checkBtn')
        return pg.evaluate('BB.ui.state()')
    for typed in ('3/2', '6/4', '1.5'):
        if attempt(keys[0], 'lt', typed) != 'right':
            fails.append('fraction box: x < %s was not marked right for 6x < 9' % typed)
    for typed, sym in (('5/2', 'lt'), ('3', 'lt'), ('3/2', 'gt')):
        if attempt(keys[0], sym, typed) != 'wrong':
            fails.append('fraction box: x %s %s was marked right for 6x < 9' % ({'lt': '<', 'gt': '>'}[sym], typed))
    # the same box whatever the answer is: one box to begin with, no hint of which answers are fractions
    shapes = []
    for key in keys:
        pg.evaluate('(k) => BB.ui.load(BB.gen.bank(3).find(i => i.key === k))', key)
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        shapes.append(pg.evaluate('[...document.querySelectorAll("#work .mfi-in")].filter(e => !e.hidden).length + ":" + document.querySelectorAll("#work .numbox").length'))
    if shapes[0] != shapes[1] or shapes[0] != '1:0':
        fails.append('fraction box: the box differs between questions or is not the shared one: %s' % shapes)
    return fails


# "Is it shown?" is a box on the page, not display:none anywhere up the tree: text that is in a hidden element is not shown.
VISIBLE_JS = """(sel) => { const e = typeof sel === 'string' ? document.querySelector(sel) : sel; if (!e) return false;
  const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false;
  for (let n = e; n && n !== document.documentElement; n = n.parentElement) { const cs = getComputedStyle(n); if (cs.display === 'none' || cs.visibility === 'hidden' || n.hidden) return false; }
  return true; }"""


def is_shown(pg, sel):
    return pg.evaluate('(a) => (%s)(a)' % VISIBLE_JS, sel)


# the student's own answer, as it must still be on the screen once the last step is marked
LAST_STEP_SHOWS = {'sym': '#work .qslot', 'read': '#work .entry', 'type': '#work .entry', 'solve': '#work .entry', 'list': '#work .strip',
                   'listfinal': '#work .strip', 'draw': '#work .maffs-ineqline'}


def check_shown(pg):
    """After the last step is marked, right or wrong, what the student did is on the screen (the question with its symbol, the typed
    answer, the ticked whole numbers, the number line) with the reason and the finished answer, and Next."""
    fails = []
    for stage in (1, 2, 3, 4):
        kinds = pg.evaluate('[...new Set(BB.gen.bank(%d).map(i => i.kind))]' % stage)
        for kind in kinds:
            for ok in (True, False):
                pg.evaluate('(a) => BB.ui.load(BB.gen.bank(a[0]).find(i => i.kind === a[1]))', [stage, kind])
                pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
                for _ in range(8):
                    if not ok:
                        break
                    pg.evaluate('() => BB.ui.answer(true)')
                    pg.wait_for_timeout(60)
                    if pg.evaluate('!!document.querySelector("#feedback .fb-next button")') or pg.evaluate('BB.ui.state()') == 'wrong':
                        break
                    go_on(pg)
                tag = 'stage %d %s %s' % (stage, kind, 'right' if ok else 'wrong')
                if not ok:
                    pg.evaluate('(a) => BB.ui.load(BB.gen.bank(a[0]).find(i => i.kind === a[1]))', [stage, kind])
                    pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
                    for _ in range(8):
                        last = pg.evaluate('BB.ui.step() === BB.ui.lastStep()')
                        if last:
                            break
                        pg.evaluate('() => BB.ui.answer(true)')
                        go_on(pg)
                    pg.evaluate('() => BB.ui.answer(false)')
                    pg.wait_for_timeout(60)
                step = pg.evaluate('BB.ui.step()')
                want = LAST_STEP_SHOWS.get(step)
                if not ok and step in ('read', 'type', 'solve'):
                    want = None if not is_shown(pg, '#work .entry') else want      # an empty row is taken away, never left half empty (checked below)
                    if want is None:
                        want = '#feedback'
                if want is None or not is_shown(pg, want):
                    fails.append('shown: %s: after the last step (%s) the student\'s own answer %s is not on the screen' % (tag, step, want))
                # Stage 1's question line, with the symbol in it, is the finished answer
                # a box the student sees once marked is never empty, and Stage 4's finished question shows its line and the right numbers
                empties = pg.evaluate('''() => [...document.querySelectorAll("#work .entry .slot, #work .entry .numbox, #work .entry .mfi-in")].filter(e => (%s)(e))
                                             .filter(e => e.classList.contains("slot") ? e.textContent.trim() === "?" : !String(e.value || "").trim() && !e.hidden).length''' % VISIBLE_JS)
                if empties:
                    fails.append('shown: %s: %d empty boxes are on the screen once the question is marked' % (tag, empties))
                if stage == 4 and kind == 'twosided' and ok:
                    if not is_shown(pg, '#work .maffs-ineqline') or pg.evaluate('document.querySelectorAll("#work .strip .int[aria-pressed=true]").length') != pg.evaluate('BB.ui.question().answer.list.length'):
                        fails.append('shown: %s: the finished line, or the whole numbers it picks out, are not on the screen' % tag)
                for what, sel in (('the reason', '#feedback [data-help=reason]'), ('the finished answer', '#feedback .fb-work .w' if kind != 'symbol' or not ok else '#work .qslot'), ('Next', '#feedback .fb-next button')):
                    if not is_shown(pg, sel):
                        fails.append('shown: %s: %s is not on the screen' % (tag, what))
    return fails


@timed
def check_typed(pg):
    """Stage 2's one-ended read question played by the page's own controls: the symbol button, the typed number, Check. Once marked the row
    holds what was typed, on the screen, and the student's number line of the question stays where it was."""
    fails = []
    pg.evaluate('() => { const o = document.getElementById("mfg-initials-overlay"); if (o) o.remove(); }')     # the leaderboard's box, opened by the run before
    pg.evaluate('() => BB.ui.start(2)')
    pg.evaluate('() => BB.ui.load(BB.gen.bank(2).find(i => i.kind === "read" && i.sides === "one"))')
    pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
    q = pg.evaluate('BB.ui.question().answer.ineq')
    e = q['lo'] or q['hi']
    sym = ('gt' if e['strict'] else 'ge') if q['lo'] else ('lt' if e['strict'] else 'le')
    pg.click('#work .symbols .sym[data-sym="%s"]' % sym)
    pg.fill('#work .numbox', str(e['v'][0]))
    pg.click('#checkBtn')
    pg.wait_for_function('BB.ui.state() === "right"', timeout=3000)
    got = pg.evaluate('({slot: document.querySelector("#work .entry .slot").textContent, box: document.querySelector("#work .entry .numbox").value})')
    if got['box'] != str(e['v'][0]) or got['slot'] not in ('<', '>', '\u2264', '\u2265') or not is_shown(pg, '#work .entry'):
        fails.append('typed: the row after the right answer shows %s, or is not on the screen (typed %s)' % (got, e['v'][0]))
    go_on(pg)
    return fails


def faces_of(line):
    """What the open side of "a SYM x" faces: < and <= open towards x, > and >= towards a."""
    m = re.match(r'^(.*?) *(\\le|\\ge|<|>) *x$', line)
    if not m:
        return None
    return mn(m.group(1)) if m.group(2) in ('>', '\\ge') else 'x'


def check_turn_caption(pg):
    """Stage 3's turned-round route says which side the open side faces, worked out from the symbol, on every item that has one."""
    fails = []
    items = pg.evaluate('BB.gen.bank(3).filter(i => i.working.route2).map(i => [i.key, i.working.route2])')
    if len(items) < 12:
        fails.append('turn caption: only %d items have the turned-round route' % len(items))
    for key, r2 in items:
        pg.evaluate('(k) => BB.ui.load(BB.gen.bank(3).find(i => i.key === k))', key)
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        for _ in range(8):      # to the last step, right, then the last step wrong: the working shows with its captions
            if pg.evaluate('BB.ui.step() === BB.ui.lastStep()'):
                break
            pg.evaluate('() => BB.ui.answer(true)')
            go_on(pg)
        pg.evaluate('() => BB.ui.answer(false)')
        caps = pg.evaluate('[...document.querySelectorAll("#feedback .fb-work .fb-cap")].map(e => e.textContent)')
        cap = next((c for c in caps if 'the open side still faces' in c), None)
        want = faces_of(r2[-2])
        if cap is None or want is None or not cap.endswith('the open side still faces %s.' % want):
            fails.append('turn caption: %s: the caption is %r, wanted it to end "faces %s."' % (key, cap, want))
    return fails


def check_hold(pg):
    """A finished question waits for the student: a right last step is still on the screen ten seconds later, with its reason and
    Colin's line, and Next works at once."""
    fails = []
    pg.evaluate('(n) => { BB.ui.start(n); }', 1)
    pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
    pg.evaluate('BB.ui.answer(true)')
    pg.wait_for_timeout(10000)
    seen = pg.evaluate('() => ({state: BB.ui.state(), done: !!document.querySelector("#feedback .fb.done"), host: !!document.querySelector("#feedback .host"), reason: !!document.querySelector("#feedback [data-help=reason]"), next: (() => { const b = document.querySelector("#feedback .fb-next button"); return !!b && !b.disabled; })()})')
    if seen != {'state': 'right', 'done': True, 'host': True, 'reason': True, 'next': True}:
        fails.append('hold: ten seconds after a right last step the screen shows %s (wanted it waiting, reason, Colin and Next ready)' % seen)
    else:
        go_on(pg)
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=1500)
    return fails

COLIN = {
    'start': "Look at the picture. Look at it. Mine's the one on the right.",
    'intro': {'1': 'The open side faces the bigger slice. It has never once faced me.',
              '2': 'A filled circle means you can have that number. An open one means you can look but not touch. Like that cake.',
              '3': "Divide by a negative and the sign turns round. It's the only way I'm ever getting the big slice.",
              '4': "More than a crumb, less than a slice. That's not a question, that's my birthday.",
              '5': "Draw the line. Stay on your side of it. That's how we share a sofa now.",
              '6': 'Find where the curve crosses the line. I know where my brother crossed the line. It was at the cake.'},
    'right': ['You can cut the next cake.', "Correct. I'm keeping that as evidence.", 'Right. See how easy it is to be fair?', 'Extra icing on your slice for that answer.',
              "Finally, someone who can tell which bit's bigger.", "Correct. Best news I've had since the cake came out."],
    'wrong': ["Not quite. Have a crumb and look at the working. I've got one spare.", "Not that one. I'm not angry. I'm saving that for whoever cut the cake.",
              "No, but it's still a fairer mistake than that slice.", "Not this time. We've both been let down today.", 'Nope. Take your time. My slice only took one bite.'],
    'results': [{'min': 8, 'text': "Eight out of eight. You got the whole cake. I'm fine about it."}, {'min': 5, 'text': "Most of the cake. That's more than I got."},
                {'min': 3, 'text': "About half. Do you know what I'd do for half?"}, {'min': 0, 'text': 'A sliver. I know the feeling. Same again?'}],
}


def check_colin(pg):
    """Jon's lines, word for word (written out here from his approval, not read from the page), dealt one a question above the
    reason or slip, which is still there; a right answer's line only on the question's last step."""
    fails = []
    got = pg.evaluate('BB.LINES')
    if got != COLIN:
        fails.append('colin: the page\'s LINES are not Jon\'s approved words (%s)' % [k for k in COLIN if got.get(k) != COLIN[k]])
    if pg.evaluate('document.getElementById("hostStart").textContent') != 'Colin: ' + COLIN['start']:
        fails.append('colin: the start screen does not show his start line')
    seen = []
    pg.evaluate('(n) => { window.__ev.length = 0; BB.ui.start(n); }', 1)
    for _ in range(8):
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        txt = pg.evaluate('() => { BB.ui.answer(true); const h = document.querySelector("#feedback .host"); return h ? h.textContent : null; }')
        seen.append(txt)
        reason = pg.evaluate('(document.querySelector("#feedback [data-help=reason]") || {}).textContent || ""')
        go_on(pg)
    if any(t is None or not t.startswith('Colin: ') or t[7:] not in COLIN['right'] for t in seen):
        fails.append('colin: a right answer did not show one of his right lines: %s' % seen)
    elif len(set(seen[:6])) != 6:
        fails.append('colin: his right lines repeated inside a run of six: %s' % seen[:6])
    if len(reason) < 10:
        fails.append('colin: the game\'s own reason line is gone from a right answer')
    # a right answer in a many-step question: the line only on the last step
    pg.evaluate('(n) => { window.__ev.length = 0; BB.ui.start(n); }', 5)
    pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
    hosts = []
    for _ in range(12):
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        r = pg.evaluate('() => { const before = window.__ev.filter(e => e[0] === "question_answered").length; BB.ui.answer(true); return [!!document.querySelector("#feedback .host"), window.__ev.filter(e => e[0] === "question_answered").length - before]; }')
        hosts.append(r)
        if r[1]:
            break
    if [h for h, closed in hosts if h] != [True] or not hosts[-1][0]:
        fails.append('colin: a right answer\'s line should show once, on the question\'s last step: %s' % hosts)
    # a wrong answer: a line above the slip, which is still there
    pg.evaluate('(n) => { window.__ev.length = 0; BB.ui.start(n); BB.ui.answer(false); }', 1)
    pg.wait_for_timeout(200)
    w = pg.evaluate('() => { const h = document.querySelector("#feedback .fb.wrong .host"), r = document.querySelector("#feedback .fb.wrong [data-help=reason]"); return {host: h ? h.textContent : null, next: h && h.nextElementSibling === r, slip: r ? r.textContent : ""}; }')
    if not w['host'] or w['host'][7:] not in COLIN['wrong'] or not w['next'] or len(w['slip']) < 15:
        fails.append('colin: a wrong answer should show one of his wrong lines directly above the slip: %s' % w)
    return fails


def ineq_of(sym, v):
    e = {'v': v, 'strict': sym in ('lt', 'gt')}
    return {'lo': None, 'hi': e} if sym in ('lt', 'le') else {'lo': e, 'hi': None}


def check_examples(pg):
    """Each stage's worked example: an easy item with whole-number answers chosen by what it is; Stage 3 shows two (a positive
    divisor, then a negative one); every step says what was done in words; the finished example has the picture the questions use,
    drawn with the answer; and its item is never dealt in the run that follows."""
    fails = []
    for n in range(1, 7):
        keys = pg.evaluate('(n) => BB.ui.exampleKeys(n)', n)
        bank = pg.evaluate('(n) => BB.gen.bank(n)', n)
        items = [next((i for i in bank if i['key'] == k), None) for k in keys] if n != 5 else [pg.evaluate('BB.gen.exampleRegion()')]
        if any(i is None for i in items) or len(items) != (2 if n == 3 else 1):
            fails.append('example %d: its items %s are not in the bank (or the wrong number of them)' % (n, keys))
            continue
        if n == 3:
            if not (items[0]['answer']['coef'] > 0 and items[1]['answer']['coef'] < 0):
                fails.append('example 3: wanted one dividing by a positive, then one by a negative')
            for i in items:
                v = i['answer']['value']
                if v[1] != 1 or abs(v[0]) > 9 or i['d'] > 9:
                    fails.append('example 3: %s is not an easy whole-number item' % i['key'])
        pg.wait_for_timeout(900)      # the answer lock ignores clicks for a moment after a screen change
        pg.evaluate('(n) => document.querySelector(\'.stage-btn[data-stage="\' + n + \'"]\').click()', n)
        for _ in range(16):
            if pg.evaluate('document.getElementById("exNext").textContent').startswith('Start'):
                break
            pg.evaluate('document.getElementById("exNext").click()')
            pg.wait_for_timeout(150)
            if n in (5, 6):
                fails += overlaps(pg, 'example %d' % n)
        text = pg.evaluate('document.getElementById("exSteps").textContent')      # a phone folds the steps done away: they are still in the page
        ex = pg.evaluate('BB.ui.example()')
        it = items[-1]
        # the buttons are on the first screen, wide or narrow
        for size in ((1366, 650), (390, 844)):
            pg.set_viewport_size({'width': size[0], 'height': size[1]})
            pg.wait_for_timeout(120)
            bt = pg.evaluate('(() => { const r = document.getElementById("exNext").getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; })()')
            if size[0] > 900 and (bt[0] < 0 or bt[1] > bt[2]):
                fails.append('example %d: at %dx%d the button is at %d to %d, off the first screen (%d high)' % (n, size[0], size[1], bt[0], bt[1], bt[2]))
        pg.set_viewport_size({'width': 390, 'height': 844})
        if n == 1:
            sw = pg.evaluate('(() => { const a = document.getElementById("exSteps").getBoundingClientRect(), b = document.querySelector("#example .panel").getBoundingClientRect(); return [a.width, b.width]; })()')
            pg.set_viewport_size({'width': 1366, 'height': 650})
            pg.wait_for_timeout(120)
            sw = pg.evaluate('(() => { const a = document.getElementById("exSteps").getBoundingClientRect(), b = document.querySelector("#example .panel").getBoundingClientRect(); return [a.width, b.width]; })()')
            pg.set_viewport_size({'width': 390, 'height': 844})
            if sw[0] < sw[1] * 0.7:
                fails.append('example 1: with no drawing the steps take %d of %d px, leaving the card half blank' % (sw[0], sw[1]))
        if n == 3:
            first = pg.evaluate('document.querySelector("#exSteps .ex-line").innerText')
            if not first.startswith('Now one where the sign turns round'):
                fails.append('example 3: the second example does not take the first one\'s place; the steps begin %r' % first[:50])
            if pg.evaluate('document.querySelectorAll("#exSteps .ex-line").length') > 7:
                fails.append('example 3: the steps of both examples are still on the page')
        if n == 6 and not (it['roots'][0] < 0 < it['roots'][1] and 4 <= it['roots'][1] - it['roots'][0] <= 6):
            fails.append('example 6: roots %s: wanted one each side of zero, 4 to 6 apart, so the dip can be seen' % it['roots'])
        if n in (3,) and ('sign turns round' not in text or 'circle' not in text):
            fails.append('example 3: the steps do not say in words what was done (%r)' % text[:80])
        if n == 4 and ('circle' not in text or 'whole numbers' not in text or 'from every part' not in text):
            fails.append('example 4: the steps do not say in words what was done (%r)' % text[:80])
        if n == 2:
            want = it['answer']['ineq']
            if ex['line'] != want:
                fails.append('example 2: the number line shows %s, not the answer %s' % (ex['line'], want))
        elif n == 3:
            want = ineq_of(it['answer']['sym'], it['answer']['value'])
            if ex['line'] != want:
                fails.append('example 3: the finished line shows %s, not %s' % (ex['line'], want))
        elif n == 4:
            if ex['line'] != it['answer']['ineq']:
                fails.append('example 4: the finished line shows %s, not %s' % (ex['line'], it['answer']['ineq']))
            if pg.evaluate('document.querySelectorAll("#exFig .int[aria-pressed=true]").length') != len(it['answer']['list']):
                fails.append('example 4: the whole numbers are not marked')
        elif n == 5:
            pl = ex['plot'] or {}
            segs = [m for m in pl.get('marks', []) if m['kind'] == 'segment']
            sh = [x for x in pl.get('shades', []) if x['id'] == 'R']
            want = [(1, -6), (6, -6), (6, -1), (1, 4)]       # x > 1 and x + y <= 5 on the -6 to 6 grid, worked out here
            if [l['tex'] for l in it['lines']] != ['x > 1', 'x + y \\le 5']:
                fails.append('example 5: the example is %s, not x > 1 and x + y <= 5' % [l['tex'] for l in it['lines']])
            if len(segs) != 2 or len(sh) != 1 or sorted(map(tuple, sh[0]['points'])) != sorted(want):
                fails.append('example 5: the graph shows %d lines of 2 and the region R %s (wanted %s)' % (len(segs), [x['points'] for x in sh], want))
            dashed = pg.evaluate('document.querySelectorAll("#exFig .maffs-plot-seg[data-dash]").length')
            if not (len(segs) == 2 and dashed == 1):
                fails.append('example 5: one line should be dashed and one solid: %s' % segs)
            if 'Dashed' not in text or 'Solid' not in text or 'Tap two points' not in text or '(1, 0)' not in text or '(0, 5)' not in text or 'Test (2, 1)' not in text or 'right side' in text:
                fails.append('example 5: the steps do not show the screen the game uses: %r' % text[:120])
            if pg.evaluate('[...document.querySelectorAll("#exFig .rg-label")].map(e => e.textContent.trim())') != ['R']:
                fails.append('example 5: the finished graph should show R alone')
        elif n == 6:
            pl = ex['plot'] or {}
            roots = sorted(m['x'] for m in pl.get('marks', []) if m['kind'] == 'point')
            curves = [c.get('id') for c in pl.get('curves', [])]
            bars = sorted(m['id'] for m in pl.get('marks', []) if m['id'].startswith('B'))
            want = ['B1'] if it['between'] else ['B0', 'B2']
            if curves.count('f') != 1 or roots != sorted(it['roots']) or bars != want:
                fails.append('example 6: the graph shows curves %s, roots %s (wanted %s) and bars %s (wanted %s)' % (curves, roots, sorted(it['roots']), bars, want))
        if n == 5:
            fails += example5_phone(pg)
        pg.evaluate('document.getElementById("exBack").click()')
        # not dealt in the run that follows
        for _ in range(12):
            pg.evaluate('(n) => BB.ui.start(n)', n)
            dealt = pg.evaluate('BB.ui.deck()')
            if set(dealt) & set(keys) or len(dealt) != 8:
                fails.append('example %d: dealt %s, which holds its own example %s (or is not 8 long)' % (n, dealt, keys))
                break
    return fails


def check_hover(pg):
    """The solid button under the mouse keeps its own background: text against background at least 4.5 to 1 while hovering."""
    fails = []
    p2 = pg.context.new_page()
    p2.goto(pg.url)
    p2.wait_for_function('window.BB')
    p2.evaluate('() => document.querySelector(\'.stage-btn[data-stage="1"]\').click()')
    p2.hover('#exNext')
    p2.wait_for_timeout(200)
    c = p2.evaluate('() => { const s = getComputedStyle(document.getElementById("exNext")); return [s.color, s.backgroundColor]; }')
    p2.close()

    def lum(rgb):
        import re as _re
        v = [int(x) for x in _re.findall(r'\d+', rgb)[:3]]
        f = [(x / 255) / 12.92 if x / 255 <= 0.03928 else (((x / 255) + 0.055) / 1.055) ** 2.4 for x in v]
        return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2]
    a, b = lum(c[0]), lum(c[1])
    ratio = (max(a, b) + 0.05) / (min(a, b) + 0.05)
    if ratio < 4.5:
        fails.append('hover: the solid button under the mouse is %s on %s, contrast %.2f (4.5 wanted)' % (c[0], c[1], ratio))
    return fails


DEEP = {'plant_game_right_moves_on': ('hold',), 'plant_game_first_wrong_line_ends': ('lines',), 'plant_game_dash_both_cases': ('lines',),
        'plant_game_test_rearranged': ('tests',), 'plant_game_r_on_letter': ('labels',), 'plant_game_letter_on_line': ('labels',), 'plant_game_wide_stacked': ('labels',), 'plant_game_miss_ends_question': ('misses',), 'plant_game_fb_open_hides_work': ('shown',), 'plant_game_turn_fixed_x': ('turn',), 'plant_game_settle_gone': ('shown',), 'plant_game_no_finished_line': ('shown',),
        'plant_game_no_carried': ('carried',), 'plant_game_no_step_answer': ('carried',), 'plant_game_s6_no_answer': ('carried',),
        'plant_game_dash_tells': ('replay',), 'plant_game_old_grid': ('replay',), 'plant_game_keeps_saying': ('replay',), 'plant_game_no_pick_hint': ('replay',)}
MINUS = '\u2212'


def mn(v):
    return str(v).replace('-', MINUS)


def norm3(A, B, C):
    from math import gcd
    g = gcd(abs(A), abs(B)) or 1
    A, B, C = A // g, B // g, C // g
    if B < 0 or (B == 0 and A < 0):
        A, B, C = -A, -B, -C
    return A, B, C


def crossings(A, B, C, win):
    return [[x, y] for x in range(win[0], win[1] + 1) for y in range(win[0], win[1] + 1) if A * x + B * y == C]


def eq_text(A, B, C, want_mx):
    """A line as the page writes it (plain text), worked out here: x = k, y = k, y = mx + c with stacked fractions as n/d, or ax + by = c."""
    if B == 0:
        return 'x = %s' % mn(F(C, A))
    if A == 0:
        return 'y = %s' % mn(F(C, B))
    if want_mx:
        m, c = F(-A, B), F(C, B)
        ms = '' if m == 1 else '-' if m == -1 else str(m)
        t = 'y = %sx' % ms
        if c != 0:
            t += (' - ' if c < 0 else ' + ') + str(abs(c))
        return mn(t)
    t = ('' if A == 1 else '-' if A == -1 else str(A)) + 'x' + (' + ' if B > 0 else ' - ') + ('' if abs(B) == 1 else str(abs(B))) + 'y = ' + str(C)
    return mn(t)


def two_points(A, B, C, win):
    c = crossings(A, B, C, win)
    return [c[0], c[-1]] if len(c) >= 2 else None


RECTS_JS = """() => {
  const out = [];
  for (const root of document.querySelectorAll('.maffs-plot')) {
    if (!root.getBoundingClientRect().width) continue;
    const add = (name, el) => { const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return; out.push({name, l: r.left, t: r.top, r: r.right, b: r.bottom}); };
    root.querySelectorAll('.maffs-plot-tick').forEach(e => { if (e.hasAttribute('data-covered') || e.style.visibility === 'hidden') return; add('tick ' + e.textContent.trim().slice(0, 6), e); });
    root.querySelectorAll('.maffs-plot-letter').forEach(e => add('axis ' + e.textContent.trim().slice(0, 3), e));
    root.querySelectorAll('.maffs-plot-point').forEach(e => add('point ' + (e.getAttribute('data-point') || ''), e));
    root.querySelectorAll('.maffs-plot-mark-label').forEach(e => add('mark ' + e.textContent.trim().slice(0, 6), e));
    root.querySelectorAll('.rg-label').forEach(e => add('label ' + (e.dataset.label || '') + ' ' + e.textContent.trim().slice(0, 12), e));
  }
  for (const id of ['ask', 'stepNote']) { const e = document.getElementById(id); if (e && e.getBoundingClientRect().height) { const r = e.getBoundingClientRect(); out.push({name: 'text ' + id, l: r.left, t: r.top, r: r.right, b: r.bottom}); } }
  return out;
}"""


def example5_phone(pg):
    """Stage 5's example on a phone, in normal and Aa type: at every step the picture, the step and the button are on the screen together
    (the steps done fold away when the next line starts)."""
    out = []
    old = pg.viewport_size
    for aa in (False, True):
        for w, h in ((320, 568), (375, 667), (390, 844)):
            pg.set_viewport_size({'width': w, 'height': h})
            pg.evaluate('(aa) => document.body.classList.toggle("accessible", aa)', aa)
            pg.evaluate('document.getElementById("exBack").click()')
            pg.wait_for_timeout(900)
            pg.evaluate('document.querySelector(\'.stage-btn[data-stage="5"]\').click()')
            for step in range(8):
                pg.wait_for_timeout(120)
                span = pg.evaluate('document.getElementById("exNext").getBoundingClientRect().bottom - document.getElementById("exFig").getBoundingClientRect().top')
                if span > h + 0.5:
                    out.append('example 5 on a phone %dx%d%s: step %d: the picture, the step and the button take %d px, the screen has %d' % (w, h, ' in Aa' if aa else '', step + 1, span, h))
                    break
                if pg.evaluate('document.getElementById("exNext").textContent').startswith('Start'):
                    break
                pg.evaluate('document.getElementById("exNext").click()')
    pg.evaluate('() => document.body.classList.remove("accessible")')
    pg.set_viewport_size(old)
    pg.evaluate('document.getElementById("exBack").click()')
    pg.wait_for_timeout(900)
    pg.evaluate('document.querySelector(\'.stage-btn[data-stage="5"]\').click()')
    return out


LETTER_LINES_JS = """() => {
  const out = [];
  for (const root of document.querySelectorAll('.maffs-plot')) {
    if (!root.getBoundingClientRect().width) continue;
    const segs = [];
    root.querySelectorAll('line.maffs-plot-seg').forEach(e => {
      const m = e.getScreenCTM(); if (!m) return;
      const p = (x, y) => { const q = new DOMPoint(x, y).matrixTransform(m); return [q.x, q.y]; };
      segs.push([p(+e.getAttribute('x1'), +e.getAttribute('y1')), p(+e.getAttribute('x2'), +e.getAttribute('y2'))]);
    });
    const host = root.parentElement || root;
    host.querySelectorAll('.rg-label:not(.rg-eq)').forEach(l => {
      const r = l.getBoundingClientRect(); if (r.width < 1) return;
      for (const [a, b] of segs) {
        const n = Math.max(2, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 2));
        for (let i = 0; i <= n; i++) {
          const x = a[0] + (b[0] - a[0]) * i / n, y = a[1] + (b[1] - a[1]) * i / n;
          if (x > r.left && x < r.right && y > r.top && y < r.bottom) { out.push((l.dataset.label || '') + ' ' + l.textContent.trim().slice(0, 6)); i = n + 1; break; }
        }
      }
    });
  }
  return out;
}"""


def overlaps(pg, where):
    """Every pair of label boxes on the graph that overlap: letters, R, the lines' equations, tick labels, axis letters, points; and the
    y label against the question's text above it."""
    pg.evaluate('() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))')     # the plot hides a tick label its marks cover on a frame
    rs = pg.evaluate(RECTS_JS)
    out = ['%s: the letter %s sits on a line' % (where, n) for n in pg.evaluate(LETTER_LINES_JS)]
    for i in range(len(rs)):
        for j in range(i + 1, len(rs)):
            a, b = rs[i], rs[j]
            ta, tb = a['name'].startswith('text'), b['name'].startswith('text')
            if (ta and tb) or (ta and not b['name'].startswith('axis')) or (tb and not a['name'].startswith('axis')):
                continue
            if a['name'].startswith('point') and b['name'].startswith('point'):
                continue
            if min(a['r'], b['r']) - max(a['l'], b['l']) > 1 and min(a['b'], b['b']) - max(a['t'], b['t']) > 1:
                out.append('%s: %s overlaps %s' % (where, a['name'], b['name']))
    return out


@timed
def check_labels(pg, limit=None):
    """No two labels on the graph overlap, in Stages 5 and 6 (before and after marking, a wrong region too) and in the worked
    examples, at 1366x650 and 390x844; and R never sits on a letter."""
    fails = []
    for size in ((1366, 650), (390, 844)):
        pg.set_viewport_size({'width': size[0], 'height': size[1]})
        for stage in (5, 6):
            bank = pg.evaluate('(n) => BB.gen.bank(n).map(i => i.key)', stage)
            # every fourth question of Stage 5 and every twelfth of Stage 6 at the wide size, every eighth of Stage 5 on the phone: the layout is the
            # same code for all of them, and one after another all 96 take minutes
            pick = bank[:limit] if limit else bank[::(4 if stage == 5 else 12) * (2 if size[0] < 900 else 1)]
            if limit and stage == 5:
                # the item with the thinnest region always goes in: that is where a letter is nearest a line
                thin = pg.evaluate('(() => { let best = null, m = 1e9; BB.gen.bank(5).forEach(i => { const a = Math.min(...i.regions.map(r => r.area)); if (a < m) { m = a; best = i.key; } }); return best; })()')
                if thin and thin not in pick:
                    pick = list(pick) + [thin]
            for idx, key in enumerate(pick):
                for wrong_region in ((False, True) if stage == 5 and idx % 2 == 0 else (False,)):
                    pg.evaluate('(a) => BB.ui.load(BB.gen.bank(a[0]).find(i => i.key === a[1]))', [stage, key])
                    pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
                    for _ in range(12):
                        step = pg.evaluate('BB.ui.step()')
                        tag = 'stage %d %s %dx%d step %s' % (stage, key, size[0], size[1], step)
                        fails += overlaps(pg, tag)
                        if stage == 5 and step == 'region':
                            letters = pg.evaluate('[...document.querySelectorAll(".rg-label[data-label^=G]")].filter(e => (%s)(e)).length' % VISIBLE_JS)
                            if letters != pg.evaluate('BB.ui.question().regions.length'):
                                fails.append('%s: %d region letters are on the screen, not one for each of the regions' % (tag, letters))
                        if stage == 5 and step == 'region' and wrong_region:
                            pg.evaluate('() => BB.ui.answer(false)')
                            fails += overlaps(pg, tag + ' marked wrong')
                            labs = pg.evaluate('[...document.querySelectorAll(".rg-label")].map(e => e.textContent.trim())')
                            if pg.evaluate('BB.ui.question().answer.region') in labs:
                                fails.append('%s: the right region keeps its letter beside R after a wrong answer: %s' % (tag, labs))
                            if labs.count('R') != 1 or len(set(labs)) != len(labs):
                                fails.append('%s: the labels after a wrong region are %s' % (tag, labs))
                            break
                        pg.evaluate('() => BB.ui.answer(true)')
                        fails += overlaps(pg, tag + ' marked right')
                        if pg.evaluate('BB.ui.state()') == 'right' and pg.evaluate('!!document.querySelector("#feedback .fb-next button")'):
                            labs = pg.evaluate('[...document.querySelectorAll(".rg-label")].map(e => e.textContent.trim())')
                            if stage == 5 and labs != ['R']:
                                fails.append('%s: after the right region the labels are %s (only R wanted)' % (tag, labs))
                            if stage == 5 and not pg.evaluate('(%s)(document.querySelector(".rg-label"))' % VISIBLE_JS):
                                fails.append('%s: R is not on the screen' % tag)
                            break
                        go_on(pg)
                        if len(fails) > 60:
                            return fails
    pg.set_viewport_size({'width': 390, 'height': 844})
    return fails


WIDE_JS = """() => {
  const g = BB.ui.graph(); if (!g) return null;
  const st = g.state, vb = st.viewBox, bx = st.box, sq = g.rect.width * (bx[2] / vb[0]) / (g.win.x[1] - g.win.x[0]);
  const fb = document.getElementById('feedback').getBoundingClientRect(), btn = document.querySelector('#feedback .fb-next button, #feedback button');
  const nb = btn ? btn.getBoundingClientRect() : null, pl = g.rect;
  const foot = document.querySelector('.site-footer'), ft = foot ? foot.getBoundingClientRect().top : innerHeight;
  const c = document.getElementById('qcard').getBoundingClientRect();
  return {sq: sq, plotLeft: pl.left, plotRight: pl.left + pl.width, fbLeft: fb.left, fbBottom: fb.bottom, btnBottom: nb ? nb.bottom : null, btnTop: nb ? nb.top : null,
          limit: Math.min(innerHeight, ft), cardBottom: c.bottom, askLeft: document.getElementById('ask').getBoundingClientRect().left};
}"""


def check_wide(pg):
    """Stages 5 and 6 on a wide screen (1366x650, 1190x1086, 2545x1273): the graph on the left and the words, buttons and feedback on the
    right, every wrong step shows the whole message and its button above the footer without scrolling, and a grid square is at least 22 px."""
    fails = []
    for w, h in ((1366, 650), (1190, 1086), (2545, 1273)):
        pg.set_viewport_size({'width': w, 'height': h})
        for stage, picks in ((5, (0, 21, 40)), (6, (0, 25))):
            bank = pg.evaluate('(n) => BB.gen.bank(n).map(i => i.key)', stage)
            for idx in picks:
                key = bank[idx]
                tag = 'wide %dx%d stage %d %s' % (w, h, stage, key)
                pg.evaluate('(a) => BB.ui.load(BB.gen.bank(a[0]).find(i => i.key === a[1]))', [stage, key])
                pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
                pg.wait_for_timeout(250)
                for _ in range(12):
                    step = pg.evaluate('BB.ui.step()')
                    pg.evaluate('() => BB.ui.answer(false)')
                    if pg.evaluate('BB.ui.state()') == 'wrong':
                        pg.wait_for_function('!!document.querySelector("#feedback button:not(:disabled)")', timeout=6000)      # the button fills in after a moment
                    pg.wait_for_timeout(250)
                    pg.evaluate('window.scrollTo(0, 0)')
                    r = pg.evaluate(WIDE_JS)
                    if r:
                        if r['sq'] < 22:
                            fails.append('%s step %s: a grid square is %.1f px, 22 wanted' % (tag, step, r['sq']))
                        if not (r['plotRight'] <= r['fbLeft'] + 1 and r['plotRight'] <= r['askLeft'] + 1):
                            fails.append('%s step %s: the graph and the words are not side by side' % (tag, step))
                        ended = pg.evaluate('BB.ui.state()') == 'wrong'       # a wrong line is drawn again: no button, only its message
                        if (ended and r['btnBottom'] is None) or (r['btnBottom'] or 0) > r['limit'] + 0.5 or r['fbBottom'] > r['limit'] + 0.5:
                            fails.append('%s step %s: the message or its button ends at %s, past the footer at %s' % (tag, step, r['btnBottom'], r['limit']))
                    if pg.evaluate('BB.ui.state()') == 'wrong' and pg.evaluate('BB.ui.lastStep() === BB.ui.step()') or step == 'region' or step == 'roots':
                        break
                    pg.evaluate('() => BB.ui.answer(true)')
                    go_on(pg)
                    if pg.evaluate('BB.ui.state()') != 'asking':
                        break
                if len(fails) > 40:
                    pg.set_viewport_size({'width': 390, 'height': 844})
                    return fails
    pg.set_viewport_size({'width': 390, 'height': 844})
    return fails


def stage5_items(pg):
    return pg.evaluate('BB.gen.bank(5)')


def find_line_item(items, want_kind, second=None):
    for it in items:
        if it['lines'][0]['kind'] == want_kind and (second is None or it['lines'][1]['kind'] == second):
            return it
    return None




# A choice of open or filled, solid or dashed, never carries its rule before the step is marked: not in the button, not in the
# instruction around it (BIGGER-BIT-REPLAY 1). The worked example and the reason afterwards are where the rule is taught.
RULE_WORDS = re.compile('[<>\u2264\u2265]|included', re.I)
CHOICE_JS = r'''() => ({
  buttons: [...document.querySelectorAll('#work button')].filter(b => /open|filled|solid|dashed/i.test(b.textContent + ' ' + (b.getAttribute('aria-label') || '')))
    .map(b => (b.textContent + ' | ' + (b.getAttribute('aria-label') || '')).trim()),
  told: [...document.querySelectorAll('#stepNote, #work .ln-how, #work [role=group]')].map(e => e.id === 'stepNote' || e.classList.contains('ln-how') ? e.textContent : e.getAttribute('aria-label') || '')
    .filter(t => /open|filled|solid|dashed/i.test(t)),
  asked: (document.getElementById('game').innerText.match(/solid or dashed\?|part of the answer\?/gi) || []).length })'''


@timed
def check_replay(pg):
    fails = []
    items = stage5_items(pg)

    def load(stage, key):
        pg.evaluate('([n, k]) => BB.ui.load(BB.gen.bank(n).find(i => i.key === k))', [stage, key])
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)

    def how():
        return pg.evaluate('(document.querySelector("#work .ln-how") || {}).textContent || ""')

    def is_some(L):
        return bool(L['A'] and L['B'] and (L['A'] % L['B'] or L['C'] % L['B']))
    some = next(i for i in items if is_some(i['lines'][0]))
    whole = next(i for i in items if i['lines'][0]['A'] and i['lines'][0]['B'] and not is_some(i['lines'][0]))
    for it, wants in ((some, True), (whole, False)):
        load(5, it['key'])
        if ('makes y a whole number' in how()) != wants:
            fails.append('replay: %s, first line: the instruction %r %s say how to pick x' % (it['key'], how()[:80], 'does not' if wants else 'should not'))
    load(5, some['key'])
    pg.evaluate('() => BB.ui.answer(true)')     # the line drawn: what is said to a screen reader names it
    said = pg.evaluate('document.getElementById("gLive").textContent')
    if 'Your line' not in said:
        fails.append('replay: a drawn line was not said (%r), so the next check proves nothing' % said[:60])
    six = pg.evaluate('BB.gen.bank(6)[0].key')
    load(6, six)
    if pg.evaluate('document.getElementById("gLive").textContent'):
        fails.append('replay: stage 6 still tells a screen reader %r' % pg.evaluate('document.getElementById("gLive").textContent')[:60])
    load(5, some['key'])
    pg.evaluate('() => BB.ui.answer(true)')
    pg.wait_for_function('BB.ui.state() !== "asking"', timeout=5000)
    go_on(pg)
    pg.wait_for_selector('#work .dashpick', timeout=5000)
    got = pg.evaluate(CHOICE_JS)
    bad = [t for t in got['buttons'] + got['told'] if RULE_WORDS.search(t)]
    if len(got['buttons']) != 2 or bad:
        fails.append('replay: before solid or dashed is marked the page states the rule: %r' % (bad or got['buttons'])[:3])
    if got['asked'] != 1:
        fails.append('replay: "solid or dashed?" is asked %d times on screen, not once' % got['asked'])
    ends = pg.evaluate('BB.gen.bank(6).map(i => i.key)')
    for key in ends:
        load(6, key)
        axes = pg.evaluate(AXES_JS)
        if axes['bad']:
            fails.append('replay: stage 6 %s: %s' % (key, axes['bad'][0]))
            break
    return fails


# The numbers the student can read on the graph: x in 1s or 2s only, two or more on y, a grid line at each root, none on another.
AXES_JS = r'''() => {
  const q = BB.ui.question(), root = document.querySelector('#plotHolder .maffs-plot') || document.querySelector('#plotHolder');
  const seen = axis => [...root.querySelectorAll('.maffs-plot-tick-' + axis)].filter(t => !t.hasAttribute('data-covered') &&
    getComputedStyle(t).display !== 'none' && getComputedStyle(t).visibility !== 'hidden' && +getComputedStyle(t).opacity > 0);
  const xt = seen('x'), yt = seen('y'), bad = [], xs = xt.map(t => +t.dataset.v).sort((a, b) => a - b), ys = yt.map(t => +t.dataset.v);
  const all = [...root.querySelectorAll('[data-tick=x]')].map(l => +l.dataset.v).sort((a, b) => a - b);
  const step = all.length > 1 ? Math.min(...all.slice(1).map((v, i) => v - all[i])) : 0;
  if (step !== 1 && step !== 2) bad.push('x-axis ticks every ' + step);
  if (xs.length < 3 || xs.slice(1).some((v, i) => v - xs[i] > 2 * step)) bad.push('x-axis numbers ' + JSON.stringify(xs));
  if (ys.length < 2) bad.push('y-axis numbers ' + JSON.stringify(ys));
  const marks = [...root.querySelectorAll('[data-tick=x]')], X = l => +l.getAttribute('x1');     // grid lines carry no value: place each root by the ticks
  const grid = [...root.querySelectorAll('[data-grid=x]')].map(X), m0 = marks[0], m1 = marks[marks.length - 1];
  q.roots.forEach(r => {
    const at = X(m0) + (r - m0.dataset.v) * (X(m1) - X(m0)) / (m1.dataset.v - m0.dataset.v);
    if (!grid.some(g => Math.abs(g - at) < 0.5)) bad.push('no grid line at the root ' + r);
  });
  const boxes = xt.concat(yt).map(t => [t, t.getBoundingClientRect()]);
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i][1], b = boxes[j][1];
    if (a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1) bad.push('labels ' + boxes[i][0].dataset.v + ' and ' + boxes[j][0].dataset.v + ' touch');
  }
  return { bad: bad, xs: xs, ys: ys };
}'''



def plant_game_dash_tells(src):
    a = "stroke-linecap=\"butt\"' + o[2] + '/></svg><span>' + o[0] + '</span>';"
    assert src.count(a) == 1, src.count(a)
    return src.replace(a, "stroke-linecap=\"butt\"' + o[2] + '/></svg><span>' + o[0] + (o[1] ? ': < or >, not included' : ': \\u2264 or \\u2265, included') + '</span>';")


def plant_game_old_grid(src):
    a = "grid: [1, yStep(w)]"
    assert src.count(a) == 1
    return src.replace(a, "grid: 1")


def plant_game_keeps_saying(src):
    a = "    live('');    // nothing said about the last question's line may be heard on this one\n"
    assert src.count(a) == 1
    return src.replace(a, '')


def plant_game_no_pick_hint(src):
    a = "some ? ' Pick an x that makes y a whole number"
    assert src.count(a) == 1
    return src.replace(a, "false ? ' Pick an x that makes y a whole number")


@timed
def check_lines(pg):
    """Stage 5's lines are drawn by the student: two taps (real mouse presses on the crossings, and the keyboard marker), the line's
    own equation in red or green with a cross or a tick, a named slip for each way it can go wrong, delete and one more go, the right
    line drawn beside the second wrong one, and no word in the instruction for x = a or y = b that says which way it runs."""
    fails = []
    items = stage5_items(pg)
    pg.set_viewport_size({'width': 800, 'height': 1100})

    def load(it):
        pg.evaluate('(k) => BB.ui.load(BB.gen.bank(5).find(i => i.key === k))', it['key'])
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)

    def slip():
        return pg.evaluate('(document.querySelector("#feedback [data-help=reason]") || {}).textContent || ""')

    def eqs():
        return pg.evaluate('[...document.querySelectorAll(".rg-eq")].map(e => [e.className, e.textContent])')
    # --- named slips
    variants = []
    xit, yit, sit = find_line_item(items, 'x'), find_line_item(items, 'y'), find_line_item(items, 'slope') or find_line_item(items, 'mx')
    sit = next((i for i in items if i['lines'][0]['kind'] in ('mx', 'sum', 'gen')), None)
    for it, label in ((xit, 'x'), (yit, 'y'), (sit, 'sloping')):
        if not it:
            fails.append('lines: no item whose first line is %s' % label)
            continue
        L = it['lines'][0]
        A, B, C, win = L['A'], L['B'], L['C'], it['win']
        if L['kind'] == 'x':
            cases = [((0, 1, C), 'up and down'), ((1, 0, -C), 'sign'), ((0, 1, -C), 'wrong way round')]
        elif L['kind'] == 'y':
            cases = [((1, 0, C), 'across'), ((0, 1, -C), 'sign'), ((1, 0, -C), 'wrong way round')]
        else:
            cases = [((B, A, C), 'wrong way round'), ((-A, B, C), 'slopes the wrong way'), ((A, B, -C), 'on its own was lost')]
        for (a, b, c), word in cases:
            n3 = norm3(a, b, c)
            if n3 == norm3(A, B, C):
                continue
            pts = two_points(*n3, win)
            if pts:
                variants.append((it, pts, word, n3))
    for it, pts, word, n3 in variants:
        L = it['lines'][0]
        load(it)
        pg.evaluate('(a) => BB.ui.submit(a)', {'pts': pts})
        sl = slip()
        if word not in sl:
            fails.append('lines: %s drawn as %s: the slip is %r (wanted it to say %r)' % (L['tex'], pts, sl[:90], word))
        want = eq_text(*n3, L['kind'] == 'mx')
        live = pg.evaluate('document.getElementById("gLive").textContent')
        if live != 'Your line: %s, not right.' % want:
            fails.append('lines: the line through %s is announced as %r, not %r' % (pts, live, 'Your line: %s, not right.' % want))
        for what, sel in (('the slip', '#feedback [data-help=reason]'), ('the line\'s equation', '.rg-eq'), ('Delete line', '#delBtn')):
            if not is_shown(pg, sel):
                fails.append('lines: after a wrong line %s is not on the screen' % what)
        e = eqs()
        if len(e) != 1 or 'is-wrong' not in e[0][0] or '\u2717' not in e[0][1]:
            fails.append('lines: the wrong line %s has labels %s (one red equation with a cross wanted)' % (pts, e))
        if pg.evaluate('BB.ui.state()') != 'asking' or pg.evaluate('document.getElementById("checkBtn").disabled') is not True:
            fails.append('lines: after a first wrong line the question must wait for the student to delete it (state %s)' % pg.evaluate('BB.ui.state()'))
    # a random wrong point is named and tested
    if sit:
        L = sit['lines'][0]
        load(sit)
        good = two_points(L['A'], L['B'], L['C'], sit['win'])
        bad = [[good[0][0], good[0][1]], [good[1][0], min(sit['win'][1], good[1][1] + 1) if good[1][1] + 1 <= sit['win'][1] else good[1][1] - 1]]
        pg.evaluate('(a) => BB.ui.submit(a)', {'pts': bad})
        if 'is not on' not in slip():
            fails.append('lines: a point off the line is not named and tested: %r' % slip()[:100])
    # --- delete, one more go, then the right line beside the second wrong one
    if xit:
        L = xit['lines'][0]
        load(xit)
        bad = two_points(0, 1, L['C'], xit['win'])
        pg.evaluate('(a) => BB.ui.submit(a)', {'pts': bad})
        pg.evaluate('document.getElementById("delBtn").click()')
        st = pg.evaluate('BB.ui.lineState()')
        marks = [m['id'] for m in (pg.evaluate('BB.ui.graph()')['state'].get('marks') or [])]
        if st['pts'] or eqs() or pg.evaluate('BB.ui.state()') != 'asking' or slip() or any(m in ('UW', 'U') for m in marks):
            fails.append('lines: Delete line left the line %s, labels %s, marks %s or a message %r' % (st, eqs(), marks, slip()[:30]))
        pg.evaluate('(a) => BB.ui.submit(a)', {'pts': bad})
        e = eqs()
        kinds = sorted('right' if 'is-right' in k else 'wrong' for k, _ in e)
        if pg.evaluate('BB.ui.state()') != 'wrong' or kinds != ['right', 'wrong'] or not pg.evaluate('!!document.getElementById("carryBtn")'):
            fails.append('lines: wrong twice should leave the red line and the green one, with Carry on (state %s, labels %s)' % (pg.evaluate('BB.ui.state()'), e))
        if not pg.evaluate('BB.ui.missed()'):
            fails.append('lines: a wrong line did not make the question a miss')
        # the instruction names no direction for x = a
        load(xit)
        if not is_shown(pg, '.ln-how'):
            fails.append('lines: the instruction for the line is not on the screen')
        how = pg.evaluate('document.querySelector(".ln-how").textContent')
        if re.search(r'\b(up|down|across|vertical|horizontal)\b', how, re.I):
            fails.append('lines: the instruction for %s says which way it runs: %r' % (L['tex'], how))
    # --- real taps and the keyboard
    if sit:
        load(sit)
        L = sit['lines'][0]
        good = two_points(L['A'], L['B'], L['C'], sit['win'])
        pg.evaluate('document.querySelector(".maffs-plot").scrollIntoView({block: "center"})')

        def px(x, y):
            g = pg.evaluate('BB.ui.graph()')
            st, r, w = g['state'], g['rect'], g['win']
            vb, bx = st['viewBox'], st['box']
            return (r['left'] + (bx[0] + (x - w['x'][0]) / (w['x'][1] - w['x'][0]) * bx[2]) / vb[0] * r['width'],
                    r['top'] + (bx[1] + (w['y'][1] - y) / (w['y'][1] - w['y'][0]) * bx[3]) / vb[1] * r['height'])
        for q in good:
            pg.mouse.click(*px(*q))
        st = pg.evaluate('BB.ui.lineState()')
        if sorted(map(tuple, st['pts'])) != sorted(map(tuple, good)):
            fails.append('lines: two real taps on %s put the points %s' % (good, st['pts']))
        if pg.evaluate('document.getElementById("checkBtn").disabled'):
            fails.append('lines: Check is not ready with two points placed')
        mid = ((good[0][0] + good[1][0]) / 2, (good[0][1] + good[1][1]) / 2)
        pg.mouse.click(*px(*mid))
        if pg.evaluate('document.getElementById("delAsk").hidden'):
            fails.append('lines: a tap on the drawn line did not ask "Delete this line?"')
        pg.click('#delNo')
        if not pg.evaluate('document.getElementById("delAsk").hidden') or len(pg.evaluate('BB.ui.lineState()')['pts']) != 2:
            fails.append('lines: Keep did not keep the line')
        far = (sit['win'][0] + 1, sit['win'][1] - 1)
        if all(abs(L['A'] * far[0] + L['B'] * far[1] - L['C']) > 3 for _ in [0]):
            pg.mouse.click(*px(*far))
            if not pg.evaluate('document.getElementById("delAsk").hidden') or len(pg.evaluate('BB.ui.lineState()')['pts']) != 2:
                fails.append('lines: a tap away from a drawn line changed something')
        pg.mouse.click(*px(*mid))
        pg.click('#delYes')
        if pg.evaluate('BB.ui.lineState()')['pts']:
            fails.append('lines: Delete did not clear the line')
        # the keyboard: the marker moves a crossing at a time, Enter places a point, and each move is read out
        pg.focus('.maffs-plot')
        pg.keyboard.press('ArrowRight'); pg.keyboard.press('ArrowUp')
        said = pg.evaluate('document.getElementById("gLive").textContent')
        if said != '1, 1':
            fails.append('lines: the marker moved to %r, not "1, 1"' % said)
        pg.keyboard.press('Enter')
        if pg.evaluate('BB.ui.lineState()')['pts'] != [[1, 1]]:
            fails.append('lines: Enter at the marker placed %s' % pg.evaluate('BB.ui.lineState()')['pts'])
        pg.keyboard.press('Enter')
        if pg.evaluate('BB.ui.lineState()')['pts']:
            fails.append('lines: Enter on a placed point did not take it off')
    # --- the solid or dashed step names only the choice made
    if sit:
        load(sit)
        pg.evaluate('() => BB.ui.answer(true)')
        go_on(pg)
        if pg.evaluate('BB.ui.step()') != 'dash':
            fails.append('lines: the step after a line is %s, not dash' % pg.evaluate('BB.ui.step()'))
        L = sit['lines'][0]
        pg.evaluate('(d) => BB.ui.submit({dashed: d})', not L['dashed'])
        sl = slip()
        chosen = 'dashed' if not L['dashed'] else 'solid'
        other = 'solid' if not L['dashed'] else 'dashed'
        if 'You chose %s' % chosen not in sl or other not in sl or ('dashed' in sl and 'solid' in sl and sl.count('line is') != 1):
            fails.append('lines: the wrong choice %s said %r' % (chosen, sl))
        if 'and' in sl.split('.')[0] and chosen in sl.split('.')[0] and other in sl.split('.')[0]:
            fails.append('lines: the slip names both cases: %r' % sl)
        if not pg.evaluate('!!document.getElementById("carryBtn")'):
            fails.append('lines: no Carry on after a wrong dash')
    pg.set_viewport_size({'width': 390, 'height': 844})
    return fails


@timed
def check_tests(pg):
    """Stage 5's working tests the question's own inequality: for every line shown, both sides at the point equal the sides of the
    printed inequality (not a rearranged form), and the wrong-region message gives the same sides."""
    fails = []
    items = pg.evaluate('BB.gen.bank(5)')
    picks = []
    for kind in ('x', 'y', 'mx', 'sum', 'gen'):
        it = next((i for i in items if any(L['kind'] == kind for L in i['lines'])), None)
        if it:
            picks.append(it)
    for it in picks:
        pg.evaluate('(k) => BB.ui.load(BB.gen.bank(5).find(i => i.key === k))', it['key'])
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        for _ in range(12):
            if pg.evaluate('BB.ui.step()') == 'region':
                break
            pg.evaluate('() => BB.ui.answer(true)')
            go_on(pg)
        pg.evaluate('() => BB.ui.answer(false)')
        if not all(pg.evaluate('[...document.querySelectorAll("#feedback .tst")].map(e => (%s)(e))' % VISIBLE_JS)) or not is_shown(pg, '#feedback .tst'):
            fails.append('tests %s: the tests of the working are not on the screen' % it['key'])
        shown = pg.evaluate('[...document.querySelectorAll("#feedback .tst")].map(e => [e.dataset.lhs, e.dataset.rhs, e.dataset.sym, e.textContent])')
        req = next(r for r in it['regions'] if r['required'])
        px, py = req['point']
        if len(shown) != len(it['lines']):
            fails.append('tests %s: %d tests shown for %d lines' % (it['key'], len(shown), len(it['lines'])))
            continue
        for L, (lhs, rhs, sym, text) in zip(it['lines'], shown):
            A, B, C, rel = line_from_tex(L['tex'])
            parts, ops = split_rel(L['tex'])
            lx, ly, lk = lin_terms(parts[0])
            rx, ry, rk = lin_terms(parts[1])
            wl, wr = lx * px + ly * py + lk, rx * px + ry * py + rk
            if (F(lhs), F(rhs)) != (wl, wr) or sym != ops[0]:
                fails.append('tests %s: the test of %s at (%s, %s) shows %s vs %s, the printed inequality gives %s vs %s' % (it['key'], L['tex'], px, py, lhs, rhs, wl, wr))
            if mn(int(wl)) not in text.replace('\u2212', MINUS) or mn(int(wr)) not in text.replace('\u2212', MINUS):
                fails.append('tests %s: the words of the test of %s do not show %s and %s: %r' % (it['key'], L['tex'], wl, wr, text[:60]))
        # a wrong region's message tests the same inequality at its own point
        wrong = next((r for r in it['regions'] if not r['required']), None)
        pg.evaluate('(a) => BB.ui.load(BB.gen.bank(5).find(i => i.key === a))', it['key'])
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        for _ in range(12):
            if pg.evaluate('BB.ui.step()') == 'region':
                break
            pg.evaluate('() => BB.ui.answer(true)')
            go_on(pg)
        pg.evaluate('(l) => BB.ui.submit({letter: l})', wrong['letter'])
        msg = pg.evaluate('(document.querySelector("#feedback [data-help=reason]") || {}).textContent || ""')
        if not is_shown(pg, '#feedback [data-help=reason]'):
            fails.append('tests %s: the wrong-region message is not on the screen' % it['key'])
        w = wrong['wrong']
        if not msg.startswith('You chose %s. Test a point in %s, (%s, %s): is ' % (wrong['letter'], wrong['letter'], mn(wrong['point'][0]), mn(wrong['point'][1]))) \
                or not msg.endswith('so %s is not it.' % wrong['letter']) or mn(w['lhs']) not in msg or mn(w['rhs']) not in msg:
            fails.append('tests %s: the wrong-region message is %r' % (it['key'], msg))
        if not pg.evaluate('document.querySelector("[data-point=TP]") !== null'):
            fails.append('tests %s: the test point is not marked on the graph while the message shows' % it['key'])
    return fails


@timed
def check_misses(pg):
    """A wrong step does not end the question (Stages 3 to 6): the slip, the right version put on the graph or line, and Carry on to the
    next step; one question_answered, correct false; the working and Next after the last step. Stages 1 and 2 (one step) end at once."""
    fails = []
    for stage in (1, 2, 3, 4, 5, 6):
        pg.evaluate('(n) => { window.__ev.length = 0; BB.ui.start(n); }', stage)
        pg.wait_for_function('BB.ui.state() === "asking"', timeout=5000)
        pg.evaluate('BB.ui.answer(false)')
        got = pg.evaluate('({slip: (document.querySelector("#feedback [data-help=reason]") || {}).textContent || "", work: document.querySelectorAll(".fb-work .w").length, '
                          'next: !!document.querySelector("#feedback .fb-next button"), carry: !!document.getElementById("carryBtn"), '
                          'ev: window.__ev.filter(e => e[0] === "question_answered").map(e => e[1].correct)})')
        multi = stage >= 3
        if len(got['slip']) < 15 or got['ev'] != [False]:
            fails.append('misses: stage %d first wrong step gave slip %r and events %s' % (stage, got['slip'][:40], got['ev']))
        if not multi and (got['work'] < 1 or not got['next'] or got['carry']):
            fails.append('misses: stage %d (one step) did not end with the working and Next: %s' % (stage, got))
        # a solving step shows its working at once (BIGGER-BIT-LAST 1); the others show only their own answer
        if multi and stage != 5 and (not got['carry'] or got['next'] or bool(got['work']) != (stage in (3, 4))):
            fails.append('misses: stage %d did not carry on after a wrong step: %s' % (stage, got))
        if stage == 5 and (got['carry'] or got['next'] or pg.evaluate('BB.ui.state()') != 'asking'):
            fails.append('misses: stage 5 should offer another go at a wrong line, not Carry on or Next: %s' % got)
        if not multi:
            continue
        # carry on to the end, answering everything right: the question stays a miss, one event, the working and Next at the end
        for _ in range(30):
            st = pg.evaluate('BB.ui.state()')
            if st == 'asking':
                pg.evaluate('() => BB.ui.answer(true)')
            elif pg.evaluate('!!document.querySelector("#feedback .fb-next button")'):
                break
            else:
                go_on(pg)
        end = pg.evaluate('({work: document.querySelectorAll(".fb-work .w").length, next: !!document.querySelector("#feedback .fb-next button"), '
                          'ev: window.__ev.filter(e => e[0] === "question_answered").map(e => e[1].correct), right: document.getElementById("hudRight").textContent})')
        if end['work'] < 1 or not end['next'] or end['ev'] != [False] or end['right'] != '0':
            fails.append('misses: stage %d after carrying on to the end: %s (the working, Next, one false event and no right-first-time wanted)' % (stage, end))
    return fails


# BIGGER-BIT-LAST 1 and 2, on what is visible, for every item of the stages with more than one step. In the page: each step answered
# wrong (then, separately, right); after a wrong step that is not the last, the right answer is shown; the next step's heading says
# what the student now has; Stage 6's last step shows the inequality and keeps the parts marked on the axis.
CARRIED_JS = r"""async (wrong) => {
  const seen = (e) => { if (!e) return false; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false;
    for (let n = e; n && n !== document.documentElement; n = n.parentElement) { const c = getComputedStyle(n); if (c.display === 'none' || c.visibility === 'hidden' || n.hidden) return false; } return true; };
  const tick = () => new Promise(r => requestAnimationFrame(() => r()));
  const bad = [];
  let items = 0, steps = 0;
  for (const stage of [3, 4, 5, 6]) {
    for (const item of BB.gen.bank(stage)) {
      BB.ui.load(item); items++;
      for (let n = 0; n < 12 && BB.ui.state() === 'asking'; n++) {
        const step = BB.ui.step(), last = step === BB.ui.lastStep(), tag = item.key + ' ' + step + (wrong ? ' wrong' : ' right');
        BB.ui.answer(!wrong);
        if (BB.ui.state() === 'asking' && step === 'line') BB.ui.answer(false);
        steps++;
        if (BB.ui.state() === 'asking') { bad.push(tag + ': not marked'); break; }
        if (!last) {
          if (wrong && step !== 'draw') {
            const a = document.querySelector('#feedback [data-ans]');
            if (!seen(a) || !/ (is|are) .+\./.test(a.textContent)) bad.push(tag + ': the right answer to the step is not shown');
          }
          const b = document.getElementById('carryBtn');
          if (!b) { bad.push(tag + ': no Carry on'); break; }
          b.click(); await tick();
          const had = document.querySelector('#stepNote .had');
          if (!seen(had) || had.textContent.indexOf('You have') !== 0 || had.textContent.length < 12) bad.push(tag + ': the next step does not say what you have (' + (had ? had.textContent : 'nothing') + ')');
        } else if (stage === 6 && !wrong) {
          const w = [...document.querySelectorAll('#feedback .fb-work .w annotation')].filter(e => e.textContent === item.answer.tex);
          if (!w.length || !seen(w[0].closest('.w'))) bad.push(tag + ': the finished inequality is not shown');
          const marked = JSON.stringify(BB.ui.graph().state);
          if (!/"B[012]"/.test(marked) || !/"Z0"/.test(marked)) bad.push(tag + ': the chosen part of the x-axis and its ends are no longer on the graph');
        }
      }
      if (bad.length > 6) break;
    }
  }
  return { bad, items, steps };
}"""


def check_carried(pg):
    fails = []
    for wrong in (True, False):
        got = pg.evaluate(CARRIED_JS, wrong)
        fails += ['carried: ' + b for b in got['bad'][:5]]
        if not got['bad'] and (got['items'] != 192 or got['steps'] < 500):
            fails.append('carried: only %d items and %d steps were walked' % (got['items'], got['steps']))
    return fails


def plant_game_no_carried(src):
    a = "had = last || !right ? '' :"
    assert src.count(a) == 1
    return src.replace(a, "had = true ? '' :")


def plant_game_no_step_answer(src):
    a = "(!last && right ? '<div class=\"fb-line\" data-ans>'"
    assert src.count(a) == 1, src.count(a)
    return src.replace(a, "(false ? '<div class=\"fb-line\" data-ans>'")


def plant_game_s6_no_answer(src):
    a = "else if (q.kind === 'quadratic') l = tex(q.answer.tex);"
    assert src.count(a) == 1
    return src.replace(a, "")


def plant_game_first_wrong_line_ends(src):
    a = "var again = kind === 'line' && !r.ok && LS && !LS.tried;"
    assert src.count(a) == 1
    return src.replace(a, "var again = false;")


def plant_game_dash_both_cases(src):
    a = "if (!ok) slip = 'You chose ' + (a.dashed ? 'dashed' : 'solid') + '. ' + plainTex(L.tex) + (L.dashed ? ': the points on the line are not part of the answer, so the line is dashed.' : ': the points on the line are part of the answer, so the line is solid.');"
    assert src.count(a) == 1, src.count(a)
    return src.replace(a, "if (!ok) slip = 'Solid is for \\u2264 and \\u2265 and dashed is for < and >.';")


def plant_game_test_rearranged(src):
    a = "var sd = G.sides(L, x, y), S = SYMTEX[L.sym], sub;"
    assert src.count(a) == 1
    return src.replace(a, "var sd = { lhs: L.A * x + L.B * y, rhs: L.C }, S = SYMTEX[L.sym], sub;")


def plant_game_r_on_letter(src):
    a = "    glRemove('G' + r.letter);\n    if (dropOthers)"
    assert src.count(a) == 1
    return src.replace(a, "    if (dropOthers)")


def plant_game_letter_on_line(src):
    a = "var segs = glLineSegs(zf);"
    assert src.count(a) == 1
    return src.replace(a, "var segs = [];")


def plant_game_example_unfolded(src):
    a = "if (st.fold || (stage === 5 && exShown > 1)) Array.prototype"
    assert src.count(a) == 1
    return src.replace(a, "if (false) Array.prototype")


def plant_game_wide_stacked(src):
    a = ".qcard:has(.plotbox .maffs-plot){display:grid;"
    assert src.count(a) == 1
    return src.replace(a, ".qcard:has(.plotbox .maffs-plot){display:flex;")


def plant_game_miss_ends_question(src):
    a = "var last = si === stepsOf(Q).length - 1, fb = $('feedback');"
    assert src.count(a) == 1
    return src.replace(a, "var last = si === stepsOf(Q).length - 1 || (!r.ok && Q.kind !== 'region'), fb = $('feedback');")


def plant_game_marks_any_symbol(src):
    a = "ok = a.sym === Q.answer.sym && pairEq(a.value, Q.answer.value);"
    assert src.count(a) == 1
    return src.replace(a, "ok = pairEq(a.value, Q.answer.value);")


def plant_game_double_stop(src):
    a = ".replace(/\\.\\s*$/, '')"
    assert src.count(a) == 1
    return src.replace(a, "")


def plant_game_fb_open_hides_work(src):
    a = ".qcard.fb-open .work .symbols,"
    assert src.count(a) == 1
    return src.replace(a, ".qcard.fb-open .work,.qcard.fb-open .work .symbols,")


def plant_game_example_keeps_first(src):
    a = "        host.innerHTML = ''; host.appendChild(head);\n"
    assert src.count(a) == 1
    return src.replace(a, "")


def plant_game_settle_gone(src):
    a = "    if (control && control.settle) control.settle(r.ok);\n"
    assert src.count(a) == 1
    return src.replace(a, "")


def plant_game_no_finished_line(src):
    a = "if (Q.kind === 'twosided' && Q.window) {\n          var holder"
    assert src.count(a) == 1
    return src.replace(a, "if (false) {\n          var holder")


def plant_game_one_column_stays(src):
    a = '#example.no-fig .panel{'
    assert src.count(a) == 1
    return src.replace(a, '#example.no-fig-off .panel{')


def plant_game_turn_fixed_x(src):
    a = "faces = m && (m[2] === '>' || m[2] === '\\\\ge') ? f(m[1]) : 'x';"
    assert src.count(a) == 1
    return src.replace(a, "faces = 'x';")


def plant_game_slot_stays(src):
    a = "slot.textContent = SYMS[Q.answer.sym][0];"
    assert src.count(a) == 1
    return src.replace(a, "")


def plant_game_example_not_drawn(src):
    a = "      exampleLine(it, it.answer.ineq).sweep();\n"
    assert src.count(a) == 1
    return src.replace(a, "")


def plant_game_example_dealt(src):
    a = "    var d = G.session(n, seed, PER_ROUND), ex = exampleItems(n).map(function (i) { return i.key; }), bank = G.bank(n);"
    assert src.count(a) == 1
    return src.replace(a, "    var d = G.session(n, seed, PER_ROUND), ex = [], bank = G.bank(n);")


def plant_game_hover_unreadable(src):
    a = ".btn.solid:hover:not(:disabled){background:var(--accent);color:var(--on-accent);box-shadow:0 0 0 3px var(--accent-dim)}"
    assert src.count(a) == 1
    return src.replace(a, "")


def plant_game_joke_every_step(src):
    a = "(last ? said(deal('right'), 'right') : '')"
    assert src.count(a) == 1
    return src.replace(a, "said(deal('right'), 'right')")


def plant_game_right_moves_on(src):
    a = "MaffsNext.wrong({ mount: fb.querySelector('.fb-next'), onAdvance: advance, floorMs: 0, label: 'Next \\u2192' });"
    assert src.count(a) == 1, src.count(a)
    return src.replace(a, "MaffsLock.timer(advance, 2000);")


def plant_game_roots_unchecked(src):
    a = "ok = got[0] === Q.roots[0] && got[1] === Q.roots[1];"
    assert src.count(a) == 1
    return src.replace(a, "ok = true;")


def plant_game_marks_any_number(src):
    a = "ok = a.sym === Q.answer.sym && pairEq(a.value, Q.answer.value);"
    return src.replace(a, "ok = a.sym === Q.answer.sym;")


CHECKS = {1: check_stage1, 2: check_stage2, 3: check_stage3, 4: check_stage4, 5: check_stage5, 6: check_stage6}


def whole_answers(banks):
    """Every answer in every stage is a whole number: ends on the lines, solved values, the y values of the points, the roots."""
    fails = []

    def whole(v):
        return F(v[0], v[1]).denominator == 1

    for st, bank in banks.items():
        for it in bank:
            vals = []
            ans = it.get('answer') or {}
            q = ans.get('ineq')
            if q:
                vals += [e['v'] for e in (q['lo'], q['hi']) if e]
            if st == 5:
                vals += [[pt['x'], 1] for L in it['lines'] if L.get('points') for pt in L['points']] + [[pt['y'], 1] for L in it['lines'] if L.get('points') for pt in L['points']]
            if st == 6:
                vals += [[r, 1] for r in it['roots']]
            for v in vals:
                if not whole(v):
                    fails.append('stage %d %s: the answer %s is not a whole number' % (st, it['key'], v))
    return fails


def run(banks):
    fails = []
    for s in range(1, 7):
        fails += CHECKS[s](banks[s])
    return fails + whole_answers(banks)


# ---------------------------------------------------------------- the planted faults
def plant_one_x(banks):
    it = next(i for i in banks[3] if i['working']['route2'])
    r = it['working']['route2']
    r[1] = '0 + 1x'
    return 3, 'a coefficient of 1 written "1x" in the turned-round route'


def plant_unflipped(banks):
    it = next(i for i in banks[3] if i['answer']['coef'] < 0)
    it['answer']['sym'] = it['sym']
    return 3, 'a flipped sign left unflipped in a key'


def plant_circle(banks):
    it = next(i for i in banks[2] if i['kind'] == 'draw')
    q = it['answer']['ineq']
    e = q['lo'] or q['hi']
    e['strict'] = not e['strict']
    return 2, "a circle's fill swapped"


def plant_missing_integer(banks):
    it = banks[1][-1]
    del it['answer']['list'][1]
    return 1, 'a listed integer missing'


def plant_region_side(banks):
    it = banks[5][0]
    it['lines'][0]['side'] = -it['lines'][0]['side']
    return 5, "a region's side swapped"


def plant_point_on_line(banks):
    for it in banks[5]:
        for r in it['regions']:
            L = it['lines'][0]
            for x in range(it['win'][0], it['win'][1] + 1):
                for y in range(it['win'][0], it['win'][1] + 1):
                    if L['A'] * x + L['B'] * y == L['C']:
                        r['point'] = [x, y]
                        return 5, 'a test point on a line'
    raise SystemExit('no plant site')


def plant_three_lines(banks):
    for it in banks[5]:
        if len(it['lines']) != 3:
            continue
        A1, B1, C1 = [it['lines'][0][k] for k in 'ABC']
        A2, B2, C2 = [it['lines'][1][k] for k in 'ABC']
        det = A1 * B2 - A2 * B1
        if det == 0:
            continue
        px, py = F(C1 * B2 - C2 * B1, det), F(A1 * C2 - A2 * C1, det)
        if px.denominator == 1:
            it['lines'][2].update({'A': 1, 'B': 0, 'C': int(px), 'kind': 'x', 'tex': 'x \\ge %d' % px, 'sym': 'ge', 'side': 1, 'dashed': False})
            return 5, 'three lines through one point'
    raise SystemExit('no plant site')


def plant_outside_as_between(banks):
    it = next(i for i in banks[6] if not i['between'])
    ans = it['answer']['set']
    lo, hi = ans[0]['hi'], ans[1]['lo']
    op = ans[0]['hiOpen']
    between_set = [{'lo': lo, 'hi': hi, 'loOpen': op, 'hiOpen': op}]
    it['answer']['set'] = between_set
    return 6, '"outside" keyed as "between"'


def plant_slip_equals_answer(banks):
    it = banks[3][0]
    it['slips'].append({'sym': it['answer']['sym'], 'value': it['answer']['value'], 'why': 'a slip that is the answer'})
    return 3, 'a slip whose value equals the answer'


def plant_half_on_integer_line(banks):
    it = next(i for i in banks[3] if i['step'] == 0.5)
    it['step'] = 1
    return 3, 'a half answer on a line that only snaps to whole numbers'


def s5_line(A, B, C, sym):
    kind = 'x' if B == 0 else 'y' if A == 0 else 'mx' if B == 1 and A != 1 else 'sum' if (A, B) == (1, 1) else 'gen'
    t = {'lt': '<', 'gt': '>', 'le': '\\le', 'ge': '\\ge'}[sym]
    tex = ('x %s %d' % (t, C)) if kind == 'x' else ('y %s %d' % (t, C)) if kind == 'y' else 'x + y %s %d' % (t, C)
    return {'A': A, 'B': B, 'C': C, 'kind': kind, 'sym': sym, 'side': 1 if sym in ('gt', 'ge') else -1, 'dashed': sym in ('lt', 'gt'), 'eq': '', 'tex': tex, 'cross': []}


def s5_plant(banks, lines, win, tag, what):
    it = banks[5][0]
    it['win'] = win
    it['lines'] = lines
    return 5, what, tag


def plant_s5_does_nothing(banks):
    return s5_plant(banks, [s5_line(1, 0, 2, 'ge'), s5_line(1, 0, 4, 'ge')], [-6, 6], 'does nothing', 'a line that does nothing (x >= 2 and x >= 4)')


def plant_s5_sliver(banks):
    return s5_plant(banks, [s5_line(0, 1, 2, 'gt'), s5_line(1, 0, -5, 'lt')], [-6, 6], 'too small', 'a sliver of a region (y > 2 and x < -5)')


def plant_s5_no_point(banks):
    return s5_plant(banks, [s5_line(1, 0, 5, 'gt'), s5_line(1, 0, 6, 'lt')], [-6, 6], 'nothing to test', 'no whole-number point inside (5 < x < 6)')


def plant_s5_same_letter(banks):
    return s5_plant(banks, [s5_line(1, 0, 1, 'gt'), s5_line(1, 0, 3, 'gt')], [-6, 6], 'same letter', 'two inequalities on one letter that are not a band')


def plant_s5_two_crossings(banks):
    it = next(i for i in banks[5] if any(l['kind'] not in ('x', 'y') for l in i['lines']))
    banks[5].remove(it); banks[5].insert(0, it)
    L = next(l for l in it['lines'] if l['kind'] not in ('x', 'y'))
    L['cross'] = L['cross'][:2]
    return 5, 'a sloping line given two crossings', 'crossings'


# The planted game pages, played side by side (the pool is started in main, so the list is read before it forks)
GAME_PLANTS = (plant_game_marks_any_symbol, plant_game_marks_any_number, plant_game_roots_unchecked, plant_game_double_stop, plant_game_slot_stays,
               plant_game_example_not_drawn, plant_game_example_dealt, plant_game_hover_unreadable, plant_game_joke_every_step, plant_game_right_moves_on,
               plant_game_first_wrong_line_ends, plant_game_dash_both_cases, plant_game_dash_tells, plant_game_old_grid, plant_game_keeps_saying, plant_game_no_pick_hint, plant_game_test_rearranged, plant_game_r_on_letter, plant_game_miss_ends_question,
               plant_game_fb_open_hides_work, plant_game_example_keeps_first,
               plant_game_settle_gone, plant_game_no_finished_line, plant_game_one_column_stays, plant_game_turn_fixed_x,
               plant_game_letter_on_line, plant_game_example_unfolded, plant_game_wide_stacked,
               plant_game_no_carried, plant_game_no_step_answer, plant_game_s6_no_answer)

PLANTS = [plant_one_x, plant_s5_does_nothing, plant_s5_sliver, plant_s5_no_point, plant_s5_same_letter, plant_s5_two_crossings, plant_half_on_integer_line, plant_unflipped, plant_circle, plant_missing_integer, plant_region_side, plant_point_on_line, plant_three_lines,
          plant_outside_as_between, plant_slip_equals_answer]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    bc.shard_args(ap)
    args = ap.parse_args()
    data = load_banks()
    banks = {int(k): v for k, v in data['banks'].items()}
    # The units: the banks and their planted faults, the page played through, then each planted page (every one in its own browser).
    units = ['banks', 'game: checks', 'game: labels', 'game: play']
    if not args.no_selftest:
        units += ['plant: ' + p.__name__ for p in GAME_PLANTS]
    shard = bc.Shard(__file__, args)
    mine = shard.pick(units)
    fails = []
    ok = True
    if 'banks' in mine:
        with shard.unit('banks'):
            fails += run(banks) + check_sessions(data) + check_shared()
            print('bigger-bit: %s items (%s); every answer, slip, region and quadratic recomputed from the item\'s own numbers; '
                  '25 seeds of every stage\'s session, 500 deals of Stage 5\'s ramp' % (sum(len(v) for v in banks.values()), ', '.join('%d: %d' % (k, len(v)) for k, v in banks.items())))
            if not args.no_selftest:
                for plant in PLANTS:
                    b = copy.deepcopy(banks)
                    ret = plant(b)
                    stage, what = ret[0], ret[1]
                    hit = CHECKS[stage](b[stage])
                    if hit and len(ret) > 2:       # the plant names the rule that must be the one to catch it
                        hit = [h for h in hit if ret[2] in h]
                    ok = ok and bool(hit)
                    print('  self-test %-46s %s' % (what, ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
                hit = plant_ramp_old_ranking(banks[5])
                ok = ok and bool(hit)
                print('  self-test %-46s %s' % ('stage 5 ranked as before', ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
    for part in ('checks', 'labels', 'play'):
        if 'game: ' + part in mine:
            with shard.unit('game: ' + part):
                fails += check_game(part=part)
    for plant in GAME_PLANTS:
        if 'plant: ' + plant.__name__ not in mine:
            continue
        with shard.unit('plant: ' + plant.__name__):
            hit = _play_plant(GAME_PLANTS.index(plant))
            ok = ok and bool(hit)
            print('  self-test %-46s %s' % (plant.__name__, ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


def _play_plant(i):
    plant = GAME_PLANTS[i]
    return check_game(plant, quick=True, deep=DEEP.get(plant.__name__, ()))


if __name__ == '__main__':
    sys.exit(main())
