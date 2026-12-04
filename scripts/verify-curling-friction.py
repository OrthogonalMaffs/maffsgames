#!/usr/bin/env python3
# ci-line: Curling Friction (every numerical key recomputed exactly from its own context, every option checked, every item marked in Chromium) |
"""Curling Friction: every numerical key recomputed exactly from its own context; every option checked; every item
marked in Chromium.

The game (multiple choice: alevel and level4) asks friction, SUVAT, momentum and collision questions about curling
stones. Its bank was keyed by hand; the tranche 5 audit of 6 Oct 2026 found an initial speed keyed with g dropped
(sqrt(4.96) for sqrt(13.6)), a "speed" keyed -4 m/s with the true speed 4 m/s marked wrong, and a stone that
"sits on ice" asked for its friction force (a stone at rest with no applied force has none; mu R is the friction
while it slides).

TARGETS below gives each item's answer as a computation from the numbers its context states (Fraction-exact), or,
for a worded answer, the reviewed key with its reason. Then:
  numerical: the key equals the target (an exact form such as sqrt(13.6) must equal it exactly, and a decimal
    after "approx" must be it rounded half up at the places shown; a rounded key needs its precision stated in
    the context or ask, SR-1); no wrong option equals the target, exactly or at the key's precision (SR-16);
    no two options are equal in value; a wrong option keeps the key's unit;
  worded: the key is the reviewed one;
  friction: a context that asks for a friction force from mu R, or gives a friction force and asks for mu, must say
    the stone slides (t5-006; SWEEP-1 s1-002: mu = F / R holds only for limiting friction);
  conventions (SR-17, SWEEP-1): a context describing a collision whose answer relies on it being one-dimensional
    (elastic, an "After:" state or a coefficient of restitution, with speeds given; not one where the bodies stick or
    lock, whose common velocity follows from momentum at any angle) must say head-on (or directly / along the line
    of centres); a context on a "surface" must say it is horizontal (or flat), and a push or pull must be said to be
    horizontal; STATED gives per item a phrase the key relies on (R = mg with no other vertical force; a distance
    travelled "before stopping");
  KE claims (SR-4, SWEEP-1 s1-001): no two options state the same KE before and after ("Equal — 160 J each" and
    "160 J before, 160 J after" are one answer);
  in Chromium (390x844) every item is shown through the game's own showQ() and every option clicked through
    handle(): the key marked right, the others wrong; a wrong answer shows the worked solution and the shared
    Next control (MaffsNext, canon 7.6), not a hand-rolled button.
Gravity (SR-37; contract GRAVITY-RULE, 4 Dec 2026): every target that depends on g, and every wrong option that
models a mistake depending on it, is a function of the g the item's own context states, never a constant here or in
the page; an item that uses g states it, and the value is its level's (9.8 at A-Level, 9.81 at Level 4, never 10); an
acceleration given beside mu and g is mu g. Three plants: a key worked with the other level's g, an item stating
it, g = 10 put back.
A self-test plants three of the audit's own faults back into a copy of the page (t5-001: sqrt(4.96) as the key;
t5-002: the hammer's "speed" keyed -4; t5-006: "sits on ice") and six of SWEEP-1's (s1-001: "Equal — 160 J each";
s1-002: a friction force given with no sliding; s1-003: "travels 22.5 m" with no "before stopping"; s1-004: "for any
object"; s1-005: an elastic collision not said to be head-on; s1-006: the crate's push and surface not said to be
horizontal); each must FAIL naming its item.

    python scripts/verify-curling-friction.py [--no-selftest] [--against FILE] [--katex-dir DIR]
"""
import argparse
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'curling-friction'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')


def N(v, unit, prec=None, wrong=()):
    """A numerical target: v exact (Fraction or SymPy), its unit, and the precision the item states. v, and each
    entry of `wrong` (a wrong option's value, from the mistake it models), may be a function of g: resolve() calls it
    with the g the item's own context states (SR-37)."""
    return ('num', v, unit, prec, tuple(wrong))


def T(key, why):
    """A worded target; `key` may be a function of the stated g returning the key's text."""
    return ('text', key, why)


def exact(v):
    return sp.Rational(v.numerator, v.denominator) if isinstance(v, F) else sp.nsimplify(v)


