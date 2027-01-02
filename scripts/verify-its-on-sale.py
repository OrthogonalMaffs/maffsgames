#!/usr/bin/env python3
# ci-shards: It's on Sale! (every question of the five stages over 40 seeds a slot recomputed from its own params with exact fractions, never from the module's code: answer, every named slip that passes the four rules (positive, exact, different from the answer and from each other, plausible: in stage 1 less than the price, in stage 3 under 100% off a sale), at least three, each at the recomputed value of its mistake, in the stated order; the numbers in the stem, the worked lines; sessions of 10 questions easiest first with the example never among them, 40 seeded runs a stage: in stages 1-4 (non-calculator) every question friendly as recomputed here and no slot twice on the same numbers, in stage 5 ten distinct slots; every session's four options: distinct as shown, exactly one the recomputed answer, the other three in the recomputed slip set, never 100% or more off a sale, drawn from the whole set and the answer in every place; every wrong option of every slot picked: its own slip's line and the worked lines; a right one: a RIGHT line and the why; marking by data-val, the shown text swapped; Mr Dealz's lines verbatim from the contract, by stage, never one twice in a row; the start picture's tag and file (1600 x 873, its sha256) and the posters' words aria-hidden; no other picture; every stage played at 390 px, a full stage each, and at 375, 360, 320, 1280 and 1366 px, the first questions: the offer line and the four prices above the fold, Next above the fold, the calculator by stage (stages 1-4 badged Non-calculator with no calculator mounted or on the screen; stage 5 badged Scientific calculator required, its power key working 20000 x 0.8^3 = 10240), no sideways scroll, one submission a stage; the old-money stickers on the window's glass and none on the door; no circle drawn on a price tag or the answer tag; every amount of a thousand pounds or more written with its comma (stem, worked lines, slip lines, tags, the screen) and its data-val unchanged pence; fault-injection self-test: the planted faults, each caught, including an option that equals another, a wrong option not in the slip set, the answer missing from the options, a sale option of 100% or more, marking by the shown text, a slip of 100% or more on a sale, an amount off of the price or more, a question with two slips, a passing candidate missing from the set, stage 5 mounted with the basic panel, a calculator slot in a stage 1-4 run, a calculator in stage 1, money of a thousand pounds without its comma (the bank, and a price tag), a sticker back on the door and the radio circle back on the tags) | | 4
# ci-deps: games/its-on-sale/ schools/assets/percentages-money-generator.js
"""Independent verification for It's on Sale! (games/its-on-sale/), built 27 Oct 2026 (contract ITS-ON-SALE, Jon), rebuilt as
Mr Dealz's shop, multiple choice, 1 Dec 2026 (contract ITS-ON-SALE-GAME). SR-30: checked from its first PR.

WHAT THIS DOES NOT TRUST
-------------------------------------------------------------------------------
The questions come from the bank's generator (schools/assets/percentages-money-generator.js, imported by the game, canon 8.2.1).
This script loads that file and the page under Playwright, asks for each stage's questions by slot and seed, and recomputes in
Python, from each question's own `params` and with exact fractions, never from the generator's integer code:

  Answer    stage 1 p% of B; stage 2 B -+ p% of B; stage 3 the percentage change |N - O| / O x 100; stage 4 the original from
            N = k% of it; stage 5 simple interest P r y / 100, compound and depreciation P (100 -+ r)^y / 100^y rounded half up to
            the penny, interest or total as asked.
  Slips     every candidate mistake that passes the four rules (contracts ITS-ON-SALE-BANK and ITS-ON-SALE-GAME, 1 Dec 2026), at
            least three. Each stage's candidates are rebuilt here in the bank header's order, each at the exact value of its
            mistake, and the ones that pass (positive; different from the answer and from every slip kept before it; exact:
            whole pence, in stage 5 after rounding half up, or a percentage with at most two decimal places; plausible: in
            stage 1 less than the price, in stage 3 under 100% knocked off a sale) must be the question's slips, kind for kind
            and value for value, in that order.
  Stem      the amounts, the percentage and the years in the wording are the params' (a stem that says 20% over a 30% sum fails).
  Worked    at least two lines, and the answer written out in them.
  Session   40 seeded runs a stage: 10 questions from slots 1 to 11, ascending (easiest first), the worked example (slot 0) never
            among them; no repeated stem within a session; the same seed gives the same session. Stages 1-4 are non-calculator
            (contract ITS-ON-SALE-FIXES, Jon, 1 Dec 2026): every question of a run is friendly by the rule recomputed here from
            its params (never the bank's flag, never a list of slots), a slot asked twice is on different numbers, and each
            stage's worked example is friendly. Stage 5: ten distinct slots.
  Options   four per question, distinct as shown and as data-val; exactly one is the recomputed answer; the other three are in the
            recomputed slip set, each labelled with its value; never 100% or more off a sale; over many draws every slip of a
            question is offered and the answer stands in each of the four places.
  Marking   every wrong option of every slot picked in the page: the feedback names that option's slip (recomputed from its value)
            with the bank's line, then the answer and the worked lines; the right option: a RIGHT line, "Correct." and the why. The
            right option is pressed with its shown text swapped for a wrong one's: it is still marked right (data-val, never text).
  Lines     Mr Dealz's pools verbatim from the contracts (Jon, 1 Dec 2026): OFFER (stage 3's first line its own wording; stage 5
            adds the betting slip; "Quick, before the queue builds up. (There is no queue.)" from ITS-ON-SALE-FIXES), RIGHT and WRONG; every line shown is from its pool; no offer line twice in a row.
  Art       the start picture's tag (src assets/start.webp, 1600 x 873, the contract's alt text) and the file (its header's size
            and the sha256 committed); the posters' words in one aria-hidden layer; no other img, svg or picture of a person.
  Page      every stage played; the offer line and the four prices above the fold, Next after an answer above the fold, at six
            phone and laptop sizes; no sideways scroll; one board submission a stage. The calculator by stage (ITS-ON-SALE-FIXES):
            stages 1-4 show "Non-calculator" on the start screen and in the header, mount no calculator and show none; stage 5
            shows "Scientific calculator required" and its toggle opens the scientific panel, whose power key works the bank's
            own keying, 20000 x 0.8^3 = 10240.
  Commas    money of a thousand pounds or more carries its thousands comma (step 4): the stem's amounts and the tags' labels are
            compared with this script's own formatter, no stem, worked line, why, slip line or played screen holds a pound sign
            followed by four digits, and a tag's data-val is still the plain number of pence.
  Look      the four old-money stickers measured in the page, in % of the picture: each inside the window's glass (x 12-62%,
            y 22-72%), none on the door (x 74-90%), none over another; a price tag and the answer tag draw no ::before or
            ::after circle and keep no one-sided padding for one.

Work units (contract SHARD; CI runs a slice with --shard i/k, scripts/ci-groups.py chooses k): "engine" (the bank, the options
and the marking, on one 1280x800 page), "full 390x844" (every stage played through at 390 px), "first WxH" (the first questions
of every stage at one of the other five sizes) and "plant: <what>" (one per planted fault).
"""
import argparse
import contextlib
import hashlib
import math
import os
import re
import struct
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'its-on-sale'
GAME = os.path.join(ROOT, 'games', SLUG, 'index.html')
ART = os.path.join(ROOT, 'games', SLUG, 'assets', 'start.webp')
ART_SHA256 = 'f41352c1e7d9ebf2e96161f042ec948392ac5dfba070e4a2f71da22689dcf0b3'   # Jon's PNG converted (contract ITS-ON-SALE-GAME, step 3)
ALT = ('The front of an old high-street shop, number 52, its window completely covered in faded sale posters and stickers, '
       'with the door ajar showing a wooden counter and an old brass till.')
MODULE = os.path.join(ROOT, 'schools', 'assets', 'percentages-money-generator.js')
GEN_SRC = 'percentages-money-generator.js'
SEEDS = 40
RUNS = 40                              # seeded runs a stage (contract ITS-ON-SALE-FIXES, step 8)
SIZES = [(390, 844), (375, 667), (360, 640), (320, 568), (1280, 720), (1366, 768)]
SIZES = bc.replay_sizes(SIZES, GAME)    # CHECK-DIET: the layouts this page itself has
FULL = {(390, 844)}                    # the sizes at which a whole stage is played; the others play the first questions
BOARD = {n: 'stage-%d' % n for n in range(1, 6)}
# The calculator by stage (contract ITS-ON-SALE-FIXES, Jon, 1 Dec 2026), typed here: stages 1-4 non-calculator, stage 5 scientific.
BADGE = {1: 'Non-calculator', 2: 'Non-calculator', 3: 'Non-calculator', 4: 'Non-calculator', 5: 'Scientific calculator required'}
# The start picture in % of its width and height: the front window's glass and the open door (contract ITS-ON-SALE-FIXES, steps 5 and 8).
WINDOW = (12, 22, 62, 72)              # left, top, right, bottom
DOOR_X = (74, 90)

