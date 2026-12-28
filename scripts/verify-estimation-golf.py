#!/usr/bin/env python3
# ci-shards: Estimation Golf (every key recomputed from its question, exactly, at its own precision; every key scores a Hole in One in Chromium) | | 3
"""Estimation Golf: every key recomputed from its own question; every key typed scores a Hole in One in Chromium.

The game (56 items: year6 20, ks3 9, gcse 9, alevel 9, level4 9) asks for an estimate and scores it by how close
it is (BANDS: exact is a Hole in One, then 1%, 5%, 10% ...); the result panel shows "Actual answer". Its keys
were typed by hand with no verifier; the resit audit of 4 Oct 2026 found two wrong ones: level4[7] (a cylinder
60 mm across, 200 mm long, in cm^3) keyed 565.2, which is pi taken as 3.14 though nothing says so (180 pi =
565.49; estimation-golf-r-001), and alevel[1] (the gradient of x^3 at 3 by first principles with h = 0.001)
keyed 27, the limit, not the estimate asked for, ((3.001)^3 - 27) / 0.001 = 27.009001 (r-002).

KEYS computes every non-year6 key here, exactly (SymPy, fractions), from the numbers in its question, each
pinned to the words it reads; year6's facts are a reviewed table, pinned the same way. pi is the true pi unless
the question or its hint says pi = 3.14. Each key must equal its value rounded half up to the key's own decimal
places (or to the significant figures or rounding the question asks for), and the two audited items must be
keyed at their stated precision (alevel[1]: "3 decimal places"; level4[7]: 2 d.p.). The proximity scoring
itself is left alone (Jon's design; audit F3, F4 are open). In Chromium (390x844) every key is typed through
the game's own loadHole() and submitAnswer(): each must score a Hole in One, and the two old keys (27, 565.2)
must not.
A self-test plants the audit's two keys back; each must FAIL naming its item.

    python scripts/verify-estimation-golf.py [--no-selftest] [--against FILE]
"""
import argparse
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'estimation-golf'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
COUNTS = {'year6': 40, 'ks3': 40, 'gcse': 40, 'alevel': 9, 'level4': 9}
FIRST = {'year6': 20, 'ks3': 9, 'gcse': 9}   # ESTIMATION-GOLF-40: from this place on, an item's why must give a checkable method
R = sp.Rational


def PI(q):
    """pi as the question uses it: 3.14 only where the question or its hint says so."""
    return R(314, 100) if re.search(r'π\s*(≈|=)\s*3\.14', q['q'] + ' ' + q['hint']) else sp.pi


def sig(v, k):
    """v rounded half up to k significant figures."""
    d = Decimal(str(sp.N(v, 40)))
    return R(str(d.quantize(Decimal(1).scaleb(d.adjusted() - k + 1), rounding=ROUND_HALF_UP)))


def dp(v, k):
    """v rounded half up to k decimal places (k < 0: to tens, hundreds ...)."""
    d = Decimal(str(sp.N(v, 40)))
    return R(str(d.quantize(Decimal(1).scaleb(-k), rounding=ROUND_HALF_UP)))


