#!/usr/bin/env python3
# ci-line: MaffsRekenrek (the shared on-screen rekenrek: every tap from every state gives the rule, set/get round-trip 0 to 20, tap areas at least 44 px at 1920x1080, 1366x768 and 375x667, bead colours and shading on the wood frame, cover/flash/lock/pairs/onChange; planted faults caught) | --selftest && --check
# ci-deps: schools/assets/rekenrek.js schools/assets/rekenrek.css scripts/fixtures/rekenrek.html schools/assets/site.css
"""MN-CORE PR 4 (17 Dec 2026): drives the real MaffsRekenrek component on scripts/fixtures/rekenrek.html (not a public
page) in the site's pinned Playwright browser.

    python scripts/verify-rekenrek.py --check       # the component, at three screen sizes
    python scripts/verify-rekenrek.py --selftest    # planted faults are caught

THE RULE (fixed here independently of the component): each row has a value v from 0 to 10; tapping bead i makes v = i if
i > v, else i - 1. Checked for every tap from every state, in each row, with the other row's value untouched (taps by mouse
at 1920x1080 and 1366x768, by touch at 375x667), plus a drag that ends on another bead, a pen tap, a tap on a covered bead,
a tap while locked or flashing, and a one-row rekenrek. Also: set/get round-trip for every pair 0..10 and for pairs(n) 0..20;
every bead's tap area is at least 44 px tall and as wide as the bead pitch, with no overlap between rows; beads 1-5 are red
and 6-10 white, each in a four-stop gradient (the white's middle stop a visible step from its lightest, the shadow a visible
step from the wood frame; contrast against the frame is reported, not failed); beads move in under 300 ms, and not at all under reduced motion;
onChange fires for a person's taps and not for set(); cover/uncover, flash, lock/unlock and interactive:false.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
import bank_common as bc
import plant_common as pc

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'schools/assets/rekenrek.js'
PATH = '/scripts/fixtures/rekenrek.html'
REPORTED = []
SIZES = [(1920, 1080, False), (1366, 768, False), (375, 667, True)]   # width, height, touch

PLANTS = [
    ('a tap that moves one bead', "nv = i > v ? i : i - 1;", "nv = i > v ? v + 1 : v - 1;"),
    ('a tap area too short for a finger', "var h = s > 0 ? Math.min(Math.max(BAND, MIN_HIT / s), BAND + GAP) : BAND;", "var h = 90;"),
    ('values not kept to 0..10', "return v > 0 ? (v < BEADS ? v : BEADS) : 0;", "return v > 0 ? (v < 9 ? v : 9) : 0;"),
    ('a tap on a bead already left of v not stepping back', "nv = i > v ? i : i - 1;", "nv = i > v ? i : i;"),
    ('beads sliding for longer than 300 ms', None, None),   # CSS: handled in plants_css
    ('the bead gradients left out (the fill points at nothing)', "root_.appendChild(defs);", ""),
    ('a nudge that moves a bead', "var ring = svg('rect', { x: 8,", "vals[row] = Math.min(BEADS, vals[row] + 1); var ring = svg('rect', { x: 8,"),
    ('a nudge hand that takes taps', "root_.appendChild(ring); root_.appendChild(hand);", "root_.appendChild(ring); root_.appendChild(hand); [].forEach.call(hand.querySelectorAll('*'), function (c) { c.style.pointerEvents = 'all'; });"),
    ('a nudge that outlives set()', "set: function (top, bottom) { stopNudge(); vals[0]", "set: function (top, bottom) { vals[0]"),
    ('a nudge that outlives a press', "root_.addEventListener('pointerdown', stopNudge, true);", ""),
    ('a nudge hand that follows the beads', "'translate(' + (X1 - 36) + ',' + (cy(row) + 36) + ')'", "'translate(' + (xOf(vals[row] + 1, vals[row]) - 36) + ',' + (cy(row) + 36) + ')'"),
    ('a white bead with no midtone (its second stop as light as the top)', "[.3, '#f6f1e8']", "[.3, '#ffffff']"),
    ('a bead rim as light as its top', "[1, '#9a8c76']", "[1, '#fbf8f2']"),
    ('the end bands back on a bead', "g.appendChild(svg('ellipse', { cx: -RX * .38,", "g.appendChild(svg('rect', { x: -RX + 1, y: -5, width: 11, height: 10 }, 'mrk-band')); g.appendChild(svg('ellipse', { cx: -RX * .38,"),
    ('two rekenreks sharing gradient ids', "var id = 'mrk' + (++uid), defs", "var id = 'mrk1', defs"),
]
CSS_PLANT = ('beads sliding for longer than 300 ms', '.mrk-bead { transition: transform .22s ease-out; }', '.mrk-bead { transition: transform .6s ease-out; }')
CSS_PLANTS = {CSS_PLANT[0]: CSS_PLANT[1:],
              'a shadow the colour of the frame (it would not show)': ('.mrk-shadow { fill: #5a3a1c; opacity: .28;', '.mrk-shadow { fill: #e3b77c; opacity: .28;'),
              'a shadow too faint to show': ('.mrk-shadow { fill: #5a3a1c; opacity: .28;', '.mrk-shadow { fill: #5a3a1c; opacity: .02;')}


def lum(rgb):
    def f(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def rgb_of(s):
    import re
    m = re.match(r'rgba?\((\d+),\s*(\d+),\s*(\d+)', s or '')
    return tuple(int(x) for x in m.groups()) if m else None


def rule(v, i):
    return i if i > v else i - 1


def centre(page, which, row, i):
    return page.evaluate("""([w, r, i]) => { const el = document.querySelector((w === 1 ? '#one' : '#host') + ' .mrk-hit[data-row="' + r + '"][data-bead="' + i + '"]');
      el.scrollIntoView({block: 'center'}); const b = el.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; }""", [which, row, i])


def tap(page, touch, x, y):
    if touch:
        page.touchscreen.tap(x, y)
    else:
        page.mouse.click(x, y)


# slow: every timer of 5 ms or less (a flash's end, a hand-over) fires 300 ms late, as it can on a slow runner (REKENREK-FLAKE, 23 Dec 2026)
SLOW_TIMERS = "(function(){var s=window.setTimeout;window.setTimeout=function(f,d){var a=[].slice.call(arguments,2);return s.apply(window,[f,(d||0)<=5?(d||0)+300:d].concat(a));};})();"

def check(base, source=None, css=None, quick=False, slow=False):
    """Findings (a list of strings). quick: stop at the first finding, for the planted runs. slow: late short timers."""
    errs = []
    def bad(msg):
        errs.append(msg)
        return quick
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for (w, h, touch) in SIZES:
            tag = '%dx%d' % (w, h)
            ctx = browser.new_context(viewport={'width': w, 'height': h}, has_touch=touch, is_mobile=touch, reduced_motion='reduce')
            page = ctx.new_page()
            if slow: page.add_init_script(SLOW_TIMERS)
            served = {'js': 0, 'css': 0}
            def serve_js(route):
                served['js'] += 1
                route.fulfill(body=source, content_type='application/javascript')
            def serve_css(route):
                served['css'] += 1
                route.fulfill(body=css, content_type='text/css')
            if source is not None:
                page.route('**/schools/assets/rekenrek.js', serve_js)
            if css is not None:
                page.route('**/schools/assets/rekenrek.css', serve_css)
            page.goto(base + PATH + '?cb=rk')
            page.wait_for_function('window.rk && window.rk1')
            # A planted run that was never served its plant would pass as the real file does and read "MISSED" with nothing to say
            # why (verify-rekenrek.py on #1205's head, 21 Dec 2026). That is an error about the run, never a miss of the check.
            if (source is not None and not served['js']) or (css is not None and not served['css']):
                raise RuntimeError('%s: the planted file was never served to the page (js %d, css %d): the run says nothing about the check'
                                   % (tag, served['js'], served['css']))
            # tap areas, every bead
            geo = page.evaluate("""() => { const out = []; const svg = document.querySelector('#host .mrk'); const s = svg.getScreenCTM().a;
              document.querySelectorAll('#host .mrk-hit').forEach(e => { const b = e.getBoundingClientRect();
                out.push({r: +e.dataset.row, i: +e.dataset.bead, w: b.width, h: b.height, y: b.y, y2: b.y + b.height}); });
              return {s, hits: out}; }""")
            pitch = 76 * geo['s']
            for hh in geo['hits']:
                if hh['h'] < 43.5 or hh['w'] < pitch - 0.6:
                    if bad('%s: bead %d of row %d has a tap area %.1f x %.1f px (needs at least 44 tall and %.1f wide)' % (tag, hh['i'], hh['r'], hh['w'], hh['h'], pitch)): return errs
                    break
            top = [x for x in geo['hits'] if x['r'] == 0]; bot = [x for x in geo['hits'] if x['r'] == 1]
            if max(x['y2'] for x in top) > min(x['y'] for x in bot) + 0.6:
                if bad('%s: the rows\' tap areas overlap' % tag): return errs
            # every tap from every state, both rows, the other row untouched
            for row in (0, 1):
                for v in range(11):
                    for i in range(1, 11):
                        other = 3
                        page.evaluate('([r, v, o]) => rk.set(r === 0 ? v : o, r === 1 ? v : o)', [row, v, other])
                        x, y = centre(page, 2, row, i)
                        tap(page, touch, x, y)
                        got = page.evaluate('() => rk.get()')
                        want = rule(v, i)
                        mine, theirs = (got['top'], got['bottom']) if row == 0 else (got['bottom'], got['top'])
                        if mine != want or theirs != other or got['total'] != want + other:
                            if bad('%s: row %d from %d, tap bead %d: got %r, the rule says %d (other row %d)' % (tag, row, v, i, got, want, other)): return errs
                            break
            # one row
            if w == 1920:
                for v in range(11):
                    for i in range(1, 11):
                        page.evaluate('(v) => rk1.set(v, 7)', v)
                        x, y = centre(page, 1, 0, i)
                        page.mouse.click(x, y)
                        got = page.evaluate('() => rk1.get()')
                        if got['top'] != rule(v, i) or got['bottom'] != 0 or got['total'] != rule(v, i):
                            if bad('%s: one row from %d, tap bead %d: got %r, the rule says %d' % (tag, v, i, got, rule(v, i))): return errs
                            break
            # colours (BEAD-LOOK, 21 Dec 2026): beads 1-5 red, 6-10 white, each filled with its own four-stop gradient; the white
            # bead's middle stop a visible step from its lightest; the shadow a visible step from the frame. Contrast against the
            # wood is reported (rim and shadow carry the bead, Jon's choice of option B), never failed.
            col = page.evaluate("""() => { const f = getComputedStyle(document.querySelector('#host .mrk-frame')).fill;
              const sh = getComputedStyle(document.querySelector('#host .mrk-shadow'));
              const c = i => { const b = document.querySelectorAll('#host .mrk-red, #host .mrk-white')[i], u = (b.getAttribute('fill') || '').match(/^url\\(#(.+)\\)$/);
                const g = u && document.getElementById(u[1]); const st = g ? [...g.querySelectorAll('stop')] : [];
                return st.length === 4 && g.tagName === 'radialGradient' ? st.map(e => getComputedStyle(e).stopColor) : 'unresolved: ' + b.getAttribute('fill'); };
              return {frame: f, shadow: sh.fill, shadowOp: +sh.opacity, beads: Array.from({length: 10}, (_, i) => c(i))}; }""")
            fr = rgb_of(col['frame'])
            for i, cc in enumerate(col['beads']):
                if isinstance(cc, str):
                    bad('%s: bead %d fill does not resolve to a gradient with four stops (%s)' % (tag, i + 1, cc))
                    break
                st = [rgb_of(x) for x in cc]
                if i < 5 and not (st[1][0] >= 200 and st[1][1] < 130 and st[1][2] < 130) or i >= 5 and min(st[0]) < 250:
                    bad('%s: bead %d stops %s are not red (beads 1-5) or white (6-10)' % (tag, i + 1, cc))
                    break
                if i >= 5 and contrast(st[0], st[1]) < 1.08:
                    bad('%s: white bead %d: its middle stop %s is not a visible step from its lightest %s (%.2f:1, at least 1.08:1), so the bead is flat and its shine is lost' % (tag, i + 1, cc[1], cc[0], contrast(st[0], st[1])))
                    break
                if contrast(st[-1], st[0]) < 1.5:
                    bad('%s: bead %d: its rim %s is not darker than its lightest stop %s' % (tag, i + 1, cc[-1], cc[0]))
                    break
            sh, op = rgb_of(col['shadow']), col['shadowOp']
            seen = tuple(round(x * op + y * (1 - op)) for x, y in zip(sh, fr)) if sh and fr else None
            if seen is None or contrast(seen, fr) < 1.2:
                bad('%s: the shadow %s at %.2f on the frame %s shows as %s (%s:1, at least 1.2:1): it would not show' % (tag, col['shadow'], op, col['frame'], seen, '%.2f' % contrast(seen, fr) if seen else '?'))
            if not quick and tag.startswith('1366') and not REPORTED:
                REPORTED.append(1)
                red, white = col['beads'][0], col['beads'][9]
                print('INFO: against the frame %s: red bead middle %.2f:1, rim %.2f:1; white bead middle %.2f:1, rim %.2f:1 (reported, not failed: the rim and shadow carry them)'
                      % (col['frame'], contrast(rgb_of(red[1]), fr), contrast(rgb_of(red[-1]), fr), contrast(rgb_of(white[1]), fr), contrast(rgb_of(white[-1]), fr)))
            # the bead's parts, in order, the shapes taking no pointer events; ids unique across rekenreks
            parts = page.evaluate("""() => { const g = document.querySelector('#host .mrk-bead'); const ids = [...document.querySelectorAll('[id^="mrk"]')].map(e => e.id);
              return {cls: [...g.children].map(e => e.getAttribute('class')), pe: [...g.querySelectorAll('.mrk-shadow,.mrk-shine')].map(e => getComputedStyle(e).pointerEvents),
                      dup: ids.length !== new Set(ids).size, filters: document.querySelectorAll('#host filter, #host [filter]').length}; }""")
            if len(parts['cls']) != 4 or parts['cls'][0] != 'mrk-shadow' or parts['cls'][1] not in ('mrk-red', 'mrk-white') or parts['cls'][-1] != 'mrk-hit' or not parts['cls'][2].startswith('mrk-shine'):
                bad('%s: a bead is not shadow, body, highlight, hit rect (no bands): %r' % (tag, parts['cls']))
            if any(p != 'none' for p in parts['pe']): bad('%s: a shadow or highlight takes pointer events: %r' % (tag, parts['pe']))
            if parts['dup']: bad('%s: two rekenreks share an id (gradients clash)' % tag)
            if parts['filters']: bad('%s: an SVG filter on a bead' % tag)
            # the nudge (BEAD-NUDGE): bobbing right-hand beads and a hand that point at the row, change nothing, take no tap, end on every trigger
            nj = page.evaluate("""async () => {
              const q = s => [...document.querySelectorAll('#host ' + s)], out = {};
              const tr = e => e.getAttribute('transform');
              rk.set(3, 2); changes.length = 0; const before = JSON.stringify(rk.get());
              rk.nudge(0);
              out.bobRow0 = q('.mrk-bead').filter(g => g.classList.contains('mrk-bob')).map(g => +g.querySelector('.mrk-hit').dataset.bead + (+g.querySelector('.mrk-hit').dataset.row) * 100);
              out.same = JSON.stringify(rk.get()) === before; out.noChange = changes.length === 0;
              const hand = q('.mrk-hand')[0]; out.hand = !!hand;
              out.handHidden = hand && hand.getAttribute('aria-hidden') === 'true';
              out.handPe = hand ? [hand, ...hand.querySelectorAll('*')].map(e => getComputedStyle(e).pointerEvents) : [];
              out.ringPe = q('.mrk-ring').map(e => getComputedStyle(e).pointerEvents);
              out.ringShown = q('.mrk-ring').map(e => getComputedStyle(e).display);
              out.animsReduced = document.getAnimations().length;
              const hb = hand.getBoundingClientRect(); const u = document.elementFromPoint(hb.x + hb.width / 2, hb.y + hb.height / 2);
              out.handOnTop = !!(u && u.closest && u.closest('.mrk-hand'));
              out.handAt = tr(hand); rk.set(7, 0); rk.nudge(0); out.handAtOther = tr(q('.mrk-hand')[0]); rk.stopNudge();
              out.afterStop = q('.mrk-hand').length + q('.mrk-bob').length + q('.mrk-ring').length;
              // ends on set, lock, cover, flash
              const enders = {};
              rk.set(1, 0); rk.nudge(0); rk.set(1, 0); enders.set = q('.mrk-hand').length + q('.mrk-bob').length;
              rk.nudge(0); rk.lock(); enders.lock = q('.mrk-hand').length + q('.mrk-bob').length; rk.unlock();
              rk.nudge(0); rk.cover(0, 6, 10); enders.cover = q('.mrk-hand').length + q('.mrk-bob').length; rk.uncover();
              rk.nudge(1); const fp = rk.flash(2, 2, 1); enders.flash = q('.mrk-hand').length + q('.mrk-bob').length;
              await fp; rk.set(0, 0);   // the flash's own timer has ended before the next step (no timed call runs between steps)
              out.enders = enders; out.rk1 = (rk1.nudge(0), q('.mrk-hand').length); rk1.stopNudge();
              rk.set(3, 0); rk.nudge(1); out.bobRow1 = q('.mrk-bob').map(g => +g.querySelector('.mrk-hit').dataset.row); rk.stopNudge();
              return out; }""")
            if nj['bobRow0'] != list(range(4, 11)): bad('%s: nudge(0) at v=3 bobs %r, not the right-hand beads 4..10 of the top row' % (tag, nj['bobRow0']))
            if not nj['same'] or not nj['noChange']: bad('%s: a nudge changed the beads or fired onChange' % tag)
            if not nj['hand'] or not nj['handHidden']: bad('%s: the nudge hand is missing or not aria-hidden' % tag)
            if any(p != 'none' for p in nj['handPe'] + nj['ringPe']) or nj['handOnTop']: bad('%s: the nudge hand or ring takes pointer events (%r)' % (tag, nj['handPe']))
            if nj['ringShown'] != ['block']: bad('%s: under reduced motion the ring is not shown (%r)' % (tag, nj['ringShown']))
            if nj['animsReduced'] != 0: bad('%s: under reduced motion the nudge still animates (%d animations)' % (tag, nj['animsReduced']))
            if nj['handAt'] != nj['handAtOther']: bad('%s: the hand moves with the beads (it must point at the row, not a bead)' % tag)
            if nj['afterStop'] != 0: bad('%s: stopNudge left the hand, ring or bobbing' % tag)
            for k, v in nj['enders'].items():
                if v != 0: bad('%s: the nudge did not end on %s()' % (tag, k))
            if nj['bobRow1'] != [1] * 10 and nj['bobRow1'] != [1] * 7: bad('%s: nudge(1) bobbed the wrong row (%r)' % (tag, nj['bobRow1']))
            page.emulate_media(reduced_motion='no-preference')
            mv = page.evaluate("""() => { rk.set(3, 0); rk.nudge(0);
              const names = [...document.querySelectorAll('#host .mrk-bead')].map(g => getComputedStyle(g).animationName);
              const ring = getComputedStyle(document.querySelector('#host .mrk-ring')).display;
              const n = document.getAnimations().length; rk.stopNudge(); return {names, ring, n}; }""")
            page.emulate_media(reduced_motion='reduce')
            page.wait_for_function("matchMedia('(prefers-reduced-motion: reduce)').matches")   # the emulation is applied before the next step reads layout
            if mv['names'][:3] != ['none'] * 3 or any(n != 'mrk-bob' for n in mv['names'][3:10]) or mv['names'][10:] != ['none'] * 10: bad('%s: with motion allowed the right-hand beads of the top row should bob and no others: %r' % (tag, mv['names']))
            if mv['ring'] != 'none' or mv['n'] < 8: bad('%s: with motion allowed the ring should be hidden and the beads and hand animate (%r)' % (tag, mv))
            # a tap still counts with a nudge showing, and ends it
            page.evaluate('() => { rk.set(3, 0); rk.nudge(0); }')
            x, y = centre(page, 2, 0, 10)
            # two frames after the scroll, so the browser's input side has the new scroll offset before the click goes in (a click straight
            # after scrollIntoView landed where the page had been, intermittently, in CI)
            page.evaluate('() => new Promise(f => requestAnimationFrame(() => requestAnimationFrame(f)))')
            x, y = centre(page, 2, 0, 10)
            under = page.evaluate('([x, y]) => { const e = document.elementFromPoint(x, y); return e ? (e.getAttribute("class") || e.tagName) + " row " + e.dataset.row + " bead " + e.dataset.bead : null; }', [x, y])
            tap(page, touch, x, y)
            tp = page.evaluate('() => [rk.get().top, document.querySelectorAll("#host .mrk-hand, #host .mrk-bob").length]')
            if tp != [10, 0]: bad('%s: a tap with a nudge showing gave %r (want [10, 0]); the point (%d, %d) was over %s' % (tag, tp, x, y, under))
            if quick:
                ctx.close(); continue
            # set/get round trip
            bad_rt = page.evaluate("""() => { const e = []; for (let t = 0; t <= 10; t++) for (let b = 0; b <= 10; b++) { rk.set(t, b); const g = rk.get(); if (g.top !== t || g.bottom !== b || g.total !== t + b) e.push([t, b, g]); }
              for (let n = 0; n <= 20; n++) { rk.pairs(n); const g = rk.get(); if (g.total !== n || g.top !== Math.ceil(n / 2) || g.bottom !== Math.floor(n / 2)) e.push(['pairs', n, g]); }
              rk.set(14, -3); const c = rk.get(); if (c.top !== 10 || c.bottom !== 0) e.push(['clamp', c]); return e; }""")
            if bad_rt: bad('%s: set/get round trip: %r' % (tag, bad_rt[:2]))
            # positions: v beads on the left, the rest on the right, in order
            pos = page.evaluate("""() => { const out = []; for (let v = 0; v <= 10; v++) { rk.set(v, 10 - v); const xs = []; document.querySelectorAll('#host .mrk-hit[data-row="0"]').forEach(e => xs.push(e.getBoundingClientRect().x)); out.push(xs); } return out; }""")
            for v, xs in enumerate(pos):
                if any(xs[k] >= xs[k + 1] for k in range(9)): bad('%s: top row beads out of order at v=%d' % (tag, v))
                if 0 < v < 10 and not (xs[v] - xs[v - 1] > 1.5 * pitch):
                    bad('%s: no gap between the pushed and the waiting beads at v=%d' % (tag, v))
            # onChange: taps, not set()
            page.evaluate("() => { changes.length = 0; rk.set(2, 2); }")
            if page.evaluate('() => changes.length') != 0: bad('%s: set() fired onChange' % tag)
            x, y = centre(page, 2, 0, 6); tap(page, touch, x, y)
            ch = page.evaluate('() => changes')
            if len(ch) != 1 or ch[0] != {'top': 6, 'bottom': 2, 'total': 8}: bad('%s: onChange after one tap: %r' % (tag, ch))
            # lock / unlock, flash, cover
            page.evaluate("() => { rk.set(0, 0); rk.lock(); }")
            x, y = centre(page, 2, 0, 4); tap(page, touch, x, y)
            if page.evaluate('() => rk.get().total') != 0: bad('%s: a tap moved a bead while locked' % tag)
            page.evaluate("() => rk.unlock()")
            tap(page, touch, x, y)
            if page.evaluate('() => rk.get().top') != 4: bad('%s: unlock did not take taps again' % tag)
            fl = page.evaluate("""async () => { rk.set(0, 0); const p = rk.flash(3, 4, 150); const during = rk.get(); const t = document.querySelector('#host .mrk-hit[data-row="0"][data-bead="9"]');
              await p; return {during, after: rk.get()}; }""")
            if fl['during'] != {'top': 3, 'bottom': 4, 'total': 7} or fl['after']['total'] != 0: bad('%s: flash: %r' % (tag, fl))
            cv = page.evaluate("""() => { rk.set(0, 0); rk.cover(1, 3, 6); const n = document.querySelectorAll('#host .mrk-cloth').length; const bb = document.querySelector('#host .mrk-cloth').getBoundingClientRect();
              const a = document.querySelector('#host .mrk-hit[data-row="1"][data-bead="3"]').getBoundingClientRect(), z = document.querySelector('#host .mrk-hit[data-row="1"][data-bead="6"]').getBoundingClientRect();
              rk.uncover(); return {n, covers: bb.x <= a.x + 1 && bb.right >= z.right - 1, after: document.querySelectorAll('#host .mrk-cloth').length}; }""")
            if cv['n'] != 1 or not cv['covers'] or cv['after'] != 0: bad('%s: cover/uncover: %r' % (tag, cv))
            ni = page.evaluate("""() => { const d = document.createElement('div'); d.style.cssText = 'width:300px;height:120px'; document.body.appendChild(d);
              const k = MaffsRekenrek.create(d, {rows: 1, interactive: false}); const t = d.querySelector('.mrk-hit[data-bead="4"]'); const b = t.getBoundingClientRect();
              t.dispatchEvent(new PointerEvent('pointerdown', {bubbles: true, isPrimary: true, clientX: b.x + 3, clientY: b.y + 3})); t.dispatchEvent(new PointerEvent('pointerup', {bubbles: true, isPrimary: true, clientX: b.x + 3, clientY: b.y + 3}));
              return k.get().total; }""")
            if ni != 0: bad('%s: an interactive:false rekenrek took a tap' % tag)
            # a drag that ends on another bead, a drag across rows, a pen tap
            if not touch:
                page.evaluate('() => rk.set(0, 0)')
                x1, y1 = centre(page, 2, 0, 2); x2, y2 = centre(page, 2, 0, 7)
                page.mouse.move(x1, y1); page.mouse.down(); page.mouse.move((x1 + x2) / 2, y1); page.mouse.move(x2, y2); page.mouse.up()
                if page.evaluate('() => rk.get().top') != 7: bad('%s: a drag ending on bead 7 gave %r' % (tag, page.evaluate('() => rk.get()')))
                page.evaluate('() => rk.set(0, 0)')
                x3, y3 = centre(page, 2, 1, 5)
                page.mouse.move(x1, y1); page.mouse.down(); page.mouse.move(x3, y3); page.mouse.up()
                if page.evaluate('() => rk.get().total') != 0: bad('%s: a drag from one row to the other moved beads' % tag)
                page.evaluate('() => rk.set(0, 0)')
                pen = page.evaluate("""([x, y]) => { const el = document.elementFromPoint(x, y); const o = {bubbles: true, isPrimary: true, pointerType: 'pen', clientX: x, clientY: y};
                  el.dispatchEvent(new PointerEvent('pointerdown', o)); el.dispatchEvent(new PointerEvent('pointerup', o)); return rk.get(); }""", [x1, y1])
                if pen['top'] != 2: bad('%s: a pen tap on bead 2 gave %r' % (tag, pen))
            ctx.close()
            # motion: slides in under 300 ms, none when reduced
            if w == 1366:
                for reduced, label in (('no-preference', 'normal'), ('reduce', 'reduced')):
                    c2 = browser.new_context(viewport={'width': w, 'height': h}, reduced_motion=reduced)
                    p2 = c2.new_page()
                    if css is not None:
                        p2.route('**/schools/assets/rekenrek.css', lambda route: route.fulfill(body=css, content_type='text/css'))
                    p2.goto(base + PATH + '?cb=rk2'); p2.wait_for_function('window.rk')
                    d = p2.evaluate("() => { const s = getComputedStyle(document.querySelector('#host .mrk-bead')); return [s.transitionDuration, s.transitionProperty]; }")
                    secs = max(float(x.replace('s', '')) for x in d[0].split(','))
                    if label == 'normal' and not (0 < secs <= 0.3): bad('motion: beads slide for %s (needs under 300 ms)' % d[0])
                    if label == 'reduced' and secs != 0: bad('motion: beads still slide under prefers-reduced-motion (%s)' % d[0])
                    c2.close()
        browser.close()
    return errs


def main():
    args = sys.argv[1:]
    want_check = '--check' in args or '--selftest' not in args
    want_self = '--selftest' in args or '--check' not in args
    source = SOURCE.read_text(encoding='utf-8')
    css = (ROOT / 'schools/assets/rekenrek.css').read_text(encoding='utf-8')
    proc, base = bc.start_stub_server()
    failed = False
    try:
        if want_check:
            errs = check(base)
            for e in errs: print('FAIL: ' + e)
            print('PASS: the rule from every state (both rows, mouse and touch, three sizes), tap areas, colours, motion, API' if not errs else 'FAILED')
            failed = failed or bool(errs)
        if want_self:
            for name, before, after in PLANTS + [(n, None, None) for n in CSS_PLANTS if n != CSS_PLANT[0]]:
                if before is None:
                    planted_css = pc.apply_plant(css, CSS_PLANTS[name][0], CSS_PLANTS[name][1], name=name)
                    found = check(base, css=planted_css)
                else:
                    found = check(base, source=pc.apply_plant(source, before, after, name=name), quick=True)
                print('PLANT %s: %s' % (name, 'CAUGHT (%s)' % found[0][:110] if found else 'MISSED'))
                if not found:
                    print('FAIL: plant missed: ' + name); failed = True
            # late short timers (a slow runner): the real file still passes and the nudge plant is still caught
            late = check(base, slow=True)
            print('SLOW TIMERS, real file: %s' % ('PASS' if not late else 'FAILED (%s)' % late[0][:110]))
            if late: failed = True
            name, before, after = [p for p in PLANTS if p[0] == 'a nudge that outlives a press'][0]
            found = check(base, source=pc.apply_plant(source, before, after, name=name), quick=True, slow=True)
            print('PLANT %s, slow timers: %s' % (name, 'CAUGHT (%s)' % found[0][:110] if found else 'MISSED'))
            if not found:
                print('FAIL: plant missed with slow timers: ' + name); failed = True
    finally:
        proc.terminate(); proc.wait(timeout=10)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
