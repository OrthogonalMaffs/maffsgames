#!/usr/bin/env python3
# ci-shards: Negative Number Line (keys recomputed, every placement marked by real taps, every Calculate option on the line, every target reached on three phones) |  | 2
"""Negative Number Line: every key recomputed, Place It marked by exact match through real taps,
and every target reachable on a phone.

The bank (45 items: 15 Place It, 15 Order Them, 15 Calculate) was keyed by hand and never verified.
The resit correctness audit of 4 Oct 2026 found Place It accepting anything within 0.5 of the target
on a line that snaps to 0.5 and labels the marker: 0 and 1 marked right for 0.5, -2.5 for -3 (F1,
F2). PR #36 made the match exact; at 390px wide a 0.5 step is then 7.4px, too small to hit with a
finger, so (Jon, 5 Oct 2026) the placed marker also moves by 0.5 with step buttons and the arrow
keys, and the marking rule lives in the shared helper schools/assets/number-line.js
(MaffsNumberLine, canon 7.1.2).

The bank is read from the live page, then:
  Place It: targets distinct, on the line, on the 0.5 grid (a target off the grid can never be
    placed).
  Order Them: four distinct numbers on the line; the key is them sorted (Fraction).
  Calculate: the key is start + val or start - val; start and key on the line.
  Calculate options (15 Nov 2026; the audit's LOW, todo 1.51: until then the wrong options were kept
    to -12..12 on a line drawn from -10 to 10, so 4 - 7 could offer 11): the line's ends are read
    from the ticks the page draws; for every item, every wrong answer the page can offer
    (calcWrongs) is a whole number on that line, not the key, no two alike, and there are at least
    three, so no question is padded; then every item is drawn with SEEDS seeded draws and the four
    buttons read back: four, all different, the key once, every one on the line, each showing its
    own value.
  Moving on (canon 7.6), for Place It, Order Them and Calculate: a right answer shows "Correct!" and
    its reason, and waits on MaffsNext's Next (floor RIGHT_FLOOR_MS, 600); a wrong answer shows the
    answer and Next, stays put, and moves on once when Next is pressed.
  Reasons (SR-36, FEEDBACK-TEACHES, 29 Dec 2026), each worked out here: Place It, at every position
    for every target, "T is |T| to the left/right of 0." (0: the middle), after "Negative/Positive
    numbers are ..." when the marker is on T's mirror image; Order Them, every item ordered right
    (the rule and the chain "a < b < c < d"), reversed and with each neighbouring pair swapped (the
    first pair out of order named: "Y is smaller than X: ..."); Calculate, every item with the key
    and every wrong answer it can offer picked, the move ("From S, move V right to reach A."),
    after the wrong-way or wrong-side slip when the pick is that one.
  The helper, in the page: snapped placements match exactly (0.1 + 0.2 counts as 0.3; 0 and 1 do
    not count as 0.5; nothing placed is false); any other mode ('continuous') throws "must snap (canon
    §7.1.2)": the mode was removed on Jon's ruling on audit DD F4 (5 Oct 2026).
  Marking, in Chromium at 1000px with a mouse: for every target, a real click on every one of the
    41 positions on the line; the marker must read that position, and Confirm must say "Correct!"
    only when it is the target, otherwise "You placed P; T is here." The arrow keys move a placed
    marker by 0.5 (and nothing before a placement, nor past an end).
  Phones, in Chromium on a touch profile at 320x568, 375x667 and 390x844: the step buttons are at
    least 44px each way and below the line; the marker's value is shown above the line, at least
    16px; Confirm, and after a wrong answer the feedback and Next (the MaffsNext control), end at
    least 8px above the fold in the real fonts (canon 7.6.1; FONT-FIT); for every target, one tap 1.5
    units away and then the step buttons reach the target, and Confirm marks it right. Order Them's
    and Calculate's wrong-answer screens too (NNL-PHONE-NEXT, 9 Dec 2026), the bank's first item of
    each, at the three phones and in Aa at 375x667 and 390x844: the feedback and Next end at least
    8px above the fold in the page's own coordinates (Next is scrolled into view, which does not
    count), Next at least 44px tall, no sideways scroll; Aa at 320x568 is measured and printed, not
    failed (canon 7.6.1's known Aa gap). After a wrong answer the spent controls are not displayed
    (Order Them's source zone and Reset/Check row, Calculate's options); after a right answer they
    still are; Calculate's wrong feedback names the pick, "You chose X; S + V = A." (one add, one
    subtract item, worked out here).
  The session is never finished, so nothing is submitted; every request off the stub server is
  aborted.
A fault-injection self-test must FAIL each time: a 0.5 tolerance planted in the helper (a patched
number-line.js served in place of the file, so a game marking anywhere else would not be caught),
wrong Calculate and Order Them keys (patched copies of the bank), and three faults planted in a
served copy of the page (scripts/plant_common.py: a plant that does not apply is a STALE PLANT and
fails the run): the wrong options kept to -12..12 again (4 - 7 offers 11), a right answer that waits,
a wrong answer that moves on by itself, and Order Them's and Calculate's spent controls left on screen
after a wrong answer (each run also plays the phones' wrong-answer screens). It runs unless --no-selftest. No file is touched.

    python scripts/verify-negative-number-line.py [--verbose] [--no-selftest] [--chromium PATH] [--shard I/K] [--list-units]

The work is named units (contract NNL-SHARD, 11 Dec 2026; scripts/ci_shards.py): the bank's keys, the Calculate options, the moving on,
Place It at 1000px, the arrow keys, each phone, each wrong-answer screen (every phone, normal and Aa) and each planted fault. CI runs
part I of K, scripts/ci-groups.py choosing K; no --shard runs every unit, exactly as before. Each unit opens its own page.
"""
import argparse
import contextlib
import copy
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'negative-number-line'
COUNTS = {'PLACE': 15, 'ORDER': 15, 'CALC': 15}
LO, HI = -10, 10
POSITIONS = [F(k, 2) for k in range(2 * LO, 2 * HI + 1)]
PHONES = [(320, 568), (375, 667), (390, 844)]
MARGIN = 8   # px between Confirm, the feedback or Next and the fold (the footer's top), every phone (FONT-FIT, Jon 10 Oct 2026)
SEEDS = range(1, 41)   # seeded draws of each Calculate item's options
RIGHT_FLOOR_MS = 600   # a right answer's Next floor (SR-36: it shows a reason, so it waits for Next; canon 7.6)
HELPER = 'schools/assets/number-line.js'
PAGE = 'games/%s/index.html' % SLUG
EXACT_RULE = 'return Math.abs(opts.placed - opts.target) < EPS;'
PLANTED_RULE = 'return Math.abs(opts.placed - opts.target) <= 0.5;'


