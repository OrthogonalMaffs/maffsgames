#!/usr/bin/env python3
# ci-shards: Decimal Detective (Line-Up and Round Up keys recomputed, Line-Up and Place It start states, every answer marked in Chromium, every item's phone fit) | | 2
"""Decimal Detective: every key recomputed, and every answer marked through the real page.

The bank (45 items, one level: 15 Line-Up, 15 Round Up, 15 Place It) was keyed by hand and never
verified. The resit correctness audit of 4 Oct 2026 found a free mark (Place It's marker started on
the answer for 4.5 and 5.5, with Check enabled: F1), identical cards in three Line-Up rows (F7) and
two equal distractors in one Round Up question, 9.5 and 9.50 (F6).

The bank is read from the live page (post any runtime patch), then:
  Line-Up: the sorted row recomputed with Decimal and compared value by value; the sorted row is the
    suspects rearranged; no two cards in a row are the same string (Jon, 4 Oct 2026); two cards
    equal in value (0.77, 0.770) differ only by zeros on the end, which is what their feedback says.
  Round Up: every key recomputed half up with Decimal from the instruction (nearest tenth, whole
    number, N decimal places, 1 significant figure) and written as that rounding writes it; four
    options, the key among them exactly once, no two equal in value (SR-4) unless the question is
    in FORM_ASKS, whose ask names the form that tells them apart.
  Place It: the value lies on the line, on its half-tick grid (20 steps a line; a target off the grid
    could never be placed).
  Marking, in Chromium: every item is shown through the game's own loadQuestion().
    Line-Up: the recomputed order is marked right, and with any equal pair swapped; one wrong
      order (two unequal neighbours swapped) is marked wrong; a row with an equal pair shows the
      note naming both cards, right or wrong. The cards are moved by the page's own moveSuspect(),
      the one place a card moves.
    Line-Up's start (15 Nov 2026; todo 1.51: Check was enabled on load, and a shuffle could land on
      the key, a free mark): every row has two different values; for every item and each of SEEDS
      seeded shuffles, the start is the row's own cards, Check is disabled, and the start is not
      an order the key marks right (compared here with Decimal). Then a real mouse drag of one card
      onto its neighbour changes the order and enables Check, on every item; and on each phone a
      real touch drag does the same.
    Moving on (SR-36; Jon, 29 Dec 2026), for each type: right or wrong, the feedback carries its
      reason (computed here from the question's numbers, on every item) and MaffsNext's "Next Case";
      the page stays put and moves on once when it is pressed.
    Round Up: every option clicked; only the key is marked right.
    Place It (Jon's ruling on audit F4, 5 Oct 2026; canon 7.1.2): on load the marker is off the line
      and Check is disabled, so no item can score with no placement; pressing Check anyway marks
      nothing. Then, at 1000px with a mouse, a real click on every one of the 21 grid positions of
      every item: the marker must sit on that position, no value may be visible (the marker's label
      empty, and no number in the Place It area but the tick labels), and Check must say "Correct!"
      only when the position is the value, otherwise "You placed P. T is here." with both positions
      on the line; a right answer shows the value with the marker. The arrow keys move a placed
      marker one step (nothing before a placement, nothing past an end, nothing after Check).
    Phones, on a touch profile at 320x568, 375x667 and 390x844: the step buttons are at least 44px
      each way and below the line; for every item, one tap three steps from the value, then the step
      buttons, reach it with no value visible, and Check marks it right; after a right answer the
      feedback, and after a wrong answer the feedback and Next (the MaffsNext control), are on
      screen, above the 40px footer.
    Fit (contract DECIMAL-DETECTIVE-FIT, 22 Nov 2026; canon 7.6.1), in normal and Aa mode, at 320x568,
      375x667 and 390x844 (a touch profile) and 1366x768 and 1280x720: every item of every type, in page
      coordinates (rect + scrollY, as measure-phone-fit.py), against the fold (innerHeight - the 40px
      footer). Asking screen: every card, option, the number line with its tick labels and its marker
      (placed on the value), the step buttons and Check end above the fold; in Aa at 320x568, canon 7.6.1's
      exception, they start above it. After a wrong answer (every wrong option of a Round Up; a reversed
      Line-Up; a Place It one step off) and after a right Line-Up that carries the equal-value note: the
      feedback and then Next Case, in that order, end above the fold, at every size in both modes
      (NEXT_RECORDED, the sizes excused by a collapsed right order, is empty: it fits in full). No sideways
      scroll on the start screen, any asking or feedback screen, the reveal or the results screen.
    The session is never finished, so nothing is submitted; every request off the stub server is
    aborted.
A fault-injection self-test must FAIL each time: identical cards in a row and an equal-value
distractor (patched bank copies), a wrong Round Up key, and patched pages served in place of
the file (scripts/plant_common.py: a plant that does not apply is a STALE PLANT and fails the run):
the marker starting at 50% with Check enabled, a one-step tolerance in the marking, a live value
readout on the marker, Check enabled when a question loads, a Line-Up start left as shuffled (so
some seed starts on the key), a right answer that moves on by itself, a reason with one wrong figure, a wrong answer that moves on by
itself, the old phone header (its right-hand group runs off the edge in Aa: sideways scroll) and
Line-Up's old phone spacing (Next below the fold at 320x568). A fit plant stops at its first
finding (STALE-PLANTS-STOP). It runs unless --no-selftest. The file is never touched.

    python scripts/verify-decimal-detective.py [--verbose] [--no-selftest] [--chromium PATH]
    python scripts/verify-decimal-detective.py --shard 1/2      # part 1 of 2 of its work units (CI, # ci-shards)
    python scripts/verify-decimal-detective.py --list-units     # the units: desktop, each phone, fit, bank, each page plant
"""
import argparse
import copy
import os
import re
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'decimal-detective'
COUNTS = {'LINEUP': 15, 'ROUNDUP': 15, 'PLACEIT': 15}
NOTE = "{0} and {1} are equal: a zero on the end doesn't change the value."
ORDER = 'The right order: '   # a wrong Line-Up's note: the bank's sorted row as written (canon 7.6)

# Round Up questions whose ask names the form, so two options equal in value are told apart by it
# (SR-4). (value, instruction) -> reason.
FORM_ASKS = {
    ('7.895', 'Round to 2 decimal places'):
        '7.90 is the key and 7.9 its 1 d.p. form: "2 decimal places" names the form (audit F6 note)',
}

# Place It: every line has 10 tick gaps, and the marker snaps to half a gap.
STEPS = 20
PHONES = [(320, 568), (375, 667), (390, 844)]
FOOTER = 40
SEEDS = range(1, 61)   # seeded shuffles of each Line-Up row's start
STAY_PROBE_MS = 1000

