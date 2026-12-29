#!/usr/bin/env python3
"""The second twenty Level 4 items of Force Resolver (contract NUMBER-TOPUPS, 29 Dec 2026).

    python scripts/gen-force-resolver.py            # print them
    python scripts/gen-force-resolver.py --write    # add them to the game's level4 list

Each uses a question shape the level already has, with new numbers; the wrong options are that shape's slips. Fixed
seed. scripts/verify-force-resolver.py recomputes each from the text the student reads.
"""
import math
import os
import random
import sys

GAME = os.path.join(os.path.dirname(__file__), '..', 'games', 'force-resolver', 'index.html')
SEED = 20261229
G = 9.81


def sin(a):
    return math.sin(math.radians(a))


def cos(a):
    return math.cos(math.radians(a))


def tan(a):
    return math.tan(math.radians(a))


def dp(x, places):
    return '%.*f' % (places, x)


def sf(x, n):
    """x to n significant figures, as written."""
    places = n - 1 - math.floor(math.log10(abs(x)))
    return dp(round(x, places), max(0, places))


def tidy(x):
    """The exact value as written, when it has at most 3 decimal places."""
    return ('%.3f' % x).rstrip('0').rstrip('.') if abs(x - round(x, 3)) < 1e-9 else None


def show(x, n=3):
    return tidy(x) or sf(x, n)


def T(s, u):
    return '%s \\text{ %s}' % (s, u)


def item(ctx, ask, correct, wrong, q=''):
    opts = [correct] + wrong
    return {'ctx': ctx, 'q': q, 'ask': ask, 'correct': correct, 'd': wrong} if len(set(opts)) == 4 else None


def component(rng, which):
    F, a = rng.choice(range(120, 900, 20)), rng.choice([20, 35, 40, 55, 65])
    c, s = round(cos(a), 3), round(sin(a), 3)
    key, other = (F * c, F * s) if which == 'Horizontal' else (F * s, F * c)
    ratio = c if which == 'Horizontal' else s
    return item('A %d N force acts at %d° to a horizontal beam. cos %d° = %.3f, sin %d° = %.3f.' % (F, a, a, c, a, s),
                '%s component' % which, T(show(key), 'N'),
                [T(show(other), 'N'), T(str(F), 'N'), T(show(F / ratio), 'N')])


def bracket(rng):
    W, a = rng.choice([3, 4, 5, 6]), rng.choice([25, 30, 35, 55, 65])
    return item('A bracket supports a %d kN load. The bracket arm is at %d° to a vertical wall, with a horizontal tie to '
                'the wall.' % (W, a), 'Force along the bracket arm (to 3 s.f.)',
                '\\dfrac{%d}{\\cos(%d°)} \\approx %s' % (W, a, T(sf(W / cos(a), 3), 'kN')),
                [T(str(W), 'kN'), T('%d\\cos(%d°)' % (W, a), 'kN'), T('%d\\sin(%d°)' % (W, a), 'kN')])


def tie(rng):
    W, a = rng.choice([12, 15, 18, 24]), rng.choice([35, 40, 55, 65])
    return item('A crane lifts a %d kN load with a jib at %d° to horizontal. sin %d° = %.3f.' % (W, a, a, sin(a)),
                'Tension in the horizontal tie (to 3 s.f.)',
                '\\dfrac{%d}{\\tan(%d°)} \\approx %s' % (W, a, T(sf(W / tan(a), 3), 'kN')),
                [T(str(W), 'kN'), T('%d\\tan(%d°)' % (W, a), 'kN'), T('%d\\sin(%d°)' % (W, a), 'kN')])


def resultant(rng):
    a, b, c = rng.choice([(50, 120, 130), (80, 150, 170), (70, 240, 250), (200, 210, 290), (90, 120, 150)])
    return item('Two forces: %d N at 0° and %d N at 90°.' % (a, b), 'Resultant magnitude', T(str(c), 'N'),
                [T(str(a + b), 'N'), T(str(b - a), 'N'), T(show((a + b) / 2), 'N')])


def direction(rng):
    a, b = rng.choice([(200, 350), (450, 250), (600, 250), (150, 400)])
    th = math.degrees(math.atan(b / a))
    return item('Two forces: %d N at 0° and %d N at 90°.' % (a, b),
                'Direction of resultant (angle to horizontal, to 1 d.p.)', dp(th, 1) + '°',
                [dp(90 - th, 1) + '°', '45°', '30°'])


