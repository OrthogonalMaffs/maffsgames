#!/usr/bin/env python3
# ci-line: Gradient Hunter (every chord gradient exact from its own points; stated tangents are the drawn curve's; one true interpretation; the typed gradient marked, clicking scores nothing; answer once and Next once, played in Chromium) |
"""Gradient Hunter: every gradient a student is shown or told, against the points the game plots; answer once.

The game draws each item's points as a cardinal spline (drawSmoothCurve, tension 0.3) and asks either for the gradient
of the chord between two plotted points (Calculate: the student clicks A then B) or what a stated chord gradient means
(Reading), then four interpretations, one keyed correct. The bank is read from the live page, then for every item:

  Points: A and B (or the chord's ends) are plotted points, so the drawn curve passes through them.
  Keys: a Calculate item's gradient is (yB - yA)/(xB - xA) at the 2 d.p. the game shows; a Reading item's
    gradientShown is its chord's gradient at the places written; any "chord ... gradient X" in the context is X.
  Tangents (gradient-hunter-t2-002): a "tangent at t=K has gradient Y" in the context is the DRAWN curve's slope at
    the plotted point K, to the hundredth (or at Y's own places where the context says "about" Y). A cardinal spline's slope at a knot is (y[i+1] - y[i-1])/(x[i+1] - x[i-1]) (one-sided at an
    end), whatever its tension; "steeper" / "less steep" than the chord must hold for that slope.
  Interpretations: exactly one is keyed correct, and it states the chord's gradient (to the nearest whole, or as
    written); an option that gives an instantaneous or marginal rate at a point is keyed correct exactly when it
    equals the tangent there (SR-16: a true statement is never a wrong option).
  Chromium: every item played through the page (its two points taken, its keyed option marked right). After a wrong
    pick on a Reading and a Calculate item, the revealed correct option clicked and pressed with Enter changes
    nothing (gradient-hunter-t2-001: it re-scored, without limit, onto the leaderboard), and Next double-clicked
    moves on once.
  Typed gradient (gradient-hunter-t2-003; Jon's ruling, 8 Oct 2026, option A), every Calculate item: clicking the two
    points scores nothing; the prompt asks for 2 decimal places exactly when the gradient recurs (a terminating one,
    such as -0.1125, is asked at its own places); an unrounded answer is explained and never marked; a right typed
    gradient scores 1, a wrong one 0, marked once; the working shows rise / run with the answer.
A self-test plants three faults back into a copy of the page (t2-001: no lock on the options; t2-003: a point for
clicking the points; t2-002: gh_alevel_009's "steeper gradient of 150"); each must FAIL naming its entry.

    python scripts/verify-gradient-hunter.py [--no-selftest] [--against FILE]
"""
import argparse
import os
import re
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'gradient-hunter'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
COUNTS = {'core': 20, 'gcse': 15, 'alevel': 10}


def num(s):
    return F(s.replace(',', ''))


def places(s):
    return len(s.split('.')[1]) if '.' in s else 0


def close(stated, exact):
    """stated (a string) is exact at the places it is written."""
    p = places(stated)
    return abs(num(stated) - exact) <= F(1, 2 * 10 ** p)


def knot_slope(pts, x):
    """The drawn curve's slope at the plotted point x (cardinal spline: the neighbours' gradient)."""
    xs = [F(str(p[0])) for p in pts]
    i = xs.index(F(str(x)))
    a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
    return (F(str(b[1])) - F(str(a[1]))) / (F(str(b[0])) - F(str(a[0])))


# R5 (SWEEP-1 gradient-hunter-s1-003): a wrong option that reads the gradient as a y- or x-value is true at the instant the
# graph reaches that value, so it is worded as the gradient's (false) meaning, like gradient-hunter-s1-002's.
Y_READINGS = {
    'gh_core_013': 'the bath is 5 cm deep', 'gh_core_016': 'the factory uses 30 kWh in total',
    'gh_core_017': 'there are 40 followers in total', 'gh_core_020': 'the student has done 1 hour of revision in total',
    'gh_gcse_002': 'the plant is 2.33 cm tall', 'gh_gcse_003': 'there are 5 cm of water in the tank',
    'gh_gcse_004': 'the taxi has driven 1.5 miles', 'gh_gcse_011': 'they have saved 5 pounds in total',
    'gh_gcse_014': '0.75 litres of paint remains', 'gh_gcse_015': 'the ball is 10 metres high',
    'gh_alevel_007': 'the particle has travelled 4 metres in total', 'gh_alevel_008': 'the velocity is 4 m/s'}


