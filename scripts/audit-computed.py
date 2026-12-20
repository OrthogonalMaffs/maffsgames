#!/usr/bin/env python3
"""Answer audit by computation (ANSWER-AUDIT-WIDEN batch 11, 20 Dec 2026): the banks whose answers follow from the
question by exact arithmetic are worked out again here, independently of each game's own verifier, with no API.

A finding is a lead for review, not a verdict, and nothing in a bank is changed. It declares no ci-line.

    python -X utf8 scripts/extract-banks.py          # first, writes data/banks/
    python -X utf8 scripts/audit-computed.py         # prints a count per game and every finding
"""
import json
import math
import os
import random
import re
import sys
from fractions import Fraction

BANKS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'banks')


def groups(slug):
    with open(os.path.join(BANKS, slug + '.json'), encoding='utf-8') as f:
        bank = json.load(f)
    seen = {}
    for level in bank['levels'].values():
        for g in level['groups']:
            seen[(g['variable'], tuple(g['path']))] = g['questions']
    return seen


def items(slug):
    for (variable, _), questions in groups(slug).items():
        for i, q in enumerate(questions):
            yield '%s #%d' % (variable, i), variable, q


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def evaluate(expr, values):
    """A sum of like terms, e.g. "5a + 3b − 2a", at the given letter values."""
    total = 0
    for sign, coefficient, letters in re.findall(r'([+-]?)(\d*)([a-z²³]*)', expr.replace('−', '-').replace(' ', '')):
        if not (coefficient or letters):
            continue
        term = int(coefficient or 1)
        for letter, power in re.findall(r'([a-z])([²³]?)', letters):
            term *= values[letter] ** {'': 1, '²': 2, '³': 3}[power]
        total += -term if sign == '-' else term
    return total


def same(a, b):
    rng = random.Random(1)
    for _ in range(12):
        values = {c: rng.randint(2, 97) for c in 'abcdefghijklmnopqrstuvwxyz'}
        if evaluate(a, values) != evaluate(b, values):
            return False
    return True


def check_prime(q):
    return None   # the bank holds only the number: the game works the answer out itself


def check_fraction(q):
    equal = Fraction(q['n1'], q['d1']) == Fraction(q['n2'], q['d2'])
    return None if equal == q['equiv'] else 'equiv is %s' % q['equiv']


def check_line(q):
    if 'nums' in q:
        return None if sorted(q['nums']) == q['answer'] else 'answer is not the numbers in order'
    want = q['start'] + q['val'] if q['op'] == 'add' else q['start'] - q['val']
    if q['op'] not in ('add', 'sub', 'subtract'):
        return 'unknown op %r' % q['op']
    return None if want == q['answer'] else 'answer %s, worked %s' % (q['answer'], want)


def check_decimal(q):
    if 'suspects' in q:
        values = [Fraction(x) for x in q['sorted']]   # equal values (0.77, 0.770) are meant: the game takes either order
        ok = sorted(q['suspects']) == sorted(q['sorted']) and values == sorted(values)
        return None if ok else 'order wrong, or not the same numbers'
    if 'instruction' in q:
        places = {'whole number': 0, 'tenth': 1, 'hundredth': 2}
        hit = [p for word, p in places.items() if word in q['instruction']]
        dp = re.search(r'(\d) decimal place', q['instruction'])
        if dp:
            hit = [int(dp.group(1))]
        if 'significant figure' in q['instruction']:
            figures = int(re.search(r'(\d) significant', q['instruction']).group(1))
            size, magnitude = abs(Fraction(q['value'])), 0
            while size >= 10:
                size, magnitude = size / 10, magnitude + 1
            while size < 1:
                size, magnitude = size * 10, magnitude - 1
            hit = [figures - 1 - magnitude]
        if len(hit) != 1:
            return 'instruction not understood: %r' % q['instruction']
        step = Fraction(10) ** -hit[0]
        want = (Fraction(q['value']) / step + Fraction(1, 2)).__floor__() * step
        if Fraction(q['answer']) != want:
            return 'answer %s, worked %s' % (q['answer'], float(want))
        equal = [o for o in q['options'] if Fraction(o) == want]
        trailing_zero = [o for o in equal if o != q['answer'] and q['answer'].startswith(o) and set(q['answer'][len(o):]) == {'0'}]
        return None if equal == sorted([q['answer']] + trailing_zero, key=q['options'].index) else 'options equal to the answer: %s' % equal
    return None if q['min'] <= q['value'] <= q['max'] else 'value off the line'


