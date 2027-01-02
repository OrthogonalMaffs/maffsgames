#!/usr/bin/env python3
# ci-shards: Venn Diagrams AGAIN? (the 336 items of MaffsHcfLcm.venn(1..7) read in Chromium and held to their SHA-256; every region, HCF, LCM, answer, power and slip worked out again with this script's own factorising, gcd and lcm, never the module's; the small and bigger ranges, the share at different powers and the coprime limit; Stage 7's values at most 999,999,999; the rules in play: any tile in any part, pairs made by the student, keys 1 to 3, the route's steps in order, Stage 6's filled Venn and no scratch pad, Stage 7's taps and value step, each stage's badge and only its calculator; every stage played to the end; for every item, right and wrong: the answer controls, the feedback and Next above the fold, each slip's own line, the working, every tile inside its part, at 375x667, 1366x768 and 1280x720, normal and Aa; fault-injection self-test) | | 8
# ci-deps: games/venn-diagrams-again/ schools/assets/hcf-lcm-gen.js
r"""Independent verification for Venn Diagrams AGAIN? (games/venn-diagrams-again/), contract VENN-DIAGRAMS-AGAIN-REBUILD
(2 Dec 2026; first built under VENN-DIAGRAMS-AGAIN-BUILD, 29 Nov 2026). SR-30: checked from its first PR.

WHAT THIS DOES NOT TRUST
-------------------------------------------------------------------------------
The game's 336 items are MaffsHcfLcm.venn(1..7), a block of schools/assets/hcf-lcm-gen.js, the HCF and LCM topic's one
source (Jon, 29 Nov 2026). This script never re-implements that module: it reads the items from it in Chromium (as
scripts/gen-six-ps.py reads bank()), holds the output to its SHA-256, and then works everything out again with its own
code (trial division, math.gcd, math.lcm, whole-number powers):

  Bank     the output's hash; 48 items a stage, ids unique.
  Two      a + both and b + both are each number's prime factors (multisets); a and b share no prime; fact and powers
  numbers  are each number's factors; hcf and lcm are gcd and lcm; each slip is the value its name says, and none equals
           its answer or another slip of that answer.
  Small    Stages 1, 2, 4 and 6: both numbers 12-100 over 2, 3, 5, 7 with at least three prime factors, sharing a prime,
           neither dividing the other, LCM at most 360; at least 24 of the 48 share a prime at different powers; no pair
           twice.
  Bigger   Stages 3 and 5: both numbers 12-150 over 2, 3, 5, 7, 11, LCM at most 1000, at most 4 pairs with HCF 1; no
           pair twice.
  Slots    no number has more than five prime factors, so no part of the diagram needs more than its fixed places.
  Stage 6  24 HCF and 24 LCM, one of each in every two; six of each context, each pair inside the context's own range,
           both numbers in the text; the answer is the measure "want" names.
  Stage 7  16 + 16 two-number and 8 + 8 three-number items; every power 1 to 4 over 2, 3, 5, 7, 11; a prime in every
           number at different powers; answer_powers, the answer and every slip's value worked out here from the powers;
           every answer (and LCM) at most 999,999,999.
  Lines    every slip key in the bank, and every line the page can show, is in the page's LINES; every line is used.
  Rules    in play at 375x667 (contract 3b to 3g): any tile goes in any part (no colour lock); a tile placed in Both
           takes no other tile with it (no linked pairs) and waits until the student adds its partner, the two then one
           tile; keys 1, 2 and 3 place; a lone tile at Check is half_a_pair; From scratch shows its route, the step in
           hand highlighted, in order, a prime that does not divide costing nothing; Stage 6 shows a filled Venn and has
           no scratch pad; Stage 7's taps build the index form and the value step follows; the header shows each stage's
           own badge, and a calculator is on screen only in a stage whose map allows it, none mounted before one is.
  Play     at 375x667 every stage played to the end, ten different items of that stage, right and wrong in turn: the
           score is the right answers, one game_completed, one submission on the run's board, and no events but
           game_started, question_answered (the item's id, once an item) and game_completed.
  Fit      at 375x667, 1366x768 and 1280x720 (the smallest laptop the large-screen layer lays a zoomed page out
           at), normal and Aa, every item's right answer and a wrong one (at 375x667 normal every
           slip, each showing exactly its line, and the working built here): at every step the answer controls end above
           the fold; once marked the feedback and Next end above it (viewport less the fixed footer, page coordinates),
           no sideways scroll, the answered controls locked, the question still a whole sentence; every tile in the
           diagram inside each circle of its part and outside the other, clear of the lines and of every other tile.

A box size compared with a figure in the page's own px is divided by MaffsLargeScreen.zoom() (canon 7.5.9), so the same
checks hold on a window the large-screen layer has zoomed.

Work units: "bank" (Chromium, one page), "rules 375x667", "play 375x667", "fit <W>x<H> <normal|Aa> s<N>" (forty-two:
a stage at a size and mode) and "plant: <what>".

    python scripts/verify-venn-diagrams-again.py              # every unit, then the self-test
    python scripts/verify-venn-diagrams-again.py --selftest   # the planted faults only
"""
import argparse
import collections
import contextlib
import hashlib
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'venn-diagrams-again'
GAME = os.path.join(ROOT, 'games', SLUG, 'index.html')
MODULE = os.path.join(ROOT, 'schools', 'assets', 'hcf-lcm-gen.js')
OUTPUT_SHA = '2ce44e564a2ae3e80981cb70449008d79d9200ea263721c5b47b541ea9f5eb7d'
STAGES = 7
MODES = ['stage-%d' % n for n in range(1, STAGES + 1)]
CALC = {'stage-1': 'not allowed', 'stage-2': 'not allowed', 'stage-3': 'required', 'stage-4': 'not allowed',
        'stage-5': 'required', 'stage-6': 'not allowed', 'stage-7': 'scientific'}                 # contract 3a
BADGE = {'not allowed': ('not-allowed', 'Non-calculator'), 'required': ('required', 'Calculator required'),
         'scientific': ('scientific', 'Scientific calculator required')}
PER = 10
# The contract's two sizes, and 1280x720: the smallest laptop the large-screen layer ever lays a zoomed page out at
# (its rule b), so what fits there fits on every bigger screen.
SIZES = [(375, 667), (1366, 768), (1280, 720)]
SIZES = bc.replay_sizes(SIZES, GAME)    # CHECK-DIET: the layouts this page itself has
EVENTS = {'game_started', 'question_answered', 'game_completed'}
SMALL, BIGGER = (1, 2, 4, 6), (3, 5)
SMALL_PRIMES, BIG_PRIMES = {2, 3, 5, 7}, {2, 3, 5, 7, 11}
VALUE_MAX = 999999999
MAX_FACTORS = 5
MIN_PLAY_TILE, MIN_READ_TILE = 36, 22          # px in the page's own units: a tile that is tapped, a tile that is only read
CONTEXTS = {'packs': ('hcf', 12, 90, 'packs'), 'ribbon': ('hcf', 24, 150, 'cm'), 'tiles': ('hcf', 40, 150, 'cm'),
            'teams': ('hcf', 12, 60, 'teams'), 'buses': ('lcm', 6, 30, 'minutes'), 'hotdogs': ('lcm', 4, 24, 'hot dogs'),
            'lights': ('lcm', 6, 40, 'seconds'), 'laps': ('lcm', 40, 100, 'seconds')}
VENN_KEYS = ('counted_twice', 'half_a_pair', 'wrong_region')
PICK_KEYS = ('higher_power', 'unshared_prime', 'shared_left_out', 'prime_left_out', 'lower_power')