# The planted Place It faults, each a page served in place of the file: (fixed text, planted text).
PATCHES = {
    'start': ('until 5 Oct 2026.\n  markerPos = null;',                       # the pre-4 Oct start
              'until 5 Oct 2026.\n  markerPos = 0.5;'),
    'tolerance': ("const isCorrect = MaffsNumberLine.placementCorrect({ placed: placed, target: data.value, mode: 'snapped' });",
                  'const isCorrect = Math.abs(placed - data.value) <= (data.max - data.min) / 20 + 1e-9;'),
    'readout': ("  marker.style.display = '';\n  document.getElementById('checkBtn').disabled = false;\n  setStepButtons();",
                "  marker.style.display = '';\n  document.getElementById('checkBtn').disabled = false;\n  setStepButtons();\n"
                "  document.getElementById('markerValue').textContent = formatPlaceit(placeitValue(placeItData, markerPos));"),
    'check-on-load': ("Line-Up left it so.\n  document.getElementById('checkBtn').disabled = true;",
                      "Line-Up left it so.\n  document.getElementById('checkBtn').disabled = false;"),
    'start-as-shuffled': ("  if (lineupMarks(shuffled.map(s => s.numeric), data).every(Boolean)) shuffled.push(shuffled.shift());\n",
                          "  /* planted: the start left as shuffled */\n"),
    'right-moves-on': ("  MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, label: 'Next Case \\u2192',",
                       "  if (isCorrect) MaffsLock.timer(nextQuestion, 1000);\n  else MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, label: 'Next Case \\u2192',"),
    'why-figure': ("`Keep up to the ${name}. The next digit is ${next}, `", "`Keep up to the ${name}. The next digit is ${next + 1}, `"),
    'order-removed': ("(allCorrect ? '' : 'The right order: ' + data.sorted.join(', ') + '. ')", "''"),
    'order-reversed': ("data.sorted.join(', ')", "data.sorted.slice().reverse().join(', ')"),
    # The phone header before DECIMAL-DETECTIVE-FIT: no wrap, so in Aa its right-hand group ran off the right edge.
    'aa-header': ('.header{padding:5px 12px;gap:8px;flex-wrap:wrap;row-gap:2px}\n'
                  '.header-div,.header-title{display:none}\n'
                  '.header-right{gap:8px;flex-wrap:wrap;justify-content:flex-end;min-width:0}\n', ''),
    # Line-Up's phone spacing before it: the arrow, the zone and the cards as they were, the prompt kept after Check.
    'lineup-spacing': ('.arrow-hint{margin:2px 0;font-size:15px}\n'
                       '.arrow-hint span[style]{font-size:18px !important}\n'
                       '.lineup-zone{gap:8px;margin:4px 0 8px;padding:8px 6px;min-height:0}\n'
                       '.suspect-card{padding:8px 12px;line-height:1.35}\n'
                       '/* Once Next Case shows, Line-Up\'s prompt and arrow are spent (canon 7.6.1: hide what cannot be used): the prompt is\n'
                       '   its title, which the header\'s pill also shows, and its instruction. The right order in the feedback takes their room. */\n'
                       '#gameScreen:has(#nextMount .maffs-next):has(#lineupZone) .arrow-hint,\n'
                       '#gameScreen:has(#nextMount .maffs-next):has(#lineupZone) #questionPrompt{display:none}\n', ''),
    'wrong-moves-on': ("  MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, label: 'Next Case \\u2192',",
                       "  if (!isCorrect) MaffsLock.timer(nextQuestion, 1000);\n  else MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, label: 'Next Case \\u2192',"),
}
PLACEIT_PATCHES = ('start', 'tolerance', 'readout')   # their self-test run is the desktop Place It pass
# The fit plants run the fit pass only where the fault shows: (mode, sizes).
FIT_PATCHES = {'aa-header': ('aa', [(320, 568), (375, 667), (390, 844)]), 'lineup-spacing': (None, [(320, 568)])}
NOTE_PATCHES = ('order-removed', 'order-reversed', 'why-figure')     # theirs is the moving-on pass alone (the CI budget)


class Report:
    def __init__(self):
        self.fails = []

    def fail(self, where, what, detail):
        self.fails.append('%s %s: %s' % (where, what, detail))


def round_key(value, instruction):
    """The rounded value as that rounding writes it, or None for an instruction not understood."""
    v = D(value)
    if instruction == 'Round to the nearest tenth':
        return str(v.quantize(D('0.1'), ROUND_HALF_UP))
    if instruction == 'Round to the nearest whole number':
        return str(v.quantize(D('1'), ROUND_HALF_UP))
    m = re.fullmatch(r'Round to (\d+) decimal places?', instruction)
    if m:
        return str(v.quantize(D(1).scaleb(-int(m.group(1))), ROUND_HALF_UP))
    if instruction == 'Round to 1 significant figure':
        r = v.quantize(D(1).scaleb(v.adjusted()), ROUND_HALF_UP)
        return str(int(r)) if r == r.to_integral_value() else str(r)
    return None


def num(s):
    try:
        return D(s)
    except Exception:
        return None


def check_bank(rep, bank, verbose=False):
    for name, n in COUNTS.items():
        if len(bank.get(name, [])) != n:
            rep.fail(name, 'count', '%d items, expected %d (a change to the bank needs this verifier '
                     'updated)' % (len(bank.get(name, [])), n))

    for i, q in enumerate(bank.get('LINEUP', []), 1):
        where = 'Line-Up %d %s' % (i, q['suspects'])
        sus, srt = q['suspects'], q['sorted']
        if sorted(sus) != sorted(srt):
            rep.fail(where, 'sorted', 'the sorted row %s is not the suspects rearranged' % srt)
        want = sorted(D(s) for s in sus)
        if [D(s) for s in srt] != want:
            rep.fail(where, 'key', 'sorted row %s, recomputed %s' % (srt, [str(x) for x in want]))
        dups = sorted(set(s for s in sus if sus.count(s) > 1))
        if dups:
            rep.fail(where, 'identical', 'cards %s appear more than once in the row (Jon, 4 Oct 2026)' % dups)
        for a in sus:
            for b in sus:
                if a < b and D(a) == D(b) and a.rstrip('0') != b.rstrip('0'):
                    rep.fail(where, 'equal-value', '%s and %s are equal but not by a zero on the end; '
                             'the feedback would be wrong' % (a, b))
        if verbose:
            print('  %s -> %s' % (where, srt))

    for i, q in enumerate(bank.get('ROUNDUP', []), 1):
        where = 'Round Up %d %s, %s' % (i, q['value'], q['instruction'].lower())
        key, opts = q['answer'], q['options']
        want = round_key(q['value'], q['instruction'])
        if want is None:
            rep.fail(where, 'unread', 'instruction %r not understood: extend round_key()' % q['instruction'])
        elif key != want:
            rep.fail(where, 'key', 'keyed %s, recomputed half up %s' % (key, want))
        if len(opts) != 4:
            rep.fail(where, 'options', '%d options, SR-4 wants four: %s' % (len(opts), opts))
        if opts.count(key) != 1:
            rep.fail(where, 'options', 'the key %s appears %d times in %s' % (key, opts.count(key), opts))
        if len(set(opts)) != len(opts):
            rep.fail(where, 'options', 'an option is repeated: %s' % opts)
        vals = {}
        for o in opts:
            v = num(o)
            if v is None:
                rep.fail(where, 'options', 'option %r is not a number' % o)
                continue
            if v in vals and vals[v] != o and (q['value'], q['instruction']) not in FORM_ASKS:
                rep.fail(where, 'value-equal', '%r and %r are equal in value (SR-4)' % (vals[v], o))
            vals.setdefault(v, o)
        if verbose:
            print('  %s: key %s, recomputed %s, options %s' % (where, key, want, opts))
    for value, instr in FORM_ASKS:
        if not any(q['value'] == value and q['instruction'] == instr for q in bank.get('ROUNDUP', [])):
            rep.fail('FORM_ASKS', 'stale', '(%s, %s) matches no question: re-read it' % (value, instr))

    for i, q in enumerate(bank.get('PLACEIT', []), 1):
        if not D(str(q['min'])) <= D(str(q['value'])) <= D(str(q['max'])):
            rep.fail('Place It %d' % i, 'range', '%s is not on the line %s to %s' % (q['value'], q['min'], q['max']))
        elif grid_index(q) is None:
            rep.fail('Place It %d' % i, 'grid', '%s is not on the half-tick grid of %s to %s (steps of %s): '
                     'it could never be placed' % (q['value'], q['min'], q['max'], fmt(step_of(q))))