def shape_value(shape, nums):
    """The bank's shape, e.g. "(a*b)/c" or "sqrt(a*b)", with a, b, c, d standing for the numbers in order."""
    if not re.fullmatch(r'(?:sqrt|\*\*|[abcd2()+*/-])+', shape):
        raise ValueError('shape %r not understood' % shape)
    return eval(shape, {'__builtins__': {}, 'sqrt': lambda x: Fraction(float(x) ** 0.5)}, dict(zip('abcd', nums)))


def check_estimate(q):
    faults = []
    for field, nums in (('exact', q['nums']), ('estimate', q['rounded'])):
        worked = shape_value(q['shape'], [Fraction(x) for x in nums])
        shown = Fraction(q[field])
        dp = len(q[field].split('.')[1]) if '.' in q[field] else 0
        if abs(worked - shown) > Fraction(1, 2 * 10 ** dp):
            faults.append('%s %s, worked %.4f' % (field, q[field], float(worked)))
    for given, rounded in zip(q['nums'], q['rounded']):
        g = float(given)
        one_sf = float('%.0e' % g)
        if float(rounded) != one_sf:
            faults.append('%s rounded to %s, one significant figure is %g' % (given, rounded, one_sf))
    return '; '.join(faults) or None


def check_terms(q):
    if 'labels' in q:
        totals = []
        for letter in q['labels']:
            others = {c: 0 for c in 'abcdefghijklmnopqrstuvwxyz'}
            others[letter] = 1
            totals.append(evaluate(q['prompt'], others))
        return None if totals == q['answers'] else 'answers %s, worked %s' % (q['answers'], totals)
    if not same(q['expr'], q['answer']):
        return 'answer %r is not equal to %r' % (q['answer'], q['expr'])
    wrong = [d for d in q['distractors'] if same(q['expr'], d)]
    return 'distractor also right: %s' % wrong if wrong else None


def check_bridges(q):
    degree = {v['id']: 0 for v in q['vertices']}
    near = {v: set() for v in degree}
    for a, b in q['edges']:
        degree[a] += 1
        degree[b] += 1
        near[a].add(b)
        near[b].add(a)
    used = [v for v in degree if degree[v]]
    reached, todo = set(), [used[0]]
    while todo:
        v = todo.pop()
        if v not in reached:
            reached.add(v)
            todo += near[v]
    joined = reached == set(used)
    odd = sorted(v for v in degree if degree[v] % 2)
    faults = []
    if q['hasEulerianPath'] != (joined and len(odd) in (0, 2)):
        faults.append('hasEulerianPath %s' % q['hasEulerianPath'])
    if q['hasEulerianCircuit'] != (joined and not odd):
        faults.append('hasEulerianCircuit %s' % q['hasEulerianCircuit'])
    if sorted(q['oddVertices']) != odd:
        faults.append('oddVertices %s, worked %s' % (q['oddVertices'], odd))
    walk = q.get('sampleSolution')
    if walk:
        left = [frozenset(e) for e in q['edges']]
        for a, b in zip(walk, walk[1:]):
            if frozenset((a, b)) not in left:
                faults.append('sample solution uses a missing edge %s%s' % (a, b))
                break
            left.remove(frozenset((a, b)))
        else:
            if left:
                faults.append('sample solution leaves %d edges' % len(left))
    return '; '.join(faults) or None


def boolean(expr):
    """The bank's LaTeX Boolean expression as Python over A to H: \\overline, \\cdot, + and \\oplus."""
    e = expr.replace(' ', '')
    while '\\overline{' in e:
        e = re.sub(r'\\overline\{([^{}]*)\}', r'(not(\1))', e)
    e = e.replace('\\cdot', ' and ').replace('\\oplus', '!=').replace('+', ' or ')
    if not re.fullmatch(r'(?:not|and|or|!=|[A-H() ])+', e):
        raise ValueError('expression not understood: %r' % expr)
    return e


