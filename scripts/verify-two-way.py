#!/usr/bin/env python3
# ci-line: Two-way tables (every table, total, gap and slip of the 192 items worked out again from the printed numbers; one completion each; fault plants) |
# ci-deps: schools/assets/two-way-gen.js
"""verify-two-way.py: the banks of "But What If He Walked ON the Bus?" (docs/history/contracts/2026-12-29-walked-on-the-bus.md), recomputed with separate code.

    python -X utf8 scripts/verify-two-way.py                # banks, sessions, then the planted faults
    python -X utf8 scripts/verify-two-way.py --no-selftest

schools/assets/two-way-gen.js makes the items. This script never reads an answer from it: every total is added up again from
the item's own cells, every answer and every wrong answer is worked out again from those, every sentence of Stage 3 is read
back into a number, and every table of Stage 2 and Stage 3 is solved again as a set of equations to prove it has exactly one
completion. A table whose gaps could be filled two ways, a total that is out by one, a Stage 4 answer taken out of the wrong
total and a wrong answer that equals the right one are all planted below, and each must be caught.
"""
import argparse
import copy
import json
import re
import subprocess
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GEN = ROOT / 'schools' / 'assets' / 'two-way-gen.js'
LOAD = """
global.window = global;
require(%s);
const G = global.MaffsTwoWay, out = {banks: {}, sessions: {}};
for (let s = 1; s <= 4; s++) { out.banks[s] = G.bank(s); out.sessions[s] = []; for (let seed = 1; seed <= 25; seed++) out.sessions[s].push(G.session(s, seed, 8).map(i => i.key)); }
out.contexts = G.CONTEXTS.map(c => c.id);
process.stdout.write(JSON.stringify(out));
"""