# Faults planted in a served copy of the page: (name, the page's text, the planted text).
PAGE_PLANTS = [
    ('Calculate wrongs kept to -12..12 (an option at 11)',
     'w !== correct && w >= LINE_MIN && w <= LINE_MAX);',
     'w !== correct && w >= -12 && w <= 12);'),
    ('a right answer moves on by itself (no Next)',
     'if (correct) MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, floorMs: RIGHT_FLOOR_MS });',
     'if (correct) MaffsLock.timer(nextQuestion, 1000);'),
    ('a wrong answer moves on by itself (no Next)',
     'else MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion });',
     'else MaffsLock.timer(nextQuestion, 1000);'),
    # SR-36 (FEEDBACK-TEACHES): the reasons, each recomputed here.
    ('Place It: the distance from 0 one out',
     "`${formatNum(target)} is ${formatNum(Math.abs(target))} to the",
     "`${formatNum(target)} is ${formatNum(Math.abs(target) + 1)} to the"),
    ('Calculate: the wrong-way slip named on any pick',
     'if (selected === (add ? data.start - data.val : data.start + data.val))',
     'if (selected !== data.answer)'),
    ('Order Them: the pair out of order named the wrong way round',
     ": `${formatNum(y)} is smaller than ${formatNum(x)}: it is further left on the line.`];",
     ": `${formatNum(x)} is smaller than ${formatNum(y)}: it is further left on the line.`];"),
    # NNL-PHONE-NEXT (9 Dec 2026): a wrong answer hides the spent controls, so Next fits a phone.
    ("Order Them's spent controls left on screen after a wrong answer",
     '#orderArea.answered-wrong #sourceZone,#orderArea.answered-wrong .check-row{display:none}\n', ''),
    ("Calculate's options left on screen after a wrong answer",
     '#calcArea.answered-wrong #calcOptions{display:none}\n', ''),
]
AA_PHONES = [(375, 667), (390, 844)]   # Aa held to the fold; Aa at 320x568 measured and printed only (canon 7.6.1, "Known gap")
AA_INIT = "try { localStorage.setItem('mfg_accessible', 'true'); } catch (e) {}"
# The controls a wrong answer hides, by question type (NNL-PHONE-NEXT): each must not be displayed once answered wrong.
SPENT = {'order': ['#sourceZone', '#orderArea .check-row'], 'calc': ['#calcOptions']}


class Report:
    def __init__(self):
        self.fails = []

    def fail(self, where, what, detail):
        self.fails.append('%s %s: %s' % (where, what, detail))


def fmt(v):
    """The game's formatNum(): an integer as itself, otherwise to 1 d.p."""
    v = F(v)
    return str(v.numerator) if v.denominator == 1 else '%.1f' % float(v)


def check_bank(rep, bank, verbose=False):
    for name, n in COUNTS.items():
        if len(bank.get(name, [])) != n:
            rep.fail(name, 'count', '%d items, expected %d (a change to the bank needs this verifier '
                     'updated)' % (len(bank.get(name, [])), n))
    place = [F(str(t)) for t in bank.get('PLACE', [])]
    if len(set(place)) != len(place):
        rep.fail('Place It', 'targets', 'a target is repeated: %s' % [fmt(t) for t in place])
    for t in place:
        if not LO <= t <= HI or (2 * t).denominator != 1:
            rep.fail('Place It %s' % fmt(t), 'target', 'not one of the line\'s positions (%d to %d in 0.5s)' % (LO, HI))
    for i, q in enumerate(bank.get('ORDER', []), 1):
        nums = [F(str(x)) for x in q['nums']]
        where = 'Order Them %d %s' % (i, [fmt(x) for x in nums])
        if len(nums) != 4 or len(set(nums)) != 4:
            rep.fail(where, 'numbers', 'not four distinct numbers')
        if any(not LO <= x <= HI for x in nums):
            rep.fail(where, 'numbers', 'a number is off the line')
        if [F(str(x)) for x in q['answer']] != sorted(nums):
            rep.fail(where, 'key', 'keyed %s, sorted %s' % (q['answer'], [fmt(x) for x in sorted(nums)]))
    for i, q in enumerate(bank.get('CALC', []), 1):
        where = 'Calculate %d (%s %s %s)' % (i, q['start'], q['op'], q['val'])
        if q['op'] not in ('add', 'subtract'):
            rep.fail(where, 'op', 'unknown operation %r' % q['op'])
            continue
        want = F(str(q['start'])) + (1 if q['op'] == 'add' else -1) * F(str(q['val']))
        if F(str(q['answer'])) != want:
            rep.fail(where, 'key', 'keyed %s, recomputed %s' % (q['answer'], fmt(want)))
        if not (LO <= F(str(q['start'])) <= HI and LO <= want <= HI):
            rep.fail(where, 'line', 'the start or the answer is off the line')
        if verbose:
            print('  %s = %s' % (where, fmt(want)))


# ---------------------------------------------------------------------------------------------
# The page
# ---------------------------------------------------------------------------------------------
JS_LOAD = '''(t) => { questions = [{type: 'place', data: t}]; qIndex = 0; showQuestion(); }'''
JS_X = '''(v) => { const s = document.getElementById('placeNL').getBoundingClientRect();
  return [s.left + valueToX(v) / 680 * s.width, s.top + s.height / 2]; }'''
# The feedback bar: its mark line (.fb-mark) and, under it, the reason's lines (.fb-why; SR-36, FEEDBACK-TEACHES).
JS_FB = '''feedback: ((document.querySelector('#feedbackBar .fb-mark') || {}).textContent || '').trim(),
  why: [...document.querySelectorAll('#feedbackBar .fb-why')].map(d => d.textContent)'''
JS_STATE = '''() => ({placed: placedValue,
  readout: (document.querySelector('#placeReadout b') || {}).textContent || null,
  ''' + JS_FB + '''})'''