def check_truth(q):
    names = q['inputs']
    table = lambda expr: [int(bool(eval(boolean(expr), {'__builtins__': {}},
                                        {n: bool(row >> (len(names) - 1 - i) & 1) for i, n in enumerate(names)})))
                          for row in range(2 ** len(names))]
    mine = table(q['expr'])
    faults = [] if mine == q['outputs'] else ['outputs %s, worked %s' % (q['outputs'], mine)]
    faults += ['distractor also right: %s' % d for d in q['distractors'] if table(d) == mine]
    return '; '.join(faults) or None


def check_damage(q):
    if 'optionA' not in q:
        return None   # an interruption card, not a question
    faults, ev = [], {}
    for side in 'AB':
        option = q['option' + side]
        outcomes = option['outcomes']
        total = sum(Fraction(str(o['probability'])) for o in outcomes)
        short = q['escapeEventPossible']   # then what is missing from 1 is the chance of the escape event
        if total - 1 > Fraction(1, 10 ** 6) or (not short and 1 - total > Fraction(1, 10 ** 6)):
            faults.append('track %s probabilities add to %s' % (side, float(total)))
        ev[side] = sum(o['muppets'] * Fraction(str(o['probability'])) for o in outcomes)
        if abs(ev[side] - Fraction(str(option['ev']))) > Fraction(1, 100):
            faults.append('track %s ev %s, worked %.4f' % (side, option['ev'], float(ev[side])))
    higher = 'A' if ev['A'] > ev['B'] else 'B' if ev['B'] > ev['A'] else 'equal'
    if str(q['higherEVOption']).lower() != higher.lower():
        faults.append('higherEVOption %s, worked %s' % (q['higherEVOption'], higher))
    if abs(abs(ev['A'] - ev['B']) - Fraction(str(q['evDifference']))) > Fraction(1, 100):
        faults.append('evDifference %s, worked %.4f' % (q['evDifference'], float(abs(ev['A'] - ev['B']))))
    return '; '.join(faults) or None


GAMES = {'truth-will-set-you-free': check_truth, 'expected-damage': check_damage, 'fraction-equivalence': check_fraction, 'negative-number-line': check_line, 'decimal-detective': check_decimal,
         'estimation-engine': check_estimate, 'like-terms-collector': check_terms, 'seven-bridges': check_bridges}


def close(stored, worked):
    """The stored figure is the worked one to the stored figure's own decimal places."""
    text = str(stored)
    places = len(text.split('.')[1]) if '.' in text and not text.endswith('.0') else 0
    return abs(stored - worked) <= 0.5 * 10 ** -places + 1e-9


def check_gradient(q):
    reading = q['type'] == 'reading'
    a, b = (q['chordA'], q['chordB']) if reading else (q['pointA'], q['pointB'])
    stored = q['gradientShown'] if reading else q['gradient']
    worked = Fraction(str(b['y'] - a['y'])) / Fraction(str(b['x'] - a['x']))
    bad = []
    if not close(stored, float(worked)):
        bad.append('gradient %s, chord gives %.4f' % (stored, float(worked)))
    at = {x: y for x, y in q['points']}
    bad += ['point %s is off the plotted curve data' % pt['label'] for pt in (a, b) if pt['x'] in at and at[pt['x']] != pt['y']]
    right = [o for o in q['interpretations'] if o['correct']]
    if len(right) != 1:
        bad.append('%d interpretations marked correct' % len(right))
    return '; '.join(bad) or None