# SR-37 (canon 0.3; contract GRAVITY-RULE, 4 Dec 2026): A-Level takes g = 9.8, every other level 9.81, never 10.
SR37 = {'alevel': F(98, 10), 'level4': F(981, 100)}
SF3 = ('sf', 3)


def sf(v, n=3):
    """v rounded half up to n significant figures, as text ('23.0', '0.0573')."""
    return str(rounded(exact(v), ('sf', n)))


def stop(u, mu, g):
    """Stopping distance from speed u under friction mu: u^2 / (2 mu g)."""
    return F(u) ** 2 / (2 * mu * g)


TARGETS = {
    'alevel': [
        N(lambda g: F(4, 100) * 20 * g, 'N'),                      # 0 F = mu m g
        N(lambda g: F(3, 100) * 19 * g, 'N'),                      # 1
        N(lambda g: F(588, 100) / (20 * g), ''),                   # 2 mu = F / (m g)
        N(F(5, 100) * 196, 'N'),                                   # 3 F = mu R
        N(lambda g: F(4, 100) * g, 'm/s^2'),                       # 4 a = mu g
        N(lambda g: F(294, 1000) / g, ''),                         # 5
        N(lambda g: (F(4, 100) - F(2, 100)) * 20 * g, 'N'),        # 6
        N(lambda g: F(3, 100) * F(196, 10) * g, 'N', SF3,          # 7
          [lambda g: F(5, 100) * F(196, 10) * g, lambda g: F(2, 100) * F(196, 10) * g,    # the old mu; the decrease
           lambda g: F(3, 1000) * F(196, 10) * g]),                                       # a factor of 10
        T('\\mu g', 'F = mu m g and F = m a, so a = mu g'),        # 8
        T('Friction', 'the only horizontal force on a stone sliding without air resistance'),   # 9
        N(lambda g: 20 * g, 'N'),                                  # 10
        T('mg', 'on a flat surface with no other vertical force, R = mg'),                    # 11
        N(lambda g: stop(4, F(4, 100), g), 'm', SF3,               # 12 s = u^2 / 2a, a = mu g
          [lambda g: stop(4, F(4, 100), g) / 2, lambda g: 2 * stop(4, F(4, 100), g), 16]),      # u^2/4a, u^2/a, u^2
        N(lambda g: stop(3, F(3, 100), g), 'm', SF3,               # 13
          [lambda g: 3 / (F(3, 100) * g), lambda g: 2 * stop(3, F(3, 100), g), 9]),              # u/a, u^2/a, u^2
        N(lambda g: stop(5, F(5, 100), g), 'm', SF3,               # 14
          [lambda g: 2 * stop(5, F(5, 100), g), lambda g: 5 / (F(5, 100) * g), lambda g: stop(5, F(5, 100), g) / 2]),
        N(lambda g: sp.sqrt(exact(2 * F(3, 100) * g * 30)), 'm/s', None,   # 15 u = sqrt(2 a s)
          [lambda g: sp.sqrt(exact(F(3, 100) * g * 30)), lambda g: sp.sqrt(exact(4 * F(3, 100) * g * 30)),
           lambda g: F(3, 100) * g * 30]),                                                # root(as), root(4as), as
        N(F(4) / F(4, 10), 's'),                                   # 16 t = u / a
        N(lambda g: stop(6, F(4, 100), g), 'm', SF3,               # 17
          [36, lambda g: 2 * stop(6, F(4, 100), g), lambda g: stop(6, F(4, 100), g) / 2]),
        N(lambda g: stop(4, F(2, 100), g) - stop(4, F(4, 100), g), 'm', SF3,     # 18
          [lambda g: (stop(4, F(2, 100), g) - stop(4, F(4, 100), g)) / 2, lambda g: stop(4, F(2, 100), g),
           lambda g: (stop(4, F(2, 100), g) - stop(4, F(4, 100), g)) / 4]),               # half; the swept distance; a quarter
        N(lambda g: sp.sqrt(exact(2 * F(5, 100) * g * 25)), 'm/s', None,   # 19
          [25, sp.sqrt(50), lambda g: 2 * sp.sqrt(exact(2 * F(5, 100) * g * 25))]),          # s; root(2s); double
        N(lambda g: F(3) ** 2 / (2 * F(45, 2)) / g, '', SF3,       # 20 mu = u^2 / (2 s g)
          [lambda g: F(3) ** 2 / F(45, 2) / g, lambda g: F(3) ** 2 / (4 * F(45, 2)) / g]),      # the 2 left out; halved
        N(lambda g: sp.sqrt(exact(4 + 2 * F(4, 100) * g * 12)), 'm/s', None,   # 21 u^2 = v^2 + 2 a s (t5-001)
          [sp.sqrt(sp.Rational(496, 100)), lambda g: sp.sqrt(exact(4 + F(4, 100) * g * 12)),
           lambda g: sp.sqrt(exact(2 * F(4, 100) * g * 12))]),                            # g dropped; the 2; v^2
        N(2 * F(40) / 10, 'm/s'),                                  # 22 s = (u + 0) t / 2
        N(5 - F(1, 2) * 6, 'm/s'),                                 # 23
        N(20 * 3, 'kg m/s'),                                       # 24
        N(19 * F(9, 2), 'kg m/s'),                                 # 25
        N(F(80, 20), 'm/s'),                                       # 26
        T('A stops, B moves at 4 m/s', 'equal masses, perfectly elastic: the velocities exchange'),   # 27
        N(3, 'm/s'),                                               # 28 equal masses, elastic: B takes A's speed
        N(0, 'm/s'),                                               # 29
        N(F(20 * 5, 40), 'm/s'),                                   # 30
        N(F(2 * 20, 30) * 4, 'm/s'),                               # 31 v_B = 2 m_A u / (m_A + m_B)
        N(F(20 * 4, 30), 'm/s'),                                   # 32
        N(5 - 2, 'm/s'),                                           # 33
        N(100, 'kg m/s'),                                          # 34
        N(20 * 3, 'Ns'),                                           # 35
        N(F(60) / F(1, 10), 'N'),                                  # 36
        T('Momentum AND kinetic energy', 'definition of a perfectly elastic collision'),          # 37
        T('Momentum only', 'kinetic energy is not conserved when bodies stick'),                  # 38
        T('Perfectly inelastic collision', 'bodies that stick together'),                         # 39
        T('Yes — elastic collision', 'KE 160 J before and after'),                                # 40
        T('160 J before, 80 J after — energy lost', '1/2 x 20 x 16 = 160; 1/2 x 40 x 4 = 80'),     # 41
        T('Heat and sound', 'the KE lost in an inelastic collision'),                             # 42
        N(F(1, 2) * 20 * 16, 'J'),                                 # 43
        N(0, 'm/s'),                                               # 44
        N(F(20 * 3 + 20 * 1, 40), 'm/s'),                          # 45
        N(lambda g: stop(5, F(5, 100), g), 'm', SF3,               # 46
          [lambda g: 2 * stop(5, F(5, 100), g), lambda g: 5 / (F(5, 100) * g), lambda g: stop(5, F(5, 100), g) / 2]),
        N(lambda g: sp.sqrt(exact(25 - 2 * F(4, 100) * g * 20)), 'm/s', SF3,   # 47
          [lambda g: sp.sqrt(exact(2 * F(4, 100) * g * 20)), lambda g: 5 - sp.sqrt(exact(2 * F(4, 100) * g * 20)),
           lambda g: 25 - 2 * F(4, 100) * g * 20]),                 # root(2as); u less it; v^2 not rooted
        N(3, 'm/s'),                                               # 48
        N(lambda g: stop(3, F(4, 100), g), 'm', SF3,               # 49
          [lambda g: 2 * stop(3, F(4, 100), g), 9, lambda g: 2 * 3 / (F(4, 100) * g)]),          # u^2/a; u^2; 2u/a
        N(lambda g: sp.sqrt(exact(2 * F(4, 100) * g * 30)), 'm/s'),    # 50
        T(lambda g: '%s m with, %s m without' % (sf(stop(3, F(2, 100), g)), sf(stop(3, F(4, 100), g))),
          'u^2 / (2 mu g) with mu = 0.02 and with mu = 0.04, each to 3 s.f.'),                   # 51
        N(lambda g: F(200) / (F(4, 100) * 20 * g), 'm', SF3,       # 52 KE = mu m g d
          [lambda g: 2 * F(200) / (F(4, 100) * 20 * g), 10, 200]),                               # doubled; KE / m; KE
        T('Loss in kinetic energy', 'the work-energy principle'),                                 # 53
        N(F(4) ** 2 / (2 * F(3, 10)), 'm'),                        # 54
        T('Equal in magnitude, opposite in direction', "Newton's third law"),                     # 55
    ],
    'level4': [
        N(lambda g: F(4, 100) * 20 * g, 'N', SF3),                 # 0
        N(lambda g: F(35, 1000) * g, 'm/s^2', SF3),                # 1
        N(lambda g: F(36) / (2 * F(4, 100) * g), 'm', SF3),        # 2
        N(lambda g: F(1, 10) * 50 * g, 'N'),                       # 3
        N(F(4) / (2 * F(4905, 100) / 50), 'm', SF3),               # 4
        N(F(20 * 5, 40), 'm/s', SF3),                              # 5
        N(F(1500 * 20 + 1000 * 10, 2500), 'm/s'),                  # 6
        N(F(2 - 6, 8) * 8, 'm/s'),                                 # 7 velocity, original direction positive (t5-002)
        N(F(1, 2) * (-8 - 10), 'Ns'),                              # 8
        N(F(120, 20), 'm/s'),                                      # 9
        N(100 * (1 - F(1, 2) * 40 * 4 / (F(1, 2) * 20 * 16)), '%'),  # 10
        N(F(4 - 1, 5), ''),                                        # 11
        T('Perfectly elastic', 'e = 1'),                                                          # 12
        T('Perfectly inelastic', 'e = 0'),                                                        # 13
        N(lambda g: F(125, 10) / (25 * g), '', SF3,                # 14
          [F(125, 10) / 25, F(25) / F(125, 10), lambda g: F(125, 100) / (25 * g)]),              # F / m; m / F; a factor of 10
        N(20 * F(4, 8), 'N'),                                      # 15
        N(lambda g: F(4, 100) * 20 * g * 30, 'J', None,            # 16
          [lambda g: F(4, 1000) * 20 * g * 30, lambda g: F(4, 10) * 20 * g * 30, lambda g: F(2, 100) * 20 * g * 30]),
        N(F(1, 2) * 20 * 25, 'J'),                                 # 17
        N(lambda g: (60 - F(15, 100) * 30 * g) / 30, 'm/s^2', None,    # 18
          [F(60, 30), lambda g: F(15, 100) * g, F(15, 100)]),                                    # no friction; mu g; mu
        T(lambda g: '%s \\leq \\mu \\leq %s' % (sf(F(36) / (2 * g * 32)), sf(F(36) / (2 * g * 28))),
          'mu = u^2 / (2 g s) for s from 32 down to 28, each to 3 s.f.'),                        # 19
    ],
}
STATED = {
    ('alevel', 11): ('no other vertical forces', 'R = mg only when no other vertical force acts (s1-004)'),
    ('alevel', 20): ('before stopping', 'the key takes v = 0 at 22.5 m (s1-003)'),
}
HEAD_ON = re.compile(r'head-on|directly|along the line of centres', re.I)


