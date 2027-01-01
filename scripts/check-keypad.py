#!/usr/bin/env python3
"""Self-tests for schools/assets/keypad.js (MaffsKeypad, the phone keypad for typed answers, canon §4.4).

Runs the real file in Chromium, with theme.css for its styles, on a test page holding 1, 2 and 4
answer boxes in a row (the shape of a "round each number" step), and checks:

  Touch     at 320x568, 375x667 and 390x844 (touch, mobile): every box is read-only with
            inputmode="none" and the keys are shown, at least 44px wide and 48px tall; the first box
            is active to begin with; a tap on a box makes it the only one marked (a heavier border and
            the "typing here" tag, the tag inside the window and over no other box); each box receives
            only the keys typed while it was active; DEL and C act on the active box only; every key
            fires an "input" event on its own box; a box takes 12 characters at most; nothing editable
            is ever focused (so no system keyboard opens); the page never scrolls sideways; a tap on a
            box below the fold brings the box and the keys into the window together.
  Minus     a mount with {keys: {minus: true}}: the minus key types "-" into an empty box only; a
            mount without it has no minus key.
  Fraction  a mount with {keys: {fraction: true}}: "3/4", "-3/4" and "12/5" can be typed; a "/" first (or
            straight after a minus), a second "/", a "/" after a point and a point after a "/" are refused;
            DEL and C as on any box; MaffsAnswer.fraction() (answer.js) reads each typed string to its value
            and "3/0" as null; the slash sits in the fifth place of the bottom row beside a one-key zero,
            with and without the minus key; at 320x568 and 375x667, normal and Aa (OpenDyslexic), every key
            is at least the minus key's size and inside the window, the page not scrolling sideways. A mount
            without it has no slash key, its handle types no slash, and a point still follows a "/" already
            in a box (neither rule applies).
  Boxes     over fraction boxes (MaffsFractionInput's, fraction-input.js; KEYPAD-BOXES): when every target is one, no
            "." key is drawn, the 5 x 3 grid has no hole, and every key is where and as big as over ordinary boxes
            except the one in the point's place (the minus, two keys wide; with no minus key, the zero, two keys
            tall); a mount with one ordinary box among them is drawn exactly as over ordinary boxes. On a signed
            fraction box the minus key toggles the sign whatever the box holds, as "-" typed in the box does (the boxes
            have no sign button, FRACTION-SPLIT), and changes no box; on an unsigned one and on an ordinary box it is
            as ever. The "typing here" tag of each fraction box lies over no fraction line and no other box, inside
            the window, with a bottomOptional group as one box and split; an ordinary box's tag is 7px above its top
            edge, as ever. FRACTION-SPLIT (5 Dec 2026): over bottomOptional groups (the Y So Steep? shape, with
            {fraction: true}) the "/" key is drawn and calls the group's split: tapped in a top box it shows the
            bottom box and moves the keys there, a second tap changes nothing, DEL in the emptied bottom box joins
            the group and moves the keys back; over fraction boxes that cannot split no "/" key is drawn, even with
            {fraction: true}, and the keys are those of the same mount without it. At 320x568 and 390x844, and at
            320x568 with the tag in a wide font.
  Algebra   a mount with {keys: {algebra: true}} (MaffsExpr's, FREE-TEXT): 19 keys, no point, the algebra row x, x², ^, (, ), + beside the 0,
            in one row, every key the size of a digit key and in the window at 375x667 and 320x568, normal and Aa; "2x²+3x",
            "(x+2)(x-3)", a minus first and after a letter, DEL, the 12-character limit; nothing sent. A mount without it has no
            algebra key and its minus still types into an empty box only. Five planted faults must fail it.
  Mouse     at 1280x720 and 390x844 with no touch: no keys are drawn; the boxes are ordinary text
            inputs (not read-only, inputmode="decimal") that take focus and typing.
  Focus     TYPE-READY (31 Dec 2026): with a mouse (no touch), once a step is mounted the cursor is in its first box
            (document.activeElement), two frames later, and the page has not scrolled even with the box far below the
            fold (preventScroll); a box mounted hidden gets the cursor when it is shown, not before; a box that is
            disabled, read-only or already holds text is not focused; a mount made while the student is typing in
            another input does not take the cursor; {focus: false} leaves it alone; on touch nothing is ever focused.
            Planted faults: focus on a touch screen, the cursor taken from a box being typed in, the page scrolled to
            the box, a hidden box focused.
  Privacy   nothing leaves the page: no request, no analytics call, no storage.
  Clock     a box's own click within 600 ms of its pointerup (the ghost click) is ignored and one after
            it is taken, also with the wall clock (Date.now) stepped back 10 s or forward 10 s in
            between; a click straight after the page loads is taken (the window is timed on
            performance.now(), which counts from page load, MONOTONIC-CLOCK).
  Faults    six planted faults must each fail: a key leaking to the wrong box, a tap focusing a box,
            no mark on the active box, the length limit ignored, keys drawn with a mouse, phone keys
            under 48px. Two more must fail the Clock check: the window timed on the wall clock, and
            the last pointerup starting at 0. Four more, in the minus and fraction keys, must each fail
            Minus or Fraction: a minus after a digit, a slash first, a point after the slash, a slash key
            drawn without {fraction: true}. Seven more must each fail Boxes (and the checks above still catch the
            last two): a point drawn over fraction boxes, the point's place left as a hole, the minus refusing a
            filled signed box, the tag over the fraction line, a wide tag centred on the whole-number box, no point over ordinary boxes, the minus toggling in
            ordinary boxes. Four more (FRACTION-SPLIT) must fail Boxes: the "/" key typing a slash over a box that can
            split, the keys not moved to the bottom box on a split, the keys left on a hidden bottom box after a join,
            a "/" key drawn over fraction boxes that cannot split.

    python scripts/check-keypad.py               # the checks and the planted faults
    python scripts/check-keypad.py --shots DIR   # also save screenshots (4 boxes, each width; the fraction keypad)
"""
import argparse
import asyncio
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYPAD_JS = os.path.join(ROOT, 'schools', 'assets', 'keypad.js')
SCROLL_JS = os.path.join(ROOT, 'schools', 'assets', 'scroll.js')   # keypad.js scrolls through MaffsScroll.reveal
FRACTION_JS = os.path.join(ROOT, 'schools', 'assets', 'fraction-input.js')   # the fraction boxes the keypad types into
ANSWER_JS = os.path.join(ROOT, 'schools', 'assets', 'answer.js')   # MaffsAnswer.fraction() reads what the slash key types
OD_FONTS = os.path.join(ROOT, 'schools', 'assets', 'fonts', 'opendyslexic')
THEME_CSS = os.path.join(ROOT, 'schools', 'assets', 'theme.css')
# theme.css imports calculator.css (the calculator and keypad styles, SCI-CALC); the tests drop @import
# lines (no network), so they add it themselves.
CALC_CSS = os.path.join(ROOT, 'schools', 'assets', 'calculator.css')
TOUCH = [(320, 568), (375, 667), (390, 844)]
MOUSE = [(1280, 720), (390, 844)]
COUNTS = [1, 2, 4]


def page_html(n, spacer=0):
    """A game card with n answer boxes in a row and a keypad under them (spacer px above, for the fold)."""
    boxes = ''.join('<label class="cell"><span>%s</span><input id="t%d" type="text" aria-label="Box %d"></label>'
                    % ('abcd'[i], i, i + 1) for i in range(n))
    return ("""<!doctype html><html data-theme="light"><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>*{box-sizing:border-box}body{margin:0}.container{max-width:720px;width:100%%;padding:.6rem}
.qcard{border:1px solid #ccc;border-radius:14px;padding:.75rem .7rem;display:flex;flex-direction:column;gap:.6rem;align-items:center}
.row{display:flex;gap:.5rem;width:100%%}.cell{flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:.2rem}
.cell input{width:100%%;font:inherit;font-size:1.1rem;padding:.5rem;border:2px solid #999;border-radius:8px}
.spacer{height:%dpx}</style></head>
<body><div class="container"><div class="qcard" id="card"><div class="spacer"></div><p>Round each number to 1 significant figure.</p>
<div class="row" id="row">%s</div><div id="keypad"></div></div></div></body></html>""" % (spacer, boxes))