def check_stats(q):
    f, m, n = q['freqs'], q['midpoints'], sum(q['freqs'])
    bounds = [[float(x) for x in re.findall(r'\d+(?:\.\d+)?', c)] for c in q['classes']]
    bad = ['midpoint %s of %s' % (mid, c) for c, (lo, hi), mid in zip(q['classes'], bounds, m) if abs((lo + hi) / 2 - mid) > 1e-9]
    mean = sum(a * b for a, b in zip(f, m)) / n
    variance = sum(a * b * b for a, b in zip(f, m)) / n - mean ** 2
    for name, stored, worked in (('mean', q['mean'], mean), ('variance', q['variance'], variance), ('sd', q['sd'], variance ** 0.5)):
        if not close(stored, worked):
            bad.append('%s %s, worked %.4f' % (name, stored, worked))
    by_f = q['classes'][f.index(max(f))]
    density = [a / (hi - lo) for a, (lo, hi) in zip(f, bounds)]
    by_d = q['classes'][density.index(max(density))]
    if q['modalClass'] != by_d or by_f != by_d or density.count(max(density)) > 1:
        bad.append('modal class keyed %s; highest frequency %s, highest density %s' % (q['modalClass'], by_f, by_d))
    running = 0
    for c, a in zip(q['classes'], f):
        running += a
        if running >= n / 2:
            break
    if c != q['medianClass']:
        bad.append('median class keyed %s, worked %s' % (q['medianClass'], c))
    return '; '.join(bad) or None


GAMES.update({'gradient-hunter': check_gradient, 'stat-attack': check_stats})


def check_simultaneous(q):
    if 'e' not in q:
        return None   # the A-level and word sets are solved by audit-answers.py
    x, y = q['x'], q['y']
    bad = ['%dx %+dy is not %d at (%s, %s)' % (a, b, c, x, y) for a, b, c in q['e'] if a * x + b * y != c]
    (a1, b1, _), (a2, b2, _) = q['e']
    if a1 * b2 == a2 * b1:
        bad.append('no unique solution')
    if 'elim' in q:
        k = 0 if q['elim'] == 'x' else 1
        if abs(q['e'][0][k] * q['m'][0]) != abs(q['e'][1][k] * q['m'][1]):
            bad.append('multipliers %s do not match the %s terms' % (q['m'], q['elim']))
    for name, k in (('mx', 0), ('my', 1)):
        if name in q and abs(q['e'][0][k] * q[name][0]) != abs(q['e'][1][k] * q[name][1]):
            bad.append('multipliers %s do not match' % name)
    return '; '.join(bad) or None


def check_quadrant(q):
    if 'opts' in q:
        want = '(%d,%d)' % (q['x'], q['y'])
        right = q['opts'][q['correct']].replace(' ', '').replace('\u2212', '-')
        return None if right == want and len(set(q['opts'])) == len(q['opts']) else 'keyed %s for %s' % (right, want)
    if 'verts' in q:
        pts = [(v['x'], v['y']) for v in q['verts']]
        fourth = (q['answer']['x'], q['answer']['y'])
        xs, ys = {p[0] for p in pts + [fourth]}, {p[1] for p in pts + [fourth]}
        if len(set(pts + [fourth])) == 4 and len(xs) == 2 and len(ys) == 2:
            return None
        return 'the four points are not a rectangle'
    return None