def step_of(q):
    return (F(str(q['max'])) - F(str(q['min']))) / STEPS


def grid_value(q, k):
    return F(str(q['min'])) + k * step_of(q)


def grid_index(q):
    """The value's grid position (0..20), or None when it is off the grid."""
    k = (F(str(q['value'])) - F(str(q['min']))) / step_of(q)
    return int(k) if k.denominator == 1 else None


def fmt(x):
    """A value as the game writes it (formatPlaceit: no trailing zeros)."""
    d = D(x.numerator) / D(x.denominator)
    t = format(d.normalize(), 'f')
    return t


# ---------------------------------------------------------------------------------------------
# The page
# ---------------------------------------------------------------------------------------------
JS_LOAD = '''([type, data]) => { questions = [{type, data}]; currentQ = 0; answered = false; loadQuestion(); }'''
# Put the cards in `order` with the page's own moveSuspect(), so Check is enabled as a student's drag
# enables it; when the start is already that order, one card goes there and back.
JS_ORDER = '''(order) => {
  const zone = document.getElementById('lineupZone');
  const now = () => [...zone.querySelectorAll('.suspect-card')];
  order.forEach((s, i) => { const cards = now(), c = cards.find(c => c.dataset.display === s);
    if (cards[i] !== c) moveSuspect(c, cards[i]); });
  if (document.getElementById('checkBtn').disabled) { const c = now(); moveSuspect(c[0], c[1]); moveSuspect(c[0], c[1]); }
  return now().map(c => c.dataset.display);
}'''
# Math.random replaced by mulberry32 from a seed, so a shuffle can be repeated.
JS_SEED = '''(seed) => { let a = seed >>> 0; Math.random = function () {
  a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }'''
JS_LINEUP = '''() => ({order: [...document.querySelectorAll('#lineupZone .suspect-card')].map(c => c.dataset.display),
  checkDisabled: document.getElementById('checkBtn').disabled,
  checkShown: getComputedStyle(document.getElementById('checkBtn')).display !== 'none'})'''
JS_CARD_XY = '''(i) => { const b = document.querySelectorAll('#lineupZone .suspect-card')[i].getBoundingClientRect();
  return [b.left + b.width / 2, b.top + b.height / 2]; }'''
JS_LOAD2 = '''([type, data]) => { questions = [{type, data}, {type, data}]; currentQ = 0; loadQuestion(); }'''
JS_NEXT_STATE = '''() => { const n = document.querySelectorAll('#gameScreen .maffs-next');
  return {q: currentQ, next: n.length, label: n.length ? n[0].textContent : null}; }'''
JS_NOTE = '''() => { const n = document.querySelector('#feedback .feedback-note'); return n ? n.textContent : null; }'''
JS_FEEDBACK = '''() => { const f = document.getElementById('feedback');
  return f.style.display === 'none' ? null : f.textContent.trim(); }'''
# The marker's place and every number the student can see in the Place It area (the tick labels and,
# if any, a value label).
JS_PLACE = '''() => { const mv = document.getElementById('markerValue'), box = document.getElementById('placeItBox');
  const shown = mv && getComputedStyle(mv).display !== 'none' && mv.offsetParent !== null ? mv.textContent.trim() : '';
  return {pos: markerPos, k: markerPos === null ? null : Math.round(markerPos * 20),
          label: shown, numbers: (box.innerText.match(/\\d+(?:\\.\\d+)?/g) || []),
          ticks: [...box.querySelectorAll('.tick-label')].map(t => t.textContent.trim()),
          checkDisabled: document.getElementById('checkBtn').disabled}; }'''
JS_X = '''(k) => { const l = document.getElementById('numberLine').getBoundingClientRect();
  return [l.left + k / 20 * l.width, l.top + l.height / 2]; }'''
JS_FOLD = '''() => { const fb = document.getElementById('feedback').getBoundingClientRect();
  const n = document.querySelector('#nextMount .maffs-next'), nb = n ? n.getBoundingClientRect() : null;
  return {fbTop: fb.top, fbBottom: fb.bottom, nextShown: !!n, nextTop: nb ? nb.top : null,
          nextBottom: nb ? nb.bottom : null, nextH: nb ? nb.height : 0, fold: innerHeight - 40}; }'''


def verdict(text):
    if text is None:
        return None
    return 'right' if text.startswith('Correct') else 'wrong' if text.startswith('Not quite') else text


def open_page(pw, base, chromium, viewport, touch, patch, aa=False, start=True):
    page_url = base + '/games/' + SLUG + '/'
    browser = pw.chromium.launch(**({'executable_path': chromium} if chromium else {}))
    ctx = browser.new_context(viewport={'width': viewport[0], 'height': viewport[1]},
                              has_touch=touch, is_mobile=touch)
    if aa:                                       # the shared toggle's stored preference, as a student who turned it on
        ctx.add_init_script("try { localStorage.setItem('mfg_accessible', 'true'); } catch (e) {}")
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)   # MaffsLock's 300 ms window: the sweep answers at once
    ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)   # MaffsNext's 3 s floor: Next Case is pressed at once
    planted = None                               # a plant that does not apply raises StalePlant here, before anything is served
    if patch:
        fixed, new = PATCHES[patch]
        with open(os.path.join(HERE, '..', 'games', SLUG, 'index.html'), encoding='utf-8') as f:
            planted = pc.apply_plant(f.read(), fixed, new, name=patch)
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))

    def route(r):
        url = r.request.url
        if not url.startswith(base):
            return r.abort()
        if planted is not None and url.split('?')[0] == page_url:
            return r.fulfill(status=200, content_type='text/html', body=planted)
        return r.continue_()
    page.route('**/*', route)
    page.route(lambda u: bc.is_font_cdn(u), bc.serve_real_font)  # FONT-FIT: KaTeX and the text faces from scripts/fonts/, the fonts students see
    page.goto(page_url + '?cb=verify', wait_until='load', timeout=20000)
    page.wait_for_function('typeof PLACEIT_QUESTIONS !== "undefined" && window.MaffsNumberLine', timeout=8000)
    if start:
        page.evaluate('startGame()')
    return browser, page, errors


def no_value_shown(rep, where, st):
    """Before Check: no value on the marker, and no number in the Place It area but the tick labels."""
    if st['label']:
        rep.fail(where, 'readout', 'the marker shows %r before Check' % st['label'])
    extra = [n for n in st['numbers'] if n not in st['ticks']]
    if extra:
        rep.fail(where, 'readout', 'numbers other than the tick labels are visible before Check: %s' % extra)


def start_state(rep, page, q, where):
    page.evaluate(JS_LOAD, ['placeit', q])
    st = page.evaluate('''() => ({pos: markerPos,
      shown: getComputedStyle(document.getElementById('lineMarker')).display !== 'none',
      disabled: document.getElementById('checkBtn').disabled})''')
    if st['shown'] or st['pos'] is not None:
        rep.fail(where, 'start', 'the marker starts on the line (at %s of it)' % st['pos'])
    if not st['disabled']:
        rep.fail(where, 'start', 'Check is enabled before the student has placed the marker')
    page.evaluate('checkAnswer()')
    if page.evaluate(JS_FEEDBACK) is not None:
        rep.fail(where, 'start', 'Check with no placement marks the question: %r' % page.evaluate(JS_FEEDBACK))