def ke_claim(o):
    """(KE before, KE after) stated by a worded option, or None."""
    m = re.match(r'\s*(\d+(?:\.\d+)?) J before, (\d+(?:\.\d+)?) J after', o)
    if m:
        return F(m.group(1)), F(m.group(2))
    m = re.match(r'\s*Equal\W+(\d+(?:\.\d+)?) J each', o)
    if m:
        return F(m.group(1)), F(m.group(1))
    return None


def check_conventions(fails, w, lv, i, q, opts):
    ctx, text = q['ctx'], ' '.join([q['ctx'], q['ask'], q['q']])
    if re.search(r'\b(hits?|collides?|collision|strikes?|impact)\b', ctx, re.I) and re.search(r'\d m/s', ctx) \
            and (re.search(r'(?<!in)elastic', text, re.I) or 'After:' in ctx or 'separation' in ctx) \
            and not re.search(r'\b(stick|stuck|lock)', ctx, re.I) and not HEAD_ON.search(ctx):
        fails.append('%s: a collision whose answer needs it one-dimensional, never said to be head-on (SR-17; a'
                     ' glancing hit sends the stones off at angles)' % w)
    if re.search(r'\bsurface\b', ctx, re.I) and not re.search(r'horizontal|flat', ctx, re.I):
        fails.append('%s: a surface never said to be horizontal; the key takes R = mg (SR-17)' % w)
    if re.search(r'\b(pushed|pulled|push|pull)\b', ctx, re.I) and not re.search(r'\b(pushed|pulled)\s+horizontally|horizontal (force|push|pull)', ctx, re.I):
        fails.append('%s: a push or pull never said to be horizontal; the key takes all of it along the surface (SR-17)' % w)
    if (lv, i) in STATED and STATED[(lv, i)][0] not in ctx:
        fails.append('%s: does not say "%s"; %s (SR-17)' % (w, STATED[(lv, i)][0], STATED[(lv, i)][1]))
    claims = [(o, ke_claim(o)) for o in opts]
    claims = [(o, c) for o, c in claims if c is not None]
    for a in range(len(claims)):
        for b in range(a + 1, len(claims)):
            if claims[a][1] == claims[b][1]:
                fails.append('%s: options %s and %s state the same KE before and after (SR-4: four distinct answers)'
                             % (w, claims[a][0], claims[b][0]))