# (words the question must carry, exact value or rounding of it, precision rule)
# rule: 'own' = the key rounded to its own decimal places must equal the value; 'exact' = the value as is.
KEYS = {
    'year6': [(w, R(a), 'exact') for w, a in [
        ('days are in a year', 365), ('minutes are in an hour', 60), ('centimetres are in a metre', 100),
        ('41 × 5', 41 * 5), ('503 − 298', 503 - 298), ('book has 196 pages. You have read half', R(196, 2)),
        ('hours are in a day', 24), ('weeks are in a year', 52), ('sand weighs 24 kg. About how much do 4 bags', 24 * 4),
        ('seconds are in a minute', 60), ('sides does a hexagon have', 6), ('tall is a door in centimetres', 200),
        ('months have exactly 30 days', 4), ('grams are in a kilogram', 1000), ('millilitres are in a litre', 1000),
        ('pool is 25 m long. About how far do you swim in 39 lengths', 25 * 39), ('step on a staircase is 21 cm high. About how high are 9 steps', 21 * 9),
        ('packet holds 102 sheets of paper. About how many sheets are in 7 packets', 102 * 7),
        ('297 beads are shared equally between 3 necklaces', R(297, 3)),
        ('dots are on a standard die', sum(range(1, 7)))]],
    'ks3': [
        ('Round 3,847 to the nearest hundred', dp(3847, -2), 'exact'),
        ('15% of 200', R(15, 100) * 200, 'exact'),
        ('seconds in one day', 60 * 60 * 24, 'exact'),
        ('√50 to 1 decimal place', dp(sp.sqrt(50), 1), 'exact'),
        ('millimetres in 3.5 metres', R(35, 10) * 1000, 'exact'),
        ('8 pencils cost 96p', R(96, 8), 'exact'),
        ('60 mph. How many miles in 30 minutes', 60 * R(1, 2), 'exact'),
        ('rectangle 7 cm × 9 cm', 63, 'exact'),
        ('12 apples weighs about 1.8 kg', R(1800, 12), 'exact'),
    ],
    'gcse': [
        ('Round 0.004857 to 2 significant figures', sig(R('0.004857'), 2), 'exact'),
        ('23% of 840', R(23, 100) * 840, 'exact'),
        ('heartbeats in a year (assume 70 bpm)', 70 * 60 * 24 * 365, 'exact'),
        ('∛125', 5, 'exact'),
        ('75 mph to km/h (1 mile ≈ 1.6 km)', 75 * R(16, 10), 'exact'),
        ('serves 4 and needs 320g flour', R(320, 4) * 7, 'exact'),
        ('90-litre bath at 6 litres/minute', R(90, 6), 'exact'),
        ('circle with radius 7 cm. (π ≈ 3.14)', R(314, 100) * 49, 'exact'),
        ('840 items per hour', 840 * R(75, 10), 'exact'),
    ],
    'alevel': [
        ('e to 4 significant figures', sig(sp.E, 4), 'exact'),
        ('gradient of y = x³ at x = 3', dp(((3 + R(1, 1000)) ** 3 - 27) / R(1, 1000), 3), 'exact'),
        ('∫₀¹ x² dx using the trapezium rule with 2 strips', R(1, 4) * (0 + 2 * R(1, 4) + 1), 'exact'),
        ('ln(10) to 2 decimal places', dp(sp.log(10), 2), 'exact'),
        ('speed (m/s) of sound in air at 20°C (≈ 343 m/s)', 343, 'exact'),
        ('a = 3, r = 0.5. Estimate the sum to infinity', 3 / (1 - R(1, 2)), 'exact'),
        ('sin(30°)', sp.sin(sp.pi / 6), 'exact'),
        ('radius 4 cm. Estimate its volume to the nearest whole number', None, 'sphere'),
        ('8^(2/3)', R(8) ** R(2, 3), 'exact'),
    ],
    'level4': [
        ('peak voltage 325 V', 325 / sp.sqrt(2), 'own'),
        ('length 2 m expands by 0.0024 m when heated 100°C', R(24, 10000) / (2 * 100) * 10 ** 6, 'exact'),
        ('velocity 340 m/s and wavelength 0.5 m', 340 / R(1, 2), 'exact'),
        ('length 4 m has a UDL of 5 kN/m', 5 * R(16, 8), 'exact'),
        ('100μF capacitor at 50 Hz', None, 'reactance'),
        ('falls from rest', R(981, 100) * 3, 'exact'),
        ('input power 500 W and output power 375 W', R(375, 500) * 100, 'exact'),
        ('diameter 60 mm and length 200 mm. Estimate its volume in cm³', None, 'cylinder'),
        ('0.1 m thick brick wall, area 2 m², thermal conductivity 0.6', R(1, 10) / (R(6, 10) * 2), 'own'),
    ],
}
# ESTIMATION-GOLF-40 PR 2: the 82 estimates, in the page's order. Each key is computed here from the numbers its
# question gives; the words pin the item. Facts the questions use as given numbers, checked on 28 Dec 2026:
#   Elizabeth Tower 96 m, 334 steps to the bell ..... parliament.uk
#   Angel of the North, wings 54 m ................... gateshead.gov.uk
#   Ben Nevis 1,345 m, Scafell Pike 978 m, Yr Wyddfa 1,085 m ... Ordnance Survey county tops
#   Eiffel Tower 330 m; Blackpool Tower 158 m ........ theblackpooltower.com
#   London Eye: 32 capsules, up to 25 people each, wheel 120 m across ... londoneye.com
#   Channel Tunnel 50.5 km ........................... leshuttle.com, getlinkgroup.com
#   Football goal 7.32 m by 2.44 m ................... thefa.com, Law 1
#   GBP 1 coin 8.75 g, 2.8 mm thick .................. royalmint.com
#   Moon, 384,400 km away on average ................. nasa.gov, rmg.co.uk
PIE = R(314, 100)
D = R   # D('7.32') is exact
NEW_KEYS = {
    'year6': [
        ('21 × 6', 21 * 6), ('49 × 8', 49 * 8), ('298 + 403', 298 + 403), ('612 − 197', 612 - 197), ('99 × 7', 99 * 7),
        ('half of 398', D(398, 2)), ('Four jumpers cost £29', 4 * 29), ('52 seats. About how many seats are there on 4', 52 * 4),
        ('24 crayons. About how many crayons are in 5', 24 * 5), ('48 stickers. About how many stickers are in 5', 48 * 5),
        ('Two equal stands hold 1,980', D(1980, 2)), ('296 m long. Your first shot goes 104 m', 296 - 104),
        ('54 m from tip to tip. About how far would you walk, going from tip to tip 9', 54 * 9),
        ('96 m tall. About how tall would 3', 96 * 3), ('7.32 m wide. About how wide are 5', D('7.32') * 5),
        ('days are there in 51 weeks', 51 * 7), ('118 minutes and another lasts 93', 118 + 93),
        ('5.1 cm every minute. About how far does it go in 8', D('5.1') * 8), ('148 g. About how much do 6', 148 * 6),
        ('204 sweets are shared equally between 4', D(204, 4)),
    ],
    'ks3': [
        ('31 × 48', 31 * 48), ('198 × 21', 198 * 21), ('6.1 × 4.9', D('6.1') * D('4.9')), ('812 ÷ 4', D(812, 4)),
        ('8,232 ÷ 42', D(8232, 42)), ('1,995 + 3,012 + 4,988', 1995 + 3012 + 4988), ('7.1²', D('7.1') ** 2),
        ('0.52 × 88', D('0.52') * 88), ('21% of 400', D(21, 100) * 400), ('49% of 620', D(49, 100) * 620),
        ('26% of 80', D(26, 100) * 80), ('9.8% of 250 kg', D('9.8') / 100 * 250),
        ('2.8 mm thick. About how tall is a stack of 52', D('2.8') * 52), ('8.75 g. About how much do 21', D('8.75') * 21),
        ('up to 25 people. About how many people fit in 31', 25 * 31), ('1,345 m high and Scafell Pike is 978 m', 1345 - 978),
        ('1,085 m high. About how high would 6', 1085 * 6), ('330 m tall and Blackpool Tower is 158 m', 330 - 158),
        ('334 steps up to the bell, Big Ben. About how many steps is it to go up and down 3', 334 * 2 * 3),
        ('50.5 km long. A train goes through it 19', D('50.5') * 19), ('rectangle 8.1 cm by 5.9 cm', D('8.1') * D('5.9')),
        ('triangle with base 9.8 cm and height 6.1 cm', D('9.8') * D('6.1') / 2),
        ('rectangle 19.7 m by 11.2 m', 2 * (D('19.7') + D('11.2'))), ('box 4.9 cm by 3.1 cm by 10 cm', D('4.9') * D('3.1') * 10),
        ('61 mph for 2.9 hours', 61 * D('2.9')), ('£19 each. About how much do 41', 19 * 41),
        ('47, 52, 49, 54 and 53', D(47 + 52 + 49 + 54 + 53, 5)), ('4 people uses 295 g of flour. About how much flour is needed for 12', D(295, 4) * 12),
        ('minutes are there in 2.9 hours', D('2.9') * 60), ('12.2 m². About how much do 7', D('12.2') * 7),
        ('9 holes with a mean length of 342 m', 342 * 9),
    ],
    'gcse': [
        ('61.2 × 0.49', D('61.2') * D('0.49')), ('(205.2 × 3.9) ÷ 0.5', D('205.2') * D('3.9') / D('0.5')),
        ('812 ÷ 0.4', 812 / D('0.4')), ('19.8 ÷ 0.048', D('19.8') / D('0.048')), ('5.9²', D('5.9') ** 2), ('98²', 98 ** 2),
        ('10.1³', D('10.1') ** 3), ('(4.9 × 10³) × (2.1 × 10²)', D('4.9') * 10 ** 3 * D('2.1') * 10 ** 2),
        ('0.98 × 0.51 × 41', D('0.98') * D('0.51') * 41), ('0.0199 × 5,050', D('0.0199') * 5050),
        ('19.5% of 610', D('19.5') / 100 * 610), ('£8,100. It loses 20% of its value each year. Estimate its value after 2', 8100 * D(8, 10) ** 2),
        ('£5,000 at 3.9% a year for 3 years', 5000 * D('3.9') / 100 * 3), ('rises from 5,000 to 6,050', D(6050 - 5000, 5000) * 100),
        ('£1 buys €1.18. About how many euros do you get for £350', D('1.18') * 350), ('diameter 9.9 cm', PIE * D('9.9')),
        ('London Eye is 120 m across', PIE * 120), ('circle with radius 10.1 cm', PIE * D('10.1') ** 2),
        ('cylinder with radius 4.9 cm and height 10 cm', PIE * D('4.9') ** 2 * 10), ('7.32 m wide and 2.44 m high', D('7.32') * D('2.44')),
        ('8.1 cm and 11.9 cm, and its height is 5.1 cm', (D('8.1') + D('11.9')) / 2 * D('5.1')),
        ('49 cm by 20 cm by 30 cm', D(49 * 20 * 30, 1000)), ('7.9 g/cm³. Estimate the mass of a block with volume 51', D('7.9') * 51),
        ('595 N acts on an area of 0.2 m²', 595 / D('0.2')), ('203 km in 2.5 hours', 203 / D('2.5')),
        ('384,400 km away', D(384400, 5000)), ('412 miles and does 40 miles to the gallon', D(412, 40)),
        ('1 : 50,000 map, two villages are 6.1 cm apart', D('6.1') * 50000 / 100), ('96 m tall. Estimate the height, in centimetres, of a 1 : 200', D(96 * 100, 200)),
        ('lands on red is 0.21', D('0.21') * 300), ('15 breaths a minute', 15 * 60 * 24),
    ],
}
for _lv, _items in NEW_KEYS.items():
    KEYS[_lv] += [(w, R(v), 'exact') for w, v in _items]