# ---------------------------------------------------------------- this script's own arithmetic
def factor(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def prod(xs):
    p = 1
    for x in xs:
        p *= x
    return p


def ms(xs):
    return sorted(xs)


def ipow(pw):
    """{prime: power} (keys may be strings) as whole numbers."""
    return {int(p): int(e) for p, e in pw.items()}


def pow_value(pw):
    return prod(p ** e for p, e in ipow(pw).items())


def tex_times(xs):
    return ' \\times '.join(str(x) for x in xs)


def index_tex(pw):
    pw = ipow(pw)
    return ' \\times '.join(str(p) if pw[p] == 1 else '%d^{%d}' % (p, pw[p]) for p in sorted(pw))


def num_tex(n):
    s = str(n)
    return s if len(s) < 5 else re.sub(r'\B(?=(\d{3})+$)', lambda m: '\\,', s)


def regions_of(fa, fb):
    ca, cb = collections.Counter(fa), collections.Counter(fb)
    both = ca & cb
    return {'a': ms((ca - both).elements()), 'both': ms(both.elements()), 'b': ms((cb - both).elements())}


def differ(fa, fb):
    """Do the two numbers share a prime at different powers?"""
    ca, cb = collections.Counter(fa), collections.Counter(fb)
    return any(p in cb and ca[p] != cb[p] for p in ca)


def keep(answer, cands):
    """The slips, in order: one equal to the answer or to an earlier slip is dropped."""
    out, seen = {}, {answer}
    for k, v in cands:
        if v is None or v in seen:
            continue
        out[k] = v
        seen.add(v)
    return out


def two_slips(a, b, both):
    h, l = math.gcd(a, b), math.lcm(a, b)
    return (keep(h, [('swapped', l), ('hcf_one', 1 if both else None), ('largest_shared_only', max(both) if both else None), ('product', a * b)]),
            keep(l, [('swapped', h), ('product', a * b), ('larger_number', max(a, b))]))


def measures(powers):
    """Stage 7, from the powers alone: the HCF's and LCM's powers and the two named wrong picks."""
    ps = sorted({p for pw in powers for p in pw})
    hcf, lcm, hi_shared, lo_any = {}, {}, {}, {}
    for p in ps:
        es = [pw.get(p, 0) for pw in powers]
        has = [e for e in es if e]
        lcm[p] = max(es)
        lo_any[p] = min(has)
        if len(has) == len(powers):
            hcf[p] = min(es)
            hi_shared[p] = max(es)
    return hcf, lcm, hi_shared, lo_any


# ---------------------------------------------------------------- the bank
BANK_JS = "() => [1, 2, 3, 4, 5, 6, 7].map(n => VD.bank(n).map(q => JSON.stringify(q)))"


def check_two(q, out, tag=None):
    """A two-number item of Stages 1 to 6: everything the bank says about the pair, worked out again here."""
    tag = tag or q['id']
    a, b = q['nums']
    fa, fb = factor(a), factor(b)
    reg = regions_of(fa, fb)
    if {k: ms(v) for k, v in q['regions'].items()} != reg:
        out.append('%s: the regions %s do not rebuild %d and %d (%s)' % (tag, q['regions'], a, b, reg))
    if [ms(f) for f in q['fact']] != [fa, fb]:
        out.append('%s: fact %s is not the prime factors %s, %s' % (tag, q['fact'], fa, fb))
    if [ipow(p) for p in q['powers']] != [dict(collections.Counter(fa)), dict(collections.Counter(fb))]:
        out.append('%s: powers %s are not the index form of %d and %d' % (tag, q['powers'], a, b))
    if q['hcf'] != math.gcd(a, b):
        out.append('%s: hcf %d, gcd is %d' % (tag, q['hcf'], math.gcd(a, b)))
    if q['lcm'] != math.lcm(a, b):
        out.append('%s: lcm %d, lcm is %d' % (tag, q['lcm'], math.lcm(a, b)))
    if q['repeat_diff'] != differ(fa, fb):
        out.append('%s: repeat_diff %s, but the numbers %s share a prime at different powers' % (tag, q['repeat_diff'], 'do' if differ(fa, fb) else 'do not'))
    if max(len(fa), len(fb)) > MAX_FACTORS:
        out.append('%s: a number has more than %d prime factors, more than a part of the diagram has places for' % (tag, MAX_FACTORS))
    return fa, fb, reg


def check_slips(tag, name, got, want, answer, out):
    for k, v in got.items():
        if v == answer:
            out.append('%s %s: slip %s (%d) equals its answer' % (tag, name, k, v))
    if len(set(got.values())) != len(got):
        out.append('%s %s: two slips share a value: %s' % (tag, name, got))
    if got != want:
        out.append('%s %s: slips %s, worked out here as %s' % (tag, name, got, want))


def check_items(by_stage, out):
    used = set()
    ids = [q['id'] for qs in by_stage for q in qs]
    if len(set(ids)) != len(ids):
        out.append('bank: an id comes twice')
    for n, qs in enumerate(by_stage, 1):
        if len(qs) != 48:
            out.append('stage %d: %d items, not 48' % (n, len(qs)))
        for k, q in enumerate(qs):
            if q['id'] != 's%d-%02d' % (n, k + 1) or q['stage'] != n:
                out.append('stage %d item %d: id %r, stage %r' % (n, k + 1, q['id'], q['stage']))
    for n in range(1, 7):
        qs, pairs, diff, coprime = by_stage[n - 1], set(), 0, 0
        small = n in SMALL
        lo, hi, primes, lcm_max = (12, 100, SMALL_PRIMES, 360) if small else (12, 150, BIG_PRIMES, 1000)
        for q in qs:
            a, b = q['nums']
            fa, fb, reg = check_two(q, out)
            g, l = math.gcd(a, b), math.lcm(a, b)
            if not (lo <= a <= hi and lo <= b <= hi):
                out.append('%s: %d and %d are not both %d to %d' % (q['id'], a, b, lo, hi))
            if not set(fa + fb) <= primes:
                out.append('%s: a prime outside %s' % (q['id'], sorted(primes)))
            if l > lcm_max:
                out.append('%s: LCM %d is over %d' % (q['id'], l, lcm_max))
            if g in (a, b):
                out.append('%s: one of %d and %d divides the other' % (q['id'], a, b))
            if small and (min(len(fa), len(fb)) < 3 or g == 1):
                out.append('%s: a small pair needs three prime factors each and a shared prime (%s, %s)' % (q['id'], fa, fb))
            if (min(a, b), max(a, b)) in pairs:
                out.append('%s: the pair %d and %d comes twice in stage %d' % (q['id'], a, b, n))
            pairs.add((min(a, b), max(a, b)))
            diff += differ(fa, fb)
            coprime += g == 1
            if n != 6:
                sh, sl = two_slips(a, b, reg['both'])
                check_slips(q['id'], 'HCF', q['slips_hcf'], sh, g, out)
                check_slips(q['id'], 'LCM', q['slips_lcm'], sl, l, out)
                used |= set(q['slips_hcf']) | set(q['slips_lcm'])
        if small and diff < 24:
            out.append('stage %d: %d of 48 pairs share a prime at different powers, fewer than half' % (n, diff))
        if small and coprime:
            out.append('stage %d: %d pairs share nothing' % (n, coprime))
        if not small and coprime > 4:
            out.append('stage %d: %d pairs with HCF 1, more than 4' % (n, coprime))
        if n in (2, 3) and collections.Counter(q.get('show') for q in qs) != {'list': 24, 'powers': 24}:
            out.append('stage %d: the diagrams are not 24 listed and 24 as powers' % n)
    # Stage 6
    per = collections.Counter()
    for k, q in enumerate(by_stage[5]):
        a, b = q['nums']
        c = CONTEXTS.get(q.get('context'))
        if not c:
            out.append('%s: context %r' % (q['id'], q.get('context')))
            continue
        per[q['context']] += 1
        want, lo, hi, unit = c
        if q['want'] != want or q['unit'] != unit:
            out.append('%s: want %r and unit %r, the %s context asks for the %s in %s' % (q['id'], q['want'], q['unit'], q['context'], want, unit))
        if not (lo <= min(a, b) and max(a, b) <= hi):
            out.append('%s: %d and %d are outside the %s context\'s range %d to %d' % (q['id'], a, b, q['context'], lo, hi))
        ans = math.gcd(a, b) if q['want'] == 'hcf' else math.lcm(a, b)
        if q['answer'] != ans:
            out.append('%s: answer %d is not the %s (%d)' % (q['id'], q['answer'], q['want'], ans))
        if [int(x) for x in re.findall(r'\d+', q['text'].replace('9:00', ''))] != [a, b]:
            out.append('%s: the text does not hold %d and %d in that order: %r' % (q['id'], a, b, q['text']))
        check_slips(q['id'], q['want'].upper(), q['slips'], keep(ans, [('wrong_operation', math.lcm(a, b) if q['want'] == 'hcf' else math.gcd(a, b)), ('product', a * b)]), ans, out)
        used |= set(q['slips'])
        if k % 2 and q['want'] == by_stage[5][k - 1]['want']:
            out.append('%s: HCF and LCM are not interleaved (two %s in a row)' % (q['id'], q['want']))
    if sorted(per.values()) != [6] * 8:
        out.append('stage 6: the contexts are not six each: %s' % dict(per))
    # Stage 7
    kinds, seen7 = collections.Counter(), set()
    for q in by_stage[6]:
        tag = q['id']
        powers = [ipow(pw) for pw in q['powers']]
        kinds[(q.get('kind'), q.get('want'))] += 1
        if len(powers) != (2 if q.get('kind') == 'two' else 3):
            out.append('%s: %d numbers on a "%s" item' % (tag, len(powers), q.get('kind')))
        if not all(p in BIG_PRIMES and 1 <= e <= 4 for pw in powers for p, e in pw.items()) or not all(powers):
            out.append('%s: a prime outside 2, 3, 5, 7, 11 or a power outside 1 to 4: %s' % (tag, powers))
        hcf, lcm, hi_shared, lo_any = measures(powers)
        if not any(len({pw[p] for pw in powers}) > 1 for p in hcf):
            out.append('%s: no prime is in every number at different powers' % tag)
        if q['nums'] != [pow_value(pw) for pw in powers]:
            out.append('%s: nums %s are not the values of the powers' % (tag, q['nums']))
        want = hcf if q['want'] == 'hcf' else lcm
        if ipow(q['answer_powers']) != want:
            out.append('%s: answer_powers %s are not the %s (%s)' % (tag, q['answer_powers'], q['want'].upper(), want))
        value = pow_value(want)
        if q['answer'] != value:
            out.append('%s: answer %d is not the value of %s (%d)' % (tag, q['answer'], want, value))
        if value != (math.gcd(*q['nums']) if q['want'] == 'hcf' else math.lcm(*q['nums'])):
            out.append('%s: the powers and gcd/lcm of the numbers disagree' % tag)
        if max(q['answer'], pow_value(lcm)) > VALUE_MAX:
            out.append('%s: a value over 999,999,999 (answer %d, LCM %d)' % (tag, q['answer'], pow_value(lcm)))
        if value in [pow_value(pw) for pw in powers]:
            out.append('%s: the answer is one of the numbers themselves' % tag)
        slips = (keep(value, [('higher_power', pow_value(hi_shared)), ('unshared_prime', pow_value(lo_any))]) if q['want'] == 'hcf'
                 else keep(value, [('lower_power', pow_value(lo_any)), ('prime_left_out', pow_value(hi_shared))]))
        check_slips(tag, q['want'].upper(), q['slips'], slips, value, out)
        used |= set(q['slips'])
        if q.get('kind') == 'two':
            fa, fb = [ms([p for p, e in pw.items() for _ in range(e)]) for pw in powers]
            if {k: ms(v) for k, v in q.get('regions', {}).items()} != regions_of(fa, fb):
                out.append('%s: the regions do not rebuild the two numbers' % tag)
            if any(len(set(v)) > 4 for v in q.get('regions', {}).values()):
                out.append('%s: a part of the diagram holds more than four different primes' % tag)
        elif 'regions' in q:
            out.append('%s: a three-number item carries a Venn diagram' % tag)
        key = tuple(sorted(json.dumps(pw, sort_keys=True) for pw in powers))
        if key in seen7:
            out.append('%s: the same numbers come twice in stage 7' % tag)
        seen7.add(key)
    if kinds != {('two', 'hcf'): 16, ('two', 'lcm'): 16, ('three', 'hcf'): 8, ('three', 'lcm'): 8}:
        out.append('stage 7: the mix is %s, not 16 + 16 two-number and 8 + 8 three-number' % dict(kinds))
    return used


def check_bank(page, out, info):
    """Reads the 336 items, checks them, and returns them by stage (None if they could not be read)."""
    try:
        raw = page.evaluate(BANK_JS)
    except Exception as e:  # noqa: BLE001
        out.append('module: MaffsHcfLcm.venn threw: %s' % str(e).splitlines()[0][:200])
        return None
    blob = '\n'.join(ln for st in raw for ln in st).encode('utf-8')
    sha = hashlib.sha256(blob).hexdigest()
    if sha != OUTPUT_SHA:
        out.append('module: venn(1..7) output is not the one this verifier was written for (sha256 %s, %d items)' % (sha, sum(len(s) for s in raw)))
    by_stage = [[json.loads(ln) for ln in st] for st in raw]
    used = check_items(by_stage, out)
    lines = page.evaluate('VD.LINES')
    used |= set(VENN_KEYS) | set(PICK_KEYS) | {'wrong_operation', 'value_wrong', 'not_this_time'}
    for k in sorted(used - set(lines)):
        out.append('LINES: no line for %s' % k)
    for k in sorted(set(lines) - used):
        out.append('LINES %s: never used' % k)
    for k, v in lines.items():
        if not v.strip() or 'the middle multiplied' in v:
            out.append('LINES %s: %r' % (k, v))
    slots = page.evaluate('VD.SLOTS')
    if len(slots['a']) < MAX_FACTORS or len(slots['b']) < MAX_FACTORS or len(slots['both']) < MAX_FACTORS - 1:
        out.append('the diagram has too few places for a number of %d prime factors: %s' % (MAX_FACTORS, {k: len(v) for k, v in slots.items()}))
    info['bank'] = sum(len(s) for s in by_stage)
    info['counts'] = {n: (sum(differ(*q['fact']) for q in by_stage[n - 1]), sum(q['hcf'] == 1 for q in by_stage[n - 1])) for n in range(1, 7)}
    return by_stage


# ---------------------------------------------------------------- expected screens, built here
def names(q):
    return list('ABC'[:len(q['nums'])]) if q['stage'] == 7 else [str(n) for n in q['nums']]


def names_list(q):
    ns = names(q)
    return '%s, %s and %s' % tuple(ns) if len(ns) == 3 else '%s and %s' % tuple(ns)


def ask_text(q, step):
    if step == 'venn':
        return 'Put each prime of %s where it belongs in the diagram.' % names_list(q)
    if step == 'hcf':
        return 'What is the highest common factor (HCF) of %s?' % names_list(q)
    if step == 'lcm':
        return 'What is the lowest common multiple (LCM) of %s?' % names_list(q)
    if step in ('choose', 'answer'):
        return q['text']
    if step == 'pick':
        return 'Tap the powers that make the %s of %s.' % ('highest common factor (HCF)' if q['want'] == 'hcf' else 'lowest common multiple (LCM)', names_list(q))
    return 'Now work out its value.'


def hcf_line(q, unit=''):
    both = regions_of(*[factor(n) for n in q['nums']])['both']
    end = 'so HCF = %d%s.' % (math.gcd(*q['nums']), ' ' + unit if unit else '')
    if not both:
        return 'Nothing is shared, ' + end
    if len(both) == 1:
        return 'Only %d is shared, %s' % (both[0], end)
    return '\\(%s\\) is shared, %s' % (tex_times(both), end)


def lcm_line(q, unit=''):
    reg = regions_of(*[factor(n) for n in q['nums']])
    l = math.lcm(*q['nums'])
    return 'Everything in the diagram: \\(%s = %d\\), so LCM = %d%s.' % (tex_times(ms(reg['a'] + reg['both'] + reg['b'])), l, l, ' ' + unit if unit else '')


def working(q, step):
    """The working the page shows once an item ends on `step` (contract 3h), built here from the numbers."""
    if q['stage'] == 7:
        hcf, lcm, _, _ = measures([ipow(pw) for pw in q['powers']])
        three = len(q['nums']) == 3
        want = hcf if q['want'] == 'hcf' else lcm
        val = '\\(%s = %s\\).' % (index_tex(want), num_tex(pow_value(want)))
        if q['want'] == 'hcf':
            return ['The HCF takes each prime that is in %s' % ('all three numbers, at its lowest power: ' if three else 'both numbers, at its lower power: ') + val]
        return ['The LCM takes every prime, at its %s power: ' % ('highest' if three else 'higher') + val]
    if step == 'venn':
        both = regions_of(*[factor(n) for n in q['nums']])['both']
        if len(both) == 1:
            return ['Only %d is shared, so one %d goes in the middle.' % (both[0], both[0])]
        return ['\\(%s\\) is shared, so that is what goes in the middle, once.' % tex_times(both)]
    if q['stage'] == 6:
        return ['It has to go into both numbers exactly: a common factor, so the HCF.' if q['want'] == 'hcf'
                else 'It has to be in both times tables: a common multiple, so the LCM.',
                hcf_line(q, q['unit']) if q['want'] == 'hcf' else lcm_line(q, q['unit'])]
    return [hcf_line(q), lcm_line(q)]


def lit_for(q, step):
    if q['stage'] in (6, 7):
        return q['want']
    return 'lcm' if step == 'lcm' else 'hcf'


def tiles_of(q):
    """[(tile id, letter, prime)] as the page numbers them: each number's primes in rising order."""
    return [('ab'[i] + str(j), 'ab'[i], p) for i, n in enumerate(q['nums']) for j, p in enumerate(factor(n))]


def placement(q, how):
    """{tile id: part} for a way of filling the diagram: 'right'; 'own' (each number's primes all in its own circle);
    'lone' (right, but one shared prime's second tile left in its own circle); 'swap' (right, but a prime that belongs
    to one number alone put in the other's part)."""
    reg = regions_of(*[factor(n) for n in q['nums']])
    want = {}
    for L in 'ab':
        left = list(reg['both']) if how != 'own' else []
        for tid, letter, p in tiles_of(q):
            if letter != L:
                continue
            if p in left:
                left.remove(p)
                want[tid] = 'both'
            else:
                want[tid] = L
    if how == 'lone':
        tid = next(t for t, L, p in tiles_of(q) if L == 'b' and want[t] == 'both')
        want[tid] = 'b'
    if how == 'swap':
        tid = next(t for t, L, p in tiles_of(q) if L == 'a' and want[t] == 'a')
        want[tid] = 'b'
    return want


def venn_key(q, want):
    """The line a wrong diagram earns (contract 3b), from where its tiles were put, worked out here."""
    reg = regions_of(*[factor(n) for n in q['nums']])
    prime = {t: p for t, _, p in tiles_of(q)}
    letter = {t: L for t, L, _ in tiles_of(q)}
    side = {R: collections.Counter(prime[t] for t, r in want.items() if r == R) for R in 'ab'}
    need = {R: collections.Counter(reg[R]) for R in 'ab'}
    if any(side['a'][p] > need['a'][p] and side['b'][p] > need['b'][p] for p in set(reg['both'])):
        return 'counted_twice'
    mid = collections.Counter((letter[t], prime[t]) for t, r in want.items() if r == 'both')
    if any(mid[('a', p)] != mid[('b', p)] for p in {p for _, p in mid}):
        return 'half_a_pair'
    return 'wrong_region'


def pick_key(q, picked):
    """The line a wrong pick earns (contract 3g): a named wrong answer by its value, else by what was picked."""
    hcf, lcm, hi_shared, lo_any = measures([ipow(pw) for pw in q['powers']])
    ans = hcf if q['want'] == 'hcf' else lcm
    value = pow_value(ans)
    slips = (keep(value, [('higher_power', pow_value(hi_shared)), ('unshared_prime', pow_value(lo_any))]) if q['want'] == 'hcf'
             else keep(value, [('lower_power', pow_value(lo_any)), ('prime_left_out', pow_value(hi_shared))]))
    v = pow_value(picked)
    for k, sv in slips.items():
        if sv == v:
            return k
    if q['want'] == 'hcf':
        if any(p not in ans for p in picked):
            return 'unshared_prime'
        if any(picked[p] > ans[p] for p in picked):
            return 'higher_power'
        return 'shared_left_out'
    if any(p not in picked for p in ans):
        return 'prime_left_out'
    return 'lower_power'


def cards_for(q, pw):
    """[[row, prime]] to tap so that the picked powers are pw: the first number that has each prime at that power."""
    out = []
    for p in sorted(pw):
        row = next(i for i, x in enumerate(q['powers']) if ipow(x).get(p) == pw[p])
        out.append([row, p])
    return out


def avoid(v, bad):
    x = v + 1
    while x in bad:
        x += 1
    return x


def typed_wrongs(slips, right, every):
    """[(value, expected line)] for a typed step: each slip, then a value that names none."""
    out = [(v, k) for k, v in slips.items()]
    out.append((avoid(right, set(slips.values()) | {right}), 'not_this_time'))
    return out if every else out[-1:]


def scenarios(q, every):
    """[(plan, right, the step it ends on, the expected line)]. every: each named slip; else one wrong answer."""
    s = q['stage']
    sc = []
    if s <= 6:
        a, b = q['nums']
        g, l = math.gcd(a, b), math.lcm(a, b)
        reg = regions_of(factor(a), factor(b))
    if s in (1, 4, 5):
        pre = ['ladder'] if s != 1 else []
        hows = ['own', 'lone', 'swap'] if every else ['own']
        for how in hows:
            w = placement(q, how)
            sc.append((pre + [('venn', w)], False, 'venn', venn_key(q, w)))
        pre = pre + [('venn', placement(q, 'right'))]
        if s == 1:
            sc.insert(0, (pre, True, 'venn', None))
            return sc
    else:
        pre = []
    if s in (2, 3, 4, 5):
        sh, sl = two_slips(a, b, reg['both'])
        sc.insert(0, (pre + [('type', g), ('type', l)], True, 'lcm', None))
        sc += [(pre + [('type', v)], False, 'hcf', k) for v, k in typed_wrongs(sh, g, every)]
        if every:
            sc += [(pre + [('type', g), ('type', v)], False, 'lcm', k) for v, k in typed_wrongs(sl, l, True)]
    elif s == 6:
        ans = g if q['want'] == 'hcf' else l
        other = 'lcm' if q['want'] == 'hcf' else 'hcf'
        slips = keep(ans, [('wrong_operation', l if q['want'] == 'hcf' else g), ('product', a * b)])
        sc = [([('choose', q['want']), ('type', ans)], True, 'answer', None), ([('choose', other)], False, 'choose', 'wrong_operation')]
        if every:
            sc += [([('choose', q['want']), ('type', v)], False, 'answer', k) for v, k in typed_wrongs(slips, ans, True)]
    elif s == 7:
        powers = [ipow(pw) for pw in q['powers']]
        hcf, lcm, hi_shared, lo_any = measures(powers)
        ans = hcf if q['want'] == 'hcf' else lcm
        right = [('pick', cards_for(q, ans)), 'checkPick']
        sc = [(right + [('type', pow_value(ans))], True, 'value', None)]
        wrongs = [hi_shared, lo_any] if q['want'] == 'hcf' else [lo_any, hi_shared]
        if every:
            part = dict(list(ans.items())[:-1])                       # one prime of the answer left out
            if part:
                wrongs.append(part)
        for pw in wrongs if every else wrongs[:1]:
            if pw != ans:
                sc.append(([('pick', cards_for(q, pw)), 'checkPick'], False, 'pick', pick_key(q, pw)))
        if every:
            sc.append((right + [('type', pow_value(ans) + 1)], False, 'value', 'value_wrong'))
    return sc


# ---------------------------------------------------------------- the page
def open_page(pw, base, html, size, aa=False, mod_src=None):
    br = pw.chromium.launch()
    touch = size[0] <= 600
    ctx = br.new_context(viewport={'width': size[0], 'height': size[1]}, has_touch=touch, is_mobile=touch)
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
    if aa:
        ctx.add_init_script("try { localStorage.setItem('mfg_accessible', 'true'); } catch (e) {}")
    bc.offline(ctx, base)
    ctx.route(lambda url: bc.is_font_cdn(url), bc.serve_real_font)
    page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % re.escape(SLUG))
    ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
        status=200, content_type='text/html; charset=utf-8', body=html))
    if mod_src is not None:
        ctx.route(lambda url: url.split('?')[0].endswith('/schools/assets/hcf-lcm-gen.js'), lambda route: route.fulfill(
            status=200, content_type='application/javascript; charset=utf-8', body=mod_src))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=30000)
    page.wait_for_function('!!window.VD && !!VD.ui', timeout=15000)
    page.evaluate("""async () => { window.__ev = []; window.__sub = [];
        window.mfg = (n, p) => { window.__ev.push([n, p]); };
        window.MaffsLeaderboard = window.MaffsLeaderboard || {};
        MaffsLeaderboard.submitScore = (g, l, s, n) => { window.__sub.push([g, l, s, n]); return Promise.resolve(); };
        if (document.fonts && document.fonts.ready) await document.fonts.ready; }""")
    bc.wait_settled(page)
    if aa and not page.evaluate("document.body.classList.contains('accessible')"):
        errors.append('Aa mode did not come on from its stored preference')
    return br, page, errors