AUDIT = {('alevel', 0): 't5-006', ('alevel', 21): 't5-001', ('level4', 7): 't5-002'}
UNIT_NAMES = {'N', 'm', 's', 'J', 'Ns', 'm/s', 'm/s^2', 'kg m/s', '%', ''}


def opt_value(o):
    """An option as (exact SymPy value or None, decimal shown after approx or None, unit)."""
    s = o.replace('\\text{', '').replace('}', ' ').replace('{', '').replace('\\%', '%').replace('−', '-')
    s = re.sub(r'\(it bounces back\)|\(bounces back\)', '', s)
    approx = None
    if '\\approx' in s:
        s, a = s.split('\\approx')
        am = re.search(r'(-?\d+(?:\.\d+)?)\s*(.*)$', a)
        approx, aunit = am.group(1), am.group(2)
        s = s.strip() + ' ' + aunit
    m = re.match(r'\s*\\sqrt(-?[\d.]+)(.*)$', s.replace('\\sqrt ', '\\sqrt'))
    if m:
        return sp.sqrt(sp.nsimplify(m.group(1))), approx, norm_unit(m.group(2))
    m = re.match(r'\s*\\dfrac\s*(-?[\d.]+)\s+(-?[\d.]+)(.*)$', s)
    if m:
        return sp.nsimplify(m.group(1)) / sp.nsimplify(m.group(2)), approx, norm_unit(m.group(3))
    m = re.match(r'\s*(-?\d+(?:\.\d+)?)\s*(.*)$', s)
    if not m:
        return None, approx, ''
    # a decimal literal is that rational exactly (nsimplify('0.0510') guesses a product of surds)
    return sp.Rational(m.group(1)), approx, norm_unit(m.group(2))