# Mr Dealz's lines, verbatim from the contract (Jon, 1 Dec 2026), typed here and not read from the page.
OFFER = ["Here, it's definitely one of these prices, you figure it out, I have other customers.",
         "One of these is right. I wrote them all down in 1987 and I've lost my glasses since.",
         "The till knows. The till hasn't spoken to me since decimalisation.",
         "I'd tell you in shillings, but apparently that's 'not allowed' now.",
         "Quick, before the queue builds up. (There is no queue.)"]       # Jon, 1 Dec 2026 (contract ITS-ON-SALE-FIXES, step 7)
OFFER_S3 = "Here, it's definitely one of these, you figure it out, I have other customers."
OFFER_S5 = "I did these sums on the back of a betting slip. One of them's right."
RIGHT = ["Should have charged more, I'll never get to visit Vegas at this rate.",
         "Blast. Right again. You're worse for business than the internet.",
         "Don't tell the wife, she thinks I'm good at this."]
WRONG = ["Lovely, I'll take that. Vegas, here I come.",
         "Splendid. That's the price I charge my own mother."]
# The posters' words (contract step 4), each of which must be in the aria-hidden layer.
SIGNS = ['52', '!', 'Closing down', 'sale!', 'Final days!!', 'Ends Saturday 14th October 1978', 'Extended!', 'Extended again!',
         'Still extended', 'Not closing yet', 'back in 5 mins', 'UP TO', '92.5%', 'OFF', 'Everything', 'must', 'go', 'Clearance',
         'Sale', 'Up to', '1,000%', 'off!', '2/6', 'NOW ONLY', '19/11d', '10/-', 'WAS 4', 'GUINEAS']


def offer_pool(st):
    pool = list(OFFER)
    if st == 3:
        pool[0] = OFFER_S3
    if st == 5:
        pool.append(OFFER_S5)
    return pool


def half_up(x):                         # a Fraction to the nearest penny, halves up
    return math.floor(x + Fraction(1, 2))