def check_s1(fails, bank):
    by = {q['id']: q for lv in COUNTS for q in bank.get(lv, [])}
    for qid, reading in Y_READINGS.items():
        texts = [i['text'] for i in by[qid]['interpretations']]
        want = 'The gradient means ' + reading
        if not any(t.startswith(want) for t in texts):     # SR-34 (14 Oct 2026): the option may go on, in the keys' form
            fails.append('gradient-hunter-s1-003 %s: the y-value reading must start %r (it is true where the graph reaches that value), not %r'
                         % (qid, want, [t for t in texts if reading.lower() in t.lower()]))
    c15 = by['gh_core_015']['points']
    if any(b[1] > a[1] for a, b in zip(c15, c15[1:])):
        fails.append('gradient-hunter-s1-004 gh_core_015: the car\'s value must never rise between plotted years: %r' % c15)
    if 'gradient approximately 116.7' not in by['gh_alevel_009']['context']:
        fails.append('gradient-hunter-s1-005 gh_alevel_009: 700 / 6 = 116.67 is written with no "approximately": %r' % by['gh_alevel_009']['context'])


def check_bank(fails, bank):
    check_s1(fails, bank)
    counts = {lv: len(bank.get(lv, [])) for lv in COUNTS}
    if counts != COUNTS:
        fails.append('bank: %s items by level, expected %s' % (counts, COUNTS))
    for lv in COUNTS:
        for q in bank.get(lv, []):
            qid, pts = q['id'], q['points']
            plotted = {(F(str(x)), F(str(y))) for x, y in pts}
            a, b = (q['pointA'], q['pointB']) if q['type'] == 'calculate' else (q['chordA'], q['chordB'])
            for p in (a, b):
                if (F(str(p['x'])), F(str(p['y']))) not in plotted:
                    fails.append('%s: %s (%s, %s) is not a plotted point, so the drawn curve misses it' % (qid, p['label'], p['x'], p['y']))
            chord = (F(str(b['y'])) - F(str(a['y']))) / (F(str(b['x'])) - F(str(a['x'])))
            shown = q['gradient'] if q['type'] == 'calculate' else q['gradientShown']
            if not close(str(shown), chord) and not (q['type'] == 'calculate' and abs(F(str(shown)) - chord) <= F(1, 200)):
                fails.append('%s: gradient %s, but the chord from (%s, %s) to (%s, %s) is %s' % (qid, shown, a['x'], a['y'], b['x'], b['y'], float(chord)))
            ctx = q['context']
            for m in re.finditer(r'[Cc]hord[^.]*?gradient (?:of )?(-?\d+(?:\.\d+)?)', ctx):
                if not close(m.group(1), chord):
                    fails.append('%s: the context gives the chord gradient %s; it is %s' % (qid, m.group(1), float(chord)))
            for m in re.finditer(r'tangent at [tx]\s*=\s*(-?\d+(?:\.\d+)?)([^.]*?)gradient (?:of )?(-?\d+(?:\.\d+)?)([^.]*)', ctx):
                k, y = m.group(1), m.group(3)
                try:
                    slope = knot_slope(pts, k)
                except ValueError:
                    fails.append('%s: the tangent at %s is not at a plotted point (its slope cannot be read off the drawing)' % (qid, k))
                    continue
                words = m.group(2) + m.group(4)
                # a plain "has gradient Y" claims Y itself (to the hundredth); "about Y" claims it at Y's places
                exact = close(y, slope) if re.search(r'approximately|about|roughly|around', words) else abs(num(y) - slope) < F(1, 200)
                if not exact:
                    fails.append('gradient-hunter-t2-002 %s: the context says the tangent at %s has gradient %s; the drawn '
                                 'curve\'s is %s' % (qid, k, y, float(slope)))
                if 'steeper' in words and not slope > chord:
                    fails.append('gradient-hunter-t2-002 %s: "steeper" than the chord (%s), but the tangent is %s' % (qid, float(chord), float(slope)))
                if 'less steep' in words and not slope < chord:
                    fails.append('gradient-hunter-t2-002 %s: "less steep" than the chord (%s), but the tangent is %s' % (qid, float(chord), float(slope)))
            opts = q['interpretations']
            keyed = [o for o in opts if o['correct']]
            if len(keyed) != 1:
                fails.append('%s: %d interpretations keyed correct (exactly one)' % (qid, len(keyed)))
                continue
            for o in opts:
                if not o['correct'] and (qid, o['text']) in TRUE_OPTIONS:
                    fails.append('gradient-hunter-s1-002 %s: "%s" is true of the drawn graph and keyed wrong (SR-16): %s'
                                 % (qid, o['text'], TRUE_OPTIONS[(qid, o['text'])]))
            if len({o['text'] for o in opts}) != len(opts):
                fails.append('%s: two interpretations have the same text' % qid)
            vals = [num(v) for v in re.findall(r'(?<![\w.])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)', keyed[0]['text'])]
            # its size (a fall reads "loses 10"), as written or rounded (within 0.5%), in the axis units or x1000
            size = abs(chord)
            if not any(abs(v - size * u) <= max(F(1, 2), size * u / 200) for v in vals for u in (1, 1000)):
                fails.append('%s: the keyed interpretation does not give the chord gradient %s: %r' % (qid, float(chord), keyed[0]['text']))
            for o in opts:
                m = re.search(r'(instantaneous|marginal)[^.]*?at (?:[tx]\s*=\s*)?(\d+(?:\.\d+)?)[^.]*? is (-?\d+(?:\.\d+)?)', o['text'])
                if not m:
                    continue
                try:
                    slope = knot_slope(pts, m.group(2))
                except ValueError:
                    continue
                # a plain "is V" claims V itself (to the hundredth); "approximately V" claims V at its own places
                hedged = re.search(r'approximately|about|roughly|around', o['text'])
                true = close(m.group(3), slope) if hedged else abs(num(m.group(3)) - slope) < F(1, 200)
                if true != o['correct']:
                    fails.append('%s: "%s" is %s (the tangent at %s is %s) but keyed %s (SR-16)'
                                 % (qid, o['text'], 'true' if true else 'false', m.group(2), float(slope), o['correct']))


