#!/usr/bin/env python3
"""Twenty-five more scenarios a level for Component Crusher (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-component-crusher.py            # print them
    python scripts/gen-component-crusher.py --write    # add them to the game's SCENARIOS

Each repeats one of the level's own scenarios (its title, diagram kind, prompts and options) with new numbers. Fixed
seed. scripts/verify-component-crusher.py recomputes every key from what the student is shown.
"""
import math
import os
import random
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'component-crusher', 'index.html')
SEED = 20261230
TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25)]
QUADS = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (2, 6, 9, 11), (4, 4, 7, 9), (3, 4, 12, 13), (2, 10, 11, 15)]
A_, B_ = r'\(\mathbf{a}\)', r'\(\mathbf{b}\)'


def dp(x, n):
    return float(Decimal(str(x)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def mag(v):
    return math.sqrt(sum(c * c for c in v))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def add(a, b, k=1, m=1):
    return [k * x + m * y for x, y in zip(a, b)]


def angle(a, b):
    return math.degrees(math.acos(dot(a, b) / (mag(a) * mag(b))))


def square(n):
    return math.isqrt(n) ** 2 == n


def signs(rng, v):
    return [c * rng.choice([1, -1]) for c in v]


def vec(rng, lo=-5, hi=6):
    while True:
        v = [rng.randint(lo, hi), rng.randint(lo, hi)]
        if v[0] and v[1]:
            return v


def triple(rng):
    a, b, _ = rng.choice(TRIPLES)
    return signs(rng, rng.choice([[a, b], [b, a]]))


def quad(rng):
    q = list(rng.choice(QUADS)[:3])
    rng.shuffle(q)
    return signs(rng, q)


def grid(*points):
    xs = [p[0] for p in points] + [0]
    ys = [p[1] for p in points] + [0]
    return {'x': [min(xs) - 2, max(xs) + 2], 'y': [min(ys) - 2, max(ys) + 2]}


def arrow(to, label, color='a', frm=None):
    return {'from': frm or [0] * len(to), 'to': to, 'label': label, 'color': color}


def v2(prompt, ans, labels=('x', 'y')):
    return {'type': 'vec%d' % len(ans), 'prompt': prompt, 'answers': ans, 'labels': list(labels)}


def v3(prompt, ans, **kw):
    return dict(v2(prompt, ans, ('i', 'j', 'k')), **kw)


def num(prompt, value, places=None, working=None):
    q = {'type': 'num', 'prompt': prompt, 'answer': int(value) if places is None else dp(value, places)}
    if places is None:
        assert abs(value - round(value)) < 1e-9, prompt
        q['answer'] = int(round(value))
    else:
        q['dp'] = places
    if working:
        q['working'] = working
    return q


def mcq(prompt, correct, wrong):
    return {'type': 'mcq', 'prompt': prompt, 'correct': correct, 'wrong': wrong}


def scen(desc, vectors, sqs, points=None, given=None, three=False, g=None):
    s = {'desc': desc}
    if given:
        s['given'] = given
    s['vectors'] = vectors
    if points:
        s['points'] = points
    if three:
        s['grid3d'] = True
    else:
        s['grid'] = g or grid(*[v['from'] for v in vectors] + [v['to'] for v in vectors])
    s['sqs'] = sqs
    return s


def two(rng):
    while True:
        a, b = vec(rng), vec(rng)
        if a[0] * b[1] != a[1] * b[0]:          # not parallel, so the arrows do not lie on one another
            return a, b


def ab(a, b):
    return [arrow(a, 'a'), arrow(b, 'b', 'b')]


def point(c, l):
    return {'c': c, 'l': l}


# ---------------------------------------------------------------- GCSE
def g1(r):
    a, b, _ = r.choice(TRIPLES[:3])
    a = signs(r, [a, b])
    b = vec(r)
    return scen('Two vectors from the origin', ab(a, b), [
        v2(r'Write down vector \(\mathbf{a}\) as a column vector.', a),
        num(r'Find \(|\mathbf{a}|\).', mag(a), working='√(%d+%d) = √%d = %d' % (a[0] ** 2, a[1] ** 2, dot(a, a), round(mag(a)))),
        v2(r'Find \(\mathbf{a} + \mathbf{b}\).', add(a, b)),
        v2(r'Find \(2\mathbf{a} - \mathbf{b}\).', add(a, b, 2, -1))])


def g2(r):
    p, q = r.randint(2, 7) * r.choice([1, -1]), r.randint(2, 7) * r.choice([1, -1])
    if square(p * p + q * q):
        return None
    return scen('Axis-aligned vectors', ab([p, 0], [0, q]), [
        v2(r'Find \(\mathbf{a} + \mathbf{b}\).', [p, q]),
        num(r'Find \(|\mathbf{a} + \mathbf{b}|\). Give to 2 d.p.', mag([p, q]), 2),
        v2(r'Find \(3\mathbf{b}\).', [0, 3 * q])])


def g3(r):
    a, d = vec(r, -1, 3), vec(r, -3, 4)
    b, c = add(a, d), add(a, d, 1, 2)
    return scen('Collinearity test', [arrow(b, 'AB', 'a', a), arrow(c, 'BC', 'b', b)], [
        v2(r'Find \(\overrightarrow{AB}\).', d), v2(r'Find \(\overrightarrow{BC}\).', d),
        mcq('Are A, B, C collinear?', 'Yes: BC = AB so parallel and share point B',
            ['No: A, B and C form a triangle, so they are not collinear', 'Only if |AB| = |BC|', 'Cannot tell from vectors'])],
        points=[point(a, 'A'), point(b, 'B'), point(c, 'C')])


def g4(r):
    a = triple(r)
    if max(map(abs, a)) > 12:
        return None
    return scen('Magnitude and scalar multiple', [arrow(a, 'a')], [
        num(r'Find \(|\mathbf{a}|\).', mag(a)), v2(r'Find \(-2\mathbf{a}\).', [-2 * a[0], -2 * a[1]])])


def g6(r):
    frm, d = [r.randint(0, 4), r.randint(0, 4)], vec(r)
    return scen('Translation vector', [arrow(add(frm, d), '', 'd', frm)], [
        v2('Write down the column vector of the translation shown.', d),
        v2('The arrow shows a translation. What translation takes the arrowhead back to the start?', [-d[0], -d[1]])])


def g7(r):
    a, b = two(r)
    if square(dot(a, a)):
        return None
    return scen('Linear combination', ab(a, b), [
        v2(r'Find \(\mathbf{a} + \mathbf{b}\).', add(a, b)), v2(r'Find \(3\mathbf{a} - \mathbf{b}\).', add(a, b, 3, -1)),
        num(r'Find \(|\mathbf{a}|\). Give to 2 d.p.', mag(a), 2)])


def g8(r):
    a, b = two(r)
    d = add(b, a, 1, -1)
    if square(dot(d, d)):
        return None
    return scen('Position vectors', [arrow(a, 'a=OA'), arrow(b, 'b=OB', 'b')], [
        v2(r'Find \(\overrightarrow{AB}\).', d),
        num(r'Find \(|\overrightarrow{AB}|\). Give to 2 d.p.', mag(d), 2)],
        points=[point([0, 0], 'O'), point(a, 'A'), point(b, 'B')])


def g9(r):
    a = triple(r)
    if max(map(abs, a)) > 15:
        return None
    return scen('Pythagorean triple', [arrow(a, 'p')], [
        num(r'Find \(|\mathbf{p}|\).', mag(a)),
        v2(r'Find \(\frac{1}{2}\mathbf{p}\).', [c // 2 if c % 2 == 0 else c / 2 for c in a])])


def g11(r):
    a, b = two(r)
    d = add(a, b, 1, -2)
    if not square(dot(d, d)) or not dot(d, d):
        return None
    return scen('Two combinations', ab(a, b), [
        v2(r'Find \(2\mathbf{a} + \mathbf{b}\).', add(a, b, 2, 1)), v2(r'Find \(\mathbf{a} - 2\mathbf{b}\).', d),
        num(r'Find \(|\mathbf{a} - 2\mathbf{b}|\).', mag(d))])


def g12(r):
    a = [r.randint(1, 4), r.randint(1, 4)]
    half = vec(r, -3, 4)
    b = add(a, half, 1, 2)
    m = add(a, half)
    return scen('Midpoint via vectors', [arrow(b, 'AB', 'a', a)], [
        v2(r'Find \(\overrightarrow{AB}\).', [2 * half[0], 2 * half[1]]),
        v2(r'Find \(\overrightarrow{AM}\) (M is midpoint).', half), v2('State the position of M.', m)],
        points=[point(a, 'A'), point(b, 'B'), point(m, 'M')])


def g13(r):
    a = triple(r)
    if max(map(abs, a)) > 15:
        return None
    return scen('Another Pythagorean triple', [arrow(a, 'v')], [num(r'Find \(|\mathbf{v}|\).', mag(a))])


def g14(r):
    a, b = two(r)
    return scen('Two operations', ab(a, b), [
        v2(r'Find \(\mathbf{a} + 2\mathbf{b}\).', add(a, b, 1, 2)), v2(r'Find \(3\mathbf{a} - \mathbf{b}\).', add(a, b, 3, -1))])


# ---------------------------------------------------------------- A-Level
def al1(r):
    x, y, _ = r.choice(TRIPLES[:2])
    a, b = signs(r, r.choice([[x, y], [y, x]])), vec(r, -4, 5)
    if a[0] * b[1] == a[1] * b[0]:
        return None
    n = dot(a, b)
    working = '%d(%d)+%d(%d) = %d' % (a[0], b[0], a[1], b[1], n)
    bsq = dot(b, b)
    root = str(math.isqrt(bsq)) if square(bsq) else '√%d' % bsq
    return scen('Scalar product and angle', ab(a, b), [
        num(r'Find \(\mathbf{a} \cdot \mathbf{b}\).', n, working=working),
        num(r'Find the angle between \(\mathbf{a}\) and \(\mathbf{b}\) to 1 d.p.', angle(a, b), 1,
            'cosθ = %d/(%d×%s)' % (n, round(mag(a)), root)),
        v2(r'Find the unit vector in the direction of \(\mathbf{a}\).', [a[0] / mag(a), a[1] / mag(a)], ('i', 'j'))])


def al2(r):
    a, half = [r.randint(1, 3), r.randint(1, 3)], vec(r, 1, 3)
    c, b = add(a, half), add(a, half, 1, 2)
    if a[0] * b[1] == a[1] * b[0]:
        return None
    return scen('Midpoint test', [arrow(a, 'A'), arrow(b, 'B', 'b')], [
        v2(r'Find \(\overrightarrow{AB}\) in \(\mathbf{i}\), \(\mathbf{j}\) form.', [2 * half[0], 2 * half[1]], ('i', 'j')),
        v2(r'Find \(\overrightarrow{AC}\).', half, ('i', 'j')),
        mcq(r'\(\overrightarrow{AC} = \frac{1}{2}\overrightarrow{AB}\). What does this tell us?', 'C is the midpoint of AB',
            ['C divides AB in the ratio 1 : 2', 'A, B, C form an equilateral triangle', 'AC is perpendicular to AB'])],
        points=[point(a, 'A'), point(b, 'B'), point(c, 'C')])


def al4(r):
    a, b = two(r)
    return scen('Scalar product', ab(a, b), [
        num(r'Find \(\mathbf{a} \cdot \mathbf{b}\).', dot(a, b)),
        num(r'Find the angle between \(\mathbf{a}\) and \(\mathbf{b}\) to 1 d.p.', angle(a, b), 1)])


def al5(r):
    a, d = [r.randint(1, 4), r.randint(1, 4)], vec(r, -4, 6)
    if square(dot(d, d)):
        return None
    b = add(a, d)
    return scen('Line through two points', [arrow(b, 'AB', 'a', a)], [
        v2(r'Find \(\overrightarrow{AB}\).', d, ('i', 'j')),
        num(r'Find \(|\overrightarrow{AB}|\). Give your answer to 2 d.p.', mag(d), 2)],
        points=[point(a, 'A'), point(b, 'B')])


def al6(r):
    a = triple(r)
    if max(map(abs, a)) > 15 or a == [5, -12]:         # AL6's own
        return None
    return scen('Large magnitude', [arrow(a, 'p')], [
        num(r'Find \(|\mathbf{p}|\).', mag(a)),
        num(r'Find \(\mathbf{p} \cdot (2\mathbf{i}+\mathbf{j})\).', dot(a, [2, 1]))])


def al9(r):
    a, b = two(r)
    s = add(a, b)
    if square(dot(s, s)):
        return None
    return scen('Force resultant (Mechanics)', [arrow(a, 'F₁'), arrow(b, 'F₂', 'b')], [
        v2(r'Find the resultant \(R = F₁ + F₂\).', s, ('i', 'j')), num('Find |R| to 2 d.p.', mag(s), 2)])


def al11(r):
    a = triple(r)
    if max(map(abs, a)) > 12:
        return None
    return scen('Velocity and bearing (Mechanics)', [arrow(a, 'v')], [
        num(r'Find the speed \(|\mathbf{v}|\).', mag(a)),
        num(r'Taking \(\mathbf{i}\) due east and \(\mathbf{j}\) due north, find the bearing of the motion, in degrees to 1 d.p.',
            (90 - math.degrees(math.atan2(a[1], a[0]))) % 360, 1)])


def ij(v):
    """(2i-3j+k) as a prompt writes it."""
    out = ''
    for c, u in zip(v, 'ijk'):
        term = ('' if abs(c) == 1 else str(abs(c))) + u if c else '0' + u
        out += ('-' if c < 0 else '+' if out else '') + term
    return '(%s)' % out


def al12(r):
    s, v, t = [r.randint(1, 4), r.randint(1, 4)], vec(r, 1, 3), r.randint(2, 6)
    return scen('Position with velocity (Mechanics)', [arrow(add(s, v), 'v', 'a', s)], [
        v2(r'\(r₀ = %s, v = %s\). Position after \(t = %d\)?' % (ij(s), ij(v), t), add(s, v, 1, t), ('i', 'j'))],
        points=[point(s, 'Start')])


def al15(r):
    u, a, t = vec(r, 1, 6), [0, -10], r.randint(2, 3)
    w = add(u, a, 1, t)
    return scen('SUVAT with vectors (Mechanics)', [arrow(u, 'u'), arrow(a, 'a', 'b')], [
        v2(r'\(u = %s, a = %s\). Find \(v = u+at\) at \(t = %d\).' % (ij(u), ij(a), t), w, ('i', 'j')),
        num('Find |v| to 1 d.p.', mag(w), 1)])


# ---------------------------------------------------------------- Level 4
def fits(*points):
    """Inside the fixed window of the 3D diagram (the page's projection: x + 0.69z, y + 0.4z)."""
    return all(-2 <= p[0] + p[2] * 0.8 * math.cos(math.pi / 6) <= 10 and -10 <= p[1] + p[2] * 0.4 <= 10 for p in points)


def v_3(r, lo=-4, hi=5):
    while True:
        v = [r.randint(lo, hi) for _ in range(3)]
        if all(v):
            return v


def l1(r):
    a, d = v_3(r, 1, 3), v_3(r, -2, 5)
    b = add(a, d)
    if not fits(a, b) or square(dot(d, d)):
        return None
    return scen('3D displacement', [arrow(b, 'AB', 'a', a)], [
        v3(r'Find \(\overrightarrow{AB}\).', d), num(r'Find \(|\overrightarrow{AB}|\) to 2 d.p.', mag(d), 2)],
        points=[point(a, 'A'), point(b, 'B')], given={'A': a, 'B': b}, three=True)


def l2(r):
    a, b = v_3(r), v_3(r)
    if not fits(a, b) or a == b or abs(angle(a, b) - 90) < 2 or angle(a, b) < 15 or angle(a, b) > 165:
        return None
    return scen('3D scalar product', ab(a, b), [
        num(r'Find \(\mathbf{a} \cdot \mathbf{b}\).', dot(a, b)),
        num(r'Find the angle between \(\mathbf{a}\) and \(\mathbf{b}\) to 1 d.p.', angle(a, b), 1)],
        given={'a': a, 'b': b}, three=True)


def forces(r, parts, total):
    return [arrow(v, l, c) for v, l, c in zip(parts, ['F₁', 'F₂', 'F₃'], ['a', 'b', 'c'])]


def l3(r):
    fs = [v_3(r), v_3(r), v_3(r)]
    s = [sum(c) for c in zip(*fs)]
    if not fits(*fs) or square(dot(s, s)):
        return None
    return scen('Force resultant (3D)', forces(r, fs, s), [
        v3(r'Find the resultant \(R = F₁ + F₂ + F₃\).', s), num('Find |R| to 2 d.p.', mag(s), 2)],
        given={'F_1': fs[0], 'F_2': fs[1], 'F_3': fs[2]}, three=True)


def l4(r):
    a, d = v_3(r, 1, 4), v_3(r, -4, 4)
    b = add(a, d)
    if not fits(a, b) or square(dot(d, d)):
        return None
    return scen('Robot arm: the gripper moves from Start to End', [arrow(b, 'displacement', 'a', a)], [
        v3('Find the displacement vector.', d), num('Find the magnitude to 2 d.p.', mag(d), 2)],
        given={'Start': a, 'End': b}, three=True)


def l5(r):
    v = quad(r)
    if not fits(v):
        return None
    return scen('Speed from 3D velocity', [arrow(v, 'v')], [
        num(r'Find the speed \(|\mathbf{v}|\).', mag(v)),
        num(r'Find \(\mathbf{v} \cdot (2\mathbf{i}+\mathbf{j}-\mathbf{k})\).', dot(v, [2, 1, -1]))],
        given={'v': v}, three=True)


def l6(r):
    a, d = v_3(r, 0, 2), v_3(r, -2, 3)
    b, c = add(a, d), add(a, d, 1, 2)
    if not fits(a, b, c):
        return None
    return scen('Collinearity in 3D', [arrow(b, 'AB', 'a', a), arrow(c, 'BC', 'b', b)], [
        v3(r'Find \(\overrightarrow{AB}\).', d), v3(r'Find \(\overrightarrow{BC}\).', d),
        mcq('Are A, B, C collinear?', 'Yes — BC = AB, so parallel and share B',
            ['No — different magnitudes', 'Only in 2D', 'Cannot determine collinearity in 3D from the vectors'])],
        points=[point(a, 'A'), point(b, 'B'), point(c, 'C')], given={'A': a, 'B': b, 'C': c}, three=True)


def l8(r):
    a, b = quad(r), quad(r)
    if not fits(a, b) or a == b or mag(a) > 9 or mag(b) > 9 or not 15 < angle(a, b) < 165:
        return None
    return scen('Angle between 3D vectors', ab(a, b), [
        num(r'Find \(\mathbf{a} \cdot \mathbf{b}\).', dot(a, b)), num(r'\(|\mathbf{a}|\) = ?', mag(a)),
        num(r'\(|\mathbf{b}|\) = ?', mag(b)), num('Angle between them to 1 d.p.', angle(a, b), 1)],
        given={'a': a, 'b': b}, three=True)


def l12(r):
    s = quad(r)
    if not fits(s):
        return None
    return scen('Displacement magnitude', [arrow(s, 's')], [
        num(r'Find \(|\mathbf{s}|\).', mag(s)), num(r'Find \(\mathbf{s} \cdot (\mathbf{i}+\mathbf{j}+\mathbf{k})\).', sum(s))],
        given={'s': s}, three=True)


def l13(r):
    u, a, t = v_3(r, -2, 3), v_3(r, -2, 2), r.randint(2, 4)
    w = add(u, a, 1, t)
    if not fits(u, a) or square(dot(w, w)):
        return None
    return scen('Velocity under acceleration', [arrow(u, 'u'), arrow(a, 'a', 'b')], [
        v3(r'\(u = %s, a = %s\). Find \(v = u+at\) at \(t = %d\).' % (ij(u), ij(a), t), w),
        num('Find |v| to 2 d.p.', mag(w), 2)], three=True)


def l14(r):
    a, d = v_3(r, 0, 2), v_3(r, -2, 3)
    b, c = add(a, d), add(a, d, 1, 2)
    if not fits(a, b, c):
        return None
    return scen('Collinearity check', [arrow(b, 'PQ', 'a', a), arrow(c, 'QR', 'b', b)], [
        v3(r'Find \(\overrightarrow{PQ}\).', d), v3(r'Find \(\overrightarrow{QR}\).', d),
        mcq('Collinear?', 'Yes — QR = PQ', ['No', 'Only if magnitudes differ', 'Insufficient information'])],
        given={'P': a, 'Q': b, 'R': c}, three=True)


PLAN = {
    'gcse': ('G', [(g1, 3), (g2, 2), (g3, 2), (g4, 2), (g6, 2), (g7, 2), (g8, 2), (g9, 2), (g11, 2), (g12, 2), (g13, 2), (g14, 2)]),
    'alevel': ('AL', [(al1, 3), (al2, 3), (al4, 3), (al5, 3), (al6, 3), (al9, 3), (al11, 3), (al12, 2), (al15, 2)]),
    'level4': ('L', [(l1, 3), (l2, 3), (l3, 3), (l4, 2), (l5, 2), (l6, 3), (l8, 3), (l12, 2), (l13, 2), (l14, 2)]),
}


ACCELERATION = ([0, 0], [0, -10])   # gravity: the one arrow every SUVAT scenario shares


def arrows(desc, vectors):
    return {(desc, tuple(v['from']), tuple(v['to'])) for v in vectors if (v['from'], v['to']) != ACCELERATION}


def reviewed():
    """(title, from, to) of every arrow the reviewed scenarios draw: a new one draws none of them again."""
    with open(GAME, encoding='utf-8') as f:
        page = f.read()
    bank = page[page.index('const SCENARIOS={'):page.index('function givenTeX')]
    out = {}
    for level, part in zip(PLAN, re.split(r'\n(?=(?:alevel|level4):\[)', bank)):
        out[level] = set()
        for block_ in re.split(r'\n(?=\s*\{id:)', part)[1:]:
            desc = re.search(r"desc:'([^']*)'", block_).group(1)
            for frm, to in re.findall(r'from:\[([^\]]*)\],to:\[([^\]]*)\]', block_):
                out[level] |= arrows(desc, [{'from': [float(x) for x in frm.split(',')], 'to': [float(x) for x in to.split(',')]}])
    return out


def items():
    rng = random.Random(SEED)
    drawn = reviewed()
    out = {}
    for level, (prefix, shapes) in PLAN.items():
        made, seen = [], drawn[level]
        for rnd_ in range(max(n for _, n in shapes)):
            for shape, n in shapes:
                if rnd_ >= n:
                    continue
                for _ in range(2000):
                    s = shape(rng)
                    key = s and arrows(s['desc'], s['vectors'])
                    if s and not key & seen:
                        seen |= key
                        made.append(dict({'id': '%s%d' % (prefix, 16 + len(made)), 'gen': True}, **s))
                        break
                else:
                    raise SystemExit('no scenario for %s' % shape.__name__)
        out[level] = made
    return out


def js(x):
    if isinstance(x, bool):
        return 'true' if x else 'false'
    if isinstance(x, str):
        return "'" + x.replace('\\', '\\\\').replace("'", "\\'") + "'"
    if isinstance(x, list):
        return '[' + ','.join(js(i) for i in x) + ']'
    if isinstance(x, dict):
        return '{' + ','.join('%s:%s' % (k if k.isidentifier() else js(k), js(v)) for k, v in x.items()) + '}'
    return repr(x)


def block(s):
    head = ',\n   '.join('%s:%s' % (k, js(v)) for k, v in s.items() if k not in ('id', 'desc', 'sqs'))
    return "  {id:%s,desc:%s,\n   %s,\n   sqs:[\n     %s\n   ]}" % (
        js(s['id']), js(s['desc']), head, ',\n     '.join(js(q) for q in s['sqs']))


if __name__ == '__main__':
    made = items()
    if '--write' in sys.argv:
        with open(GAME, encoding='utf-8', newline='') as f:
            page = f.read()
        if "id:'G16'" in page:
            raise SystemExit('already written')
        start = page.index('const SCENARIOS={')
        for level in ('gcse', 'alevel', 'level4'):
            a = page.index('\n%s:[' % level, start)
            b = page.index('\n]', a + len(level) + 3)
            page = page[:b] + ',\n' + ',\n'.join(map(block, made[level])) + page[b:]
        with open(GAME, 'w', encoding='utf-8', newline='') as f:
            f.write(page)
        print('wrote', {k: len(v) for k, v in made.items()})
    else:
        for level, scs in made.items():
            print('#', level)
            print(',\n'.join(map(block, scs)))