def slope(rng):
    m, a = rng.choice([35, 45, 65, 120, 150]), rng.choice([10, 12, 18, 25, 35])
    return item('A body of mass %d kg on a slope of %d°. g = 9.81.' % (m, a),
                'Component of weight along the slope (to 3 s.f.)', T(sf(m * G * sin(a), 3), 'N'),
                [T(dp(m * G * cos(a), 0), 'N'), T(show(m * G, 4), 'N'), T(str(m), 'N')])


def push(rng):
    m, a, mu = rng.choice([120, 150, 250, 300]), rng.choice([15, 25, 30]), rng.choice([0.2, 0.25, 0.4])
    F = m * G * (sin(a) + mu * cos(a))
    return item('A %d kg crate on a %d° ramp. μ = %s. g = 9.81.' % (m, a, mu),
                'Force required to push it up at constant speed (to 4 s.f.)',
                '%dg(\\sin(%d°) + %s\\cos(%d°)) \\approx %s' % (m, a, mu, a, T(sf(F, 4), 'N')),
                [T(sf(m * G * sin(a), 4), 'N'), T(show(m * G, 4), 'N'), T(sf(mu * m * G * cos(a), 4), 'N')])


def box(rng):
    m, a, F, mu = rng.choice([30, 40, 60]), rng.choice([25, 30, 40]), rng.choice([220, 250, 300]), rng.choice([0.2, 0.3])
    acc = (F * cos(a) - mu * (m * G - F * sin(a))) / m
    flat = (F * cos(a) - mu * m * G) / m
    if flat <= 0.2 or m * G <= F * sin(a):
        return None
    return item('A %d kg box is pulled along a floor by a rope at %d° to horizontal with force %d N. μ = %s, g = 9.81.'
                % (m, a, F, mu), 'Acceleration (to 2 d.p.)', T(dp(acc, 2), 'm/s') + '^2',
                [T(show(F / m), 'm/s') + '^2', T(dp(flat, 2), 'm/s') + '^2', T(dp(F * cos(a) / m, 2), 'm/s') + '^2'])


def joint(rng):
    P = rng.choice([7, 9, 12])
    return item('A structure has three members meeting at a joint. Forces: %d kN down, T₁ at 30° to horizontal, T₂ '
                'horizontal.' % P, 'T₁ (resolving vertically)', '\\dfrac{%d}{\\sin(30°)} = %s' % (P, T(str(2 * P), 'kN')),
                [T(str(P), 'kN'), T('%d\\sqrt{3}' % P, 'kN'), T(show(P / 2), 'kN')])


def trailer(rng):
    M, m, F, R = rng.choice([1200, 1600, 1800]), rng.choice([400, 600, 800]), rng.choice([5000, 7000, 8400]), \
        rng.choice([600, 800, 1200])
    a = (F - R) / (M + m)
    if not (tidy(a) and tidy(F / (M + m)) and tidy(F / M) and tidy((F - R) / m)):
        return None
    return item('A %d kg car tows %s %d kg trailer. Driving force %d N. Total resistance %d N.'
                % (M, 'an' if str(m).startswith('8') else 'a', m, F, R),
                'Acceleration', T(tidy(a), 'm/s') + '^2',
                [T(tidy(F / (M + m)), 'm/s') + '^2', T(tidy(F / M), 'm/s') + '^2', T(tidy((F - R) / m), 'm/s') + '^2'])


def towbar(rng):
    M, m, a, r = rng.choice([1400, 1800, 2000]), rng.choice([600, 750, 900]), rng.choice([1.2, 1.5, 2]), \
        rng.choice([150, 250, 300])
    return item('A %d kg car tows a %d kg trailer. a = %s m/s². Trailer resistance = %d N.' % (M, m, a, r),
                'Tension in tow bar', T(tidy(m * a + r), 'N'),
                [T(tidy(m * a), 'N'), T(tidy(m * a - r), 'N'), T(tidy(M * a), 'N')])


def jib(rng):
    W, a = rng.choice([6, 12, 15]), rng.choice([40, 50, 55, 70])
    return item('A jib crane: horizontal tie, jib at %d° to horizontal, load %d kN.' % (a, W),
                'Force in the jib (compression, to 3 s.f.)',
                '\\dfrac{%d}{\\sin(%d°)} \\approx %s' % (W, a, T(sf(W / sin(a), 3), 'kN')),
                [T(str(W), 'kN'), T(str(2 * W), 'kN'), T(show(W / 2), 'kN')])