AUDIT = {('level4', 7): 'estimation-golf-r-001', ('alevel', 1): 'estimation-golf-r-002'}
STATED = {('alevel', 1): 3, ('level4', 7): 2}      # the precision each audited key is held to
SAYS = {('alevel', 1): ['(f(3 + h) − f(3)) ÷ h with h = 0.001', 'Give your answer to 3 decimal places'],   # method and precision stated (r-002)
        ('level4', 3): ['simply supported']}   # the support the key assumes (R2, estimation-golf-s1-004)
OLD = {('alevel', 1): '27', ('level4', 7): '565.2'}  # the audit's wrong keys: must not score a Hole in One


def places(x):
    s = repr(x) if isinstance(x, float) else str(x)
    return len(s.split('.')[1]) if '.' in s and 'e' not in s else 0


def value(lv, i, q, rule, v):
    if rule == 'sphere':
        return dp(R(4, 3) * PI(q) * 4 ** 3, 0)
    if rule == 'reactance':
        return 1 / (2 * PI(q) * 50 * R(100, 10 ** 6))
    if rule == 'cylinder':
        return PI(q) * 3 ** 2 * 20
    return v


# ESTIMATION-GOLF-40: the reason shown after every swing. "One way: 40 × 5 = 200. Exactly: 41 × 5 = 205." names a method a
# student can do in their head: both sums must be true, the exact one must give the key, and the method must score a
# Birdie or better (3 strokes, inside 5%: BANDS), so a student who rounds sensibly is logged as correct (s1-001).
METHOD = re.compile(r'^One way: (.+?) = ([\d,.]+)\. Exactly: (.+?) = ([\d,.]+)\.$')
WITHIN = R(5, 100)