def money(p):
    """Money as it must be written: pounds of 1,000 or more with their thousands comma (contract ITS-ON-SALE-FIXES, step 4)."""
    return '£' + '{:,}'.format(p // 100) + ('' if p % 100 == 0 else '.%02d' % (p % 100))


NO_COMMA = re.compile(r'£\d{4,}')         # an amount of GBP 1,000 or more written without its comma


def bare(text):
    m = NO_COMMA.search(text or '')
    return m.group(0) if m else None


# ---------------------------------------------------------------- recompute a question from its params
def passing(answer, cands, percent, below=None):
    """The four rules of the bank's header, applied in order: (i) positive, (ii) not the answer and not a slip already kept,
    (iii) exact (whole pence; a percentage with at most two decimal places), (iv) less than `below` where there is one.
    Returns every candidate that passes."""
    kept = []
    for kind, v in cands:
        v = Fraction(v)
        exact = (v * 100 if percent else v).denominator == 1
        if v > 0 and exact and v != answer and all(v != w for _, w in kept) and (below is None or v < below):
            kept.append((kind, v))
    return kept


def expected(q):
    """The answer and every slip the params give: ({'money': pence} or {'value': percent}, [(kind, {same shape})]).
    Written from the mistakes themselves, not from the generator's code or gen-six-ps.py's pm_expected()."""
    st, p = q['stage'], q['params']
    if st == 1:
        B, pc = p['base'], p['pct']
        ans = Fraction(B * pc, 100)
        cands = [('gave_new_price', Fraction(B * (100 - pc), 100)),          # the price after the discount
                 ('percent_as_pounds', pc * 100),                              # 15% read as GBP 15
                 ('divided_by_percent', Fraction(B, pc)),                      # the price divided by the percentage
                 ('place_value', Fraction(B * pc, 1000))]                      # the decimal point one place out
        if pc != 10:
            cands.append(('ten_percent_only', Fraction(B, 10)))                # stopped at 10%
        return {'money': ans}, [(k, {'money': v}) for k, v in passing(ans, cands, False, Fraction(B))]   # (iv): less than the price
    if st == 2:
        B, pc, sign = p['base'], p['pct'], (-1 if p['dir'] == 'dec' else 1)
        ans = Fraction(B * (100 + sign * pc), 100)
        cands = [('only_percentage', abs(ans - B)),                            # the percentage itself
                 ('wrong_direction', Fraction(B * (100 - sign * pc), 100)),    # added for a sale, taken off for a rise
                 ('percent_as_pounds', B + sign * pc * 100),                   # 15% off read as GBP 15 off
                 ('place_value', Fraction(B * (1000 + sign * pc), 1000))]      # a tenth of the percentage taken off or added
        return {'money': ans}, [(k, {'money': v}) for k, v in passing(ans, cands, False)]
    if st == 3:
        O, N = p['old'], p['new']
        v = Fraction(abs(N - O) * 100, O)
        cands = [('over_new', Fraction(abs(N - O) * 100, N)),                  # the change over the new price
                 ('what_is_left', 100 + (v if N > O else -v)),                 # the new price as a percentage of the old
                 ('pounds_as_percent', Fraction(abs(N - O), 100)),             # the change in pounds, read as a percentage
                 ('forgot_times_100', v / 100)]                                # the change over the original, not times 100
        below = Fraction(100) if N < O else None                               # (iv): a sale never knocks off 100% or more
        return {'value': v}, [(k, {'value': w}) for k, w in passing(v, cands, True, below)]
    if st == 4:
        N, pc, fall = p['newp'], p['pct'], p['dir'] == 'dec'
        k = 100 - pc if fall else 100 + pc
        ans = Fraction(N * 100, k)
        cands = [('add_back_on_sale_price', Fraction(N * (200 - k), 100)),     # the percentage of the new price put back (or taken off)
                 ('off_sale_price', Fraction(N * k, 100)),                     # the change made a second time
                 ('divided_by_percent', Fraction(N * 100, pc)),                # the new price treated as pc% of the original
                 ('percent_as_pounds', N + (pc * 100 if fall else -pc * 100)),  # the percentage read as pounds
                 ('gave_sale_price', N)]                                       # the price now
        return {'money': ans}, [(k2, {'money': v}) for k2, v in passing(ans, cands, False)]
    P, r, y, qty, kind = p['principal'], p['rate'], p['years'], p['qty'], p['kind']
    grow = lambda m, n: half_up(Fraction(P * m ** n, 100 ** n))                # P at the multiplier m%, n years, to the penny
    if kind == 'simple':
        I = Fraction(P * r * y, 100)
        ans = I if qty == 'interest' else P + I
        yr = Fraction(P * r, 100)
        cands = [('compound_for_simple', grow(100 + r, y) - (P if qty == 'interest' else 0)),
                 ('interest_total_swap', P + I if qty == 'interest' else I),
                 ('one_year_only', yr if qty == 'interest' else P + yr)]
        return {'money': ans}, [(k, {'money': v}) for k, v in passing(ans, cands, False)]
    q0 = P if qty == 'interest' else 0
    if kind == 'compound':
        total = grow(100 + r, y)
        ans = total - q0
        cands = [('simple_for_compound', half_up(Fraction(P * 100 + P * r * y, 100)) - q0),
                 ('times_years', half_up(Fraction(P * (100 + r) * y, 100)) - q0)]
        if r < 10:
            cands.append(('multiplier_digit', grow(100 + r * 10, y) - q0))
        cands += [('interest_total_swap', total if qty == 'interest' else total - P),
                  ('one_year_only', grow(100 + r, 1) - q0)]
    else:
        ans = grow(100 - r, y)
        cands = [('depreciation_added', grow(100 + r, y))]
        if r % 10 == 0:
            cands.append(('multiplier_digit', grow(r, y)))
        cands += [('simple_depreciation', half_up(Fraction(P * (100 - r * y), 100))),
                  ('one_year_only', grow(100 - r, 1))]
    return {'money': Fraction(ans)}, [(k, {'money': v}) for k, v in passing(ans, cands, False)]


def friendly_expected(q, ans):
    """The bank header's rule, recomputed here from the params (FRIENDLY-LOOSEN, 28 Oct 2026): the "Try it with pen and paper" hint shows
    where every step is a standard Foundation non-calculator method, on a round amount (a multiple of GBP 5): stages 1-3 a percentage that is a
    multiple of 5 (built from 10% and 5%), stage 4 a multiple of 10 (10% of the original, times 10); never stage 5."""
    st, p = q['stage'], q['params']
    if st in (1, 2):
        return p['pct'] % 5 == 0 and Fraction(p['base']) % 500 == 0
    if st == 3:
        return Fraction(ans['value']) % 5 == 0 and Fraction(p['old']) % 500 == 0
    if st == 4:
        return p['pct'] % 10 == 0 and Fraction(ans['money']) % 500 == 0
    return False


def check_friendly_cases(out):
    """The contract's two cases through the recompute itself: 15% of GBP 120 has the hint, 12% of GBP 379 does not."""
    if not friendly_expected({'stage': 1, 'params': {'pct': 15, 'base': 12000}}, {'money': Fraction(1800)}):
        out.append('the recompute says 15%% of GBP 120 is not friendly')
    if friendly_expected({'stage': 1, 'params': {'pct': 12, 'base': 37900}}, {'money': Fraction(4548)}):
        out.append('the recompute says 12%% of GBP 379 is friendly')
    if not friendly_expected({'stage': 1, 'params': {'pct': 20, 'base': 6000}}, {'money': Fraction(1200)}):
        out.append('the recompute says 20%% off GBP 60 is not friendly')


def val(a):                              # an expected answer: {'money': pence} or {'value': percent}
    return a.get('money') if 'money' in a else a.get('value')


def bval(a):                             # the bank's answer: {'pence': n} or {'value': v}
    return a['pence'] if 'pence' in a else a['value']


def check_question(q):
    errs = []
    tag = 's%d slot %d' % (q['stage'], q['slot'])
    try:
        ans, slips = expected(q)
    except (KeyError, ZeroDivisionError, TypeError) as e:
        return ['%s: params could not be read (%s)' % (tag, e)]
    a = q['answer']
    if 'money' in ans:
        if a.get('type') != 'money' or Fraction(a['pence']) != ans['money'] or ans['money'].denominator != 1:
            errs.append('%s: answer %s but the params give %s pence' % (tag, a, ans['money']))
    else:
        if a.get('type') != 'percent' or Fraction(str(a['value'])) != ans['value']:
            errs.append('%s: answer %s but the params give %s%%' % (tag, a, ans['value']))
    if (q['stage'] == 3) != (a.get('type') == 'percent'):
        errs.append('%s: only stage 3 has a percentage answer' % tag)
    # the slips: at least three; each positive, exact, plausible, not the answer, not another slip; and they are every candidate
    # that passes, kind for kind and value for value, in the stated order
    percent = 'value' in ans
    if len(q['slips']) < 3:
        errs.append('%s: %d named slips, fewer than three' % (tag, len(q['slips'])))
    seen = []
    p = q['params']
    for s in q['slips']:
        gv = Fraction(str(bval(s['answer'])))
        if gv <= 0:
            errs.append('%s: slip %s is %s, not positive' % (tag, s['kind'], gv))
        if gv == val(ans):
            errs.append('%s: slip %s has the value of the answer' % (tag, s['kind']))
        if gv in seen:
            errs.append('%s: slip %s has the value of another slip' % (tag, s['kind']))
        seen.append(gv)
        if (gv * 100 if percent else gv).denominator != 1:
            errs.append('%s: slip %s is %s, %s' % (tag, s['kind'], float(gv), 'not exact to two decimal places' if percent else 'not a whole number of pence'))
        if q['stage'] == 1 and gv >= p['base']:
            errs.append('%s: slip %s takes off %s, the price or more' % (tag, s['kind'], money(int(gv))))
        if q['stage'] == 3 and p['new'] < p['old'] and gv >= 100:
            errs.append('%s: slip %s says %s%% off a sale, 100%% or more' % (tag, s['kind'], float(gv)))
        if not s['line'] or len(s['line']) > 330:
            errs.append('%s: slip %s has no line, or a long one' % (tag, s['kind']))
    want = {k: val(v) for k, v in slips}
    for s in q['slips']:
        if s['kind'] in want and Fraction(str(bval(s['answer']))) != want[s['kind']]:
            errs.append('%s: slip %s is %s but the params give %s' % (tag, s['kind'], bval(s['answer']), want[s['kind']]))
    if [s['kind'] for s in q['slips']] != [k for k, _ in slips]:
        errs.append('%s: the slips are %s; the candidates that pass are %s' % (tag, [s['kind'] for s in q['slips']], [k for k, _ in slips]))
    # the stem carries the params' numbers
    st, stem = q['stage'], q['stem']
    if st == 1:
        need = [money(p['base']), '%d%%' % p['pct']]
    elif st == 2:
        need = [money(p['base']), '%d%%' % p['pct'], 'reduced by' if p['dir'] == 'dec' else 'goes up by']
    elif st == 3:
        need = [money(p['old']), money(p['new'])]
    elif st == 4:
        need = [money(p['newp']), '%d%%' % p['pct'], 'reduction' if p['dir'] == 'dec' else 'rise']
    else:
        need = [money(p['principal']), '%d%%' % p['rate'], '%d years' % p['years'],
                {'simple': 'simple interest', 'compound': 'compound interest', 'depreciation': 'falls by'}[p['kind']],
                "A shopkeeper's delivery van cost" if p['kind'] == 'depreciation' else 'A shopkeeper is saving for a trip to Las Vegas.']
        if p['kind'] != 'depreciation':
            need.append('interest does it earn' if p['qty'] == 'interest' else 'is in his Vegas fund')
        if p['kind'] != 'simple':
            need.append('nearest penny')
    for n in need:
        if n and n not in stem:
            errs.append('%s: the stem %r does not say %r' % (tag, stem[:70], n))
    # money of GBP 1,000 or more has its comma, wherever the bank writes it
    for what, text in [('stem', stem), ('why', q.get('why'))] + [('worked line', ln) for ln in q['worked']] + [('%s line' % s['kind'], s['line']) for s in q['slips']]:
        if bare(text):
            errs.append('%s: the %s writes %s without its thousands comma' % (tag, what, bare(text)))
    # the worked lines
    w = q['worked']
    if len(w) < 2 or any(not ln for ln in w):
        errs.append('%s: fewer than two worked lines' % tag)
    text = ' '.join(w)
    written = money(int(ans['money'])) if 'money' in ans else '%s%%' % (ans['value'].numerator if ans['value'].denominator == 1 else float(ans['value']))
    if written not in text:
        errs.append('%s: the answer %s is not written out in the worked lines' % (tag, written))
    if (st == 5) != (q['calc'] == 'calculator'):
        errs.append('%s: calc field %r' % (tag, q['calc']))
    if st == 5 and q['friendly']:
        errs.append('%s: a stage 5 question marked friendly' % tag)
    if q['friendly'] != friendly_expected(q, ans):
        errs.append('%s: friendly is %s, recomputed %s' % (tag, q['friendly'], friendly_expected(q, ans)))
    return errs


def label_of(ans, v):                    # how a value is written on a tag, from its recomputed value
    return money(int(v)) if 'money' in ans else ('%s%%' % (v.numerator if v.denominator == 1 else float(v)))


def data_val(ans, v):                    # what a tag's data-val holds: pence, or the percentage as the bank writes it
    return str(int(v)) if 'money' in ans else (str(v.numerator) if v.denominator == 1 else repr(float(v)))


def check_options(q, opts, tag):
    """Four options: distinct as shown and as data-val, exactly one the recomputed answer, the other three in the recomputed slip set,
    each labelled with its value; never 100% or more off a sale."""
    errs = []
    ans, slips = expected(q)
    key = data_val(ans, val(ans))
    by_val = {data_val(ans, val(v)): (k, val(v)) for k, v in slips}
    if len(opts) != 4:
        errs.append('%s: %d options, not four' % (tag, len(opts)))
    if len({o['label'] for o in opts}) != len(opts) or len({o['val'] for o in opts}) != len(opts):
        errs.append('%s: two options are the same: %s' % (tag, [o['label'] for o in opts]))
    rights = [o for o in opts if o['val'] == key]
    if len(rights) != 1:
        errs.append('%s: %d options are the answer %s (%s)' % (tag, len(rights), label_of(ans, val(ans)), [o['label'] for o in opts]))
    elif rights[0]['label'] != label_of(ans, val(ans)):
        errs.append('%s: the answer is shown as %r, not %r' % (tag, rights[0]['label'], label_of(ans, val(ans))))
    for o in opts:
        if o['val'] == key:
            continue
        if o['val'] not in by_val:
            errs.append('%s: the option %s is not one of the named mistakes %s' % (tag, o['label'], sorted(by_val)))
            continue
        kind, v = by_val[o['val']]
        if o['label'] != label_of(ans, v):
            errs.append('%s: the %s option is shown as %r, not %r' % (tag, kind, o['label'], label_of(ans, v)))
        if q['stage'] == 3 and q['params']['new'] < q['params']['old'] and v >= 100:
            errs.append('%s: a sale option of 100%% or more: %s' % (tag, o['label']))
    for o in opts:          # never 100% or more off a sale, whatever else is wrong with the option
        if q['stage'] == 3 and q['params']['new'] < q['params']['old'] and o['val'] not in by_val and o['val'] != key \
                and re.fullmatch(r'\d+(\.\d+)?', o['val']) and Fraction(o['val']) >= 100:
            errs.append('%s: a sale option of 100%% or more: %s' % (tag, o['label']))
    return errs


GEN_JS = """(args) => {
  const G = MaffsPercentagesMoney, out = [];
  function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  for (let st = 1; st <= 5; st++) for (let sl = 0; sl < G.SLOTS; sl++) for (let seed = 1; seed <= args.seeds; seed++) out.push(G.question(st, sl, rng(seed * 7919 + st * 31 + sl)));
  const sessions = [];
  for (let st = 1; st <= 5; st++) for (let s = 1; s <= args.runs; s++) {
    const a = IOS.session(st, s * 977 + 3), b = IOS.session(st, s * 977 + 3);
    sessions.push({ stage: st, qs: a, same: JSON.stringify(a) === JSON.stringify(b) });
  }
  const ex = [1, 2, 3, 4, 5].map(st => IOS.example(st).slot), exq = [1, 2, 3, 4, 5].map(st => IOS.example(st));
  // the draw: one question of each stage with the most slips, its options drawn 400 times
  const draws = [];
  for (let st = 1; st <= 5; st++) {
    let best = null;
    for (let sl = 1; sl < G.SLOTS; sl++) { const q = G.question(st, sl, rng(st * 101 + sl)); if (!best || q.slips.length > best.slips.length) best = q; }
    const seen = {}, at = [0, 0, 0, 0];
    for (let k = 0; k < 400; k++) {
      const o = IOS.optionsFor(best, IOS.makeRng(k * 2654435761 + 17));
      o.forEach((x, i) => { if (x.kind) seen[x.kind] = 1; else at[i]++; });
    }
    draws.push({ stage: st, slot: best.slot, kinds: best.slips.map(s => s.kind), seen: Object.keys(seen), at });
  }
  // the look (the start screen is up): each sticker's box in % of the picture; a price tag and an answer tag, for a drawn circle
  const f = document.querySelector('.shop-frame').getBoundingClientRect();
  const stickers = [...document.querySelectorAll('.signs .stk')].map(e => { const r = e.getBoundingClientRect();
    return { text: e.textContent, l: (r.left - f.left) / f.width * 100, r: (r.right - f.left) / f.width * 100, t: (r.top - f.top) / f.height * 100, b: (r.bottom - f.top) / f.height * 100 }; });
  const probe = document.createElement('div');
  probe.innerHTML = '<button class="opt">1</button><span class="ans-tag">1</span>';
  document.body.appendChild(probe);
  const pseudo = [...probe.children].map(e => [getComputedStyle(e, '::before').content, getComputedStyle(e, '::after').content, getComputedStyle(e).paddingLeft === getComputedStyle(e).paddingRight]);
  probe.remove();
  return { qs: out, sessions, ex, exq, draws, lines: IOS.LINES, look: { stickers, pseudo } };
}"""


def check_look(look, out):
    """The stickers on the window's glass, none on the door; the price tags and the answer tag plain (contract ITS-ON-SALE-FIXES, steps 5, 6)."""
    st = look['stickers']
    if len(st) != 4:
        out.append('the start picture has %d old-money stickers, not four' % len(st))
    for k in st:
        name = re.sub(r'\s+', ' ', k['text'])
        if k['r'] > DOOR_X[0] and k['l'] < DOOR_X[1]:
            out.append('the sticker %r is on the door (x %.1f-%.1f%% of the picture; the door is %d-%d%%)' % (name, k['l'], k['r'], DOOR_X[0], DOOR_X[1]))
        elif k['l'] < WINDOW[0] or k['t'] < WINDOW[1] or k['r'] > WINDOW[2] or k['b'] > WINDOW[3]:
            out.append('the sticker %r is not on the window\'s glass (x %.1f-%.1f%%, y %.1f-%.1f%%; the glass is x %d-%d%%, y %d-%d%%)' % (
                (name, k['l'], k['r'], k['t'], k['b'], WINDOW[0], WINDOW[2], WINDOW[1], WINDOW[3])))
    for i, a in enumerate(st):
        for b in st[i + 1:]:
            if a['l'] < b['r'] and b['l'] < a['r'] and a['t'] < b['b'] and b['t'] < a['b']:
                out.append('two stickers overlap: %r and %r' % (a['text'], b['text']))
    for i, (what, (before, after, even)) in enumerate(zip(('a price tag (.opt)', 'the answer tag (.ans-tag)'), look['pseudo'])):
        # SETTINGS-FIVE-2 (1 Jan 2027): the shop-front look draws the price tag's hole on the RIGHT, as an ::after, clear of the number
        # (padding on the right only); the old left-hand circle (a ::before, or left padding) stays gone, and the answer tag stays plain.
        hole = i == 0
        if before not in ('none', 'normal') or (after not in ('none', 'normal') and not hole):
            out.append('%s draws a circle (a ::before or ::after box: %s, %s)' % (what, before, after))
        if not even and not hole:
            out.append('%s keeps the left padding its circle needed' % what)

# One slot on screen by itself, every option picked in turn (preview again before each), and the right one with its text swapped.
PICK_JS = """([st, sl, seed]) => {
  const strip = el => { if (!el) return ''; const c = el.cloneNode(true); c.querySelectorAll('.katex-mathml').forEach(k => k.remove()); return c.textContent.replace(/\\s+/g, ''); };
  IOS.ui.preview(st, sl, seed);
  const q = IOS.ui.question(), res = { q, picks: [] };
  const opts = [...document.querySelectorAll('#opts .opt')].map(b => ({ val: b.dataset.val, label: b.textContent }));
  res.opts = opts;
  for (const o of opts) {
    IOS.ui.preview(st, sl, seed);
    const bs = [...document.querySelectorAll('#opts .opt')], key = IOS.ui.question().options.find(x => !x.kind).val;
    let swapped = false;
    if (o.val === key) {                 // the right price with a wrong one's text: marking must still read data-val
      const r = bs.find(b => b.dataset.val === key), w = bs.find(b => b.dataset.val !== key);
      const t = r.textContent; r.textContent = w.textContent; w.textContent = t; swapped = true;
    }
    const b = bs.find(x => x.dataset.val === o.val); b.click();
    const fb = document.querySelector('#feedback .fb');
    res.picks.push({ val: o.val, swapped, right: !!(fb && fb.classList.contains('done')), wrong: !!(fb && fb.classList.contains('wrong')),
      slip: fb ? fb.getAttribute('data-slip') : null, dealz: fb && fb.querySelector('.dealz') ? fb.querySelector('.dealz').textContent : '',
      line: strip(fb && fb.querySelector('.fb-line')), lineRaw: fb && fb.querySelector('.fb-line') ? fb.querySelector('.fb-line').textContent : '',
      worked: fb ? fb.querySelectorAll('.worked li').length : 0, ans: fb && fb.querySelector('.ans-tag') ? fb.querySelector('.ans-tag').textContent : null,
      score: IOS.ui.score(), state: IOS.ui.state() });
  }
  return res;
}"""


# ---------------------------------------------------------------- the page and module under Playwright
def open_page(pw, base, html, module, size, aa=False):
    br = pw.chromium.launch()
    touch = size[0] <= 600
    ctx = br.new_context(viewport={'width': size[0], 'height': size[1]}, has_touch=touch, is_mobile=touch)
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
    if aa:
        ctx.add_init_script("try { localStorage.setItem('mfg_accessible', 'true'); } catch (e) {}")
    page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
    ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
    ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
        status=200, content_type='text/html; charset=utf-8', body=html))
    ctx.route(lambda url: url.split('?')[0].endswith('/' + GEN_SRC), lambda route: route.fulfill(
        status=200, content_type='application/javascript; charset=utf-8', body=module))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
    page.wait_for_function('!!window.IOS && !!IOS.ui', timeout=10000)
    page.evaluate("""() => { window.__ev = []; window.__sub = [];
        window.mfg = (n, p) => { window.__ev.push([n, p]); };
        window.MaffsLeaderboard = window.MaffsLeaderboard || {};
        MaffsLeaderboard.submitScore = (g, l, s, n) => { window.__sub.push([g, l, s, n]); return Promise.resolve(); }; }""")
    return br, page, errors