STATE_JS = """() => { const ts = [...document.querySelectorAll('.row input')], vis = e => !!e && e.offsetParent !== null;
  const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
  const keys = [...document.querySelectorAll('.maffs-keypad-key')].filter(vis).map(k => k.getBoundingClientRect());
  const ae = document.activeElement;
  return { values: ts.map(t => t.value), ro: ts.map(t => t.readOnly), im: ts.map(t => t.getAttribute('inputmode')),
    marked: ts.map(t => t.classList.contains('maffs-keypad-selected')),
    cues: [...document.querySelectorAll('.maffs-keypad-cue-answer')].map(c => vis(c) ? R(c) : null),
    boxes: ts.map(R), active: __kp.active(), keys: keys.length, shown: vis(document.querySelector('.maffs-keypad-panel')),
    keyW: keys.length ? Math.min(...keys.map(r => r.width)) : 0, keyH: keys.length ? Math.min(...keys.map(r => r.height)) : 0,
    panel: vis(document.querySelector('.maffs-keypad-panel')) ? R(document.querySelector('.maffs-keypad-panel')) : null,
    editable: !!ae && (ae.tagName === 'INPUT' || ae.tagName === 'TEXTAREA' || ae.isContentEditable),
    inputs: window.__inp, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
    vh: innerHeight, vw: innerWidth }; }"""

FAULTS = [
    ("a key leaks to the wrong box", 'src', 'var done = typeInto(t, act, val, max, frac, alg);', 'var done = typeInto(targets[0], act, val, max, frac, alg);'),
    ("a tap focuses a box", 'js', 'MaffsKeypad.CONFIG.blur = false;'),
    ("the active box is not marked", 'js', 'MaffsKeypad.CONFIG.cue = false;'),
    ("the length limit ignored", 'src', 'v.length < max', 'true'),
    ("keys drawn with a mouse", 'js', "MaffsKeypad.CONFIG.query = 'all';"),
    ("phone keys under 48px", 'css', '.maffs-keypad-key{min-height:40px!important}'),
]


CLOCK_FAULTS = [
    ("the ghost-click window on the wall clock", 'src', 'clock.now()', 'Date.now()'),   # both readings
    ("the last pointerup starting at 0", 'src', 'var lastUp = -Infinity;', 'var lastUp = 0;'),
]

# Planted in the minus and fraction variants; each must fail minus_check or fraction_check.
KEY_FAULTS = [
    ("a minus typed after a digit", 'src', "if (v !== '') return false; v = '-';", "v += '-';"),
    ("a slash typed first", 'src', "if (!frac || !/\\d/.test(v) || ", "if (!frac || "),
    ("a point typed after the slash", 'src', "else if (frac && act === 'in' && val === '.' && v.indexOf('/') !== -1) return false;", ""),
    ("a slash key without {fraction: true}", 'src', "if (k[1] === 'frac' && !slash) return;", ""),
]

# FREE-TEXT: planted in the algebra keys; each must fail algebra_check.
ALGEBRA_FAULTS = [
    ("an algebra row without the option", 'src', "(alg ? KEYS.concat([PLUS], ALG) : KEYS).forEach(", "KEYS.concat([PLUS], ALG).forEach("),
    ("x squared typing only the x", 'src', "['x\\u00b2', 'alg', 'x\\u00b2',", "['x\\u00b2', 'alg', 'x',"),
    ("a minus refused after a digit with the option", 'src', "else if (alg && act === 'minus') { if (v.length >= max) return false; v += '-'; }", ""),
    ("the point key drawn with the option", 'src', "if (k[0] === '.' && (noPoint || alg)) return;", "if (k[0] === '.' && noPoint) return;"),
    ("no power key", 'src', "['x<sup class=\"maffs-casio-box\" aria-hidden=\"true\"></sup>', 'alg', '^', 'Power', 'maffs-casio'],", ""),
    ("the length limit ignored for algebra keys", 'src', "if (v.length + val.length > max) return false; v += val;", "v += val;"),
]

# KEYPAD-BOXES: planted in the keypad's handling of fraction boxes; each must fail boxes_check, minus_check or touch_check.
BOX_FAULTS = [
    ("a point drawn over fraction boxes", 'src', "if (k[0] === '.' && (noPoint || alg)) return;", "if (k[0] === '.' && alg) return;"),
    ("the point's place left as a hole", 'src', "place = slash ? '2/4/4/5' : '2/4/4/6';", "place = '';"),
    ("the minus refusing a filled signed box", 'src', "else if (act === 'minus' && t.maffsFraction && t.maffsFraction.toggleSign) t.maffsFraction.toggleSign();", ""),
    ("the tag over the fraction line", 'src', "var under = !!t.maffsFraction && t.maffsFraction.part === 'bottom';", "var under = false;"),
    ("a wide tag centred on the whole-number box", 'src', "if (t.maffsFraction && t.maffsFraction.part === 'whole' && w > tw) c.style.left", "if (false) c.style.left"),
    ("no point over ordinary boxes", 'src', "var noPoint = targets.length > 0 && targets.every(function (t) { return !!t.maffsFraction; });", "var noPoint = true;"),
    ("the minus toggling in ordinary boxes", 'src', "if (v !== '') return false; v = '-';", "v = v.charAt(0) === '-' ? v.slice(1) : '-' + v;"),
    # FRACTION-SPLIT (5 Dec 2026)
    ('the "/" key typing a slash over a box that can split', 'src', "if (act === 'frac' && mf && mf.split) {", "if (false) {"),
    ("the keys not moved to the bottom box on a split", 'src', "if (to && targets.indexOf(to) >= 0) select(targets.indexOf(to));", ""),
    ("the keys left on a hidden bottom box after a join", 'src', "if (mf && t.hidden && active > 0) select(active - 1);", ""),
    ('a "/" key drawn over fraction boxes that cannot split', 'src', "if (k[1] === 'frac' && !slash) return;", "if (k[1] === 'frac' && !frac) return;"),
]

# The pages boxes_check draws: the fraction component's options for each group, whether an ordinary box joins them, and
# the keypad's keys. The same keys over three ordinary boxes are drawn beside each, to compare with.
BOX_SHAPES = [
    ('two signed groups, a minus key (the Y So Steep? shape)', [{'signed': True, 'bottomOptional': True}] * 2, False, {'minus': True, 'fraction': True}),
    ('one plain group, a "/" asked for (no group can split: no "/" key)', [{}], False, {'fraction': True}),
    ('one plain group, no minus key (the Possibly, Maybe shape)', [{}], False, {}),
    ('a signed mixed number, a minus key (the 6 P\'s shape)', [{'whole': True, 'signed': True}], False, {'minus': True}),
    ('a signed group and an ordinary box, a minus key', [{'signed': True}], True, {'minus': True}),
    ('a plain group and an ordinary box, no minus key', [{}], True, {}),
]

BOXES_HTML = """<!doctype html><html data-theme="light"><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>*{box-sizing:border-box}body{margin:0}.container{max-width:720px;width:100%;padding:.6rem}
.qcard{border:1px solid #ccc;border-radius:14px;padding:.75rem .7rem;display:flex;flex-direction:column;gap:.6rem;align-items:center}
.row{display:flex;gap:1rem;align-items:center;justify-content:center;width:100%}.row input.plain{width:5rem;font:inherit;font-size:1.1rem;padding:.5rem;border:2px solid #999;border-radius:8px}</style></head>
<body><div class="container"><div class="qcard"><p>Type the gradient and the intercept.</p><div class="row" id="row"></div><div id="keypad"></div>
<div class="row" id="row2"><input class="plain" type="text"><input class="plain" type="text"><input class="plain" type="text"></div><div id="keypad2"></div></div></div></body></html>"""