# Shared by the scripts below: the fold, and where the answer controls on screen end (the calculator's own toggle and
# keys are a tool, not an answer control).
HELP_JS = r"""
  const foot = document.querySelector('.site-footer');
  const fold = innerHeight - (foot && getComputedStyle(foot).position === 'fixed' ? foot.getBoundingClientRect().height : 0);
  const vis = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
  const controls = () => [...document.querySelectorAll('#tray .tile, #regionBtns button, #vennCheck, #ladKeys button, #chooseStep button, #cards .card, #pickCheck, #boxStep input, #boxCheck, #kpHolder .maffs-keypad-key')].filter(vis);
  const lowOf = els => Math.round(Math.max(0, ...els.map(e => e.getBoundingClientRect().bottom + scrollY)));
"""

# One plan run on screen. Before each move: the step, and where the answer controls end.
RUN_JS = r"""(plan) => {""" + HELP_JS + r"""
  const asks = [], u = VD.ui;
  for (const p of plan) {
    if (u.state() !== 'asking') return { why: 'not asking before ' + JSON.stringify(p), asks };
    asks.push({ step: u.step(), low: lowOf(controls()), fold: Math.round(fold), n: controls().length, sw: document.documentElement.scrollWidth, vw: innerWidth });
    if (p === 'ladder') { if (u.step() !== 'ladder') return { why: 'no ladder step (at ' + u.step() + ')', asks }; u.ladderAll(); continue; }
    if (p === 'checkPick') { u.checkPick(); continue; }
    if (p[0] === 'venn') {
      if (u.step() !== 'venn') return { why: 'no diagram step (at ' + u.step() + ')', asks };
      for (const id of Object.keys(p[1])) if (!u.place(id, p[1][id])) return { why: 'tile ' + id + ' could not be placed in ' + p[1][id], asks };
      const c = document.getElementById('vennCheck');
      if (!c || !c.getClientRects().length) return { why: 'Check is not on screen with every tile placed', asks };
      asks.push({ step: 'venn (Check)', low: lowOf(controls()), fold: Math.round(fold), n: controls().length, sw: document.documentElement.scrollWidth, vw: innerWidth });
      u.check(); continue;
    }
    if (p[0] === 'choose') { u.choose(p[1]); continue; }
    if (p[0] === 'pick') { if (u.step() !== 'pick') return { why: 'no pick step (at ' + u.step() + ')', asks }; for (const c of p[1]) u.tapCard(c[0], c[1]); continue; }
    if (p[0] === 'type') { u.type(p[1]); continue; }
  }
  return { why: '', asks };
}"""

