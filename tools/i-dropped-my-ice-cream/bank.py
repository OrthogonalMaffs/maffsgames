#!/usr/bin/env python3
"""The GCSE-only stages 5 to 8 of I Dropped My Ice Cream (docs/queue/ice-cream-gcse-spec.md): gcse_049 to gcse_096.

The parameters are chosen here; every answer and trap is computed; the spec's number rules are asserted. It prints the
item lines as the page holds them. `--write` puts them into games/i-dropped-my-ice-cream/index.html.
The verifier (scripts/verify-i-dropped-my-ice-cream.py) recomputes all of it with its own code.
"""
import json
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

PAGE = os.path.join(os.path.dirname(__file__), '..', '..', 'games', 'i-dropped-my-ice-cream', 'index.html')
PI = math.pi

# (thing, unit, 'r' or 'd', the radius, the height)
CYLINDERS = [('A tin of beans', 'cm', 'd', 3.5, 11), ('A paint tin', 'cm', 'r', 8.5, 19), ('A drum', 'cm', 'd', 15, 25),
             ('A candle', 'cm', 'r', 3.5, 12), ('A water butt', 'dm', 'd', 4, 9), ('A tube of crisps', 'cm', 'r', 4, 24),
             ('A round cake', 'cm', 'd', 11, 8), ('A glass', 'cm', 'r', 3, 14), ('A round post', 'cm', 'd', 6, 40),
             ('A hockey puck', 'cm', 'r', 4.5, 5), ('A rolling pin', 'cm', 'd', 2.5, 32), ('A round pot', 'cm', 'r', 6.5, 10)]
# (thing, unit, radius, angle, 'A' or 'P')
SECTORS = [('A slice of pizza', 'cm', 15, 40, 'A'), ('A slice of cake', 'cm', 9, 70, 'P'), ('The sweep of a windscreen wiper', 'cm', 14, 115, 'A'),
           ('A paper fan', 'cm', 11, 130, 'P'), ('The patch a sprinkler waters', 'm', 5, 210, 'A'), ('A slice of cheese', 'cm', 8, 55, 'P'),
           ('A lawn in the shape of a sector', 'm', 7, 100, 'A'), ('The swing of a pendulum', 'cm', 15, 25, 'A'),
           ('A table mat', 'cm', 12, 250, 'P'), ('A slice of pie', 'cm', 10, 65, 'A'), ('A stage', 'm', 6, 160, 'A'),
           ('A pie chart slice', 'cm', 4.5, 300, 'A')]
# (thing, unit, 'r' or 'd', the radius)
SPHERES = [('A football', 'cm', 'd', 11), ('A marble', 'mm', 'r', 9), ('An orange', 'cm', 'd', 4), ('A tennis ball', 'cm', 'r', 3.5),
           ('A globe', 'cm', 'd', 15), ('A snowball', 'cm', 'r', 5)]
HEMISPHERES = [('A bowl', 'cm', 'r', 9), ('A dome', 'm', 'd', 6), ('A scoop of ice cream', 'cm', 'r', 2.5), ('An igloo', 'm', 'd', 2),
               ('Half a melon', 'cm', 'r', 7), ('A paperweight', 'cm', 'd', 6.5)]
# The whole ice cream: ('r' or 'd', the radius, the cone's height, asks for the outside area too)
ICES = [('r', 3, 11, True), ('d', 3.5, 12, False), ('r', 4, 10, True), ('d', 2.5, 9, False), ('r', 2, 8, False), ('d', 4, 14, True),
        ('r', 3.5, 14, False), ('d', 4.5, 15, True), ('r', 5, 16, True), ('d', 3, 9, False), ('r', 2.5, 12, True), ('d', 5.5, 19, False)]


def d1(x):
    return float(Decimal(repr(x)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))


def num(x):
    return int(x) if x == int(x) else x


def item(n, stage, given, unit, prompt, answers, traps, shape=None):
    for k, a in answers.items():
        f = (a * 10) % 1
        assert abs(f - 0.5) / 10 >= 0.005, (n, k, a, 'on a rounding boundary')
        values = [a] + list(traps[k].values())
        for i, x in enumerate(values):
            for y in values[i + 1:]:
                assert abs(d1(x) - d1(y)) >= 0.2 - 1e-9, (n, k, x, y, traps[k], 'a trap too close')
    o = {'id': 'gcse_%03d' % n, 'stage': stage}
    if shape:
        o['shape'] = shape
    o.update({'given': given, 'unit': unit})
    if 'V' in answers:
        o['volume_unit'] = unit + '³'
    if 'A' in answers:
        o['area_unit'] = unit + '²'
    o.update({'prompt': prompt, 'answers': {k: d1(a) for k, a in answers.items()},
              'traps': {k: {t: d1(v) for t, v in traps[k].items()} for k in traps}})
    return json.dumps(o, ensure_ascii=False, separators=(',', ':'))


def size(how, r, unit):
    assert 2 <= r <= 15 and r * 2 == int(r * 2), ('radius', r)
    return ('r', num(r), 'radius %s %s' % (num(r), unit)) if how == 'r' else ('d', num(2 * r), 'diameter %s %s' % (num(2 * r), unit))


