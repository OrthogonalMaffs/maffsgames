#!/usr/bin/env python3
# ci-line: Proportion Blaster (every key recomputed from its stem, options distinct in value, every option marked in Chromium; each item's topic tag, the Proportion and Mix draws, ?topic= and each topic's board) |
"""Proportion Blaster: every key recomputed from the question's own numbers; every option clicked in Chromium.

The game (113 multiple-choice items: gcse 58, alevel 55) covers direct and inverse proportion, sharing in a
ratio, combining ratios, reverse percentages and compound growth. Its bank was keyed by hand with no verifier;
the resit audit of 4 Oct 2026 found alevel[47] (:242, a : b : c from a : b = 1 : 4 and b : c = 2 : 3) keyed
450/11, which is c's unscaled 3 over the scaled 11 parts: c is 900/11 and no option was correct
(proportion-blaster-r-001). It also found four items whose wrong options were equal in value to each other
(audit F2-F5, B11 ledger): gcse[16] 10 and sqrt(100), gcse[44] 3:4:5 and 6:8:10, gcse[45] 5:4:3 and 10:8:6,
alevel[30] 2:5:7 and 6:15:21; and alevel[47]'s 50 and 150/3.

TARGETS gives each item's answer as a computation on the numbers in its own text; PINNED holds the words each
computation reads, so an edited stem fails until its target is reviewed. Every option is read exactly (numbers,
money, percentages, TeX fractions and roots, the symbols a and b, ratios reduced by their gcd). Then:
  the key equals the target (or one of the targets, for x^2 = c); no wrong option equals any target (SR-16);
  the four options are distinct strings and distinct in value (SR-4); and, in Chromium (390x844), every item
  is shown through showQ() and every option clicked through handle(): the key marked right, the others wrong.
A self-test plants the audit's fault back into a copy of the page (r-001: c keyed 450/11) and one value-equal
pair (F2: sqrt(100) beside 10); each must FAIL naming its item.

Topics (contract PROPORTION-TOPIC, 4 Dec 2026). The start screen offers Proportion or Mix. Every item carries a
topic tag, and topic_of() recomputes it from the item's own context by the contract's rule: 'proportion' when the
context states a proportional or "varies as" relationship (the words proportional or varies, the sign ∝, or the
law written out as y = kx^n: alevel[40] and alevel[41]); 'ratio' when it states a ratio (the word, or p : q);
'other' for the rest (percentages, compound growth and depreciation, y = ax + b, y = ax^2 + b). A context that
fits two of these fails. Each level's proportion set holds at least 40 items (the platform minimum for a set a
teacher can select). In Chromium: ?topic=proportion and ?topic=mix select their topic, any other value or none
gives Mix, and ?topic= combines with ?level=; a Proportion round at each level draws 20 items all tagged
'proportion'; a Mix round draws from the whole level bank (ratio and other items among them); Mix submits to the
level's own board ('gcse', 'alevel') and Proportion to 'gcse-proportion' and 'alevel-proportion', each a key the
page's MaffsLevel declaration allows. The 13 items the contract added (gcse[34..41], alevel[50..54]) have their
TARGETS and pinned words like every other item. Plants: a new item mis-keyed, a ratio item tagged 'proportion',
Proportion drawing ratio items, Proportion submitting to the Mix board.

Levels (contract PB-LEVEL-TICK, 4 Dec 2026). The selected level is shown by more than colour: on every ?level= case
above and after each click on a level button, the selected level's button, and only it, has aria-pressed="true",
the .active class and the tick before its label (read from its ::before); the other has aria-pressed="false" and no
tick. Two plants: the tick rule taken off the level buttons, and aria-pressed not updated when the level changes.

    python scripts/verify-proportion-blaster.py [--no-selftest] [--against FILE] [--katex-dir DIR]
"""
import argparse
import os
import re
import sys
from fractions import Fraction as F
from math import gcd

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'proportion-blaster'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
COUNTS = {'gcse': 58, 'alevel': 55}
MIN_SET = 40                      # the platform minimum for a selectable set
BOARDS = {('gcse', 'mix'): 'gcse', ('alevel', 'mix'): 'alevel',
          ('gcse', 'proportion'): 'gcse-proportion', ('alevel', 'proportion'): 'alevel-proportion'}
A, B = sp.symbols('a b', positive=True)


def group(s, i):
    d = 0
    for j in range(i, len(s)):
        d += (s[j] == '{') - (s[j] == '}')
        if d == 0:
            return s[i + 1:j], j + 1
    raise ValueError('unbalanced braces in %r' % s)


def tex(s):
    """A TeX option as a SymPy expression in a and b; ValueError when it cannot be read."""
    out, i = '', 0
    while i < len(s):
        m = re.match(r'\\[dt]?frac\{', s[i:])
        if m:
            p, j = group(s, i + m.end() - 1)
            q, k = group(s, j)
            out, i = out + '((%s)/(%s))' % (tex(p), tex(q)), k
            continue
        if s.startswith('\\sqrt{', i):
            p, j = group(s, i + 5)
            out, i = out + 'sqrt(%s)' % tex(p), j
            continue
        if s[i] == '\\':
            raise ValueError('unknown TeX in %r' % s)
        if s[i] in 'ab' and out and (out[-1].isdigit() or out[-1] == ')'):
            out += '*'
        out, i = out + s[i], i + 1
    try:
        return sp.nsimplify(sp.sympify(out, locals={'a': A, 'b': B, 'sqrt': sp.sqrt}), rational=True)
    except Exception as e:
        raise ValueError('cannot read %r: %s' % (s, e))