SCREEN_JS = r"""() => {""" + HELP_JS + r"""
  const fb = document.querySelector('#feedback .fb');
  const next = document.querySelector('#feedback .maffs-next');
  const low = lowOf([fb, next].filter(Boolean));
  const live = [...document.querySelectorAll('#qcard button, #qcard input')].filter(e => vis(e) && !e.closest('#feedback') && !e.closest('.maffs-calc'));
  const venn = document.getElementById('venn'), shown = vis(venn) && venn.querySelector('svg');
  const zoom = window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : 1;
  let geom = null, tiles = [];
  if (shown) {
    const r = venn.getBoundingClientRect(), k = r.width / VD.G.W;
    geom = { k, zoom, circles: [VD.G.ax, VD.G.bx].map(x => ({ x: r.left + scrollX + x * k, y: r.top + scrollY + VD.G.cy * k, r: VD.G.r * k })) };
    tiles = [...venn.querySelectorAll('.ptile')].filter(vis).map(e => { const b = e.getBoundingClientRect();
      return { R: e.dataset.region, v: e.dataset.val, L: e.dataset.letters, pw: Number(e.dataset.power || 0), tap: e.tagName === 'BUTTON',
               x0: b.left + scrollX, y0: b.top + scrollY, x1: b.right + scrollX, y1: b.bottom + scrollY }; });
  }
  const ask = document.getElementById('ask');
  return {
    state: VD.ui.state(), step: VD.ui.step(), score: VD.ui.score(), why: fb ? fb.dataset.why : null,
    head: fb && fb.querySelector('.fb-head') ? fb.querySelector('.fb-head').dataset.src : null,
    errs: fb ? [...fb.querySelectorAll('.fb-err')].map(e => [e.dataset.key, e.textContent]) : [],
    work: fb ? [...fb.querySelectorAll('.worked .w-line')].map(e => e.dataset.src) : [],
    next: !!next, ask: vis(ask) ? ask.textContent : null,
    unlocked: live.filter(e => !(e.disabled || e.getAttribute('aria-disabled') === 'true')).map(e => e.id || e.className || e.tagName).slice(0, 4),
    venn: shown ? VD.ui.venn() : null, lit: shown ? ['hcf', 'lcm'].filter(x => venn.classList.contains('lit-' + x)) : [],
    groups: VD.ui.groups(), geom, tiles,
    cards: [...document.querySelectorAll('#cards .card')].map(c => [Number(c.dataset.num), Number(c.dataset.prime), c.classList.contains('is-right'), c.classList.contains('is-wrong')]),
    low, fold: Math.round(fold), sw: document.documentElement.scrollWidth, vw: innerWidth };
}"""