BOXES_MOUNT_JS = """([groups, plain, keys, keys2]) => { const row = document.getElementById('row'); window.__fi = [];
  let ts = [];
  groups.forEach(o => { const h = document.createElement('span'); row.appendChild(h); const f = MaffsFractionInput.mount(h, o); __fi.push(f); ts = ts.concat(f.inputs); });
  if (plain) { const i = document.createElement('input'); i.type = 'text'; i.className = 'plain'; i.id = 'plain'; row.appendChild(i); ts.push(i); }
  window.__ts = ts;
  window.__kp = MaffsKeypad.mount(document.getElementById('keypad'), { targets: ts, keys: keys, maxLength: 3 });
  window.__kp2 = MaffsKeypad.mount(document.getElementById('keypad2'), { targets: [...document.querySelectorAll('#row2 input')], keys: keys2, maxLength: 3 });
  return ts.length; }"""

# Each keypad's keys, placed against its own panel, so the two can be compared key for key.
BOXES_KEYS_JS = """() => ['keypad', 'keypad2'].map(id => { const p = document.querySelector('#' + id + ' .maffs-keypad-keys').getBoundingClientRect();
  return [...document.querySelectorAll('#' + id + ' .maffs-keypad-key')].map(k => { const r = k.getBoundingClientRect();
    return { act: k.dataset.act, val: k.dataset.val, cls: k.className, l: Math.round((r.left - p.left) * 10) / 10, t: Math.round((r.top - p.top) * 10) / 10,
      w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }); })"""

BOXES_CUE_JS = """(i) => { __kp.select(i); const t = __ts[i], R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
  const cues = [...document.querySelectorAll('#row .maffs-keypad-cue-answer')].filter(c => c.offsetParent !== null);
  return { cues: cues.map(R), top: cues.length ? cues[0].style.top : null, want: (t.offsetTop - 7) + 'px', fraction: !!t.maffsFraction,
    marked: __ts.map(x => x.classList.contains('maffs-keypad-selected')), bars: [...document.querySelectorAll('#row .mfi-bar')].map(R),
    others: __ts.filter(x => x !== t).map(R), vw: innerWidth, vh: innerHeight, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }; }"""

BOXES_SIGN_JS = """() => __fi.map(f => { const g = f.inputs[0].closest('[role=group]'), neg = g.querySelector('.mfi-neg');
  return [f.raw(), neg ? String(getComputedStyle(neg).visibility === 'visible') : null, g.getAttribute('aria-label'), g.querySelectorAll('button').length]; })"""

# FRACTION-SPLIT: every target's value, which are shown, and the active one.
BOXES_STATE_JS = """() => [__ts.map(t => t.value).join('|'), __ts.map(t => t.getClientRects().length > 0), __kp.active()]"""
NAME = 'Your answer as a fraction'


async def boxes_check(browser, fault=None):
    try:
        return await _boxes_check(browser, fault)
    except Exception as exc:              # a step that cannot happen (a key never shown) is a failure too
        return ['fraction boxes: broke: %s' % str(exc).splitlines()[0]]


async def _boxes_check(browser, fault):
    out = []
    # Each size in the page's font and again with the tag in a wide face (a runner's fallback font is wider than a phone's).
    for w, h, wide in ((320, 568, False), (390, 844, False), (320, 568, True)):
        for name, groups, plain, keys in BOX_SHAPES:
            at = 'fraction boxes %dx%d%s, %s' % (w, h, ' (wide font)' if wide else '', name)
            ctx = await browser.new_context(viewport={'width': w, 'height': h}, has_touch=True, is_mobile=True)
            page = await ctx.new_page()
            page.set_default_timeout(5000)
            await page.set_content(BOXES_HTML)
            await page.add_style_tag(content=theme_css())
            if wide:
                await page.add_style_tag(content='.maffs-keypad-cue{font-family:monospace!important;letter-spacing:.12em!important}')
            for src in (open(SCROLL_JS, encoding='utf-8').read(), open(FRACTION_JS, encoding='utf-8').read(), keypad_src(fault)):
                await page.add_script_tag(content=src)
            splits = not plain and any(g.get('bottomOptional') and not g.get('whole') for g in groups)
            # The keys to compare with: the same mount, less a "/" that fraction boxes which cannot split never draw.
            keys2 = dict(keys) if plain or splits else {k: v for k, v in keys.items() if k != 'fraction'}
            n = await page.evaluate(BOXES_MOUNT_JS, [groups, plain, keys, keys2])
            minus = bool(keys.get('minus'))
            mine, ordinary = await page.evaluate(BOXES_KEYS_JS)
            by = lambda ks: {(k['act'], k['val']): k for k in ks}
            want_n = 13 + bool(keys2.get('minus')) + bool(keys2.get('fraction'))
            if len(ordinary) != want_n or ('in', '.') not in by(ordinary):
                out.append('%s: over ordinary boxes %d keys are drawn%s (expected %d with a point)'
                           % (at, len(ordinary), '' if ('in', '.') in by(ordinary) else ', no point', want_n))
            if keys.get('fraction') and not plain and (('frac', '/') in by(mine)) != splits:
                out.append('%s: a "/" key is %s over fraction boxes that %s' % (at, 'drawn' if not splits else 'missing', 'cannot split' if not splits else 'can split'))
            if plain:
                # One ordinary box among the targets: drawn exactly as over ordinary boxes.
                if mine != ordinary:
                    out.append('%s: the keys differ from the keys over ordinary boxes' % at)
            else:
                m, o = by(mine), by(ordinary)
                if ('in', '.') in m:
                    out.append('%s: a "." key is drawn' % at)
                if len(mine) != len(ordinary) - 1:
                    out.append('%s: %d keys drawn, expected %d' % (at, len(mine), len(ordinary) - 1))
                filler = ('minus', '-') if minus else ('in', '0')
                moved = [k for k in o if k != ('in', '.') and k != filler and m.get(k) != o[k]]
                if moved:
                    out.append('%s: the %r key is not where or as it is over ordinary boxes' % (at, moved[0][1] or moved[0][0]))
                # No hole: the centre of each of the 15 cells (the ordinary keypad's columns and rows) is in exactly one key.
                if o:
                    xs = sorted({k['l'] for k in ordinary if k['w'] < 1.5 * o[('in', '7')]['w']})
                    ys = sorted({k['t'] for k in ordinary})
                    cw, ch = o[('in', '7')]['w'], o[('in', '7')]['h']
                    for x in xs:
                        for y in ys:
                            cx, cy = x + cw / 2, y + ch / 2
                            hit = [k for k in mine if k['l'] <= cx <= k['l'] + k['w'] and k['t'] <= cy <= k['t'] + k['h']]
                            if len(hit) != 1:
                                out.append('%s: the cell at column %d, row %d is under %d keys (a hole, or keys overlapping)'
                                           % (at, xs.index(x) + 1, ys.index(y) + 1, len(hit)))
                    pt, f = o.get(('in', '.')), m.get(filler)
                    if pt and f and not (f['l'] <= pt['l'] + .5 and f['t'] <= pt['t'] + .5 and f['l'] + f['w'] >= pt['l'] + pt['w'] - .5
                                         and f['t'] + f['h'] >= pt['t'] + pt['h'] - .5):
                        out.append("%s: the %r key does not cover the point's place" % (at, filler[1]))
                    small = [k for k in mine if k['w'] < 44 or k['h'] < 47.5]
                    if small:
                        out.append('%s: a key is %.1f x %.1f px (want 44 wide, 48 tall)' % (at, small[0]['w'], small[0]['h']))
            if splits:
                # FRACTION-SPLIT: each group one box; the tag on each shown box; the "/" key splits, DEL joins, the keys follow.
                st = await page.evaluate(BOXES_STATE_JS)
                one = [p == 'top' for g in groups for p in ('top', 'bottom')]
                if st[1] != one:
                    out.append('%s: the boxes shown to begin with are %r, expected %r (each group one box)' % (at, st[1], one))
                for i in [k for k in range(n) if one[k]]:
                    c = await page.evaluate(BOXES_CUE_JS, i)
                    cue = c['cues'][0] if len(c['cues']) == 1 else None
                    if not cue or any(overlaps(cue, b) for b in c['others'] if b[2] > b[0]):
                        out.append('%s: one box %d: %d tags, or the tag over another box' % (at, i, len(c['cues'])))
                seen = []
                for g0 in range(len(groups)):
                    t0 = 2 * g0
                    await page.tap('#row .mfi-in >> nth=%d' % t0)
                    for k in ('3', '/', '/', '4', 'DEL', 'DEL'):
                        await page.tap('#keypad ' + key_sel(k))
                        seen.append(await page.evaluate(BOXES_STATE_JS))
                    await page.tap('#keypad ' + key_sel('C'))
                want = []
                for g0 in range(len(groups)):
                    t0, vals = 2 * g0, [''] * n
                    split_shown, base = list(one), list(one)
                    split_shown[t0 + 1] = True
                    vals[t0] = '3'
                    v3 = '|'.join(vals)
                    vals[t0 + 1] = '4'
                    v34 = '|'.join(vals)
                    want += [[v3, base, t0], [v3, split_shown, t0 + 1], [v3, split_shown, t0 + 1], [v34, split_shown, t0 + 1],
                             [v3, split_shown, t0 + 1], [v3, base, t0]]
                if seen != want:
                    bad = next(k for k in range(len(want)) if k >= len(seen) or seen[k] != want[k])
                    out.append('%s: the "/" key and DEL: step %d gave %r, expected %r' % (at, bad, seen[bad] if bad < len(seen) else None, want[bad]))
                await page.evaluate("() => { __fi.forEach(f => f.clear()); __ts.forEach(t => { if (t.maffsFraction && t.maffsFraction.part === 'top' && t.maffsFraction.split) t.maffsFraction.split(); }); }")
            # The tag: on each target in turn (a bottomOptional group split, as Y So Steep? shows it once "/" is pressed).
            for i in range(n):
                c = await page.evaluate(BOXES_CUE_JS, i)
                if len(c['cues']) != 1 or c['marked'] != [k == i for k in range(n)]:
                    out.append('%s: box %d active, %d tags shown and marked boxes %r' % (at, i, len(c['cues']), c['marked']))
                    continue
                cue = c['cues'][0]
                if not c['fraction']:
                    if c['top'] != c['want']:
                        out.append('%s: the ordinary box\'s tag is at top %s, as ever it is %s' % (at, c['top'], c['want']))
                    continue
                if any(overlaps(cue, b) for b in c['bars']):
                    out.append('%s: the "typing here" tag of box %d lies over a fraction line' % (at, i))
                if any(overlaps(cue, b) for b in c['others']):
                    out.append('%s: the "typing here" tag of box %d lies over another box' % (at, i))
                if cue[0] < 0 or cue[1] < 0 or cue[2] > c['vw'] or cue[3] > c['vh'] or c['sw'] > c['cw']:
                    out.append('%s: the tag of box %d is outside the window, or the page scrolls sideways: %r' % (at, i, cue))
            # The minus key.
            signed = [bool(g.get('signed')) for g in groups]
            if minus:
                first = 1 if groups[0].get('whole') else 0
                steps = []
                await page.tap('.mfi-in:not(button) >> nth=%d' % first)
                for k in ('3', '-', '-', '-'):
                    await page.tap('#keypad ' + key_sel(k))
                    steps.append((await page.evaluate(BOXES_SIGN_JS))[0])
                await page.tap('.mfi-in:not(button) >> nth=%d' % (first + 1))        # the bottom box, with 4 in it
                for k in ('4', '-'):
                    await page.tap('#keypad ' + key_sel(k))
                    steps.append((await page.evaluate(BOXES_SIGN_JS))[0])
                # "-" typed in the top box (a hardware key): the same state as the minus key
                await page.evaluate("() => __ts[%d].dispatchEvent(new KeyboardEvent('keydown', { key: '-', bubbles: true, cancelable: true }))" % first)
                steps.append((await page.evaluate(BOXES_SIGN_JS))[0])
                bo = bool(groups[0].get('bottomOptional'))
                r3 = '3' if bo else '3/'
                on, off = ['true', NAME + ', negative', 0], ['false', NAME, 0]
                want = [[r3] + off, ['-' + r3] + on, [r3] + off, ['-' + r3] + on, ['-3/4'] + on, ['3/4'] + off, ['-3/4'] + on]
                if signed[0] and steps != want:
                    out.append('%s: the minus key on a signed fraction box gave %r, expected %r' % (at, steps, want))
                if len(groups) > 1 and (await page.evaluate(BOXES_SIGN_JS))[1] != ['', 'false', NAME, 0]:
                    out.append('%s: the minus key in the first group changed the second' % at)
                if plain:
                    await page.tap('#plain')
                    for k in ('-', '5', '-'):
                        await page.tap('#keypad ' + key_sel(k))
                    v = await page.evaluate("document.getElementById('plain').value")
                    if v != '-5':
                        out.append('%s: the ordinary box holds %r after − 5 −, expected "-5" (minus into an empty box only)' % (at, v))
            else:
                # No minus key, an unsigned group: the handle's minus is as ever (typed into an empty box only, and stripped there).
                got = await page.evaluate("() => { __kp.select(0); const r = [__kp.type('minus', '-'), __ts[0].value, __kp.type('in', '3'), __kp.type('minus', '-'), __ts[0].value]; return r; }")
                if got != [True, '', True, False, '3']:
                    out.append('%s: the handle\'s minus on an unsigned fraction box gave %r, expected [true, "", true, false, "3"]' % (at, got))
            await ctx.close()
    return out