def desktop_placeit(rep, page, items):
    """Every grid position of every item, a real click, then Check. Returns the number of clicks."""
    clicks = 0
    for i, q in enumerate(items, 1):
        where = 'Place It %d (%s on %s to %s)' % (i, q['value'], q['min'], q['max'])
        start_state(rep, page, q, where)
        target = F(str(q['value']))
        for k in range(STEPS + 1):
            v = grid_value(q, k)
            page.evaluate(JS_LOAD, ['placeit', q])
            x, y = page.evaluate(JS_X, k)
            page.mouse.click(x, y)
            st = page.evaluate(JS_PLACE)
            if st['k'] != k:
                rep.fail(where, 'tap', 'a click on %s placed the marker at step %s, not %d' % (fmt(v), st['k'], k))
                continue
            no_value_shown(rep, where + ' at ' + fmt(v), st)
            if st['checkDisabled']:
                rep.fail(where, 'placing', 'Check is still disabled after the marker is placed')
                continue
            page.click('#checkBtn')
            clicks += 1
            text = page.evaluate(JS_FEEDBACK) or ''
            after = page.evaluate(JS_PLACE)
            ring = page.evaluate("getComputedStyle(document.getElementById('targetMarker')).display !== 'none'")
            if v == target:
                if verdict(text) != 'right':
                    rep.fail(where, 'marking', 'the marker on the value shows %r' % text)
                elif after['label'] != fmt(target):
                    rep.fail(where, 'after Check', 'a right answer shows %r with the marker, not %s'
                             % (after['label'], fmt(target)))
            else:
                want = 'You placed %s. %s is here.' % (fmt(v), fmt(target))
                if verdict(text) != 'wrong':
                    rep.fail(where, 'marking', 'the marker on %s shows %r: only the value may be marked right'
                             % (fmt(v), text))
                elif want not in text:
                    rep.fail(where, 'feedback', 'the marker on %s shows %r, without %r' % (fmt(v), text, want))
                if not ring:
                    rep.fail(where, 'after Check', 'the value\'s position is not shown on the line')
    return clicks


def keys_placeit(rep, page, q):
    page.evaluate(JS_LOAD, ['placeit', q])
    page.keyboard.press('ArrowRight')
    if page.evaluate('markerPos') is not None:
        rep.fail('arrow keys', 'before placing', 'ArrowRight placed a marker before the student did')
    for k, key, want in ((0, 'ArrowRight', 1), (5, 'ArrowLeft', 4), (0, 'ArrowLeft', 0), (STEPS, 'ArrowRight', STEPS)):
        page.evaluate(JS_LOAD, ['placeit', q])
        page.mouse.click(*page.evaluate(JS_X, k))
        page.keyboard.press(key)
        got = page.evaluate(JS_PLACE)['k']
        if got != want:
            rep.fail('arrow keys', key, 'from step %d gave step %s, expected %d' % (k, got, want))
    page.evaluate(JS_LOAD, ['placeit', q])
    page.mouse.click(*page.evaluate(JS_X, 3))
    page.click('#checkBtn')
    page.keyboard.press('ArrowRight')
    if page.evaluate(JS_PLACE)['k'] != 3:
        rep.fail('arrow keys', 'after answering', 'ArrowRight moved the marker after Check')


def tap_line(page, k):
    """A real tap on grid position k, relative to the line (Playwright scrolls it into view first)."""
    box = page.locator('#numberLine').bounding_box()
    page.locator('#numberLine').tap(position={'x': k / STEPS * box['width'], 'y': box['height'] / 2}, force=True)


def phone_placeit(rep, page, items, size, verbose):
    """Layout at one phone size; every item reached with one tap and the step buttons; the fold."""
    tag = '%dx%d' % size
    page.evaluate(JS_LOAD, ['placeit', items[0]])
    page.evaluate('window.scrollTo(0, 0)')
    tap_line(page, 0)
    page.evaluate('window.scrollTo(0, 0)')
    m = page.evaluate('''() => { const r = id => { const b = document.getElementById(id).getBoundingClientRect();
        return {t: b.top, b: b.bottom, w: b.width, h: b.height}; };
      return {line: r('numberLine'), wrap: document.querySelector('.number-line-wrap').getBoundingClientRect().bottom,
              left: r('stepLeft'), right: r('stepRight'), check: r('checkBtn'), fold: innerHeight - 40}; }''')
    if m['check']['b'] > m['fold']:
        rep.fail(tag, 'fold', 'with a marker placed, Check ends at %.0f, under the footer (%.0f)' % (m['check']['b'], m['fold']))
    for side in ('left', 'right'):
        b = m[side]
        if b['w'] < 44 or b['h'] < 44:
            rep.fail(tag, 'step button', 'the %s button is %.0fx%.0fpx, under 44px' % (side, b['w'], b['h']))
        if b['t'] < m['wrap']:
            rep.fail(tag, 'step button', 'the %s button overlaps the number line (top %.0f, line box ends %.0f)'
                     % (side, b['t'], m['wrap']))
    print('  %s: grid step %.1fpx; step buttons %.0fx%.0fpx, %.0fpx below the line box; Check ends %.0f, fold %.0f'
          % (tag, m['line']['w'] / STEPS, m['left']['w'], m['left']['h'], m['left']['t'] - m['wrap'],
             m['check']['b'], m['fold']))

    presses, worst, fold = 0, None, m['fold']
    for i, q in enumerate(items, 1):
        where = '%s Place It %d (%s on %s to %s)' % (tag, i, q['value'], q['min'], q['max'])
        kt = grid_index(q)
        for right in (True, False):
            page.evaluate(JS_LOAD, ['placeit', q])
            page.evaluate('window.scrollTo(0, 0)')
            k0 = kt + 3 if kt + 3 <= STEPS else kt - 3
            tap_line(page, k0)
            st = page.evaluate(JS_PLACE)
            if st['k'] is None:
                rep.fail(where, 'tap', 'a tap on the line placed no marker')
                break
            goal = kt if right else (kt - 1 if kt > 0 else kt + 1)
            for _ in range(STEPS + 5):
                if st['k'] == goal:
                    break
                page.tap('#stepRight' if st['k'] < goal else '#stepLeft')
                presses += 1
                st = page.evaluate(JS_PLACE)
                no_value_shown(rep, where, st)
            if st['k'] != goal:
                rep.fail(where, 'reach', 'the step buttons did not reach step %d (stuck at %s)' % (goal, st['k']))
                break
            page.tap('#checkBtn')
            text = page.evaluate(JS_FEEDBACK)
            if verdict(text) != ('right' if right else 'wrong'):
                rep.fail(where, 'marking', 'reached step %d with the step buttons, Check shows %r' % (goal, text))
            page.wait_for_timeout(60)   # MaffsScroll.reveal's second pass (an animation frame)
            f = page.evaluate(JS_FOLD)
            if not f['nextShown']:
                rep.fail(where, 'fold', 'after answering there is no MaffsNext control (canon 7.6)')
                continue
            if f['nextH'] < 44:
                rep.fail(where, 'fold', 'the Next control is %.0fpx tall, under 44px' % f['nextH'])
            if f['nextTop'] < 0 or f['nextBottom'] > f['fold'] or f['fbTop'] < 0:
                rep.fail(where, 'fold', 'after answering the feedback (%.0f-%.0f) and Next (%.0f-%.0f) are not '
                         'both on screen above the footer (%.0f)' % (f['fbTop'], f['fbBottom'], f['nextTop'],
                                                                     f['nextBottom'], f['fold']))
            worst = max(worst or 0, f['nextBottom'])
    print('  %s: %d items reached right and wrong, %d step-button taps; Next ends by %.0f, fold %.0f '
          '(innerHeight - %dpx footer)' % (tag, len(items), presses, worst or 0, fold, FOOTER))