def norm(s):
    """Text as compared: no spaces, and the minus sign as a hyphen (KaTeX is not served here, so the page's plain fallback draws
    the TeX minus as '-' where the bank writes '−')."""
    return re.sub(r'\s+', '', s).replace('\u2212', '-')


def check_engine(page, out):
    data = page.evaluate(GEN_JS, {'seeds': SEEDS, 'runs': RUNS})
    info = {}
    check_friendly_cases(out)
    qs = data['qs']
    stems = {}
    bad = 0
    slipn = {}
    for q in qs:
        stems.setdefault(q['stage'], set()).add(q['stem'])
        slipn.setdefault(q['stage'], []).append(len(q['slips']))
        for e in check_question(q):
            bad += 1
            if bad <= 8:
                out.append(e)
    if bad > 8:
        out.append('... and %d more findings in the questions' % (bad - 8))
    for st in range(1, 6):
        info[st] = len(stems[st])
        if len(stems[st]) < 30:
            out.append('stage %d: only %d distinct questions over %d seeds a slot' % (st, len(stems[st]), SEEDS))
    info['slips'] = {st: '%d-%d' % (min(v), max(v)) for st, v in slipn.items()}
    # the lines: the page's pools are the contract's, word for word
    L = data['lines']
    if L.get('OFFER') != OFFER or L.get('OFFER_S3') != OFFER_S3 or L.get('OFFER_S5') != OFFER_S5 or L.get('RIGHT') != RIGHT or L.get('WRONG') != WRONG:
        out.append("Mr Dealz's lines on the page are not the contract's, word for word")
    # sessions and their options
    obad = 0
    for s in data['sessions']:
        sl = [q['slot'] for q in s['qs']]
        st = s['stage']
        if st == 5:                      # the scientific stage: 10 of slots 1 to 11, one left out
            if len(sl) != 10 or sl != sorted(sl) or len(set(sl)) != 10 or 0 in sl or max(sl) > 11:
                out.append('stage %d session slots %s: want 10 distinct, ascending, within 1-11, never 0' % (st, sl))
                break
        else:                            # a non-calculator stage: 10 questions, easiest first, every one friendly as recomputed here
            if len(sl) != 10 or sl != sorted(sl) or 0 in sl or max(sl) > 11:
                out.append('stage %d session slots %s: want 10, ascending, within 1-11, never 0' % (st, sl))
                break
            hard = [q for q in s['qs'] if not friendly_expected(q, expected(q)[0])]
            if hard:
                out.append('stage %d (non-calculator): a run holds a question that is not friendly (slot %d: %r)' % (st, hard[0]['slot'], hard[0]['stem'][:70]))
                break
            if len({(q['slot'], repr(sorted(q['params'].items()))) for q in s['qs']}) != 10:
                out.append('stage %d: one slot asked twice on the same numbers in one session' % st)
                break
        if len({q['stem'] for q in s['qs']}) != 10:
            out.append('stage %d: a repeated question in one session' % s['stage'])
            break
        if not s['same']:
            out.append('stage %d: the same seed gave two different sessions (the options are not drawn with the session\'s rng)' % s['stage'])
            break
        for q in s['qs']:
            for e in check_options(q, q.get('options') or [], 'session s%d slot %d' % (q['stage'], q['slot'])):
                obad += 1
                if obad <= 6:
                    out.append(e)
    if obad > 6:
        out.append('... and %d more findings in the options' % (obad - 6))
    if data['ex'] != [0] * 5:
        out.append('the worked examples are not slot 0: %s' % data['ex'])
    for st in range(1, 5):               # a non-calculator stage's worked example is a pen-and-paper question too
        if not friendly_expected(data['exq'][st - 1], expected(data['exq'][st - 1])[0]):
            out.append('stage %d: the worked example is not a friendly question' % st)
    check_look(data['look'], out)
    for d in data['draws']:
        if sorted(d['seen']) != sorted(d['kinds']):
            out.append('stage %d slot %d: over 400 draws the options never offered %s' % (d['stage'], d['slot'], sorted(set(d['kinds']) - set(d['seen']))))
        if min(d['at']) == 0:
            out.append('stage %d slot %d: over 400 draws the answer never stood in every place %s' % (d['stage'], d['slot'], d['at']))
    # every option of every slot picked in the page
    picks = 0
    pbad = 0
    for st in range(1, 6):
        for sl in range(0, 12):
            r = page.evaluate(PICK_JS, [st, sl, 3 + sl])
            q = r['q']
            ans, slips = expected(q)
            key = data_val(ans, val(ans))
            by_val = {data_val(ans, val(v)): k for k, v in slips}
            lines = {s['kind']: s['line'] for s in q['slips']}
            errs = check_options(q, r['opts'], 'preview s%d slot %d' % (st, sl))
            for p in r['picks']:
                picks += 1
                where = 'preview s%d slot %d option %s' % (st, sl, p['val'])
                if p['val'] == key:
                    if not p['right'] or p['wrong']:
                        errs.append('%s: the right price%s was not marked right (marked by the shown text, not data-val?)' % (where, ' with its text swapped' if p['swapped'] else ''))
                        continue
                    said = p['dealz'].replace('Mr Dealz:', '').strip()
                    if said not in RIGHT:
                        errs.append('%s: a right answer says %r, not a RIGHT line' % (where, said[:60]))
                    if not p['lineRaw'].startswith('Correct.') or norm(p['line']) != 'Correct.' + norm(q['why']):
                        errs.append('%s: a right answer does not show "Correct." and the why: %r' % (where, p['lineRaw'][:80]))
                    if p['score'] != 1:
                        errs.append('%s: the right answer scored %s' % (where, p['score']))
                else:
                    kind = by_val.get(p['val'])
                    if not p['wrong'] or p['right']:
                        errs.append('%s: a wrong price was not marked wrong' % where)
                        continue
                    said = p['dealz'].replace('Mr Dealz:', '').strip()
                    if said not in WRONG:
                        errs.append('%s: a wrong answer says %r, not a WRONG line' % (where, said[:60]))
                    if p['slip'] != kind:
                        errs.append('%s: the feedback names the slip %r; the price is the %r mistake' % (where, p['slip'], kind))
                    elif norm(p['line']) != norm(lines.get(kind, '')):
                        errs.append('%s: the feedback line %r is not the %s line %r' % (where, p['lineRaw'][:60], kind, lines.get(kind, '')[:60]))
                    if p['worked'] != len(q['worked']):
                        errs.append('%s: %d worked lines shown, the question has %d' % (where, p['worked'], len(q['worked'])))
                    if p['ans'] != label_of(ans, val(ans)):
                        errs.append('%s: the right answer shown is %r, not %r' % (where, p['ans'], label_of(ans, val(ans))))
                    if p['score'] != 0:
                        errs.append('%s: a wrong answer scored %s' % (where, p['score']))
            for e in errs:
                pbad += 1
                if pbad <= 8:
                    out.append(e)
    if pbad > 8:
        out.append('... and %d more findings in the picks' % (pbad - 8))
    info['picks'] = picks
    return info