def arithmetic(text):
    """The exact value of a sum written with numbers, + − × ÷, squares, cubes and "n% of", or None."""
    t = text.replace(',', '').replace('×', '*').replace('÷', '/').replace('−', '-').replace('²', '**2').replace('³', '**3')
    t = re.sub(r'([\d.]+)% of ', r'(\1/100)*', t)
    return sp.sympify(t, rational=True) if re.match(r'^[\d. ()+*/-]+$', t) else None


# A mean has no one sum to round: "Every score is close to 50, so the mean is about 50. Exactly: 255 ÷ 5 = 51."
MEAN = re.compile(r'^Every score is close to (([\d]+)), so the mean is about \2\. Exactly: (.+?) = ([\d,.]+)\.$')


def check_why(fails, w, q, new=False):
    why = q.get('why', '').strip()
    if not why:
        fails.append('%s: no "why" to show after the swing' % w)
        return
    if not why.startswith('One way:') and not new:
        return
    m = METHOD.match(why) or MEAN.match(why)
    if not m or arithmetic(m[1]) is None or arithmetic(m[3]) is None:
        fails.append('%s: the method is not "One way: sum = n. Exactly: sum = n.": %r' % (w, why))
        return
    near, said, exact, key = arithmetic(m[1]), arithmetic(m[2]), arithmetic(m[3]), R(str(q['answer']))
    if near != said or exact != arithmetic(m[4]) or exact != key:
        fails.append('%s: the arithmetic in the why does not hold, or does not give the key: %r' % (w, why))
    elif abs(near - key) > WITHIN * abs(key):
        fails.append('%s: the method lands %s from the key %s, more than 5%% out: it would not score a Birdie' % (w, near, key))


