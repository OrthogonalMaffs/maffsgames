#!/usr/bin/env python3
"""Twenty-seven more Matrix Crunch questions, 40 a level (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-matrix-crunch.py            # print them
    python scripts/gen-matrix-crunch.py --write    # add them to the game's bank

The shapes, contexts and questions are the bank's own, with new numbers; each wrong option is a named slip. Prose in a
worked step is inside \\text{}, so it renders with its spaces. Fixed seed. scripts/verify-matrix-crunch.py recomputes
every key from the item's own matrix or system.
"""
import os
import random
import re
import sys
from fractions import Fraction

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'matrix-crunch', 'index.html')
SEED = 20261230

# level -> [(context, question, singular, symmetric)]; None: Further Maths items carry no context
DET = {'further': [(None, 'Find the determinant', False, False)],
       'level4': [('This matrix represents a 2D transformation.', 'Find the determinant (area scale factor)', False, False),
                  ('Impedance matrix for a two-port network.', 'Find the determinant', False, True),
                  ('Stiffness matrix for a beam element.', 'Find the determinant', True, True),
                  ('Material compliance matrix.', 'Find the determinant', False, True),
                  ('Circuit mesh equations matrix.', 'Find the determinant', False, False),
                  ('Load distribution matrix.', 'Find the determinant', True, False),
                  ('Transfer function coefficients.', 'Find the determinant', False, False),
                  ('This matrix represents a 2D transformation.', 'Find the determinant (area scale factor)', False, False)]}
INV = {'further': [(None, False, False), (None, True, False)],
       'level4': [('To reverse this transformation, find the inverse.', False, False),
                  ('Find the inverse to decode the signal.', False, False),
                  ('Compliance matrix. Invert to find stiffness.', False, True),
                  ('Heat transfer coefficient matrix.', True, False),
                  ('To reverse this transformation, find the inverse.', False, False),
                  ('Find the inverse to decode the signal.', False, False)]}
MESH = "Kirchhoff's voltage law gives these mesh equations. Solve for the currents."
# level -> [(context, letter, which unknown, unit, its TeX)]
CRAMER = {'further': [(None, ('x', 'y'), 0, None, None), (None, ('x', 'y'), 1, None, None)],
          'level4': [(MESH, ('I_1', 'I_2'), 0, 'amps', 'A'), (MESH, ('I_1', 'I_2'), 1, 'amps', 'A'),
                     ('Equilibrium equations for a structural joint.', ('F_1', 'F_2'), 0, 'kN', 'kN'),
                     ('Equilibrium equations for a structural joint.', ('F_1', 'F_2'), 1, 'kN', 'kN'),
                     ('Resistance network equations.', ('R_1', 'R_2'), 0, 'Ω', 'Ω'),
                     ('Heat transfer between two nodes.', ('T_1', 'T_2'), 0, '°C', '°C'),
                     ('Heat transfer between two nodes.', ('T_1', 'T_2'), 1, '°C', '°C'),
                     ('These equations describe a redundant system.', ('x', 'y'), None, None, None)]}


def n(x):
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ('%.6f' % float(x)).rstrip('0').rstrip('.')


def par(x):
    return '(%s)' % n(x)


def key(x):
    """A value as the bank writes a key: an integer, or a stacked fraction."""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return '%s\\dfrac{%d}{%d}' % ('-' if x < 0 else '', abs(x.numerator), x.denominator)


def pmat(m):
    return '\\begin{pmatrix}%s&%s\\\\%s&%s\\end{pmatrix}' % tuple(n(e) for row in m for e in row)


def three(correct, candidates):
    out = []
    for c in candidates:
        if c != correct and c not in out:
            out.append(c)
    return out[:3] if len(out) >= 3 else None


def draw_matrix(rng, singular, symmetric):
    while True:
        if singular:
            a, b, k = rng.randint(1, 6), rng.randint(1, 6), rng.choice([2, 3])
            m = [[k * a, k * b], [a, b]]
            if symmetric:
                m = [[a * k * k, a * k], [a * k, a]]
        else:
            a, b, c, d = [rng.choice([-5, -4, -3, -2, 1, 2, 3, 4, 5, 6, 7]) for _ in range(4)]
            if symmetric:
                a, d, b = rng.randint(2, 7), rng.randint(2, 7), rng.choice([-3, -2, -1, 1, 2, 3])
                c = b
            m = [[a, b], [c, d]]
        (a, b), (c, d) = m
        if (a * d - b * c == 0) == singular and (singular or (a != d and a * d - b * c > 0)):
            return m