# ---------------------------------------------------------------- the page as written: the picture, the posters' words, nothing drawn of Mr Dealz
def webp_size(b):
    """(width, height) from a WebP file's header (VP8, VP8L or VP8X), read here."""
    if b[:4] != b'RIFF' or b[8:12] != b'WEBP':
        return None
    c = b[12:16]
    if c == b'VP8 ':
        w, h = struct.unpack('<HH', b[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if c == b'VP8L':
        n = int.from_bytes(b[21:25], 'little')
        return (n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1
    if c == b'VP8X':
        return int.from_bytes(b[24:27], 'little') + 1, int.from_bytes(b[27:30], 'little') + 1
    return None


def check_static(html, art, out):
    tags = re.findall(r'<img\b[^>]*>', html, re.I)
    if len(tags) != 1:
        out.append('the page has %d img tags; the start picture is the only picture' % len(tags))
    t = tags[0] if tags else ''
    for attr, want in (('class', 'start-art'), ('src', 'assets/start.webp'), ('width', '1600'), ('height', '873'), ('alt', ALT)):
        m = re.search(r'\b%s="([^"]*)"' % attr, t)
        if not m or m.group(1) != want:
            out.append('the start picture\'s %s is %r, not %r' % (attr, m.group(1) if m else None, want[:60]))
    # SETTINGS-FIVE-2 (1 Jan 2027): the shop-front wall is one decorative inline drawing, <div class="scene" aria-hidden="true">, fixed behind the page;
    # it is the only svg allowed, and only inside that block.
    html = re.sub(r'<div class="scene" aria-hidden="true">.*?</svg></div>', '', html, count=1, flags=re.S)
    if re.search(r'<svg\b|createElement\(\s*[\'"](img|svg|canvas|picture)|new Image\(|<canvas\b|<picture\b', html, re.I):
        out.append('the page draws a picture other than the start picture (svg, canvas or an image made in script)')
    menu = html[html.find('id="menu"'):html.find('id="example"')]
    if not re.search(r'<img class="start-art"[^>]*>\s*<div class="signs" aria-hidden="true">', menu):
        out.append('the posters\' words are not one aria-hidden layer straight after the start picture')
    layer = re.search(r'<div class="signs" aria-hidden="true">(.*?)\n      </div>', menu, re.S)
    text = re.sub(r'<br>', ' ', layer.group(1)) if layer else ''
    words = re.sub(r'<[^>]+>', ' ', text)
    for w in SIGNS:
        if w not in words:
            out.append('the posters\' layer does not say %r' % w)
    if art is None:
        out.append('games/its-on-sale/assets/start.webp is missing')
    else:
        if hashlib.sha256(art).hexdigest() != ART_SHA256:
            out.append('start.webp is not the committed picture (sha256 %s)' % hashlib.sha256(art).hexdigest()[:16])
        if webp_size(art) != (1600, 873):
            out.append('start.webp is %s, not 1600 x 873' % (webp_size(art),))
    others = [f for f in os.listdir(os.path.dirname(ART)) if f != 'start.webp'] if os.path.isdir(os.path.dirname(ART)) else []
    if others:
        out.append('games/its-on-sale/assets/ holds more than the start picture: %s' % others)
    for need in ('Mr Dealz has done the sums. Probably.', 'His Vegas fund and his van'):
        if need not in html:
            out.append('the start screen does not say %r' % need)


# ---------------------------------------------------------------- the page played
def play_stage(page, st, size, out, nq, played5=False):
    w, h = size
    fold = h - 40
    where = '%dx%d stage %d' % (w, h, st)
    page.evaluate('window.__ev = []; window.__sub = []')
    page.evaluate('IOS.ui.start(%d, false)' % st)
    page.wait_for_timeout(150)
    ex = page.evaluate("IOS.example(%d)" % st)
    steps = 0
    while page.evaluate("document.getElementById('example').classList.contains('active')") and steps < 12:
        shown = page.evaluate("document.querySelectorAll('#exSteps li').length")
        if shown != steps + 1:
            out.append('%s: the worked example shows %d lines at step %d' % (where, shown, steps + 1))
        if page.evaluate("window.__ev.length") != 0:
            out.append('%s: the worked example logged an event: %s' % (where, page.evaluate('window.__ev')))
        page.evaluate("document.getElementById('exNext').click()")
        page.wait_for_timeout(60)
        steps += 1
    if steps != len(ex['worked']):
        out.append('%s: the worked example took %d presses for %d lines' % (where, steps, len(ex['worked'])))
    page.wait_for_function("IOS.ui.state() === 'asking'", timeout=8000)
    badge = page.evaluate("document.getElementById('calcBadge').textContent.trim()")
    if badge != BADGE[st]:
        out.append('%s: the header badge reads %r, not %r' % (where, badge, BADGE[st]))
    menu_badge = page.evaluate("(document.querySelector('#stageList [data-stage=\"%d\"] .calc-badge') || {}).textContent" % st)
    if (menu_badge or '').strip() != BADGE[st]:
        out.append('%s: the stage\'s badge on the start screen reads %r, not %r' % (where, menu_badge, BADGE[st]))
    if st == 5 and not page.evaluate('IOS.ui.calcMounted()'):
        out.append('%s: no calculator behind its toggle' % where)
    if st < 5 and not played5 and page.evaluate('IOS.ui.calcMounted()'):
        out.append('%s: a calculator is mounted in a non-calculator stage' % where)
    expect = 0
    marked = 0
    prev_offer = None
    for qn in range(nq):
        page.wait_for_function("IOS.ui.state() === 'asking'", timeout=8000)
        page.wait_for_timeout(120)
        q = page.evaluate('IOS.ui.question()')
        info = page.evaluate("""() => { const vis = x => x && x.offsetParent;
            const opts = [...document.querySelectorAll('#opts .opt')].filter(vis);
            const offer = document.getElementById('offer'), note = document.getElementById('tryNote');
            const tog = document.querySelector('#calc .maffs-calc-toggle');
            const r = e => e.getBoundingClientRect();
            return { n: opts.length, last: Math.max(...opts.map(x => r(x).bottom)), right: Math.max(...opts.map(x => r(x).right)),
                     offer: vis(offer) ? offer.textContent : null, offerBottom: vis(offer) ? r(offer).bottom : null,
                     vals: opts.map(x => ({ val: x.dataset.val, label: x.textContent })),
                     sw: document.documentElement.scrollWidth, iw: innerWidth, note: !!vis(note),
                     tog: !!vis(tog), togOpen: !!document.querySelector('#calc .maffs-calc-toggle.open'),
                     calcOn: [...document.querySelectorAll('.maffs-calc-toggle, .maffs-calc, .maffs-calc-key')].some(vis),
                     friendly: (IOS.ui.question() || {}).friendly }; }""")
        if info['n'] != 4:
            out.append('%s q%d: %d prices on screen, not four' % (where, qn, info['n']))
        if info['last'] > fold + 0.5:
            out.append('%s q%d: the four prices end at %d, below the fold (%d)' % (where, qn, info['last'], fold))
        said = (info['offer'] or '').replace('Mr Dealz:', '').strip()
        if said not in offer_pool(st):
            out.append('%s q%d: the offer line %r is not from stage %d\'s pool' % (where, qn, said[:60], st))
        if said and said == prev_offer:
            out.append('%s q%d: the same offer line twice in a row' % (where, qn))
        prev_offer = said
        if info['offerBottom'] is None or info['offerBottom'] > fold + 0.5:
            out.append('%s q%d: the offer line is not above the fold' % (where, qn))
        if info['sw'] > info['iw'] or info['right'] > info['iw'] + 0.5:
            out.append('%s q%d: sideways scroll or a price off the screen' % (where, qn))
        for e in check_options(q, info['vals'], '%s q%d' % (where, qn)):
            out.append(e)
        if info['note'] != bool(q['friendly'] and q['calc'] == 'optional'):
            out.append('%s q%d: the "try it with pen and paper" note shows %s for friendly=%s' % (where, qn, info['note'], q['friendly']))
        if st < 5:                       # non-calculator: no calculator on the screen, and a pen-and-paper question
            if info['calcOn']:
                out.append('%s q%d: a calculator is on the screen in a non-calculator stage' % (where, qn))
            if not friendly_expected(q, expected(q)[0]):
                out.append('%s q%d: a question that is not friendly in a non-calculator stage: %r' % (where, qn, q['stem'][:70]))
        elif not info['tog'] or info['togOpen']:
            out.append('%s q%d: the calculator toggle is %s' % (where, qn, 'open' if info['togOpen'] else 'not on the screen'))
        if st == 5 and qn == 0 and info['tog']:      # the toggle opens the scientific calculator: its power key, and 20000 x 0.8^3 = 10240
            page.evaluate("document.querySelector('#calc .maffs-calc-toggle').click()")
            page.wait_for_timeout(200)
            res = page.evaluate("""() => { const k = t => [...document.querySelectorAll('#calc .maffs-calc-key')].find(x => x.offsetParent && x.textContent.trim() === t);
                if (!k('x\u02b8')) return 'no power key';
                for (const t of ['2','0','0','0','0','\u00d7','0','.','8','x\u02b8','3','=']) { const b = k(t); if (!b) return 'no key ' + t; b.click(); }
                return document.querySelector('#calc .maffs-calc-result').textContent.trim(); }""")
            if res != '10240':
                out.append('%s: the scientific calculator gave %r for 20000 x 0.8^3, not 10240 (no power key: the basic panel?)' % (where, res))
            page.evaluate("document.querySelector('#calc .maffs-calc-toggle').click()")
            page.wait_for_timeout(150)
        right = qn not in (1, 2)
        page.evaluate('(r) => IOS.ui.answer(r)', right)
        page.wait_for_timeout(200)
        marked += 1
        if right:
            expect += 1
        if int(page.inner_text('#hudScore')) != expect:
            out.append('%s q%d: score shows %s, expected %d' % (where, qn, page.inner_text('#hudScore'), expect))
        fb = page.evaluate("""() => { const n = document.querySelector('.maffs-next, #nextBtn'), d = document.querySelector('#feedback .dealz');
            return { next: n ? n.getBoundingClientRect().bottom : null, dealz: d ? d.textContent : '', right: !!document.querySelector('.fb.done'),
                     panel: document.querySelector('.fb') ? document.querySelector('.fb').textContent : '',
                     sw: document.documentElement.scrollWidth, iw: innerWidth }; }""")
        if fb['next'] is None or fb['next'] > fold + 0.5:
            out.append('%s q%d: Next is %s, below the fold (%d)' % (where, qn, fb['next'], fold))
        if fb['right'] != right:
            out.append('%s q%d: the feedback says %s' % (where, qn, 'right' if fb['right'] else 'not right'))
        if fb['dealz'].replace('Mr Dealz:', '').strip() not in (RIGHT if right else WRONG):
            out.append('%s q%d: Mr Dealz says %r after a %s answer' % (where, qn, fb['dealz'][:60], 'right' if right else 'wrong'))
        if 'How it goes' not in fb['panel']:
            out.append('%s q%d: the answer showed no worked lines' % (where, qn))
        if fb['sw'] > fb['iw']:
            out.append('%s q%d: sideways scroll after marking' % (where, qn))
        shown = page.evaluate("document.getElementById('qcard').innerText")
        if bare(shown) or any(bare(v['label']) for v in info['vals']):
            out.append('%s q%d: the screen writes %s without its thousands comma' % (where, qn, bare(shown) or [v['label'] for v in info['vals']]))
        page.evaluate('IOS.ui.next()')
        page.wait_for_timeout(100)
    if nq == 10:
        page.wait_for_function("document.getElementById('results').classList.contains('active')", timeout=8000)
        sub = page.evaluate('window.__sub')
        comp = [p for n, p in page.evaluate('window.__ev') if n == 'game_completed']
        if len(sub) != 1 or sub[0][0] != SLUG or sub[0][1] != BOARD[st] or sub[0][2] != expect or sub[0][3] != marked:
            out.append('%s: the leaderboard got %s, the score was %d of %d answers on %s' % (where, sub, expect, marked, BOARD[st]))
        if len(comp) != 1 or comp[0].get('score') != expect or comp[0].get('level') != 'gcse' or comp[0].get('mode') != BOARD[st]:
            out.append('%s: game_completed says %s, the score was %d' % (where, comp, expect))
        if int(page.inner_text('#resScore')) != expect:
            out.append('%s: the results screen shows %s, not %d' % (where, page.inner_text('#resScore'), expect))
        nxt = page.evaluate("(() => { const b = document.getElementById('nextStageBtn'); return b.offsetParent ? b.textContent.trim() : null; })()")
        if (st < 5 and nxt != 'Next: Stage %d' % (st + 1)) or (st == 5 and nxt):
            out.append('%s: the "next stage" button reads %r' % (where, nxt))
        allowed = {'game_slug', 'level', 'mode', 'question_index', 'correct', 'question_text'}
        qa = [p for n, p in page.evaluate('window.__ev') if n == 'question_answered']
        if len(qa) != marked:
            out.append('%s: %d question_answered events for %d questions' % (where, len(qa), marked))
        for p in qa:
            if set(p) - allowed:
                out.append('question_answered carries a field outside the existing events: %s' % sorted(set(p) - allowed))
                break
        page.evaluate("document.getElementById('menuBtn').click()")


def size_unit(size):
    return '%s %dx%d' % ('full' if size in FULL else 'first', size[0], size[1])


def check_pages(base, html, module, sizes, out, stages=range(1, 6), unit=None):
    from playwright.sync_api import sync_playwright
    unit = unit or (lambda uid: contextlib.nullcontext())
    with sync_playwright() as pw:
        for size in sizes:
            with unit(size_unit(size)):
                br, page, errs = open_page(pw, base, html, module, size)
                try:
                    for st in sorted(stages):          # stage 5 last, so stages 1-4 are seen before any calculator is mounted
                        play_stage(page, st, size, out, 10 if size in FULL else 3)
                except Exception as e:  # noqa: BLE001
                    out.append('play at %dx%d threw: %s' % (size[0], size[1], str(e).splitlines()[0][:220]))
                out.extend('page error at %dx%d: %s' % (size[0], size[1], e) for e in errs if 'production host' not in e)
                br.close()


def check(html, module, out, engine=True, sizes=(), stages=range(1, 6), shard=None, art=None):
    """shard: time each piece as its work unit ("engine", "full 390x844", "first WxH"); the self-test passes none."""
    from playwright.sync_api import sync_playwright
    unit = shard.unit if shard is not None else (lambda uid: contextlib.nullcontext())
    proc, base = bc.start_stub_server()
    info = {}
    try:
        if engine:
            with unit('engine'), sync_playwright() as pw:
                check_static(html, art if art is not None else read_art(), out)
                br, page, errs = open_page(pw, base, html, module, (1280, 800))
                try:
                    info.update(check_engine(page, out))
                except Exception as e:  # noqa: BLE001
                    out.append('the engine checks threw: %s' % str(e).splitlines()[0][:200])
                out.extend('page error: ' + e for e in errs)
                br.close()
        if sizes:
            check_pages(base, html, module, sizes, out, stages, unit=unit)
    finally:
        proc.terminate()
    return info


def read_art():
    try:
        with open(ART, 'rb') as f:
            return f.read()
    except OSError:
        return None


# Each plant: (what, file ('module' or 'page'), [(old, new)], kind ('engine', 'play': stages 1 and 3 played, or 'play5': stage 5
# played), pattern its finding must match).
PLANTS = [
    ('a wrong new price (a reduction worked as a rise)', 'module',
     [("var N = dec_ ? B - m.x : B + m.x;", "var N = B + m.x;")], 'engine', r'answer .* but the params give'),
    ('a reverse percentage worked the wrong way round (a reduction treated as a rise)', 'module',
     [("k = dec_ ? 100 - p : 100 + p, N = O / 100 * k", "k = 100 + p, N = O / 100 * k")], 'engine', r'(answer .* but the params give|does not say)'),
    ('a slip with a wrong value (compound for simple interest, a penny out)', 'module',
     [("['compound_for_simple', qty === 'interest' ? cv - P : cv, 1,", "['compound_for_simple', (qty === 'interest' ? cv - P : cv) + 1, 1,")], 'engine', r'slip compound_for_simple is .* but the params give'),
    ('two equal slips (a kept value not remembered)', 'module',
     [("      seen.push(v);\n", "")], 'engine', r'has the value of another slip'),
    ('a slip equal to the answer (the answer not excluded)', 'module',
     [("var out = [], seen = [key], i, c, v;", "var out = [], seen = [], i, c, v;")], 'engine', r'has the value of the answer'),
    ('a money slip that is not whole pence (the exactness rule dropped)', 'module',
     [("      if (c[1] % c[2] !== 0) continue;\n", "")], 'engine', r's[1-4] slot \d+: slip \w+ is [\d.]+, not a whole number of pence'),
    # contract ITS-ON-SALE-GAME (1 Dec 2026): every passing slip, and rule (iv)
    ('a slip of 100% or more on a sale (rule iv dropped in stage 3)', 'module',
     [("dec_ ? 10000 : undefined);", "undefined);")], 'engine', r"(says \d+(\.\d+)?% off a sale, 100% or more|a sale option of 100% or more)"),
    ('an amount off of the price or more (rule iv dropped in stage 1)', 'module',
     [("slips: keepSlips(cands, m.x, 'pence', B),", "slips: keepSlips(cands, m.x, 'pence'),")], 'engine', r'takes off .*, the price or more'),
    ('a question with two slips (25% off £300 or £400, the price not picked again)', 'module',
     [("} while (slips.length < 3 && ++tries < 100);", "} while (false);")], 'engine', r's3 slot 2: 2 named slips, fewer than three'),
    ('a passing candidate missing from the set (the first three kept)', 'module',
     [("for (i = 0; i < cands.length; i++) {", "for (i = 0; i < cands.length && out.length < 3; i++) {")], 'engine', r'the candidates that pass are'),
    ('an option that equals another (one slip offered twice)', 'page',
     [("var three = shuffled(rng, q.slips).slice(0, OPTIONS - 1);", "var three = shuffled(rng, q.slips).slice(0, OPTIONS - 2); three.push(three[0]);")], 'engine', r'two options are the same'),
    ('a wrong option not in the slip set (a penny or a percent out)', 'page',
     [("return { val: valOf(q, s.answer), label: labelOf(q, s.answer), kind: s.kind };",
       "var a = q.answer.type === 'money' ? { pence: s.answer.pence + 1 } : { value: s.answer.value + 1 }; return { val: valOf(q, a), label: labelOf(q, a), kind: s.kind };")],
     'engine', r'is not one of the named mistakes'),
    ('the right answer missing from the options (four slips offered)', 'page',
     [("var three = shuffled(rng, q.slips).slice(0, OPTIONS - 1);", "var three = shuffled(rng, q.slips).slice(0, OPTIONS);"),
      ("var opts = [{ val: valOf(q, q.answer), label: labelOf(q, q.answer), kind: null }].concat(", "var opts = [].concat(")],
     'engine', r'0 options are the answer'),
    ('a stage 3 sale option of 100% or more (rule iv dropped, the options unchecked)', 'module',
     [("dec_ ? 10000 : undefined);", "undefined);")], 'engine', r'a sale option of 100% or more'),
    ('marking by the shown text, not data-val', 'page',
     [("var val = btn.dataset.val, ok = val === valOf(Q, Q.answer), fb = $('feedback');",
       "var val = btn.dataset.val, ok = btn.textContent === labelOf(Q, Q.answer), fb = $('feedback');")], 'engine', r'not marked right'),
    ('a wrong option given another slip\'s line', 'page',
     [("for (var i = 0; i < Q.slips.length; i++) if (valOf(Q, Q.slips[i].answer) === val) return Q.slips[i];",
       "for (var i = 0; i < Q.slips.length; i++) if (valOf(Q, Q.slips[i].answer) === val) return Q.slips[(i + 1) % Q.slips.length];")], 'engine', r'names the slip'),
    ('a RIGHT line changed (not the contract\'s words)', 'page',
     [("'Blast. Right again. You\\'re worse for business than the internet.'", "'Blast. Right again.'")], 'engine', r"not the contract's, word for word"),
    ('the options not drawn with the session\'s rng', 'page',
     [("qs.forEach(function (q) { q.options = optionsFor(q, rng); });", "qs.forEach(function (q) { q.options = optionsFor(q, Math.random); });")], 'engine', r'same seed gave two different sessions'),
    ('the worked example dealt among the questions (slot 0 included)', 'page',
     [("for (i = 1; i < G.SLOTS; i++) slots.push(i);", "for (i = 0; i < G.SLOTS; i++) slots.push(i);")], 'engine', r'session slots'),
    ('a picture of Mr Dealz (a second img)', 'page',
     [('<div class="dealz" id="offer"></div>', '<img src="assets/dealz.webp" alt="Mr Dealz"><div class="dealz" id="offer"></div>')], 'engine', r'img tags'),
    ('the posters\' words read aloud (not aria-hidden)', 'page',
     [('<div class="signs" aria-hidden="true">', '<div class="signs">')], 'engine', r'aria-hidden'),
    ('a wrong answer scoring (the page)', 'page',
     [("marked++; if (ok) { rightCount++; score++; }", "marked++; score++; if (ok) { rightCount++; }")], 'play', r'(score shows|the leaderboard got|game_completed says)'),
    ('the friendly rule too strict (15% no longer built from 10% and 5%)', 'module',
     [("return pct % step === 0 && base % 500 === 0;", "return [10, 25, 50].indexOf(pct) >= 0 && base % 500 === 0;")], 'engine', r'friendly is'),
    ('the friendly rule too loose (12% of an awkward amount counted)', 'module',
     [("return pct % step === 0 && base % 500 === 0;", "return pct % 1 === 0;")], 'engine', r'friendly is'),
    ('no calculator in stage 5 (never mounted)', 'page',
     [("if (sci && !calc && window.MaffsCalc) calc = MaffsCalc.mount(", "if (false) calc = MaffsCalc.mount(")], 'play5', r'(no calculator|toggle is not on the screen)'),
    # The old plant "the calculator note on every item" is gone (ITS-ON-SALE-FIXES): every question of a stage 1-4 run is friendly now,
    # so it changed nothing on the screen. Its opposite is planted: the note missing from a pen-and-paper question.
    ('the pen-and-paper note missing from a friendly question', 'page',
     [("$('tryNote').hidden = !(Q.calc === 'optional' && Q.friendly);", "$('tryNote').hidden = true;")], 'play', r'note shows'),
    # contract ITS-ON-SALE-FIXES (2 Dec 2026), step 8
    ('stage 5 mounted with the basic panel (no power key)', 'page',
     [("calc = MaffsCalc.mount($('calc'), { keys: 'scientific', dock: $('qcard') });", "calc = MaffsCalc.mount($('calc'), { dock: $('qcard') });")], 'play5', r'no power key'),
    ('a calculator slot in a stage 1-4 run (the friendly rule not asked)', 'page',
     [("penOnly = STAGES[stage].calc === 'not allowed', slots", "penOnly = false, slots")], 'engine', r'a run holds a question that is not friendly'),
    ('a calculator on the screen in stage 1 (mounted in every stage)', 'page',
     [("var sci = STAGES[stage].calc === 'scientific';", "var sci = true;")], 'play', r'(a calculator is on the screen|a calculator is mounted) in a non-calculator stage'),
    ('money of a thousand pounds or more without its comma (the bank)', 'module',
     [("return '£' + whole.replace(/\\B(?=(\\d{3})+$)/g, ',') + (dot < 0 ? '' : s.slice(dot));", "return '£' + s;")], 'engine', r'without its thousands comma'),
    ('a price tag of a thousand pounds or more without its comma (the page)', 'page',
     [("return '£' + whole.replace(/\\B(?=(\\d{3})+$)/g, ',') + (dot < 0 ? '' : s.slice(dot));", "return '£' + s;")], 'engine', r"is shown as '£\d{4,}"),
    ('a sticker back on the door', 'page',
     [(".stk.k1{left:57.2%;top:23.6%;", ".stk.k1{left:79.4%;top:27%;")], 'engine', r'is on the door'),
    ('a sticker off the glass (on the fascia)', 'page',
     [(".stk.k2{left:42.6%;top:23.5%;", ".stk.k2{left:42.6%;top:8%;")], 'engine', r"is not on the window's glass"),
    ('the radio circle back on the price tags', 'page',
     [(".opt:hover:not(:disabled)", '.opt::before{content:"";position:absolute;left:.55rem;top:50%;width:.6rem;height:.6rem;border-radius:50%;border:2px solid var(--tag-edge)}\n.opt:hover:not(:disabled)')],
     'engine', r'a price tag \(\.opt\) draws a circle'),
    ('the new offer line reworded', 'page',
     [("'Quick, before the queue builds up. (There is no queue.)'", "'Quick, before the queue builds up.'")], 'engine', r"not the contract's, word for word"),
    ('the four prices pushed below the fold (a tall offer line)', 'page',
     [(".dealz{font-size:.9rem;", ".dealz{min-height:900px;font-size:.9rem;")], 'play', r'below the fold'),
    # contract CORRECT-OPENER (3 Dec 2026)
    ('a right answer that opens with "Yes."', 'page',
     [("'<div class=\"fb-line\">Correct. ' + renderLine(Q.why)", "'<div class=\"fb-line\">Yes. ' + renderLine(Q.why)")], 'engine',
     r'a right answer does not show "Correct\." and the why'),
]


# Each plant is a work unit of its own (contract SHARD), dealt into CI parts by its time.
def selftest(html, module, plants=None, shard=None):
    ok = True
    for what, which, edits, kind, want in (PLANTS if plants is None else plants):
        with (shard.unit('plant: ' + what) if shard is not None else contextlib.nullcontext()):
            ok = plant_one(html, module, what, which, edits, kind, want) and ok
    return ok


def plant_one(html, module, what, which, edits, kind, want):
    src = module if which == 'module' else html
    for old, new in edits:
        if src.count(old) != 1:
            print('  self-test %-84s *** CANNOT PLANT ***' % what)
            return False
        src = src.replace(old, new)
    got = []
    h2, m2 = (html, src) if which == 'module' else (src, module)
    check(h2, m2, got, engine=kind == 'engine', sizes=[(390, 844)] if kind != 'engine' else [], stages=(5,) if kind == 'play5' else (1, 3))
    hit = [g for g in got if re.search(want, g)]
    print('  self-test %-84s %s' % (what, ('caught: ' + hit[0][:80]) if hit else '*** MISSED ***' + (' (other: %s)' % got[0][:80] if got else '')))
    return bool(hit)


def main():
    ap = argparse.ArgumentParser()
    bc.shard_args(ap)
    args = ap.parse_args()
    shard = bc.Shard(__file__, args)
    mine = shard.pick(['engine'] + [size_unit(size) for size in SIZES] + ['plant: ' + p[0] for p in PLANTS])
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    html = open(GAME, encoding='utf-8').read()
    module = open(MODULE, encoding='utf-8').read()
    out = []
    sizes = [size for size in SIZES if size_unit(size) in mine]
    info = {}
    if 'engine' in mine or sizes:
        info = check(html, module, out, engine='engine' in mine, sizes=sizes, shard=shard)
    if info:
        print('%s: distinct questions a stage over %d seeds a slot: %s; slips a question by stage: %s; options picked in the page: %s' % (
            SLUG, SEEDS, {k: v for k, v in info.items() if isinstance(k, int)}, info.get('slips'), info.get('picks')))
    if sizes:
        print('%s: every stage played at %s' % (SLUG, ', '.join('%dx%d' % s for s in sizes)))
    ok = selftest(html, module, [p for p in PLANTS if 'plant: ' + p[0] in mine], shard)
    for f in out[:60]:
        print('FAIL  ' + f)
    if len(out) > 60:
        print('FAIL  ... and %d more' % (len(out) - 60))
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if out or not ok else 'PASS')
    return 1 if out or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