def check_bank(fails, bank):
    counts = {lv: len(bank.get(lv, [])) for lv in COUNTS}
    if counts != COUNTS:
        fails.append('bank: %s items by level, expected %s (a change needs KEYS reviewed)' % (counts, COUNTS))
        return
    for lv in COUNTS:
        for i, q in enumerate(bank[lv]):
            w = '%s[%d] (%s)%s' % (lv, i, q['q'], ' (%s)' % AUDIT[(lv, i)] if (lv, i) in AUDIT else '')
            words, v, rule = KEYS[lv][i]
            if words not in q['q']:
                fails.append('%s: the question must say "%s" for its key to hold' % (w, words))
                continue
            for words in SAYS.get((lv, i), []):
                if words not in q['q']:
                    fails.append('%s: the question must state "%s"' % (w, words))
            exact = value(lv, i, q, rule, v)
            key = R(repr(q['answer']) if isinstance(q['answer'], float) else str(q['answer']))
            k = STATED.get((lv, i))
            if k is not None:
                want = dp(exact, k)
            elif rule in ('own', 'reactance', 'cylinder'):
                want = dp(exact, places(q['answer']))
            else:
                want = sp.nsimplify(exact)
            if key != want:
                fails.append('%s: keyed %s, the answer is %s (%s)' % (w, q['answer'], want, sp.N(exact, 10)))
            check_why(fails, w, q, new=i >= FIRST.get(lv, len(KEYS[lv])))


SWEEP_JS = r"""(old) => {
  window.setTimeout = () => 0;
  const out = [];
  const play = (q, typed) => {
    roundQuestions = [q]; hole = 0; scores = []; hintUsed = [false];
    buildScorecard(); loadHole();
    document.getElementById('answerInput').value = typed;
    submitAnswer();
    return document.getElementById('resultGrade').textContent;
  };
  for (const lv of Object.keys(QUESTIONS)) QUESTIONS[lv].forEach((q, i) => {
    const got = play(q, String(q.answer));
    if (!/Hole in One/.test(got)) out.push([lv, i, String(q.answer), got]);
    // R3 (SWEEP-1 estimation-golf-s1-003, -006): the key is shown to the precision its question asks for, and a
    // small key's error is not a zero
    const detail = document.getElementById('resultDetail').textContent;
    const dpm = q.q.match(/(\d+) decimal places?/);
    const shown = (detail.replace(/\s+/g, ' ').match(/Actual answer: (\S+)/) || [])[1];
    if (dpm && shown !== q.answer.toFixed(+dpm[1]))
      out.push([lv, i, String(q.answer), 'the key is shown as ' + shown + ', not to ' + dpm[1] + ' d.p.']);
    if (Math.abs(q.answer) < 1) {
      play(q, String(+(q.answer * 1.02).toPrecision(2)));
      const d2 = document.getElementById('resultDetail').textContent;
      const m = d2.match(/\(([+-][0-9.]+)/);
      if (!m || parseFloat(m[1]) === 0) out.push([lv, i, String(q.answer), 'a 2% miss reads as a zero error: ' + d2.replace(/\s+/g, ' ')]);
    }
    const shownWhy = (document.getElementById('resultWhy') || {}).textContent;
    if (!q.why || shownWhy !== q.why) out.push([lv, i, String(q.answer), 'the why is not in the result panel: ' + shownWhy]);
    if (document.querySelector('.hole-topic, #holeTopic') || /Topic/.test(document.getElementById('scoretable').textContent))
      out.push([lv, i, String(q.answer), 'a topic label is shown, but the questions are not grouped by topic (R3)']);
    const o = old[lv + '|' + i];
    if (o !== undefined && o !== String(q.answer)) {
      const g2 = play(q, o);
      if (/Hole in One/.test(g2)) out.push([lv, i, o, 'the audit\'s wrong key still scores ' + g2]);
    }
  });
  return out;
}"""