JS_HELPER = '''() => {
  const pc = (p, t) => MaffsNumberLine.placementCorrect({placed: p, target: t, mode: 'snapped'});
  const out = {cases: [[0.5, 0.5, pc(0.5, 0.5)], [0, 0.5, pc(0, 0.5)], [1, 0.5, pc(1, 0.5)],
    [-2.5, -3, pc(-2.5, -3)], [0.1 + 0.2, 0.3, pc(0.1 + 0.2, 0.3)], [null, 0.5, pc(null, 0.5)]]};
  try { MaffsNumberLine.placementCorrect({placed: 0.5, target: 0.5, mode: 'continuous'}); out.cont = 'no throw'; }
  catch (e) { out.cont = e.message; }
  return out; }'''
HELPER_WANT = [True, False, False, False, True, False]
# Math.random replaced by mulberry32 from a seed, so a draw of the options can be repeated.
JS_SEED = '''(seed) => { let a = seed >>> 0; Math.random = function () {
  a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }'''
JS_LOAD_Q = '''(q) => { questions = [q, q]; qIndex = 0; showQuestion(); }'''
JS_TICKS = '''() => [...document.querySelectorAll('#calcNL .nl-tick-label, #calcNL .nl-zero-label')]
  .map(t => t.textContent)'''
JS_OPTIONS = '''() => [...document.querySelectorAll('#calcOptions .calc-option')]
  .map(b => ({val: b.dataset.value, text: b.textContent}))'''
JS_NEXT_STATE = '''() => ({q: qIndex, next: document.querySelectorAll('#gameScreen .maffs-next').length,
  ''' + JS_FB + ''',
  shown: document.getElementById('feedbackBar').classList.contains('show')})'''
# Answer the question on screen right (ok) or wrong, by the game's own controls.
JS_ANSWER = '''(ok) => { const q = questions[qIndex];
  if (q.type === 'place') { setPlaced(ok ? q.data : (q.data >= 0 ? q.data - 1 : q.data + 1));
    document.getElementById('placeConfirm').click(); return; }
  if (q.type === 'order') { const want = ok ? q.data.answer : [...q.data.answer].reverse();
    want.forEach(v => [...document.querySelectorAll('#sourceZone .order-tile')]
      .find(t => parseFloat(t.dataset.value) === v).click());
    document.getElementById('orderCheck').click(); return; }
  [...document.querySelectorAll('#calcOptions .calc-option')]
    .find(b => (parseFloat(b.dataset.value) === q.data.answer) === ok).click(); }'''


def open_page(pw, base, chromium, viewport, touch, patched_helper, page_plant=None, aa=False):
    browser = pw.chromium.launch(**({'executable_path': chromium} if chromium else {}))
    ctx = browser.new_context(viewport={'width': viewport[0], 'height': viewport[1]},
                              has_touch=touch, is_mobile=touch)
    if aa:
        ctx.add_init_script(AA_INIT)             # Aa on before the page reads it
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)   # MaffsLock's 300 ms window: the sweep answers at once
    ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)   # MaffsNext's 3 s floor: Next is pressed at once
    planted = helper_js = None                   # a plant that does not apply raises StalePlant here, before anything is served
    if page_plant:
        name, old, new = page_plant
        with open(os.path.join(HERE, '..', PAGE), encoding='utf-8') as f:
            planted = pc.apply_plant(f.read(), old, new, name=name)
    if patched_helper:
        with open(os.path.join(HERE, '..', HELPER), encoding='utf-8') as f:
            helper_js = pc.apply_plant(f.read(), EXACT_RULE, PLANTED_RULE, name='0.5 tolerance in the helper')
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))

    def route(r):
        url = r.request.url
        if not url.startswith(base):
            return r.abort()
        if helper_js is not None and url.split('?')[0].endswith('/' + HELPER):
            return r.fulfill(status=200, content_type='application/javascript', body=helper_js)
        if planted is not None and url.split('?')[0].endswith('/games/' + SLUG + '/'):
            return r.fulfill(status=200, content_type='text/html; charset=utf-8', body=planted)
        return r.continue_()
    page.route('**/*', route)
    page.route(lambda u: bc.is_font_cdn(u), bc.serve_real_font)  # FONT-FIT: KaTeX and the text faces from scripts/fonts/, the fonts students see
    page.goto(base + '/games/' + SLUG + '/?cb=verify', wait_until='load', timeout=20000)
    page.wait_for_function('typeof PLACE_QUESTIONS !== "undefined" && window.MaffsNumberLine', timeout=8000)
    page.evaluate('startGame()')
    return browser, page, errors


def close(browser, page):
    """Close, with no right answer's advance timer left to run: the session is never finished."""
    page.evaluate('MaffsLock.clearTimers()')
    browser.close()


# SR-36 (FEEDBACK-TEACHES, 29 Dec 2026): the reason under every mark, worked out here from the question's numbers.
def why_place(placed, target):
    t, p = F(target), F(placed)
    where = '0 is in the middle of the line.' if t == 0 else '%s is %s to the %s of 0.' % (
        fmt(t), fmt(abs(t)), 'left' if t < 0 else 'right')
    if p != t and t != 0 and p == -t:
        return ['Negative numbers are left of 0; you placed it on the right.' if t < 0
                else 'Positive numbers are right of 0; you placed it on the left.', where]
    return [where]


def why_order(user, answer):
    order = sorted(F(str(x)) for x in answer)
    chain = 'The further left on the line, the smaller: %s.' % ' < '.join(fmt(x) for x in order)
    u = [F(str(x)) for x in user]
    if u == order:
        return [chain]
    for x, y in zip(u, u[1:]):
        if x > y:
            if x < 0 and y < 0:
                return ['%s is smaller than %s: it is further left of 0, even though %s is more than %s.'
                        % (fmt(y), fmt(x), fmt(-y), fmt(-x))]
            return ['%s is smaller than %s: it is further left on the line.' % (fmt(y), fmt(x))]
    return [chain]


def why_calc(picked, q):
    s, v, add = F(str(q['start'])), F(str(q['val'])), q['op'] == 'add'
    a = s + v if add else s - v
    p = F(str(picked))
    move = 'From %s, move %s %s to reach %s.' % (fmt(s), fmt(v), 'right' if add else 'left', fmt(a))
    if p == a:
        return [move]
    if p == (s - v if add else s + v):
        return ['That moves the wrong way: adding moves right, subtracting moves left.', move]
    if a != 0 and p == -a:
        return ['Right distance from 0, wrong side: %s is %s of 0.' % (fmt(a), 'left' if a < 0 else 'right'), move]
    return [move]


