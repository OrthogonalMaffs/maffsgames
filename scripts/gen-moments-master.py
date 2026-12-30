#!/usr/bin/env python3
"""The second twenty Level 4 items of Moments Master (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-moments-master.py            # print them
    python scripts/gen-moments-master.py --write    # add them to the game's level4 list

Each uses a question shape the level already has, with new numbers and an ordinary context; the wrong options are the
level's own named slips. Fixed seed. scripts/verify-moments-master.py recomputes each from the text the student reads.
"""
import math
import os
import random
import sys

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'moments-master', 'index.html')
SEED = 20261229


def n(x):
    """A number as the bank writes it: tidy, else 3 significant figures."""
    if abs(x - round(x, 3)) < 1e-9:
        return ('%.3f' % x).rstrip('0').rstrip('.')
    e = math.floor(math.log10(abs(x)))
    return '%.*f' % (max(0, 2 - e), x)


def tidy(x, places=2):
    return abs(x - round(x, places)) < 1e-9


def unit(x, u):
    return '%s \\text{ %s}' % (n(x), u)


def item(ctx, ask, key, wrong, u, q=''):
    opts = [unit(key, u)] + [unit(w, u) for w in wrong]
    if len(set(opts)) != 4 or any(abs(w - key) < 1e-9 or w <= 0 for w in wrong):
        return None
    return {'ctx': ctx, 'q': q, 'ask': ask, 'correct': opts[0], 'd': opts[1:]}


def pick(rng, lo, hi, step):
    return round(lo + step * rng.randint(0, int(round((hi - lo) / step))), 4)


def make(rng, shape, ctx):
    if shape == 'moment':
        L, F = pick(rng, 0.2, 0.8, 0.05), pick(rng, 40, 240, 5)
        M = F * L
        return tidy(M, 1) and item(ctx % (n(L), n(F)), 'Moment applied to the bolt' if 'nut' not in ctx else 'Moment applied to the nut',
                                   M, [L / F, F / L, F + L], 'Nm')
    if shape == 'force':
        M, L = pick(rng, 30, 150, 3), pick(rng, 0.2, 0.6, 0.05)
        F = M / L
        return tidy(F, 0) and item(ctx % (n(M), n(L)), 'Minimum force required', F, [M * L, M + L, L / M], 'N')
    if shape == 'centre':
        W, L = pick(rng, 7, 24, 1), pick(rng, 3, 9, 1)
        return item(ctx % (n(W), n(L)), 'Reaction at each support (ignore beam weight)', W / 2, [W, W / 4, 2 * W], 'kN')
    if shape in ('right', 'left'):
        L, W = pick(rng, 4, 10, 1), pick(rng, 8, 30, 1)
        a = pick(rng, 1, L - 1, 0.5)
        if abs(a - L / 2) < 1e-9:
            return None
        rr = W * a / L
        key, other = (rr, W - rr) if shape == 'right' else (W - rr, rr)
        ask = 'Reaction at the %s support' % ('right' if shape == 'right' else 'left')
        if not tidy(key, 2):
            ask += ', to 3 s.f.'
        return item(ctx % (n(L), n(W), n(a)), ask, key, [other, W / 2, W], 'kN', '\\text{Moments about a support}')
    if shape == 'cantilever':
        L, F = pick(rng, 1.5, 4, 0.5), pick(rng, 3, 12, 1)
        M = F * L
        return item(ctx % (n(L), n(F)), 'Moment at the wall', M, [F / L, F, L], 'kNm')
    if shape == 'three':
        L = 10.0
        a, b, c = 2.0, pick(rng, 4, 6, 1), 8.0
        p, q_, r = pick(rng, 2, 9, 1), pick(rng, 2, 9, 1), pick(rng, 2, 9, 1)
        rb = (p * a + q_ * b + r * c) / L
        tot = p + q_ + r
        if p == r or not tidy(rb, 2):
            return None
        return item(ctx % (n(L), n(p), n(a), n(q_), n(b), n(r), n(c)), 'Find \\(R_B\\)', rb, [tot - rb, tot / 2, tot], 'kN',
                    '\\text{Moments about A}')
    if shape == 'gear':
        r, F = pick(rng, 0.08, 0.4, 0.02), pick(rng, 100, 600, 25)
        T = F * r
        return tidy(T, 1) and item(ctx % (n(r), n(F)), 'Torque produced', T, [F / r, r / F, F + r], 'Nm')
    if shape == 'angle':
        d, F, th = pick(rng, 0.2, 0.9, 0.05), pick(rng, 50, 300, 10), rng.choice([35, 40, 55, 65, 70])
        M = F * d * math.sin(math.radians(th))
        if abs(M * 10 % 1 - 0.5) < 0.1 and M < 100:
            return None
        return item(ctx % (n(d), th, n(F)), 'Find the moment, to 3 s.f.', float(n3(M)),
                    [F * d, float(n3(F * d * math.cos(math.radians(th)))), float(n3(F * d / math.sin(math.radians(th))))], 'Nm',
                    'M = Fd\\sin(\\theta)')
    if shape == 'jib':
        L, F, W = pick(rng, 6, 16, 1), pick(rng, 8, 30, 1), pick(rng, 4, 14, 2)
        M = F * L + W * L / 2
        return item(ctx % (n(L), n(F), n(W)), 'Total moment about the base pivot', M, [F * L, (F + W) * L, W * L / 2], 'kNm')
    if shape == 'udl-total':
        w, L = pick(rng, 3, 9, 1), pick(rng, 4, 9, 1)
        return item(ctx % (n(w), n(L)), 'Total load', w * L, [w + L, w, w * L * L], 'kN', '\\text{Total load} = w \\times L')
    if shape == 'udl-half':
        w, L = pick(rng, 3, 8, 1), pick(rng, 3, 8, 1)
        return item(ctx % (n(w), n(L)), 'Reaction at each support', w * L / 2, [w * L, w * L / 4, 2 * w * L], 'kN')
    if shape == 'power':
        T, om = pick(rng, 20, 120, 5), pick(rng, 20, 150, 5)
        P = T * om
        return item(ctx, 'Find the power', P, [T / om, T + om, float(n3(2 * math.pi * om * T / 60))], 'W',
                    'T = %s \\text{ Nm}, \\; \\omega = %s \\text{ rad/s}' % (n(T), n(om)))
    if shape == 'rpm':
        kw, rpm = pick(rng, 3, 9, 0.5), pick(rng, 600, 2400, 300)
        T = kw * 1000 / (2 * math.pi * rpm / 60)
        it = item(ctx % (n(kw), n(rpm)), 'Find the torque, to 3 s.f.', float(n3(T)),
                  [float(n3(kw * 1000 / (rpm / 60))), float(n3(kw * 1000 / rpm)), float(n3(kw * 1000 / (2 * math.pi * rpm)))], 'Nm',
                  '\\omega = \\dfrac{2\\pi \\times %s}{60} \\text{ rad/s}' % n(rpm))
        return it
    raise ValueError(shape)


