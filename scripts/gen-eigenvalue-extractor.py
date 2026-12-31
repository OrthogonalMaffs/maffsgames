#!/usr/bin/env python3
"""Fifteen more characteristic equations for Eigenvalue Extractor, 40 in the bank (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-eigenvalue-extractor.py            # print them
    python scripts/gen-eigenvalue-extractor.py --write    # add them to the game's bank

The bank's own shapes with new numbers; each wrong option is one of the bank's slips. Fixed seed, and never an equation
the bank already asks. scripts/verify-eigenvalue-extractor.py solves every equation in SymPy.
"""
import os
import random
import re
import sys

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'eigenvalue-extractor', 'index.html')
SEED = 20261230
SHAPES = ['positive'] * 3 + ['negative'] + ['mixed'] * 2 + ['repeated'] * 3 + ['zero', 'squares', 'complex'] + ['formula'] * 3

L = '\\lambda'


def eq(b, c):
    """lambda^2 + b lambda + c = 0, as the bank writes it."""
    out = L + '^2'
    if b:
        out += ' %s %s%s' % ('-' if b < 0 else '+', '' if abs(b) == 1 else abs(b), L)
    if c:
        out += ' %s %d' % ('-' if c < 0 else '+', abs(c))
    return out + ' = 0'


def pair(a, b):
    return '%s = %s, %s = %s' % (L, a, L, b)


def rep(a):
    return '%s = %s \\text{ (repeated)}' % (L, a)


def factor(r):
    return '(%s %s %d)' % (L, '-' if r > 0 else '+', abs(r))


def formula(b, disc):
    return '%s = \\dfrac{%d \\pm \\sqrt{%d}}{2}' % (L, -b, disc)


def make(rng, shape):
    """(equation, key, three wrong options, worked lines)"""
    if shape in ('positive', 'negative', 'mixed'):
        while True:
            r, s = rng.randint(1, 9), rng.randint(2, 9)
            if shape == 'negative':
                r, s = -r, -s
            if shape == 'mixed':
                s = -s
            if r != s and r + s != 0 and abs(r) != 1:
                break
        flipped = pair(-r, -s)
        other = pair(r, -s) if shape != 'mixed' else pair(r + s, r * s)
        wrong = [pair(1 if r * s > 0 else -1, abs(r * s)), flipped, other]
        return eq(-(r + s), r * s), pair(r, s), wrong, [factor(r) + factor(s) + ' = 0', '%s = %d \\text{ or } %s = %d' % (L, r, L, s)]
    if shape == 'repeated':
        r = rng.choice([-7, -6, -5, -4, -3, 6, 7, 8, 9])
        wrong = [pair(r, 2 * r), pair(r * r, 1), rep(-r)]
        return eq(-2 * r, r * r), rep(r), wrong, [factor(r) + '^2 = 0']
    if shape == 'zero':
        k = rng.choice([-7, -6, -4, -3, 3, 4, 6, 7])
        line = '%s(%s %s %d) = 0' % (L, L, '-' if k > 0 else '+', abs(k))
        return eq(-k, 0), pair(0, k), [rep(k), pair(-k, 0), pair(1, k)], [line, '%s = 0 \\text{ or } %s = %d' % (L, L, k)]
    if shape == 'squares':
        k = rng.randint(3, 9)
        wrong = [pair(k * k, 0), rep(k), pair(-k * k, k * k)]
        return eq(0, -k * k), pair(k, -k), wrong, ['(%s - %d)(%s + %d) = 0' % (L, k, L, k)]
    if shape == 'complex':
        k = rng.randint(2, 7)
        wrong = [pair(k, -k), rep('%di' % k), rep(0)]
        return (eq(0, k * k), pair('%di' % k, '-%di' % k), wrong,
                ['%s^2 = -%d' % (L, k * k), '%s = \\pm %di' % (L, k)])
    while True:                                          # formula: no whole-number factors, nothing to cancel
        b, c = rng.choice([-9, -7, -5, -3, 3, 5, 7, 9]), rng.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        disc, slip = b * b - 4 * c, b * b + 4 * c
        square_free = lambda n: all(n % (p * p) for p in (2, 3, 5, 7))
        if disc > 0 and slip > 0 and square_free(disc) and disc != slip:
            break
    wrong = [formula(-b, disc), formula(b, slip), pair(-b, c)]
    step = '%s = \\dfrac{%d \\pm \\sqrt{%d %s %d}}{2} = \\dfrac{%d \\pm \\sqrt{%d}}{2}' % (
        L, -b, b * b, '+' if c < 0 else '-', abs(4 * c), -b, disc)
    return eq(b, c), formula(b, disc), wrong, [step]


def js_str(s):
    return "'%s'" % s.replace('\\', '\\\\').replace("'", "\\'")


def build(src):
    rng = random.Random(SEED)
    seen = {m for line in src.split('\n') if 'gen:true' not in line for m in re.findall(r"^\{eq:('(?:[^'\\]|\\.)*')", line)}
    out = []
    for shape in SHAPES:
        while True:                                      # never an equation the bank already asks
            e, key, wrong, steps = make(rng, shape)
            if js_str(e) not in seen and len({key, *wrong}) == 4:
                break
        seen.add(js_str(e))
        out.append('{eq:%s,c:%s,d:[%s],s:[%s],gen:true},' % (
            js_str(e), js_str(key), ','.join(map(js_str, wrong)), ','.join(map(js_str, steps))))
    return out


def main():
    with open(GAME, encoding='utf-8', newline='') as fh:
        src = fh.read()
    rows = build(src)
    print('\n'.join(rows))
    if '--write' not in sys.argv:
        return 0
    if 'gen:true' in src:
        sys.exit('the items are already in the bank')
    end = src.index('\n];', src.index('const QS=['))
    with open(GAME, 'w', encoding='utf-8', newline='') as fh:
        fh.write(src[:end] + '\n' + '\n'.join(rows) + src[end:])
    return 0


if __name__ == '__main__':
    sys.exit(main())