# ANSWER-BOX-TEXT (Jon, 15 Nov 2026; Amendment 2, 17 Nov). The box is a text box with inputmode="decimal" (no key is
# negative). PROOF that marking is unchanged: every item is played with the same typed strings on this page and on the
# OLD page (this page with the box set back to type="number" and the read back to plain parseFloat, so the browser
# itself empties what a number box cannot hold). For every string a number box can hold the two must give the same
# result; every string it cannot (junk) must be refused by this page, never scored.
READ_NEW = '  const guess = MaffsAnswer.parse(raw) === null ? NaN : parseFloat(raw);\n'
READ_OLD = '  const guess = parseFloat(raw);\n'
BOX_NEW = '<input type="text" inputmode="decimal" id="answerInput"'
BOX_OLD = '<input type="number" id="answerInput"'
JUNK = ['1,000', '12abc', '\u00a35', '5 m', '1.2.3']
ANSWERS_JS = r"""(junk) => {
  window.setTimeout = () => 0;
  const box = document.getElementById('answerInput'), out = {type: box.type, inputmode: box.getAttribute('inputmode'), marks: {}};
  const play = (q, typed) => {
    roundQuestions = [q]; hole = 0; scores = []; hintUsed = [false];
    buildScorecard(); loadHole();
    box.value = typed; submitAnswer();
    return box.disabled ? document.getElementById('resultGrade').textContent + ' | ' + document.getElementById('resultDetail').textContent.replace(/\s+/g, ' ') : 'not marked';
  };
  for (const lv of Object.keys(QUESTIONS)) QUESTIONS[lv].forEach((q, i) => {
    const k = q.answer, valid = [String(k), k.toFixed(2), String(+(k * 1.05).toPrecision(4)), String(+(k * 0.7).toPrecision(3)),
      String(-k), '0', '1e3', '.5', '-0', String(k) + '0', (k * 10).toExponential(2)];
    out.marks[lv + '|' + i] = {valid: valid.map(v => [v, play(q, v)]), junk: junk.map(v => [v, play(q, v)])};
  });
  return out;
}"""


def answer_marks(html):
    """{type, inputmode, marks} from the page, played in Chromium."""
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
            ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof QUESTIONS !== "undefined"', timeout=15000)
            out = page.evaluate(ANSWERS_JS, JUNK)
            browser.close()
            return out
    finally:
        proc.terminate()
        proc.wait()


def check_answer_box(fails, html):
    if html.count(READ_NEW) != 1 or html.count(BOX_NEW) != 1:
        fails.append('answer box: the old page cannot be rebuilt from this one (the junk-check read and the text box, once '
                     'each): the comparison would prove nothing')
    new = answer_marks(html)
    old = answer_marks(html.replace(READ_NEW, READ_OLD).replace(BOX_NEW, BOX_OLD))
    if new['type'] != 'text' or new['inputmode'] != 'decimal':
        fails.append('answer box: type="%s" inputmode="%s", not a text box with inputmode="decimal"' % (new['type'], new['inputmode']))
    n = 0
    for item, m in new['marks'].items():
        for (typed, got), (_, was) in zip(m['valid'], old['marks'][item]['valid']):
            n += 1
            if got != was:
                fails.append('answer box: %s typed %r: now %r, before %r' % (item, typed, got, was))
        for typed, got in m['junk']:
            n += 1
            if got != 'not marked':
                fails.append('answer box: %s typed %r (no number) was scored: %r' % (item, typed, got))
    return n


def play(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)   # MaffsLock's 300 ms window: the sweep answers at once
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
            ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof QUESTIONS !== "undefined"', timeout=15000)
            bank = page.evaluate('() => QUESTIONS')
            old = {'%s|%d' % k: v for k, v in OLD.items()}
            for lv, i, typed, what in page.evaluate(SWEEP_JS, old):
                fails.append('%s[%d]%s in Chromium: typed %s: %s' % (lv, i, ' (%s)' % AUDIT[(lv, i)] if (lv, i) in AUDIT else '', typed, what.strip()))
            browser.close()
            if errors:
                fails.append('page errors: %s' % '; '.join(errors[:3]))
            return bank
    finally:
        proc.terminate()
        proc.wait()