def norm_unit(u):
    return re.sub(r'\s+', ' ', re.sub(r'\s*\^\s*', '^', u)).strip()


def rounded(v, prec):
    d = Decimal(str(sp.N(v, 40)))
    if prec[0] == 'dp':
        return d.quantize(Decimal(1).scaleb(-prec[1]), rounding=ROUND_HALF_UP)
    if d == 0:
        return d
    e = d.adjusted() - prec[1] + 1
    return d.quantize(Decimal(1).scaleb(e), rounding=ROUND_HALF_UP)


def dp_of(text):
    m = re.search(r'-?\d+\.(\d+)', text)
    return len(m.group(1)) if m else 0


def stated_g(q):
    """Every value of g the item's context states, as written ('g = 9.8 m/s²' -> '9.8')."""
    return re.findall(r'\bg\s*=\s*(\d+(?:\.\d+)?)', q.get('ctx') or '')


def resolve(fails, w, lv, q, tg):
    """The target with every function of g called with the g the item's own context states (SR-37): never a constant
    here or in the page. Fails an item that uses g without stating it, states two values, states one that is not its
    level's (A-Level 9.8, every other level 9.81, never 10), or states one that its target is not computed from. Also:
    an acceleration the item gives beside mu and g ("(a = 0.392 m/s²)", "a = 0.392" in its working line) is mu g."""
    fns = [x for x in ([tg[1]] + list(tg[4] if tg[0] == 'num' else ())) if callable(x)]
    st = stated_g(q)
    g = SR37[lv]
    if len(set(st)) > 1:
        fails.append('%s: states two values of g (%s)' % (w, ', '.join(st)))
    if st:
        g = F(st[0])
        if g != SR37[lv]:
            fails.append('%s: states g = %s; SR-37 gives g = %s at this level (A-Level 9.8, every other level 9.81, '
                         'never 10)' % (w, st[0], float(SR37[lv])))
        if not fns:
            fails.append('%s: states g = %s, but its target is not computed from it: give it as a function of g'
                         % (w, st[0]))
        mu = re.findall(r'μ = (\d+(?:\.\d+)?)', q['ctx'])
        for a in re.findall(r'\ba = (\d+(?:\.\d+)?)', q['ctx'] + ' ' + q['q']):
            if len(mu) == 1 and F(a) != F(mu[0]) * g:
                fails.append('%s: gives a = %s, but mu g = %s x %s = %s' % (w, a, mu[0], st[0], float(F(mu[0]) * g)))
    elif fns:
        fails.append('%s: uses g but does not state its value (SR-37)' % w)

    def f(x):
        return x(g) if callable(x) else x
    if tg[0] == 'text':
        return ('text', f(tg[1]), tg[2]), ()
    return ('num', exact(f(tg[1])), tg[2], tg[3]), [exact(f(x)) for x in tg[4]]