def det_item(rng, ctx, ask, singular, symmetric):
    while True:
        m = draw_matrix(rng, singular, symmetric)
        (a, b), (c, d) = m
        det = a * d - b * c
        wrong = three(det, [a * d + b * c, b * c - a * d, a * d, (a + d) - (b + c), a * b - c * d, 2 * a * d])
        if wrong:
            break
    first = '\\det = %s%s - %s%s' % (par(a), par(d), par(b), par(c))
    if singular:
        steps = ['%s = 0' % first, '\\text{This matrix is singular — it has no inverse}']
    else:
        mid = '= %s %s %s = %s' % (n(a * d), '+' if b * c < 0 else '-', n(abs(b * c)), n(det))
        steps = [first, mid]
    return dict(m=m, ctx=ctx, ask=ask, correct=n(det), d=[n(w) for w in wrong], steps=steps, singular=singular)


def inv_item(rng, ctx, singular, symmetric):
    while True:
        m = draw_matrix(rng, singular, False if singular else symmetric)
        (a, b), (c, d) = m
        det = a * d - b * c
        if a != d and b and c and (singular or det in (2, 4, 5, 10, 11, 13)):
            break
    adj = [[d, -b], [-c, a]]
    if singular:
        correct = 'Singular — no inverse exists'
        wrong = ['\\dfrac{1}{0}' + pmat(adj), pmat(adj), pmat([[-d, b], [c, -a]])]
        steps = ['\\det = %s%s - %s%s = 0' % (par(a), par(d), par(b), par(c)), '\\text{This matrix is singular — no inverse exists}']
    else:
        over = '\\dfrac{1}{%s}' % n(det)
        correct = over + pmat(adj)
        wrong = [pmat(adj), over + pmat([[a, -b], [-c, d]]), over + pmat([[d, b], [c, a]])]
        steps = ['\\det = %s%s - %s%s = %s' % (par(a), par(d), par(b), par(c), n(det)),
                 '\\text{Adjugate: } ' + pmat(adj),
                 '\\text{Inverse} = %s \\times \\text{adjugate}' % over]
    return dict(m=m, ctx=ctx, ask='Find the inverse', correct=correct, d=wrong, steps=steps, singular=singular)


def equation(a, b, r, vs):
    t = lambda c, v: (v if abs(c) == 1 else '%d%s' % (abs(c), v))
    return '%s%s %s %s = %d' % ('-' if a < 0 else '', t(a, vs[0]), '-' if b < 0 else '+', t(b, vs[1]), r)