# GOLF-HEADER (Jon, 16 Dec 2026: "hole in one, but the ball stays outside the hole"): the ball's resting place must agree with the
# score. One shot per band, each off the exact key (error 0, 0.5, 3, 8, 15, 30, 60 per cent), on a phone, a laptop and a large screen.
BAND_ERR = [0, 0.005, 0.03, 0.08, 0.15, 0.30, 0.60]
BALL_JS = """() => { const b = document.getElementById('ball').getBoundingClientRect(), c = document.querySelector('#fairwayWrap .hole-cup').getBoundingClientRect(),
  w = document.getElementById('fairwayWrap').getBoundingClientRect();
  return {ball: (b.left + b.right) / 2, bw: b.width, cup: (c.left + c.right) / 2, cw: c.width, right: w.right, left: w.left,
          sunk: document.getElementById('ball').classList.contains('sunk')}; }"""


def ball_check(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for vw, vh in ((390, 844), (1280, 720), (1920, 1080)):
                ctx = browser.new_context(viewport={'width': vw, 'height': vh})
                ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
                page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
                ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
                ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                    status=200, content_type='text/html; charset=utf-8', body=html))
                page = ctx.new_page()
                page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
                page.wait_for_function('typeof startGame === "function"', timeout=15000)
                page.evaluate('() => startGame()')
                seen = []
                for i, err in enumerate(BAND_ERR):
                    typed = page.evaluate("""(err) => { const a = currentQ.answer; const g = a === 0 ? err : a * (1 + err);
                        const t = String(Number(g.toPrecision(10))); document.getElementById('answerInput').value = t; submitAnswer(); return t; }""", err)
                    page.wait_for_timeout(1700)
                    r = page.evaluate(BALL_JS)
                    d = r['cup'] - r['ball']     # distance short of the cup's centre (positive: short of it)
                    seen.append(d)
                    where = 'ball: %dx%d, band %d (error %s%%)' % (vw, vh, i, err * 100)
                    if r['ball'] > r['cup'] + 1.5:
                        fails.append('%s: the ball ends %.0fpx past the cup' % (where, -d))
                    if i == 0 and (abs(d) > 2 or not r['sunk']):
                        fails.append('%s: a Hole in One must end centred on the cup and sunk (off by %.1fpx, sunk=%s)' % (where, d, r['sunk']))
                    if i == 1 and not (0 < d <= (r['cw'] + r['bw']) / 2):
                        fails.append('%s: an Eagle must rest on the cup\'s lip (%.1fpx short)' % (where, d))
                    if i >= 2 and (d <= seen[i - 1] + 0.5):
                        fails.append('%s: rests %.1fpx short, no farther than the band before (%.1fpx)' % (where, d, seen[i - 1]))
                    if r['ball'] < r['left'] or r['ball'] > r['right']:
                        fails.append('%s: the ball leaves the fairway' % where)
                    page.evaluate('() => nextHole()')
                ctx.close()
            browser.close()
    finally:
        proc.terminate()
        proc.wait()


def run(html, ball=True, rest=True):
    # ball / rest pick the work: a plant is judged by the half that can see it (the ball check is the slow half)
    fails = []
    if not rest:
        ball_check(fails, html)
        return fails, 0
    # R2 (SWEEP-1 estimation-golf-s1-001): the start screen says how an answer is scored and that no method is set
    if 'Each answer is scored by how close it is to the exact value. There is no set method' not in html:
        fails.append('start screen (estimation-golf-s1-001): it must say how answers are scored and that there is no set method')
    bank = play(fails, html)
    if bank is not None:
        check_bank(fails, bank)
    if ball:
        ball_check(fails, html)
    run.box_strings = check_answer_box(fails, html)
    return fails, sum(len(bank[k]) for k in COUNTS) if bank else 0