# The 600 ms ghost-click window on box 1 (a 2-box touch page): pointerup on it, box 0 made active by the
# handle, then box 1's own click at `wait` ms, the wall clock stepped by `step` ms just after the pointerup.
# Returns the active box after the click: 0 if the click was ignored, 1 if it was taken. A click with no
# pointerup before it, straight after load, is first checked with performance.now() reading 5 ms.
CLOCK_JS = """async ([step, wait]) => {
  const t1 = document.getElementById('t1'), real = Date.now.bind(Date), perf = performance.now;
  performance.now = () => 5;
  __kp.select(0); t1.click();
  const fresh = __kp.active();
  performance.now = perf;
  t1.dispatchEvent(new PointerEvent('pointerup', { bubbles: true }));
  Date.now = () => real() + step;
  __kp.select(0);
  await new Promise(res => setTimeout(res, wait));
  t1.click();
  Date.now = real;
  return [fresh, __kp.active()];
}"""


async def clock_check(browser, fault=None):
    out = []
    for step in (0, -10000, 10000):
        for wait, want in ((100, 0), (700, 1)):
            ctx, page, _ = await open_page(browser, 390, 844, True, 2, fault)
            fresh, got = await page.evaluate(CLOCK_JS, [step, wait])
            await ctx.close()
            if fresh != 1:
                out.append('clock: a click straight after load was ignored (active box %d, expected 1)' % fresh)
            if got != want:
                out.append('clock: wall clock %+d s, a click %d ms after pointerup was %s (expected %s)'
                           % (step // 1000, wait, 'taken' if got == 1 else 'ignored', 'taken' if want else 'ignored'))
    return out


def theme_css():
    # theme.css less its Google Fonts @import (no network here; the fallback fonts are wider, the harder case)
    return ''.join(l for l in open(THEME_CSS, encoding='utf-8').read().splitlines(True) if not l.startswith('@import')) + open(CALC_CSS, encoding='utf-8').read()


def keypad_src(fault):
    src = open(KEYPAD_JS, encoding='utf-8').read()
    if fault and fault[1] == 'src':
        if fault[2] not in src:
            raise SystemExit('check-keypad: the planted fault %r no longer matches keypad.js; update FAULTS' % fault[0])
        src = src.replace(fault[2], fault[3])
    return src


def aa_css():
    # Aa mode as a page has it: body.accessible (theme.css) with OpenDyslexic's own faces, read from the repo.
    import base64
    out = ''
    for weight, name in ((400, 'OpenDyslexic-Regular.woff2'), (700, 'OpenDyslexic-Bold.woff2')):
        b64 = base64.b64encode(open(os.path.join(OD_FONTS, name), 'rb').read()).decode('ascii')
        out += ("@font-face{font-family:'OpenDyslexic';src:url(data:font/woff2;base64,%s) format('woff2');"
                "font-weight:%d;font-style:normal}" % (b64, weight))
    return out


async def open_page(browser, w, h, touch, n, fault=None, minus=False, spacer=0, keep=False, frac=False, aa=False, alg=False):
    ctx = await browser.new_context(viewport={'width': w, 'height': h}, has_touch=touch, is_mobile=touch)
    reqs = []

    async def route(r):
        reqs.append(r.request.url)
        await r.abort()
    await ctx.route('**/*', route)
    page = await ctx.new_page()
    page.set_default_timeout(5000)
    await page.set_content(page_html(n, spacer))
    await page.add_style_tag(content=theme_css())
    if fault and fault[1] == 'css':
        await page.add_style_tag(content=fault[2])
    if aa:
        await page.add_style_tag(content=aa_css())
        await page.evaluate("document.body.classList.add('accessible'); document.fonts.load('700 18px OpenDyslexic').then(() => document.fonts.ready)")
    await page.add_script_tag(content=open(SCROLL_JS, encoding='utf-8').read())
    await page.add_script_tag(content=open(ANSWER_JS, encoding='utf-8').read())
    await page.add_script_tag(content=keypad_src(fault))
    if fault and fault[1] == 'js':
        await page.evaluate(fault[2])
    await page.evaluate("""([minus, keep, frac, alg]) => { window.__mfg = []; window.mfg = function () { window.__mfg.push([...arguments]); };
      window.gtag = function () { window.__mfg.push(['gtag', ...arguments]); };
      window.__store = 0; Storage.prototype.setItem = function () { window.__store++; };
      const ts = [...document.querySelectorAll('.row input')];
      window.__inp = ts.map(() => 0);
      ts.forEach((t, i) => t.addEventListener('input', () => window.__inp[i]++));
      window.__kp = MaffsKeypad.mount(document.getElementById('keypad'), { targets: ts,
        keys: alg ? { algebra: true } : frac ? { minus: minus, fraction: true } : minus ? { minus: true } : undefined,
        keepInView: keep ? document.getElementById('row') : undefined }); }""",
                        [minus, keep, frac, alg])
    reqs.clear()
    return ctx, page, reqs


def key_sel(k):
    if k == 'DEL':
        return '.maffs-keypad-key[data-act="del"]'
    if k == 'C':
        return '.maffs-keypad-key[data-act="clear"]'
    if k == '-':
        return '.maffs-keypad-key[data-act="minus"]'
    if k == '/':
        return '.maffs-keypad-key[data-act="frac"]'
    return '.maffs-keypad-key[data-val="%s"]' % k


def overlaps(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


async def touch_check(browser, w, h, n, fault=None, shots=None):
    at = 'touch %dx%d, %d box%s' % (w, h, n, '' if n == 1 else 'es')
    try:
        return await _touch_check(browser, w, h, n, fault, shots, at)
    except Exception as exc:              # a step that cannot happen (a key never shown) is a failure too
        return ['%s: broke: %s' % (at, str(exc).splitlines()[0])]


async def _touch_check(browser, w, h, n, fault, shots, at):
    out = []
    ctx, page, reqs = await open_page(browser, w, h, True, n, fault)
    focused = []

    async def state():
        s = await page.evaluate(STATE_JS)
        if s['editable']:
            focused.append(1)
        return s

    def marked_only(s, i, when):
        if s['active'] != i:
            out.append('%s: %s, the active box is %d, expected %d' % (at, when, s['active'], i))
        want = [k == i for k in range(n)]
        cues = [c is not None for c in s['cues']]
        if s['marked'] != want or cues != want:
            out.append('%s: %s, marked boxes %r and tags %r, expected only box %d' % (at, when, s['marked'], cues, i))
            return
        c = s['cues'][i]
        if c[0] < 0 or c[1] < 0 or c[2] > s['vw'] or c[3] > s['vh']:
            out.append('%s: %s, the "typing here" tag is outside the window: %r' % (at, when, c))
        for k, b in enumerate(s['boxes']):
            if k != i and overlaps(c, b):
                out.append('%s: %s, the tag on box %d lies over box %d' % (at, when, i, k))

    s = await state()
    if not all(s['ro']) or any(im != 'none' for im in s['im']):
        out.append('%s: a box could open the system keyboard (readOnly %r, inputmode %r)' % (at, s['ro'], s['im']))
    if not s['shown'] or s['keys'] != 13:
        out.append('%s: the keypad is not shown with its 13 keys (shown %s, %d keys)' % (at, s['shown'], s['keys']))
    if s['keyW'] < 44 or s['keyH'] < 47.5:
        out.append('%s: the smallest key is %.1f x %.1f px (want 44 wide, 48 tall)' % (at, s['keyW'], s['keyH']))
    marked_only(s, 0, 'on load')
    # Each box gets its own keys: box i takes (i+1)(i+1).5
    for i in range(n):
        await page.tap('#t%d' % i)
        s = await state()
        marked_only(s, i, 'after a tap on box %d' % i)
        for k in [str(i + 1), str(i + 1), '.', '5']:
            await page.tap(key_sel(k))
    s = await state()
    want = ['%d%d.5' % (i + 1, i + 1) for i in range(n)]
    if s['values'] != want:
        out.append('%s: after typing into each box in turn the boxes hold %r, expected %r' % (at, s['values'], want))
    if s['inputs'] != [4] * n:
        out.append('%s: input events per box %r, expected 4 each' % (at, s['inputs']))
    if shots and fault is None and n == 4:
        await page.tap('#t1')
        await page.screenshot(path=os.path.join(shots, 'keypad-%dx%d-4-boxes.png' % (w, h)))
    # DEL and C on the active box only
    last = n - 1
    await page.tap('#t%d' % last)
    await page.tap(key_sel('DEL'))
    s = await state()
    want[last] = want[last][:-1]
    if s['values'] != want:
        out.append('%s: DEL on box %d left %r, expected %r' % (at, last, s['values'], want))
    await page.tap('#t0')
    await page.tap(key_sel('C'))
    s = await state()
    want[0] = ''
    if s['values'] != want:
        out.append('%s: C on box 0 left %r, expected %r' % (at, s['values'], want))
    # The length limit
    for _ in range(15):
        await page.tap(key_sel('9'))
    s = await state()
    if len(s['values'][0]) != 12:
        out.append('%s: 15 key presses put %d characters in a box (limit 12)' % (at, len(s['values'][0])))
    if s['sw'] > s['cw']:
        out.append('%s: the page is %dpx wide in a %dpx window' % (at, s['sw'], s['cw']))
    if '-' in ''.join(s['values']) or await page.locator(key_sel('-')).count():
        out.append('%s: a mount without {keys: {minus: true}} has a minus key' % at)
    if focused:
        out.append('%s: an editable element took focus during %d of the taps (the system keyboard would open)' % (at, len(focused)))
    if reqs or await page.evaluate("window.__mfg.length + window.__store"):
        out.append('%s: the keypad sent a request, called analytics or wrote to storage' % at)
    await ctx.close()
    return out


async def fold_check(browser, w, h):
    """A box well below the fold: a tap brings the row and the keys into the window together."""
    at = 'touch %dx%d, below the fold' % (w, h)
    ctx, page, _ = await open_page(browser, w, h, True, 2, spacer=h, keep=True)
    out = []
    await page.evaluate("document.getElementById('t1').scrollIntoView({block: 'start'})")
    await page.tap('#t1')
    m = await page.evaluate("""() => { const r = document.getElementById('row').getBoundingClientRect(),
        p = document.querySelector('.maffs-keypad-panel').getBoundingClientRect(); return [r.top, p.bottom, innerHeight]; }""")
    if m[0] < 0 or m[1] > m[2]:
        out.append('%s: after the tap the row starts at y=%.0f and the keys end at y=%.0f in a %d-tall window' % (at, m[0], m[1], m[2]))
    await ctx.close()
    return out


async def minus_check(browser, fault=None):
    ctx, page, _ = await open_page(browser, 390, 844, True, 2, fault, minus=True)
    out = []
    await page.tap('#t0')
    await page.tap(key_sel('-'))
    await page.tap(key_sel('5'))
    await page.tap(key_sel('-'))
    await page.tap('#t1')
    await page.tap(key_sel('5'))
    await page.tap(key_sel('-'))
    v = await page.evaluate("[...document.querySelectorAll('.row input')].map(t => t.value)")
    if v != ['-5', '5']:
        out.append('minus key: boxes hold %r, expected ["-5", "5"] (minus types only into an empty box)' % v)
    n = await page.evaluate("document.querySelectorAll('.maffs-keypad-key').length")
    if n != 14:
        out.append('minus key: %d keys drawn, expected 14' % n)
    await ctx.close()
    return out


# The fraction variant, typed on box 0 from empty each time (C first): the keys, what the box must hold, how
# many keys were taken (one "input" event each), and what MaffsAnswer.fraction() must read ([num, den] or None).
FRACTION_CASES = [
    (('/', '3', '/', '/', '.', '4'), '3/4', 3, [3, 4]),          # never first, once, no point after it
    (('-', '/', '3', '/', '4', '-'), '-3/4', 4, [-3, 4]),        # not straight after a minus; the minus first only
    (('1', '2', '/', '5'), '12/5', 4, [12, 5]),
    (('1', '.', '5', '/'), '1.5', 3, None),                      # no slash after a point (a decimal is no fraction)
    (('3', '/', '4', 'DEL', 'DEL', '/', '0'), '3/0', 7, None),   # DEL takes the slash, which can be typed again; 3/0 unreadable
]
FRACTION_SIZES = [(375, 667), (320, 568)]

KEYS_JS = """() => { const vis = e => e.offsetParent !== null;
  const ks = [...document.querySelectorAll('.maffs-keypad-key')].filter(vis).map(k => { const r = k.getBoundingClientRect();
    return { act: k.dataset.act, val: k.dataset.val, l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height }; });
  return { keys: ks, vw: innerWidth, vh: innerHeight, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
    font: getComputedStyle(document.querySelector('.maffs-keypad-key')).fontFamily }; }"""


def fraction_layout(m, at, minus):
    """The drawn fraction keypad: its keys, the slash's place, every key's size and whether it is in the window."""
    out = []
    ks = m['keys']
    by = {(k['act'], k['val']): k for k in ks}
    want = 15 if minus else 14
    if len(ks) != want:
        out.append('%s: %d keys drawn, expected %d' % (at, len(ks), want))
    sl, zero, clear, three = by.get(('frac', '/')), by.get(('in', '0')), by.get(('clear', '')), by.get(('in', '3'))
    if not (sl and zero and clear and three):
        return out + ['%s: the slash, 0, 3 or C key is not drawn' % at]
    if abs(sl['t'] - zero['t']) > 1 or abs(sl['l'] - clear['l']) > 1 or abs(sl['r'] - clear['r']) > 1 or sl['l'] < zero['r']:
        out.append('%s: the slash is not in the fifth place of the bottom row, right of the zero' % at)
    if abs(zero['w'] - three['w']) > 1:
        out.append('%s: the zero is %.1f px wide beside the slash, a digit %.1f (want one key wide)' % (at, zero['w'], three['w']))
    ref = by.get(('minus', '-')) or three          # the minus key's size (a digit's, without one)
    small = [k for k in ks if k['w'] < ref['w'] - .5 or k['h'] < ref['h'] - .5 or k['w'] < 44 or k['h'] < 47.5]
    if small:
        k = min(small, key=lambda k: k['w'] * k['h'])
        out.append('%s: the %r key is %.1f x %.1f px, smaller than the minus key (%.1f x %.1f) or than 44 x 48'
                   % (at, k['val'] or k['act'], k['w'], k['h'], ref['w'], ref['h']))
    off = [k for k in ks if k['l'] < 0 or k['t'] < 0 or k['r'] > m['vw'] or k['b'] > m['vh']]
    if off:
        out.append('%s: %d key(s) outside the %dx%d window' % (at, len(off), m['vw'], m['vh']))
    if m['sw'] > m['cw']:
        out.append('%s: the page is %dpx wide in a %dpx window' % (at, m['sw'], m['cw']))
    return out


async def fraction_fit(browser, shots=None, report=None):
    """The fraction keypad (with its minus key) at 375x667 and 320x568, normal and Aa: sizes and place."""
    out = []
    for w, h in FRACTION_SIZES:
        for aa in (False, True):
            at = 'fraction keypad %dx%d %s' % (w, h, 'Aa' if aa else 'normal')
            ctx, page, _ = await open_page(browser, w, h, True, 2, minus=True, frac=True, aa=aa)
            m = await page.evaluate(KEYS_JS)
            if aa and 'OpenDyslexic' not in m['font']:
                out.append('%s: the keys are not in OpenDyslexic (%s)' % (at, m['font']))
            out.extend(fraction_layout(m, at, True))
            if report is not None and m['keys']:
                ks = m['keys']
                mn = [k for k in ks if k['act'] == 'minus']
                report.append('%s: %d keys, smallest %.1f x %.1f px, minus key %s, keys end at x=%.0f of %d and y=%.0f of %d'
                              % (at, len(ks), min(k['w'] for k in ks), min(k['h'] for k in ks),
                                 '%.1f x %.1f' % (mn[0]['w'], mn[0]['h']) if mn else 'none',
                                 max(k['r'] for k in ks), m['vw'], max(k['b'] for k in ks), m['vh']))
            if shots:
                await page.tap('#t0')
                for k in ('-', '3', '/', '4'):
                    await page.tap(key_sel(k))
                await page.screenshot(path=os.path.join(shots, 'keypad-fraction-%dx%d-%s.png' % (w, h, 'aa' if aa else 'normal')))
            await ctx.close()
    return out


async def fraction_check(browser, fault=None):
    try:
        return await _fraction_check(browser, fault)
    except Exception as exc:              # a step that cannot happen (a key never shown) is a failure too
        return ['fraction key: broke: %s' % str(exc).splitlines()[0]]


async def _fraction_check(browser, fault):
    out = []
    ctx, page, reqs = await open_page(browser, 390, 844, True, 2, fault, minus=True, frac=True)
    await page.tap('#t1')
    for k in ('7', '/', '8'):
        await page.tap(key_sel(k))
    for keys, want, taken, value in FRACTION_CASES:
        await page.tap('#t0')
        await page.tap(key_sel('C'))
        before = await page.evaluate("window.__inp[0]")
        for k in keys:
            await page.tap(key_sel(k))
        got = await page.evaluate("""() => { const v = document.getElementById('t0').value, f = MaffsAnswer.fraction(v);
            return [v, window.__inp[0], f ? [f.num, f.den] : null, document.getElementById('t1').value]; }""")
        typed = ' '.join(keys)
        if got[0] != want:
            out.append('fraction key: the keys %s leave %r in the box, expected %r' % (typed, got[0], want))
        elif got[2] != value:
            out.append('fraction key: MaffsAnswer.fraction(%r) reads %r, expected %r' % (want, got[2], value))
        if got[1] - before != taken:
            out.append('fraction key: the keys %s fired %d input events, expected %d (a refused key fires none)'
                       % (typed, got[1] - before, taken))
        if got[3] != '7/8':
            out.append('fraction key: typing in box 0 changed box 1 to %r (expected "7/8")' % got[3])
    hook = await page.evaluate("() => { __kp.select(0); __kp.press('C'); return [__kp.press('/'), __kp.press('5'), __kp.press('/'), __kp.target().value]; }")
    if hook != [False, True, True, '5/']:
        out.append('fraction key: the test hook press("/") gave %r, expected [false, true, true, "5/"]' % hook)
    out.extend(fraction_layout(await page.evaluate(KEYS_JS), 'fraction key, with the minus key', True))
    if reqs or await page.evaluate("window.__mfg.length + window.__store"):
        out.append('fraction key: the keypad sent a request, called analytics or wrote to storage')
    await ctx.close()
    ctx, page, _ = await open_page(browser, 390, 844, True, 1, fault, frac=True)
    m = await page.evaluate(KEYS_JS)
    out.extend(fraction_layout(m, 'fraction key, no minus key', False))
    pt = [k for k in m['keys'] if k['val'] == '.']
    three = [k for k in m['keys'] if k['val'] == '3']
    if pt and three and pt[0]['w'] < 2 * three[0]['w']:
        out.append('fraction key, no minus key: the point is not two keys wide (%.1f px, a digit %.1f)' % (pt[0]['w'], three[0]['w']))
    await ctx.close()
    # Without {fraction: true}: no slash key, none through the handle, and no rule about a "/" already there.
    for minus in (False, True):
        ctx, page, _ = await open_page(browser, 390, 844, True, 1, fault, minus=minus)
        got = await page.evaluate("""() => { const t = document.getElementById('t0'); __kp.press('5');
            const r = [document.querySelectorAll('.maffs-keypad-key[data-act="frac"]').length, __kp.press('/'), __kp.type('frac', '/'), t.value];
            t.value = '3/'; r.push(__kp.press('.'), t.value); return r; }""")
        if got[0]:
            out.append('a mount without {keys: {fraction: true}} has a slash key')
        if got[1:4] != [False, False, '5']:
            out.append('a mount without {keys: {fraction: true}} typed a slash through its handle: %r' % got[1:4])
        if got[4:] != [True, '3/.']:
            out.append('a mount without {keys: {fraction: true}} refused a point after a "/" already in the box: %r' % got[4:])
        await ctx.close()
    return out


# FREE-TEXT: {keys: {algebra: true}} (MaffsExpr's keys). Typed on box 0 from empty each time (C first): the keys, what the
# box must hold, how many keys were taken (one "input" event each).
ALGEBRA_CASES = [
    (('2', 'x\u00b2', '+', '3', 'x'), '2x\u00b2+3x', 5),
    (('(', 'x', '+', '2', ')', '(', 'x', '-', '3', ')'), '(x+2)(x-3)', 10),
    (('-', '4', 'x', '-', '5', 'DEL', 'DEL'), '-4x', 7),            # a minus first and after a letter; DEL takes a character each
    (('1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '1', '2', 'x', '+'), '123456789012', 12),   # the 12-character limit
]
ALGEBRA_SIZES = [(375, 667), (320, 568)]


def alg_layout(m, at):
    out = []
    ks = m['keys']
    if len(ks) != 19:
        out.append('%s: %d keys drawn, expected 19 (the 13 of a minus keypad with no point, +, and the algebra row of 5)' % (at, len(ks)))
    if any(k['val'] == '.' for k in ks):
        out.append('%s: a point key is drawn (an expression takes no decimals)' % at)
    row = sorted([k for k in ks if k['act'] == 'alg' and k['val'] != '+'], key=lambda k: k['l'])
    if [k['val'] for k in row] != ['x', 'x\u00b2', '^', '(', ')'] or max(k['t'] for k in row) - min(k['t'] for k in row) > 1:
        out.append('%s: the algebra row is %r, expected x, x\u00b2, ^, (, ) in one row' % (at, [k['val'] for k in row]))
    three = [k for k in ks if k['val'] == '3']
    if three:
        small = [k for k in ks if k['w'] < three[0]['w'] - .5 or k['h'] < three[0]['h'] - .5 or k['w'] < 44 or k['h'] < 47.5]
        if small:
            k = min(small, key=lambda k: k['w'] * k['h'])
            out.append('%s: the %r key is %.1f x %.1f px, smaller than a digit key (%.1f x %.1f) or than 44 x 48'
                       % (at, k['val'] or k['act'], k['w'], k['h'], three[0]['w'], three[0]['h']))
    off = [k for k in ks if k['l'] < 0 or k['t'] < 0 or k['r'] > m['vw'] or k['b'] > m['vh']]
    if off:
        out.append('%s: %d key(s) outside the %dx%d window' % (at, len(off), m['vw'], m['vh']))
    if m['sw'] > m['cw']:
        out.append('%s: the page is %dpx wide in a %dpx window' % (at, m['sw'], m['cw']))
    return out


async def algebra_check(browser, fault=None):
    try:
        return await _algebra_check(browser, fault)
    except Exception as exc:
        return ['algebra keys: broke: %s' % str(exc).splitlines()[0]]


async def _algebra_check(browser, fault):
    out = []
    for w, h in ALGEBRA_SIZES:
        for aa in (False, True):
            ctx, page, _ = await open_page(browser, w, h, True, 1, fault, alg=True, aa=aa)
            out.extend(alg_layout(await page.evaluate(KEYS_JS), 'algebra keys %dx%d %s' % (w, h, 'Aa' if aa else 'normal')))
            await ctx.close()
    ctx, page, reqs = await open_page(browser, 390, 844, True, 1, fault, alg=True)
    await page.tap('#t0')
    for keys, want, taken in ALGEBRA_CASES:
        await page.tap(key_sel('C'))
        before = await page.evaluate("window.__inp[0]")
        for k in keys:
            await page.tap(key_sel(k))
        got = await page.evaluate("[document.getElementById('t0').value, window.__inp[0]]")
        if got[0] != want:
            out.append('algebra keys: the keys %s leave %r in the box, expected %r' % (' '.join(keys), got[0], want))
        if got[1] - before != taken:
            out.append('algebra keys: the keys %s fired %d input events, expected %d' % (' '.join(keys), got[1] - before, taken))
    if reqs or await page.evaluate("window.__mfg.length + window.__store"):
        out.append('algebra keys: the keypad sent a request, called analytics or wrote to storage')
    await ctx.close()
    # Without the option: no algebra key, none through the handle, and the minus still types into an empty box only.
    ctx, page, _ = await open_page(browser, 390, 844, True, 1, fault, minus=True)
    got = await page.evaluate("""() => { const t = document.getElementById('t0'); __kp.select(0); __kp.press('5');
        return [document.querySelectorAll('.maffs-keypad-key[data-act="alg"]').length, __kp.press('x'), __kp.type('alg', '('), __kp.press('-'), t.value]; }""")
    if got != [0, False, False, False, '5']:
        out.append('a mount without {keys: {algebra: true}} has algebra keys or types them, or its minus typed after a digit: %r' % got)
    await ctx.close()
    return out


async def mouse_check(browser, w, h, fault=None):
    at = 'mouse %dx%d' % (w, h)
    out = []
    ctx, page, _ = await open_page(browser, w, h, False, 2, fault)
    s = await page.evaluate(STATE_JS)
    if s['shown'] or s['keys']:
        out.append('%s: keys are drawn with a mouse' % at)
    if any(s['ro']) or s['im'] != ['decimal', 'decimal'] or any(s['marked']):
        out.append('%s: the boxes are not ordinary inputs (readOnly %r, inputmode %r, marked %r)' % (at, s['ro'], s['im'], s['marked']))
    await page.click('#t1')
    await page.keyboard.type('4.5')
    v = await page.evaluate("[document.activeElement.id, [...document.querySelectorAll('.row input')].map(t => t.value)]")
    if v != ['t1', ['', '4.5']]:
        out.append('%s: a click and typing did not reach the box as an ordinary input: %r' % (at, v))
    await ctx.close()
    return out


FOCUS_FAULTS = [
    ("the cursor put in a box on touch", 'src', "if (opts.focus === false || enabled() || document.hidden) return false;", "if (opts.focus === false || document.hidden) return false;"),
    ("the cursor taken from a box being typed in", 'src', "if (typingElsewhere() || ", "if ("),
    ("the page scrolled to the box", 'src', "t.focus({ preventScroll: true });", "t.focus();"),
    ("MaffsKeypad.focusBox on touch", 'src', "if (window.matchMedia && window.matchMedia(CONFIG.query).matches) return;\n", ""),
    ("MaffsKeypad.focusBox taking the cursor", 'src', "if (a && a !== t && a !== document.body && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)) return;\n", ""),
    ("a box that holds text focused", 'src', "t.disabled || orig[targets.indexOf(t)].readOnly || t.value !== '' || t.hidden", "t.disabled || orig[targets.indexOf(t)].readOnly || t.hidden"),
]


async def frames(page, n=4):
    await page.evaluate("n => new Promise(r => { let k = 0; (function f() { if (++k >= n) r(); else requestAnimationFrame(f); })(); })", n)


async def focus_check(browser, fault=None):
    out = []
    # The mount over the page's own boxes, mouse: the first box has the cursor, and a box far below the fold did not scroll the page.
    ctx, page, _ = await open_page(browser, 1280, 720, False, 2, fault, spacer=2400)
    await frames(page)
    v = await page.evaluate("[document.activeElement && document.activeElement.id, scrollY]")
    if v[0] != 't0':
        out.append('focus mouse: the first box has no cursor after the step is mounted (%r)' % (v,))
    if v[1] != 0:
        out.append('focus mouse: the page scrolled to %d when the cursor was put in the box (preventScroll)' % v[1])
    # Hidden until shown; disabled; read-only; already holding text; another input being typed in; {focus: false}.
    r = await page.evaluate("""async () => {
      const f = n => new Promise(r => { let k = 0; (function g() { if (++k >= n) r(); else requestAnimationFrame(g); })(); });
      const host = document.createElement('div'); document.body.prepend(host);
      const mk = (attrs, hidden) => { const i = document.createElement('input'); i.type = 'text'; Object.assign(i, attrs);
        const w = document.createElement('div'); if (hidden) w.style.display = 'none'; w.appendChild(i); host.appendChild(w); return [i, w]; };
      const out = {};
      document.activeElement.blur();
      const [a, aw] = mk({}, true); MaffsKeypad.mount(null, { targets: [a], enabled: () => false });
      await f(6); out.hiddenBefore = document.activeElement === a; aw.style.display = ''; await f(8); out.hiddenAfter = document.activeElement === a;
      document.activeElement.blur();
      const [b] = mk({ disabled: true }); MaffsKeypad.mount(null, { targets: [b], enabled: () => false }); await f(6); out.disabled = document.activeElement === b;
      const [c] = mk({ readOnly: true }); MaffsKeypad.mount(null, { targets: [c], enabled: () => false }); await f(6); out.readonly = document.activeElement === c;
      const [d] = mk({ value: '12' }); MaffsKeypad.mount(null, { targets: [d], enabled: () => false }); await f(6); out.filled = document.activeElement === d;
      const [e] = mk({}); e.focus(); const [g] = mk({}); MaffsKeypad.mount(null, { targets: [g], enabled: () => false }); await f(6);
      out.stolen = document.activeElement !== e; e.blur();
      const [h] = mk({}); MaffsKeypad.mount(null, { targets: [h], enabled: () => false, focus: false }); await f(6); out.optout = document.activeElement === h;
      document.activeElement.blur();
      const [m] = mk({}); MaffsKeypad.focusBox(m); await f(6); out.fb = document.activeElement === m; m.blur();
      const [m2] = mk({ value: '3' }); MaffsKeypad.focusBox(m2); await f(6); out.fbFilled = document.activeElement === m2;
      const [m3] = mk({}); m3.focus(); const [m4] = mk({}); MaffsKeypad.focusBox(m4); await f(6); out.fbStolen = document.activeElement !== m3; m3.blur();
      const [k] = mk({}); k.addEventListener('focus', () => { out.touch = true; }); out.touch = false;
      MaffsKeypad.mount(null, { targets: [k], enabled: () => true }); await f(6);
      return out; }""")
    if r['hiddenBefore'] or not r['hiddenAfter']:
        out.append('focus: a box hidden when mounted must get the cursor when shown, and not before (%r)' % r)
    if not r['fb']:
        out.append('focus: MaffsKeypad.focusBox did not put the cursor in a plain box (%r)' % r)
    for key, what in (('fbFilled', 'focusBox: a box already holding text'), ('fbStolen', 'focusBox: a box the student was typing in')):
        if r[key]:
            out.append('focus: the cursor was put in / taken for %s' % what)
    for key, what in (('disabled', 'a disabled box'), ('readonly', 'a read-only box'), ('filled', 'a box already holding text'),
                      ('stolen', 'a box the student was typing in'), ('optout', '{focus: false}'), ('touch', 'a touch screen')):
        if r[key]:
            out.append('focus: the cursor was put in / taken for %s' % what)
    await ctx.close()
    ctx, page, _ = await open_page(browser, 390, 844, True, 2, fault)
    await page.evaluate("(() => { const i = document.createElement('input'); i.type = 'text'; document.body.prepend(i); MaffsKeypad.focusBox(i); })()")   # a page's own box, no keypad on it
    await frames(page)
    v = await page.evaluate("[document.activeElement && document.activeElement.tagName]")
    if v[0] in ('INPUT', 'TEXTAREA'):
        out.append('focus touch: a box has the cursor on a touch screen (the keyboard would open)')
    await ctx.close()
    return out


async def run(shots):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    fails = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for w, h in TOUCH:
            for n in COUNTS:
                fails.extend(await touch_check(browser, w, h, n, shots=shots))
            fails.extend(await fold_check(browser, w, h))
        fails.extend(await minus_check(browser))
        fails.extend(await fraction_check(browser))
        fails.extend(await boxes_check(browser))
        fails.extend(await algebra_check(browser))
        report = []
        fails.extend(await fraction_fit(browser, shots, report))
        for line in report:
            print('  ' + line)
        for w, h in MOUSE:
            fails.extend(await mouse_check(browser, w, h))
        fails.extend(await clock_check(browser))
        fails.extend(await focus_check(browser))
        for fault in FOCUS_FAULTS:
            caught = await focus_check(browser, fault)
            print('  fault %-34s %s' % (fault[0], ('caught (%s)' % caught[0][:100]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        for fault in CLOCK_FAULTS:
            caught = await clock_check(browser, fault)
            print('  fault %-34s %s' % (fault[0], ('caught (%s)' % caught[0][:80]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        for fault in FAULTS:
            caught = []
            for n in (1, 2):
                caught.extend(await touch_check(browser, 320, 568, n, fault))
            caught.extend(await mouse_check(browser, 1280, 720, fault))
            print('  fault %-34s %s' % (fault[0], ('caught (%s)' % caught[0][:80]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        for fault in KEY_FAULTS:
            caught = (await minus_check(browser, fault)) + (await fraction_check(browser, fault)) + (await algebra_check(browser, fault))
            print('  fault %-34s %s' % (fault[0], ('caught (%s)' % caught[0][:80]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        for fault in ALGEBRA_FAULTS:
            caught = await algebra_check(browser, fault)
            print('  fault %-34s %s' % (fault[0], ('caught (%s)' % caught[0][:110]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        for fault in BOX_FAULTS:
            caught = (await boxes_check(browser, fault)) + (await minus_check(browser, fault)) + (await touch_check(browser, 320, 568, 1, fault))
            print('  fault %-34s %s' % (fault[0], ('caught (%s)' % caught[0][:110]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        await browser.close()
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--shots', help='save screenshots of the 4-box page at each phone width here')
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    if args.shots:
        os.makedirs(args.shots, exist_ok=True)
    fails = asyncio.run(run(args.shots))
    for f in fails:
        print('FAIL    ' + f)
    if fails:
        print('\nFAILED: %d problem(s)' % len(fails))
        return 1
    print('PASS: MaffsKeypad on touch phones at %s with %s boxes (read-only, inputmode none, never focused, '
          'one box marked, keys to the active box only, DEL and C on it alone, 12-character limit, keys 48px, '
          'no sideways scroll, box and keys in view together); the minus key; the fraction key (typing rules, read by '
          'MaffsAnswer.fraction(), its place and sizes at 375x667 and 320x568, normal and Aa); over fraction boxes no point key, '
          'no hole, the minus as "-" typed, the "/" key splitting a bottomOptional group and none over boxes that cannot split, the tag off the fraction line; ordinary inputs with a mouse; '
          'nothing sent; the ghost-click window with the wall clock stepped; %d planted faults caught'
          % ('/'.join(str(w) for w, _ in TOUCH), '/'.join(str(n) for n in COUNTS), len(FAULTS) + len(CLOCK_FAULTS) + len(KEY_FAULTS) + len(BOX_FAULTS) + len(ALGEBRA_FAULTS) + len(FOCUS_FAULTS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