JS_ORDER = '''(want) => { want.forEach(v => [...document.querySelectorAll('#sourceZone .order-tile')]
  .find(t => parseFloat(t.dataset.value) === v).click()); document.getElementById('orderCheck').click(); }'''
JS_PICK = '''(v) => [...document.querySelectorAll('#calcOptions .calc-option')].find(b => parseFloat(b.dataset.value) === v).click()'''
# A Calculate item served with these four options exactly (the key and up to three wrongs), so every wrong pick can be read.
JS_LOAD_CALC = '''(a) => { const [q, opts] = a; const real = shuffle; shuffle = (xs) => xs.includes(q.answer) ? opts.slice() : real(xs);
  try { questions = [{type: 'calc', data: q}, {type: 'calc', data: q}]; qIndex = 0; showQuestion(); } finally { shuffle = real; } }'''


def reasons_pass(rep, page, bank):
    """Order Them: every item ordered right, reversed and with each neighbouring pair swapped; Calculate: every item
    with the key and every wrong answer it can offer picked. Each reason is checked against the one worked out here."""
    for i, q in enumerate(bank['ORDER'], 1):
        key = q['answer']
        tries = [key, key[::-1]] + [key[:j] + [key[j + 1], key[j]] + key[j + 2:] for j in range(len(key) - 1)]
        for user in tries:
            page.evaluate(JS_LOAD_Q, {'type': 'order', 'data': q})
            page.evaluate(JS_ORDER, user)
            st = page.evaluate(JS_NEXT_STATE)
            if st['why'] != why_order(user, key):
                rep.fail('Order Them %d' % i, 'reason', 'ordered %s: %r, expected %r' % (user, st['why'], why_order(user, key)))
    for i, q in enumerate(bank['CALC'], 1):
        pool = page.evaluate('(q) => calcWrongs(q)', q)
        for pick in [q['answer']] + pool:
            others = [w for w in pool if w != pick][:3 if pick == q['answer'] else 2]
            opts = [q['answer']] + ([] if pick == q['answer'] else [pick]) + others
            page.evaluate(JS_LOAD_CALC, [q, opts[:4]])
            page.evaluate(JS_PICK, pick)
            st = page.evaluate(JS_NEXT_STATE)
            if st['why'] != why_calc(pick, q):
                rep.fail('Calculate %d (%s %s %s)' % (i, q['start'], q['op'], q['val']), 'reason',
                         'picked %s: %r, expected %r' % (pick, st['why'], why_calc(pick, q)))


def desktop_pass(rep, page, targets, verbose):
    """Every target, a real click on every position, then Confirm. Returns the number of clicks."""
    clicks = 0
    for t in targets:
        tf = F(str(t))
        for v in POSITIONS:
            page.evaluate(JS_LOAD, t)
            x, y = page.evaluate(JS_X, float(v))
            page.mouse.click(x, y)
            page.click('#placeConfirm')
            st = page.evaluate(JS_STATE)
            clicks += 1
            where = 'Place It %s' % fmt(tf)
            if st['placed'] is None or F(str(st['placed'])) != v or st['readout'] != fmt(v):
                rep.fail(where, 'tap', 'a click on %s placed %s (reads %s)' % (fmt(v), st['placed'], st['readout']))
                continue
            want = 'Correct!' if v == tf else 'You placed %s; %s is here.' % (fmt(v), fmt(tf))
            if st['feedback'] != want:
                rep.fail(where, 'marking', 'the marker on %s shows %r, expected %r' % (fmt(v), st['feedback'], want))
            elif st['why'] != why_place(v, tf):
                rep.fail(where, 'reason', 'the marker on %s gives %r, expected %r' % (fmt(v), st['why'], why_place(v, tf)))
    if verbose:
        print('  %d clicks marked at 1000px' % clicks)
    return clicks


def calc_options_pass(rep, page, calc):
    """Every Calculate item: the wrong answers the page can offer, then SEEDS seeded draws of its four
    buttons, all against the line the page draws. Returns the number of buttons read."""
    page.evaluate(JS_LOAD_Q, {'type': 'calc', 'data': calc[0]})
    ticks = [F(t) for t in page.evaluate(JS_TICKS)]
    if not ticks or (min(ticks), max(ticks)) != (LO, HI):
        rep.fail('Calculate', 'line', 'the drawn line runs %s to %s, expected %d to %d'
                 % (min(ticks) if ticks else None, max(ticks) if ticks else None, LO, HI))
        return 0
    lo, hi = min(ticks), max(ticks)

    def on_line(v):
        return lo <= v <= hi and v.denominator == 1

    read = 0
    for i, q in enumerate(calc, 1):
        where = 'Calculate %d (%s %s %s)' % (i, q['start'], q['op'], q['val'])
        key = F(str(q['answer']))
        pool = [F(str(w)) for w in page.evaluate('(q) => calcWrongs(q)', q)]
        for w in pool:
            if not on_line(w):
                rep.fail(where, 'wrong answer', '%s can be offered, and is not on the line (%s to %s)' % (fmt(w), lo, hi))
        if key in pool:
            rep.fail(where, 'wrong answer', 'the key %s is among the wrong answers' % fmt(key))
        if len(set(pool)) != len(pool):
            rep.fail(where, 'wrong answer', 'a wrong answer is repeated: %s' % [fmt(w) for w in pool])
        if len(pool) < 3:
            rep.fail(where, 'wrong answer', 'only %d wrong answers on the line, so the question is padded' % len(pool))
        for seed in SEEDS:
            page.evaluate(JS_SEED, seed * 1000 + i)
            page.evaluate(JS_LOAD_Q, {'type': 'calc', 'data': q})
            opts = page.evaluate(JS_OPTIONS)
            vals = [F(o['val']) for o in opts]
            read += len(opts)
            tag = 'seed %d options %s' % (seed, [o['text'] for o in opts])
            if len(vals) != 4 or len(set(vals)) != 4:
                rep.fail(where, 'options', 'not four different options: %s' % tag)
            if vals.count(key) != 1:
                rep.fail(where, 'options', 'the key %s is offered %d times: %s' % (fmt(key), vals.count(key), tag))
            for v, o in zip(vals, opts):
                if not on_line(v):
                    rep.fail(where, 'options', '%s is offered, and is not on the line (%s to %s): %s' % (fmt(v), lo, hi, tag))
                if o['text'] != fmt(v):
                    rep.fail(where, 'options', 'the button for %s reads %r' % (fmt(v), o['text']))
    return read