PLANTS = [
    ('ball: 390x844, band 0', 'GOLF-BALL: a Hole in One that stops short of the cup', "const back = bandIndex === 0 ? 0 :", "const back = bandIndex === 0 ? 40 :"),
    ('ball: 390x844, band 3', 'GOLF-BALL: Par no farther back than Birdie', "const REST_BACK = [0, 0, 0.06, 0.14, 0.28, 0.46, 0.7];", "const REST_BACK = [0, 0.015, 0.06, 0.06, 0.28, 0.46, 0.7];"),
    ('ball: 390x844, band 6', 'GOLF-BALL: a ball past the cup', "centre = cupCentre - Math.min(back, run);", "centre = cupCentre + 20;"),
    ('start screen', 'R2: the scoring convention unstated', '<p class="subtitle">Each answer is scored by how close it is to the exact value. There is no set method: the closer, the better.</p>', ''),
    ('alevel[3]', 'R3: a topic label back on the hole', '<span class="hole-num" id="holeNum">1</span>', '<span class="hole-num" id="holeNum">1</span><span class="hole-topic" id="holeTopic">Rounding</span>'),
    ('alevel[3]', 'R3: ln(10) shown as 2.3', "Actual answer: <strong>${keyText(answer, currentQ.q)}${unitStr}</strong>",
     "Actual answer: <strong>${answer}${unitStr}</strong>"),
    ('year6[3]', 'ESTIMATION-GOLF-40: a method 8% out', 'One way: 40 × 5 = 200.', 'One way: 37.8 × 5 = 189.'),
    ('year6[4]', 'ESTIMATION-GOLF-40: a wrong key', 'answer: 205, hint: "Round each number to the nearest hundred."',
     'answer: 215, hint: "Round each number to the nearest hundred."'),
    ('ks3[9]', 'ESTIMATION-GOLF-40: a new method 8% out', 'One way: 30 × 50 = 1,500.', 'One way: 32 × 50 = 1,600.'),
    ('gcse[9]', 'ESTIMATION-GOLF-40: a new wrong key', 'answer: 29.988,', 'answer: 29.89,'),
    ('year6[20]', 'ESTIMATION-GOLF-40: a new item with no method', 'why: "One way: 20 × 6 = 120. Exactly: 21 × 6 = 126."', 'why: "It is about 126."'),
    ('year6[0] in Chromium', 'ESTIMATION-GOLF-40: the reason not shown', '<div class="result-why" id="resultWhy">${currentQ.why}</div>', ''),
    ('gcse[0]', 'R3: a small key reads as a zero error', "const diffStr = diffText(diff);",
     "const diffStr = diff >= 0 ? `+${diff.toFixed(diff % 1 === 0 ? 0 : 2)}` : diff.toFixed(diff % 1 === 0 ? 0 : 2);"),
    ('level4[3]', 'R2: the beam with no stated support', "A simply supported beam of length 4 m", "A beam of length 4 m"),
    ('level4[7]', 'r-001: the cylinder keyed 565.2 (pi = 3.14)', 'answer: 565.49,', 'answer: 565.2,'),
    ('alevel[1]', 'r-002: the gradient keyed 27 (the limit)', 'answer: 27.009,', 'answer: 27,'),
    ('answer box: type="number"', 'ANSWER-BOX-TEXT: the box back to type=number', BOX_NEW, '<input type="number" inputmode="decimal" id="answerInput"'),
    ('answer box: year6|0 typed', 'ANSWER-BOX-TEXT: junk read by parseFloat (Amendment 2 undone)',
     'MaffsAnswer.parse(raw) === null ? NaN : parseFloat(raw)', 'false ? NaN : parseFloat(raw)'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='check this file as the game page')
    bc.shard_args(ap)
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    selftest = not args.no_selftest and not args.against
    units = ['base run: bank and answer box', 'base run: ball']
    if selftest:
        units += ['plant: ' + what for _, what, _, _ in PLANTS]
    shard = bc.Shard(__file__, args)
    mine = shard.pick(units)
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    ok = True
    if 'base run: bank and answer box' in mine:
        with shard.unit('base run: bank and answer box'):
            f, count = run(html, ball=False)
            fails += f
            print('%s: %d items, every key recomputed, every key typed in Chromium; answer box: %d typed strings marked as on the old number box, junk refused'
                  % (SLUG, count, getattr(run, 'box_strings', 0)))
    if 'base run: ball' in mine:
        with shard.unit('base run: ball'):
            f, _ = run(html, rest=False)
            fails += f
            print('%s: the ball rests by band at 390x844, 1280x720 and 1920x1080' % SLUG)
    for tag, what, old, new in PLANTS:
        if 'plant: ' + what not in mine:
            continue
        with shard.unit('plant: ' + what):
            if html.count(old) != 1:
                print('  self-test %-44s *** CANNOT PLANT (%d) ***' % (what, html.count(old)))
                ok = False
                continue
            rep, _ = run(html.replace(old, new), ball=tag.startswith('ball:'), rest=not tag.startswith('ball:'))
            hit = [f for f in rep if f.startswith(tag)]
            ok = ok and bool(hit)
            print('  self-test %-44s %s' % (what, ('caught: ' + hit[0][:100]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