INIT = r"""(() => {
  try { localStorage.clear(); } catch (e) {}
})();"""

PICK = """(want) => { const q = G.questions[G.qIdx];
  if (q.type === 'calculate' && (G.phase === 'clickA' || G.phase === 'clickB')) {
    G.phase = 'interpret'; onBothPointsClicked(q); }
  const box = document.getElementById('gradInput');
  if (box && !document.getElementById('gradWorking').textContent) {
    box.value = chordGradient(q).text; document.getElementById('gradCheck').click(); }
  const b = [...document.querySelectorAll('#optionsGrid .opt-btn')].find(b => q.interpretations.find(o => o.text === b.textContent).correct === want);
  b.click(); return b.textContent; }"""

HUD = "() => [document.getElementById('hudScore').textContent, document.getElementById('hudQ').textContent, (window.__qa || []).length]"


def check_why(fails, q, said, summed):
    """canon SR-36: the sentence under the interpretation says which way the quantity goes and by how much for each step
    across, both from the item's own two points; a Reading item also shows rise / run."""
    a, b = q.get('chordA') or q.get('pointA'), q.get('chordB') or q.get('pointB')
    g = (F(str(b['y'])) - F(str(a['y']))) / (F(str(b['x'])) - F(str(a['x'])))
    w = '%s in Chromium: the reason' % q['id']
    m = re.search(r'(goes up|goes down) by (about )?([\d,.]+) (.+?) for each (.+?)\.$', said or '')
    if not m:
        fails.append('%s is missing or unreadable (%r)' % (w, said))
        return
    if (m.group(1) == 'goes up') != (g > 0):
        fails.append('%s says the quantity %s; the gradient is %s' % (w, m.group(1), float(g)))
    if not close(m.group(3), abs(g)) or (not m.group(2) and num(m.group(3)) != abs(g)):
        fails.append('%s says %s%s; the gradient is %s' % (w, m.group(2) or '', m.group(3), float(g)))
    if bool(summed) != (q['type'] == 'reading'):
        fails.append('%s %s the rise / run line on a %s item' % (w, 'shows' if summed else 'lacks', q['type']))