def advance_pass(rep, page, bank):
    """Canon 7.6 for each question type: every answer now shows a reason (SR-36), so a right answer waits on Next too,
    on a short floor; a wrong one waits on Next. Then every Order Them and Calculate reason (reasons_pass)."""
    got = page.evaluate('RIGHT_FLOOR_MS')
    if got != RIGHT_FLOOR_MS:
        rep.fail('moving on', 'right answer', 'RIGHT_FLOOR_MS is %s, expected %d' % (got, RIGHT_FLOOR_MS))
    samples = (('place', bank['PLACE'][0]), ('order', bank['ORDER'][0]), ('calc', bank['CALC'][0]))
    for kind, data in samples:
        where = {'place': 'Place It', 'order': 'Order Them', 'calc': 'Calculate'}[kind]
        # Right: "Correct!", its reason and Next; it stays put; Next moves on once.
        page.evaluate(JS_LOAD_Q, {'type': kind, 'data': data})
        page.evaluate(JS_ANSWER, True)
        st = page.evaluate(JS_NEXT_STATE)
        if st['feedback'] != 'Correct!' or not st['shown'] or not st['why']:
            rep.fail(where, 'right answer', 'shows %r with reason %r, expected "Correct!" and a reason' % (st['feedback'], st['why']))
        if kind == 'place' and st['why'] != why_place(data, data):
            rep.fail(where, 'reason', 'a right answer gives %r, expected %r' % (st['why'], why_place(data, data)))
        if st['next'] != 1:
            rep.fail(where, 'right answer', '%d MaffsNext controls, expected 1: it shows a reason, so it waits (canon 7.6)' % st['next'])
        page.wait_for_timeout(1500)
        if page.evaluate('qIndex') != 0:
            rep.fail(where, 'right answer', 'moved on by itself: its reason waits for Next (SR-36, canon 7.6)')
        elif st['next'] == 1:
            page.wait_for_timeout(RIGHT_FLOOR_MS)
            page.click('#nextMount .maffs-next')
            if page.evaluate('qIndex') != 1:
                rep.fail(where, 'right answer', 'Next did not move on')
        # Wrong: the answer and Next; it stays put for longer than a right answer takes; Next moves on once.
        page.evaluate(JS_LOAD_Q, {'type': kind, 'data': data})
        page.evaluate(JS_ANSWER, False)
        st = page.evaluate(JS_NEXT_STATE)
        if not st['shown'] or not st['feedback'] or st['feedback'] == 'Correct!':
            rep.fail(where, 'wrong answer', 'shows %r, expected the answer' % st['feedback'])
        if st['next'] != 1:
            rep.fail(where, 'wrong answer', '%d MaffsNext controls, expected 1 (canon 7.6)' % st['next'])
        page.wait_for_timeout(1500)
        if page.evaluate('qIndex') != 0:
            rep.fail(where, 'wrong answer', 'moved on by itself: a wrong answer waits for Next (canon 7.6)')
        elif st['next'] == 1:
            page.click('#nextMount .maffs-next')
            after = page.evaluate(JS_NEXT_STATE)
            if after['q'] != 1 or after['next'] or after['shown']:
                rep.fail(where, 'wrong answer', 'Next left question %d, %d control(s), feedback %r'
                         % (after['q'] + 1, after['next'], after['feedback']))
    reasons_pass(rep, page, bank)


def keys_pass(rep, page):
    page.evaluate(JS_LOAD, -3)
    page.keyboard.press('ArrowRight')
    if page.evaluate('placedValue') is not None:
        rep.fail('arrow keys', 'before placing', 'ArrowRight placed a marker before the student did')
    for start, key, want in ((0, 'ArrowRight', 0.5), (0, 'ArrowLeft', -0.5), (10, 'ArrowRight', 10), (-10, 'ArrowLeft', -10)):
        page.evaluate(JS_LOAD, -3)
        x, y = page.evaluate(JS_X, start)
        page.mouse.click(x, y)
        page.keyboard.press(key)
        got = page.evaluate('placedValue')
        if got != want:
            rep.fail('arrow keys', key, 'from %s gave %s, expected %s' % (start, got, want))
    page.evaluate(JS_LOAD, -3)
    x, y = page.evaluate(JS_X, -3)
    page.mouse.click(x, y)
    page.click('#placeConfirm')
    page.keyboard.press('ArrowRight')
    if page.evaluate('placedValue') != -3:
        rep.fail('arrow keys', 'after answering', 'ArrowRight moved the marker after Confirm')