def cramer_item(rng, ctx, vs, which, unit, unit_tex):
    if which is None:                                    # the redundant system
        total, k = rng.randint(3, 9), rng.choice([3, 4])
        return dict(sys=[equation(k, k, k * total, vs), equation(1, 1, total, vs)], ctx=ctx, ask='What happens?',
                    correct='Infinite solutions (D = 0)',
                    d=['Exactly one solution, x = %d, y = 0' % total, 'No solution',
                       'Exactly one solution, x = 0, y = %d' % total],
                    steps=['D = %d - %d = 0' % (k, k), '\\text{The equations are identical when simplified}',
                           '\\text{Infinitely many solutions}'], singular=True)
    engineering = unit is not None
    while True:
        coef = [1, 2, 3, 4, 5] if engineering else [-4, -3, -2, 1, 2, 3, 4, 5]
        a, b, c, d = [rng.choice(coef) for _ in range(4)]
        x = rng.randint(1, 12) if engineering else rng.choice([-4, -3, -2, 2, 3, 4, 5, 6])
        y = rng.randint(1, 12) if engineering else rng.choice([-4, -3, -2, 2, 3, 4, 5, 6])
        det = a * d - b * c
        if det <= 1 or x == y:
            continue
        r1, r2 = a * x + b * y, c * x + d * y
        if r1 <= 0 or r2 <= 0:
            continue
        sol = [x, y][which]
        top = sol * det
        wrong = three(key(sol), [key([y, x][which]), key(top), key(-sol),
                                 key(Fraction(top, a * d + b * c)) if a * d + b * c else key(sol), key(sol + 1)])
        if wrong:
            break
    v = vs[which]
    if which == 0:
        line = '%s%s - %s%s = %d' % (par(r1), par(d), par(b), par(r2), top)
    else:
        line = '%s%s - %s%s = %d' % (par(a), par(r2), par(r1), par(c), top)
    end = '%s = \\dfrac{%d}{%d} = %d' % (v, top, det, sol)
    if unit:
        end += ' \\text{ %s}' % unit_tex
    pretty = v.replace('_1', '₁').replace('_2', '₂')
    ask = 'Find %s (%s)' % (pretty, unit) if unit else "Find %s using Cramer's rule" % v
    return dict(sys=[equation(a, b, r1, vs), equation(c, d, r2, vs)], ctx=ctx, ask=ask, correct=key(sol), d=wrong,
                steps=['D = %s%s - %s%s = %d' % (par(a), par(d), par(b), par(c), det), 'D_{%s} = %s' % (v, line), end],
                singular=False)


def subject(line):
    """The matrix or system a bank line asks about, as written."""
    found = re.search(r'(?:m|sys):\[(.*?)\]\]?,(?:ctx|ask):', line)
    return found.group(1).rstrip(']') if found else None


def build():
    rng = random.Random(SEED)
    with open(GAME, encoding='utf-8') as fh:
        seen = {subject(l) for l in fh if 'gen:true' not in l} - {None}

    def fresh(make, spec):
        while True:                                      # never a matrix or system the bank already asks about
            q = make(rng, *spec)
            s = subject(js_item(q))
            if s not in seen:
                seen.add(s)
                return q

    return {level: {kind: [fresh(make, spec) for spec in specs[level]]
                    for kind, make, specs in (('det', det_item, DET), ('inv', inv_item, INV), ('cramer', cramer_item, CRAMER))}
            for level in ('further', 'level4')}


def js_str(s):
    s = s.replace('\\', '\\\\').replace("'", "\\'")
    return "'%s'" % ''.join(c if c in '—' or ord(c) < 128 else '\\u%04x' % ord(c) for c in s)


def js_item(q):
    parts = []
    if 'm' in q:
        parts.append('m:[%s]' % ','.join('[%s]' % ','.join(n(e) for e in row) for row in q['m']))
    else:
        parts.append('sys:[%s]' % ','.join(map(js_str, q['sys'])))
    if q['ctx']:
        parts.append('ctx:' + js_str(q['ctx']))
    parts += ['ask:' + js_str(q['ask']), 'correct:' + js_str(q['correct']),
              'd:[%s]' % ','.join(map(js_str, q['d'])), 'steps:[%s]' % ','.join(map(js_str, q['steps']))]
    if q['singular']:
        parts.append('singular:true')
    parts.append('gen:true')                             # written here, not by hand
    return '  {%s},' % ','.join(parts)


def main():
    built = build()
    for level, groups in built.items():
        print('%s: %d new' % (level, sum(map(len, groups.values()))))
        for kind, items in groups.items():
            for q in items:
                print('%-7s %s' % (kind, js_item(q).strip()))
    if '--write' not in sys.argv:
        return 0
    with open(GAME, encoding='utf-8', newline='') as fh:
        src = fh.read()
    for level, groups in built.items():
        for kind, items in groups.items():
            start = src.index('\n%s:[\n' % kind, src.index('\n%s:{\n' % level, src.index('const QUESTIONS={'))) + 1
            end = src.index('\n]', start)
            body = src[start:end].rstrip()
            if not body.endswith(','):
                body += ','
            src = src[:start] + body + '\n' + '\n'.join(map(js_item, items)) + src[end:]
    with open(GAME, 'w', encoding='utf-8', newline='') as fh:
        fh.write(src)
    return 0


if __name__ == '__main__':
    sys.exit(main())
