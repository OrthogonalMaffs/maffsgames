#!/usr/bin/env python3
"""Fourteen more matrices for Characteristic Quest, 40 in the bank (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-characteristic-quest.py            # print them
    python scripts/gen-characteristic-quest.py --write    # add them to the game's bank

The bank's own shapes with new numbers, its worked lines and its notes; each wrong option is one of its slips (the sign
of the trace, the bc term left out or added, trace and determinant swapped). Fixed seed, never a matrix the bank has.
scripts/verify-characteristic-quest.py recomputes every item with SymPy.
"""
import os
import random
import re
import sys

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'characteristic-quest', 'index.html')
SEED = 20261230
SHAPES = ['general'] * 6 + ['negative'] * 3 + ['symmetric'] * 2 + ['triangular', 'singular', 'opposite']
L = '\\lambda'


def eq(tr, det):
    """lambda^2 - tr lambda + det = 0, as the bank writes it."""
    out = L + '^2'
    if tr:
        out += ' %s %s%s' % ('-' if tr > 0 else '+', '' if abs(tr) == 1 else abs(tr), L)
    if det:
        out += ' %s %d' % ('-' if det < 0 else '+', abs(det))
    return out + ' = 0'


def expansion(a, b, c, d):
    """The two worked lines of a matrix with b and c both non-zero."""
    head = '(%d-%s)(%d-%s) - (%d)(%d)' % (a, L, d, L, b, c)
    mid = '%d - %s%s + %s^2 %s %d' % (a * d, '' if abs(a + d) == 1 else a + d, L, L, '-' if b * c > 0 else '+', abs(b * c))
    return [head + ' = ' + mid, '= ' + eq(a + d, a * d - b * c)]


def draw(rng, shape):
    lo, hi = (1, 8)
    while True:
        a, d = rng.randint(lo, hi), rng.randint(lo, hi)
        b, c = rng.randint(lo, 6), rng.randint(lo, 6)
        if shape == 'negative':
            b = -b
        if shape == 'symmetric':
            c = b
        if shape == 'triangular':
            c = 0
        if shape == 'singular':
            a, d = c * rng.randint(1, 3), 0
            d = b * c // a if a and b * c % a == 0 else 0
        tr, det = a + d, a * d - b * c
        if not d or tr < 2 or abs(det) > 60:
            continue
        if shape in ('general', 'negative', 'symmetric') and det == 0:
            continue
        if shape == 'general' and det < 0:
            continue
        if shape == 'opposite' and det >= 0:
            continue
        if shape == 'singular' and (det != 0 or a * d == b * c == tr):
            continue
        return a, b, c, d


def make(rng, shape):
    """(matrix, key, three wrong options, worked lines, note or None)"""
    a, b, c, d = draw(rng, shape)
    tr, det = a + d, a * d - b * c
    key, note = eq(tr, det), None
    if shape == 'triangular':
        lines = [r'\text{Upper triangular: }(%d-%s)(%d-%s) = %s' % (a, L, d, L, key)]
        wrong = [eq(-tr, det), eq(det, tr), eq(tr, det + b)]
    else:
        lines = expansion(a, b, c, d)
        wrong = [eq(-tr, det), eq(tr, a * d), eq(tr, a * d + b * c)]
        if shape == 'singular':
            note = 'Det(A) = 0, so one eigenvalue is 0 — singular matrix.'
        if shape == 'negative':
            note = ('Watch the sign: subtracting (%d)(%d)' % (b, c)).replace('-', '−') + ' means adding %d.' % (-b * c)
        if shape == 'symmetric':
            note = 'Real symmetric matrix — eigenvalues are always real.'
        if shape == 'opposite':
            note = ('Negative determinant (%d-%d = %d) means the eigenvalues have opposite signs.' % (a * d, b * c, det)).replace('-', '−')
    return [[a, b], [c, d]], key, wrong, lines, note


def js(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def items(have):
    rng, seen, out = random.Random(SEED), set(have), []
    for shape in SHAPES:
        for _ in range(500):
            m, key, wrong, lines, note = make(rng, shape)
            if str(m) not in seen and len({key, *wrong}) == 4:
                break
        else:
            raise SystemExit('no new %s item' % shape)
        seen.add(str(m))
        out.append((m, key, wrong, lines, note))
    return out


def main():
    html = open(GAME, encoding='utf-8', newline='').read()
    have = [str([[int(a), int(b)], [int(c), int(d)]]) for a, b, c, d, gen
            in re.findall(r'\{m:\[\[(-?\d+),(-?\d+)\],\[(-?\d+),(-?\d+)\]\],(gen:true,)?', html) if not gen]
    new = items(have)
    for m, key, wrong, lines, note in new:
        print(m, '| answer', key, '| wrong', ' ; '.join(wrong), '| working', ' / '.join(lines), '|', note or '')
    if '--write' in sys.argv:
        if 'gen:true' in html:
            raise SystemExit('already written')
        rows = ''.join('{m:[[%d,%d],[%d,%d]],gen:true,c:%s,d:[%s],s:[%s]%s},\n' % (
            m[0][0], m[0][1], m[1][0], m[1][1], js(key), ','.join(map(js, wrong)), ','.join(map(js, lines)),
            ',mc:' + js(note) if note else '') for m, key, wrong, lines, note in new)
        mark = '\n];\n\nlet pool=[]'
        assert html.count(mark) == 1
        open(GAME, 'w', encoding='utf-8', newline='').write(html.replace(mark, '\n' + rows.rstrip('\n') + mark))


if __name__ == '__main__':
    main()
