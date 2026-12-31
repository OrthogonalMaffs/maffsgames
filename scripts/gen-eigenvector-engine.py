#!/usr/bin/env python3
"""Fifteen more eigenvectors for Eigenvector Engine, 40 in the bank (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-eigenvector-engine.py            # print them
    python scripts/gen-eigenvector-engine.py --write    # add them to the game's bank

The bank's own shape with new matrices (whole, different eigenvalues; mostly both of each matrix's) and its worked
lines. Each wrong option is one of its slips: the other eigenvalue's vector, the components swapped, one sign flipped,
the row's coefficients read as the vector. Fixed seed, never a matrix the bank has.
scripts/verify-eigenvector-engine.py recomputes every item with SymPy.
"""
import math
import os
import random
import re
import sys

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'eigenvector-engine', 'index.html')
SEED = 20261230
NEW = 15


def eigen(m):
    (a, b), (c, d) = m
    tr, det = a + d, a * d - b * c
    disc = tr * tr - 4 * det
    if disc <= 0 or math.isqrt(disc) ** 2 != disc or (tr + math.isqrt(disc)) % 2:
        return None
    return (tr + math.isqrt(disc)) // 2, (tr - math.isqrt(disc)) // 2


def low(x, y):
    g = math.gcd(x, y)
    return (x // g, y // g)


def parallel(u, v):
    return u[0] * v[1] == u[1] * v[0]


def key_of(m, lam):
    p, q = m[0][0] - lam, m[0][1]
    x, y = low(q, -p)
    return (-x, -y) if x < 0 and y < 0 or (x < 0 and y == 0) else (x, y)


def term(k, v):
    return ('' if k == 1 else '-' if k == -1 else str(k)) + v


def row_line(p, q):
    eq = term(p, 'x') + (' + ' if q > 0 else ' - ') + term(abs(q), 'y') + ' = 0'
    if q % p == 0:
        then = 'x = ' + term(-q // p, 'y')
    elif p % q == 0:
        then = 'y = ' + term(-p // q, 'x')
    else:
        g = math.gcd(p, q) * (1 if p > 0 else -1)
        then = term(p // g, 'x') + ' = ' + term(-q // g, 'y')
    return 'Row 1: \\(%s \\Rightarrow %s\\)' % (eq, then)


def column(v):
    return '\\begin{pmatrix} %d \\\\ %d \\end{pmatrix}' % v


def shifted(lam):
    if lam < 0:
        return 'A + %sI' % ('' if lam == -1 else -lam)
    return 'A - %sI' % ('' if lam == 1 else lam)


def make(rng, m, lam, other):
    key = key_of(m, lam)
    p, q = m[0][0] - lam, m[0][1]
    pool = [key_of(m, other), (key[1], key[0]), (key[0], -key[1]), low(p, q), (1, 1), (1, 0)]
    wrong = []
    for v in pool:
        if not parallel(v, key) and not any(parallel(v, w) for w in wrong) and len(wrong) < 3:
            wrong.append(v)
    (a, b), (c, d) = m
    lines = ['\\(%s = \\begin{pmatrix} %d & %d \\\\ %d & %d \\end{pmatrix}\\)' % (shifted(lam), p, q, c, d - lam),
             row_line(p, q), '\\(\\mathbf{v} = %s\\)' % column(key)]
    return m, lam, column(key), [column(v) for v in wrong], lines


def items(have):
    rng, seen, out = random.Random(SEED), set(have), []
    for _ in range(20000):
        m = [[rng.randint(-3, 7), rng.randint(-4, 5)], [rng.randint(-4, 5), rng.randint(-3, 7)]]
        e = eigen(m)
        if not e or str(m) in seen or 0 in e or not m[0][1] or not m[1][0]:
            continue
        if any(m[0][0] == lam or max(map(abs, key_of(m, lam))) > 5 for lam in e):
            continue
        seen.add(str(m))
        for lam, other in (e, e[::-1]):
            if len(out) < NEW:
                out.append(make(rng, m, lam, other))
        if len(out) == NEW:
            return out
    raise SystemExit('could not make %d' % NEW)


def js(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def main():
    html = open(GAME, encoding='utf-8', newline='').read()
    have = [str([[int(a), int(b)], [int(c), int(d)]]) for a, b, c, d, gen
            in re.findall(r'\{m:\[\[(-?\d+),(-?\d+)\],\[(-?\d+),(-?\d+)\]\],(gen:true,)?', html) if not gen]
    new = items(have)
    for m, lam, key, wrong, lines in new:
        print(m, 'lambda', lam, '| answer', key, '| wrong', ' ; '.join(wrong), '| working', ' / '.join(lines))
    if '--write' in sys.argv:
        if 'gen:true' in html:
            raise SystemExit('already written')
        rows = ''.join('{m:[[%d,%d],[%d,%d]],gen:true,lam:%d,c:%s,d:[%s],s:[%s]},\n' % (
            m[0][0], m[0][1], m[1][0], m[1][1], lam, js(key), ','.join(map(js, wrong)), ','.join(map(js, lines)))
            for m, lam, key, wrong, lines in new)
        start = html.index('const QS=[')
        end = html.index('\n];', start)
        open(GAME, 'w', encoding='utf-8', newline='').write(html[:end] + '\n' + rows.rstrip('\n') + html[end:])


if __name__ == '__main__':
    main()