INSIDE = {'a': [0], 'both': [0, 1], 'b': [1]}


def tile_faults(tag, a, out):
    g = a['geom']
    if not g or not a['tiles']:
        return
    C, ts = g['circles'], a['tiles']
    for i, t in enumerate(ts):
        # a box's size on screen, in the page's own px (canon 7.5.9: divided by the large-screen layer's zoom)
        w, h = (t['x1'] - t['x0']) / g['zoom'], (t['y1'] - t['y0']) / g['zoom']
        least = MIN_PLAY_TILE if t['tap'] else MIN_READ_TILE
        if w < least - 0.5 or h < least - 0.5:
            out.append('%s: a tile in %s is %.0f x %.0f px, under %d' % (tag, t['R'], w, h, least))
        corners = [(t['x0'], t['y0']), (t['x1'], t['y0']), (t['x0'], t['y1']), (t['x1'], t['y1'])]
        for k, c in enumerate(C):
            if k in INSIDE[t['R']]:
                far = max(math.hypot(x - c['x'], y - c['y']) for x, y in corners)
                if far > c['r'] - 1:
                    out.append('%s: the %s tile in %s leaves circle %d (a corner %.1f px from its centre, radius %.1f)' % (tag, t['v'], t['R'], k, far, c['r']))
            else:
                nx = min(max(c['x'], t['x0']), t['x1'])
                ny = min(max(c['y'], t['y0']), t['y1'])
                near = math.hypot(nx - c['x'], ny - c['y'])
                if near < c['r'] + 1:
                    out.append('%s: the %s tile in %s reaches inside circle %d (%.1f px from its centre, radius %.1f)' % (tag, t['v'], t['R'], k, near, c['r']))
        for j in range(i + 1, len(ts)):
            u = ts[j]
            if t['x0'] < u['x1'] and u['x0'] < t['x1'] and t['y0'] < u['y1'] and u['y0'] < t['y1']:
                out.append('%s: the %s tile in %s overlaps the %s tile in %s' % (tag, t['v'], t['R'], u['v'], u['R']))


def shown_regions(a):
    """What the diagram on screen holds, part by part, as prime lists (a power tile counted out)."""
    out = {}
    for R, gs in a['groups'].items():
        out[R] = ms([g['prime'] for g in gs for _ in range(g['power'] or 1)])
    return out


def read_screen(tag, q, sc, a, ran, lines, out, content):
    plan, right, step, key = sc
    for k in ran['asks']:
        if not k['n']:
            out.append('%s: no answer control on screen at the %s step' % (tag, k['step']))
        if k['low'] > k['fold']:
            out.append('%s: at the %s step the answer controls end at %d px, below the fold at %d px' % (tag, k['step'], k['low'], k['fold']))
        if k['sw'] > k['vw']:
            out.append('%s: at the %s step the page scrolls sideways (%d px wide at %d)' % (tag, k['step'], k['sw'], k['vw']))
    if a['why'] != ('right' if right else 'wrong'):
        out.append('%s: marked %s, should be %s' % (tag, a['why'], 'right' if right else 'wrong'))
        return
    if a['step'] != step:
        out.append('%s: ended on the %s step, expected %s' % (tag, a['step'], step))
    if not a['next']:
        out.append('%s: no Next' % tag)
    if a['low'] > a['fold']:
        out.append('%s: the feedback and Next end at %d px, below the fold at %d px' % (tag, a['low'], a['fold']))
    if a['sw'] > a['vw']:
        out.append('%s: the page scrolls sideways (%d px wide at %d)' % (tag, a['sw'], a['vw']))
    if a['unlocked']:
        out.append('%s: answer controls still live once marked: %s' % (tag, a['unlocked']))
    tile_faults(tag, a, out)
    # contract 3i: the question is still on screen, a whole sentence
    if a['ask'] != ask_text(q, step):
        out.append('%s: the question reads %r once marked, not %r' % (tag, a['ask'], ask_text(q, step)))
    # the picture of the answer: the right diagram, lit for the measure in hand (Stage 7's three-number items have none)
    if q['stage'] == 7 and len(q['nums']) == 3:
        if a['venn']:
            out.append('%s: a three-number item draws a Venn diagram' % tag)
    else:
        nums = q['nums'] if q['stage'] != 7 else None
        want = regions_of(*[factor(n) for n in nums]) if nums else {k: ms(v) for k, v in q['regions'].items()}
        if not a['venn'] or shown_regions(a) != want:
            out.append('%s: the diagram once marked holds %s, not %s' % (tag, shown_regions(a) if a['venn'] else None, want))
        if a['lit'] != [lit_for(q, step)]:
            out.append('%s: the diagram lights %s, not %s' % (tag, a['lit'], lit_for(q, step)))
    if q['stage'] == 7:
        hcf, lcm, _, _ = measures([ipow(pw) for pw in q['powers']])
        ans = hcf if q['want'] == 'hcf' else lcm
        lit = {p for i, p, ok, bad in a['cards'] if ok}
        wrong_lit = [(i, p) for i, p, ok, bad in a['cards'] if ok and ipow(q['powers'][i]).get(p) != ans.get(p)]
        if lit != set(ans) or wrong_lit:
            out.append('%s: the cards lit as the answer are %s, not one for each of %s' % (tag, sorted(lit), sorted(ans)))
    if not content:
        return
    work = working(q, step)
    if any('the middle multiplied' in w for w in a['work'] + [a['head'] or '']):
        out.append('%s: the feedback says "the middle multiplied"' % tag)
    if right:
        if a['head'] != 'Right: ' + ' '.join(work):
            out.append('%s: the right answer shows %r, not %r' % (tag, a['head'], 'Right: ' + ' '.join(work)))
        return
    if [k for k, _ in a['errs']] != [key] or [t for _, t in a['errs']] != [lines.get(key)]:
        out.append('%s: shows the line(s) %s, not the LINES line for %s' % (tag, a['errs'], key))
    if a['work'] != work:
        out.append('%s: the working reads %s, not %s' % (tag, a['work'], work))


def js_plan(plan):
    return [list(p) if isinstance(p, tuple) else p for p in plan]


def check_fit(page, items, size, aa, out, info):
    content = size == (375, 667) and not aa
    lines = page.evaluate('VD.LINES')
    n, worst = 0, None
    for q in items:
        for sc in scenarios(q, content):
            page.evaluate('(id) => VD.ui.preview(id)', q['id'])
            tag = '%s %dx%d%s %s' % (q['id'], size[0], size[1], ' Aa' if aa else '', json.dumps(js_plan(sc[0])))
            ran = page.evaluate(RUN_JS, js_plan(sc[0]))
            if ran['why']:
                out.append('%s: %s' % (tag, ran['why']))
                continue
            a = page.evaluate(SCREEN_JS)
            read_screen(tag, q, sc, a, ran, lines, out, content)
            n += 1
            room = min([a['fold'] - a['low']] + [k['fold'] - k['low'] for k in ran['asks']])
            if worst is None or room < worst[0]:
                worst = (room, q['id'], json.dumps(js_plan(sc[0]))[:60])
    info.setdefault('fit', []).append(('%dx%d%s' % (size + (' Aa' if aa else '',)), n, worst))


# The rules of the rebuild, in play (contract 3a to 3g). Each returns the faults it found.
RULES_FRESH_JS = r"""() => { const out = [], c = VD.ui.calc();
  if (c.basic || c.scientific || document.querySelector('.maffs-calc-toggle')) out.push('a calculator is mounted before any stage that allows one is played');
  return out; }"""