def check_bank(fails, bank):
    for lv in TARGETS:
        items = bank.get(lv, [])
        if len(items) != len(TARGETS[lv]):
            fails.append('%s: %d items, TARGETS has %d (review the new items and extend TARGETS)'
                         % (lv, len(items), len(TARGETS[lv])))
            continue
        for i, (q, tg) in enumerate(zip(items, TARGETS[lv])):
            w = '%s[%d] (%s | %s)%s' % (lv, i, q['ctx'][:60], q['ask'],
                                       ' (curling-friction-%s)' % AUDIT[(lv, i)] if (lv, i) in AUDIT else '')
            opts = [q['correct']] + q['d']
            if len(set(opts)) != 4:
                fails.append('%s: %d options, not 4 distinct' % (w, len(set(opts))))
            if ((re.search(r'friction force', q['ask'], re.I) and 'μ' in q['ctx'])
                    or (re.search(r'friction force', q['ctx'], re.I) and 'μ' in q['ask'])) \
                    and not re.search(r'slid|moving|sweep', q['ctx'], re.I):
                fails.append('%s: relates a friction force to mu R but never says the stone slides (at rest with no'
                             ' applied force there is no friction; mu = F / R only for limiting friction)' % w)
            check_conventions(fails, w, lv, i, q, opts)
            tg, wrong = resolve(fails, w, lv, q, tg)
            if tg[0] == 'text':
                if q['correct'] != tg[1]:
                    fails.append('%s: keyed %s, reviewed %s (%s)' % (w, q['correct'], tg[1], tg[2]))
                continue
            _, target, unit, prec = tg
            vals = [opt_value(o) for o in opts]
            exact, approx, kunit = vals[0]
            if exact is None:
                fails.append('%s: the key %s cannot be read' % (w, q['correct']))
                continue
            stated = prec or ((('dp', dp_of(approx)) if approx else None))
            if prec is None and approx is None and not sp.nsimplify(exact).equals(target):
                # a rounded key with no stated precision
                r = ('dp', dp_of(q['correct']))
                if Decimal(str(sp.N(exact, 40))) == rounded(target, r):
                    fails.append('%s: the key %s is rounded but the item states no precision (SR-1)' % (w, q['correct']))
                else:
                    fails.append('%s: keyed %s, the answer is %s' % (w, q['correct'], sp.N(target, 8)))
                continue
            if prec:
                if 's.f.' not in q['ask'] + q['ctx'] and 'significant' not in q['ask'] + q['ctx'] and prec[0] == 'sf':
                    fails.append('%s: the key is rounded to %d s.f. but the item does not say so (SR-1)' % (w, prec[1]))
                if Decimal(str(sp.N(exact, 40))) != rounded(target, prec) or \
                        (prec[0] == 'sf' and len(re.sub(r'[^0-9]', '', q['correct'].split('\\')[0]).lstrip('0')) != prec[1]
                         and not q['correct'].startswith('2.50')):
                    if Decimal(str(sp.N(exact, 40))) != rounded(target, prec):
                        fails.append('%s: keyed %s, the answer is %s (%s)' % (w, q['correct'], rounded(target, prec), prec))
            else:
                if not sp.simplify(exact - target) == 0:
                    fails.append('%s: keyed %s, the answer is %s' % (w, q['correct'], sp.N(target, 8)))
                if approx is not None and Decimal(approx) != rounded(target, ('dp', dp_of(approx))):
                    fails.append('%s: the key shows %s, the answer rounds to %s' % (w, approx, rounded(target, ('dp', dp_of(approx)))))
            if re.search(r'\bspeed\b', q['ask'], re.I) and exact < 0:
                fails.append('%s: asks for a speed and keys %s; a speed is never negative (ask for the velocity, with'
                             ' a stated positive direction)' % (w, q['correct']))
            if kunit != unit and not (unit == 'm/s' and kunit.startswith('m/s')):
                fails.append('%s: the key\'s unit %r, expected %r' % (w, kunit, unit))
            for o, (ev, av, ou) in zip(opts[1:], vals[1:]):
                if ev is None:
                    continue
                if sp.simplify(ev - target) == 0 or (stated and Decimal(str(sp.N(ev, 40))) == rounded(target, stated)):
                    fails.append('%s: the wrong option %s equals the answer (SR-16)' % (w, o))
            # each wrong option recomputed from the mistake it models, with the stated g: some option shows it, exactly,
            # or rounded half up at the precision the item states (else at the places that option shows) (SR-37;
            # contract GRAVITY-RULE)
            for x in wrong:
                def shows(o, ev, av):
                    if ev is None:
                        return False
                    if sp.simplify(ev - x) == 0:
                        return True
                    lit = av if av is not None else re.match(r'\s*(-?\d+(?:\.\d+)?)', o.replace('\\text{', ''))
                    lit = lit if isinstance(lit, str) or lit is None else lit.group(1)
                    return lit is not None and Decimal(lit) == rounded(x, prec or ('dp', dp_of(lit)))
                if not any(shows(o, ev, av) for o, (ev, av, ou) in zip(opts[1:], vals[1:])):
                    fails.append('%s: no wrong option is %s, the mistake its options model, worked with the stated g'
                                 % (w, sp.N(x, 6)))
            for a in range(len(vals)):
                for b in range(a + 1, len(vals)):
                    if vals[a][0] is not None and vals[b][0] is not None and sp.simplify(vals[a][0] - vals[b][0]) == 0 \
                            and vals[a][2] == vals[b][2]:
                        fails.append('%s: options %s and %s are equal in value' % (w, opts[a], opts[b]))