def read(s):
    """('ratio', reduced tuple) | ('num', SymPy value). Money and percentages read as their number."""
    t = s.replace('\u2212', '-').strip()
    if ':' in t:
        parts = [int(p) for p in t.split(':')]
        g = 0
        for p in parts:
            g = gcd(g, p)
        return ('ratio', tuple(p // g for p in parts))
    t = t.replace('\u00a3', '').replace(',', '').replace('\\%', '').replace('%', '')
    if t.startswith('+'):
        t = t[1:]
    if re.fullmatch(r'-?\d+(\.\d+)?', t):
        return ('num', sp.Rational(t))
    return ('num', tex(t))


def R(*p):
    return ('ratio', tuple(p))


def N(v):
    return ('num', sp.nsimplify(v, rational=True))


def money2(v):
    """v to 2 d.p., half up, exactly."""
    return sp.Rational(int(v * 100 + sp.Rational(1, 2)), 100)


# Each item's answer from its own numbers: (words its stem must carry, [targets]).
G = [
    ('x = 3, y = 12.', [N(F(12, 3))]),
    ('x = 5, y = 20.', [N(F(20, 5) * 8)]),
    ('x = 4, y = 10.', [N(25 / F(10, 4))]),
    ('x = 2, y = 14.', [N(F(14, 2))]),
    ('x = 6, y = 18.', [N(F(18, 6) * 10)]),
    ('3 kg costs \u00a312.', [N(F(12, 3) * 7)]),
    ('x = 8, y = 24.', [N(F(24, 8) * 5)]),
    ('In 4 seconds, d = 20 m.', [N(F(20, 4) * 7)]),
    ('x = 10, y = 4.', [N(F(4, 10))]),
    ('x = 10, y = 4.', [N(6 / F(4, 10))]),
    ('Q = 5, P = 35.', [N(F(35, 5) * 12)]),
    ('x = 3, y = 15.', [N(F(15, 3) * F(1, 2))]),
    ('x = 2, y = 12.', [N(F(12, 4))]),
    ('x = 3, y = 45.', [N(F(45, 9))]),
    ('x = 2, y = 20.', [N(F(20, 4) * 25)]),
    ('x = 4, y = 48.', [N(F(48, 16) * 36)]),
    ('x = 3, y = 36.', [N(5), N(-5)]),                     # x^2 = 100/4 = 25
    ('v = 3, E = 27.', [N(F(27, 9) * 25)]),
    ('x = 5, y = 50.', [N(F(50, 25))]),
    ('x = 1, y = 7.', [N(7 * 16)]),
    ('r = 3, A = 18.', [N(F(18, 9) * 100)]),
    ('x = 2, y = 8.', [N(5), N(-5)]),                      # x^2 = 50/2 = 25
    ('x = 2, y = 10.', [N(2 * 10)]),
    ('x = 4, y = 5.', [N(F(4 * 5, 10))]),
    ('x = 3, y = 6.', [N(3 * 6)]),
    ('x = 3, y = 6.', [N(F(18, 9))]),
    ('x = 5, y = 8.', [N(F(40, 4))]),
    ('t = 2, s = 30.', [N(F(60, 6))]),
    ('x = 6, y = 4.', [N(F(24, 8))]),
    ('x = 10, y = 3.', [N(F(30, 6))]),
    ('V = 4, P = 25.', [N(F(100, 10))]),
    ('x = 2, y = 5.', [N(5 * 4)]),
    ('x = 2, y = 5.', [N(F(20, 16))]),
    ('x = 1, y = 12.', [N(F(12, 9))]),
    # gcse[34..41]: added by PROPORTION-TOPIC (4 Dec 2026)
    ('x = 7, y = 21.', [N(F(21, 7) * 12)]),
    ('20 litres cost \u00a330.', [N(F(30, 20) * 45)]),
    ('x = 4, y = 6.', [N(F(6, 4))]),
    ('x = 3, y = 18.', [N(F(18, 9) * 36)]),
    ('x = 4, y = 32.', [N(sp.sqrt(98 / sp.Rational(32, 16))), N(-sp.sqrt(98 / sp.Rational(32, 16)))]),   # x^2 = 98/2
    ('x = 4, y = 9.', [N(F(4 * 9, 6))]),
    ('6 workers 10 days', [N(F(6 * 10, 4))]),
    ('x = 3, y = 4.', [N(F(4 * 9, 36))]),
    ('Share \u00a360 in the ratio 2 : 3.', [N(60 * F(3, 5))]),
    ('Share \u00a3150 in the ratio 3 : 2.', [N(150 * F(2, 5))]),
    ('Share 48 sweets in the ratio 5 : 3.', [N(48 * F(5, 8))]),
    ('3 : 5. There are 120 students.', [N(120 * F(5, 8))]),
    ('ratio 4 : 7. B gets \u00a335.', [N(35 * F(4, 7))]),
    ('x : y = 2 : 5. x + y = 42.', [N(42 * F(2, 7))]),
    ('Share \u00a3200 in the ratio 1 : 3 : 4.', [N(200 * F(4, 8))]),
    ('Share \u00a3200 in the ratio 1 : 3 : 4.', [N(200 * F(1, 8))]),
    ('1 : 2 : 3. You need 180 kg total.', [N(180 * F(2, 6))]),
    ('5 : 2. You have 350 g of flour.', [N(350 * F(2, 5))]),
    ('a : b = 3 : 4. The ratio b : c = 2 : 5.', [R(3, 4, 10)]),   # b = 4 = 2 x 2, so c = 5 x 2
    ('x : y = 5 : 8. y : z = 4 : 3.', [R(5, 8, 6)]),               # y = 8 = 4 x 2, so z = 3 x 2
    ('20% increase, the new price is \u00a360.', [N(60 / F(120, 100))]),
    ('15% decrease, the value is \u00a3170.', [N(170 / F(85, 100))]),
    ('10% each year. It cost \u00a320,000.', [N(20000 * F(9, 10) ** 2)]),
    ('5% per year from 8000.', [N(8000 * F(105, 100) ** 3)]),
]
L = [
    ('x = 2, y = 24.', [N(F(24, 8))]),
    ('x = 2, y = 24.', [N(F(24, 8) * 27)]),
    ('x = 9, y = 6.', [N(F(6, 3))]),
    ('x = 9, y = 6.', [N(F(6, 3) * 5)]),
    ('x = 4, y = 10.', [N((F(25) / F(10, 2)) ** 2)]),
    ('l = 4, T = 6.', [N(F(6, 2) * 4)]),
    ('x = 4, y = 16.', [N(F(16, 8))]),                    # 4^(3/2) = 8
    ('d = 2, F = 10.', [N(F(10 * 4, 25))]),
    ('x = 2, y = 5.', [N(5 * 8)]),
    ('x = 2, y = 5.', [N(F(40, 64))]),
    ('r = 3, V = 108.', [N(F(108, 27) * 125)]),
    ('x = a, y = b.', [N(9 * B)]),
    ('x = a, y = b.', [N(B / 2)]),
    ('Q = 16, P = 20.', [N((F(30) / F(20, 4)) ** 2)]),
    ('When x doubles, y multiplies by 8.', [N(3)]),
    ('x = 2, y = 18.', [N(F(18, 9))]),
    ('x = 2, y = 18.', [N(2 * 25)]),
    ('x = 3, y = 5.', [N(5 * 2)]),
    ('x = 3, y = 5.', [N(F(10, 5))]),
    ('A = 0.5, R = 4.', [N(F(2) / F(1, 4))]),
    ('x = 3, z = 2, y = 9.', [N(F(9 * 2, 9))]),
    ('k = 2.', [N(F(2 * 16, 8))]),
    ('F = 10 when m = 5, r = 2.', [N(F(10 * 4, 5))]),
    ('(2, 12) and (4, 48)', [N(2)]),                      # 48/12 = 4 = 2^n
    ('(1, 5) and (2, 40)', [N(3)]),                       # 40/5 = 8 = 2^n
    ('When x = 1, y = 5. When x = 3, y = 11.', [N(F(11 - 5, 3 - 1))]),
    ('When x = 1, y = 5. When x = 3, y = 11.', [N(5 - 3)]),
    ('When x = 0, y = 3. When x = 2, y = 11.', [N(F(11 - 3, 4))]),
    ('When x triples, y is multiplied by 9.', [N(2)]),
    ('When x is halved, y is multiplied by 4.', [N(-2)]),
    ('a : b = 2 : 5 and b : c = 3 : 7.', [R(6, 15, 35)]),        # b = 15: a = 2 x 3, c = 7 x 5
    ('x : y = 4 : 3 and x + y = 35.', [N(35 * F(4, 7))]),
    ('After a 25% increase, a value becomes 200.', [N(200 / F(125, 100))]),
    ('decreases by 20% then increases by 20%.', [N((F(8, 10) * F(12, 10) - 1) * 100)]),
    ('\u00a35000 is invested at 3% compound', [N(money2(sp.Rational(5000) * sp.Rational(103, 100) ** 4))]),
    ('If x increases by 50%', [N(50)]),
    ('y \u221d x\u00b2. If x increases by 50%', [N((F(3, 2) ** 2 - 1) * 100)]),
    ('y \u221d 1/x. If x doubles', [N(F(1, 2))]),
    ('y \u221d 1/x\u00b2. If x triples', [N(F(1, 9))]),
    ('y \u221d \u221ax. If x quadruples', [N(2)]),
    ('doubling x quadruples y.', [N(2)]),
    ('tripling x multiplies y by 27.', [N(3)]),
    ('\u00a38000 depreciates 15% per year.', [N(8000 * F(85, 100) ** 3)]),
    ('doubles every 20 minutes. Start: 500.', [N(500 * 2 ** 3)]),
    ('When x = a, y = b. Find y when x = a/2.', [N(B / 4)]),
    ('When x = a, y = b. Find y when x = a/3.', [N(3 * B)]),
    ('ratio 2 : 3. The difference between shares is \u00a340.', [N(40 * 5)]),
    ('a : b = 1 : 4. b : c = 2 : 3. a + b + c = 150.', [N(150 * F(6, 11))]),   # 1:4 and 4:6, so 1 : 4 : 6
    ('x is proportional to z\u00b3.', [N(2 ** 6)]),
    ('When Q = 2, P = 12. When Q = 4, P = 48.', [N(2)]),
    # alevel[50..54]: added by PROPORTION-TOPIC (4 Dec 2026)
    ('x = 3, y = 54.', [N(F(54, 27) * 64)]),
    ('x = 4, y = 6.', [N(6 * sp.sqrt(4) / sp.sqrt(36))]),
    ('At 2 m, I = 45.', [N(F(45 * 4, 9))]),
    ('y \u221d x\u00b2. If x decreases by 20%', [N((F(8, 10) ** 2 - 1) * 100)]),
    ('q = 6, r = 9, p = 4.', [N(F(4 * 3, 6) * F(10, 5))]),              # k = p sqrt(r) / q = 2; p = 2 x 10 / 5
]
TARGETS = {'gcse': G, 'alevel': L}
# The words in the ask each target reads (the stem's numbers are pinned above). gcse[16], gcse[21] and gcse[38] find x from x²:
# the ask states x > 0, the root the key takes (SR-17; proportion-blaster-s1-001).
ASKS = {('gcse', 0): 'Find k', ('gcse', 1): 'x = 8', ('gcse', 2): 'y = 25', ('gcse', 5): '7 kg', ('gcse', 6): 'x = 5',
        ('gcse', 7): 't = 7', ('gcse', 9): 'y = 6', ('gcse', 10): 'Q = 12', ('gcse', 11): 'x = 0.5',
        ('gcse', 14): 'x = 5', ('gcse', 15): 'x = 6', ('gcse', 16): 'y = 100 (x > 0)', ('gcse', 17): 'v = 5',
        ('gcse', 19): 'x = 4', ('gcse', 20): 'r = 10', ('gcse', 21): 'y = 50 (x > 0)', ('gcse', 23): 'x = 10',
        ('gcse', 25): 'x = 9', ('gcse', 26): 'y = 4', ('gcse', 27): 't = 6', ('gcse', 28): 'x = 8',
        ('gcse', 29): 'y = 6', ('gcse', 30): 'V = 10', ('gcse', 32): 'x = 4', ('gcse', 33): 'x = 3',
        ('gcse', 34): 'x = 12', ('gcse', 35): '45 litres', ('gcse', 36): 'Find k', ('gcse', 37): 'x = 6',
        ('gcse', 38): 'y = 98 (x > 0)', ('gcse', 39): 'x = 6', ('gcse', 40): '4 workers', ('gcse', 41): 'x = 6',
        ('gcse', 42): 'larger', ('gcse', 43): 'smaller', ('gcse', 44): 'larger', ('gcse', 45): 'girls',
        ('gcse', 46): 'A get', ('gcse', 47): 'Find x', ('gcse', 48): 'largest', ('gcse', 49): 'smallest',
        ('gcse', 50): 'sand', ('gcse', 51): 'sugar', ('gcse', 56): '2 years', ('gcse', 57): '3 years',
        ('alevel', 1): 'x = 3', ('alevel', 3): 'x = 25', ('alevel', 4): 'y = 25', ('alevel', 5): 'l = 16',
        ('alevel', 7): 'd = 5', ('alevel', 9): 'x = 4', ('alevel', 10): 'r = 5', ('alevel', 11): 'x = 3a',
        ('alevel', 12): 'x = 2a', ('alevel', 13): 'P = 30', ('alevel', 16): 'x = 4', ('alevel', 18): 'x = 6',
        ('alevel', 19): 'A = 0.25', ('alevel', 21): 'x = 4, z = 8', ('alevel', 25): 'Find a',
        ('alevel', 26): 'Find b', ('alevel', 27): 'Find a', ('alevel', 31): 'Find x', ('alevel', 34): '4 years (2 d.p.)',
        ('alevel', 42): '3 years', ('alevel', 43): '1 hour', ('alevel', 47): 'Find c',
        ('alevel', 50): 'x = 4', ('alevel', 51): 'x = 36', ('alevel', 52): '3 m', ('alevel', 54): 'q = 10, r = 25'}
AUDIT = {('alevel', 47): 'proportion-blaster-r-001', ('gcse', 16): 'audit F2, B11', ('gcse', 52): 'audit F3, B11',
         ('gcse', 53): 'audit F4, B11', ('alevel', 30): 'audit F5, B11'}


def eq(p, q):
    if p[0] != q[0]:
        return False
    if p[0] == 'ratio':
        return p[1] == q[1]
    return sp.simplify(p[1] - q[1]) == 0


PROPORTION = re.compile(r'proportional|varies|\u221d|y = \\\(kx\^n\\\)')
RATIO = re.compile(r'\bratio\b|\d : \d')


def topic_of(ctx):
    """The contract's rule, read from the item's own context: its topic, or None when it fits two."""
    p, r = bool(PROPORTION.search(ctx)), bool(RATIO.search(ctx))
    if p and r:
        return None
    return 'proportion' if p else 'ratio' if r else 'other'


def topic_counts(bank):
    return {lv: {t: sum(1 for q in bank[lv] if q.get('topic') == t) for t in ('proportion', 'ratio', 'other')}
            for lv in COUNTS}


def check_bank(fails, bank):
    counts = {lv: len(bank.get(lv, [])) for lv in COUNTS}
    if counts != COUNTS:
        fails.append('bank: %s items by level, expected %s (a change needs TARGETS reviewed)' % (counts, COUNTS))
        return
    for lv in COUNTS:
        n = topic_counts(bank)[lv]['proportion']
        if n < MIN_SET:
            fails.append('%s: the Proportion set holds %d items, under the minimum of %d' % (lv, n, MIN_SET))
        for i, q in enumerate(bank[lv]):
            want = topic_of(q['ctx'])
            if want is None:
                fails.append('%s[%d] (%s): the context fits two topics; the rule cannot tag it' % (lv, i, q['ctx']))
            elif q.get('topic') != want:
                fails.append('%s[%d] (%s): tagged %r, its context makes it %r' % (lv, i, q['ctx'], q.get('topic'), want))
            w = '%s[%d] (%s | %s)%s' % (lv, i, q['ctx'], q['ask'],
                                       ' (%s)' % AUDIT[(lv, i)] if (lv, i) in AUDIT else '')
            words, targets = TARGETS[lv][i]
            if words not in q['ctx']:
                fails.append('%s: the stem must say "%s" for its target to hold' % (w, words))
            if (lv, i) in ASKS and ASKS[(lv, i)] not in q['ask']:
                fails.append('%s: the ask must say "%s" for its target to hold' % (w, ASKS[(lv, i)]))
            opts = [q['correct']] + q['d']
            if len(opts) != 4 or len(set(opts)) != 4:
                fails.append('%s: the options %s are not four distinct strings' % (w, opts))
            try:
                vals = [read(o) for o in opts]
            except ValueError as e:
                fails.append('%s: %s (extend read())' % (w, e))
                continue
            if not any(eq(vals[0], t) for t in targets):
                fails.append('%s: keyed %s, the answer is %s' % (w, q['correct'], ' or '.join(str(t[1]) for t in targets)))
            for o, v in zip(opts[1:], vals[1:]):
                if any(eq(v, t) for t in targets):
                    fails.append('%s: the wrong option %s is also right (SR-16)' % (w, o))
            for p in range(len(opts)):
                for k in range(p + 1, len(opts)):
                    if eq(vals[p], vals[k]):
                        fails.append('%s: options %s and %s are equal in value (SR-4)' % (w, opts[p], opts[k]))


# SR-36 / canon 7.6 (FEEDBACK-TEACHES): every item, right or wrong, shows its working and waits on Next.
WORK_JS = r"""() => {
  window.setTimeout = () => 0; window.setInterval = () => 0; MaffsLock.FRESH_MS = 0;
  const out = [];
  for (const lv of ['gcse', 'alevel']) QUESTIONS[lv].forEach((q, i) => {
    for (const pick of [q.correct, q.d[0]]) {
      questions = [q]; qIdx = 0; totalQ = 1; level = lv; score = 0; correctCount = 0; streak = 0;
      document.getElementById('progress').innerHTML = '<div class="pip current"></div>';
      showQ();
      [...document.querySelectorAll('#options .opt-btn')].find(x => x.dataset.val === pick).click();
      const w = document.getElementById('worked'), how = pick === q.correct ? 'right' : 'wrong';
      if (w.querySelectorAll('.wl').length !== (q.w || []).length || !(q.w || []).length) out.push([lv, i, how, 'no working shown']);
      else if (w.querySelector('.katex-error') || w.textContent.includes('\\(')) out.push([lv, i, how, 'a line does not render']);
      if (!document.querySelector('#nextMount .maffs-next')) out.push([lv, i, how, 'no Next']);
      MaffsLock.clearTimers();
    }
  });
  return out;
}"""


def number(side):
    """One side of a working equation as an exact number, or None where it holds a letter."""
    t = side.strip().rstrip('.').replace(r'\left', '').replace(r'\right', '').replace(r'\times', '*').replace(r'\div', '/')
    while r'\dfrac{' in t:
        i = t.index(r'\dfrac{')
        top, j = group(t, i + 6)
        bot, k = group(t, j)
        t = t[:i] + '((%s)/(%s))' % (top, bot) + t[k:]
    while r'\sqrt{' in t:
        i = t.index(r'\sqrt{')
        inner, j = group(t, i + 5)
        t = t[:i] + 'sqrt(%s)' % inner + t[j:]
    t = t.replace('^', '**').replace('{', '(').replace('}', ')')
    t = re.sub(r'\d+\.\d+', lambda m: 'Rational("%s")' % m.group(0), t)
    if re.search(r'[A-Za-z\\]', t.replace('sqrt', '').replace('Rational', '')):
        return None
    try:
        return sp.sympify(t)
    except Exception:  # noqa: BLE001
        return None


def check_working(fails, bank):
    """Every numeric '=' and '≈' in a working is recomputed, and each working states its key."""
    checked = 0
    for lv in COUNTS:
        for i, q in enumerate(bank[lv]):
            lines, w = q.get('w') or [], 'working %s[%d]' % (lv, i)
            if not lines:
                fails.append(w + ': no working')
                continue
            for ln in lines:
                for m in re.findall(r'\\\((.+?)\\\)', ln):
                    parts = re.split(r'(=|\\approx)', m)
                    vals = [number(p) for p in parts[0::2]]
                    for k, op in enumerate(parts[1::2]):
                        a, b = vals[k], vals[k + 1]
                        if a is None or b is None:
                            continue
                        checked += 1
                        ok = sp.simplify(a - b) == 0 if op == '=' else abs(float(a - b)) <= 0.005
                        if not ok:
                            fails.append('%s: not true: %s' % (w, m))
            figure = re.findall(r'\d+(?:\.\d+)?', re.sub(r'\^\{?\d+\}?|\{,\}|,(?=\d{3})', '', q['correct'].replace('\\u00a3', '')))
            if figure and figure[-1] not in ' '.join(lines):
                fails.append('%s: the working never states %s' % (w, figure[-1]))
    if checked < 120:
        fails.append('working: only %d equations could be recomputed' % checked)


SWEEP_JS = r"""() => {
  window.setTimeout = () => 0; window.setInterval = () => 0;
  const out = [];
  for (const lv of ['gcse', 'alevel']) QUESTIONS[lv].forEach((q, i) => {
    for (const pick of [q.correct, ...q.d]) {
      questions = [q]; qIdx = 0; totalQ = 1; level = lv; score = 0; correctCount = 0; streak = 0;
      document.getElementById('progress').innerHTML = '<div class="pip current"></div>';
      showQ();
      if (pick === q.correct) {   // the context line is rendered, never raw TeX (SWEEP-1, proportion-blaster-s1-002)
        const cEl = document.getElementById('context').cloneNode(true);
        cEl.querySelectorAll('.katex-mathml').forEach(m => m.remove());   // KaTeX's hidden MathML carries the TeX source
        if (/[\\_^{}]/.test(cEl.textContent)) out.push([lv, i, pick, 'the context shows raw TeX: ' + cEl.textContent]);
      }
      const shown = [...document.querySelectorAll('#options .opt-btn')];
      if (shown.length !== 4) out.push([lv, i, pick, shown.length + ' options on screen']);
      const btn = shown.find(x => x.dataset.val === pick);
      if (!btn) { out.push([lv, i, pick, 'not on screen']); continue; }
      btn.click();
      const right = btn.classList.contains('correct');
      if (right !== (pick === q.correct)) out.push([lv, i, pick, right ? 'marked right' : 'marked wrong']);
    }
  });
  return out;
}"""
# One round at a level and topic, chosen with the start screen's own buttons. shuffle() is replaced for the round (the
# bank in order, or reversed) so the draw is the same every run: reversed, a level's last 20 items include its ratio and
# other items, so a Mix round shows them and a Proportion round must not. The round is then ended (the last question
# advanced) and the board key read from the submitScore call; nothing is read from mfg (canon 7.9).
# Each level button as the start screen shows it: aria-pressed, the .active class and the ::before text (the tick).
LEVEL_BUTTONS_JS = r"""const LEVEL_BUTTONS = () => [...document.querySelectorAll('#menu .level-btn')].map(b =>
    [b.dataset.level, b.getAttribute('aria-pressed'), b.classList.contains('active'), getComputedStyle(b, '::before').content]);
"""
TICK = '"\u2713\u00a0"'
ROUND_JS = r"""([lv, tp, rev]) => {
  %LB%
  const out = {};
  document.querySelector('.level-btn[data-level="' + lv + '"]').click();
  out.levels = LEVEL_BUTTONS();
  document.querySelector('.topic-btn[data-topic="' + tp + '"]').click();
  out.pressed = [...document.querySelectorAll('.topic-btn')].filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.topic);
  out.active = [...document.querySelectorAll('.topic-btn.active')].map(b => b.dataset.topic);
  const keepShuffle = shuffle, keepSubmit = MaffsLeaderboard.submitScore, boards = [];
  shuffle = rev ? (a => a.reverse()) : (a => a);
  MaffsLeaderboard.submitScore = (slug, key) => { boards.push([slug, key, MaffsLevel.allows(slug, key)]); return Promise.resolve(); };
  try {
    startGame();
    out.drawn = questions.map(q => [QUESTIONS[lv].indexOf(q), q.topic]);
    out.totalQ = totalQ;
    qIdx = totalQ - 1; adv();
    out.results = document.getElementById('results').classList.contains('active');
  } finally { shuffle = keepShuffle; MaffsLeaderboard.submitScore = keepSubmit; }
  out.boards = boards;
  showMenu();
  return out;
}"""
STATE_JS = r"""() => { %LB%
  return {
  topic, level, levels: LEVEL_BUTTONS(),
  buttons: [...document.querySelectorAll('#menu .topic-btn')].map(b => [b.tagName, b.dataset.topic, b.textContent.trim(),
    b.getAttribute('aria-pressed'), b.classList.contains('active'), b.disabled, b.tabIndex]),
}; }""".replace('%LB%', LEVEL_BUTTONS_JS)
ROUND_JS = ROUND_JS.replace('%LB%', LEVEL_BUTTONS_JS)


def check_level_buttons(fails, w, buttons, level):
    """The selected level, and only it, is pressed, active and ticked (PB-LEVEL-TICK): never by colour alone."""
    if [b[0] for b in buttons] != list(COUNTS):
        fails.append('%s: the start screen shows level buttons %s, expected %s' % (w, [b[0] for b in buttons], list(COUNTS)))
    for key, pressed, active, before in buttons:
        on = key == level
        if pressed != ('true' if on else 'false') or active != on:
            fails.append('%s: the %s button shows aria-pressed=%s active=%s while the level is %r' % (w, key, pressed, active, level))
        if (before == TICK) != on or (not on and before != 'none'):
            fails.append('%s: the %s button shows %s before its label while the level is %r (the tick marks the selected level only)'
                         % (w, key, before, level))
# (query string, the topic it must select, the level it must select)
URLS = [('', 'mix', 'gcse'), ('topic=proportion', 'proportion', 'gcse'), ('topic=mix', 'mix', 'gcse'),
        ('topic=ratio', 'mix', 'gcse'), ('topic=Proportion%20', 'mix', 'gcse'),
        ('topic=proportion&level=alevel', 'proportion', 'alevel'), ('level=alevel&topic=mix', 'mix', 'alevel')]


def check_topics(fails, page, base, bank):
    def load(query):
        page.goto(base + '/games/%s/?%scb=verify' % (SLUG, query + '&' if query else ''), wait_until='load', timeout=20000)
        page.wait_for_function('typeof QUESTIONS !== "undefined" && typeof katex !== "undefined" && typeof setTopic === "function"', timeout=15000)
        return page.evaluate(STATE_JS)

    for query, topic, level in URLS:
        st = load(query)
        w = 'topic: ?%s' % query
        if st['topic'] != topic:
            fails.append('%s selects %r, expected %r' % (w, st['topic'], topic))
        if st['level'] != level:
            fails.append('%s plays level %r, expected %r' % (w, st['level'], level))
        check_level_buttons(fails, 'level: ?%s' % query, st['levels'], level)
        shown = [(b[1], b[2]) for b in st['buttons']]
        if shown != [('proportion', 'Proportion'), ('mix', 'Mix')]:
            fails.append('%s: the start screen shows topic buttons %s, expected Proportion and Mix' % (w, shown))
        for tag, key, _, pressed, active, disabled, tab in st['buttons']:
            on = key == st['topic']
            if tag != 'BUTTON' or disabled or tab < 0:
                fails.append('%s: the %s control is not a button the keyboard reaches' % (w, key))
            if (pressed == 'true') != on or active != on:
                fails.append('%s: the %s button shows pressed=%s active=%s while the topic is %r'
                             % (w, key, pressed, active, st['topic']))
    load('')
    for lv in COUNTS:
        allowed = {'proportion': {i for i, q in enumerate(bank[lv]) if topic_of(q['ctx']) == 'proportion'},
                   'mix': set(range(len(bank[lv])))}
        for tp in ('proportion', 'mix'):
            seen_other = False
            for rev in (True, False):
                r = page.evaluate(ROUND_JS, [lv, tp, rev])
                w = 'topic: a %s round at %s' % (tp.capitalize(), lv)
                check_level_buttons(fails, 'level: a click on %s' % lv, r['levels'], lv)
                if r['pressed'] != [tp] or r['active'] != [tp]:
                    fails.append('%s: the buttons show %s pressed, %s active' % (w, r['pressed'], r['active']))
                idx = [i for i, _ in r['drawn']]
                if len(idx) != 20 or r['totalQ'] != 20 or len(set(idx)) != 20 or -1 in idx:
                    fails.append('%s draws %d items (%d distinct) of %d, expected 20 of the level bank'
                                 % (w, len(idx), len(set(idx)), r['totalQ']))
                stray = sorted(set(idx) - allowed[tp])
                if stray:
                    fails.append('%s draws %s, not proportion items: %s'
                                 % (w, ', '.join('%s[%d]' % (lv, i) for i in stray), bank[lv][stray[0]]['ctx']))
                seen_other = seen_other or any(i not in allowed['proportion'] for i in idx)
                if not r['results']:
                    fails.append('%s: the results screen did not show at the end' % w)
                want = [[SLUG, BOARDS[(lv, tp)], True]]
                if r['boards'] != want:
                    fails.append('%s submits %s (slug, board, declared), expected %s' % (w, r['boards'], want))
            if tp == 'mix' and not seen_other:
                fails.append('topic: a Mix round at %s drew proportion items only, in order and reversed' % lv)


KATEX_DIR = None


def play(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)   # MaffsLock's 300 ms window: the sweep answers at once (F1 batch 8)
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            bc.offline(ctx, base)
            if KATEX_DIR:
                ctx.route(lambda url: '/katex@0.16.9/dist/' in url, lambda route: route.fulfill(
                    path=os.path.join(KATEX_DIR, route.request.url.split('/dist/', 1)[1].split('?')[0])))
            ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            if not KATEX_DIR:
                ctx.route(lambda url: bc.is_font_cdn(url), bc.serve_real_font)     # KaTeX from the pinned local copy
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof QUESTIONS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
            bank = page.evaluate('() => QUESTIONS')
            if {lv: len(bank.get(lv, [])) for lv in COUNTS} == COUNTS:
                check_topics(fails, page, base, bank)
                page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
                page.wait_for_function('typeof QUESTIONS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
            for lv, i, pick, what in page.evaluate(SWEEP_JS):
                fails.append('%s[%d] in Chromium: option %s %s' % (lv, i, pick, what))
            page.reload(wait_until='load')
            page.wait_for_function('typeof QUESTIONS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
            for lv, i, how, what in page.evaluate(WORK_JS):
                fails.append('working %s[%d], answered %s: %s' % (lv, i, how, what))
            check_working(fails, bank)
            browser.close()
            if errors:
                fails.append('page errors: %s' % '; '.join(errors[:3]))
            return bank
    finally:
        proc.terminate()
        proc.wait()


PLANTS = [
    ('working', 'SR-36: a wrong figure in the working', "y = 4 \\\\times 8 = 32", "y = 4 \\\\times 8 = 33"),
    ('working', 'SR-36: the working not shown', "d.innerHTML=MaffsText.html(l);w.appendChild(d)", ""),
    ('alevel[47]', 'r-001: c keyed 450/11, no option correct',
     "correct:'\\\\dfrac{900}{11}',d:['\\\\dfrac{450}{11}','90','50']",
     "correct:'\\\\dfrac{450}{11}',d:['50','60','\\\\dfrac{150}{3}']"),
    ('gcse[16]', 'F2: sqrt(100) beside 10',
     "d:['10','\\\\dfrac{100}{36}','25']", "d:['10','\\\\dfrac{100}{36}','\\\\sqrt{100}']"),
    ('gcse[53]', 'F4: 10 : 8 : 6 beside 5 : 4 : 3',
     "d:['5 : 4 : 3','5 : 8 : 3','5 : 12 : 3']", "d:['5 : 4 : 3','5 : 8 : 3','10 : 8 : 6']"),
    ('alevel[6]', 's1-002: the context written as plain text (raw x^{3/2})',
     "y \\u221d \\\\(x^{3/2}\\\\). When x = 4, y = 16.", "y \\u221d x^{3/2}. When x = 4, y = 16."),
    ('gcse[21]', 's1-001: x from x² with x > 0 unstated',
     "ask:'Find x when y = 50 (x > 0)'", "ask:'Find x when y = 50'"),
    ('gcse[40]', 'a new item mis-keyed (6 workers 10 days: 4 workers keyed 20/3)',
     "correct:'15',d:['\\\\dfrac{20}{3}','8','60']", "correct:'\\\\dfrac{20}{3}',d:['15','8','60']"),
    ('gcse[42]', "a ratio item tagged 'proportion'",
     "correct:'\\u00a336',d:['\\u00a324','\\u00a330','\\u00a340'],topic:'ratio'",
     "correct:'\\u00a336',d:['\\u00a324','\\u00a330','\\u00a340'],topic:'proportion'"),
    ('topic: a Proportion round', 'Proportion drawing ratio items',
     "QUESTIONS[level].filter(q=>q.topic==='proportion')", "QUESTIONS[level].filter(q=>q.topic!=='other')"),
    ('topic: a Proportion round', 'Proportion submitting to the Mix board',
     "(level==='alevel'?'alevel-proportion':'gcse-proportion')", "(level==='alevel'?'alevel':'gcse')"),
    ('topic: ?topic=ratio', 'a bad ?topic= value read as Proportion',
     "topic=t==='proportion'?'proportion':'mix'", "topic=t==='mix'||!t?'mix':'proportion'"),
    ('level:', 'the selected level shown by colour alone (no tick)',
     ".level-btn.active::before,.topic-btn.active::before{", ".topic-btn.active::before{"),
    ('level:', 'aria-pressed not kept in step with the level',
     "b.classList.toggle('active',sel);b.setAttribute('aria-pressed',String(sel))", "b.classList.toggle('active',sel)"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    ap.add_argument('--katex-dir', help='serve KaTeX from this local dist/ folder')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    global KATEX_DIR
    KATEX_DIR = args.katex_dir
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    bank = play(fails, html)
    if bank is not None:
        check_bank(fails, bank)
    print('%s: %d items, every key recomputed, every option read and clicked in Chromium'
          % (SLUG, sum(len(bank[k]) for k in COUNTS) if bank else 0))
    if bank and all(lv in bank for lv in COUNTS):
        for lv in COUNTS:
            print('  %s by topic tag: %s' % (lv, ', '.join('%s %d' % kv for kv in topic_counts(bank)[lv].items())))
        print('  topics: %d ?topic= cases, a Proportion and a Mix round at each level, each board key' % len(URLS))
        print('  levels: the selected level pressed and ticked on each ?level= case and after each click')
    ok = True
    if not args.no_selftest and not args.against:
        for tag, what, old, new in PLANTS:
            try:
                planted_html = pc.apply_plant(html, old, new, name=what)
            except pc.StalePlant as e:
                print('  self-test %-42s *** %s ***' % (what, e))
                ok = False
                continue
            rep, err = [], None
            try:
                planted = play(rep, planted_html)
                if planted is not None:
                    check_bank(rep, planted)
            except Exception as e:   # an error is never a catch (plant_common)
                err = e
            hit = [f for f in rep if f.startswith(tag)]
            caught = pc.is_caught(hit, err)
            ok = ok and caught
            print('  self-test %-42s %s' % (what, ('caught: ' + hit[0][:110]) if caught else
                                            '*** MISSED%s ***' % (' (error: %s)' % str(err).splitlines()[0][:80] if err else '')))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