def belt(rng):
    F, a = rng.choice([180, 320, 400, 450]), rng.choice([15, 25, 35])
    return item('A belt drive applies %d N at %d° below horizontal to a pulley.' % (F, a),
                'Horizontal force on the pulley (to 3 s.f.)',
                '%d\\cos(%d°) \\approx %s' % (F, a, T(sf(F * cos(a), 3), 'N')),
                [T('%d\\sin(%d°)' % (F, a), 'N'), T(str(F), 'N'), T(sf(F / cos(a), 3), 'N')])


def chains(rng):
    W, a = rng.choice([5, 8, 12]), rng.choice([25, 35, 55])
    return item('A hook supports a %d kN load. Two chains at %d° either side of vertical.' % (W, a),
                'Tension in each chain (to 3 s.f.)',
                '\\dfrac{%d}{2\\cos(%d°)} \\approx %s' % (W, a, T(sf(W / (2 * cos(a)), 3), 'kN')),
                [T(show(W / 2), 'kN'), T(str(W), 'kN'), T('\\dfrac{%d}{\\cos(%d°)}' % (W, a), 'kN')])


def midpoint(rng):
    m = rng.choice([70, 80, 90])
    return item('A %d kg engineer stands at the midpoint of a light %d m beam with a support at each end. g = 9.81.'
                % (m, rng.choice([3, 5, 6])), 'Reaction at each support', T(tidy(m * G / 2), 'N'),
                [T(tidy(m * G), 'N'), T(tidy(m * G / 4), 'N'), T(str(m), 'N')])


def equilibrant(rng):
    a, b = rng.choice([(15, 9), (12, 7), (20, 14), (9, 6)])
    return item('A truss joint carries %d kN at 0° and %d kN at 90°. A third force F holds the joint in equilibrium.'
                % (a, b), 'Find the magnitude of F, to 1 d.p.', T(dp(math.hypot(a, b), 1), 'kN'),
                [T(str(a + b), 'kN'), T(str(a - b), 'kN'), T(dp(math.sqrt(a * a - b * b), 1), 'kN')])


def slide(rng, slides):
    a, m, mu = rng.choice([14, 18, 22, 28, 32]), rng.choice([8, 15, 25, 40]), rng.choice([0.2, 0.3, 0.45, 0.6])
    down, grip = m * G * sin(a), mu * m * G * cos(a)
    if (down > grip) != slides or abs(down - grip) < 2:
        return None
    key = '%s: %s N %s %s N' % ('Yes' if slides else 'No', dp(down, 1), '>' if slides else '<', dp(grip, 1))
    return item('A particle on a rough slope. θ = %d°, mass = %d kg, μ = %s, g = 9.81.' % (a, m, mu),
                'Will it slide? (compare mg sin θ with μmg cos θ)', key,
                ['No' if slides else 'Yes', 'Exactly balanced', 'Need more information'])


SHAPES = [lambda r: component(r, 'Horizontal'), lambda r: component(r, 'Vertical'), bracket, tie, resultant, direction,
          slope, push, box, joint, trailer, towbar, jib, belt, chains, midpoint, equilibrant,
          lambda r: slide(r, False), slope, chains]


def items():
    rng = random.Random(SEED)
    out = []
    for shape in SHAPES:
        for _ in range(500):
            it = shape(rng)
            if it and all(it['ctx'] + it['ask'] != o['ctx'] + o['ask'] for o in out):
                out.append(it)
                break
        else:
            raise SystemExit('no item for shape %d' % len(out))
    return out


def js(s):
    return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def lines():
    return ['  {ctx:%s,q:%s,ask:%s,correct:%s,d:[%s]},' % (
        js(i['ctx']), js(i['q']), js(i['ask']), js(i['correct']), ','.join(map(js, i['d']))) for i in items()]


if __name__ == '__main__':
    if '--write' in sys.argv:
        s = open(GAME, encoding='utf-8').read()
        start = s.index('\nlevel4:[')
        end = s.index('\n]', start + 9)
        if lines()[0] in s:
            raise SystemExit('already written')
        open(GAME, 'w', encoding='utf-8', newline='').write(s[:end] + '\n' + '\n'.join(lines()) + s[end:])
        print('wrote', len(items()))
    else:
        print('\n'.join(lines()))