# ---------------------------------------------------------------------------------------------
# Fit (contract DECIMAL-DETECTIVE-FIT): every item, both modes, five sizes
# ---------------------------------------------------------------------------------------------
LAPTOPS = [(1366, 768), (1280, 720)]
MODES = ('normal', 'aa')
# (mode, size) -> why Next may end below the fold there after a wrong answer: the sizes where the right order would be
# collapsed (canon 7.6.2). None: the right order fits in full at every size in both modes (measured 22 Nov 2026).
NEXT_RECORDED = {}
# Everything on the page in page coordinates (rect + scrollY). The controls are what a student answers with: Line-Up's
# cards, Round Up's options, the number line with its tick labels and marker, the step buttons, and Check.
JS_FIT = """() => { const vis = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
  const box = e => { const b = e.getBoundingClientRect(); return [b.top + scrollY, b.bottom + scrollY]; };
  const ctl = [...document.querySelectorAll('#lineupZone .suspect-card, .option-btn, #numberLine, #lineMarker, '
    + '.tick-label, .step-btn, #checkBtn')].filter(vis).map(box);
  const fb = document.getElementById('feedback'), n = document.querySelector('#nextMount .maffs-next');
  return {sw: document.documentElement.scrollWidth, vw: innerWidth, fold: innerHeight - 40,
          aa: document.body.classList.contains('accessible'),
          first: ctl.length ? Math.min(...ctl.map(c => c[0])) : null, last: ctl.length ? Math.max(...ctl.map(c => c[1])) : null,
          n: ctl.length, fb: vis(fb) ? box(fb) : null, next: n && vis(n) ? box(n) : null}; }"""
JS_SCREEN = """(id) => { showScreen(id); scrollTo(0, 0);
  return {sw: document.documentElement.scrollWidth, vw: innerWidth}; }"""


def fit_cases(bank):
    """Every item's asking screen and every Next it can show: (where, type, item, answer, ask). `answer` is how it is
    answered (a wrong order, option or position; or a right order with the equal-value note)."""
    for i, q in enumerate(bank['LINEUP'], 1):
        right = sorted(q['suspects'], key=D)
        yield 'Line-Up %d' % i, 'lineup', q, ('order', right[::-1]), True
        yield 'Line-Up %d (right)' % i, 'lineup', q, ('order', right), False
    for i, q in enumerate(bank['ROUNDUP'], 1):
        for k, o in enumerate(o for o in q['options'] if o != q['answer']):
            yield 'Round Up %d (%s, picked %s)' % (i, q['value'], o), 'roundup', q, ('option', o), k == 0
        yield 'Round Up %d (%s, right)' % (i, q['value']), 'roundup', q, ('option', q['answer']), False
    for i, q in enumerate(bank['PLACEIT'], 1):
        kt = grid_index(q)
        if kt is not None:
            yield 'Place It %d (%s)' % (i, q['value']), 'placeit', q, ('step', kt - 1 if kt > 0 else kt + 1), True
            yield 'Place It %d (%s, right)' % (i, q['value']), 'placeit', q, ('step', kt), False


def fit_pass(rep, pw, base, chromium, mode, size, bank, patch=None):
    """One mode at one size: every item's asking screen, every Next, and the width of every screen. Returns
    (worst asking end, worst Next end, the cases measured). A plant (patch) stops at its first finding."""
    tag = '%s %dx%d' % (mode, size[0], size[1])
    phone = size in PHONES
    browser, page, errors = open_page(pw, base, chromium, size, phone, patch, aa=(mode == 'aa'), start=False)
    worst_ask, worst_next, n = (0, ''), (0, ''), 0

    # Judged against the device's own size, never innerWidth or innerHeight: on a mobile profile Chromium widens the
    # layout viewport to the content, so a page 448px wide reports innerWidth 448 on a 320px phone.
    def sideways(where, st):
        if max(st['sw'], st['vw']) > size[0]:
            rep.fail(tag, where, 'the page scrolls sideways: %dpx wide on a %dpx screen' % (max(st['sw'], st['vw']), size[0]))

    try:
        st = page.evaluate(JS_FIT)
        if st['aa'] != (mode == 'aa'):
            rep.fail(tag, 'mode', 'Aa is %s, expected %s' % ('on' if st['aa'] else 'off', mode))
            return worst_ask, worst_next, n
        sideways('start screen', st)
        page.evaluate('startGame()')
        for where, kind, q, (how, val), ask in fit_cases(bank):
            if patch and rep.fails:
                break
            page.evaluate(JS_LOAD, [kind, q])
            if kind == 'placeit':     # the marker on the line: placed on the value, then moved to the answer
                page.evaluate('(k) => setMarkerPosition(k / 20)', grid_index(q))
            page.evaluate('scrollTo(0, 0)')
            if ask:
                st = page.evaluate(JS_FIT)
                n += 1
                sideways(where + ', asking', st)
                aa320 = mode == 'aa' and size == (320, 568)
                edge, what = (st['first'], 'start') if aa320 else (st['last'], 'end')
                st['fold'] = size[1] - FOOTER
                if not st['n'] or edge > st['fold']:
                    rep.fail(tag, where, 'asking: the answer controls %s at %s, below the fold (%d)%s'
                             % (what, edge, st['fold'], ' (Aa at 320x568: they must start above it)' if aa320 else ''))
                if st['last'] > worst_ask[0]:
                    worst_ask = (st['last'], where)
            if how == 'order':
                page.evaluate(JS_ORDER, val)
            elif how == 'option':
                page.evaluate('(o) => selectOption([...document.querySelectorAll(".option-btn")].find(b => b.dataset.option === o))', val)
            else:
                page.evaluate('(k) => setMarkerPosition(k / 20)', val)
            page.evaluate('checkAnswer()')
            page.wait_for_timeout(30)          # MaffsScroll.reveal's frame; page coordinates ignore its scroll
            page.evaluate('scrollTo(0, 0)')
            if kind == 'roundup':
                right = val == q['answer']
                want = expected_note(kind, q, right)
            elif kind == 'placeit':
                right = val == grid_index(q)
                want = expected_note(kind, q, right, grid_value(q, val))
            else:
                right = [D(x) for x in val] == sorted(D(x) for x in val)
                want = expected_note(kind, q, right)
            got = page.evaluate(JS_NOTE)
            if got != want:
                rep.fail(tag, where, 'the reason reads %r, expected %r' % (got, want))
            st = page.evaluate(JS_FIT)
            st['fold'] = size[1] - FOOTER
            n += 1
            sideways(where + ', feedback', st)
            if not st['next'] or not st['fb']:
                rep.fail(tag, where, 'no %s after answering' % ('Next Case' if not st['next'] else 'feedback'))
                continue
            if st['fb'][1] > st['next'][0] + 0.5:
                rep.fail(tag, where, 'the feedback (ends %.0f) is not above Next (starts %.0f)' % (st['fb'][1], st['next'][0]))
            if st['next'][1] > st['fold'] and (mode, size) not in NEXT_RECORDED:
                rep.fail(tag, where, 'after answering, Next Case ends at %.0f, below the fold (%d)' % (st['next'][1], st['fold']))
            if st['next'][1] > worst_next[0]:
                worst_next = (st['next'][1], where)
        if not (patch and rep.fails):
            sideways('results screen', page.evaluate(JS_SCREEN, 'resultsScreen'))
            page.evaluate("document.getElementById('revealOverlay').classList.add('active')")
            st = page.evaluate(JS_FIT)
            page.evaluate("document.getElementById('revealOverlay').classList.remove('active')")
            sideways('reveal', st)
        for e in errors:
            rep.fail(tag, 'page error', e)
        print('  fit %s: %d screens; controls end by %.0f (%s), Next by %.0f (%s); fold %d'
              % (tag, n, worst_ask[0], worst_ask[1], worst_next[0], worst_next[1], size[1] - FOOTER))
        return worst_ask, worst_next, n
    finally:
        close(browser, page)