def bank():
    out, n = [], 49
    for thing, u, how, r, h in CYLINDERS:
        key, val, words = size(how, r, u)
        R = 2 * r
        out.append(item(n, 5, {key: val, 'h': h}, u,
                        '%s is a cylinder with %s and height %s %s. Find (a) its volume and (b) its total surface area, each to 1 d.p.' % (thing, words, h, u),
                        {'V': PI * r * r * h, 'A': 2 * PI * r * r + 2 * PI * r * h},
                        {'V': {'diameter': PI * R * R * h}, 'A': {'diameter': 2 * PI * R * R + 2 * PI * R * h,
                                                                 'one_end': PI * r * r + 2 * PI * r * h, 'curved_part': 2 * PI * r * h}}))
        n += 1
    for thing, u, r, t, b in SECTORS:
        arc, area = t / 360 * 2 * PI * r, t / 360 * PI * r * r
        arc180, area180 = t / 180 * 2 * PI * r, t / 180 * PI * r * r
        lead = '%s is a sector with radius %s %s and angle %s°.' % (thing, num(r), u, t)
        second = 'its area' if b == 'A' else 'the perimeter of the sector'
        answers = {'s': arc, b: area if b == 'A' else arc + 2 * r}
        traps = {'s': {'swapped': area, 'out_of_180': arc180}}
        traps[b] = {'swapped': arc, 'out_of_180': area180} if b == 'A' else {'no_radii': arc, 'out_of_180': arc180 + 2 * r}
        out.append(item(n, 6, {'r': num(r), 'theta': t}, u, lead + ' Find (a) the arc length and (b) %s, each to 1 d.p.' % second, answers, traps))
        n += 1
    for shape, things in (('sphere', SPHERES), ('hemisphere', HEMISPHERES)):
        for thing, u, how, r in things:
            key, val, words = size(how, r, u)
            R = 2 * r
            V, A = 4 / 3 * PI * r ** 3, 4 * PI * r * r
            vt, at = {'diameter': 4 / 3 * PI * R ** 3}, {'diameter': 4 * PI * R * R}
            if shape == 'hemisphere':
                V, A = V / 2, 3 * PI * r * r
                vt = {'diameter': 2 / 3 * PI * R ** 3, 'not_halved': 4 / 3 * PI * r ** 3}
                at = {'diameter': 3 * PI * R * R, 'no_face': 2 * PI * r * r}
            out.append(item(n, 7, {key: val}, u, '%s is %s with %s. Find (a) its volume and (b) its %ssurface area, each to 1 d.p.'
                            % (thing, 'a sphere' if shape == 'sphere' else 'a solid hemisphere', words, '' if shape == 'sphere' else 'total '),
                            {'V': V, 'A': A}, {'V': vt, 'A': at}, shape))
            n += 1
    for how, r, h, both in ICES:
        key, val, words = size(how, r, 'cm')
        l = math.sqrt(r * r + h * h)
        V = PI * r * r * h / 3 + 2 / 3 * PI * r ** 3
        answers = {'V': V}
        traps = {'V': {'whole_sphere': PI * r * r * h / 3 + 4 / 3 * PI * r ** 3, 'no_third': PI * r * r * h + 2 / 3 * PI * r ** 3}}
        ask = 'its total volume, to 1 d.p.'
        if both:
            answers['A'] = PI * r * l + 2 * PI * r * r
            traps['A'] = {'h_for_l': PI * r * h + 2 * PI * r * r, 'circle_counted': PI * r * l + 3 * PI * r * r,
                          'whole_sphere': PI * r * l + 4 * PI * r * r}
            ask = '(a) its total volume and (b) its total outside area, each to 1 d.p.'
        out.append(item(n, 8, {key: val, 'h': h}, 'cm', 'An ice cream is a cone with %s and height %s cm, with a hemisphere on top. Find %s' % (words, h, ask),
                        answers, traps))
        n += 1
    assert all(5 <= c[4] <= 40 for c in CYLINDERS) and all(5 <= i[2] <= 40 for i in ICES)
    assert all(25 <= t <= 320 and t % 90 and 2 <= r <= 15 and r != 2 for _, _, r, t, _ in SECTORS)   # r = 2: arc and area are one number
    assert all(r != 3 for _, _, _, r in SPHERES + HEMISPHERES)   # r = 3: a sphere's volume and area are one number
    assert n == 97 and len(out) == 48
    return out


if __name__ == '__main__':
    lines = bank()
    if '--write' in sys.argv:
        s = open(PAGE, encoding='utf-8').read()
        a = s.index('var QUESTIONS = {')
        b = s.index('\n    ],\n    level3: [', a)
        head = s[a:b]
        keep = [l for l in head.split('\n') if not any('"stage":%d,' % k in l for k in (5, 6, 7, 8))]
        keep[-1] = keep[-1].rstrip(',') + ','
        s = s[:a] + '\n'.join(keep) + '\n' + ',\n'.join('      ' + x for x in lines) + s[b:]
        open(PAGE, 'w', encoding='utf-8').write(s)
        print('wrote', len(lines))
    else:
        print('\n'.join(lines))