SWEEP_JS = r"""() => {
  window.setTimeout = () => 0; window.requestAnimationFrame = () => 0;
  const out = [];
  for (const lv of ['alevel', 'level4']) QUESTIONS[lv].forEach((q, i) => {
    for (const pick of [q.correct, ...q.d]) {
      level = lv; questions = [q]; qIdx = 0; totalQ = 1; score = 0; streak = 0; correctCount = 0;
      document.getElementById('progress').innerHTML = '<div class="pip current"></div>';
      showQ();
      const b = [...document.querySelectorAll('#options .opt-btn')].find(x => x.dataset.val === pick);
      if (!b) { out.push([lv, i, pick, 'not on screen']); continue; }
      b.click();
      const right = b.classList.contains('correct');
      if (right !== (pick === q.correct)) out.push([lv, i, pick, right ? 'marked right' : 'marked wrong']);
      if (pick !== q.correct) {
        const sol = document.getElementById('solution');
        if (!sol.classList.contains('show')) out.push([lv, i, pick, 'no worked solution shown']);
        if (sol.querySelector('.next-btn')) out.push([lv, i, pick, 'a hand-rolled Next button (canon 7.6: MaffsNext)']);
        if (!sol.querySelector('button')) out.push([lv, i, pick, 'no Next control']);
        if (window.MaffsNext) MaffsNext.clear(sol); sol.className = 'solution';
      }
    }
  });
  return out;
}"""

KATEX_DIR = None