def fit_unit(mode):
    return 'fit ' + mode


def marked_right(order, q):
    """Would the key mark this order right? Value by value against the row sorted here (Decimal)."""
    return [D(x) for x in order] == sorted(D(x) for x in q['suspects'])


def lineup_start(rep, page, items):
    """Every Line-Up row, SEEDS seeded shuffles: Check disabled, the start the row's own cards and never
    an order the key marks right; then a real mouse drag enables Check. Returns the starts read."""
    starts = 0
    for i, q in enumerate(items, 1):
        where = 'Line-Up %d' % i
        if len({D(x) for x in q['suspects']}) < 2:
            rep.fail(where, 'row', 'every card has the same value, so no start can be wrong')
            continue
        for seed in SEEDS:
            page.evaluate(JS_SEED, seed * 1000 + i)
            page.evaluate(JS_LOAD, ['lineup', q])
            st = page.evaluate(JS_LINEUP)
            starts += 1
            tag = 'seed %d start %s' % (seed, st['order'])
            if sorted(st['order']) != sorted(q['suspects']):
                rep.fail(where, 'start', 'not the row\'s own cards: %s' % tag)
            if not st['checkShown'] or not st['checkDisabled']:
                rep.fail(where, 'start', 'Check can be pressed before a card is moved: %s' % tag)
            if marked_right(st['order'], q):
                rep.fail(where, 'start', 'starts in an order the key marks right, a free mark: %s' % tag)
        # A student's own move: the first card dragged onto the second, with the mouse.
        before = page.evaluate(JS_LINEUP)['order']
        x0, y0 = page.evaluate(JS_CARD_XY, 0)
        x1, y1 = page.evaluate(JS_CARD_XY, 1)
        page.mouse.move(x0, y0)
        page.mouse.down()
        page.mouse.move((x0 + x1) / 2, (y0 + y1) / 2, steps=4)
        page.mouse.move(x1, y1, steps=4)
        page.mouse.up()
        after = page.evaluate(JS_LINEUP)
        if after['order'] == before:
            rep.fail(where, 'drag', 'dragging the first card onto the second moved nothing')
        elif after['checkDisabled']:
            rep.fail(where, 'drag', 'a card was moved (%s to %s) and Check is still disabled' % (before, after['order']))
    return starts


def touch_drag(rep, page, q, tag):
    """On a touch screen: Check disabled on a fresh Line-Up; a real touch drag of the first card onto the
    second (Chromium's own touch events) moves it and enables Check."""
    page.evaluate(JS_LOAD, ['lineup', q])
    page.evaluate('window.scrollTo(0, 0)')
    before = page.evaluate(JS_LINEUP)
    if not before['checkDisabled']:
        rep.fail(tag, 'Line-Up start', 'Check can be pressed before a card is moved')
    x0, y0 = page.evaluate(JS_CARD_XY, 0)
    x1, y1 = page.evaluate(JS_CARD_XY, 1)
    cdp = page.context.new_cdp_session(page)
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x0, 'y': y0}]})
    for k in range(1, 5):
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [
            {'x': x0 + (x1 - x0) * k / 4, 'y': y0 + (y1 - y0) * k / 4}]})
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    cdp.detach()
    after = page.evaluate(JS_LINEUP)
    if after['order'] == before['order']:
        rep.fail(tag, 'Line-Up touch drag', 'dragging the first card onto the second moved nothing')
    elif after['checkDisabled']:
        rep.fail(tag, 'Line-Up touch drag', 'a card was moved and Check is still disabled')


def equal_notes(q):
    return [NOTE.format(*sorted((x, y), key=len)) for k, x in enumerate(q['suspects'])
            for y in q['suspects'][k + 1:] if x != y and D(x) == D(y)]


def why_lineup(q):
    most = max(-D(x).as_tuple().exponent for x in q['sorted'])
    most = max(most, 0)
    row, prev = '', None
    for x in q['sorted']:
        v = D(x)
        row += ('' if prev is None else ' = ' if v == prev else ' < ') + '{:.{}f}'.format(v, most)
        prev = v
    return 'To %d d.p.: %s.' % (most, row)


def why_round(q):
    v, ins = D(q['value']), q['instruction']
    sf, dp = re.search(r'(\d+) significant figure', ins), re.search(r'(\d+) decimal places', ins)
    places = int(sf.group(1)) - 1 - v.adjusted() if sf else int(dp.group(1)) if dp else 1 if 'tenth' in ins else 0
    nxt = int(v.scaleb(places + 1)) % 10
    name = {-2: 'hundreds', -1: 'tens', 0: 'units', 1: 'tenths', 2: 'hundredths', 3: 'thousandths'}[places]
    return 'Keep up to the %s. The next digit is %d, %s%s.' % (
        name, nxt, '5 or more, so round up: ' if nxt >= 5 else 'under 5, so round down: ', q['answer'])


def why_place(q):
    step, value, lo = step_of(q), F(str(q['value'])), F(str(q['min']))
    along = (value - lo) / step
    return '1 step = %s, so %s is %d step%s from %s.' % (
        fmt(step), fmt(value), along, '' if along == 1 else 's', fmt(lo))


def expected_note(kind, q, right, placed=None):
    """The whole note for one answered item, computed here from the question's numbers."""
    if kind == 'roundup':
        return why_round(q)
    if kind == 'placeit':
        lead = '' if right else 'You placed %s. %s is here. ' % (fmt(placed), fmt(F(str(q['value']))))
        return lead + why_place(q)
    eq = ' '.join(equal_notes(q))
    lead = '' if right else ORDER + ', '.join(q['sorted']) + '. '
    return lead + why_lineup(q) + (' ' + eq if eq else '')


def lineup_note(rep, where, q, order, right, note):
    """Canon 7.6 and SR-36: a wrong Line-Up's note is the bank's sorted row as written, smallest first;
    right or wrong then the cards padded to the same places, and any equal-value note. The sorted row
    itself is recomputed with Decimal in check_bank."""
    want = expected_note('lineup', q, right)
    if (note or '') != want:
        rep.fail(where, 'feedback note', 'order %s (%s): the note reads %r, expected %r'
                 % (order, 'right' if right else 'wrong', note, want))