RULES_PLACE_JS = r"""() => { const out = [], u = VD.ui, q = u.question();
  const ts = u.tiles(), reg = id => u.tiles().find(t => t.id === id).region;
  const p = q.regions.both[0], a = ts.find(t => t.letter === 'a' && t.prime === p), b = ts.find(t => t.letter === 'b' && t.prime === p);
  // no colour lock: a tile of the first number goes into the second number's part, and comes back
  u.select(a.id); u.tapRegion('b');
  if (reg(a.id) !== 'b') out.push('colour lock: a tile of ' + q.nums[0] + ' could not be put in "' + q.nums[1] + ' only"');
  else { u.sendBack(a.id); if (reg(a.id) !== null) out.push('a placed tile did not go back to the tray when tapped'); }
  // no linked pairs: one tile into Both takes no other with it, and waits there half coloured
  u.select(a.id); u.tapRegion('both');
  if (reg(a.id) !== 'both') out.push('a tile could not be put in Both');
  const moved = u.tiles().filter(t => t.id !== a.id && t.region !== null).map(t => t.id);
  if (moved.length) out.push('linked pair: putting one ' + p + ' in Both also placed ' + moved.join(', '));
  let g = u.groups().both;
  if (g.length !== 1 || g[0].full) out.push('a lone tile in Both is not shown waiting for its partner: ' + JSON.stringify(g));
  const lone = document.querySelector('#venn .ptile.lone');
  if (!lone) out.push('a lone tile in Both is not drawn as waiting (dashed)');
  // a tile of another prime does not pair with it
  const other = ts.find(t => t.letter === 'b' && t.prime !== p);
  if (other) { u.select(other.id); u.tapRegion('both'); if (u.groups().both.some(x => x.full)) out.push('two different primes made a pair in Both'); u.sendBack(other.id); }
  // the partner, placed with key 2: the two become one tile in both colours
  u.select(b.id);
  document.dispatchEvent(new KeyboardEvent('keydown', { key: '2', bubbles: true }));
  if (reg(b.id) !== 'both') out.push('key 2 did not put the selected tile in Both');
  g = u.groups().both;
  if (g.length !== 1 || !g[0].full || g[0].letters.split('').sort().join('') !== 'ab') out.push('a prime and its partner in Both are not one two-coloured tile: ' + JSON.stringify(g));
  const pair = document.querySelector('#venn .ptile[data-region="both"]');
  if (!pair || pair.querySelectorAll('.st i[style]').length !== 2) out.push('the pair in Both does not show both numbers\' colours');
  // keys 1 and 3
  const a2 = u.tiles().find(t => t.letter === 'a' && t.region === null), b2 = u.tiles().find(t => t.letter === 'b' && t.region === null);
  if (a2) { u.select(a2.id); document.dispatchEvent(new KeyboardEvent('keydown', { key: '1', bubbles: true })); if (reg(a2.id) !== 'a') out.push('key 1 did not put the selected tile in the first number\'s part'); }
  if (b2) { u.select(b2.id); document.dispatchEvent(new KeyboardEvent('keydown', { key: '3', bubbles: true })); if (reg(b2.id) !== 'b') out.push('key 3 did not put the selected tile in the second number\'s part'); }
  // the three buttons: named by the numbers, at least 44 px tall (in the page's own px)
  const zoom = window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : 1;
  const bs = [...document.querySelectorAll('#regionBtns button')];
  const names = bs.map(x => x.getAttribute('aria-label'));
  if (JSON.stringify(names) !== JSON.stringify([q.nums[0] + ' only', 'Both', q.nums[1] + ' only'])) out.push('the three buttons read ' + JSON.stringify(names));
  bs.forEach(x => { if (x.getBoundingClientRect().height / zoom < 44 - 0.5) out.push('the button "' + x.getAttribute('aria-label') + '" is under 44 px tall'); });
  // nothing in the diagram itself is a target for placing
  if (document.querySelector('#venn .reg, #venn [role="button"], #venn svg [tabindex]')) out.push('the diagram still has tap targets for placing');
  // Stage 1 shows each number in index form and asks no HCF or LCM
  return out; }"""

RULES_ROUTE_JS = r"""() => { const out = [], u = VD.ui, q = u.question();
  const now = () => [...document.querySelectorAll('#route li.is-now')].map(x => x.dataset.step).join(',');
  const strip = [...document.querySelectorAll('#route li[data-step]')].map(x => x.textContent).join(' → ');
  if (strip !== '1. Prime factors → 2. Venn diagram → 3. HCF and LCM') out.push('the route reads ' + JSON.stringify(strip));
  if (u.step() !== 'ladder' || now() !== 'ladder') out.push('From scratch does not start on its ladder step, highlighted (step ' + u.step() + ', route ' + now() + ')');
  if (document.getElementById('ask').textContent !== 'Divide ' + q.nums[0] + ' by a prime that goes into it.') out.push('the ladder\'s instruction reads ' + JSON.stringify(document.getElementById('ask').textContent));
  if (!document.querySelector('#ladders .ladder.is-on .rung .p.ask-p') || document.querySelector('#ladders .ladder.is-on .rung .p.ask-p').textContent !== '?') out.push('the ladder\'s empty rung does not show "?"');
  const lab = document.querySelector('#ladKeys .divide-lab');
  if (!lab || lab.textContent !== 'Divide by') out.push('the primes are not labelled "Divide by"');
  // a prime that does not divide: its own message, and it costs nothing
  const bad = [2, 3, 5, 7].find(p => q.nums[0] % p);
  u.divide(bad);
  const said = document.getElementById('msg').textContent, want = bad + " doesn't go into " + q.nums[0] + ', try another.';
  if (said !== want) out.push('a prime that does not divide says ' + JSON.stringify(said) + ', not ' + JSON.stringify(want));
  if (u.step() !== 'ladder' || u.state() !== 'asking' || u.score() !== 0 || u.ladder().primes[0].length) out.push('a prime that does not divide changed the step, the state, the score or the ladder');
  // the active ladder's outline ends above the primes to divide by
  const on = document.querySelector('#ladders .ladder.is-on').getBoundingClientRect(), keys = document.getElementById('ladKeys').getBoundingClientRect();
  if (on.bottom > keys.top - 4) out.push('the active ladder\'s outline reaches the "Divide by" buttons');
  u.ladderAll();
  if (u.step() !== 'venn' || now() !== 'venn') out.push('after both ladders reach 1 the step is ' + u.step() + ' and the route shows ' + now());
  const tray = [...document.querySelectorAll('#tray .tile')].map(x => Number(x.dataset.val)).sort((x, y) => x - y).join(',');
  const fact = q.fact[0].concat(q.fact[1]).sort((x, y) => x - y).join(',');
  if (tray !== fact) out.push('the tray holds ' + tray + ', not the ladders\' primes ' + fact);
  u.placeAll(true); u.check();
  if (u.step() !== 'hcf' || now() !== 'read') out.push('after the diagram the step is ' + u.step() + ' and the route shows ' + now());
  u.type(q.hcf);
  if (u.step() !== 'lcm' || now() !== 'read') out.push('after the HCF the step is ' + u.step() + ' and the route shows ' + now());
  return out; }"""

RULES_S6_JS = r"""() => { const out = [], u = VD.ui, q = u.question(), v = u.venn();
  if (u.step() !== 'choose') out.push('Stage 6 does not start on its HCF or LCM choice');
  if (!v || v.mode !== 'display') out.push('Stage 6 does not show a filled Venn with the word problem');
  const g = u.groups(), same = R => JSON.stringify(g[R].map(x => x.prime).sort((x, y) => x - y)) === JSON.stringify(q.regions[R]);
  if (!['a', 'both', 'b'].every(same)) out.push('Stage 6\'s Venn is not the item\'s own: ' + JSON.stringify(g));
  const pad = [...document.querySelectorAll('#game button')].filter(b => b.id === 'scratchBtn' || /show a venn|scratch/i.test(b.textContent));
  if (pad.length) out.push('scratch pad: Stage 6 offers "' + pad[0].textContent + '"');
  if (document.querySelector('#tray .tile') && document.querySelector('#tray').getClientRects().length) out.push('scratch pad: Stage 6 has a tray of tiles to place');
  return out; }"""

RULES_S7_JS = r"""() => { const out = [], u = VD.ui, q = u.question();
  if (u.step() !== 'pick') out.push('Stage 7 does not start on its pick step');
  const zoom = window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : 1;
  const cards = [...document.querySelectorAll('#cards .card')];
  const want = q.powers.reduce((n, pw) => n + Object.keys(pw).length, 0);
  if (cards.length !== want) out.push('Stage 7 shows ' + cards.length + ' cards, not one for each prime power (' + want + ')');
  cards.forEach(c => { const r = c.getBoundingClientRect(); if (r.height / zoom < 44 - 0.5 || r.width / zoom < 44 - 0.5) out.push('a card is under 44 px'); if (Number(c.dataset.power) < 1) out.push('a card shows a power of 0'); });
  if (document.querySelector('#pickStep input, #cards input')) out.push('Stage 7 has boxes for powers');
  if (document.getElementById('rows3') || document.querySelectorAll('#venn .circ').length > 2) out.push('Stage 7 draws more than two circles');
  // tapping builds the index form
  const ans = q.answer_powers, ps = Object.keys(ans).map(Number).sort((x, y) => x - y);
  const tex = pw => Object.keys(pw).map(Number).sort((x, y) => x - y).map(p => pw[p] === 1 ? String(p) : p + '^{' + pw[p] + '}').join(' \\times ');
  const built = () => document.getElementById('built').dataset.src;
  const so = {};
  for (const p of ps) {
    const row = q.powers.findIndex(pw => pw[p] === ans[p]);
    u.tapCard(row, p); so[p] = ans[p];
    if (built() !== tex(so)) out.push('after tapping ' + p + ' the index form reads ' + JSON.stringify(built()) + ', not ' + JSON.stringify(tex(so)));
  }
  // another power of the same prime moves the pick; the same card again takes it off
  const p0 = ps[0], rows = q.powers.map((pw, i) => [i, pw[p0] || 0]).filter(x => x[1]);
  const otherRow = rows.find(x => x[1] !== ans[p0]);
  if (otherRow) { u.tapCard(otherRow[0], p0); if (u.picked()[p0] !== otherRow[1]) out.push('a second card of the same prime did not move the pick'); u.tapCard(q.powers.findIndex(pw => pw[p0] === ans[p0]), p0); }
  if (JSON.stringify(u.picked()) !== JSON.stringify(ans)) out.push('the picked powers are ' + JSON.stringify(u.picked()) + ', not ' + JSON.stringify(ans));
  u.checkPick();
  if (u.step() !== 'value' || u.state() !== 'asking') out.push('after the right powers the step is ' + u.step() + ', not the value step');
  if (document.getElementById('ask').textContent !== 'Now work out its value.') out.push('the value step asks ' + JSON.stringify(document.getElementById('ask').textContent));
  const box = [...document.querySelectorAll('#boxStep input')].filter(e => e.getClientRects().length);
  if (box.length !== 1) out.push('the value step shows ' + box.length + ' boxes');
  return out; }"""