def phone_pass(rep, page, targets, size, verbose):
    """Layout at one phone size, then every target reached with one tap and the step buttons."""
    tag = '%dx%d' % size
    page.evaluate(JS_LOAD, targets[0])
    x, y = page.evaluate(JS_X, 0)
    page.touchscreen.tap(x, y)
    m = page.evaluate('''() => {
      const r = id => { const b = document.getElementById(id).getBoundingClientRect();
                        return {l: b.left, r: b.right, t: b.top, b: b.bottom, w: b.width, h: b.height}; };
      const val = document.querySelector('#placeReadout b');
      return {line: r('placeNL'), wrap: r('placeNLWrap'), left: r('stepLeft'), right: r('stepRight'),
              readout: r('placeReadout'), confirm: r('placeConfirm'),
              font: val ? parseFloat(getComputedStyle(val).fontSize) : 0,
              step: document.getElementById('placeNL').getBoundingClientRect().width * 620 / 680 / 40,
              vh: innerHeight}; }''')
    for side in ('left', 'right'):
        b = m[side]
        if b['w'] < 44 or b['h'] < 44:
            rep.fail(tag, 'step button', 'the %s button is %.0fx%.0fpx, under 44px' % (side, b['w'], b['h']))
        if b['t'] < m['wrap']['b']:
            rep.fail(tag, 'step button', 'the %s button overlaps the number line (top %.0f, line box ends %.0f)'
                     % (side, b['t'], m['wrap']['b']))
    if m['readout']['b'] > m['line']['t']:
        rep.fail(tag, 'readout', 'the marker value is not above the line (bottom %.0f, line top %.0f)'
                 % (m['readout']['b'], m['line']['t']))
    if m['font'] < 16:
        rep.fail(tag, 'readout', 'the marker value is %.1fpx, under 16px' % m['font'])
    if m['confirm']['b'] > m['vh'] - 40 - MARGIN:
        rep.fail(tag, 'fold', 'with a marker placed, Confirm ends at %.0f, under %dpx above the fold %.0f'
                 % (m['confirm']['b'], MARGIN, m['vh'] - 40))
    print('  %s: snap step %.1fpx; step buttons %.0fx%.0fpx, %.0fpx below the line box; value %.0fpx, '
          '%.0fpx above the line; Confirm bottom %.0f of %d' % (tag, m['step'], m['left']['w'], m['left']['h'],
          m['left']['t'] - m['wrap']['b'], m['font'], m['line']['t'] - m['readout']['b'], m['confirm']['b'], m['vh']))

    # Canon 7.6.1: after a wrong answer the reason and Next sit above the fold (the 40px footer is fixed).
    page.evaluate(JS_LOAD, targets[0])
    x, y = page.evaluate(JS_X, float(F(str(targets[0])) + (1 if targets[0] < HI else -1)))
    page.touchscreen.tap(x, y)
    page.tap('#placeConfirm')
    fold = page.evaluate('''() => { const n = document.querySelector('#nextMount .maffs-next');
      return {fb: document.getElementById('feedbackBar').getBoundingClientRect().bottom,
              next: n ? n.getBoundingClientRect().bottom : null,
              nextH: n ? n.getBoundingClientRect().height : 0, fold: innerHeight - 40}; }''')
    if fold['next'] is None:
        rep.fail(tag, 'fold', 'after a wrong answer there is no MaffsNext control to measure (canon 7.6)')
        return
    if fold['nextH'] < 44:
        rep.fail(tag, 'fold', 'the Next control is %.0fpx tall, under 44px' % fold['nextH'])
    for name in ('fb', 'next'):
        if fold[name] > fold['fold'] - MARGIN:
            rep.fail(tag, 'fold', 'after a wrong answer the %s ends at %.0f, under %dpx above the fold %.0f (canon 7.6.1)'
                     % ('feedback' if name == 'fb' else 'Next button', fold[name], MARGIN, fold['fold']))
    print('  %s: after a wrong answer, feedback ends %.0f and Next %.0f; fold %.0f'
          % (tag, fold['fb'], fold['next'], fold['fold']))

    presses = 0
    for t in targets:
        tf = F(str(t))
        where = '%s Place It %s' % (tag, fmt(tf))
        page.evaluate(JS_LOAD, t)
        off = tf + (F(3, 2) if tf + F(3, 2) <= HI else F(-3, 2))
        x, y = page.evaluate(JS_X, float(off))
        page.touchscreen.tap(x, y)
        st = page.evaluate(JS_STATE)
        if st['placed'] is None:
            rep.fail(where, 'tap', 'a tap on the line placed no marker')
            continue
        for _ in range(40):
            cur = F(str(st['placed']))
            if cur == tf:
                break
            page.tap('#stepRight' if cur < tf else '#stepLeft')
            presses += 1
            st = page.evaluate(JS_STATE)
            if st['readout'] != fmt(F(str(st['placed']))):
                rep.fail(where, 'readout', 'the value shown %s is not the marker %s' % (st['readout'], st['placed']))
        if F(str(st['placed'])) != tf:
            rep.fail(where, 'reach', 'the step buttons did not reach the target (stuck at %s)' % st['placed'])
            continue
        page.tap('#placeConfirm')
        fb = page.evaluate(JS_STATE)['feedback']
        if fb != 'Correct!':
            rep.fail(where, 'marking', 'reached with the step buttons, Confirm shows %r' % fb)
    if verbose:
        print('  %s: %d targets reached, %d step-button taps' % (tag, len(targets), presses))


JS_SPENT = '''(sels) => sels.map(s => { const e = document.querySelector(s); return e ? getComputedStyle(e).display !== 'none' : null; })'''
# After a wrong answer, in the page's own coordinates (MaffsNext scrolls Next into view, so a reading in the
# viewport's would pass a screen that only fits by scrolling): the feedback's and Next's bottoms, the fold.
JS_WRONG_FIT = '''() => { const y = scrollY, n = document.querySelector('#nextMount .maffs-next');
  const fb = document.getElementById('feedbackBar').getBoundingClientRect();
  return {fb: fb.bottom + y, next: n ? n.getBoundingClientRect().bottom + y : null,
          nextH: n ? n.getBoundingClientRect().height : 0, fold: innerHeight - 40,
          wide: document.documentElement.scrollWidth, view: document.documentElement.clientWidth,
          aa: document.body.classList.contains('accessible')}; }'''


def calc_text(x, s, op, v, a):
    """Calculate's wrong feedback, worked out here (NNL-PHONE-NEXT): the pick named, in Place It's form."""
    return 'You chose %s; %s %s %s = %s.' % (fmt(F(str(x))), fmt(F(str(s))), '+' if op == 'add' else '\u2212', v, fmt(F(str(a))))


def spent_pass(rep, page, bank):
    """After a wrong answer in Order Them and Calculate the spent controls are not displayed; after a right one
    they still are until the move on. Calculate's wrong feedback names the pick (one add and one subtract item)."""
    for kind, data in (('order', bank['ORDER'][0]), ('calc', bank['CALC'][0])):
        where = {'order': 'Order Them', 'calc': 'Calculate'}[kind]
        page.evaluate(JS_LOAD_Q, {'type': kind, 'data': data})
        page.evaluate(JS_ANSWER, True)
        shown = page.evaluate(JS_SPENT, SPENT[kind])
        if not all(shown):
            rep.fail(where, 'right answer', 'hides %s before it moves on (a right answer hides nothing)'
                     % [sel for sel, v in zip(SPENT[kind], shown) if not v])
        page.evaluate('MaffsLock.clearTimers()')
        page.evaluate(JS_LOAD_Q, {'type': kind, 'data': data})
        page.evaluate(JS_ANSWER, False)
        shown = page.evaluate(JS_SPENT, SPENT[kind])
        if any(shown):
            rep.fail(where, 'wrong answer', 'still shows %s, spent once answered (canon 7.6.1)'
                     % [sel for sel, v in zip(SPENT[kind], shown) if v])
        page.evaluate('MaffsLock.clearTimers()')
    for op in ('add', 'subtract'):
        data = next(c for c in bank['CALC'] if c['op'] == op)
        page.evaluate(JS_LOAD_Q, {'type': 'calc', 'data': data})
        page.evaluate(JS_ANSWER, False)
        x = float(page.evaluate("document.querySelector('#calcOptions .calc-option.selected-wrong').dataset.value"))
        got = page.evaluate(JS_NEXT_STATE)['feedback']
        want = calc_text(x, data['start'], op, data['val'], data['answer'])
        if got != want:
            rep.fail('Calculate %s' % op, 'wrong feedback', 'reads %r, expected %r' % (got, want))
        page.evaluate('MaffsLock.clearTimers()')