def load():
    r = subprocess.run(['node', '-e', LOAD % json.dumps(str(GEN))], capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        sys.exit('node could not load the generator: ' + r.stderr[:600])
    return json.loads(r.stdout)


# ---------------------------------------------------------------- tables, read again from their cells
def totals(t):
    nr, nc = len(t['rows']), len(t['cols'])
    rt = [sum(t['cells'][i]) for i in range(nr)]
    ct = [sum(t['cells'][i][j] for i in range(nr)) for j in range(nc)]
    return rt, ct, sum(rt)


def check_table(key, t, fails):
    nr, nc = len(t['rows']), len(t['cols'])
    if (nr, nc) not in ((2, 2), (2, 3), (3, 3)):
        fails.append('%s: a %d x %d table (2 x 2, 2 x 3 or 3 x 3 wanted)' % (key, nr, nc))
    if len(t['cells']) != nr or any(len(r) != nc for r in t['cells']):
        fails.append('%s: the cells are not %d x %d' % (key, nr, nc))
        return False
    for r in t['cells']:
        for v in r:
            if not (2 <= v <= 60) or v != int(v):
                fails.append('%s: a cell of %s (a whole number from 2 to 60 wanted)' % (key, v))
    rt, ct, g = totals(t)
    if rt != t['rowTot'] or ct != t['colTot'] or g != t['grand']:
        fails.append('%s: the totals %s %s %s are not the sums of the cells %s %s %s' % (key, t['rowTot'], t['colTot'], t['grand'], rt, ct, g))
    for lab in [r['label'] for r in t['rows']] + [c['label'] for c in t['cols']]:
        if len(lab) > 9:
            fails.append('%s: the label "%s" is longer than 9 letters' % (key, lab))
        if re.search(r'year\s*\d|yr\s*\d', lab, re.I):
            fails.append('%s: a year group in the label "%s"' % (key, lab))
    nums = [v for r in t['cells'] for v in r] + rt + ct + [g]
    if len(set(nums)) != len(nums):
        fails.append('%s: two numbers of the table are the same, so a slip could equal the answer' % key)
    return True


def keys_of(t):
    nr, nc = len(t['rows']), len(t['cols'])
    return ['c:%d:%d' % (i, j) for i in range(nr) for j in range(nc)] + ['r:%d' % i for i in range(nr)] + ['k:%d' % j for j in range(nc)] + ['g']


def val(t, k):
    p = k.split(':')
    return t['cells'][int(p[1])][int(p[2])] if p[0] == 'c' else t['rowTot'][int(p[1])] if p[0] == 'r' else t['colTot'][int(p[1])] if p[0] == 'k' else t['grand']


def equations(t):
    """Every sum the table obeys, as {entry: coefficient}: parts - total = 0."""
    nr, nc = len(t['rows']), len(t['cols'])
    eqs = []
    for i in range(nr):
        e = {'c:%d:%d' % (i, j): 1 for j in range(nc)}
        e['r:%d' % i] = -1
        eqs.append(e)
    for j in range(nc):
        e = {'c:%d:%d' % (i, j): 1 for i in range(nr)}
        e['k:%d' % j] = -1
        eqs.append(e)
    e = {'r:%d' % i: 1 for i in range(nr)}
    e['g'] = -1
    eqs.append(e)
    e = {'k:%d' % j: 1 for j in range(nc)}
    e['g'] = -1
    eqs.append(e)
    return eqs


def unique_completion(t, known_keys):
    """Gaussian elimination over fractions: do the known entries and the sums fix every other entry to one value?"""
    ks = keys_of(t)
    unk = [k for k in ks if k not in known_keys]
    rows = []
    for e in equations(t):
        row = [F(e.get(k, 0)) for k in unk]
        rhs = -sum(F(e.get(k, 0)) * val(t, k) for k in known_keys if k in e)
        rows.append(row + [rhs])
    r = 0
    for c in range(len(unk)):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            return False
        rows[r], rows[piv] = rows[piv], rows[r]
        rows[r] = [x / rows[r][c] for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    # consistent, and every unknown is the true value
    for i in range(len(unk)):
        if rows[i][-1] != val(t, unk[i]):
            return False
    return True


def one_step_route(t, gaps):
    """Fill the gaps one at a time, each from a line in which it is the only unknown; returns the order or None."""
    known = {k: (k not in gaps) for k in keys_of(t)}
    left = list(gaps)
    order = []
    eqs = equations(t)
    while left:
        for g in left:
            for e in eqs:
                if g in e and all(known[k] for k in e if k != g):
                    order.append(g)
                    known[g] = True
                    left.remove(g)
                    break
            else:
                continue
            break
        else:
            return None
    return order


# ---------------------------------------------------------------- the words
def noun(t, i):
    return t['rows'][i]['noun']


def check_stage1(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 1: %d items, 48 wanted' % len(bank))
    kinds = {}
    sizes = set()
    for it in bank:
        k = it['key']
        t = it['table']
        if not check_table(k, t, fails):
            continue
        rt, ct, g = totals(t)
        i, j = it['row'], it['col']
        sizes.add((len(t['rows']), len(t['cols'])))
        kinds[it['kind']] = kinds.get(it['kind'], 0) + 1
        if it['kind'] == 'cell':
            ans = t['cells'][i][j]
            want_slips = {rt[i], ct[j], t['cells'][(i + 1) % len(t['rows'])][j]}
            words = ['How many ', noun(t, i), t['cols'][j]['ph']]
        elif it['kind'] == 'rowTotal':
            ans = rt[i]
            want_slips = {t['cells'][i][0], rt[(i + 1) % len(t['rows'])], g}
            words = ['How many ', noun(t, i), 'were asked']
        elif it['kind'] == 'colTotal':
            ans = ct[j]
            want_slips = {t['cells'][0][j], ct[(j + 1) % len(t['cols'])], g}
            words = ['How many ', t['cols'][j]['ph']]
        else:
            ans = g
            want_slips = {rt[0], ct[0], g - rt[0]}
            words = ['asked altogether']
        if it['answer'] != ans:
            fails.append('%s: the answer %s, the table says %s' % (k, it['answer'], ans))
        for w in words:
            if w not in it['text']:
                fails.append('%s: the question "%s" does not say "%s"' % (k, it['text'], w))
        vals = [s['value'] for s in it['slips']]
        if len(vals) < 2 or len(set(vals)) != len(vals) or ans in vals:
            fails.append('%s: the slips %s are fewer than 2, repeated, or equal the answer %s' % (k, vals, ans))
        for v in vals:
            if v not in want_slips:
                fails.append('%s: a slip of %s that is not one of the named mistakes %s' % (k, v, sorted(want_slips)))
        for s in it['slips']:
            if len(s['why']) < 20:
                fails.append('%s: a slip with no reason' % k)
        if 'year' in it['text'].lower():
            fails.append('%s: a year group in the question' % k)
    if kinds != {'cell': 24, 'rowTotal': 8, 'colTotal': 8, 'grand': 8}:
        fails.append('stage 1: the kinds are %s' % kinds)
    if sizes != {(2, 2), (2, 3), (3, 3)}:
        fails.append('stage 1: the table sizes are %s (2 x 2, 2 x 3 and 3 x 3 wanted)' % sorted(sizes))
    return fails


def check_stage2(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 2: %d items, 48 wanted' % len(bank))
    for it in bank:
        k = it['key']
        t = it['table']
        if not check_table(k, t, fails):
            continue
        gaps = it['gaps']
        if not (3 <= len(gaps) <= 5) or len(set(gaps)) != len(gaps):
            fails.append('%s: %d gaps (3 to 5 wanted)' % (k, len(gaps)))
        known = [e for e in keys_of(t) if e not in gaps]
        if not unique_completion(t, known):
            fails.append('%s: the gaps %s can be filled more than one way (or not at all)' % (k, gaps))
        order = one_step_route(t, gaps)
        if order is None:
            fails.append('%s: the gaps %s cannot be worked out one step at a time' % (k, gaps))
        elif sorted(r['key'] for r in it['route']) != sorted(gaps):
            fails.append('%s: the stored route does not cover the gaps' % k)
        for g in gaps:
            if it['answers'].get(g) != val(t, g):
                fails.append('%s: the answer for %s is %s, the table says %s' % (k, g, it['answers'].get(g), val(t, g)))
            for line, slips in it['slips'].get(g, {}).items():
                vs = [s['value'] for s in slips]
                if len(vs) < 2 or len(set(vs)) != len(vs) or val(t, g) in vs:
                    fails.append('%s: the slips %s for %s (%s) are fewer than 2, repeated or equal to the answer' % (k, vs, g, line))
        # a gap in a row or column: the slip of adding the total in with the parts
        for g in gaps:
            p = g.split(':')
            if p[0] == 'c':
                i, j = int(p[1]), int(p[2])
                parts = sum(t['cells'][i][jj] for jj in range(len(t['cols'])) if jj != j)
                want = t['rowTot'][i] + parts
                if want not in [s['value'] for s in it['slips'].get(g, {}).get('row %d' % i, [])] and want != val(t, g):
                    fails.append('%s: no "total added in with the parts" slip (%s) for %s' % (k, want, g))
    return fails


FRAC_WORDS = {'Half': F(1, 2), 'A quarter': F(1, 4), 'Three quarters': F(3, 4), 'A third': F(1, 3), 'Two thirds': F(2, 3), 'A fifth': F(1, 5)}


def read_sentence(t, text):
    """The (entry key, number or ('of', total, fraction)) that a Stage 3 sentence says, read from its words alone."""
    nr, nc = len(t['rows']), len(t['cols'])
    m = re.match(r'^(\d+) .* were (asked|checked)\b.*\.$', text)
    if m and 'of them' not in text and ' of the ' not in text and not any(noun(t, i) in text for i in range(nr)):
        return 'g', int(m.group(1)), None
    frac = None
    m = re.match(r'^(\d+)% of the (\d+) (.*)$', text)
    if m:
        frac, ref, rest = F(int(m.group(1)), 100), int(m.group(2)), m.group(3)
    else:
        m = re.match(r'^(Half|A quarter|Three quarters|A third|Two thirds|A fifth) of the (\d+) (.*)$', text)
        if m:
            frac, ref, rest = FRAC_WORDS[m.group(1)], int(m.group(2)), m.group(3)
    if frac is not None:
        n = frac * ref
        for i in range(nr):
            if rest.startswith(noun(t, i) + ' '):
                for j in range(nc):
                    if rest == '%s %s.' % (noun(t, i), t['cols'][j]['past']):
                        return 'c:%d:%d' % (i, j), n, ref
        for i in range(nr):
            if rest.endswith(' were %s.' % noun(t, i)):
                return 'r:%d' % i, n, ref
        for j in range(nc):
            if rest.endswith(' %s.' % t['cols'][j]['past']):
                return 'k:%d' % j, n, ref
        return None
    m = re.match(r'^(\d+) of them were (.*)\.$', text)
    if m:
        for i in range(nr):
            if m.group(2) == noun(t, i):
                return 'r:%d' % i, int(m.group(1)), None
    m = re.match(r'^(\d+) of them (.*)\.$', text)
    if m:
        for j in range(nc):
            if m.group(2) == t['cols'][j]['past']:
                return 'k:%d' % j, int(m.group(1)), None
    m = re.match(r'^(\d+) (.*)\.$', text)
    if m:
        for i in range(nr):
            for j in range(nc):
                if m.group(2) == '%s %s' % (noun(t, i), t['cols'][j]['past']):
                    return 'c:%d:%d' % (i, j), int(m.group(1)), None
    return None


def check_stage3(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 3: %d items, 48 wanted' % len(bank))
    fr = 0
    for it in bank:
        k = it['key']
        t = it['table']
        if not check_table(k, t, fails):
            continue
        sents = it['sentences']
        if len(sents) not in (5, 6):
            fails.append('%s: %d sentences (5 or 6 wanted)' % (k, len(sents)))
        known = []
        stated = {}
        for s in sents:
            got = read_sentence(t, s['text'])
            if got is None:
                fails.append('%s: the sentence "%s" cannot be read' % (k, s['text']))
                continue
            key, n, ref = got
            if F(n).denominator != 1:
                fails.append('%s: the sentence "%s" does not come out whole (%s)' % (k, s['text'], n))
            if key != s['key']:
                fails.append('%s: the sentence "%s" is about %s, the item says %s' % (k, s['text'], key, s['key']))
            if int(n) != val(t, key):
                fails.append('%s: the sentence "%s" says %s, the table has %s' % (k, s['text'], n, val(t, key)))
            if ref is not None:
                fr += 0
                if ref not in stated.values():
                    fails.append('%s: the sentence "%s" is a fraction of %s, which no earlier sentence gives' % (k, s['text'], ref))
            if s['value'] != val(t, key):
                fails.append('%s: the stored value of "%s" is %s' % (k, s['text'], s['value']))
            stated[key] = val(t, key)
            known.append(key)
            if s['form'] == 'number' and ref is not None:
                fails.append('%s: "%s" is a fraction but the item calls it a number' % (k, s['text']))
        if sents and not sents[0]['text'].endswith(it['intro'].replace('Some ', '', 1).split(' ', 1)[1] + '.') and False:
            pass
        gaps = [e for e in keys_of(t) if e not in known]
        if sorted(gaps) != sorted(it['gaps']):
            fails.append('%s: the gaps %s are not what the sentences leave %s' % (k, it['gaps'], sorted(gaps)))
        if not unique_completion(t, known):
            fails.append('%s: the sentences do not fix the table to one completion' % k)
        if one_step_route(t, gaps) is None:
            fails.append('%s: what the sentences leave cannot be worked out one step at a time' % k)
        if any(s['form'] != 'number' for s in sents):
            fr += 1
        for s in sents:
            q = s['key'].split(':')
            if q[0] == 'c':
                want = 'c:%d:%d' % ((int(q[1]) + 1) % len(t['rows']), int(q[2]))
            elif q[0] == 'r':
                want = 'r:%d' % ((int(q[1]) + 1) % len(t['rows']))
            elif q[0] == 'k':
                want = 'k:%d' % ((int(q[1]) + 1) % len(t['cols']))
            else:
                want = None
            if s['wrongRow'] != want:
                fails.append('%s: the wrong-row cell of "%s" is %s, not %s' % (k, s['text'], s['wrongRow'], want))
        for g in it['gaps']:
            for line, slips in it['slips'].get(g, {}).items():
                vs = [x['value'] for x in slips]
                if len(vs) < 2 or len(set(vs)) != len(vs) or val(t, g) in vs:
                    fails.append('%s: the slips %s for %s (%s) are fewer than 2, repeated or equal to the answer' % (k, vs, g, line))
    if fr < 12:
        fails.append('stage 3: %d items give a fraction or a percentage (12 wanted)' % fr)
    return fails


def check_stage4(bank):
    fails = []
    if len(bank) != 48:
        fails.append('stage 4: %d items, 48 wanted' % len(bank))
    kinds = {}
    for it in bank:
        k = it['key']
        t = it['table']
        if not check_table(k, t, fails):
            continue
        rt, ct, g = totals(t)
        i, j = it['row'], it['col']
        num = t['cells'][i][j]
        kinds[it['kind']] = kinds.get(it['kind'], 0) + 1
        if it['kind'] == 'prob':
            den, tot = g, 'g'
            if 'probability' not in it['text'] or t['rows'][i]['one'] not in it['text'] or t['cols'][j]['ph3'] not in it['text']:
                fails.append('%s: the question "%s" does not name the girl who walks of its cell' % (k, it['text']))
        elif it['kind'].startswith('row'):
            den, tot = rt[i], 'r:%d' % i
            if ('of the ' + noun(t, i)) not in it['text'] or t['cols'][j]['ph'] not in it['text']:
                fails.append('%s: the question "%s" does not say "of the %s"' % (k, it['text'], noun(t, i)))
        else:
            den, tot = ct[j], 'k:%d' % j
            if t['cols'][j]['past'] not in it['text'] or ('were ' + noun(t, i)) not in it['text']:
                fails.append('%s: the question "%s" does not name its column and row' % (k, it['text']))
        if it['total'] != tot or it['totalValue'] != den:
            fails.append('%s: the total it is out of is %s (%s), the question needs %s (%s)' % (k, it['total'], it['totalValue'], tot, den))
        if it['says'].lower() not in it['text'].lower():
            fails.append('%s: the feedback quotes "%s", which the question does not say' % (k, it['says']))
        btn = {b['key']: b['value'] for b in it['totals']}
        if btn != {'r:%d' % i: rt[i], 'k:%d' % j: ct[j], 'g': g}:
            fails.append('%s: the three total buttons show %s' % (k, btn))
        pct = it['kind'].endswith('Pct')
        if it['percent'] != pct:
            fails.append('%s: percent flag %s for kind %s' % (k, it['percent'], it['kind']))
        if pct:
            if (100 * num) % den != 0:
                fails.append('%s: the percentage does not come out whole' % k)
            ans = F(100 * num, den)
            if it['answer'] != ans:
                fails.append('%s: the answer %s, %s out of %s is %s%%' % (k, it['answer'], num, den, ans))
            vs = [F(s['value']) for s in it['slips']]
        else:
            ans = F(num, den)
            if F(it['answer'][0], it['answer'][1]) != ans or F(it['answer'][0], it['answer'][1]).denominator != it['answer'][1]:
                fails.append('%s: the answer %s, %s out of %s is %s' % (k, it['answer'], num, den, ans))
            vs = [F(s['value'][0], s['value'][1]) for s in it['slips']]
        if len(vs) < 2 or len(set(vs)) != len(vs) or ans in vs:
            fails.append('%s: the slips %s are fewer than 2, repeated or equal the answer %s' % (k, vs, ans))
        for s in it['slips']:
            if len(s['why']) < 20:
                fails.append('%s: a slip with no reason' % k)
        # the named slips, worked out again
        want = set()
        if it['kind'] == 'prob':
            want = {F(num, rt[i]), F(num, ct[j]), F(g, num)}
        elif not pct:
            want = {F(num, g), F(den, num), F(num, ct[j] if it['kind'].startswith('row') else rt[i])}
        else:
            want = {F(100 * num, g), F(100 * den, num), F(num)}
        for v in vs:
            if v not in want:
                fails.append('%s: a slip of %s that is not one of the named mistakes %s' % (k, v, sorted(map(str, want))))
    if kinds.get('prob') != 24 or sum(v for kk, v in kinds.items() if kk != 'prob') != 24 or sum(v for kk, v in kinds.items() if kk.endswith('Pct')) != 12:
        fails.append('stage 4: the kinds are %s (24 picked at random, 24 "what fraction of", 12 of them percentages)' % kinds)
    return fails


CHECKS = {1: check_stage1, 2: check_stage2, 3: check_stage3, 4: check_stage4}


def check_sessions(data):
    fails = []
    byk = {s: {it['key']: it for it in data['banks'][str(s)]} for s in (1, 2, 3, 4)}
    for s in (1, 2, 3, 4):
        for run in data['sessions'][str(s)]:
            if len(run) != 8 or len(set(run)) != 8:
                fails.append('stage %d: a run of %d with %d different items' % (s, len(run), len(set(run))))
            items = [byk[s][k] for k in run if k in byk[s]]
            if len(items) != len(run):
                fails.append('stage %d: a run holds a key that is not in the bank' % s)
                continue
            if s == 1:
                f = items[0]
                if [c['label'] for c in f['table']['cols'][:3]] != ['Walk', 'Bus', 'Car'] or f['kind'] != 'cell':
                    fails.append('stage 1: a run opens with %s, not the walk, bus and car table' % f['key'])
                rest = [it['bucket'] for it in items[1:]]
            else:
                rest = [it['bucket'] for it in items]
            if rest != sorted(rest):
                fails.append('stage %d: a run is not easiest first' % s)
    ctxs = {it['ctx'] for s in (1, 2, 3, 4) for it in data['banks'][str(s)]}
    if len(ctxs) < 8:
        fails.append('contexts used across the banks: %s (8 wanted)' % sorted(ctxs))
    for s in (1, 2, 3, 4):
        keys = [it['key'] for it in data['banks'][str(s)]]
        if len(set(keys)) != len(keys):
            fails.append('stage %d: a repeated key' % s)
    return fails


# ---------------------------------------------------------------- planted faults: each must be caught
def plant_total_off(b):
    it = b[1][0]
    it['table']['rowTot'][0] += 1
    return 1, 'a row total off by one'


def plant_two_completions(b):
    it = b[2][0]
    t = it['table']
    nr, nc = len(t['rows']), len(t['cols'])
    it['gaps'] = ['c:%d:%d' % (i, j) for i in range(2) for j in range(2)]       # a 2 x 2 block of cells: any pair of numbers that keeps the totals fits
    return 2, 'a table with two completions'


def plant_wrong_total(b):
    it = next(i for i in b[4] if i['kind'] == 'rowFrac')
    t = it['table']
    num = t['cells'][it['row']][it['col']]
    den = t['colTot'][it['col']]
    g = __import__('math').gcd(num, den)
    it['answer'] = [num // g, den // g]
    return 4, 'a Stage 4 key out of the wrong total'


def plant_slip_equals_answer(b):
    it = b[1][0]
    it['slips'][0]['value'] = it['answer']
    return 1, 'a slip equal to the answer'


def plant_s3_unread(b):
    it = b[3][0]
    it['sentences'][1]['text'] = it['sentences'][1]['text'].replace('of them', 'of those')
    return 3, 'a Stage 3 sentence that says something else'


def plant_misquote(b):
    next(i for i in b[4] if i['kind'] == 'prob')['says'] = 'one is picked at random from everyone asked'
    return 4, 'a quotation the question does not say'


PLANTS = [plant_total_off, plant_two_completions, plant_wrong_total, plant_slip_equals_answer, plant_s3_unread, plant_misquote]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    args = ap.parse_args()
    data = load()
    banks = {int(k): v for k, v in data['banks'].items()}
    fails = []
    for s in (1, 2, 3, 4):
        fails += CHECKS[s](banks[s])
    fails += check_sessions(data)
    print('two-way: %s items; every total, answer and slip recomputed from the item\'s own cells, every table proved to have one completion' %
          ', '.join('%d: %d' % (k, len(v)) for k, v in banks.items()))
    ok = True
    if not args.no_selftest:
        for plant in PLANTS:
            b = copy.deepcopy(banks)
            stage, what = plant(b)
            hit = CHECKS[stage](b[stage])
            ok = ok and bool(hit)
            print('  self-test %-42s %s' % (what, ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
