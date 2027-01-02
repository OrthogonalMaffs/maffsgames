#!/usr/bin/env python3
# ci-line: Force Resolver (every key recomputed with SymPy, options distinct in value, every option clicked in Chromium) |
"""Force Resolver: every key recomputed with SymPy, options distinct in value, every option clicked in Chromium.

The tranche 5 audit (6 Oct 2026) found keys that their own data contradicts (level4 :179 keyed 1.79 m/s^2 for 1.40;
:189 a truss with no equilibrium force; alevel :164 keyed the 60 degree string's tension; :147 keyed "No" for a
particle that slides), distractors equal to their keys (50 cos 30 N beside 25 root 3 N, 12 cos 0 N beside 12 N),
duplicate-value wrong options, figures worked with g = 9.8 under a stated 9.81, an unstated g, and rounding at the
wrong place. Project Claude supplied replacement data for :189 (7 Oct 2026).

Keys. KEYS below holds, for every item with a numeric answer, the answer computed from the item's own data (SymPy,
  exact; angles in degrees; where an item gives a trig value, that value), with its unit. The shown key must match it
  at the precision it is shown to, in that unit. A text key that quotes figures (FIGS) has each figure recomputed.
  Every other text key is a reviewed judgement, pinned by the item's content hash (REVIEWED; --print-pins).
Options (SR-4, SR-16). No two options are equal in value (an option written as an expression, 25 root 3 N, is
  evaluated), and no distractor equals the key. Where this fix wrote a distractor (REASONS), it is recomputed from
  its named error.
Claims. Every numeric equality or approximation written in a key or a working line holds. Every working line that
  contains letters (T - mg = ma, m_B g = (m_A + m_B)a ...) is evaluated with the item's own data and its key bound to
  its symbols (WORKING): each side of every = must be equal, and a working line with no = must equal the key; a lettered
  working line with no WORKING entry fails. An item that follows another (CHAIN) quotes its predecessor's key and
  restates every mass its predecessor gives, and no context refers to another item ("Same system ..."): startGame
  shuffles the bank, so an item's words must stand alone (SR-17; force-resolver-s1-001).
Conventions (SR-17). Each item in STATED names the convention its key relies on ("light", "horizontal beam",
  "smooth table" ...; force-resolver-s1-002..007).
Precision (SR-1, SR-17). Where a key is not the exact value of its own data at the precision it is shown to, the
  ask or context states a precision ("to 3 s.f.", "to 1 d.p.") that the shown figure has (force-resolver-s1-008).
Gravity (SR-37; contract GRAVITY-RULE, 4 Dec 2026). Every key, quoted figure, g-dependent distractor and working
  line of an item that uses g is a function of the g the item's own context states (stated_g), never a constant here
  or in the page; an item that uses g must state it, and the stated value must be its level's: 9.8 at A-Level, 9.81 at
  Level 4, never 10. Three plants: a key worked with the other level's g, an item stating it, g = 10 put back.
Verdicts (SR-31). No wrong option gives the key's verdict (VERDICT items: no distractor starts with it).
Chromium (390x844 and 320x568). Every option of every item is clicked through the game's own handler: the key is
  marked right; any other option is marked wrong, shows the answer and waits for the shared Next control (MaffsNext,
  canon 7.6). No raw TeX on screen; the page never scrolls sideways.

A self-test plants faults back, each of which must FAIL naming its item: two of the audit's own (t5-002: the rope item
keyed 1.79; t5-005: '49 cos 30 N' beside the key 24.5 root 3 N, as '50 cos 30 N' was beside 25 root 3 N before SR-37), and SWEEP-1's old text (s1-001 the "Same system"
context; s1-002 the beam without "light"; s1-005 the table without "smooth"; s1-008 the angle ask without its
precision; a "Yes" distractor beside a "Yes" key; a wrong working line).

    python scripts/verify-force-resolver.py [--no-selftest] [--against FILE] [--katex-dir DIR] [--print-pins]
"""
import argparse
import hashlib
import json
import os
import re
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'force-resolver'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
R = sp.Rational
D = sp.pi / 180
SIN, COS, TAN, ATAN, SQRT = sp.sin, sp.cos, sp.tan, sp.atan, sp.sqrt


def deg(a):
    return a * D


def sd(a):
    return SIN(deg(a))


def cd(a):
    return COS(deg(a))


# SR-37 (canon 0.3; contract GRAVITY-RULE, 4 Dec 2026): A-Level takes g = 9.8, every other level 9.81, never 10. Every
# figure below that depends on g is a function of the g THE ITEM STATES (read from its context by stated_g(), never a
# constant here or in the page); resolve() calls each with it, and fails an item that uses g without stating it, or
# states a value that is not its level's.
SR37 = {'alevel': R(98, 10), 'level4': R(981, 100)}
MS2 = 'm/s^2'