def wrong_fit_pass(rep, page, bank, size, aa, enforce=True):
    """Canon 7.6.1 for Order Them and Calculate: after a wrong answer the feedback and Next end at least MARGIN
    above the fold, Next at least 44px tall, no sideways scroll. Not enforced: measured and printed only."""
    tag = '%dx%d%s' % (size[0], size[1], ' Aa' if aa else '')
    out = []
    for kind, data in (('order', bank['ORDER'][0]), ('calc', bank['CALC'][0])):
        where = '%s %s' % (tag, {'order': 'Order Them', 'calc': 'Calculate'}[kind])
        page.evaluate(JS_LOAD_Q, {'type': kind, 'data': data})
        page.evaluate(JS_ANSWER, False)
        page.wait_for_timeout(300)                # MaffsNext's scroll and the fonts settle
        m = page.evaluate(JS_WRONG_FIT)
        if m['aa'] != aa:
            rep.fail(where, 'Aa', 'the page is %s Aa' % ('in' if m['aa'] else 'not in'))
        out.append('%s feedback %.0f, Next %s; fold %.0f' % (
            {'order': 'Order Them', 'calc': 'Calculate'}[kind], m['fb'], 'none' if m['next'] is None else '%.0f' % m['next'], m['fold']))
        page.evaluate('MaffsLock.clearTimers()')
        if not enforce:
            continue
        if m['next'] is None:
            rep.fail(where, 'fold', 'after a wrong answer there is no MaffsNext control to measure (canon 7.6)')
            continue
        if m['nextH'] < 44:
            rep.fail(where, 'fold', 'the Next control is %.0fpx tall, under 44px' % m['nextH'])
        for name in ('fb', 'next'):
            if m[name] > m['fold'] - MARGIN:
                rep.fail(where, 'fold', 'after a wrong answer the %s ends at %.0f, under %dpx above the fold %.0f (canon 7.6.1)'
                         % ('feedback' if name == 'fb' else 'Next button', m[name], MARGIN, m['fold']))
        if m['wide'] > m['view']:
            rep.fail(where, 'sideways', 'the page scrolls sideways (%d px wide in %d)' % (m['wide'], m['view']))
    print('  %s: after a wrong answer, %s%s' % (tag, '; '.join(out), '' if enforce else ' (measured, not failed: the Aa exception)'))


WRONG_FIT_RUNS = [(s, False) for s in PHONES] + [(s, True) for s in AA_PHONES] + [((320, 568), True)]


def wrong_fit_id(size, aa):
    return 'wrong answers %dx%d%s' % (size[0], size[1], ' Aa' if aa else '')


def wrong_fit_run(rep, pw, base, chromium, bank, size, aa, page_plant=None):
    """Order Them's and Calculate's wrong-answer screens on one phone, normal or Aa (NNL-PHONE-NEXT). Returns its page errors."""
    browser, page, errs = open_page(pw, base, chromium, size, True, False, page_plant, aa=aa)
    if bank is None:                       # a unit of its own: the bank is read from this page
        bank = page.evaluate(BANK_JS)
    if not aa:
        spent_pass(rep, page, bank)
    wrong_fit_pass(rep, page, bank, size, aa, enforce=not (aa and size == (320, 568)))
    close(browser, page)
    return errs


def phones_wrong_fit(rep, pw, base, chromium, bank, page_plant=None):
    """Every wrong-answer screen, on every phone, normal and Aa: a planted fault's run does all of them."""
    errors = []
    for size, aa in WRONG_FIT_RUNS:
        errors += wrong_fit_run(rep, pw, base, chromium, bank, size, aa, page_plant)
    return errors


BANK_JS = 'JSON.parse(JSON.stringify({PLACE: PLACE_QUESTIONS, ORDER: ORDER_QUESTIONS, CALC: CALC_QUESTIONS}))'


def run_page(rep, chromium=None, verbose=False, patched_helper=False, page_plant=None):
    """A self-test run's page work: it does only what its plant needs, the desktop marking (patched_helper), or the
    Calculate options, the moving on and every wrong-answer screen (page_plant). The checks of an unplanted run are
    the units of run_units()."""
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser, page, errors = open_page(pw, base, chromium, (1000, 900), False, patched_helper, page_plant)
            bank = page.evaluate(BANK_JS)
            if not patched_helper:
                read = calc_options_pass(rep, page, bank['CALC'])
                advance_pass(rep, page, bank)
                if verbose:
                    print('  %d Calculate option buttons read (%d items, %d seeds each)' % (read, len(bank['CALC']), len(SEEDS)))
            if page_plant:
                close(browser, page)
                errors += phones_wrong_fit(rep, pw, base, chromium, bank, page_plant)
                for e in errors:
                    rep.fail('page', 'error', e)
                return bank, 0, read
            clicks = desktop_pass(rep, page, bank['PLACE'], verbose)
            close(browser, page)
            for e in errors:
                rep.fail('page', 'error', e)
            return bank, clicks, 0
    finally:
        proc.terminate()
        proc.wait()


# The checks of an unplanted run, in run order. Each is one unit (contract NNL-SHARD) and opens its own page.
CHECK_UNITS = (['bank keys', 'Calculate options', 'moving on', 'helper and Place It at 1000px', 'arrow keys']
               + ['phone %dx%d' % s for s in PHONES] + [wrong_fit_id(s, aa) for s, aa in WRONG_FIT_RUNS])


def read_bank(chromium=None):
    """The bank, read from the page as served."""
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser, page, _ = open_page(pw, base, chromium, (1000, 900), False, False)
            bank = page.evaluate(BANK_JS)
            close(browser, page)
            return bank
    finally:
        proc.terminate()
        proc.wait()