def play(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)   # MaffsLock's 300 ms window: the sweep answers at once
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            bc.offline(ctx, base)
            if KATEX_DIR:
                ctx.route(lambda url: '/katex@0.16.9/dist/' in url, lambda route: route.fulfill(
                    path=os.path.join(KATEX_DIR, route.request.url.split('/dist/', 1)[1].split('?')[0])))
            ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof QUESTIONS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
            bank = page.evaluate('() => QUESTIONS')
            page.evaluate("() => { document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));"
                          " document.getElementById('game').classList.add('active'); }")
            for lv, i, pick, what in page.evaluate(SWEEP_JS):
                fails.append('%s[%d] in Chromium: option %s %s' % (lv, i, pick, what))
            browser.close()
            if errors:
                fails.append('page errors: %s' % '; '.join(errors[:3]))
            return bank
    finally:
        proc.terminate()
        proc.wait()


PLANTS = [
    ('alevel[21]', 't5-001: sqrt(4.96) keyed for the initial speed',
     "correct:'\\\\sqrt{13.408} \\\\approx 3.66 \\\\text{ m/s}',d:['\\\\sqrt{4.96} \\\\approx 2.23 \\\\text{ m/s}'",
     "correct:'\\\\sqrt{4.96} \\\\approx 2.23 \\\\text{ m/s}',d:['\\\\sqrt{13.408} \\\\approx 3.66 \\\\text{ m/s}'"),
    ('level4[7]', 't5-002: the hammer\'s "speed" keyed -4', "ask:'Velocity of the hammer after the collision (take its original direction as positive)'",
     "ask:'Speed of hammer after (equal mass formula not valid here)'"),
    ('alevel[0]', 't5-006: the stone "sits on ice"', 'A 20 kg curling stone slides across the ice.',
     'A 20 kg curling stone sits on ice.'),
    ('alevel[41]', 's1-001: "Equal — 160 J each" beside 160/160', "d:['40 J before, 40 J after',",
     "d:['Equal — 160 J each',"),
    ('alevel[2]', 's1-002: friction force given, no sliding', 'A 20 kg stone sliding across the ice experiences',
     'A 20 kg stone experiences'),
    ('alevel[20]', 's1-003: no "before stopping"', 'travels 22.5 m before stopping.', 'travels 22.5 m.'),
    ('alevel[11]', 's1-004: "for any object, R equals"', 'for an object with no other vertical forces acting, R',
     'for any object, R'),
    ('alevel[54]', 's1-005: elastic collision not said head-on', 'collides head-on with a stationary stone',
     'collides with a stationary stone'),
    ('level4[18]', 's1-006: the crate\'s push not said horizontal', 'pushed horizontally with 60 N on a horizontal surface',
     'pushed with 60 N on a surface'),
    # SR-37 (GRAVITY-RULE): a key worked with the other level's g (0.04 x 20 x 9.81 x 30 = 235.44; with 9.8, 235.2);
    # an A-Level item stating 9.81; g = 10 put back
    ('level4[16]', 'SR-37: a Level 4 key worked with 9.8', "correct:'235.44 \\\\text{ J}'", "correct:'235.2 \\\\text{ J}'"),
    ('alevel[10]', 'SR-37: an A-Level item states 9.81', 'on a 20 kg stone on flat ice. g = 9.8.', 'on a 20 kg stone on flat ice. g = 9.81.'),
    ('alevel[17]', 'SR-37: g = 10 put back', 'A stone at 6 m/s. μ = 0.04. g = 9.8.', 'A stone at 6 m/s. μ = 0.04. g = 10.'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    ap.add_argument('--katex-dir', help='serve KaTeX from this local dist/ folder')
    args = ap.parse_args()
    global KATEX_DIR
    KATEX_DIR = args.katex_dir
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    bank = play(fails, html)
    if bank:
        check_bank(fails, bank)
    print('%s: %d items, every numerical key recomputed exactly, every option clicked in Chromium'
          % (SLUG, sum(len(v) for v in bank.values()) if bank else 0))
    ok = True
    if not args.no_selftest and not args.against:
        for tag, what, old, new in PLANTS:
            try:   # canon 7.9: a plant that is missing, repeated or unchanged fails as STALE PLANT
                src = pc.apply_plant(html, old, new, name=what)
            except pc.StalePlant as e:
                print('  %s' % e)
                ok = False
                continue
            rep = []
            planted = play(rep, src)
            if planted:
                check_bank(rep, planted)
            hit = [f for f in rep if f.startswith(tag)]
            ok = ok and pc.is_caught(hit)
            print('  self-test %-48s %s' % (what, ('caught: ' + hit[0][:110]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