CALC_JS = r"""(m) => { const out = [], c = VD.ui.calc(), map = JSON.parse(document.getElementById('maffs-calc-stages').textContent);
  const head = document.getElementById('calcBadge'), own = document.querySelector('#stageList .calc-badge[data-stage="' + m + '"]');
  if (!own) out.push(m + ': no badge on its stage button');
  else if (head.getAttribute('data-calc') !== own.getAttribute('data-calc') || head.textContent !== own.textContent || !head.getClientRects().length) out.push(m + ': the header badge reads ' + JSON.stringify(head.textContent) + ', not the stage\'s own ' + JSON.stringify(own.textContent));
  const want = map[m];
  const shown = [c.basicShown ? 'basic' : null, c.scientificShown ? 'scientific' : null].filter(Boolean);
  const expect = want === 'required' ? ['basic'] : want === 'scientific' ? ['scientific'] : [];
  if (JSON.stringify(shown) !== JSON.stringify(expect)) out.push(m + ': calculator on screen: ' + JSON.stringify(shown) + ' on a stage whose map says "' + want + '"');
  const sci = document.querySelector('#calcWrapS .maffs-calc.scientific'), basicSci = document.querySelector('#calcWrapB .maffs-calc.scientific');
  if (want === 'scientific' && !sci) out.push(m + ': the calculator has no scientific keys');
  if (basicSci) out.push(m + ': the basic calculator carries scientific keys');
  return [out, map, own ? [own.getAttribute('data-calc'), own.textContent] : null]; }"""


def check_rules(page, by_stage, out):
    def run(js, tag, *args):
        try:
            got = page.evaluate(js, *args)
        except Exception as e:  # noqa: BLE001
            out.append('%s threw: %s' % (tag, str(e).splitlines()[0][:220]))
            return None
        return got

    for f in run(RULES_FRESH_JS, 'fresh page') or []:
        out.append('fresh page: %s' % f)
    # Stage 1: an item with a prime at different powers, so pairs and leftovers of one prime are both in play
    q1 = next(q for q in by_stage[0] if differ(*q['fact']))
    page.evaluate('(id) => VD.ui.preview(id)', q1['id'])
    shown = page.evaluate("() => [...document.querySelectorAll('#tray .tlabel')].map(e => { const a = e.querySelector('annotation'); return a ? a.textContent : e.textContent; })")
    want = ['%d = %s' % (n, index_tex(collections.Counter(factor(n)))) for n in q1['nums']]
    if shown != want:
        out.append('%s: Stage 1 shows the numbers as %s, not in index form %s' % (q1['id'], shown, want))
    if page.evaluate("document.querySelector('#boxStep input') && document.querySelector('#boxStep').getClientRects().length > 0"):
        out.append('%s: Stage 1 asks for a typed answer' % q1['id'])
    for f in run(RULES_PLACE_JS, 'placing') or []:
        out.append('%s placing: %s' % (q1['id'], f))
    # a lone tile at Check is half_a_pair
    page.evaluate('(id) => VD.ui.preview(id)', q1['id'])
    w = placement(q1, 'lone')
    ran = page.evaluate(RUN_JS, js_plan([('venn', w)]))
    a = page.evaluate(SCREEN_JS)
    if ran['why'] or a['why'] != 'wrong' or [k for k, _ in a['errs']] != ['half_a_pair'] or venn_key(q1, w) != 'half_a_pair':
        out.append('%s: a lone tile in Both at Check gives %s %s, not wrong with half_a_pair' % (q1['id'], a['why'], a['errs']))
    # Stages 4 and 5: the route
    for st in (4, 5):
        q = by_stage[st - 1][0]
        page.evaluate('(id) => VD.ui.preview(id)', q['id'])
        for f in run(RULES_ROUTE_JS, 'route') or []:
            out.append('%s route: %s' % (q['id'], f))
    keys = page.evaluate("() => { VD.ui.preview('s5-01'); return [...document.querySelectorAll('#ladKeys button')].map(b => Number(b.dataset.val)); }")
    need = sorted({p for q in by_stage[4] for n in q['nums'] for p in factor(n)})
    if not set(need) <= set(keys):
        out.append('stage 5: the ladder offers %s, but its numbers need %s' % (keys, need))
    # Stage 6
    q = by_stage[5][0]
    page.evaluate('(id) => VD.ui.preview(id)', q['id'])
    for f in run(RULES_S6_JS, 'stage 6') or []:
        out.append('%s: %s' % (q['id'], f))
    # Stage 7: a two-number and a three-number item
    for q in (by_stage[6][0], by_stage[6][-1]):
        page.evaluate('(id) => VD.ui.preview(id)', q['id'])
        for f in run(RULES_S7_JS, 'stage 7') or []:
            out.append('%s: %s' % (q['id'], f))
    # every stage: its badge on the start screen and in the header, and only the calculator its map allows. In this
    # order a calculator stage has always been played before a non-calculator one comes round again.
    for m in MODES + ['stage-1', 'stage-4', 'stage-6']:
        page.evaluate("(id) => VD.ui.preview(id)", 's%s-01' % m[-1])
        got = run(CALC_JS, m, m)
        if got is None:
            continue
        faults, page_map, own = got
        out.extend(faults)
        if page_map != CALC:
            out.append('the page\'s calculator map is %s, not the contract\'s' % page_map)
        if own != list(BADGE[CALC[m]]):
            out.append('%s: its badge is %s, not %s' % (m, own, list(BADGE[CALC[m]])))
    titles = page.evaluate("() => [...document.querySelectorAll('#stageList .stage-btn')].map(b => [b.dataset.mode, b.querySelector('.t').textContent])")
    if [t[0] for t in titles] != MODES or 'Higher' not in titles[-1][1]:
        out.append('the start screen\'s stages are %s' % titles)


def play(page, m, by_id, out):
    st = int(m[-1])
    lines = page.evaluate('VD.LINES')
    page.evaluate('() => { window.__ev = []; window.__sub = []; }')
    page.evaluate("(m) => document.querySelector('#stageList .stage-btn[data-mode=\"' + m + '\"]').click()", m)
    seen, right = [], 0
    for k in range(PER):
        qd = page.evaluate('VD.ui.question()')
        tag = '%s question %d (%s)' % (m, k + 1, qd and qd['id'])
        if page.evaluate('VD.ui.state()') != 'asking' or not qd:
            out.append('%s: no question on screen' % tag)
            return
        q = by_id.get(qd['id'])
        if not q or q['stage'] != st:
            out.append('%s: not an item of stage %d' % (tag, st))
            return
        seen.append(q['id'])
        sc = scenarios(q, True)
        wrongs = [s for s in sc if not s[1]]
        pick = sc[0] if k % 2 == 0 else wrongs[k % len(wrongs)]
        ran = page.evaluate(RUN_JS, js_plan(pick[0]))
        if ran['why']:
            out.append('%s: %s' % (tag, ran['why']))
            return
        a = page.evaluate(SCREEN_JS)
        read_screen(tag, q, pick, a, ran, lines, out, True)
        right += pick[1]
        if a['score'] != right:
            out.append('%s: the score reads %d, expected %d' % (tag, a['score'], right))
        page.evaluate('VD.ui.next()')
    if page.evaluate('VD.ui.state()') != 'over':
        out.append('%s: the run did not finish after %d questions' % (m, PER))
        return
    if len(set(seen)) != PER:
        out.append('%s: the run served %s, not %d different items' % (m, seen, PER))
    ev = page.evaluate('window.__ev')
    sub = page.evaluate('window.__sub')
    done = [p for n, p in ev if n == 'game_completed']
    if len(done) != 1 or done[0].get('score') != right or done[0].get('mode') != m or done[0].get('level') != 'ks3':
        out.append('%s: game_completed %s, expected one with score %d, mode %s, level ks3' % (m, done, right, m))
    if sub != [[SLUG, m, right, PER]]:
        out.append('%s: the leaderboard got %s, expected one submission on %s with %d of %d' % (m, sub, m, right, PER))
    qa = [p for n, p in ev if n == 'question_answered']
    if [p.get('question_id') for p in qa] != seen or [p.get('correct') for p in qa] != [k % 2 == 0 for k in range(PER)]:
        out.append('%s: question_answered events %s do not match the run' % (m, [(p.get('question_id'), p.get('correct')) for p in qa]))
    started = [p for n, p in ev if n == 'game_started']
    if len(started) != 1 or started[0].get('mode') != m:
        out.append('%s: game_started %s' % (m, started))
    extra = sorted({n for n, _ in ev} - EVENTS)
    if extra:
        out.append('%s: events the contract does not allow: %s' % (m, extra))
    shown = page.evaluate("() => ({ score: document.getElementById('resScore').textContent, of: document.getElementById('resOf').textContent, on: document.getElementById('results').classList.contains('active'), next: document.getElementById('nextStageBtn').hidden })")
    if not shown['on'] or shown['score'] != str(right) or shown['of'] != 'out of %d' % PER or shown['next'] != (st == STAGES):
        out.append('%s: the results screen shows %s, expected %d out of %d' % (m, shown, right, PER))
    page.evaluate("document.getElementById('menuBtn').click()")