def run_units(rep, ran, shard=None, chromium=None, verbose=False):
    """The unplanted run's checks named in `ran` (CHECK_UNITS ids), each timed as its unit, in run order. Returns the counts
    {'items', 'clicks', 'read'} of the units that ran."""
    from playwright.sync_api import sync_playwright
    stats = {'items': None, 'clicks': 0, 'read': 0}
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            def timed(uid):
                return shard.unit(uid) if shard else contextlib.nullcontext()

            def on_desktop(uid, fn):
                with timed(uid):
                    browser, page, errors = open_page(pw, base, chromium, (1000, 900), False, False)
                    fn(page, page.evaluate(BANK_JS))
                    close(browser, page)
                    for e in errors:
                        rep.fail('page', 'error', e)

            def calc(page, bank):
                stats['read'] += calc_options_pass(rep, page, bank['CALC'])
                if verbose:
                    print('  %d Calculate option buttons read (%d items, %d seeds each)' % (stats['read'], len(bank['CALC']), len(SEEDS)))

            def helper_and_place(page, bank):
                h = page.evaluate(JS_HELPER)
                for (p, t, got), want in zip(h['cases'], HELPER_WANT):
                    if got is not want:
                        rep.fail('MaffsNumberLine', 'snapped', 'placed %s, target %s gave %s, expected %s' % (p, t, got, want))
                if 'must snap (canon §7.1.2)' not in h['cont']:
                    rep.fail('MaffsNumberLine', 'continuous', 'expected a throw "must snap (canon §7.1.2)", got %r' % h['cont'])
                stats['clicks'] += desktop_pass(rep, page, bank['PLACE'], verbose)

            def bank_keys(page, bank):
                stats['items'] = sum(len(v) for v in bank.values())
                check_bank(rep, bank, verbose)

            desktop = {'bank keys': bank_keys, 'Calculate options': calc,
                       'moving on': lambda page, bank: advance_pass(rep, page, bank),
                       'helper and Place It at 1000px': helper_and_place,
                       'arrow keys': lambda page, bank: keys_pass(rep, page)}
            for uid in ran:
                if uid in desktop:
                    on_desktop(uid, desktop[uid])
                    continue
                with timed(uid):
                    size = next((s for s in PHONES if uid == 'phone %dx%d' % s), None)
                    if size:
                        browser, page, errors = open_page(pw, base, chromium, size, True, False)
                        phone_pass(rep, page, page.evaluate(BANK_JS)['PLACE'], size, verbose)
                        close(browser, page)
                    else:
                        size, aa = next((s, a) for s, a in WRONG_FIT_RUNS if wrong_fit_id(s, a) == uid)
                        errors = wrong_fit_run(rep, pw, base, chromium, None, size, aa)
                    for e in errors:
                        rep.fail('page', 'error', e)
    finally:
        proc.terminate()
        proc.wait()
    return stats


def plant_id(name):
    return 'plant ' + name


def selftest(bank, chromium, mine=None, shard=None):
    """The planted faults named in `mine` (plant_id of each; all when None), each timed as its unit."""
    lines, ok = [], True
    base = Report()
    check_bank(base, bank)

    def record(name, rep, baseline):
        nonlocal ok
        new = [f for f in rep.fails if f not in baseline]
        ok = ok and bool(new)
        lines.append('  self-test %-42s %s' % (name, ('caught: ' + new[0][:100]) if new else '*** MISSED ***'))

    def expect(name, fn):
        b = copy.deepcopy(bank)
        fn(b)
        rep = Report()
        check_bank(rep, b)
        record(name, rep, base.fails)

    def calc_key(b):
        b['CALC'][0]['answer'] += 1

    def order_key(b):
        a = b['ORDER'][0]['answer']
        a[0], a[1] = a[1], a[0]

    def page_run(name, **kw):
        nonlocal ok
        rep = Report()
        try:
            run_page(rep, chromium, **kw)
        except pc.StalePlant as e:                                              # a plant that did not apply fails the run
            ok = False
            lines.append('  self-test %-42s %s' % (name[:42], e))
            return
        record(name, rep, [])

    steps = [('wrong Calculate key (first item + 1)', lambda: expect('wrong Calculate key (first item + 1)', calc_key)),
             ('wrong Order Them key (first two swapped)', lambda: expect('wrong Order Them key (first two swapped)', order_key)),
             ('0.5 tolerance planted in the helper', lambda: page_run('0.5 tolerance planted in the helper', patched_helper=True))]  # the audit's F1, F2
    for plant in PAGE_PLANTS:
        steps.append((plant[0], lambda plant=plant: page_run(plant[0], page_plant=plant)))
    for name, fn in steps:
        if mine is not None and plant_id(name) not in mine:
            continue
        with (shard.unit(plant_id(name)) if shard else contextlib.nullcontext()):
            fn()
    return ok, lines


PLANT_UNITS = [plant_id(n) for n in (['wrong Calculate key (first item + 1)', 'wrong Order Them key (first two swapped)',
                                      '0.5 tolerance planted in the helper'] + [p[0] for p in PAGE_PLANTS])]


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--chromium', help='Chromium executable (a cloud sandbox: /opt/pw-browsers/chromium)')
    bc.shard_args(ap)
    args = ap.parse_args()

    # Every unit, in the order of the full run: the checks, then the plants.
    shard = bc.Shard(__file__, args)
    mine = shard.pick(CHECK_UNITS + ([] if args.no_selftest else PLANT_UNITS))
    ran = [u for u in mine if u in CHECK_UNITS]
    planted = [u for u in mine if u in PLANT_UNITS]

    rep = Report()
    stats = run_units(rep, ran, shard, args.chromium, args.verbose) if ran else {'items': None, 'clicks': 0, 'read': 0}
    for f in rep.fails:
        print('FAIL ' + f)
    ok = not rep.fails
    if planted:
        s_ok, lines = selftest(read_bank(args.chromium), args.chromium, mine, shard)
        print('\nFault-injection self-test (patched copies; no file is touched):')
        for ln in lines:
            print(ln)
        ok = ok and s_ok
    print('\n%s: %d FAIL(s); %s%d placements marked in Chromium, %d Calculate option buttons read (every one on the line)%s'
          % ('PASS' if ok else 'FAILED', len(rep.fails),
             '%d items (Order Them and Calculate keys recomputed), ' % stats['items'] if stats['items'] else '',
             stats['clicks'], stats['read'],
             ', every target reached on three phones' if all(u in mine for u in CHECK_UNITS) else ''))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