def n3(x):
    e = math.floor(math.log10(abs(x)))
    return '%.*f' % (max(0, 2 - e), round(x, 2 - e))


SHAPES = [
    ('moment', 'A torque wrench %s m long. A force of %s N is applied perpendicular to the end.'),
    ('moment', 'A wheel brace %s m long, used on a wheel nut. A force of %s N is applied perpendicular to the end.'),
    ('force', 'A torque of %s Nm is required to tighten a flange bolt. Spanner length %s m.'),
    ('force', 'A valve needs a torque of %s Nm to open it. The hand lever is %s m long.'),
    ('centre', 'A lifting beam carries a load of %s kN at its centre. The beam is %s m long, supported at both ends.'),
    ('centre', 'A walkway plank carries a load of %s kN at its midpoint. The plank is %s m long, supported at both ends.'),
    ('right', 'A simply supported gantry beam, %s m (ignore beam weight). A load of %s kN at %s m from the left support.'),
    ('right', 'A simply supported floor joist, %s m (ignore beam weight). A load of %s kN at %s m from the left support.'),
    ('left', 'A simply supported roof beam, %s m (ignore beam weight). A load of %s kN at %s m from the left support.'),
    ('cantilever', 'A cantilevered sign bracket, %s m long, fixed at the wall (ignore beam weight). A load of %s kN at the free end.'),
    ('cantilever', 'A balcony beam, %s m long, fixed at the wall (ignore beam weight). A load of %s kN at the free end.'),
    ('three', 'A beam, %s m, supports 3 loads: %s kN at %s m, %s kN at %s m, %s kN at %s m from the left end. Supported at both ends, A on the left and B on the right (ignore beam weight).'),
    ('gear', 'A pulley wheel of radius %s m. A tangential force of %s N is applied by the belt.'),
    ('angle', 'A control lever is %s m long. The applied force is at %s° to the lever. F = %s N.'),
    ('angle', 'A pump handle is %s m long. The applied force is at %s° to the handle. F = %s N.'),
    ('jib', 'A wall crane jib: %s m horizontal. A load of %s kN at the end. Self-weight %s kN acting at midpoint.'),
    ('udl-total', 'A simply supported lintel carries a uniformly distributed load (UDL) of %s kN/m over its %s m span.'),
    ('udl-half', 'A simply supported purlin carries a UDL of %s kN/m over its whole %s m span (ignore beam weight).'),
    ('power', 'Power transmitted by a drive shaft: P = Tω where T = torque, ω = angular velocity.'),
    ('rpm', 'A pump motor delivers %s kW at %s rpm.'),
]


def items():
    rng = random.Random(SEED)
    out = []
    for shape, ctx in SHAPES:
        for _ in range(500):
            it = make(rng, shape, ctx)
            if it:
                out.append(it)
                break
        else:
            raise SystemExit('no item for %s' % shape)
    return out


def js(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def lines():
    return ['  {ctx:%s,q:%s,ask:%s,correct:%s,d:[%s]},' % (js(i['ctx']), js(i['q']), js(i['ask']), js(i['correct']), ','.join(map(js, i['d'])))
            for i in items()]


if __name__ == '__main__':
    if '--write' in sys.argv:
        s = open(GAME, encoding='utf-8').read()
        start = s.index('\nlevel4:[')
        end = s.index('\n]\n};', start)
        if 'torque wrench' in s[start:end]:
            raise SystemExit('already written')
        open(GAME, 'w', encoding='utf-8', newline='').write(s[:end] + '\n' + '\n'.join(lines()) + s[end:])
        print('wrote', len(items()))
    else:
        print('\n'.join(lines()))