def shape_key(pts):
    """The squared side and diagonal lengths: equal for congruent polygons of up to four corners."""
    return sorted((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for i, a in enumerate(pts) for b in pts[i + 1:])


def sides(facts):
    """The three side lengths a triangle's marks fix, sorted; None where they fix only the shape."""
    side = {frozenset(f[1:3]): float(f[3]) for f in facts if f[0] == 'side'}
    angle = {f[1]: math.radians(f[2]) for f in facts if f[0] == 'angle'}
    pairs = [frozenset(p) for p in ((0, 1), (0, 2), (1, 2))]
    for _ in range(3):
        if len(angle) == 2:
            angle[({0, 1, 2} - set(angle)).pop()] = math.pi - sum(angle.values())
        for v in range(3):
            u, w = [x for x in range(3) if x != v]
            opposite, near = frozenset((u, w)), [frozenset((v, u)), frozenset((v, w))]
            if v in angle and opposite not in side and all(n in side for n in near):   # SAS
                b, c = side[near[0]], side[near[1]]
                side[opposite] = math.sqrt(b * b + c * c - 2 * b * c * math.cos(angle[v]))
            if v in angle and abs(angle[v] - math.pi / 2) < 1e-9 and opposite in side:   # RHS
                for one, other in (near, near[::-1]):
                    if one in side and other not in side:
                        side[other] = math.sqrt(side[opposite] ** 2 - side[one] ** 2)
    if len(angle) == 3 and side:   # ASA: every side from one by the sine rule
        known, length = next(iter(side.items()))
        k = length / math.sin(angle[({0, 1, 2} - known).pop()])
        for p in pairs:
            side.setdefault(p, k * math.sin(angle[({0, 1, 2} - p).pop()]))
    return sorted(round(side[p], 6) for p in pairs) if all(p in side for p in pairs) else None


def check_lineup(q):
    if q['stage'] == 3:
        shown = {'AAS': 'ASA', 'AAA': 'NOT_ENOUGH', 'SSA': 'NOT_ENOUGH', 'SAS_right': 'SAS'}.get(q['shown'], q['shown'])
        return None if q['answer'] == shown else 'answer %s, marks shown %s' % (q['answer'], q['shown'])
    if q['stage'] == 1:   # drawn on squared paper, to scale
        keys = {s['n']: shape_key(s['pts']) for s in q['suspects']}
    else:                 # not to scale: the marks alone fix the triangle
        keys = {s['n']: sides(s['facts']) for s in q['suspects']}
    pairs = [[a, b] for a in keys for b in keys if a < b and keys[a] is not None and keys[a] == keys[b]]
    return None if pairs == [sorted(q['pair'])] else 'congruent pairs %s, keyed %s' % (pairs, q['pair'])


def check_shape(q):
    pts = [tuple(p) for p in q['shape']]
    if 'angle' in q:
        turns = (q['angle'] // 90) % 4   # anticlockwise; "clockwise" items are stored as the matching angle
        def turn(p):
            x, y = p[0] - q['cx'], p[1] - q['cy']
            for _ in range(turns):
                x, y = -y, x
            return (x + q['cx'], y + q['cy'])
        want = sorted(turn(p) for p in pts)
        right = sorted(tuple(p) for p in q['correct'])
        bad = [] if right == want else ['rotation keyed %s, worked %s' % (right, want)]
        if any(sorted(tuple(p) for p in w) == want for w in q['wrongs']):
            bad.append('a wrong option is the answer')
        return '; '.join(bad) or None
    return None   # translation, reflection and enlargement answers are worked out by the page itself


def project(activities):
    early, order = {}, list(activities)
    while order:
        for a in [a for a in order if all(d in early for d in a['depends'])]:
            early[a['id']] = max([early[d] for d in a['depends']], default=0) + a['dur']
            order.remove(a)
    end = max(early.values())
    late = {}
    for a in sorted(activities, key=lambda a: -early[a['id']]):
        late[a['id']] = min([late[b['id']] - b['dur'] for b in activities if a['id'] in b['depends']], default=end)
    return end, {a['id']: late[a['id']] - early[a['id']] for a in activities}


def check_gantt(q):
    end, floats = project(q['activities'])
    bad = []
    if end != q['projectDur']:
        bad.append('duration %s, worked %s' % (q['projectDur'], end))
    if {k: v for k, v in floats.items() if v} != {k: v for k, v in q['floats'].items() if v}:
        bad.append('floats %s, worked %s' % (q['floats'], floats))
    if sorted(q['criticalPath']) != sorted(k for k, v in floats.items() if v == 0):
        bad.append('critical path %s, worked %s' % (q['criticalPath'], sorted(k for k, v in floats.items() if v == 0)))
    return '; '.join(bad) or None


GAMES.update({'simultaneous-solver': check_simultaneous, 'four-quadrant-explorer': check_quadrant,
              '3-gon-line-up': check_lineup, 'shape-shifter': check_shape, 'glorious-gantt': check_gantt})


def main():
    findings = 0
    for slug, check in GAMES.items():
        total, bad = 0, []
        for where, _, q in items(slug):
            total += 1
            try:
                why = check(q)
            except Exception as e:   # a shape this script does not understand is reported, never passed
                why = 'not checked: %s: %s' % (type(e).__name__, e)
            if why:
                bad.append('  %s %s: %s' % (where, q.get('id', ''), why))
        print('%s: %d items, %d findings' % (slug, total, len(bad)))
        print('\n'.join(bad)) if bad else None
        findings += len(bad)
    print('total findings: %d' % findings)
    return 0


if __name__ == '__main__':
    sys.exit(main())