# Every numeric key from the item's own data: (value, unit).
KEYS = {
    ('alevel', 0): (10 * cd(30), 'N'), ('alevel', 1): (10 * sd(30), 'N'), ('alevel', 2): (20 * cd(45), 'N'),
    ('alevel', 3): (50 * cd(60), 'N'), ('alevel', 4): (50 * sd(60), 'N'), ('alevel', 5): (12 * cd(0), 'N'),
    ('alevel', 6): (12 * cd(90), 'N'), ('alevel', 7): (SQRT(8 ** 2 + 6 ** 2), 'N'),
    ('alevel', 8): (ATAN(R(6, 8)) / D, '°'), ('alevel', 9): (SQRT(5 ** 2 + 12 ** 2), 'N'),
    ('alevel', 10): (100 * R(8, 10), 'N'), ('alevel', 11): (100 * R(6, 10), 'N'),           # the given 0.8 and 0.6
    ('alevel', 12): (R(20, 5), MS2), ('alevel', 13): (3 * 2, 'N'), ('alevel', 14): (R(24, 8), 'kg'),
    ('alevel', 15): (R(30, 10), MS2), ('alevel', 16): (lambda g: (30 - R(2, 10) * 10 * g) / 10, MS2),
    ('alevel', 18): (lambda g: 800 * (g + 2), 'N'), ('alevel', 19): (lambda g: 800 * (g - R(3, 2)), 'N'),
    ('alevel', 20): (lambda g: (756 - 70 * g) / 70, MS2 + ' upward'), ('alevel', 21): (lambda g: 60 * g, 'N'),
    ('alevel', 22): (lambda g: 5 * g * sd(30), 'N'), ('alevel', 23): (lambda g: 5 * g * cd(30), 'N'),
    ('alevel', 24): (lambda g: g * sd(30), MS2), ('alevel', 25): (lambda g: g * sd(45), MS2),
    ('alevel', 26): (lambda g: 10 * g * (sd(30) - R(3, 10) * cd(30)), 'N'), ('alevel', 27): (TAN(deg(30)), ''),
    ('alevel', 28): (lambda g: 2 * g * sd(20), 'N'), ('alevel', 29): (lambda g: 8 * g * sd(30) + 8 * 2, 'N'),
    ('alevel', 30): (lambda g: g * (R('0.643') - R(2, 10) * R('0.766')), MS2),            # the given 0.643, 0.766
    ('alevel', 35): (lambda g: (3 - 2) * g / 5, MS2),
    ('alevel', 36): (lambda g: 2 * (g + R('1.96')), 'N'),                                 # the a it quotes (CHAIN)
    ('alevel', 37): (lambda g: (5 - 3) * g / 8, MS2), ('alevel', 38): (lambda g: 6 * g / 10, MS2),
    ('alevel', 39): (4 * R('5.88'), 'N'),                                                 # T = m_A a, the a it quotes
    ('alevel', 40): (lambda g: (6 * g - R(1, 4) * 4 * g) / 10, MS2),
    ('alevel', 42): (lambda g: (3 * g - 2 * g * sd(30)) / 5, MS2), ('alevel', 44): (R(4800 - 300, 1600), MS2),
    ('alevel', 45): (SQRT(3 ** 2 + 4 ** 2), 'N'), ('alevel', 46): (SQRT(5 ** 2 + 12 ** 2), 'N'),
    # 10 N hangs from strings at 30 and 60 degrees: T30 cos 30 = T60 cos 60; T30 sin 30 + T60 sin 60 = 10
    ('alevel', 47): (10 * cd(60) / (sd(30) * cd(60) + sd(60) * cd(30)), 'N'),
    ('alevel', 50): (lambda g: 5 * g, 'N'), ('alevel', 51): (40, 'N'),
    ('level4', 0): (500 * R('0.906'), 'N'), ('level4', 1): (500 * R('0.423'), 'N'),
    ('level4', 2): (2 / cd(40), 'kN'), ('level4', 3): (10 / TAN(deg(50)), 'kN'),
    ('level4', 4): (SQRT(300 ** 2 + 400 ** 2), 'N'), ('level4', 5): (ATAN(R(400, 300)) / D, '°'),
    ('level4', 6): (lambda g: 80 * g * sd(15), 'N'),
    ('level4', 7): (lambda g: 200 * g * (sd(20) + R(3, 10) * cd(20)), 'N'),
    ('level4', 8): (lambda g: (200 * cd(35) - R(1, 4) * (50 * g - 200 * sd(35))) / 50, MS2),
    ('level4', 9): (5 / sd(30), 'kN'), ('level4', 10): (R(6000 - 1000, 2000), MS2),
    ('level4', 11): (500 * R(5, 2) + 200, 'N'), ('level4', 12): (8 / sd(60), 'kN'),
    ('level4', 13): (250 * cd(20), 'N'), ('level4', 14): (3 / (2 * cd(45)), 'kN'),
    ('level4', 17): (lambda g: 60 * g / 2, 'N'), ('level4', 18): (SQRT(10 ** 2 + 8 ** 2), 'kN'),
}

# Figures quoted inside a text key: each (value, decimals) must appear in it
FIGS = {
    ('alevel', 32): [(lambda g: 5 * g * sd(30), 1), (lambda g: R(4, 10) * 5 * g * cd(30), 1)],
    ('level4', 15): [(lambda g: 12 * g * sd(25), 1), (lambda g: R(35, 100) * 12 * g * cd(25), 1)],
    ('alevel', 17): [(10 - 4, 0), (R(10 - 4, 2), 0)],
}

# The distractors written by a fix, each from its named error. GRAVITY-RULE (4 Dec 2026) recomputed every distractor
# that depends on g from the same error it modelled under g = 10; each is here, a function of the stated g.
REASONS = {
    ('alevel', 4): [(50 * SQRT(3), 'sin 60 taken as root 3')],
    ('alevel', 5): [(1, 'cos 0 = 1, the 12 left out')],
    ('alevel', 16): [(3, 'no friction'), (lambda g: R(2, 10) * g, 'mu g, the friction deceleration alone'),
                     (lambda g: (30 - R(2, 10) * 10 * g) / 100, 'divided by the mass twice')],
    ('alevel', 18): [(lambda g: 800 * g, 'mg'), (800 * 2, 'ma'), (lambda g: 800 * (g - 2), 'm(g - a)')],
    ('alevel', 19): [(lambda g: 800 * g, 'mg'), (lambda g: 800 * (g + R(3, 2)), 'm(g + a)'), (800 * R(3, 2), 'ma')],
    ('alevel', 21): [(0, 'weightless'), (lambda g: 60 * g - 100, 'mg less 100'), (lambda g: 60 * g + 100, 'mg plus 100')],
    ('alevel', 22): [(lambda g: 5 * sd(30), 'g left out'), (lambda g: 5 * g * cd(30), 'mg cos 30'), (lambda g: 5 * g, 'mg')],
    ('alevel', 23): [(lambda g: 5 * cd(30), 'g left out'), (lambda g: 5 * g * sd(30), 'mg sin 30'), (lambda g: 5 * g, 'mg')],
    ('alevel', 24): [(lambda g: g, 'g'), (5 * sd(30), 'the mass for g'), (lambda g: g * cd(30), 'g cos 30')],
    ('alevel', 25): [(lambda g: g, 'g'), (lambda g: g / 2, 'g sin 30'), (lambda g: 4 * g, 'mg')],
    ('alevel', 26): [(lambda g: 10 * g * sd(30), 'no friction'), (lambda g: 10 * g * (sd(30) + R(3, 10) * cd(30)), 'friction added'),
                     (lambda g: R(3, 10) * 10 * g * cd(30), 'friction only')],
    ('alevel', 28): [(lambda g: 2 * g, 'mg'), (0, 'no friction')],
    ('alevel', 29): [(lambda g: 8 * g * sd(30), 'mg sin 30 only'), (8 * 2, 'ma only'), (lambda g: 8 * g + 8 * 2, 'mg + ma')],
    ('alevel', 35): [(lambda g: g / 2, 'g / 2'), (lambda g: g, 'g'), (R(1, 5), 'g left out')],
    ('alevel', 36): [(lambda g: 2 * g, 'm_B g'), (lambda g: 3 * g, 'm_A g'), (lambda g: 3 * 2 * g / 5, 'm_A m_B g / (m_A + m_B), the 2 left out')],
    ('alevel', 37): [(lambda g: g / 2, 'g / 2'), (lambda g: (5 - 3) * g / 16, 'half the answer'), (lambda g: g, 'g')],
    ('alevel', 38): [(lambda g: g, 'g'), (lambda g: 6 * g / 4, 'm_B g / m_A'), (R(4 * 6, 10), 'g left out')],
    # alevel 39 states no g (T = m_A a from the a it quotes); two of its wrong options are weights at the A-Level g
    ('alevel', 39): [(6 * SR37['alevel'], 'm_B g'), (4 * SR37['alevel'], 'm_A g'), (6 * R('5.88'), 'm_B a')],
    ('alevel', 40): [(lambda g: 6 * g / 10, 'no friction'), (lambda g: 4 * g / 10, 'the wrong mass hangs, no friction'),
                     (lambda g: (4 * g - R(1, 4) * 4 * g) / 10, 'the wrong mass hangs')],
    ('alevel', 42): [(lambda g: g / 2, 'g sin 30'), (lambda g: (3 - 2) * g / 5, 'the slope ignored'),
                     (lambda g: (3 * g + 2 * g * sd(30)) / 5, 'the weight component added')],
    ('alevel', 47): [(10 * cd(30) / (sd(30) * cd(60) + sd(60) * cd(30)), "the 60 degree string's tension")],
    ('alevel', 50): [(5, 'g left out'), (lambda g: 2 * 5 * g, '2mg'), (0, 'no tension')],
    ('alevel', 51): [(lambda g: 20 * g, 'mg'), (0, 'no friction'), (lambda g: 20 * g - 40, 'mg less the push')],
    ('level4', 7): [(lambda g: 200 * g * sd(20), 'no friction'), (lambda g: 200 * g, 'mg'),
                    (lambda g: R(3, 10) * 200 * g * cd(20), 'friction only')],
    ('level4', 8): [(R(200, 50), 'no friction, the whole 200 N'),
                    (lambda g: (200 * cd(35) - R(1, 4) * 50 * g) / 50, 'the rope does not lift: R = mg'),
                    (200 * cd(35) / 50, 'no friction')],
    ('level4', 13): [(250 / cd(20), 'divided by cos 20')],
    ('level4', 18): [(18, 'the forces added'), (2, 'subtracted'), (SQRT(10 ** 2 - 8 ** 2), 'root (10^2 - 8^2)')],
}