def advance_pass(rep, page, bank):
    """SR-36 for each type: right or wrong, the answer shows its reason and waits on Next Case (Jon, 29 Dec
    2026)."""
    plain = next(q for q in bank['LINEUP'] if len({D(x) for x in q['suspects']}) == len(q['suspects']))
    paired = next(q for q in bank['LINEUP'] if len({D(x) for x in q['suspects']}) < len(q['suspects']))
    rq, pq = bank['ROUNDUP'][0], next(q for q in bank['PLACEIT'] if grid_index(q) is not None)

    def answer(kind, q, right):
        page.evaluate(JS_LOAD2, [kind, q])
        if kind == 'lineup':
            order = sorted(q['suspects'], key=D)
            page.evaluate(JS_ORDER, order if right else order[::-1])
        elif kind == 'roundup':
            page.click('.option-btn[data-option="%s"]' % (q['answer'] if right else next(o for o in q['options'] if o != q['answer'])))
        else:
            kt = grid_index(q)
            page.evaluate('(k) => setMarkerPosition(k / 20)', kt if right else (kt - 1 if kt > 0 else kt + 1))
        page.click('#checkBtn')
        answer.note = page.evaluate(JS_NOTE)
        return verdict(page.evaluate(JS_FEEDBACK)), page.evaluate(JS_NEXT_STATE)

    def waits(where, what, st):
        if st['next'] != 1:
            rep.fail(where, what, '%d MaffsNext controls, expected 1 (canon 7.6)' % st['next'])
            return
        if not (st['label'] or '').startswith('Next Case'):
            rep.fail(where, what, 'the control reads %r, expected "Next Case"' % st['label'])
        page.wait_for_timeout(STAY_PROBE_MS + 500)
        if page.evaluate('currentQ') != 0:
            rep.fail(where, what, 'moved on by itself: it must wait for Next Case (canon 7.6)')
            return
        page.click('#nextMount .maffs-next')
        after = page.evaluate(JS_NEXT_STATE)
        if after['q'] != 1 or after['next']:
            rep.fail(where, what, 'Next Case left case %d and %d control(s)' % (after['q'] + 1, after['next']))

    for kind, q, name in (('lineup', plain, 'Line-Up'), ('roundup', rq, 'Round Up'), ('placeit', pq, 'Place It')):
        got, st = answer(kind, q, True)
        if got != 'right':
            rep.fail(name, 'right answer', 'marked %r' % got)
        if kind == 'lineup':
            lineup_note(rep, name, q, 'sorted', True, answer.note)
        if answer.note != expected_note(kind, q, True):
            rep.fail(name, 'right answer', 'the reason reads %r, expected %r' % (answer.note, expected_note(kind, q, True)))
        waits(name, 'right answer', st)
        got, st = answer(kind, q, False)
        if got != 'wrong':
            rep.fail(name, 'wrong answer', 'marked %r' % got)
        if kind == 'lineup':
            lineup_note(rep, name, q, 'reversed', False, answer.note)
        waits(name, 'wrong answer', st)
    got, st = answer('lineup', paired, True)          # right, with the equal-value note: it waits to be read
    if got != 'right':
        rep.fail('Line-Up with an equal pair', 'right answer', 'marked %r' % got)
    waits('Line-Up with an equal pair', 'right answer with its note', st)
    got, st = answer('lineup', paired, False)         # wrong, with an equal pair: the order, then the note
    if got != 'wrong':
        rep.fail('Line-Up with an equal pair', 'wrong answer', 'marked %r' % got)
    lineup_note(rep, 'Line-Up with an equal pair', paired, 'reversed', False, answer.note)
    waits('Line-Up with an equal pair', 'wrong answer', st)


DESKTOP = (1000, 900)
JS_BANK = ('JSON.parse(JSON.stringify({LINEUP: LINEUP_QUESTIONS, '
           'ROUNDUP: ROUNDUP_QUESTIONS, PLACEIT: PLACEIT_QUESTIONS}))')

# The page plants of the self-test, each a page served in place of the file: (patch, what it plants).
PAGE_PLANTS = (('start', 'Place It marker at 50%, Check enabled (page)'),        # the audit's F1
               ('tolerance', 'Place It one-step tolerance (page)'),               # F2, F3
               ('readout', 'Place It live value readout (page)'),                 # F4
               ('check-on-load', 'Check enabled when a question loads (page)'),   # todo 1.51
               ('start-as-shuffled', 'Line-Up start left as shuffled (page)'),    # todo 1.51
               ('right-moves-on', 'a right answer moves on by itself (page)'),     # Jon, 29 Dec 2026
               ('why-figure', "a reason with one wrong figure (page)"),            # SR-36
               ('wrong-moves-on', 'a wrong answer moves on by itself (page)'),
               ('order-removed', 'a wrong Line-Up without the order (page)'),     # DD-LINEUP-ORDER
               ('order-reversed', 'a wrong Line-Up order smallest-last (page)'),
               ('aa-header', 'the old phone header, Aa sideways (page)'),        # DECIMAL-DETECTIVE-FIT
               ('lineup-spacing', 'Line-Up\'s old phone spacing (page)'))


def close(browser, page):
    """Close, with no right answer's advance timer left to run: the session is never finished."""
    page.evaluate('MaffsLock.clearTimers()')
    browser.close()


def read_bank(pw, base, chromium):
    """The bank, read from the page, for a slice that does not run the desktop pass (which reads it itself)."""
    browser, page, _ = open_page(pw, base, chromium, DESKTOP, False, None)
    bank = page.evaluate(JS_BANK)
    close(browser, page)
    return bank


def plant_run(rep, chromium, patch):
    """One page plant: only what the plant needs, the desktop Place It pass (PLACEIT_PATCHES), or Line-Up's
    start and the moving on (the others; the moving on alone for NOTE_PATCHES). Returns the bank."""
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            if patch in FIT_PATCHES:
                bank = read_bank(pw, base, chromium)
                mode, sizes = FIT_PATCHES[patch]
                for m in ((mode,) if mode else MODES):
                    for size in sizes:
                        if not rep.fails:
                            fit_pass(rep, pw, base, chromium, m, size, bank, patch=patch)
                return bank
            browser, page, errors = open_page(pw, base, chromium, DESKTOP, False, patch)
            bank = page.evaluate(JS_BANK)
            if patch in PLACEIT_PATCHES:
                desktop_placeit(rep, page, bank['PLACEIT'])
                close(browser, page)
                return bank
            if patch not in NOTE_PATCHES:
                lineup_start(rep, page, bank['LINEUP'])
            advance_pass(rep, page, bank)
            close(browser, page)
            for e in errors:
                rep.fail('page', 'error', e)
            return bank
    finally:
        proc.terminate()
        proc.wait()


