#!/usr/bin/env python3
# ci-shards: Venn Diagrams AGAIN? (the 240 items of MaffsHcfLcm.venn read in Chromium and held to the contract's SHA-256s, file and output; every region, HCF, LCM, answer, slip, power and count worked out again with this script's own factorising, gcd and lcm, never the module's; LINES exactly the contract's eighteen, every one used; every stage played to the end, the score, one game_completed and one submission, a linked pair, a tile kept to its own number's circles and a refused ladder prime; for every item, every answer, right or wrong: its own line, the right answer, the working and Next above the fold, the choices locked, every placed tile inside its region and clear of the lines and the other tiles, at 375x667, 390x844, 1280x720 and 1366x768, normal and Aa; fault-injection self-test) | | 8
# ci-deps: games/venn-diagrams-again/ schools/assets/hcf-lcm-gen.js
r"""Independent verification for Venn Diagrams AGAIN? (games/venn-diagrams-again/), contract VENN-DIAGRAMS-AGAIN-BUILD
(29 Nov 2026). SR-30: checked from its first PR.

WHAT THIS DOES NOT TRUST
-------------------------------------------------------------------------------
The game's 240 items are MaffsHcfLcm.venn(1..5), a block of schools/assets/hcf-lcm-gen.js, the HCF and LCM topic's one
source (Jon, 29 Nov 2026). This script never re-implements that module: it reads the items from it in Chromium (as
scripts/gen-six-ps.py reads bank()), holds the file and the output to the contract's SHA-256s, and then works everything
out again with its own code (trial division, math.gcd, math.lcm):

  Bank     the file's and the output's hashes; 48 items a stage, ids unique.
  Two      a + both and b + both are each number's prime factors (multisets); a and b share no prime; hcf and lcm are
  numbers  gcd and lcm; Stage 4's answer is the one "want" names and its text holds both numbers.
  Three    each number is the product of every region whose key holds its letter; hcf and lcm of all three.
  Stage 5  other_number: gcd and lcm of given and answer are hcf and lcm, and no other whole number up to lcm gives them;
           missing_powers: the two hidden powers are the only pair from 0 to 8 that gives hcf_powers and lcm_powers, and
           A and B differ; index_form: hcf_powers and lcm_powers give gcd and lcm of A and B, some prime is in both at
           different powers.
  Slips    every slip's value differs from its answer and from every other slip of that answer.
  Counts   the contract's counts for each stage (5a), and no pair of numbers twice in a stage of stages 1-4.
  Lines    LINES in the page is exactly the contract's eighteen, word for word; every slip key in the bank has a line;
           every line is used (by the bank's slips, the diagram's three, the ladder's and the button's).
  Play     at 375x667 every stage played to the end, ten different items of that stage, right and wrong in turn; Stage 1
           checks a linked pair moves together and only to the middle, and a tile goes only to its own number's regions;
           Stage 3 checks a refused prime shows ladder_refused and leaves the score; the score is the right answers, one
           game_completed, one submission on the run's board, and no events but game_started, question_answered (the
           item's id, once an item) and game_completed.
  Fit      at the four sizes, normal and Aa, every item's right answer and wrong answers: the screen marked as it should be;
           at 375x667 normal every slip, each showing exactly its LINES line (worked out here from what was pressed or
           placed), the right answer (in the working, with no line of its own, wherever the working states it: Amendment
           1, change 3), the working (the contract's, built here) and Next; at every size the feedback and
           Next end above the fold (viewport less the fixed footer, page coordinates), no sideways scroll, the answered
           controls locked; every placed tile on screen (the student's diagram, the right one drawn after a wrong one, and
           Stage 2's filled one) has its box inside each circle its region is in and outside every other, clear of each
           line, of every other tile, and at least 36 px.

Work units: "bank" (Chromium, one page), "play 375x667", "fit <W>x<H> <normal|Aa> s<N>" (forty: a stage at a size
and mode) and "plant: <what>".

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
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'venn-diagrams-again'
GAME = os.path.join(ROOT, 'games', SLUG, 'index.html')
MODULE = os.path.join(ROOT, 'schools', 'assets', 'hcf-lcm-gen.js')
MODULE_SHA = 'e48c7de2771913ab8513d394f4d1ce912d2b1d23f5958537d2445dd09143da02'     # Amendment 1, change 1
OUTPUT_SHA = '70c18fda1641c68a27aa16b855e98c88c3cf1d0d569ee84027127aa7fb493d73'
MODES = ['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5']
PER = 10
SIZES = [(375, 667), (390, 844), (1280, 720), (1366, 768)]
# One answer's whole plan (every tile placed, then marked) on the page. The three-circle layout search once blocked the
# page for 17 to 133 s on a wrong diagram at 375x667 (found 30 Nov 2026 from CI's times); it now takes about 1 s at worst
# here. The limit is loose so a slow CI runner never trips it, and tight enough that the old search always would.
SLOW_S = 8
EVENTS = {'game_started', 'question_answered', 'game_completed'}
MIN_TILE = 36

LINES_WANT = {
    'counted_twice': "A shared prime goes in the middle once, not in both circles.",
    'repeats_unmatched': "Match the repeats: only as many of each prime as both numbers have go in the middle.",
    'wrong_region': "Some primes are in the wrong part of the diagram.",
    'ladder_refused': "That prime doesn't divide it. Try another.",
    'swapped': "Those are the other way round: the HCF is the small one, the LCM the big one.",
    'product': "Multiplying the numbers gives a common multiple, but not the lowest.",
    'hcf_one': "They do share a prime, so the HCF isn't 1.",
    'largest_shared_only': "The HCF is every shared prime multiplied, not just the biggest one.",
    'larger_number': "The LCM has to be a multiple of both numbers.",
    'wrong_operation': "Wrong one: think about whether the answer goes into the numbers, or the numbers go into it.",
    'pair_hcf': "That's the HCF of two of them. The HCF goes into all three.",
    'pair_lcm': "That's the LCM of two of them. The LCM is a multiple of all three.",
    'h_times_l': "HCF × LCM is the two numbers multiplied: divide by the number you know.",
    'l_over_h': "Close: divide HCF × LCM by the number you know.",
    'l_over_a_only': "Close: multiply by the HCF before dividing.",
    'powers_swapped': "Swapped: the HCF takes the smaller power of each prime, the LCM the larger.",
    'powers_wrong': "Check each prime's power: smaller for the HCF, larger for the LCM.",
    'not_this_time': "Not this time.",
}
INSIDE = {'a': [0], 'b': [1], 'c': [2], 'both': [0, 1], 'ab': [0, 1], 'ac': [0, 2], 'bc': [1, 2], 'abc': [0, 1, 2]}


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


def from_powers(pw):
    return prod(int(p) ** e for p, e in pw.items())


def tex_times(xs):
    return ' \\times '.join(str(x) for x in xs)


def index_tex(pw):
    ks = sorted((int(p) for p, e in pw.items() if e > 0))
    if not ks:
        return '1'
    return ' \\times '.join(str(p) if pw[str(p)] == 1 else '%d^{%d}' % (p, pw[str(p)]) for p in ks)


def letters(R):
    return ['a', 'b'] if R == 'both' else list(R)


# ---------------------------------------------------------------- the bank, checked
def check_items(items, out):
    by = collections.defaultdict(list)
    for q in items:
        by[q['stage']].append(q)
    ids = [q['id'] for q in items]
    if len(set(ids)) != len(ids):
        out.append('bank: ids are not unique')
    for s in range(1, 6):
        if len(by[s]) != 48:
            out.append('bank: stage %d has %d items, not 48' % (s, len(by[s])))
    used_slip_keys = set()

    def slips_ok(tag, ans, slips):
        vals = list(slips.values())
        for k, v in slips.items():
            used_slip_keys.add(k)
            if k not in LINES_WANT:
                out.append('%s: slip %s has no line' % (tag, k))
            if v == ans:
                out.append('%s: slip %s (%s) equals its answer' % (tag, k, v))
        if len(set(vals)) != len(vals):
            out.append('%s: two slips share a value %s' % (tag, vals))

    for q in items:
        t = q['id']
        if q['stage'] <= 4:
            a, b = q['nums']
            R = q['regions']
            if ms(R['a'] + R['both']) != ms(factor(a)) or ms(R['b'] + R['both']) != ms(factor(b)):
                out.append('%s: the regions %s do not rebuild %d and %d' % (t, R, a, b))
            if set(R['a']) & set(R['b']):
                out.append('%s: a and b share a prime outside the middle' % t)
            if q['hcf'] != math.gcd(a, b):
                out.append('%s: hcf %s, gcd is %d' % (t, q['hcf'], math.gcd(a, b)))
            if q['lcm'] != math.lcm(a, b):
                out.append('%s: lcm %s, lcm is %d' % (t, q['lcm'], math.lcm(a, b)))
            if 'fact' in q and (ms(q['fact'][0]) != ms(factor(a)) or ms(q['fact'][1]) != ms(factor(b))):
                out.append('%s: fact %s are not the prime factors' % (t, q['fact']))
            if q['stage'] in (2, 3):
                slips_ok(t + ' HCF', math.gcd(a, b), q['slips_hcf'])
                slips_ok(t + ' LCM', math.lcm(a, b), q['slips_lcm'])
            if q['stage'] == 4:
                want = math.gcd(a, b) if q['want'] == 'hcf' else math.lcm(a, b)
                if q['answer'] != want:
                    out.append('%s: answer %s is not the %s, %d' % (t, q['answer'], q['want'], want))
                if not re.search(r'\b%d\b' % a, q['text']) or not re.search(r'\b%d\b' % b, q['text']):
                    out.append('%s: the text does not hold both numbers' % t)
                slips_ok(t, want, q['slips'])
        elif q['kind'] == 'three':
            R = q['regions']
            for i, L in enumerate('abc'):
                got = prod(p for k, v in R.items() if L in k for p in v)
                if got != q['nums'][i]:
                    out.append('%s: the regions with %s multiply to %d, not %d' % (t, L, got, q['nums'][i]))
            g = math.gcd(*q['nums'])
            l = math.lcm(*q['nums'])
            if q['hcf'] != g or q['lcm'] != l:
                out.append('%s: hcf/lcm %s/%s, should be %d/%d' % (t, q['hcf'], q['lcm'], g, l))
            slips_ok(t + ' HCF', g, q['slips_hcf'])
            slips_ok(t + ' LCM', l, q['slips_lcm'])
        elif q['kind'] == 'other_number':
            G, N = q['given'], q['answer']
            if math.gcd(G, N) != q['hcf'] or math.lcm(G, N) != q['lcm']:
                out.append('%s: gcd/lcm of %d and %d are not %s/%s' % (t, G, N, q['hcf'], q['lcm']))
            others = [x for x in range(1, q['lcm'] + 1) if x != N and math.gcd(G, x) == q['hcf'] and math.lcm(G, x) == q['lcm']]
            if others:
                out.append('%s: other numbers also fit: %s' % (t, others[:5]))
            slips_ok(t, N, q['slips'])
        elif q['kind'] == 'missing_powers':
            A, B, H, L = q['a_powers'], q['b_powers'], q['hcf_powers'], q['lcm_powers']
            (la, pa), (lb, pb) = q['hidden']
            sols = []
            for x in range(9):
                for y in range(9):
                    a2, b2 = dict(A), dict(B)
                    a2[str(pa)] = x
                    b2[str(pb)] = y
                    ps = set(a2) | set(b2)
                    if all(min(a2.get(p, 0), b2.get(p, 0)) == H.get(p, 0) and max(a2.get(p, 0), b2.get(p, 0)) == L.get(p, 0) for p in ps):
                        sols.append([x, y])
            if sols != [q['answer']]:
                out.append('%s: the hidden powers have %d solution(s) %s, the answer is %s' % (t, len(sols), sols[:4], q['answer']))
            if A == B:
                out.append('%s: A and B are the same number' % t)
            av, bv = from_powers(A), from_powers(B)
            if from_powers(H) != math.gcd(av, bv) or from_powers(L) != math.lcm(av, bv):
                out.append('%s: the HCF and LCM powers are not gcd/lcm of %d and %d' % (t, av, bv))
        elif q['kind'] == 'index_form':
            A, B = q['a_powers'], q['b_powers']
            av, bv = from_powers(A), from_powers(B)
            if from_powers(q['hcf_powers']) != math.gcd(av, bv) or from_powers(q['lcm_powers']) != math.lcm(av, bv):
                out.append('%s: hcf_powers/lcm_powers are not gcd/lcm of %d and %d' % (t, av, bv))
            if not any(A.get(p, 0) and B.get(p, 0) and A[p] != B[p] for p in set(A) | set(B)):
                out.append('%s: no prime in both at different powers' % t)
        else:
            out.append('%s: unknown kind %r' % (t, q.get('kind')))
    # the counts (5a)
    s1, s2, s3, s4, s5 = (by[i] for i in range(1, 6))

    def rep(q):
        ca, cb = collections.Counter(factor(q['nums'][0])), collections.Counter(factor(q['nums'][1]))
        return any(ca[p] and cb[p] and ca[p] != cb[p] for p in ca)
    if len(s1) == 48:
        if [q['linked'] for q in s1] != [True] * 24 + [False] * 24:
            out.append('stage 1: items 1-24 are not linked and 25-48 unlinked')
        if sum(rep(q) for q in s1[24:]) < 12:
            out.append('stage 1: fewer than 12 unlinked items share a prime at different powers')
    if sum(q['hcf'] == 1 for q in s2) != 4:
        out.append('stage 2: %d items with HCF 1, not 4' % sum(q['hcf'] == 1 for q in s2))
    if sum(q['nums'][0] % q['nums'][1] == 0 or q['nums'][1] % q['nums'][0] == 0 for q in s2) != 2:
        out.append('stage 2: not exactly 2 items where one number divides the other')
    if [q['show'] for q in s2].count('list') != 24 or [q['show'] for q in s2].count('powers') != 24:
        out.append('stage 2: not 24 "list" and 24 "powers"')
    if any(q['lcm'] > 1000 for q in s2 + s3):
        out.append('stages 2-3: an LCM over 1000')
    for q in s3:
        if any(not 12 <= n <= 150 or any(p not in (2, 3, 5, 7) for p in factor(n)) for n in q['nums']):
            out.append('%s: %s is outside 12-150 over 2, 3, 5 and 7' % (q['id'], q['nums']))
    if sum(rep(q) for q in s3) < 24:
        out.append('stage 3: fewer than 24 items share a prime at different powers')
    if [q['want'] for q in s4].count('hcf') != 24:
        out.append('stage 4: not 24 HCF and 24 LCM')
    ctx = collections.Counter(q['context'] for q in s4)
    if sorted(ctx.values()) != [6] * 8:
        out.append('stage 4: contexts %s, not 6 each of 8' % dict(ctx))
    if any(q['want'] == 'lcm' and q['answer'] > 400 for q in s4):
        out.append('stage 4: an LCM answer over 400')
    kinds = collections.Counter(q.get('kind') for q in s5)
    if kinds != {'three': 16, 'other_number': 8, 'missing_powers': 8, 'index_form': 16}:
        out.append('stage 5: kinds %s' % dict(kinds))
    if sum(q.get('centre_given') is True for q in s5) != 8:
        out.append('stage 5: not 8 three-number items with the centre given')
    for s in (1, 2, 3, 4):
        pairs = [tuple(sorted(q['nums'])) for q in by[s]]
        if len(set(pairs)) != len(pairs):
            out.append('stage %d: a pair of numbers is repeated' % s)
    return used_slip_keys


def lines_of(html):
    m = re.search(r'var LINES = \{(.*?)\n  \};', html, re.S)
    if not m:
        return None
    return dict(re.findall(r'^\s*(\w+): "((?:[^"\\]|\\.)*)",?$', m.group(1), re.M))


READ_JS = r"""() => { const out = []; for (let n = 1; n <= 5; n++) for (const it of MaffsHcfLcm.venn(n)) out.push(JSON.stringify(it)); return out; }"""


def check_bank(page, html, mod_src, out, info):
    if hashlib.sha256(mod_src.encode('utf-8')).hexdigest() != MODULE_SHA:
        out.append('module: schools/assets/hcf-lcm-gen.js is not the contract\'s file (sha256 %s)' % hashlib.sha256(mod_src.encode('utf-8')).hexdigest()[:12])
    lines = page.evaluate(READ_JS)
    blob = ''.join(ln + '\n' for ln in lines).encode('utf-8')
    if hashlib.sha256(blob).hexdigest() != OUTPUT_SHA:
        out.append('module: venn(1..5) output is not the contract\'s (sha256 %s, %d items)' % (hashlib.sha256(blob).hexdigest()[:12], len(lines)))
    items = [json.loads(ln) for ln in lines]
    used = check_items(items, out)
    got = lines_of(html)
    if got != LINES_WANT:
        if got is None:
            out.append('LINES: not found in the page')
        else:
            for k in sorted(set(got) | set(LINES_WANT)):
                if got.get(k) != LINES_WANT.get(k):
                    out.append('LINES %s: %r, not %r' % (k, got.get(k), LINES_WANT.get(k)))
    used |= {'counted_twice', 'repeats_unmatched', 'wrong_region', 'ladder_refused', 'wrong_operation', 'not_this_time',
             'powers_swapped', 'powers_wrong'}
    for k in sorted(set(LINES_WANT) - used):
        out.append('LINES %s: never used' % k)
    info['bank'] = len(items)
    return items


# ---------------------------------------------------------------- expected screens, built here
def working(q):
    w = []
    if q['stage'] == 4:
        w.append('It has to go into both numbers exactly: a common factor, so the HCF.' if q['want'] == 'hcf'
                 else 'It has to be in both times tables: a common multiple, so the LCM.')
    k = q.get('kind')
    if k == 'other_number':
        w.append('HCF × LCM = the two numbers multiplied, so the other number is \\(%d \\times %d \\div %d = %d\\).' % (q['hcf'], q['lcm'], q['given'], q['answer']))
    elif k in ('missing_powers', 'index_form'):
        w.append("The HCF takes each prime's smaller power and the LCM the larger.")
        w.append('HCF = \\(%s\\). LCM = \\(%s\\).' % (index_tex(q['hcf_powers']), index_tex(q['lcm_powers'])))
    elif k == 'three':
        w.append('Shared primes in the centre: \\(%s\\). HCF = the centre multiplied = %d. LCM = everything in the diagram multiplied = %d.'
                 % (tex_times(q['regions']['abc']), math.gcd(*q['nums']), math.lcm(*q['nums'])))
    elif q['regions']['both']:
        w.append('Shared primes in the middle: \\(%s\\). HCF = the middle multiplied = %d. LCM = everything in the diagram multiplied = %d.'
                 % (tex_times(q['regions']['both']), math.gcd(*q['nums']), math.lcm(*q['nums'])))
    else:
        w.append('Nothing is shared, so the HCF is 1 and the LCM is the two numbers multiplied: %d.' % math.lcm(*q['nums']))
    if q['stage'] == 4:      # Stage 4: the answer's own value carries the item's unit (Jon, 30 Nov 2026)
        own = ('HCF = the middle multiplied = %d' % math.gcd(*q['nums']) if q['want'] == 'hcf'
               else 'LCM = everything in the diagram multiplied = %d' % math.lcm(*q['nums']))
        if w[-1].count(own + '.') != 1:
            raise AssertionError('%s: no place for the unit in %r' % (q['id'], w[-1]))
        w[-1] = w[-1].replace(own + '.', '%s %s.' % (own, q['unit']))
    return w


def prime_list(q):
    return sorted({int(p) for p in list(q['a_powers']) + list(q['b_powers'])})


def right_vals(q, step):
    if step == 'read':
        return [math.gcd(*q['nums']), math.lcm(*q['nums'])]
    if step in ('answer', 'other_number'):
        return [q['answer']]
    if step == 'missing_powers':
        return list(q['answer'])
    ps = prime_list(q)
    return [q['hcf_powers'].get(str(p), 0) for p in ps] + [q['lcm_powers'].get(str(p), 0) for p in ps]


def avoid(v, bad):
    x = v + 1
    while x in bad:
        x += 1
    return x


def typed_wrongs(q, step, content):
    """[(values, expected line key, answer text)] for a typed step: each slip, then one value that names none."""
    rv = right_vals(q, step)
    ans = answer_text(q, step)
    out = []
    if step == 'read':
        for k, v in q['slips_hcf'].items():
            out.append(([v, rv[1]], k, ans))
        for k, v in q['slips_lcm'].items():
            out.append(([rv[0], v], k, ans))
        out.append(([avoid(rv[0], set(q['slips_hcf'].values()) | {rv[0]}), rv[1]], 'not_this_time', ans))
    elif step in ('answer', 'other_number'):
        for k, v in q['slips'].items():
            out.append(([v], k, ans))
        out.append(([avoid(rv[0], set(q['slips'].values()) | {rv[0]})], 'not_this_time', ans))
    elif step == 'missing_powers':
        out.append(([rv[0] + 1, rv[1]], 'not_this_time', ans))
    else:
        ps = prime_list(q)
        sw = [q['lcm_powers'].get(str(p), 0) for p in ps] + rv[len(ps):]
        out.append((sw, 'powers_swapped' if sw != rv else 'powers_wrong', ans))
        bad = list(rv)
        bad[-1] += 1
        hrow, lrow = bad[:len(ps)], bad[len(ps):]
        key = 'powers_swapped' if (hrow == [q['lcm_powers'].get(str(p), 0) for p in ps] or lrow == [q['hcf_powers'].get(str(p), 0) for p in ps]) else 'powers_wrong'
        out.append((bad, key, ans))
    return out if content else out[:1]


def answer_text(q, step):
    """The right answer's own line. VENN-DIAGRAMS-AGAIN-BUILD Amendment 1, change 3 (Jon, 29 Nov 2026): the line is
    dropped wherever the working states that same answer, and the answer then counts as shown; stated() below proves
    the working does state it. Only missing powers keeps a line: its working gives the HCF and LCM, not A and B."""
    if step == 'missing_powers':
        return 'A = \\(%s\\), B = \\(%s\\).' % (index_tex(q['a_powers']), index_tex(q['b_powers']))
    return ''


def stated(q, step, work):
    """Amendment 1, change 3: with no answer line, is the right answer in the working? Returns what is missing."""
    text = ' '.join(work)
    def has(n):
        return re.search(r'(?<![\d.])%d(?![\d])' % n, text) is not None
    if step == 'button':
        want = 'so the %s.' % q['want'].upper()
        return [] if want in text else [want]
    if step == 'read':
        h, l = math.gcd(*q['nums']), math.lcm(*q['nums'])
        need = ['HCF = the %s multiplied = %d.' % ('centre' if q.get('kind') == 'three' else 'middle', h),
                'LCM = everything in the diagram multiplied = %d.' % l]
        if h == 1 and q.get('kind') != 'three':
            need = ['the HCF is 1', 'the LCM is the two numbers multiplied: %d.' % l]
        return [n for n in need if n not in text]
    if step == 'answer':
        need = ['so the %s.' % q['want'].upper(), '%s = ' % q['want'].upper()]
        miss = [n for n in need if n not in text]
        m = re.search(r'%s = [a-z ]+ = (\d+) %s\.' % (q['want'].upper(), re.escape(q['unit'])), text)
        if not m or int(m.group(1)) != q['answer']:
            miss.append('%s = ... = %d %s.' % (q['want'].upper(), q['answer'], q['unit']))
        return miss
    if step == 'other_number':
        want = '= %d\\).' % q['answer']
        return [] if want in text else [want]
    if step == 'index_form':
        want = 'HCF = \\(%s\\). LCM = \\(%s\\).' % (index_tex(q['hcf_powers']), index_tex(q['lcm_powers']))
        return [] if want in text else [want]
    return []


def scenarios(q, content):
    """[(plan, right, expected line or 'venn' (worked out from the placement), answer text, lit button)]."""
    s, k = q['stage'], q.get('kind')
    sc = []
    if s == 1:
        sc = [(['venn:right'], True, None, None, None), (['venn:wrong'], False, 'venn', '', None)]
    elif s == 2:
        sc = [([('type', right_vals(q, 'read'))], True, None, None, None)]
        sc += [([('type', v)], False, key, ans, None) for v, key, ans in typed_wrongs(q, 'read', content)]
    elif s == 3:
        pre = ['ladder', 'venn:right']
        sc = [(pre + [('type', right_vals(q, 'read'))], True, None, None, None), (['ladder', 'venn:wrong'], False, 'venn', '', None)]
        sc += [(pre + [('type', v)], False, key, ans, None) for v, key, ans in typed_wrongs(q, 'read', content)]
    elif s == 4:
        other = 'lcm' if q['want'] == 'hcf' else 'hcf'
        sc = [([('choose', q['want']), ('type', [q['answer']])], True, None, None, None),
              ([('choose', other)], False, 'wrong_operation', '', q['want'])]
        sc += [([('choose', q['want']), ('type', v)], False, key, ans, None) for v, key, ans in typed_wrongs(q, 'answer', content)]
    elif k == 'three':
        sc = [(['venn:right', ('type', right_vals(q, 'read'))], True, None, None, None), (['venn:wrong'], False, 'venn', '', None)]
        sc += [(['venn:right', ('type', v)], False, key, ans, None) for v, key, ans in typed_wrongs(q, 'read', content)]
    else:
        sc = [([('type', right_vals(q, k))], True, None, None, None)]
        sc += [([('type', v)], False, key, ans, None) for v, key, ans in typed_wrongs(q, k, content)]
    return sc


VENN_KEYS = ('counted_twice', 'repeats_unmatched', 'wrong_region')      # a wrong diagram: the right one is drawn


def shown_step(q, plan):
    """Which step a wrong screen ended on, for stated(): Stage 4's button, or the item's typed step."""
    if q['stage'] == 4:
        return 'answer' if len(plan) > 1 else 'button'
    k = q.get('kind')
    return 'read' if k in (None, 'three') else k


def venn_key(q, tiles):
    """The line a wrong diagram earns, from where its tiles were (contract 3m), worked out here."""
    if q.get('kind') == 'three':
        return 'wrong_region'
    ina = [t['prime'] for t in tiles if t['letter'] == 'a' and t['region'] == 'a']
    inb = [t['prime'] for t in tiles if t['letter'] == 'b' and t['region'] == 'b']
    if set(ina) & set(inb):
        return 'counted_twice'
    ma = [t['prime'] for t in tiles if t['letter'] == 'a' and t['region'] == 'both']
    mb = [t['prime'] for t in tiles if t['letter'] == 'b' and t['region'] == 'both']
    if ms(ma) != ms(mb) or ms(ma) != ms(q['regions']['both']):
        return 'repeats_unmatched'
    return 'wrong_region'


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


# One plan run on screen: returns the tiles just before a diagram's Check, and the step reached.
RUN_JS = r"""(plan) => {
  let before = null;
  for (const p of plan) {
    if (VD.ui.state() !== 'asking') return { why: 'not asking before ' + JSON.stringify(p), before };
    if (p === 'ladder') { if (VD.ui.step() !== 'ladder') return { why: 'no ladder', before }; VD.ui.ladderAll(); continue; }
    if (p === 'venn:right' || p === 'venn:wrong') {
      if (VD.ui.step() !== 'venn') return { why: 'no diagram step (at ' + VD.ui.step() + ')', before };
      if (!VD.ui.placeAll(p === 'venn:right')) return { why: 'a tile could not be placed', before };
      before = VD.ui.tiles();
      if (document.getElementById('vennCheck').disabled) return { why: 'Check is not enabled with every tile placed', before };
      VD.ui.check(); continue;
    }
    if (p[0] === 'choose') { VD.ui.choose(p[1]); continue; }
    if (p[0] === 'type') { VD.ui.type(p[1]); continue; }
  }
  return { why: '', before };
}"""

SCREEN_JS = r"""() => {
  const fb = document.querySelector('#feedback .fb');
  const foot = document.querySelector('.site-footer');
  const fold = innerHeight - (foot && getComputedStyle(foot).position === 'fixed' ? foot.getBoundingClientRect().height : 0);
  const next = document.querySelector('#feedback .maffs-next');
  const low = Math.max(...[fb, next].filter(Boolean).map(e => e.getBoundingClientRect().bottom + scrollY));
  const vis = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
  const live = [...document.querySelectorAll('#qcard button, #qcard input, #qcard [tabindex]')].filter(e => vis(e) && !e.closest('#feedback'));
  const g = VD.ui.geom();
  const tiles = [...document.querySelectorAll('#venn .ptile')].filter(vis).map(e => { const r = e.getBoundingClientRect();
    return { R: e.dataset.region, v: e.dataset.val, L: e.dataset.letters, x0: r.left + scrollX, y0: r.top + scrollY, x1: r.right + scrollX, y1: r.bottom + scrollY }; });
  return {
    state: VD.ui.state(), score: VD.ui.score(), why: fb ? fb.dataset.why : null,
    head: fb && fb.querySelector('.fb-head') ? fb.querySelector('.fb-head').dataset.src : null,
    errs: fb ? [...fb.querySelectorAll('.fb-err')].map(e => [e.dataset.key, e.textContent]) : [],
    ans: fb && fb.querySelector('.fb-ans') ? fb.querySelector('.fb-ans').dataset.src : '',
    work: fb ? [...fb.querySelectorAll('.worked .w-line')].map(e => e.dataset.src) : [],
    next: !!next, ask: vis(document.querySelector('#ask')),
    lit: [...document.querySelectorAll('#chooseStep .opt.is-right')].map(b => b.dataset.val),
    unlocked: live.filter(e => !(e.disabled || e.getAttribute('aria-disabled') === 'true')).map(e => e.id || e.className || e.tagName).slice(0, 4),
    display: g ? g.mode : null, vtiles: VD.ui.tiles(), geom: g, tiles,
    low: Math.round(low), fold: Math.round(fold), sw: document.documentElement.scrollWidth, vw: innerWidth };
}"""


def tile_faults(tag, a, out):
    g = a['geom']
    if not g or not a['tiles']:
        return
    C = g['circles']
    ts = a['tiles']
    for i, t in enumerate(ts):
        w, h = t['x1'] - t['x0'], t['y1'] - t['y0']
        if w < MIN_TILE - 0.5 or h < MIN_TILE - 0.5:
            out.append('%s: a tile in %s is %.0f x %.0f px, under 36' % (tag, t['R'], w, h))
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


def read_screen(tag, q, sc, a, ran, out, content):
    plan, right, key, ans, lit = sc
    if a['why'] != ('right' if right else 'wrong'):
        out.append('%s: marked %s, should be %s' % (tag, a['why'], 'right' if right else 'wrong'))
        return
    if not a['next']:
        out.append('%s: no Next' % tag)
    if a['low'] > a['fold']:
        out.append('%s: the feedback and Next end at %d px, below the fold at %d px' % (tag, a['low'], a['fold']))
    if a['sw'] > a['vw']:
        out.append('%s: the page scrolls sideways (%d px wide at %d)' % (tag, a['sw'], a['vw']))
    if a['unlocked']:
        out.append('%s: answer controls still live once marked: %s' % (tag, a['unlocked']))
    tile_faults(tag, a, out)
    # The prompt steps aside only after a wrong three-circle diagram that would otherwise cost the fold (Jon, 30 Nov 2026).
    if not a['ask'] and not (q.get('kind') == 'three' and not right and key == 'venn'):
        out.append('%s: the prompt is hidden' % tag)
    if not content:
        return
    work = working(q)
    if right:
        if a['head'] != 'Right: ' + ' '.join(work):
            out.append('%s: the right answer shows %r, not %r' % (tag, a['head'], 'Right: ' + ' '.join(work)))
        return
    if key == 'venn':
        key = venn_key(q, ran['before'] or [])
        # the right diagram, drawn filled in its place
        shown = collections.defaultdict(list)
        for t in a['vtiles']:
            shown[(t['region'], t['letter'])].append(t['prime'])
        want = {(R, L): ms(v) for R, v in q['regions'].items() for L in letters(R) if v}
        if a['display'] != 'display' or {k: ms(v) for k, v in shown.items()} != want:
            out.append('%s: the right diagram is not drawn after a wrong one' % tag)
    if [k for k, _ in a['errs']] != [key] or [t for _, t in a['errs']] != [LINES_WANT[key]]:
        out.append('%s: shows the line(s) %s, not the LINES line for %s' % (tag, a['errs'], key))
    if a['work'] != work:
        out.append('%s: the working reads %s, not %s' % (tag, a['work'], work))
    if ans is not None and a['ans'] != ans:
        out.append('%s: the right answer reads %r, not %r' % (tag, a['ans'], ans))
    # Amendment 1, change 3: no answer line of its own, so the working (just held equal to the page's) must state it.
    if ans == '' and key not in VENN_KEYS:
        miss = stated(q, shown_step(q, plan), work)
        if miss:
            out.append('%s: no answer line, and the working does not state the answer (%s)' % (tag, '; '.join(miss)))
    if lit and a['lit'] != [lit]:
        out.append('%s: the buttons light %s, not %s' % (tag, a['lit'], lit))


def check_fit(page, items, size, aa, out, info):
    content = size == (375, 667) and not aa
    n, worst = 0, None
    for q in items:
        for sc in scenarios(q, content):
            page.evaluate('(id) => VD.ui.preview(id)', q['id'])
            tag = '%s %dx%d%s %s' % (q['id'], size[0], size[1], ' Aa' if aa else '', json.dumps(sc[0]))
            t0 = time.monotonic()
            ran = page.evaluate(RUN_JS, [list(p) if isinstance(p, tuple) else p for p in sc[0]])
            took = time.monotonic() - t0
            if took > SLOW_S:
                out.append('%s: the page took %.1f s to place the tiles and mark it (limit %d s): the layout search is blocking the page' % (tag, took, SLOW_S))
            if ran['why']:
                out.append('%s: %s' % (tag, ran['why']))
                continue
            a = page.evaluate(SCREEN_JS)
            read_screen(tag, q, sc, a, ran, out, content)
            n += 1
            room = a['fold'] - a['low']
            if worst is None or room < worst[0]:
                worst = (room, q['id'], json.dumps(sc[0]))
    info.setdefault('fit', []).append(('%dx%d%s' % (size + (' Aa' if aa else '',)), n, worst))


def play(page, m, by_id, out):
    st = int(m[-1])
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
        if st == 3 and k == 0:
            # a prime that does not divide: refused, and nothing changes
            bad = next(p for p in (2, 3, 5, 7) if q['nums'][0] % p)
            page.evaluate('(p) => VD.ui.ladder(p)', bad)
            got = page.evaluate("() => [document.getElementById('msg').textContent, VD.ui.score(), VD.ui.step(), VD.ui.state()]")
            if got != [LINES_WANT['ladder_refused'], 0, 'ladder', 'asking']:
                out.append('%s: a refused prime %d gives %s' % (tag, bad, got))
        if st == 1 and k == 0:
            checks = page.evaluate(r"""() => {
              const ts = VD.ui.tiles(), out = [];
              const a = ts.find(t => t.letter === 'a' && !t.link);
              if (a) { VD.ui.select(a.id); VD.ui.tapRegion('b'); if (VD.ui.tiles().find(t => t.id === a.id).region !== null) out.push('an a tile went to b only');
                       VD.ui.select(a.id); }
              const l = ts.find(t => t.link);
              if (l) { VD.ui.select(l.id); VD.ui.tapRegion(l.letter); if (VD.ui.tiles().find(t => t.id === l.id).region !== null) out.push('a linked tile went outside the middle');
                       VD.ui.tapRegion('both'); const t2 = VD.ui.tiles();
                       if (t2.find(t => t.id === l.id).region !== 'both' || t2.find(t => t.id === l.link).region !== 'both') out.push('a linked pair did not move together to the middle');
                       VD.ui.takeBack(l.id); const t3 = VD.ui.tiles();
                       if (t3.find(t => t.id === l.id).region !== null || t3.find(t => t.id === l.link).region !== null) out.push('a linked pair did not come back together'); }
              else out.push('no linked pair on a linked item');
              return out; }""") if q['linked'] else []
            out.extend('%s: %s' % (tag, c) for c in checks)
        sc = scenarios(q, True)
        pick = sc[0] if k % 2 == 0 else [s for s in sc if not s[1]][k % len([s for s in sc if not s[1]])]
        ran = page.evaluate(RUN_JS, [list(p) if isinstance(p, tuple) else p for p in pick[0]])
        if ran['why']:
            out.append('%s: %s' % (tag, ran['why']))
            return
        a = page.evaluate(SCREEN_JS)
        read_screen(tag, q, pick, a, ran, out, True)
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
    shown = page.evaluate("() => ({ score: document.getElementById('resScore').textContent, of: document.getElementById('resOf').textContent, on: document.getElementById('results').classList.contains('active') })")
    if not shown['on'] or shown['score'] != str(right) or shown['of'] != 'out of %d' % PER:
        out.append('%s: the results screen shows %s, expected %d out of %d' % (m, shown, right, PER))
    page.evaluate("document.getElementById('menuBtn').click()")


def check(html, out, units, shard=None, sample=None, mod_src=None):
    unit = shard.unit if shard is not None else (lambda uid: contextlib.nullcontext())
    info = {}
    real_mod = open(MODULE, encoding='utf-8').read()
    src = real_mod if mod_src is None else mod_src
    if not units:
        return info
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            items = None
            for uid in ['bank'] + [u for u in units if u != 'bank']:
                if uid == 'bank' and 'bank' not in units and items is not None:
                    continue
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
                            got = check_bank(page, html, src, mine, info)
                            if 'bank' in units:
                                out.extend(mine)
                            items = got
                        elif uid.startswith('play'):
                            by_id = {q['id']: q for q in items}
                            for m in MODES:
                                play(page, m, by_id, out)
                            info['played'] = len(MODES)
                        else:
                            some = items
                            if len(parts_) > 3:      # 'fit WxH mode sN': that stage only
                                some = [q for q in items if q['stage'] == int(parts_[3][1:])]
                            if sample:
                                some = [q for s in range(1, 6) for q in [x for x in items if x['stage'] == s][:sample]]
                                some += [q for q in items if q['stage'] == 5 and q.get('kind') != 'three'][:0]
                            check_fit(page, some, size, aa, out, info)
                    except Exception as e:  # noqa: BLE001
                        out.append('%s threw: %s' % (uid, str(e).splitlines()[0][:220]))
                    out.extend('page error (%s): %s' % (uid, e) for e in errs if 'production host' not in e)
                    br.close()
    finally:
        proc.terminate()
    return info


# ---------------------------------------------------------------- the self-test: the contract's eight plants (5e)
PLANT_SAMPLE = 2


def mod_plant(js):
    """The module with one item changed after it is built: venn() wrapped so its first call for a stage mutates it."""
    src = open(MODULE, encoding='utf-8').read()
    return src + '\n(function () { var M = globalThis.MaffsHcfLcm, f = M.venn, done = {};\n  M.venn = function (n) { var r = f(n); if (!done[n]) { done[n] = 1; (function (items) { %s })(r); } return r; };\n})();\n' % js


PLANTS = [
    ("an item's hcf changed by 1", 'module', "if (items[0].id === 's2-01') items[0].hcf += 1;", 'bank', r'^s2-01: hcf \d+, gcd is'),
    ('a shared prime moved from both to a in a stage 1 item', 'module',
     "if (items[0].id === 's1-01') { var R = items[0].regions; R.a.push(R.both.shift()); }", 'bank', r'^s1-01: the regions .* do not rebuild'),
    ('a slip made equal to its answer', 'module', "if (items[0].id === 's2-01') items[0].slips_lcm.product = items[0].lcm;", 'bank',
     r'^s2-01 LCM: slip product \(\d+\) equals its answer'),
    ('a placed tile moved across a circle line', 'page',
     [("b.style.left = (p[0] - s / 2) + 'px';", "b.style.left = (p[0] - s / 2 + (R === 'a' ? g.circles[0].r * 0.6 : 0)) + 'px';")],
     'fit 375x667 normal', r'the \d+ tile in a reaches inside circle 1'),
    ('two placed tiles overlapping', 'page',
     [("        var p = slots[i];\n", "        var p = slots[R === 'a' || R === 'b' ? 0 : i];\n")],
     'fit 375x667 normal', r'the \d+ tile in [ab] overlaps the \d+ tile in [ab]'),
    ('a stage 4 "want" swapped', 'module', "if (items[0].id === 's4-01') items[0].want = items[0].want === 'hcf' ? 'lcm' : 'hcf';", 'bank',
     r'^s4-01: answer \d+ is not the (hcf|lcm)'),
    ('a missing_powers item given a second solution', 'module',
     "items.forEach(function (q) { if (q.kind === 'missing_powers' && !done.mp) { var p = q.hidden[0][1]; if (q.hcf_powers[p] !== q.lcm_powers[p]) { done.mp = 1; q.hidden[1][1] = p; } } });",
     'bank', r'^s5-\d+: the hidden powers have 2 solution\(s\)'),
    ('a wrong LINES line shown for a slip', 'page',
     [("if (Object.prototype.hasOwnProperty.call(slips, k) && slips[k] === v) return k;",
       "if (Object.prototype.hasOwnProperty.call(slips, k) && slips[k] === v) return k === 'swapped' ? 'product' : k;")],
     'fit 375x667 normal', r"shows the line\(s\) \[\['product'.*not the LINES line for swapped"),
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
                    if src == html:
                        raise pc.StalePlant(what, 'nothing was planted')
                else:
                    mod = mod_plant(edit)
            except pc.StalePlant as e:
                print('  self-test %-58s *** %s ***' % (what, e))
                ok = False
                continue
            got, err = [], None
            try:
                check(src, got, [unit_id], sample=PLANT_SAMPLE, mod_src=mod)
            except Exception as e:  # noqa: BLE001
                err = e
            hit = [g for g in got if re.search(want, g)]
            caught = pc.is_caught(hit, err)
            print('  self-test %-58s %s' % (what, ('caught: ' + hit[0][:110]) if caught else '*** MISSED ***' + (' (other: %s)' % got[0][:140] if got else '') + (' (error: %s)' % err if err else '')))
            ok = caught and ok
    return ok


def main():
    ap = argparse.ArgumentParser()
    bc.shard_args(ap)
    ap.add_argument('--selftest', action='store_true', help='the planted faults only')
    args = ap.parse_args()
    shard = bc.Shard(__file__, args)
    # A fit unit is one stage at one size and mode: a whole size was one unit until CI timed 'fit 375x667 Aa' at 230 s,
    # past what one CI line may take (PR budget, run 46406641226).
    units = ['bank', 'play 375x667'] + ['fit %dx%d %s s%d' % (s + (m, n)) for s in SIZES for m in ('normal', 'Aa') for n in range(1, 6)]
    if args.selftest:
        units = []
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
        print('%s: %d items from MaffsHcfLcm.venn, the contract\'s hashes and counts; every region, HCF, LCM, answer, slip and power worked out again here; LINES the contract\'s eighteen, every one used' % (SLUG, info['bank']))
    if 'played' in info:
        print('%s: %d stages played to the end at 375x667 (right and wrong in turn)' % (SLUG, info['played']))
    for tag, n, worst in info.get('fit', []):
        print('%s: %d answer screens at %s; the least room under Next: %s' % (SLUG, n, tag, ('%d px (%s, %s)' % worst) if worst else 'none measured'))
    ok = selftest(html, [p for p in PLANTS if 'plant: ' + p[0] in mine], shard)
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