# The verdict a text key must give (each item's FIGS decide it: 25 > 17.3 and 49.8 > 37.3, so it slides)
VERDICT = {('alevel', 32): 'Yes', ('level4', 15): 'Yes'}

CHAIN = {('alevel', 36): ('alevel', 35), ('alevel', 39): ('alevel', 38), ('level4', 11): ('level4', 10)}

# The convention each key relies on, which its context must state (SR-17; SWEEP-1, 13 Oct 2026)
STATED = {
    ('level4', 17): ['light'],                                   # 294.3 N = mg/2 needs a weightless beam
    ('level4', 0): ['horizontal beam'], ('level4', 1): ['horizontal beam'],
    ('level4', 2): ['vertical wall', 'horizontal tie'],         # 2/cos 40: the arm 40 deg from vertical, a level tie
    ('alevel', 39): ['smooth table'],                            # T = m_A a needs no friction on A
    ('alevel', 51): ['horizontal force'],                        # friction = push needs the push horizontal
    ('alevel', 33): ['only forces'],                             # R = mg cos theta needs no other force across it
}

# Working lines with letters: each symbol's value from the item's own data, the key's symbol bound to the key
WORKING = {
    ('alevel', 7): {'R': 10, 'F_x': 8, 'F_y': 6},
    ('alevel', 8): {'\\theta': ATAN(R(6, 8)), 'F_x': 8, 'F_y': 6},
    ('alevel', 12): {'F': 20, 'm': 5, 'a': 4}, ('alevel', 13): {'F': 6, 'm': 3, 'a': 2},
    ('alevel', 14): {'F': 24, 'm': 3, 'a': 8},
    ('alevel', 16): lambda g: {'F_{net}': 30 - R(2, 10) * 10 * g, 'F': 30, '\\mu': R(2, 10), 'm': 10, 'g': g},
    ('alevel', 18): lambda g: {'T': 800 * (g + 2), 'm': 800, 'g': g, 'a': 2},
    ('alevel', 19): lambda g: {'T': 800 * (g - R(3, 2)), 'm': 800, 'g': g, 'a': R(3, 2)},
    ('alevel', 20): lambda g: {'R': 756, 'm': 70, 'g': g, 'a': (756 - 70 * g) / 70},
    ('alevel', 22): lambda g: {'m': 5, 'g': g, '\\theta': deg(30), '=': 5 * g * sd(30)},
    ('alevel', 23): lambda g: {'m': 5, 'g': g, '\\theta': deg(30), '=': 5 * g * cd(30)},
    ('alevel', 24): lambda g: {'a': g * sd(30), 'g': g, '\\theta': deg(30)},
    ('alevel', 26): lambda g: {'F_{net}': 10 * g * (sd(30) - R(3, 10) * cd(30)), 'm': 10, 'g': g, '\\theta': deg(30),
                               '\\mu': R(3, 10)},
    ('alevel', 29): lambda g: {'P': 8 * g * sd(30) + 8 * 2, 'm': 8, 'g': g, 'a': 2},
    ('alevel', 35): lambda g: {'m_A': 3, 'm_B': 2, 'g': g, 'a': (3 - 2) * g / 5},
    ('alevel', 36): lambda g: {'T': 2 * (g + R('1.96')), 'm_B': 2, 'g': g, 'a': R('1.96')},
    ('alevel', 38): lambda g: {'m_A': 4, 'm_B': 6, 'g': g, 'a': 6 * g / 10},
    ('alevel', 39): {'T': 4 * R('5.88'), 'm_A': 4, 'a': R('5.88')},
    ('alevel', 40): lambda g: {'m_A': 4, 'm_B': 6, 'g': g, '\\mu': R(1, 4), 'a': (6 * g - R(1, 4) * 4 * g) / 10},
    ('alevel', 42): lambda g: {'m_A': 2, 'm_B': 3, 'g': g, 'a': (3 * g - 2 * g * sd(30)) / 5},
    ('level4', 11): {'T': 1450},
}

REVIEWED = {
    ('alevel', 31): '9961b5b3', ('alevel', 33): 'a0f3de3c', ('alevel', 34): '763ef95c', ('alevel', 41): '8194136d',
    ('alevel', 43): '231e59e2', ('alevel', 48): '5ac7988b', ('alevel', 49): 'ea4371ce', ('level4', 16): '175453b6',
    ('level4', 19): '2b25ff49',  # 33, 34, L4 16, 19 re-pinned by FUNCTION-BRACKETS: brackets only
}

TAGS = {('level4', 8): 't5-002', ('level4', 18): 't5-003', ('alevel', 47): 't5-004', ('alevel', 23): 't5-005',
        ('alevel', 5): 't5-006', ('alevel', 32): 't5-007', ('level4', 7): 't5-011', ('alevel', 31): 't5-012',
        ('alevel', 35): 't5-013', ('alevel', 6): 'f0-001', ('alevel', 4): 't5-014', ('alevel', 22): 't5-014',
        ('level4', 13): 't5-014', ('alevel', 11): 't5-014', ('level4', 1): 't5-014', ('level4', 15): 't5-014',
        ('level4', 9): 't5-014'}


def where(lvl, i):
    t = TAGS.get((lvl, i))
    return '%s[%d]%s' % (lvl, i, ' (force-resolver-%s)' % t if t else '')