def start(page, level, items=None):
    page.evaluate("""([lv, ids]) => {
        window.__qa = []; if (!window.__hooked) { window.__hooked = true; const m = window.mfg;
          window.mfg = function (e, p) { if (e === 'question_answered') window.__qa.push(p); return m && m.apply(this, arguments); }; }
        document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
        document.getElementById('menuScreen').classList.add('active');
        G.level = lv; G.sessionLen = ids ? ids.length : QUESTIONS[lv].length;
        startGame();
        if (ids) { G.questions = ids.map(id => QUESTIONS[lv].find(q => q.id === id)); G.qIdx = 0; loadQuestion(); }
      }""", [level, items])


def play(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
            ctx.add_init_script(INIT)
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
            pat = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            ctx.route(lambda u: not u.startswith(base), lambda r: r.abort())
            ctx.route(lambda u: bool(pat.search(u)), lambda r: r.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function("typeof QUESTIONS !== 'undefined' && typeof startGame === 'function'", timeout=8000)
            bank = page.evaluate('() => QUESTIONS')
            # Every item: its keyed option marks right
            for lv in COUNTS:
                start(page, lv)
                for _ in range(len(bank[lv])):
                    qid = page.evaluate('() => G.questions[G.qIdx].id')
                    page.evaluate(PICK, True)
                    fb = page.evaluate("() => (document.querySelector('#readFeedback .feedback, #interpFeedback .feedback') || {}).className || ''")
                    if 'correct' not in fb.split():
                        fails.append('%s in Chromium: its keyed interpretation was not marked right (%s)' % (qid, fb))
                    said, summed = page.evaluate("() => [(document.querySelector('#interactionArea .why') || {}).textContent, "
                                                 "(document.querySelector('#interactionArea .why-sum') || {}).textContent]")
                    check_why(fails, next(q for q in bank[lv] if q['id'] == qid), said, summed)
                    page.evaluate("() => { const b = [...document.querySelectorAll('#interactionArea button')].pop(); b.click(); }")
            # Answer once, Next once (t2-001): a Reading and a Calculate item
            for lv in COUNTS:
                for kind in ('reading', 'calculate'):
                    item = next((q for q in bank[lv] if q['type'] == kind), None)
                    if not item:
                        continue
                    nxt = next(q['id'] for q in bank[lv] if q['id'] != item['id'])
                    start(page, lv, [item['id'], nxt])
                    page.evaluate(PICK, False)
                    before = page.evaluate(HUD)
                    # the revealed correct option, pressed twice (Enter on a button is a click)
                    page.evaluate("() => { const b = document.querySelector('#optionsGrid .correct-choice'); b.click(); b.click(); }")
                    after = page.evaluate(HUD)
                    if after[0] != before[0] or after[2] != before[2]:
                        fails.append('gradient-hunter-t2-001 %s (%s): clicking the revealed correct option after a wrong pick '
                                     'changed the score %s -> %s and question_answered %d -> %d'
                                     % (item['id'], kind, before[0], after[0], before[2], after[2]))
                    nb = page.query_selector('#interactionArea .maffs-next, #interactionArea .next-btn')
                    if nb:
                        page.wait_for_function("() => { const b = document.querySelector('#interactionArea .maffs-next, #interactionArea .next-btn'); return b && !b.disabled; }", timeout=5000)
                        nb.dblclick()
                        page.wait_for_timeout(150)
                        q = page.evaluate('() => G.qIdx')
                        if q != 1:
                            fails.append('%s: a double click on Next moved %d questions (once)' % (item['id'], q))
                    else:
                        fails.append('%s: no Next after a wrong answer' % item['id'])
            check_typed(fails, page, bank)
            check_drawn(fails, page, bank)
            errs = [e for e in errors if 'firebase' not in e.lower() and 'katex' not in e.lower()]
            if errs:
                fails.append('page errors: %s' % '; '.join(errs[:3]))
            browser.close()
            return bank
    finally:
        proc.terminate()
        proc.wait()


POINTS = """() => { const q = G.questions[G.qIdx]; G.phase = 'interpret'; onBothPointsClicked(q); }"""


def key_text(v, exact_dp):
    """The gradient at the places asked: its own when it terminates, else 2, half up on the magnitude."""
    p = 10 ** exact_dp
    r = (abs(v) * p * 2 + 1) // 2
    return ('-' if v < 0 and r else '') + ('%d.%0*d' % (r // p, exact_dp, r % p) if exact_dp else '%d' % r)


def asked(v):
    """(exact?, places) for a gradient: a terminating decimal is asked at its own places, a recurring one at 2."""
    d, two, five = v.denominator, 0, 0
    while d % 2 == 0:
        d //= 2; two += 1
    while d % 5 == 0:
        d //= 5; five += 1
    return (d == 1, max(two, five) if d == 1 else 2)


DRAWN = """() => { const q = G.questions[G.qIdx], svg = document.querySelector('#graphMount svg'), p = svg && svg.querySelector('path.maffs-plot-curve[data-curve="curve"]');
  if (!p) return null;
  const b = p.dataset.box.split(' ').map(Number), x0 = +p.dataset.x0, x1 = +p.dataset.x1, y0 = +p.dataset.y0, y1 = +p.dataset.y1;
  const v = (p.getAttribute('d').match(/[ML][-0-9.]+ [-0-9.]+/g) || []).map(t => t.slice(1).split(' ').map(Number))
    .map(([px, py]) => [x0 + (px - b[0]) / b[2] * (x1 - x0), y1 - (py - b[1]) / b[3] * (y1 - y0)]);
  const pt = (id) => { const c = svg.querySelector('[data-point="' + id + '"]'); return c && [x0 + (+c.getAttribute('cx') - b[0]) / b[2] * (x1 - x0), y1 - (+c.getAttribute('cy') - b[1]) / b[3] * (y1 - y0)]; };
  return { v, a: pt('A'), b: pt('B'), win: [x0, x1, y0, y1], canvases: document.querySelectorAll('canvas').length }; }"""


def check_drawn(fails, page, bank):
    """The picture is the bank's: the drawn curve passes through every plotted point of every item (read back from its
    path), the two named points sit where the item says, and real presses land: right on A then B takes both, a press
    far from the point asked for takes nothing (PLOT-MIGRATE, 30 Dec 2026)."""
    for lv in COUNTS:
        for q in bank[lv]:
            start(page, lv, [q['id']])
            d = page.evaluate(DRAWN)
            if not d:
                fails.append('gradient-hunter-pl-001 %s: no curve drawn by the plotter' % q['id'])
                continue
            if d['canvases']:
                fails.append('%s: still a canvas on the page' % q['id'])
            x0, x1, y0, y1 = d['win']
            tol = 0.012 * max(x1 - x0, y1 - y0)
            for px, py in q['points']:
                near = min(((x - px) ** 2 + (y - py) ** 2) ** 0.5 for x, y in d['v'])
                if near > tol:
                    fails.append('gradient-hunter-pl-001 %s: the drawn curve misses its point (%s, %s) by %.3g' % (q['id'], px, py, near))
                    break
            a, b = (q['pointA'], q['pointB']) if q['type'] == 'calculate' else (q['chordA'], q['chordB'])
            for tag, want, got in (('A', a, d['a']), ('B', b, d['b'])):
                if not got or abs(got[0] - want['x']) > 1e-2 * (x1 - x0) or abs(got[1] - want['y']) > 1e-2 * (y1 - y0):
                    fails.append('gradient-hunter-pl-001 %s: point %s is drawn at %s, not at (%s, %s)' % (q['id'], tag, got, want['x'], want['y']))
            if q['type'] != 'calculate':
                continue
            at = lambda k: page.evaluate("(k) => { _plot.el.scrollIntoView({block: 'center'}); const c = _plot.toClient(G.questions[G.qIdx]['point' + k].x, G.questions[G.qIdx]['point' + k].y); return [c.x, c.y]; }", k)
            far = at('A')
            page.mouse.click(far[0] + 45, far[1] + 45)
            ph = page.evaluate('() => G.phase')
            if ph != 'clickA':
                fails.append('gradient-hunter-pl-002 %s: a press 60 px from point A took it (phase %s)' % (q['id'], ph))
            ax, ay = at('A')
            page.mouse.click(ax, ay)
            ph = page.evaluate('() => G.phase')
            if ph != 'clickB':
                fails.append('gradient-hunter-pl-002 %s: a press right on point A did not take it (phase %s)' % (q['id'], ph))
                continue
            bx, by = at('B')
            page.mouse.click(bx, by)
            ph = page.evaluate('() => G.phase')
            if ph != 'interpret':
                fails.append('gradient-hunter-pl-002 %s: a press right on point B did not take it (phase %s)' % (q['id'], ph))


def check_typed(fails, page, bank):
    """gradient-hunter-t2-003 (Jon, 8 Oct 2026, option A): clicking the points scores nothing; the typed gradient
    scores, marked against the chord through the clicked points; an unrounded answer is never marked; the working shows."""
    tag = 'gradient-hunter-t2-003'
    for lv in COUNTS:
        calc = [q for q in bank[lv] if q['type'] == 'calculate']
        for n, q in enumerate(calc):
            other = next(x['id'] for x in bank[lv] if x['id'] != q['id'])
            a, b = q['pointA'], q['pointB']
            v = (F(str(b['y'])) - F(str(a['y']))) / (F(str(b['x'])) - F(str(a['x'])))
            exact, dp = asked(v)
            key = key_text(v, dp)
            start(page, lv, [q['id'], other])
            page.evaluate(POINTS)
            s0 = page.evaluate('() => G.score')
            if not page.evaluate("() => !!document.getElementById('gradInput')"):
                fails.append('%s %s: no gradient to type: the game works it out and shows it once the points are clicked '
                             '(scored %d for the clicks)' % (tag, q['id'], s0))
                continue
            if s0 != 0:
                fails.append('%s %s: clicking the two points scored %d (the gradient is the student\'s to type)' % (tag, q['id'], s0))
            prompt = page.evaluate("() => document.querySelector('#calcFeedback .instruction').textContent")
            if ('2 decimal places' in prompt) == exact:
                fails.append('%s %s: the gradient is %s; the prompt %s "2 decimal places": %r'
                             % (tag, q['id'], v, 'says' if exact else 'does not say', prompt))
            # SWEEP-1 (13 Oct 2026, gradient-hunter-s1-001; SR-1): an exact key at 2 or more places is marked exactly,
            # so the prompt says so (a student rounding -0.1125 to -0.11, as the recurring items ask, was marked wrong).
            if ('Give the exact value' in prompt) != (exact and dp >= 2):
                fails.append('gradient-hunter-s1-001 %s: the gradient is %s (%s); the prompt %s "Give the exact value": %r'
                             % (q['id'], v, 'exact at %d places' % dp if exact else 'recurring', 'says' if not (exact and dp >= 2) else 'does not say', prompt))
            if not exact:               # an unrounded answer is never marked, and the box stays open
                page.evaluate("(t) => { document.getElementById('gradInput').value = t; document.getElementById('gradCheck').click(); }",
                              '%.6f' % float(v))
                st = page.evaluate("() => [G.score, document.getElementById('gradMsg').textContent, document.getElementById('gradWorking').textContent]")
                if st[0] != 0 or not st[1] or st[2]:
                    fails.append('%s %s: an unrounded %.6f was %s' % (tag, q['id'], float(v), 'marked' if st[2] else 'not explained'))
            right = n % 2 == 0          # half the items typed right, half wrong (key + 1)
            typed = key if right else key_text(v + 1, dp)
            page.evaluate("(t) => { document.getElementById('gradInput').value = t; document.getElementById('gradCheck').click(); "
                          "document.getElementById('gradCheck').click(); }", typed)
            st = page.evaluate("() => [G.score, document.getElementById('gradWorking').textContent]")
            if st[0] != (1 if right else 0):
                fails.append('%s %s: typed %s (the gradient is %s): scored %d, expected %d'
                             % (tag, q['id'], typed, key, st[0], 1 if right else 0))
            if '\u00f7' not in st[1] or key not in st[1]:
                fails.append('%s %s: the working after the answer does not show rise \u00f7 run = %s: %r' % (tag, q['id'], key, st[1]))


# SWEEP-1 (13 Oct 2026): wrong options that were true of the graph as drawn (SR-16), now worded as the error they name.
TRUE_OPTIONS = {
    ('gh_core_019', 'The rod reaches 30 deg C'): 'the rod starts at 20 deg C and climbs past 700',
    ('gh_gcse_007', 'The pool contains 1000 litres'): 'point B, which the student clicks, is (4, 1000)',
}

PLANTS = [
    ('gh_', 'SR-36: a reason with the direction the wrong way round', "rise > 0 ? 'goes up' : 'goes down'",
     "rise > 0 ? 'goes down' : 'goes up'"),
    ('gradient-hunter-s1-001', 's1-001: an exact -0.1125 with no "exact value"',
     "${k.exact ? (k.dp >= 2 ? '. Give the exact value.' : '.') : '. Give your answer to 2 decimal places.'}",
     "${k.exact ? '.' : '. Give your answer to 2 decimal places.'}"),
    ('gradient-hunter-s1-002', "s1-002: core_019's true 'The rod reaches 30 deg C'",
     "{text:'The gradient means the rod\\'s temperature is 30 deg C',correct:false}",
     "{text:'The rod reaches 30 deg C',correct:false}"),
    ('gradient-hunter-s1-003', "s1-003: the ball 'is 10 metres high' (true at t=0.5)",
     "{text:'The gradient means the ball is 10 metres high',correct:false}", "{text:'The ball is 10 metres high',correct:false}"),
    ('gradient-hunter-s1-004', "s1-004: core_015 rises between years 3 and 4", "[3,10500],[4,10000],[5,9000]", "[3,10000],[4,10500],[5,9000]"),
    ('gradient-hunter-s1-005', "s1-005: alevel_009's 116.7 without 'approximately'", "has gradient approximately 116.7. The tangent", "has gradient 116.7. The tangent"),
    ('gradient-hunter-s1-006', "s1-006: the start screen says click to find the gradient",
     "Click two points on a real-world graph and work out the gradient of the chord. Then interpret",
     "Click two points on a real-world graph to find the gradient of the chord. Then interpret"),
    ('gradient-hunter-t2-001', 't2-001: no lock on the options', '      if (!MaffsLock.lock(grid)) return;\n', ''),
    ('gradient-hunter-t2-003', 't2-003: a point for clicking the points',
     '  G.maxScore += 2;   // one for the gradient the student types, one for the interpretation\n',
     '  G.maxScore += 2; G.score += 1;\n'),
    ('gradient-hunter-pl-001', 'pl-001: the curve drawn 10 per cent high',
     "_plot.through('curve', q.points,", "_plot.through('curve', q.points.map(p => [p[0], p[1] * 1.1]),"),
    ('gradient-hunter-pl-002', 'pl-002: any press takes the point', 'if (dist <= 20) {', 'if (dist <= 2000) {'),
    ('gradient-hunter-t2-002', 't2-002: "a steeper gradient of 150"',
     'The tangent at t=3 has a gradient of 110, a little less steep than the chord.',
     'The tangent at t=3 has a steeper gradient of 150.'),
]


def run(html):
    fails = []
    if html.count('work out the gradient of the chord') < 2:
        fails.append('gradient-hunter-s1-006 start screen and instruction: the student works the gradient out and types it, so "to find the gradient" (R3) is wrong')
    bank = play(fails, html)
    if bank:
        check_bank(fails, bank)
    return fails, bank


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    args = ap.parse_args()
    html = open(args.against or GAME, encoding='utf-8').read()
    fails, bank = run(html)
    print('%s: %d items: chord gradients from their points, stated tangents from the drawn curve, one true '
          'interpretation; every item played in Chromium; answer once and Next once'
          % (SLUG, sum(len(bank.get(lv, [])) for lv in COUNTS) if bank else 0))
    ok = True
    if not args.no_selftest and not args.against:
        for tag, what, old, new in PLANTS:
            if html.count(old) != 1:
                print('  self-test %-40s *** CANNOT PLANT ***' % what)
                ok = False
                continue
            hit = [f for f in run(html.replace(old, new))[0] if f.startswith(tag)]
            ok = ok and bool(hit)
            print('  self-test %-40s %s' % (what, ('caught: ' + hit[0][:110]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