def check(html, out, units, shard=None, sample=None, mod_src=None):
    unit = shard.unit if shard is not None else (lambda uid: contextlib.nullcontext())
    info = {}
    if not units:
        return info
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            by_stage = None
            for uid in ['bank'] + [u for u in units if u != 'bank']:
                ctxm = unit(uid) if uid in units else contextlib.nullcontext()
                with ctxm:
                    parts_ = uid.split(' ')
                    size = tuple(int(x) for x in parts_[1].split('x')) if len(parts_) > 1 else (375, 667)
                    aa = len(parts_) > 2 and parts_[2] == 'Aa'
                    try:
                        br, page, errs = open_page(pw, base, html, size, aa, mod_src)
                    except Exception as e:  # noqa: BLE001
                        out.append('%s: the page did not load: %s' % (uid, str(e).splitlines()[0][:200]))
                        continue
                    try:
                        if uid == 'bank':
                            mine = []
                            by_stage = check_bank(page, mine, info)
                            if 'bank' in units:
                                out.extend(mine)
                        elif by_stage is None:
                            out.append('%s: not run, the bank could not be read' % uid)
                        elif uid.startswith('rules'):
                            check_rules(page, by_stage, out)
                            info['rules'] = True
                        elif uid.startswith('play'):
                            by_id = {q['id']: q for qs in by_stage for q in qs}
                            for m in MODES:
                                play(page, m, by_id, out)
                            info['played'] = len(MODES)
                        else:
                            some = by_stage[int(parts_[3][1:]) - 1]
                            if sample:
                                some = some[:sample]
                            check_fit(page, some, size, aa, out, info)
                    except Exception as e:  # noqa: BLE001
                        out.append('%s threw: %s' % (uid, str(e).splitlines()[0][:220]))
                    out.extend('page error (%s): %s' % (uid, e) for e in errs if 'production host' not in e)
                    br.close()
    finally:
        proc.terminate()
    return info


# ---------------------------------------------------------------- the self-test: the contract's six plants (step 5)
def mod_edit(old, new, name):
    """The module with one line of its Venn part changed, so the bank it builds is the faulty one."""
    return pc.apply_plant(open(MODULE, encoding='utf-8').read(), old, new, name=name)


def mod_item(js):
    """The module with one item changed after it is built: venn() wrapped so its first call for a stage mutates it. (A
    fault in how Stage 7 is built would be stopped by the module's own check before this script saw an item.)"""
    src = open(MODULE, encoding='utf-8').read()
    return src + '\n(function () { var M = globalThis.MaffsHcfLcm, f = M.venn, done = {};\n  M.venn = function (n) { var r = f(n); if (!done[n]) { done[n] = 1; (function (items) { %s })(r); } return r; };\n})();\n' % js


PLANTS = [
    ('a colour lock restored', 'page',
     [("    var t = V.sel;\n    if (!roomIn(t, R))", "    var t = V.sel;\n    if (R !== 'both' && R !== t.letter) return;\n    if (!roomIn(t, R))")],
     'rules 375x667', r'colour lock: a tile of \d+ could not be put in'),
    ('a linked pair restored', 'page',
     [("    t.region = R; t.seq = ++V.seq;\n    V.sel = null;",
       "    t.region = R; t.seq = ++V.seq;\n    if (R === 'both') { var mate = V.tiles.filter(function (x) { return x.letter !== t.letter && x.prime === t.prime && x.region === null; })[0]; if (mate) { mate.region = R; mate.seq = ++V.seq; } }\n    V.sel = null;")],
     'rules 375x667', r'linked pair: putting one \d+ in Both also placed'),
    ('a small-stage LCM over 360', 'module',
     ("var V_SMALL = { lo: 12, hi: 100, primes: [2, 3, 5, 7], minFactors: 3, lcmMax: 360 };",
      "var V_SMALL = { lo: 12, hi: 100, primes: [2, 3, 5, 7], minFactors: 3, lcmMax: 1800 };"),
     'bank', r'^s[1246]-\d+: LCM \d+ is over 360'),
    ('a Stage 7 HCF that takes the higher power', 'item',
     "if (n === 7) { var q = items[0], hp = {}; Object.keys(q.answer_powers).forEach(function (p) { hp[p] = Math.max.apply(null, q.powers.map(function (pw) { return pw[p] || 0; })); });"
     " q.answer_powers = hp; q.answer = Object.keys(hp).reduce(function (v, p) { return v * Math.pow(Number(p), hp[p]); }, 1); }",
     'bank', r'^s7-01: answer_powers .* are not the HCF'),
    ('a scratch pad on Stage 6', 'page',
     [('      <div id="chooseStep" class="choose" role="group" aria-label="HCF or LCM" hidden></div>\n',
       '      <div id="chooseStep" class="choose" role="group" aria-label="HCF or LCM" hidden></div>\n      <div class="row"><button class="btn" type="button" id="scratchBtn">Show a Venn</button></div>\n')],
     'rules 375x667', r'scratch pad: Stage 6 offers "Show a Venn"'),
    ('a calculator mounted on Stage 1', 'page',
     [("  function setCalc() {\n    var v = CALC[mode];", "  function setCalc() {\n    var v = mode === 'stage-1' ? 'required' : CALC[mode];")],
     'rules 375x667', r"stage-1: calculator on screen: \[\"basic\"\] on a stage whose map says \"not allowed\""),
]


def selftest(html, plants=None, shard=None):
    ok = True
    for what, kind, edit, unit_id, want in (PLANTS if plants is None else plants):
        with (shard.unit('plant: ' + what) if shard is not None else contextlib.nullcontext()):
            src, mod = html, None
            try:
                if kind == 'page':
                    for old, new in edit:
                        src = pc.apply_plant(src, old, new, name=what)
                elif kind == 'module':
                    mod = mod_edit(edit[0], edit[1], what)
                else:
                    mod = mod_item(edit)
            except pc.StalePlant as e:
                print('  self-test %-48s *** %s ***' % (what, e))
                ok = False
                continue
            got, err = [], None
            try:
                check(src, got, [unit_id], mod_src=mod)
            except Exception as e:  # noqa: BLE001
                err = e
            hit = [g for g in got if re.search(want, g)]
            caught = pc.is_caught(hit, err)
            print('  self-test %-48s %s' % (what, ('caught: ' + hit[0][:110]) if caught else '*** MISSED ***' + (' (other: %s)' % got[0][:140] if got else '') + (' (error: %s)' % err if err else '')))
            ok = caught and ok
    return ok


def main():
    ap = argparse.ArgumentParser()
    bc.shard_args(ap)
    ap.add_argument('--selftest', action='store_true', help='the planted faults only')
    ap.add_argument('--counts', action='store_true', help='print, for each stage, how many pairs share a prime at different powers and how many share nothing')
    args = ap.parse_args()
    shard = bc.Shard(__file__, args)
    # A fit unit is one stage at one size and mode, so that no one CI line carries a whole size.
    units = ['bank', 'rules 375x667', 'play 375x667'] + ['fit %dx%d %s s%d' % (s + (m, n)) for s in SIZES for m in ('normal', 'Aa') for n in range(1, STAGES + 1)]
    if args.selftest:
        units = []
    if args.counts:
        units = ['bank']
    mine = shard.pick(units + ['plant: ' + p[0] for p in PLANTS])
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    html = open(GAME, encoding='utf-8').read()
    out = []
    run = [u for u in units if u in mine]
    info = check(html, out, run, shard) if run else {}
    if 'bank' in info and 'bank' in run:
        print('%s: %d items from MaffsHcfLcm.venn(1..7), held to their hash; every region, HCF, LCM, answer, power and slip worked out again here; every line used' % (SLUG, info['bank']))
        if args.counts:
            for n, (d, c) in sorted(info['counts'].items()):
                print('  stage %d: %d of 48 pairs share a prime at different powers; %d share nothing (HCF 1)' % (n, d, c))
    if 'rules' in info:
        print('%s: the rules in play at 375x667: no colour lock, no linked pairs, pairs made in Both, keys 1 to 3, the route, Stage 6\'s filled Venn, Stage 7\'s taps, each stage\'s badge and calculator' % SLUG)
    if 'played' in info:
        print('%s: %d stages played to the end at 375x667 (right and wrong in turn)' % (SLUG, info['played']))
    for tag, n, worst in info.get('fit', []):
        print('%s: %d answer screens at %s; the least room above the fold: %s' % (SLUG, n, tag, ('%d px (%s, %s)' % worst) if worst else 'none measured'))
    ok = True if args.counts else selftest(html, [p for p in PLANTS if 'plant: ' + p[0] in mine], shard)
    for f in out[:80]:
        print('FAIL  ' + f)
    if len(out) > 80:
        print('FAIL  ... and %d more' % (len(out) - 80))
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if out or not ok else 'PASS')
    return 1 if out or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