def pin(item):
    item = {k: v for k, v in item.items() if k != 'w'}   # the working is checked line by line (claims, below), not pinned
    return hashlib.sha1(json.dumps(item, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:8]


# ------------------------------------------------------------------ reading values
def latex_value(t):
    """A numeric TeX expression -> SymPy, or None."""
    s = t.replace('\\left', '').replace('\\right', '').replace('\\,', ' ').replace('\\;', ' ')
    s = re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
    s = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', s)
    s = s.replace('\\times', '*').replace('\\cdot', '*').replace('\\pi', ' pi ').replace('°', '*pi/180')
    s = re.sub(r'\\(sin|cos|tan)\s*', r'\1 ', s)
    s = re.sub(r'(?<=[\d)])\s*(?=[(a-z])', '*', s.strip())
    s = re.sub(r'(sin|cos|tan)\s+([\d.*/pi ]+)', r'\1(\2)', s)
    if re.search(r'[A-Za-z_\\]', re.sub(r'\b(sqrt|pi|sin|cos|tan)\b', '', s)):
        return None
    try:
        return sp.nsimplify(sp.sympify(s), rational=True) if 'pi' not in s and 'sqrt' not in s and 'sin' not in s \
            and 'cos' not in s else sp.sympify(s)
    except (sp.SympifyError, TypeError, SyntaxError):
        return None


PREFIX = {'kN': ('N', 1000), 'kNm': ('Nm', 1000), 'kW': ('W', 1000)}


def quantity(opt):
    """A single quantity -> (value, unit, decimals): '5.375 \\text{ kN}', '25\\sqrt{3} \\approx 43.3 \\text{ N}' (the
    value after the last = or \\approx), '36.9°', '4 \\text{ m/s}^2 \\text{ upward}', or an expression with a unit,
    '10\\tan(30°) \\text{ N}' (evaluated; decimals 6). None for anything else (text, two quantities, a symbol)."""
    s = opt
    for sep in ('\\approx', '='):
        if sep in s:
            s = s.rsplit(sep, 1)[1]
    s = s.strip()
    unit = ' '.join(x.strip() for x in re_findall(r'\\text\{([^{}]*)\}', s))
    head = re.sub(r'\\text\{[^{}]*\}', ' ', s)
    power = re.search(r'\^\{?2\}?', head)
    head = re.sub(r'\^\{?2\}?\s*$', '', head.strip()) if power else head
    unit = (unit.replace('m/s', 'm/s^2', 1) if power and 'm/s' in unit else unit).strip()
    if head.strip().endswith('°') and re.fullmatch(r'-?\d+(?:\.\d+)?°', head.strip()):
        num = head.strip()[:-1]
        return R(num), '°', len(num.split('.')[1]) if '.' in num else 0
    m = re.fullmatch(r'\s*(-?\d+(?:\.\d+)?)\s*', head)
    if m:
        if re.search(r'\d', unit.replace('^2', '')):
            return None
        num = m.group(1)
        return R(num), unit, len(num.split('.')[1]) if '.' in num else 0
    v = latex_value(head)
    if v is None or not unit or re.search(r'\d', unit.replace('^2', '')):
        return None
    return sp.nsimplify(v) if v.is_Rational else v, unit, 6


def re_findall(p, s):
    return re.findall(p, s)


def si(q):
    v, unit, _ = q
    first, _, rest = unit.partition(' ')
    base, f = PREFIX.get(first, (first, 1))
    return v * f, (base + ' ' + rest).strip()


def close(shown, exact, dec):
    return abs(sp.N(exact - shown, 30)) <= R(1, 2) * R(10) ** -dec + R(1, 10 ** 12)


def working_value(tex, bind):
    """A working line's side with letters -> SymPy, each symbol replaced by its value in `bind`; raises KeyError
    naming a symbol with no value."""
    s = tex.replace('\\left', '').replace('\\right', '').replace('\\,', ' ')
    out = []
    for tok in re.findall(r'\\[A-Za-z]+|[A-Za-z](?:_\{[^{}]*\}|_[A-Za-z0-9])?|.', s):
        if tok in ('\\sin', '\\cos', '\\tan'):
            out.append(' ' + tok[1:] + ' ')
        elif tok == '\\arctan':
            out.append(' atan ')
        elif tok in ('\\sqrt', '\\dfrac', '\\frac'):
            out.append(tok)
        elif tok == '\\times':
            out.append('*')
        elif tok.startswith('\\') or tok[0].isalpha():
            if tok not in bind:
                raise KeyError(tok)
            out.append('(%s)' % sp.sstr(bind[tok]))
        else:
            out.append(tok)
    s = ''.join(out)
    s = re.sub(r'(\d+(?:\.\d+)?)°', r'(\1*pi/180)', s)
    for _ in range(3):
        s = re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
        s = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', s)
    s = re.sub(r'(sin|cos|tan)\s+(\([^()]*\))', r'\1\2', s)
    s = re.sub(r'(?<=[\d)])\s*(?=[(a-z])', '*', s.strip())
    return sp.sympify(s)


def sig_figs(num):
    d = num.lstrip('-').replace('.', '').lstrip('0')
    return len(d)


# ------------------------------------------------------------------ SR-37: the g each item states
def stated_g(it):
    """Every value of g the item's context states, as written ('g = 9.8' -> '9.8')."""
    return re.findall(r'\bg\s*=\s*(\d+(?:\.\d+)?)', it.get('ctx') or '')


def resolve(fails, bank):
    """KEYS, FIGS, REASONS and WORKING with every function of g called with the g its own item states. Fails an item
    that uses g without stating it, states two values, states one that is not its level's (SR-37: A-Level 9.8, every
    other level 9.81, never 10), or states one that nothing here is computed from."""
    def needs(k):
        vals = [KEYS[k][0]] if k in KEYS else []
        vals += [v for v, _ in FIGS.get(k, [])] + [v for v, _ in REASONS.get(k, [])] + [WORKING.get(k)]
        return any(callable(v) for v in vals)
    gs = {}
    for lvl in ('alevel', 'level4'):
        for i, it in enumerate(bank[lvl]):
            k, w, st = (lvl, i), where(lvl, i), stated_g(it)
            if len(set(st)) > 1:
                fails.append('%s: states two values of g (%s)' % (w, ', '.join(st)))
            if st:
                gs[k] = R(st[0])
                if gs[k] != SR37[lvl]:
                    fails.append('%s: states g = %s; SR-37 gives g = %s at this level (A-Level 9.8, every other level '
                                 '9.81, never 10)' % (w, st[0], sp.N(SR37[lvl], 3)))
                if not needs(k):
                    fails.append('%s: states g = %s, but no figure here is computed from it: give its key and options '
                                 'as functions of g' % (w, st[0]))
            elif needs(k):
                fails.append('%s: uses g but does not state its value (SR-37)' % w)

    def f(x, k):
        return x(gs.get(k, SR37[k[0]])) if callable(x) else x
    return ({k: (f(v, k), u) for k, (v, u) in KEYS.items()},
            {k: [(f(v, k), d) for v, d in rows] for k, rows in FIGS.items()},
            {k: [(f(v, k), why) for v, why in rows] for k, rows in REASONS.items()},
            {k: f(v, k) for k, v in WORKING.items()})


# ------------------------------------------------------------------ the second twenty Level 4 items (NUMBER-TOPUPS)
# Items 20-39 (scripts/gen-force-resolver.py) are recomputed here from the text the student reads: the key and all
# three wrong options, each from its slip. A figure that uses g is a function of the g the item states.
FIRST_NEW = 20
NUM = r'(\d+(?:\.\d+)?)'


def from_text(it):
    """(kind, key, unit, distractors, conventions) for one new item, or None if no shape reads it."""
    t = it['ctx'] + ' | ' + it['ask']

    def m(pattern):
        hit = re.search(pattern, t)
        return None if not hit else [R(x) for x in hit.groups()]

    def num(key, unit, slips, stated=()):
        return 'key', key, unit, slips, list(stated)

    x = m(r'A ' + NUM + r' N force acts at ' + NUM + r'° to a horizontal beam\. cos \d+° = ' + NUM + r', sin \d+° = ' + NUM)
    if x:
        F, a, c, s = x
        mine, other = (c, s) if 'Horizontal component' in t else (s, c)
        if not ('Horizontal component' in t or 'Vertical component' in t) or abs(c - cd(a)) > R(1, 1000) \
                or abs(s - sd(a)) > R(1, 1000):
            return None
        return num(F * mine, 'N', [F * other, F, F / mine], ['horizontal beam'])
    x = m(r'supports a ' + NUM + r' kN load\. The bracket arm is at ' + NUM + r'° to a vertical wall, with a horizontal tie')
    if x:
        W, a = x
        return num(W / cd(a), 'kN', [W, W * cd(a), W * sd(a)], ['vertical wall', 'horizontal tie'])
    x = m(r'lifts a ' + NUM + r' kN load with a jib at ' + NUM + r'° to horizontal.*?Tension in the horizontal tie')
    if x:
        W, a = x
        return num(W / TAN(deg(a)), 'kN', [W, W * TAN(deg(a)), W * sd(a)])
    x = m(r'Two forces: ' + NUM + r' N at 0° and ' + NUM + r' N at 90°\. \| Resultant magnitude')
    if x:
        a, b = x
        return num(SQRT(a ** 2 + b ** 2), 'N', [a + b, abs(b - a), (a + b) / 2])
    x = m(r'Two forces: ' + NUM + r' N at 0° and ' + NUM + r' N at 90°\. \| Direction of resultant')
    if x:
        th = ATAN(x[1] / x[0]) / D
        return num(th, '°', [90 - th, 45, 30])
    x = m(r'body of mass ' + NUM + r' kg on a slope of ' + NUM + r'°\. g = 9\.81\. \| Component of weight along')
    if x:
        mass, a = x
        return num(lambda g: mass * g * sd(a), 'N', [lambda g: mass * g * cd(a), lambda g: mass * g, mass])
    x = m(r'A ' + NUM + r' kg crate on a ' + NUM + r'° ramp\. μ = ' + NUM + r'\. g = 9\.81\. \| Force required to push it up')
    if x:
        mass, a, mu = x
        return num(lambda g: mass * g * (sd(a) + mu * cd(a)), 'N',
                   [lambda g: mass * g * sd(a), lambda g: mass * g, lambda g: mu * mass * g * cd(a)])
    x = m(r'A ' + NUM + r' kg box is pulled along a floor by a rope at ' + NUM + r'° to horizontal with force ' + NUM
          + r' N\. μ = ' + NUM + r', g = 9\.81\. \| Acceleration')
    if x:
        mass, a, F, mu = x
        return num(lambda g: (F * cd(a) - mu * (mass * g - F * sd(a))) / mass, MS2,
                   [F / mass, lambda g: (F * cd(a) - mu * mass * g) / mass, F * cd(a) / mass])
    x = m(r'Forces: ' + NUM + r' kN down, T₁ at 30° to horizontal, T₂ horizontal\. \| T₁')
    if x:
        P = x[0]
        return num(P / sd(30), 'kN', [P, P * SQRT(3), P / 2])
    x = m(r'A ' + NUM + r' kg car tows an? ' + NUM + r' kg trailer\. Driving force ' + NUM + r' N\. Total resistance ' + NUM
          + r' N\. \| Acceleration')
    if x:
        M, mass, F, res = x
        return num((F - res) / (M + mass), MS2, [F / (M + mass), F / M, (F - res) / mass])
    x = m(r'A ' + NUM + r' kg car tows an? ' + NUM + r' kg trailer\. a = ' + NUM + r' m/s²\. Trailer resistance = ' + NUM
          + r' N\. \| Tension in tow bar')
    if x:
        M, mass, a, res = x
        return num(mass * a + res, 'N', [mass * a, mass * a - res, M * a])
    x = m(r'jib crane: horizontal tie, jib at ' + NUM + r'° to horizontal, load ' + NUM + r' kN\. \| Force in the jib')
    if x:
        a, W = x
        return num(W / sd(a), 'kN', [W, 2 * W, W / 2])
    x = m(r'belt drive applies ' + NUM + r' N at ' + NUM + r'° below horizontal.*?Horizontal force')
    if x:
        F, a = x
        return num(F * cd(a), 'N', [F * sd(a), F, F / cd(a)])
    x = m(r'hook supports a ' + NUM + r' kN load\. Two chains at ' + NUM + r'° either side of vertical\. \| Tension in each')
    if x:
        W, a = x
        return num(W / (2 * cd(a)), 'kN', [W / 2, W, W / cd(a)])
    x = m(r'A ' + NUM + r' kg engineer stands at the midpoint of a light \d+ m beam with a support at each end\. g = 9\.81')
    if x:
        mass = x[0]
        return num(lambda g: mass * g / 2, 'N', [lambda g: mass * g, lambda g: mass * g / 4, mass], ['light'])
    x = m(r'truss joint carries ' + NUM + r' kN at 0° and ' + NUM + r' kN at 90°\. A third force F')
    if x:
        a, b = x
        return num(SQRT(a ** 2 + b ** 2), 'kN', [a + b, a - b, SQRT(a ** 2 - b ** 2)])
    x = m(r'rough slope\. θ = ' + NUM + r'°, mass = ' + NUM + r' kg, μ = ' + NUM + r', g = 9\.81\. \| Will it slide')
    if x:
        a, mass, mu = x
        down, grip = (lambda g: mass * g * sd(a)), (lambda g: mu * mass * g * cd(a))
        return 'slide', [(down, 1), (grip, 1)], 'Yes' if sp.N(down(R(981, 100))) > sp.N(grip(R(981, 100))) else 'No', \
            None, []
    return None


def new_items(fails, bank):
    """KEYS, REASONS, FIGS, VERDICT and STATED for the new items, read from their text; an item no shape reads fails."""
    seen = set()
    for i, it in enumerate(bank['level4']):
        if it['ctx'] + it['ask'] in seen:
            fails.append('level4[%d]: the same question twice' % i)
        seen.add(it['ctx'] + it['ask'])
        if i < FIRST_NEW:
            continue
        k = ('level4', i)
        for table in (KEYS, REASONS, FIGS, VERDICT, STATED):
            table.pop(k, None)
        got = from_text(it)
        if got is None:
            fails.append('level4[%d]: no shape reads this item' % i)
        elif got[0] == 'key':
            _, key, unit, slips, stated = got
            KEYS[k], REASONS[k] = (key, unit), [(v, 'its slip') for v in slips]
            if stated:
                STATED[k] = stated
        else:
            _, figs, verdict, _, _ = got
            FIGS[k], VERDICT[k] = figs, verdict
            if it['correct'].startswith('Yes') != (verdict == 'Yes') or any(o.startswith(verdict) for o in it['d']):
                fails.append('level4[%d]: the verdict should be %s, given by the key only' % (i, verdict))
    for lvl in ('alevel', 'level4'):
        if len(bank[lvl]) < 40:
            fails.append('%s: %d items; 40 needed (canon 0, B4)' % (lvl, len(bank[lvl])))


# ------------------------------------------------------------------ the static checks
def check_bank(fails, bank, print_pins=False):
    new_items(fails, bank)
    KEYS, FIGS, REASONS, WORKING = resolve(fails, bank)   # each with the g its item states (SR-37)
    for lvl in ('alevel', 'level4'):
        for i, it in enumerate(bank[lvl]):
            w = where(lvl, i)
            opts = [it['correct']] + list(it['d'])
            if (lvl, i) in KEYS:
                val, unit = KEYS[(lvl, i)]
                q = quantity(it['correct'])
                if q is None:
                    fails.append('%s: the key %r is not a single quantity' % (w, it['correct']))
                elif q[1] != unit or not close(q[0], val, q[2]):
                    fails.append('%s: keyed %s %s; its data gives %s %s' % (w, q[0], q[1], sp.N(val, 6), unit))
            elif (lvl, i) in FIGS:
                if (lvl, i) in VERDICT and not it['correct'].startswith(VERDICT[(lvl, i)]):
                    fails.append('%s: the key %r should say %s' % (w, it['correct'], VERDICT[(lvl, i)]))
                for v, dec in FIGS[(lvl, i)]:
                    want = ('%.' + str(dec) + 'f') % float(sp.N(v, 30))
                    if not re.search(r'(?<![\d.])' + re.escape(want) + r'(?![\d])', it['correct']):
                        fails.append('%s: the key %r should quote %s' % (w, it['correct'], want))
            elif (lvl, i) in REVIEWED:
                if print_pins or REVIEWED[(lvl, i)] != pin(it):
                    fails.append('%s: a reviewed text key, changed since review (pin %s, now %s): re-review it' % (
                        w, REVIEWED[(lvl, i)], pin(it)))
            else:
                fails.append('%s: no computed key and not reviewed: %r' % (w, it['correct']))
            # options distinct in value; no distractor equal to the key (SR-4, SR-16)
            qs = [quantity(o) for o in opts]
            sis = [si(x) if x else None for x in qs]
            if len(set(opts)) != len(opts):
                fails.append('%s: two options are the same' % w)
            for j in range(len(opts)):
                for k in range(j + 1, len(opts)):
                    a, b = sis[j], sis[k]
                    # the same value in SI with the same words; or a figure that an option written as an expression
                    # rounds to (43.3 N beside 25 root 3 N)
                    same = a and b and a[1] == b[1] and (a[0] == b[0] or (
                        qs[j][2] == 6 and qs[k][2] < 6 and close(b[0], a[0], qs[k][2])) or (
                        qs[k][2] == 6 and qs[j][2] < 6 and close(a[0], b[0], qs[j][2])))
                    if same:
                        fails.append('%s: %r and %r are equal in value (SR-4, SR-16)' % (w, opts[j], opts[k]))
            if (lvl, i) in KEYS and qs[0]:
                # a distractor equals the key if it is the key's exact value (in SI), or the key rounded to the
                # distractor's own precision when that is at least as fine as the key's ('6 m' beside 5.5 m is not)
                val, unit = KEYS[(lvl, i)]
                kv, ku = si((val, unit, 0))
                for o, x in zip(it['d'], qs[1:]):
                    if not x or si(x)[1] != ku:
                        continue
                    xv = si(x)[0]
                    if xv == kv or (x[1] == qs[0][1] and x[2] >= qs[0][2] and close(x[0], val, x[2])):
                        fails.append('%s: the distractor %r equals the key %s %s (SR-16)' % (w, o, sp.N(val, 6), unit))
            if (lvl, i) in REASONS:
                got = sorted((quantity(o) for o in it['d']), key=lambda x: x[0] if x else 0)
                for (v, why) in REASONS[(lvl, i)]:
                    if not any(x and close(x[0], v, x[2]) for x in got):
                        fails.append('%s: no distractor is %s (%s)' % (w, sp.N(v, 6), why))
            # every numeric claim written in a key or a working line
            working = it.get('w') or []
            maths = [m for ln in working for m in re.findall(r'\\\((.+?)\\\)', ln)]
            if not working:
                fails.append('%s: no working (SR-36)' % w)
            else:   # the working states the key's figure, or its words
                figure = re.findall(r'\d+(?:\.\d+)?', re.sub(r'\\text\{[^{}]*\}|\^\{?\d+\}?', '', it['correct']))
                if figure and figure[-1] not in ' '.join(working):
                    fails.append('%s: the working never states %s' % (w, figure[-1]))
            for s in [it['correct'], it.get('q') or ''] + maths:
                for part in re.split(r'\\text\{[^{}]*\}', s):
                    sides = re.split(r'=|\\approx', part)
                    vals = [latex_value(x) for x in sides if x.strip()]
                    nums = [v for v in vals if v is not None]
                    if len(nums) >= 2:
                        last = sides[-1].strip()
                        dec = len(last.split('.')[1]) if re.fullmatch(r'-?\d+\.\d+', last) else 0
                        for v in nums[:-1]:
                            if not close(nums[-1], v, dec) and not close(v, nums[-1], 3):
                                fails.append('%s: %r: %s is not %s' % (w, s, sp.N(v, 6), sp.N(nums[-1], 6)))
            # KaTeX-drawn strings keep no prose outside \text{} (B7)
            for s in opts + ([it['q']] if it.get('q') else []):
                if '\\' in s or '^' in s or '{' in s:
                    bare = re.sub(r'\\text\{[^{}]*\}', ' ', s)
                    bare = re.sub(r'\\[A-Za-z]+', ' ', bare)
                    if re.search(r'[A-Za-z]{2,}\s+[A-Za-z]{2,}', bare):
                        fails.append('%s: %r is drawn by KaTeX with prose outside \\text{} (its spaces are lost; '
                                     'force-resolver-t5-014)' % (w, s))
    for (lvl, i), (plvl, p) in CHAIN.items():
        prev = quantity(bank[plvl][p]['correct'])
        quoted = [R(x) for x in re.findall(r'= (\d+(?:\.\d+)?)', bank[lvl][i]['ctx'])]
        if prev is None or prev[0] not in quoted:
            fails.append('%s: follows %s but does not quote its key %s' % (
                where(lvl, i), where(plvl, p), prev[0] if prev else bank[plvl][p]['correct']))
        # startGame shuffles the bank: the chained item restates its predecessor's masses (SR-17)
        for mass in re.findall(r'\d+(?:\.\d+)? kg', bank[plvl][p]['ctx']):
            if not re.search(r'(?<![\d.])' + re.escape(mass), bank[lvl][i]['ctx']):
                fails.append('%s: follows %s but does not restate its %s; the bank is shuffled, so the item must '
                             'stand alone (SR-17, force-resolver-s1-001)' % (where(lvl, i), where(plvl, p), mass))
    for lvl in ('alevel', 'level4'):
        for i, it in enumerate(bank[lvl]):
            w = where(lvl, i)
            words = (it.get('ctx') or '') + ' ' + (it.get('ask') or '')
            # an item's words never lean on another item: the bank is shuffled (SR-17)
            if re.search(r'^\s*Same\b|\b(same system|previous (question|item)|as above)\b', it.get('ctx') or '', re.I):
                fails.append('%s: the context %r refers to another item, but startGame shuffles the bank (SR-17, '
                             'force-resolver-s1-001)' % (w, it['ctx']))
            for phrase in STATED.get((lvl, i), []):
                if phrase not in it.get('ctx', ''):
                    fails.append('%s: the context %r does not state %r, which its key relies on (SR-17)' % (
                        w, it['ctx'], phrase))
            # a rounded key states its precision, and the shown figure has it (SR-1, SR-17)
            if (lvl, i) in KEYS:
                val = KEYS[(lvl, i)][0]
                q = quantity(it['correct'])
                tail = re.split(r'\\approx|=', it['correct'])[-1]
                lit = re.search(r'-?\d+(?:\.\d+)?', tail)
                if q and lit and abs(sp.N(val - q[0], 40)) > R(1, 10 ** 30):
                    num = lit.group(0)
                    dp = len(num.split('.')[1]) if '.' in num else 0
                    st = re.findall(r'to (\d+) (s\.f\.|d\.p\.)', words)
                    if not st:
                        fails.append('%s: the key %r is rounded but no precision is stated (SR-1, SR-17, '
                                     'force-resolver-s1-008)' % (w, it['correct']))
                    elif not any((k == 'd.p.' and int(n) == dp) or (k == 's.f.' and int(n) == sig_figs(num))
                                 for n, k in st):
                        fails.append('%s: the stated precision %s does not match the key %s (SR-1)' % (
                            w, ', '.join('to %s %s' % x for x in st), num))
            # a working line with letters holds with the item's own data (force-resolver-s1-009)
            qline = it.get('q') or ''
            if re.search(r'[A-Za-z]', re.sub(r'\\(sin|cos|tan|times|sqrt|dfrac|frac|left|right|arctan)', '', qline)):
                bind = WORKING.get((lvl, i))
                sides = []
                if bind is None:
                    fails.append('%s: the working line %r has no WORKING entry: it is not checked' % (w, qline))
                else:
                    try:
                        sides = [working_value(x, bind) for x in qline.split('=')]
                    except (KeyError, sp.SympifyError, TypeError, SyntaxError) as e:
                        fails.append('%s: the working line %r cannot be evaluated (%s)' % (w, qline, e))
                if len(sides) == 1:
                    sides.append(sp.sympify(bind.get('=', sp.nan)))
                for v in sides[1:]:
                    if not abs(sp.N(v - sides[0], 30)) < R(1, 10 ** 9):
                        fails.append('%s: the working line %r does not hold with its data: %s is not %s' % (
                            w, qline, sp.N(sides[0], 6), sp.N(v, 6)))
            # SR-31: no wrong option gives the key's verdict
            if (lvl, i) in VERDICT:
                for o in it['d']:
                    if o.strip().lower().startswith(VERDICT[(lvl, i)].lower()):
                        fails.append('%s: the wrong option %r gives the key\'s verdict %r (SR-31)' % (
                            w, o, VERDICT[(lvl, i)]))


# ------------------------------------------------------------------ Chromium
WORK_JS = r"""() => {
  window.setTimeout = () => 0; window.setInterval = () => 0; MaffsLock.FRESH_MS = 0;
  const out = [];
  for (const lv of Object.keys(QUESTIONS)) QUESTIONS[lv].forEach((q, i) => {
    for (const pick of [q.correct, q.d[0]]) {
      questions = [q]; qIdx = 0; totalQ = 1; level = lv; score = 0; correctCount = 0; streak = 0;
      const pr = document.getElementById('progress'); pr.innerHTML = '<div class="pip current"></div>';
      showQ();
      [...document.querySelectorAll('#options .opt-btn')].find(x => x.dataset.val === pick).click();
      const w = document.querySelector('#fb .worked'), how = pick === q.correct ? 'right' : 'wrong';
      if (!w || w.querySelectorAll('.wl').length !== (q.w || []).length || !(q.w || []).length) out.push([lv, i, how, 'no working shown']);
      else if (w.querySelector('.katex-error') || w.textContent.includes('\\(')) out.push([lv, i, how, 'a line does not render']);
      if (!document.querySelector('#fb .maffs-next')) out.push([lv, i, how, 'no Next']);
      MaffsLock.clearTimers();
    }
  });
  return out;
}"""


SWEEP_JS = r"""(lvl) => {
  const out = {rows: [], shown: [], wide: []};
  const vis = el => { const c = el.cloneNode(true); c.querySelectorAll('.katex-mathml').forEach(x => x.remove()); return c.textContent; };
  const realTimeout = window.setTimeout; window.setTimeout = () => 0;
  try {
    level = lvl; startGame();
    QUESTIONS[lvl].forEach((it, i) => {
      [it.correct, ...it.d].forEach(v => {
        questions = [it]; qIdx = 0; showQ();
        const card = document.getElementById('game');
        const raw = vis(card);
        if (/[\\^_{}]/.test(raw)) out.shown.push([i, raw.replace(/\s+/g, ' ')]);
        if (document.documentElement.scrollWidth > innerWidth) out.wide.push([i, document.documentElement.scrollWidth]);
        const btn = [...document.querySelectorAll('#options .opt-btn')].find(b => b.dataset.val === v);
        if (!btn) { out.rows.push([i, v, 'not shown']); return; }
        btn.click();
        const fb = document.getElementById('fb');      // absent on a page from before this fix
        out.rows.push([i, v, btn.classList.contains('correct') ? 'right' : btn.classList.contains('wrong') ? 'wrong' : 'unmarked',
          fb && fb.classList.contains('show') ? vis(fb) : '', !!(fb && fb.querySelector('.maffs-next-wrap')),
          document.querySelectorAll('#options .opt-btn').length]);
        if (document.documentElement.scrollWidth > innerWidth) out.wide.push([i, document.documentElement.scrollWidth]);
      });
    });
  } finally { window.setTimeout = realTimeout; }
  return out;
}"""

KATEX_DIR = None


def play(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    bank = None
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for vw, vh in ((390, 844), (320, 568)):
                ctx = browser.new_context(viewport={'width': vw, 'height': vh}, has_touch=True, is_mobile=True)
                page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
                bc.offline(ctx, base)
                if KATEX_DIR:
                    ctx.route(lambda url: '/katex@0.16.9/dist/' in url, lambda route: route.fulfill(
                        path=os.path.join(KATEX_DIR, route.request.url.split('/dist/', 1)[1].split('?')[0])))
                ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                    status=200, content_type='text/html; charset=utf-8', body=html))
                ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
                ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)   # MaffsLock's 300 ms window: the sweep answers at once
                page = ctx.new_page()
                errors = []
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
                page.wait_for_function('typeof QUESTIONS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
                bank = page.evaluate('QUESTIONS')
                for lvl in ('alevel', 'level4'):
                    res = page.evaluate(SWEEP_JS, lvl)
                    for row in res['rows']:
                        i, v = row[0], row[1]
                        it = bank[lvl][i]
                        w = '%s at %dpx' % (where(lvl, i), vw)
                        if row[2] == 'not shown':
                            fails.append('%s: the option %r is not on screen' % (w, v))
                            continue
                        mark, fb, nxt, n = row[2:]
                        want = 'right' if v == it['correct'] else 'wrong'
                        if mark != want:
                            fails.append('%s: %r is marked %s' % (w, v, mark))
                        if want == 'wrong' and (not fb or 'Answer' not in fb or not nxt):
                            fails.append('%s: a wrong answer does not show the answer and wait for Next (canon 7.6)' % w)
                        if n != 4:
                            fails.append('%s: %d options on screen' % (w, n))
                    for i in sorted({i for i, _ in res['shown']}):
                        raw = next(r for j, r in res['shown'] if j == i)
                        m = re.search(r'.{0,30}[\\^_{}].{0,30}', raw)
                        fails.append('%s at %dpx: raw TeX on screen: %r (force-resolver-t5-014)' % (
                            where(lvl, i), vw, m.group(0) if m else raw[:60]))
                    seen = set()
                    for i, sw in res['wide']:
                        if i not in seen:
                            seen.add(i)
                            fails.append('%s at %dpx: the page scrolls sideways (%dpx; force-resolver-t5-014)' % (
                                where(lvl, i), vw, sw))
                if vw == 390:
                    for lv, i, how, what in page.evaluate(WORK_JS):
                        fails.append('%s: answered %s: %s' % (where(lv, i), how, what))
                if errors:
                    fails.append('page errors: %s' % '; '.join(errors[:3]))
                ctx.close()
            browser.close()
    finally:
        proc.terminate()
        proc.wait()
    return bank


PLANTS = [
    ('alevel[1]', 'SR-36: a wrong figure in the working', "\\\\(10\\\\sin(30°) = 5\\\\)", "\\\\(10\\\\sin(30°) = 6\\\\)"),
    ('alevel[0]', 'SR-36: the working not shown', "d.innerHTML=MaffsText.html(l);w.appendChild(d)", ""),
    ('level4[8]', 't5-002: the rope item keyed 1.79',
     "correct:'1.40 \\\\text{ m/s}^2'", "correct:'1.79 \\\\text{ m/s}^2'"),
    ('alevel[23]', "t5-005: '49 cos 30 N' beside 24.5 root 3",
     "d:['24.5 \\\\text{ N}','49 \\\\text{ N}','4.33 \\\\text{ N}']", "d:['24.5 \\\\text{ N}','49 \\\\text{ N}','49\\\\cos(30°) \\\\text{ N}']"),
    ('level4[11]', 's1-001: the old "Same system" ctx',
     "{ctx:'A 1500 kg car tows a 500 kg trailer. a = 2.5 m/s². Trailer", "{ctx:'Same system. a = 2.5 m/s². Trailer"),
    ('level4[17]', 's1-002: the beam without "light"', 'of a light 4 m beam', 'of a 4 m beam'),
    ('alevel[39]', 's1-005: the table without "smooth"',
     "{ctx:'A (4 kg) on a smooth table, B (6 kg)", "{ctx:'A (4 kg) on table, B (6 kg)"),
    ('alevel[8]', 's1-008: the 36.9 ask, no precision',
     "ask:'Find the angle to the horizontal (to 1 d.p.)'", "ask:'Find the angle to the horizontal'"),
    ('alevel[32]', 'SR-31: a "Yes" distractor', "d:['No','Cannot tell','Only if pushed']",
     "d:['Yes: friction is less than weight','Cannot tell','Only if pushed']"),
    ('alevel[36]', 's1-009: a wrong working line', "q:'T = m_B(g + a)'", "q:'T = m_B(g - a)'"),
    # SR-37 (GRAVITY-RULE): a key worked with the other level's g (800 x (9.81 + 2)); an item stating the other
    # level's g; g = 10 put back
    ('alevel[18]', 'SR-37: A-Level key worked with 9.81', "correct:'9440 \\\\text{ N}'", "correct:'9448 \\\\text{ N}'"),
    ('level4[17]', 'SR-37: a Level 4 item states 9.8', 'supported at both ends. g = 9.81.', 'supported at both ends. g = 9.8.'),
    ('alevel[50]', 'SR-37: g = 10 put back', 'by a single cable. g = 9.8.', 'by a single cable. g = 10.'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    ap.add_argument('--katex-dir', help='serve KaTeX from this local dist/ folder')
    ap.add_argument('--print-pins', action='store_true', help='print the content pins of the reviewed text items')
    args = ap.parse_args()
    global KATEX_DIR
    KATEX_DIR = args.katex_dir
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    bank = play(fails, html)
    if bank:
        if args.print_pins:
            for (lvl, i) in sorted(REVIEWED):
                print("    ('%s', %d): '%s'," % (lvl, i, pin(bank[lvl][i])))
            return 0
        check_bank(fails, bank)
    print('%s: every key recomputed with SymPy, options distinct in value, every option clicked in Chromium' % SLUG)
    ok = True
    if not args.no_selftest and not args.against:
        for prefix, what, old, new in PLANTS:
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
            hit = [f for f in rep if f.startswith(prefix)]
            ok = ok and pc.is_caught(hit)
            print('  self-test %-34s %s' % (what, ('caught: ' + hit[0][:100]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
