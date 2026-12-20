#!/usr/bin/env python3
"""Answer audit by computation (ANSWER-AUDIT-WIDEN batch 11, 20 Dec 2026): the banks whose answers follow from the
question by exact arithmetic are worked out again here, independently of each game's own verifier, with no API.

A finding is a lead for review, not a verdict, and nothing in a bank is changed. It declares no ci-line.

    python -X utf8 scripts/extract-banks.py          # first, writes data/banks/
    python -X utf8 scripts/audit-computed.py         # prints a count per game and every finding
"""
import json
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