def desktop_pass(rep, pw, base, chromium):
    """Read the bank, then mark every item through the desktop page. Returns (bank, actions)."""
    browser, page, errors = open_page(pw, base, chromium, DESKTOP, False, None)
    bank = page.evaluate(JS_BANK)
    actions = lineup_start(rep, page, bank['LINEUP'])
    advance_pass(rep, page, bank)

    for i, q in enumerate(bank['LINEUP'], 1):
        where = 'Line-Up %d' % i
        right = sorted(q['suspects'], key=D)
        orders = [(right, 'right')]
        for a in range(4):
            if D(right[a]) == D(right[a + 1]):
                swapped = right[:a] + [right[a + 1], right[a]] + right[a + 2:]
                orders.append((swapped, 'right'))
        a = next(a for a in range(4) if D(right[a]) != D(right[a + 1]))
        orders.append((right[:a] + [right[a + 1], right[a]] + right[a + 2:], 'wrong'))
        notes = [NOTE.format(*sorted((x, y), key=len)) for k, x in enumerate(q['suspects'])
                 for y in q['suspects'][k + 1:] if x != y and D(x) == D(y)]
        for order, want in orders:
            page.evaluate(JS_LOAD, ['lineup', q])
            page.evaluate(JS_ORDER, order)
            page.click('#checkBtn')
            text = page.evaluate(JS_FEEDBACK)
            actions += 1
            if verdict(text) != want:
                rep.fail(where, 'marking', 'order %s shows %r, expected %s' % (order, text, want))
            lineup_note(rep, where, q, order, want == 'right', page.evaluate(JS_NOTE))
            for n in notes:
                if n not in (text or ''):
                    rep.fail(where, 'feedback', 'order %s: the note %r is not shown' % (order, n))

    for i, q in enumerate(bank['ROUNDUP'], 1):
        where = 'Round Up %d (%s)' % (i, q['value'])
        for opt in q['options']:
            page.evaluate(JS_LOAD, ['roundup', q])
            page.click('.option-btn[data-option="%s"]' % opt)
            page.click('#checkBtn')
            text = page.evaluate(JS_FEEDBACK)
            actions += 1
            want = 'right' if opt == q['answer'] else 'wrong'
            if verdict(text) != want:
                rep.fail(where, 'marking', 'option %s shows %r, expected %s' % (opt, text, want))

    placeable = [q for q in bank['PLACEIT'] if grid_index(q) is not None]
    actions += desktop_placeit(rep, page, placeable)
    keys_placeit(rep, page, placeable[0])
    if page.evaluate('window._mfgCompleted === true'):
        rep.fail('page', 'session', 'the session reached its end screen; it must not (nothing may submit)')
    close(browser, page)
    for e in errors:
        rep.fail('page', 'error', e)
    return bank, actions


def phone_pass(rep, pw, base, chromium, size, bank, verbose):
    """Line-Up's touch drag and Place It on one phone."""
    placeable = [q for q in bank['PLACEIT'] if grid_index(q) is not None]
    browser, page, errors = open_page(pw, base, chromium, size, True, None)
    touch_drag(rep, page, bank['LINEUP'][0], '%dx%d' % size)
    phone_placeit(rep, page, placeable, size, verbose)
    close(browser, page)
    for e in errors:
        rep.fail('page', 'error', e)


def phone_unit(size):
    return 'phone %dx%d' % size


def page_units(rep, chromium, verbose, mine, shard):
    """The desktop pass and the phones, those in this run's slice, in one stub server. Returns (bank or None, actions)."""
    from playwright.sync_api import sync_playwright
    bank, actions = None, 0
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            if 'desktop' in mine:
                with shard.unit('desktop'):
                    bank, actions = desktop_pass(rep, pw, base, chromium)
            for size in PHONES:
                if phone_unit(size) in mine:
                    with shard.unit(phone_unit(size)):
                        if bank is None:
                            bank = read_bank(pw, base, chromium)
                        phone_pass(rep, pw, base, chromium, size, bank, verbose)
            for mode in MODES:
                if fit_unit(mode) in mine:
                    with shard.unit(fit_unit(mode)):
                        if bank is None:
                            bank = read_bank(pw, base, chromium)
                        for size in PHONES + LAPTOPS:
                            fit_pass(rep, pw, base, chromium, mode, size, bank)
            if verbose and 'desktop' in mine:
                print('  %d answers marked in Chromium' % actions)
            return bank, actions
    finally:
        proc.terminate()
        proc.wait()


def bank_plants(bank):
    """The self-test's planted bank faults (copies; the file is never touched). Returns (ok, lines)."""
    lines, ok = [], True
    base = Report()
    check_bank(base, bank)

    def expect(name, fn):
        nonlocal ok
        b = copy.deepcopy(bank)
        fn(b)
        rep = Report()
        check_bank(rep, b)
        new = [f for f in rep.fails if f not in base.fails]
        ok = ok and bool(new)
        lines.append('  self-test %-44s %s' % (name, ('caught: ' + new[0][:100]) if new else '*** MISSED ***'))

    def find(items, field, text):
        return next(q for q in items if q[field] == text)

    def identical(b):                                                           # the audit's F7
        q = next(q for q in b['LINEUP'] if '1.909' in q['suspects'])
        q['suspects'] = ['1.9' if s == '1.909' else s for s in q['suspects']]
        q['sorted'] = ['1.9' if s == '1.909' else s for s in q['sorted']]
    expect('identical cards in a row (1.9, 1.9)', identical)

    def value_equal(b):                                                         # the audit's F6
        find(b['ROUNDUP'], 'value', '9.50')['options'] = ['9', '10', '9.5', '9.50']
    expect('equal-value distractors (9.5, 9.50)', value_equal)

    def wrong_key(b):                                                           # double rounding
        q = find(b['ROUNDUP'], 'value', '3.45')
        q['answer'], q['options'] = '4', ['3', '4', '3.5', '3.45']
    expect('wrong Round Up key (3.45 -> 4)', wrong_key)

    def off_grid(b):                                                            # a target that cannot be placed
        b['PLACEIT'][0]['value'] = 0.33
    expect('Place It target off the half-tick grid (0.33)', off_grid)
    return ok, lines


def page_plant(patch, name, chromium):
    """One page plant, run and judged against the unplanted bank's own faults. Returns (ok, line)."""
    rep = Report()
    try:
        bank = plant_run(rep, chromium, patch)
    except pc.StalePlant as e:                                                  # a plant that did not apply fails the run
        return False, '  self-test %-44s %s' % (name, e)
    base = Report()
    check_bank(base, bank)
    new = [f for f in rep.fails if f not in base.fails]
    return bool(new), '  self-test %-44s %s' % (name, ('caught: ' + new[0][:100]) if new else '*** MISSED ***')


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
    shard = bc.Shard(__file__, args)

    # Work units (SHARD, canon 7.8.1): the desktop pass, each phone, the bank's keys with the bank plants, and each
    # page plant. A full run (no --shard) runs them all, in this order, as the verifier always has.
    units = ['desktop'] + [phone_unit(s) for s in PHONES] + [fit_unit(m) for m in MODES] + ['bank']
    if not args.no_selftest:
        units += ['plant: ' + patch for patch, _ in PAGE_PLANTS]
    mine = shard.pick(units)

    rep = Report()
    bank, actions = None, 0
    if any(u == 'desktop' or u.startswith('phone ') or u.startswith('fit ') for u in mine):
        bank, actions = page_units(rep, args.chromium, args.verbose, mine, shard)
    lines, s_ok = [], True
    if 'bank' in mine:
        with shard.unit('bank'):
            if bank is None:
                from playwright.sync_api import sync_playwright
                proc, base = bc.start_stub_server()
                try:
                    with sync_playwright() as pw:
                        bank = read_bank(pw, base, args.chromium)
                finally:
                    proc.terminate()
                    proc.wait()
            check_bank(rep, bank, args.verbose)
            if not args.no_selftest:
                s_ok, lines = bank_plants(bank)
    for f in rep.fails:
        print('FAIL ' + f)
    ok = not rep.fails
    for patch, name in PAGE_PLANTS:
        if 'plant: ' + patch in mine:
            with shard.unit('plant: ' + patch):
                p_ok, line = page_plant(patch, name, args.chromium)
            s_ok = s_ok and p_ok
            lines.append(line)
    if lines:
        print('\nFault-injection self-test (patched copies; the file is never touched):')
        for ln in lines:
            print(ln)
        ok = ok and s_ok
    print('\n%s: %d FAIL(s); %s; %d units of %d (%s), %d answers read or marked in Chromium'
          % ('PASS' if ok else 'FAILED', len(rep.fails),
             '%d items (Line-Up and Round Up keys recomputed with Decimal)' % sum(len(v) for v in bank.values())
             if bank else 'the bank not read in this part', len(mine), len(units), args.shard or 'full run', actions))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
