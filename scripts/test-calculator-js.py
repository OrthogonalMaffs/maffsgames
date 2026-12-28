#!/usr/bin/env python3
"""Self-tests for schools/assets/calculator.js (MaffsCalc, the shared on-screen calculator, canon §4.4).

Runs the real file in Chromium, with theme.css for its styles, and checks:
  Engine    arithmetic, order of operations (× and ÷ before + and −, left to right), x², √ (which
            opens a bracket, like a Casio), brackets (missing closing ones closed on =, extra ones an
            error), unary minus (−3² = −9), implicit multiplication (2(3), 2√(9)), which binds tighter
            than × and ÷ as on a current Casio (267 ÷ 2π = 42.49..., 6 ÷ 2(1 + 2) = 1; CALC-IMPLIED-MULT,
            two planted faults must fail), and every error a calculator shows as "Error": divide by 0, √ of
            a negative, 1.2.3, a trailing operator.
  Display   10 significant figures with trailing zeros dropped: 0.1 + 0.2 shows 0.3, never
            0.30000000000000004; 1 ÷ 3 shows 0.3333333333; large and tiny values as a×10^n.
  Keys      sequences pressed on the real buttons: =, then an operator carries the answer on as
            "Ans", a digit starts afresh; DEL and C; √ deletes as one key; after an Error an
            operator starts afresh.
  Keyboard  typed keys drive it only while focus is inside the panel; typing in a page's own input
            never reaches it; Enter on a focused key presses that key, not =.
  Toggle    the panel starts closed, opens and closes, aria-expanded follows; Escape closes it.
  Privacy   nothing leaves the page: no request, no analytics call (window.mfg, gtag), no storage.
  Fit       at 320, 375 and 390px (a game card's padding around it): no key under 44x44px, the panel
            inside its card, the page never scrolls sideways.
  Dock      a game column 720px wide (a 688px card), mounted with {dock: card}: at 1280x720, 1366x768
            and 1920x1080 the open panel sits right of the card (never over it), inside the window,
            level with the card's top, keys at least 44px; opening and closing it never moves the card;
            scrolled 600px it stays in view (sticky). At 1240px it docks because the column makes room (below);
            at 1100px and 390px it does not dock: it opens in the flow under its toggle. Five planted faults
            (no dock, not sticky, over the column, docking below the breakpoint, never docking) must each fail.
  Column    (CALC-DOCK-COLUMN, 24 Nov 2026; canon §4.4 "The column makes room") a 1000px column shown after mount
  makes     at 1470px is capped before the panel opens, and docks; opening and closing leave the column's width
  room      unchanged; resized to 1920px the cap is gone (1000px again); a 720px column at 1366px is never capped
            and docks; a 1000px column at 1100px, where the cap would fall under DOCK.colMin, is left alone and the
            panel stays in the flow. Two planted faults (the cap below colMin, the cap set on opening) must each fail.
            A sibling mount outside the card at 1280, 1920 and 2560px has exactly the configured gap,
            remains inside the viewport without sideways scroll, and follows resize. The old percentage-left
            rule is planted and must fail this case.
  Scientific (contract SCI-CALC, 9 Oct 2026) the engine's ^ (right-associative, tighter than a minus on its
            left), ln, log, e^, trig and its inverses in DEG and RAD, π and e, each exact to 10 s.f., and the
            errors (ln 0, log of a negative, sin⁻¹ 2, tan 90 in DEG); two planted engine faults (a
            left-associative ^, no tan 90 guard) must each fail. mount() without {keys} renders exactly
            the basic key set; mount(el, {keys: 'scientific'}) adds the scientific block, fits a touch phone
            at 320, 390 and 412px (48px keys, nothing sideways), and its DEG/RAD key switches the mode shown
            in the display and used by sin.
  Answer    (Jon, 4 Oct 2026) mounted with {answer: input}, on a touch phone (390x844 and 320x568), in
  target    Chromium AND WebKit: the answer box is read-only with inputmode="none"; a tap on it never
            focuses it (no system keyboard) and opens the keypad on it, marked by a heavier border and a
            "typing here" tag; the operators, brackets, x², √ and = are disabled, digits, the point, DEL
            and C type into the answer; a tap on the calculator display selects it (operators back, the
            answer untouched); the Calculator button moves into the panel as a close key; keys 48px tall,
            44px wide at least. With a mouse (1280x720, and 390px) nothing changes: the answer box is an
            ordinary input. Eight planted faults (Chromium) must each fail. WebKit cannot show a system
            keyboard either: what it confirms is the attributes and the focus behaviour, not the keyboard.
  Toggle    (PIES-EXIT, 3 Nov 2026) both forms of the Calculator toggle. mount() without {toggle} gives the
  forms     markup it always had, character for character, at every size. mount(el, {toggle: 'icon'}) at phone
            widths (a touch phone at 320 and 390px, a mouse at 390 and 600px) is a 44x44 button showing a
            calculator icon, the word hidden but still its accessible name ("Calculator"), opening and closing
            the panel with aria-expanded following; at 601px and on a 1280x720 laptop it is the full toggle,
            the word and no icon, the same size as an unopted toggle beside it. No sideways scroll. Three planted
            faults (never shrinks, loses its name, the icon above phone widths) must each fail.

    python scripts/test-calculator-js.py
"""
import asyncio
import os
import sys
import plant_common as pc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CALC_JS = os.path.join(ROOT, 'schools', 'assets', 'calculator.js')
ANALYTICS_JS = os.path.join(ROOT, 'schools', 'assets', 'analytics.js')
KEYPAD_JS = os.path.join(ROOT, 'schools', 'assets', 'keypad.js')   # MaffsCalc's answer mode composes MaffsKeypad
THEME_CSS = os.path.join(ROOT, 'schools', 'assets', 'theme.css')
# theme.css imports calculator.css (the calculator and keypad styles, SCI-CALC); the tests drop @import
# lines (no network), so they add it themselves.
CALC_CSS = os.path.join(ROOT, 'schools', 'assets', 'calculator.css')

# (expression, expected display). ASCII forms: * / - ^2 sqrt( are the keys × ÷ − x² √(.
CASES = [
    ('2+3', '5'), ('7-10', '−3'), ('6*7', '42'), ('7/2', '3.5'), ('0', '0'),
    ('2+3*4', '14'), ('2*3+4', '10'), ('20-6/3', '18'), ('8/4/2', '1'), ('10-4-3', '3'),
    ('(2+3)*4', '20'), ('2*(3+4)', '14'), ('((1+2)*(3+4))', '21'),
    ('5^2', '25'), ('5^2+12^2', '169'), ('2*3^2', '18'), ('(2*3)^2', '36'), ('3^2^2', '81'),
    ('-3^2', '−9'), ('(-3)^2', '9'), ('--4', '4'), ('2*-3', '−6'), ('-2+5', '3'),
    ('sqrt(169)', '13'), ('sqrt(5^2+12^2)', '13'), ('sqrt(2)', '1.414213562'), ('sqrt(0)', '0'),
    ('sqrt(25-9', '4'), ('sqrt(7.5^2-4.5^2)', '6'), ('2sqrt(9)', '6'), ('2(3)', '6'), ('(2)(3)', '6'),
    ('(1+2', '3'), ('((4', '4'),
    ('0.1+0.2', '0.3'), ('1/3', '0.3333333333'), ('2/3', '0.6666666667'), ('0.1*3', '0.3'),
    ('1.1^2', '1.21'), ('sqrt(40)', '6.32455532'), ('1/3*3', '1'), ('.5+.5', '1'), ('5.+1', '6'),
    ('9999999999', '9999999999'), ('123456789*1000', '1.23456789×10^11'), ('99999999999*10', '1×10^12'),
    ('10^2^2^2^2', '1×10^16'), ('1/1000000000', '1×10^−9'), ('0.000001', '0.000001'), ('-10^2^2^2^2', '−1×10^16'),
    ('1-1', '0'), ('-0', '0'),
    # errors
    ('1/0', 'Error'), ('5/(3-3)', 'Error'), ('sqrt(-4)', 'Error'), ('1.2.3', 'Error'), ('3+', 'Error'),
    ('*3', 'Error'), ('(1+2))', 'Error'), (')(', 'Error'), ('', 'Error'), ('()', 'Error'), ('sqrt()', 'Error'),
    ('^2', 'Error'), ('.', 'Error'),
    # Implied multiplication binds tighter than × and ÷, as on a current Casio (canon §0.3 SR-28; contract
    # CALC-IMPLIED-MULT, 20 Nov 2026); explicit × and ÷ stay left to right.
    ('267/2pi', '42.49436981'), ('6/2(1+2)', '1'), ('1/2sqrt(4)', '0.25'), ('10/2pi^2', '0.5066059182'),
    ('2pi/4', '1.570796327'), ('8/2(2)', '2'), ('6/2*3', '9'), ('2-3', '−1'), ('-2(3)', '−6'),
    ('2(3)^2', '18'), ('1/0pi', 'Error'),
]
# Planted engine faults (CALC-IMPLIED-MULT): each must make a CASES case fail.
IMPLIED_PLANTS = [
    ('the old flat term()',
     '    function term() {\n      var v = implied();\n      for (;;) {\n        var c = peek();\n'
     '        if (c === MUL) { i++; v = v * implied(); }\n'
     '        else if (c === DIV) { i++; var d = implied(); if (d === 0) fail(); v = v / d; }\n',
     '    function term() {\n      var v = unary();\n      for (;;) {\n        var c = peek();\n'
     '        if (c === MUL) { i++; v = v * unary(); }\n'
     '        else if (c === DIV) { i++; var d = unary(); if (d === 0) fail(); v = v / d; }\n'
     '        else if (startsValue(c)) { v = v * unary(); }\n'),
    ('an implied factor taking a leading minus', 'while (startsValue(peek())) v = v * power();',
     'while (startsValue(peek()) || peek() === MINUS) v = v * unary();'),
]

# (expression, angle mode, expected display): the scientific engine (contract SCI-CALC). ASCII: ^ is xʸ,
# asin( is sin⁻¹(, pi is π.
SCI_CASES = [
    ('1.05^10', 'deg', '1.628894627'), ('2^3^2', 'deg', '512'), ('-2^2', 'deg', '−4'), ('2^-1', 'deg', '0.5'),
    ('ln(e)', 'deg', '1'), ('log(1000)', 'deg', '3'), ('e^(ln(5))', 'deg', '5'), ('2pi', 'deg', '6.283185307'),
    ('3e^(1)', 'deg', '8.154845485'), ('sin(30)', 'deg', '0.5'), ('tan(45)', 'deg', '1'), ('asin(0.5)', 'deg', '30'),
    ('cos(180)', 'deg', '−1'), ('sin(180)', 'deg', '0'), ('acos(0)', 'deg', '90'), ('atan(1)', 'deg', '45'),
    ('sin(pi/6)', 'rad', '0.5'), ('asin(1)', 'rad', '1.570796327'), ('2^25', 'deg', '33554432'),
    ('ln(0)', 'deg', 'Error'), ('log(-1)', 'deg', 'Error'), ('asin(2)', 'deg', 'Error'), ('tan(90)', 'deg', 'Error'),
    ('tan(270)', 'deg', 'Error'), ('tan(pi/2)', 'rad', 'Error'), ('0^-1', 'deg', 'Error'), ('(-8)^(1/3)', 'deg', 'Error'),
]
# The basic panel, label for label, as it was before the scientific keys: mount() without {keys} must not change.
BASIC_LABELS = ['C', 'DEL', '(', ')', '÷', '7', '8', '9', '√', '×', '4', '5', '6', 'x²', '−',
                '1', '2', '3', '.', '+', '0', '=']
# Planted engine faults: each must make a SCI_CASES case fail.
SCI_PLANTS = [
    ('a left-associative ^', 'v = Math.pow(v, unary());',
     'v = Math.pow(v, primary()); while (peek() === POW) { i++; v = Math.pow(v, primary()); }'),
    ('no tan 90 guard', 'return k % 2 ? NaN : 0;', 'return Math.tan(x * Math.PI / 180);'),
]

# Sequences of button labels, and what the screen shows after them: [expression line, result line].
SEQS = [
    (['1', '2', '+', '5', '='], ['12+5 =', '17']),
    (['5', 'x²', '+', '1', '2', 'x²', '='], ['5²+12² =', '169']),
    (['√', '1', '6', '9', '='], ['√(169 =', '13']),
    (['√', '1', '6', '9', ')', '='], ['√(169) =', '13']),
    (['1', '÷', '3', '=', '×', '3', '='], ['Ans×3 =', '1']),          # Ans keeps full precision
    (['2', '+', '2', '=', '7'], ['7', '']),                              # a digit after = starts afresh
    (['2', '+', '2', '=', 'x²', '='], ['Ans² =', '16']),
    (['1', '2', '3', 'DEL', '='], ['12 =', '12']),
    (['√', 'DEL', '4', '='], ['4 =', '4']),                              # √( deletes as one key
    (['9', '9', 'C'], [' ', '0']),
    (['1', '÷', '0', '='], ['1÷0 =', 'Error']),
    (['1', '÷', '0', '=', '+', '2', '='], ['+2 =', '2']),                # after an Error, no Ans
    (['0', '.', '1', '+', '0', '.', '2', '='], ['0.1+0.2 =', '0.3']),
    (['(', '2', '+', '3', ')', '×', '4', '='], ['(2+3)×4 =', '20']),
    (['−', '3', 'x²', '='], ['−3² =', '−9']),
    (['3', '+', '4', '=', 'DEL', '='], ['3+4 =', '7']),
]

PAGE = """<!doctype html><html data-theme="light"><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0}.container{max-width:720px;width:100%;padding:.6rem;box-sizing:border-box}
.qcard{border:1px solid #ccc;border-radius:14px;padding:.75rem .7rem;box-sizing:border-box}*{box-sizing:border-box}</style></head>
<body><div class="container"><div class="qcard" id="card"><input id="answer" type="text"><div id="calc"></div></div></div></body></html>"""


# A game column like Just Pythag It, Bruv's: 720px wide with 1rem padding, so a 688px card.
DOCK_PAGE = """<!doctype html><html data-theme="light"><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>*{box-sizing:border-box}body{margin:0;display:flex;flex-direction:column;align-items:center}
.container{max-width:720px;width:100%;padding:1rem}.qcard{border:1px solid #ccc;border-radius:14px;padding:1rem;
display:flex;flex-direction:column;gap:.6rem;min-height:1600px}</style></head>
<body><div class="container"><div class="qcard" id="card"><input id="answer" type="text"><div id="calc"></div></div></div></body></html>"""

# 1240: the room is 6px short, so the column makes room (720 -> 708px) and the panel docks (CALC-DOCK-COLUMN, 24 Nov 2026).
# 1100: the cap would fall under DOCK.colMin (640px), so the column is left alone and the panel stays in the flow.
DOCK_SIZES = [(1280, 720, True), (1366, 768, True), (1920, 1080, True), (1240, 800, True), (1100, 800, False),
              (390, 844, False)]

DOCK_FAULTS = [
    ("no dock (the panel stays in the flow)", "style", ".maffs-calc.docked .maffs-calc-rail{position:static!important}"),
    ("not sticky", "style", ".maffs-calc.docked .maffs-calc-panel{position:static!important}"),
    ("docked over the game column", "style", ".maffs-calc.docked .maffs-calc-rail{left:40%!important}"),
    ("docks below the breakpoint", "script", "MaffsCalc.DOCK.min = 100;"),
    ("never docks", "script", "MaffsCalc.DOCK.min = 5000;"),
]

DOCK_JS = """() => { const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
  const card = document.getElementById('card'), keys = [...document.querySelectorAll('.maffs-calc-key')].map(k => k.getBoundingClientRect());
  return { card: R(card), panel: R(document.querySelector('.maffs-calc-panel')), toggle: R(document.querySelector('.maffs-calc-toggle')),
    docked: __calc.isDocked(), open: __calc.isOpen(), cw: document.documentElement.clientWidth,
    sw: document.documentElement.scrollWidth, vh: innerHeight,
    key: [Math.min(...keys.map(k => k.width)), Math.min(...keys.map(k => k.height))] }; }"""


async def dock_check(browser, css, w, h, want, fault=None):
    """Failures for one window size (with a fault patched in, if given)."""
    out, at = [], '%dx%d' % (w, h)
    ctx = await browser.new_context(viewport={'width': w, 'height': h})
    await ctx.route('**/*', lambda r: r.abort())
    page = await ctx.new_page()
    await page.set_content(DOCK_PAGE)
    await page.add_style_tag(content=css)
    await page.add_script_tag(path=KEYPAD_JS)
    await page.add_script_tag(path=CALC_JS)
    if fault and fault[1] == 'style':
        await page.add_style_tag(content=fault[2])
    if fault and fault[1] == 'script':
        await page.evaluate(fault[2])
    await page.evaluate("window.__calc = MaffsCalc.mount(document.getElementById('calc'), {dock: document.getElementById('card')})")
    before = await page.evaluate(DOCK_JS)
    await page.evaluate("document.querySelector('.maffs-calc-toggle').click()")   # a click that does not scroll
    m = await page.evaluate(DOCK_JS)
    if m['docked'] != want:
        out.append('%s: docked=%s, expected %s' % (at, m['docked'], want))
    if any(abs(a - b) > 0.5 for a, b in zip(before['card'], m['card'])):
        out.append('%s: opening the calculator moved or resized the card: %r -> %r' % (at, before['card'], m['card']))
    if m['sw'] > m['cw']:
        out.append('%s: the page is %dpx wide in a %dpx window' % (at, m['sw'], m['cw']))
    if m['key'][0] < 44 or m['key'][1] < 44:
        out.append('%s: a key is %.1f x %.1f px, under 44' % (at, m['key'][0], m['key'][1]))
    if want:
        P, C = m['panel'], m['card']
        if P[0] < C[2] + 4:
            out.append('%s: the docked panel starts at x=%.0f, over or touching the card (right edge %.0f)' % (at, P[0], C[2]))
        if P[2] > m['cw']:
            out.append('%s: the docked panel ends at x=%.0f, past the window (%d)' % (at, P[2], m['cw']))
        if abs(P[1] - C[1]) > 2:
            out.append('%s: the docked panel top %.0f is not level with the card top %.0f' % (at, P[1], C[1]))
        await page.evaluate("window.scrollTo(0, 600)")
        s2 = await page.evaluate(DOCK_JS)
        if not (0 <= s2['panel'][1] <= 40 and s2['panel'][3] <= s2['vh']):
            out.append('%s: scrolled 600px, the panel is at y=%.0f..%.0f, not held in view' % (at, s2['panel'][1], s2['panel'][3]))
        await page.evaluate("window.scrollTo(0, 0)")
    else:
        if m['panel'][1] < m['toggle'][3] - 0.5 or m['panel'][0] < m['card'][0] or m['panel'][2] > m['card'][2]:
            out.append('%s: undocked, the panel is not in the flow under its toggle, inside the card' % at)
    await page.evaluate("document.querySelector('.maffs-calc-toggle').click()")
    m3 = await page.evaluate(DOCK_JS)
    if m3['open'] or any(abs(a - b) > 0.5 for a, b in zip(before['card'], m3['card'])):
        out.append('%s: closing did not close the panel, or moved the card' % at)
    await ctx.close()
    return out


OUTSIDE_DOCK_PAGE = DOCK_PAGE.replace('.container{', '.container{position:relative;border:3px solid transparent;').replace(
    '<div id="calc"></div></div></div>', '</div><div id="calc"></div></div>')
OUTSIDE_DOCK_FAULT = ('old percentage left',
                      "rail.style.left = (toPage(host.getBoundingClientRect().right - rail.getBoundingClientRect().left) + D.gap) + 'px';",
                      "rail.style.left = 'calc(100% + ' + D.gap + 'px)';")


async def outside_dock_check(browser, css, fault=None):
    """A positioned ancestor contains the rail while its dock card is a sibling of the mount."""
    out = []
    ctx = await browser.new_context(viewport={'width': 1280, 'height': 720})
    await ctx.route('**/*', lambda r: r.abort())
    page = await ctx.new_page()
    await page.set_content(OUTSIDE_DOCK_PAGE)
    await page.add_style_tag(content=css)
    await page.add_script_tag(path=KEYPAD_JS)
    script = open(CALC_JS, encoding='utf-8').read()
    if fault:
        script = pc.apply_plant(script, fault[1], fault[2], name=fault[0])
    await page.add_script_tag(content=script)
    await page.evaluate("window.__calc = MaffsCalc.mount(document.getElementById('calc'), {dock: document.getElementById('card')}); __calc.open()")
    for w, h in [(1280, 720), (1920, 1080), (2560, 1440)]:
        await page.set_viewport_size({'width': w, 'height': h})
        await page.wait_for_timeout(150)   # the component's existing 100ms resize debounce
        m = await page.evaluate(DOCK_JS)
        gap = await page.evaluate('MaffsCalc.DOCK.gap')
        at = 'outside card %dx%d' % (w, h)
        if not m['docked'] or abs(m['panel'][0] - m['card'][2] - gap) > 1:
            out.append('%s: panel left %.1f, expected card right %.1f + gap %s' % (at, m['panel'][0], m['card'][2], gap))
        if m['panel'][2] > m['cw'] or m['sw'] > m['cw']:
            out.append('%s: panel right %.1f, page width %s, viewport %s' % (at, m['panel'][2], m['sw'], m['cw']))
    await ctx.close()
    return out


# The column makes room (canon §4.4, contract CALC-DOCK-COLUMN, 24 Nov 2026). A game column of `col` px (DOCK_PAGE's,
# 1rem padding), optionally hidden at mount and shown later, as a game's question screen is.
COLUMN_JS = """() => { const c = document.querySelector('.container'), r = e => e.getBoundingClientRect();
  return { cap: c.style.maxWidth, colW: r(c).width, card: [r(document.getElementById('card')).left, r(document.getElementById('card')).right],
    panel: [r(document.querySelector('.maffs-calc-panel')).left, r(document.querySelector('.maffs-calc-panel')).right],
    docked: __calc.isDocked(), cw: document.documentElement.clientWidth }; }"""

COLUMN_FAULTS = [
    ("the cap applied below DOCK.colMin", "if (w < D.colMin) return;", "if (false) return;"),
    ("the cap set on opening, not at layout", "if (host && layout) makeRoom(D);", "if (host && !layout) makeRoom(D);"),
]


async def column_check(browser, css, fault=None):
    """The five column cases; failures (with a fault planted in calculator.js, if given)."""
    out = []
    script = open(CALC_JS, encoding='utf-8').read()
    if fault:
        script = pc.apply_plant(script, fault[1], fault[2], name=fault[0])

    async def page_at(w, h, col, hidden=False):
        ctx = await browser.new_context(viewport={'width': w, 'height': h})
        await ctx.route('**/*', lambda r: r.abort())
        page = await ctx.new_page()
        html = DOCK_PAGE.replace('max-width:720px', 'max-width:%dpx' % col)
        if hidden:
            html = html.replace('<div class="container">', '<div class="container" id="screen" style="display:none">')
        await page.set_content(html)
        await page.add_style_tag(content=css)
        await page.add_script_tag(path=KEYPAD_JS)
        await page.add_script_tag(content=script)
        await page.evaluate("window.__calc = MaffsCalc.mount(document.getElementById('calc'), {dock: document.getElementById('card')})")
        if hidden:
            await page.evaluate("document.getElementById('screen').style.display = ''")
        await page.wait_for_timeout(150)     # the ResizeObserver's frame
        return ctx, page

    async def opened(page):
        await page.evaluate("document.querySelector('.maffs-calc-toggle').click()")
        await page.wait_for_timeout(150)
        return await page.evaluate(COLUMN_JS)

    # 1. A 1000px column at 1470px, shown after mount as a question screen is: capped before opening, and docks.
    ctx, page = await page_at(1470, 900, 1000, hidden=True)
    m0 = await page.evaluate(COLUMN_JS)
    m1 = await opened(page)
    if not m0['cap'] or not m1['docked'] or m1['panel'][0] < m1['card'][1] or m1['panel'][1] > m1['cw']:
        out.append('1000px column at 1470: cap %r before opening, docked=%s, panel %r, card right %.0f' %
                   (m0['cap'], m1['docked'], m1['panel'], m1['card'][1]))
    # 4. Opening and closing leave the column's width unchanged.
    await page.evaluate("document.querySelector('.maffs-calc-toggle').click()")
    await page.wait_for_timeout(150)
    m2 = await page.evaluate(COLUMN_JS)
    if abs(m0['colW'] - m1['colW']) > 0.5 or abs(m0['colW'] - m2['colW']) > 0.5:
        out.append('1000px column at 1470: column %.1fpx before opening, %.1f open, %.1f closed' % (m0['colW'], m1['colW'], m2['colW']))
    # 5. A resize from 1470 to 1920px removes the cap (the 1000px column fits beside the panel there).
    await page.set_viewport_size({'width': 1920, 'height': 1080})
    await page.wait_for_timeout(250)
    m3 = await page.evaluate(COLUMN_JS)
    if m3['cap'] or abs(m3['colW'] - 1000) > 0.5 or not m3['docked']:
        out.append('1000px column, resized 1470 -> 1920: cap %r, column %.1fpx, docked=%s (want no cap, 1000px, docked)' %
                   (m3['cap'], m3['colW'], m3['docked']))
    await ctx.close()
    # 2. A 720px column at 1366px: room enough, never capped, docks.
    ctx, page = await page_at(1366, 768, 720)
    m = await opened(page)
    if m['cap'] or abs(m['colW'] - 720) > 0.5 or not m['docked']:
        out.append('720px column at 1366: cap %r, column %.1fpx, docked=%s (want no cap, 720px, docked)' % (m['cap'], m['colW'], m['docked']))
    await ctx.close()
    # 3. A 1000px column at 1100px: the cap would be under 640px, so the column is left alone and the panel in the flow.
    ctx, page = await page_at(1100, 800, 1000)
    m = await opened(page)
    if m['cap'] or m['docked']:
        out.append('1000px column at 1100: cap %r, docked=%s (want the column left alone, the panel in the flow)' % (m['cap'], m['docked']))
    await ctx.close()
    return out


# The shared game column (GAME-WIDTH PR 5; Project Claude, 23 Dec 2026): a page with data-game-width on <html> and no max-width
# of its own on .container takes theme.css's column, min(1100px, 100%), which is not a pixel length. The column still makes room
# for the dock, so the card and the panel sit side by side within the shared outer width (a 1rem-padded column of 834px at 1366px:
# a 802px card, wider than the 728px card of the old 760px column; 748px at 1280px, a 716px card, as the 760px column gave).
SHARED_FAULTS = [
    ("the shared column not recognised as the column", "var sharedColumn = document.documentElement.hasAttribute('data-game-width');",
     "var sharedColumn = false;"),
    # The dock host is the column itself (Expected Damage docks on its whole screen): the walk must start at the host.
    ("the column walk starts at the host's parent", "for (var n = host; n && n !== document.body", "for (var n = host.parentElement; n && n !== document.body"),
]
SHARED_HOST_CASES = [(1366, 768), (1440, 900), (1280, 720)]
# (window width, height, the column's expected width, or None for the uncapped 1100px)
SHARED_CASES = [(1366, 768, 834), (1440, 900, 908), (1920, 1080, None), (1280, 720, 748)]


async def shared_column_check(browser, css, fault=None):
    """The shared-column cases; failures (with a fault planted in calculator.js, if given)."""
    out = []
    script = open(CALC_JS, encoding='utf-8').read()
    if fault:
        script = pc.apply_plant(script, fault[1], fault[2], name=fault[0])
    html = DOCK_PAGE.replace('<html data-theme="light">', '<html data-theme="light" data-game-width>').replace('max-width:720px;', '')
    cases = [(w, h, want, False) for w, h, want in SHARED_CASES] + [(w, h, 'host', True) for w, h in SHARED_HOST_CASES]
    for w, h, want, host_col in cases:
        ctx = await browser.new_context(viewport={'width': w, 'height': h})
        await ctx.route('**/*', lambda r: r.abort())
        page = await ctx.new_page()
        await page.set_content(html)
        await page.add_style_tag(content=css)
        await page.add_script_tag(path=KEYPAD_JS)
        await page.add_script_tag(content=script)
        dockel = "document.querySelector('.container')" if host_col else "document.getElementById('card')"
        await page.evaluate("window.__calc = MaffsCalc.mount(document.getElementById('calc'), {dock: %s})" % dockel)
        await page.wait_for_timeout(150)
        await page.evaluate("document.querySelector('.maffs-calc-toggle').click()")
        await page.wait_for_timeout(150)
        m = await page.evaluate(COLUMN_JS)
        at = 'shared column%s at %d' % (' (the column is the dock host)' if host_col else '', w)
        if not m['docked']:
            out.append('%s: the panel did not dock (column %.1fpx, cap %r)' % (at, m['colW'], m['cap']))
        elif m['panel'][0] < m['card'][1] or m['panel'][1] > m['cw']:
            out.append('%s: the panel %r is over the card (right %.0f) or past the window %d' % (at, m['panel'], m['card'][1], m['cw']))
        if host_col:
            if not m['cap']:
                out.append('%s: the column was not narrowed (cap %r)' % (at, m['cap']))
        elif want is None:
            if m['cap'] or abs(m['colW'] - 1100) > 0.5:
                out.append('%s: cap %r, column %.1fpx (want no cap, 1100px)' % (at, m['cap'], m['colW']))
        elif abs(m['colW'] - want) > 1:
            out.append('%s: column %.1fpx (want %dpx: 1100px less twice what the panel is short of)' % (at, m['colW'], want))
        if w >= 1366 and want and not host_col and m['card'][1] - m['card'][0] < 760:
            out.append('%s: the card is %.0fpx, under 760px' % (at, m['card'][1] - m['card'][0]))
        await ctx.close()
    return out


OPS = ['(', ')', '÷', '√', '×', 'x²', '−', '+', '=']
ANSWER_JS = """() => { const a = document.getElementById('answer'), c = __calc, vis = e => !!e && e.offsetParent !== null;
  const keys = [...document.querySelectorAll('.maffs-calc-key')].map(k => k.getBoundingClientRect());
  return { mode: c.answerMode(), ro: a.readOnly, im: a.getAttribute('inputmode'), focused: document.activeElement === a,
    open: c.isOpen(), target: c.target(), selected: a.classList.contains('maffs-calc-selected'),
    cue: vis(document.querySelector('.maffs-calc-cue-answer')), screenSel: document.querySelector('.maffs-calc-screen').classList.contains('maffs-calc-selected'),
    screenCue: vis(document.querySelector('.maffs-calc-screen .maffs-calc-cue')),
    disabled: [...document.querySelectorAll('.maffs-calc-key:disabled')].map(k => k.textContent),
    toggle: vis(document.querySelector('.maffs-calc-toggle')), close: vis(document.querySelector('.maffs-calc-close')),
    keyH: Math.min(...keys.map(r => r.height)), keyW: Math.min(...keys.map(r => r.width)),
    value: a.value, result: c.display().result }; }"""

ANSWER_FAULTS = [
    ("answer box writable", "MaffsCalc.ANSWER.readOnly = false;"),
    ("no inputmode none", "MaffsCalc.ANSWER.inputmode = false;"),
    ("a tap focuses the answer box", "MaffsCalc.ANSWER.blur = false;"),
    ("operators live while typing the answer", "MaffsCalc.ANSWER.disableOps = false;"),
    ("keys go to the calculator", "MaffsCalc.ANSWER.route = false;"),
    ("no 'typing here' cue", "MaffsCalc.ANSWER.cue = false;"),
    ("answer target with a mouse", "MaffsCalc.ANSWER.query = 'all';"),
    ("phone keys under 48px", "STYLE:.maffs-calc.compact .maffs-calc-key{min-height:40px!important}"),
]


async def answer_check(browser, css, w, h, touch, fault=None):
    """Failures for the answer target at one size, touch or mouse (with a fault patched in, if given)."""
    at = '%s %dx%d %s' % (browser.browser_type.name, w, h, 'touch' if touch else 'mouse')
    try:
        return await _answer_check(browser, css, w, h, touch, fault, at)
    except Exception as exc:              # a step that cannot happen (a key never shown) is a failure too
        return ['%s: broke: %s' % (at, str(exc).splitlines()[0])]


async def _answer_check(browser, css, w, h, touch, fault, at):
    out = []
    ctx = await browser.new_context(viewport={'width': w, 'height': h}, has_touch=touch, is_mobile=touch)
    await ctx.route('**/*', lambda r: r.abort())
    page = await ctx.new_page()
    page.set_default_timeout(5000)
    await page.set_content(PAGE)
    await page.add_style_tag(content=css)
    await page.add_script_tag(path=KEYPAD_JS)
    await page.add_script_tag(path=CALC_JS)
    if fault and fault[1].startswith('STYLE:'):
        await page.add_style_tag(content=fault[1][6:])
    elif fault:
        await page.evaluate(fault[1])
    await page.evaluate("window.__calc = MaffsCalc.mount(document.getElementById('calc'), {answer: document.getElementById('answer')})")
    a = await page.evaluate(ANSWER_JS)
    if not touch:
        if a['mode'] or a['ro'] or a['im'] is not None:
            out.append('%s: with a mouse the answer box changed (keypad mode %s, readOnly %s, inputmode %r)' % (at, a['mode'], a['ro'], a['im']))
        await page.click('#answer')
        await page.keyboard.type('12.5')
        b = await page.evaluate(ANSWER_JS)
        if not b['focused'] or b['value'] != '12.5' or b['open']:
            out.append('%s: with a mouse the answer box is not an ordinary input (focused %s, value %r, keypad opened %s)'
                       % (at, b['focused'], b['value'], b['open']))
        await ctx.close()
        return out
    if not (a['mode'] and a['ro'] and a['im'] == 'none'):
        out.append('%s: the answer box could open the system keyboard (keypad mode %s, readOnly %s, inputmode %r)' % (at, a['mode'], a['ro'], a['im']))
    await page.tap('#answer')
    a = await page.evaluate(ANSWER_JS)
    if a['focused']:
        out.append('%s: a tap focused the answer box' % at)
    if not a['open'] or a['target'] != 'answer':
        out.append('%s: a tap on the answer box did not open the keypad on it (open %s, target %r)' % (at, a['open'], a['target']))
    if not (a['selected'] and a['cue']) or a['screenSel'] or a['screenCue']:
        out.append('%s: the answer box is not the one marked (border %s, tag %s; display marked %s/%s)'
                   % (at, a['selected'], a['cue'], a['screenSel'], a['screenCue']))
    if a['disabled'] != OPS:
        out.append('%s: typing the answer, the disabled keys are %r, expected %r' % (at, a['disabled'], OPS))
    if a['toggle'] or not a['close']:
        out.append('%s: the Calculator button is not inside the panel (button %s, close key %s)' % (at, a['toggle'], a['close']))
    if a['keyH'] < 47.5 or a['keyW'] < 44:
        out.append('%s: the smallest key is %.1f x %.1f px (want 48 tall, 44 wide)' % (at, a['keyW'], a['keyH']))
    for k in ['1', '2', '.', '5', 'DEL', '7']:
        await page.tap('.maffs-calc-key[data-act="del"]' if k == 'DEL' else '.maffs-calc-key[data-val="%s"]' % k)
    a = await page.evaluate(ANSWER_JS)
    if a['value'] != '12.7' or a['result'] != '0':
        out.append('%s: 1 2 . 5 DEL 7 gave answer %r, calculator %r (expected 12.7, 0)' % (at, a['value'], a['result']))
    await page.tap('.maffs-calc-key[data-act="clear"]')
    if (await page.evaluate(ANSWER_JS))['value'] != '':
        out.append('%s: C did not clear the answer' % at)
    await page.tap('.maffs-calc-lines')
    a = await page.evaluate(ANSWER_JS)
    if a['target'] != 'calc' or a['disabled'] or not (a['screenSel'] and a['screenCue']) or a['selected'] or a['cue']:
        out.append('%s: a tap on the display did not select it (target %r, disabled %r)' % (at, a['target'], a['disabled']))
    for k in ['3', '+', '4']:
        await page.tap('.maffs-calc-key[data-val="%s"]' % k)
    await page.tap('.maffs-calc-key[data-act="eq"]')
    a = await page.evaluate(ANSWER_JS)
    if a['result'] != '7' or a['value'] != '':
        out.append('%s: with the display selected 3 + 4 = gave calculator %r, answer %r' % (at, a['result'], a['value']))
    await page.tap('#answer')
    if (await page.evaluate(ANSWER_JS))['target'] != 'answer':
        out.append('%s: a second tap on the answer box did not select it' % at)
    await page.tap('.maffs-calc-close')
    a = await page.evaluate(ANSWER_JS)
    if a['open'] or not a['toggle']:
        out.append('%s: the close key did not close the panel and bring the Calculator button back' % at)
    await ctx.close()
    return out


# The toggle's two forms (PIES-EXIT, 3 Nov 2026). #calc is mounted with {toggle: 'icon'}, #full without, side by side.
TOGGLE_HTML = ('<button type="button" class="maffs-calc-toggle" aria-expanded="false" aria-controls="%s">'
               'Calculator</button>')
TOGGLE_PAGE = PAGE.replace('<div id="calc"></div>', '<div id="calc"></div><div id="full"></div>')
TOGGLE_JS = """() => { const t = document.querySelector('#calc .maffs-calc-toggle'), r = t.getBoundingClientRect(),
  s = t.querySelector('svg'), tx = t.querySelector('.maffs-calc-toggle-text'), sr = s ? s.getBoundingClientRect() : null,
  f = document.querySelector('#full .maffs-calc-toggle'), fr = f.getBoundingClientRect(), doc = document.documentElement;
  return { w: r.width, h: r.height, icon: !!sr && sr.width > 0, word: !!tx && tx.getBoundingClientRect().width > 2,
    fullW: fr.width, fullH: fr.height, fullHtml: f.outerHTML, fullId: f.getAttribute('aria-controls'),
    sx: doc.scrollWidth - doc.clientWidth, exp: t.getAttribute('aria-expanded'), open: __calc.isOpen() }; }"""
# (width, height, touch, the icon form expected)
TOGGLE_SIZES = [(320, 568, True, True), (390, 844, True, True), (390, 844, False, True), (600, 900, False, True),
                (601, 900, False, False), (1280, 720, False, False)]
TOGGLE_FAULTS = [
    ("the icon form never shrinks", "STYLE:.maffs-calc-toggle.maffs-calc-toggle-icon{width:auto!important;padding:.45rem 1.1rem!important}"),
    ("the icon form loses its name", "STYLE:.maffs-calc-toggle-text{display:none!important}"),
    ("the icon form above phone widths", "STYLE:@media (min-width:601px){.maffs-calc-toggle.maffs-calc-toggle-icon{width:44px!important;padding:0!important}.maffs-calc-toggle-icon .maffs-calc-icon{display:block!important}}"),
]


async def toggle_check(browser, css, w, h, touch, want_icon, fault=None):
    """Failures for the two toggle forms at one size (with a fault patched in, if given)."""
    at = 'toggle %dx%d %s' % (w, h, 'touch' if touch else 'mouse')
    ctx = await browser.new_context(viewport={'width': w, 'height': h}, has_touch=touch, is_mobile=touch)
    try:
        await ctx.route('**/*', lambda r: r.abort())
        page = await ctx.new_page()
        page.set_default_timeout(5000)
        await page.set_content(TOGGLE_PAGE)
        await page.add_style_tag(content=css)
        await page.add_script_tag(path=KEYPAD_JS)
        await page.add_script_tag(path=CALC_JS)
        if fault:
            await page.add_style_tag(content=fault[1][6:])
        await page.evaluate("""() => { window.__calc = MaffsCalc.mount(document.getElementById('calc'), {toggle: 'icon'});
            MaffsCalc.mount(document.getElementById('full')); }""")
        return await _toggle_check(page, w, want_icon, touch, at)
    except Exception as exc:              # a step that cannot happen is a failure too
        return ['%s: broke: %s' % (at, str(exc).splitlines()[0])]
    finally:
        await ctx.close()


async def _toggle_check(page, w, want_icon, touch, at):
    out = []
    m = await page.evaluate(TOGGLE_JS)
    if m['fullHtml'] != TOGGLE_HTML % m['fullId']:
        out.append('%s: without {toggle} the toggle changed: %s' % (at, m['fullHtml'][:160]))
    # the name holds the word (the full toggle's ::after arrow joins it, "Calculator ▾", as it always has)
    named = await page.locator('#calc').get_by_role('button', name='Calculator').count()
    if named != 1:
        out.append('%s: the toggle is not a button named "Calculator" (%d found)' % (at, named))
    if want_icon:
        if abs(m['w'] - 44) > 0.5 or abs(m['h'] - 44) > 0.5:
            out.append('%s: the icon toggle is %.1f x %.1f px, not 44 x 44' % (at, m['w'], m['h']))
        if not m['icon'] or m['word']:
            out.append('%s: the icon toggle shows %s' % (at, 'the word' if m['word'] else 'no icon'))
    else:
        if m['icon'] or not m['word']:
            out.append('%s: above phone widths the toggle shows %s' % (at, 'the icon' if m['icon'] else 'no word'))
        if abs(m['w'] - m['fullW']) > 0.5 or abs(m['h'] - m['fullH']) > 0.5:
            out.append('%s: above phone widths the toggle is %.1f x %.1f px, the full one %.1f x %.1f'
                       % (at, m['w'], m['h'], m['fullW'], m['fullH']))
    if m['sx'] > 0:
        out.append('%s: the page scrolls sideways by %d px' % (at, m['sx']))
    if touch:
        await page.tap('#calc .maffs-calc-toggle')
    else:
        await page.click('#calc .maffs-calc-toggle')
    m = await page.evaluate(TOGGLE_JS)
    if not m['open'] or m['exp'] != 'true':
        out.append('%s: the toggle did not open the panel (open %s, aria-expanded %r)' % (at, m['open'], m['exp']))
    await page.evaluate('__calc.close()')
    m = await page.evaluate(TOGGLE_JS)
    if m['open'] or m['exp'] != 'false':
        out.append('%s: closing did not close it (open %s, aria-expanded %r)' % (at, m['open'], m['exp']))
    return out


# A right answer clears the calculator (CALC-CLEAR-ON-RIGHT, Jon, 14 Dec 2026). analytics.js's mfg() announces every
# answer as 'maffs:answered' before its production gate; every mounted calculator clears on a right one unless a later
# part of the same question is still to come (`more`); a wrong one never clears; `more` is never sent to analytics.
# Each plant is (file, old, new) in one copy of analytics.js or calculator.js, and must break one of the checks below.
ANSWERED_FAULTS = [
    ("the announcement moved after the production gate", 'analytics',
     "    if (eventName === 'question_answered') {\n      var more",
     "    if (false) {\n      var more"),
    ("a wrong answer clears too", 'calculator', "d.correct === true && d.more !== true", "d.more !== true"),
    ("the later part's working cleared", 'calculator', "d.correct === true && d.more !== true", "d.correct === true"),
    ("`more` sent on to analytics", 'analytics', "delete params.more;", ""),
]
ANSWERED_PAGE = '<html><body><div id="c1"></div><div id="c2"></div></body></html>'


async def answered_check(browser, fault=None):
    """The 'maffs:answered' cases; failures (with a fault planted in analytics.js or calculator.js, if given)."""
    out = []
    ana = open(ANALYTICS_JS, encoding='utf-8').read()
    calc = open(CALC_JS, encoding='utf-8').read()
    if fault:
        if fault[1] == 'analytics':
            ana = pc.apply_plant(ana, fault[2], fault[3], name=fault[0])
        else:
            calc = pc.apply_plant(calc, fault[2], fault[3], name=fault[0])
    ctx = await browser.new_context(viewport={'width': 390, 'height': 844})
    await ctx.route('**/*', lambda r: r.abort())
    page = await ctx.new_page()
    await page.set_content(ANSWERED_PAGE)
    await page.add_script_tag(path=KEYPAD_JS)
    await page.add_script_tag(content=calc)
    # location.hostname is 'about:blank' here, so mfg() stops at its production gate: the announcement must come first.
    await page.add_script_tag(content=ana)
    await page.evaluate("() => { window.__c = [MaffsCalc.mount(document.getElementById('c1')), MaffsCalc.mount(document.getElementById('c2'))]; }")

    async def shown():
        return await page.evaluate("() => __c.map(c => c.display().result)")

    async def typed():
        await page.evaluate("() => __c.forEach(c => { c.press('C'); ['2', '+', '3', '='].forEach(k => c.press(k)); })")
    for label, args, want in [
            ('a wrong answer', "{correct: false}", '5'),
            ('a wrong answer that has a later part', "{correct: false, more: true}", '5'),
            ('a right answer with a later part to come', "{correct: true, more: true}", '5'),
            ('a right answer', "{correct: true}", '0'),
            ('a right answer, its last part', "{correct: true, more: false}", '0')]:
        await typed()
        if await shown() != ['5', '5']:
            out.append('setup: 2+3= did not show 5 on both calculators')
        await page.evaluate("() => mfg('question_answered', %s)" % args)
        got = await shown()
        if got != [want, want]:
            out.append('%s: the calculators show %r, expected %r on both' % (label, got, want))
    # another event never clears
    await typed()
    await page.evaluate("() => mfg('game_started', {correct: true})")
    if await shown() != ['5', '5']:
        out.append('game_started cleared the calculators')
    # `more` is never sent on: gtag sees the event without it (the page claims to be the production host)
    ctx2 = await browser.new_context(viewport={'width': 390, 'height': 844})
    await ctx2.route('**/*', lambda r: r.abort())
    await ctx2.route('https://maffsgames.co.uk/**', lambda r: r.fulfill(status=200, content_type='text/html', body=ANSWERED_PAGE))
    pg = await ctx2.new_page()
    await pg.goto('https://maffsgames.co.uk/x')
    await pg.add_script_tag(content=ana)
    # after the script: it sets up its own gtag, which would replace one set before it
    await pg.evaluate("() => { window.__g = []; window.gtag = function () { window.__g.push([...arguments]); }; window.fetch = function () { return Promise.resolve(); }; }")
    await pg.evaluate("() => mfg('question_answered', {game_slug: 'x', level: 'y', correct: true, more: true, question_index: 1})")
    sent = await pg.evaluate("() => window.__g.filter(a => a[1] === 'question_answered').map(a => Object.keys(a[2]))")
    if not sent or any('more' in k for k in sent) or not all('correct' in k for k in sent):
        out.append("question_answered reached gtag with keys %r (it must carry correct and never `more`)" % (sent,))
    await ctx2.close()
    await ctx.close()
    return out


async def run():
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    fails = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        async def fresh(width=390, height=844):
            ctx = await browser.new_context(viewport={'width': width, 'height': height})
            reqs = []

            async def route(r):
                reqs.append(r.request.url)
                await r.abort()
            await ctx.route('**/*', route)
            page = await ctx.new_page()
            await page.set_content(PAGE)
            # theme.css less its Google Fonts @import (no network here; the fallback fonts are wider, the harder case)
            css = ''.join(l for l in open(THEME_CSS, encoding='utf-8').read().splitlines(True) if not l.startswith('@import')) + open(CALC_CSS, encoding='utf-8').read()
            await page.add_style_tag(content=css)
            await page.add_script_tag(path=KEYPAD_JS)
            await page.add_script_tag(path=CALC_JS)
            await page.evaluate("""() => { window.__mfg = []; window.mfg = function () { window.__mfg.push([...arguments]); };
              window.gtag = function () { window.__mfg.push(['gtag', ...arguments]); };
              window.__store = 0; Storage.prototype.setItem = function () { window.__store++; };
              window.__calc = MaffsCalc.mount(document.getElementById('calc')); }""")
            reqs.clear()                      # the theme's font @import is not the calculator's doing
            return ctx, page, reqs

        ctx, page, reqs = await fresh()
        # Engine and display
        got = await page.evaluate("cs => cs.map(c => MaffsCalc.calc(c[0]))", CASES)
        for (expr, want), g in zip(CASES, got):
            if g != want:
                fails.append('calc(%r): shows %r, expected %r' % (expr, g, want))
        if await page.evaluate("MaffsCalc.format(0.1 + 0.2)") != '0.3':
            fails.append('format(0.1 + 0.2) is not 0.3')
        if await page.evaluate("MaffsCalc.evaluate('2+3*4')") != 14:
            fails.append('evaluate() does not return a number')
        # Implied-multiplication plants, each in its own copy of calculator.js
        isrc = open(CALC_JS, encoding='utf-8').read()
        for name, old, new in IMPLIED_PLANTS:
            if isrc.count(old) != 1:
                fails.append('implied plant %r: its line is no longer in calculator.js' % name)
                continue
            pg = await ctx.new_page()
            await pg.set_content('<html><body></body></html>')
            await pg.add_script_tag(content=isrc.replace(old, new))
            pgot = await pg.evaluate("cs => cs.map(c => MaffsCalc.calc(c[0]))", CASES)
            bad = [c[0] for c, g in zip(CASES, pgot) if g != c[1]]
            print('  implied fault %-40s %s' % (name, ('caught (%s)' % ', '.join(bad[:3])) if bad else 'NOT CAUGHT'))
            if not bad:
                fails.append('implied plant not caught: ' + name)
            await pg.close()
        # Scientific engine
        got = await page.evaluate("cs => cs.map(c => MaffsCalc.calc(c[0], null, c[1]))", SCI_CASES)
        for (expr, mode, want), g in zip(SCI_CASES, got):
            if g != want:
                fails.append('calc(%r, %s): shows %r, expected %r' % (expr, mode, g, want))
        labels = await page.evaluate("[...document.querySelectorAll('#calc .maffs-calc-key')].map(k => k.textContent)")
        if labels != BASIC_LABELS:
            fails.append('mount() without {keys}: the basic panel changed: %r' % labels)
        # Planted engine faults, each in its own copy of calculator.js
        src = open(CALC_JS, encoding='utf-8').read()
        for name, old, new in SCI_PLANTS:
            if src.count(old) != 1:
                fails.append('scientific plant %r: its line is no longer in calculator.js' % name)
                continue
            pg = await ctx.new_page()
            await pg.set_content('<html><body></body></html>')
            await pg.add_script_tag(content=src.replace(old, new))
            pgot = await pg.evaluate("cs => cs.map(c => MaffsCalc.calc(c[0], null, c[1]))", SCI_CASES)
            bad = [c[0] for c, g in zip(SCI_CASES, pgot) if g != c[2]]
            print('  scientific fault %-28s %s' % (name, ('caught (%s)' % ', '.join(bad[:3])) if bad else 'NOT CAUGHT'))
            if not bad:
                fails.append('scientific plant not caught: ' + name)
            await pg.close()
        # A right answer clears every mounted calculator unless a later part is still to come
        fails.extend(await answered_check(browser))
        for fault in ANSWERED_FAULTS:
            bad = await answered_check(browser, fault)
            print('  answered fault %-52s %s' % (fault[0], 'caught' if bad else 'NOT CAUGHT'))
            if not bad:
                fails.append('answered plant not caught: ' + fault[0])
        # Toggle
        st = await page.evaluate("""() => { const t = document.querySelector('.maffs-calc-toggle'),
            p = document.querySelector('.maffs-calc-panel'); const a = [p.hidden, t.getAttribute('aria-expanded')];
            t.click(); a.push(p.hidden, t.getAttribute('aria-expanded'), document.activeElement === p);
            t.click(); a.push(p.hidden, t.getAttribute('aria-expanded')); return a; }""")
        if st != [True, 'false', False, 'true', True, True, 'false']:
            fails.append('toggle: [hidden, aria-expanded, ...] went %r' % st)
        # Key sequences on the real buttons
        await page.click('.maffs-calc-toggle')
        for keys, want in SEQS:
            await page.click('.maffs-calc-key[data-act="clear"]')
            for k in keys:
                await page.click('.maffs-calc-key >> text="%s"' % k if k not in ('(', ')', '.') else
                                 '.maffs-calc-key[data-val="%s"]' % k)
            d = await page.evaluate("(() => { const d = __calc.display(); return [d.expr, d.result]; })()")
            if d != want:
                fails.append('keys %s: screen shows %r, expected %r' % (' '.join(keys), d, want))
        # Physical keyboard: only with focus inside the panel
        await page.click('.maffs-calc-key[data-act="clear"]')
        await page.focus('.maffs-calc-panel')
        await page.keyboard.type('3*(4+5)')
        await page.keyboard.press('Enter')
        d = await page.evaluate("__calc.display().result")
        if d != '27':
            fails.append('typed 3*(4+5) Enter: shows %r, expected 27' % d)
        await page.keyboard.type('^')
        await page.keyboard.press('Enter')
        if await page.evaluate("__calc.display().result") != '729':
            fails.append('typed ^ Enter after 27: expected 729 (Ans²)')
        await page.keyboard.press('Delete')
        await page.keyboard.type('12')
        await page.keyboard.press('Backspace')
        await page.keyboard.type('r16')
        await page.keyboard.press('Enter')
        d = await page.evaluate("(() => { const d = __calc.display(); return [d.expr, d.result]; })()")
        if d != ['1√(16 =', '4']:
            fails.append('typed Delete 12 Backspace r16 Enter: shows %r' % d)
        # Enter is always equals (CALC-IMPLIED-MULT Amendment 1, Jon 20 Nov 2026): a mouse click leaves focus on
        # the key it clicked, and Enter must not press it again. Space on a focused key still presses it.
        fails += await enter_cases(page, '')
        await page.keyboard.press('Delete')
        await page.focus('#answer')
        await page.keyboard.type('12.5')
        await page.keyboard.press('Enter')
        d = await page.evaluate("[__calc.display().expr, document.getElementById('answer').value]")
        if d != [' ', '12.5']:
            fails.append('typing in the page\'s own input reached the calculator, or was taken: %r' % d)
        await page.focus('.maffs-calc-panel')
        await page.keyboard.press('Escape')
        if await page.evaluate("[__calc.isOpen(), document.activeElement.className]") != [False, 'maffs-calc-toggle']:
            fails.append('Escape does not close the panel and return focus to the toggle')
        # The Enter plant, in its own copy of calculator.js: the old "Enter presses the focused key" branch
        esrc = open(CALC_JS, encoding='utf-8').read()
        if esrc.count(ENTER_PLANT[1]) != 1:
            fails.append('Enter plant: its line is no longer in calculator.js')
        else:
            ectx, epage, _ = await fresh()
            await epage.evaluate("src => { document.querySelectorAll('script').forEach(s => { if ((s.src || '').includes('calculator.js')) s.remove(); }); }", None)
            await epage.add_script_tag(content=esrc.replace(ENTER_PLANT[1], ENTER_PLANT[2]))
            await epage.evaluate("""() => { const c = document.getElementById('calc'); c.innerHTML = '';
                window.__calc = MaffsCalc.mount(c); __calc.open(); }""")
            bad = await enter_cases(epage, 'plant: ')
            print('  enter fault %-42s %s' % (ENTER_PLANT[0], ('caught (%s)' % bad[0][:70]) if bad else 'NOT CAUGHT'))
            if not bad:
                fails.append('Enter plant not caught: ' + ENTER_PLANT[0])
            await ectx.close()
        # Privacy
        if reqs:
            fails.append('the calculator made requests: %r' % reqs[:3])
        if await page.evaluate("window.__mfg.length"):
            fails.append('the calculator called analytics: %r' % await page.evaluate("window.__mfg"))
        if await page.evaluate("window.__store"):
            fails.append('the calculator wrote to storage')
        await ctx.close()

        # Fit at phone widths
        for w in (320, 375, 390):
            ctx, page, _ = await fresh(w, 640)
            await page.click('.maffs-calc-toggle')
            m = await page.evaluate("""() => { const keys = [...document.querySelectorAll('.maffs-calc-key')].map(k => k.getBoundingClientRect());
                const p = document.querySelector('.maffs-calc-panel').getBoundingClientRect(),
                      c = document.getElementById('card').getBoundingClientRect();
                return { minW: Math.min(...keys.map(r => r.width)), minH: Math.min(...keys.map(r => r.height)),
                  inside: p.left >= c.left - 0.5 && p.right <= c.right + 0.5,
                  scroll: document.documentElement.scrollWidth, inner: innerWidth,
                  overflow: [...document.querySelectorAll('.maffs-calc-key')].filter(k => k.scrollWidth > k.clientWidth).length }; }""")
            if m['minW'] < 44 or m['minH'] < 44:
                fails.append('%dpx: smallest key %.1f x %.1f px, under 44' % (w, m['minW'], m['minH']))
            if not m['inside']:
                fails.append('%dpx: the panel spills out of its card' % w)
            if m['scroll'] > m['inner']:
                fails.append('%dpx: the page is %dpx wide' % (w, m['scroll']))
            if m['overflow']:
                fails.append('%dpx: %d key labels overflow their key' % (w, m['overflow']))
            await ctx.close()
        # The toggle's two forms, and each planted fault must fail somewhere
        tcss = ''.join(l for l in open(THEME_CSS, encoding='utf-8').read().splitlines(True) if not l.startswith('@import')) + open(CALC_CSS, encoding='utf-8').read()
        for w, h, touch, want in TOGGLE_SIZES:
            fails.extend(await toggle_check(browser, tcss, w, h, touch, want))
        for fault in TOGGLE_FAULTS:
            caught = []
            for w, h, touch, want in TOGGLE_SIZES:
                caught.extend(await toggle_check(browser, tcss, w, h, touch, want, fault))
            print('  fault %-40s %s' % (fault[0], ('caught (%s)' % caught[0][:70]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        # The wide-screen dock, and each planted fault must fail somewhere
        css = ''.join(l for l in open(THEME_CSS, encoding='utf-8').read().splitlines(True) if not l.startswith('@import')) + open(CALC_CSS, encoding='utf-8').read()
        for w, h, want in DOCK_SIZES:
            fails.extend(await dock_check(browser, css, w, h, want))
        fails.extend(await outside_dock_check(browser, css))
        # The column makes room, and each planted column fault must fail
        fails.extend(await column_check(browser, css))
        fails.extend(await shared_column_check(browser, css))
        for fault in SHARED_FAULTS:
            caught = await shared_column_check(browser, css, fault)
            print('  fault %-40s %s' % (fault[0], ('caught (%s)' % caught[0][:70]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        for fault in COLUMN_FAULTS:
            caught = await column_check(browser, css, fault)
            print('  fault %-40s %s' % (fault[0], ('caught (%s)' % caught[0][:70]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        caught = await outside_dock_check(browser, css, OUTSIDE_DOCK_FAULT)
        print('  fault %-40s %s' % (OUTSIDE_DOCK_FAULT[0], ('caught (%s)' % caught[0][:70]) if caught else '*** MISSED ***'))
        if not caught:
            fails.append('planted fault not caught: ' + OUTSIDE_DOCK_FAULT[0])
        # The answer target: Chromium and WebKit, touch phones and mouse
        from playwright.async_api import async_playwright as _ap   # noqa: F401 (same session)
        import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
        engines = [browser]
        try:
            engines.append(await p.webkit.launch())
        except Exception as exc:
            fails.append('WebKit would not start (answer-box checks need it): %s' % str(exc).splitlines()[0])
        for eng in engines:
            for w, h, touch in [(390, 844, True), (320, 568, True), (1280, 720, False), (390, 844, False)]:
                fails.extend(await answer_check(eng, css, w, h, touch))
        for fault in ANSWER_FAULTS:
            caught = []
            for w, h, touch in [(390, 844, True), (1280, 720, False)]:
                caught.extend(await answer_check(browser, css, w, h, touch, fault))
            print('  fault %-40s %s' % (fault[0], ('caught (%s)' % caught[0][:70]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        for eng in engines[1:]:
            await eng.close()
        for fault in DOCK_FAULTS:
            caught = []
            for w, h, want in DOCK_SIZES:
                caught.extend(await dock_check(browser, css, w, h, want, fault))
            print('  fault %-40s %s' % (fault[0], ('caught (%s)' % caught[0][:70]) if caught else '*** MISSED ***'))
            if not caught:
                fails.append('planted fault not caught: ' + fault[0])
        # The scientific panel: a touch phone at 320, 390 and 412px; at 390 the keys themselves
        css = ''.join(l for l in open(THEME_CSS, encoding='utf-8').read().splitlines(True) if not l.startswith('@import')) + open(CALC_CSS, encoding='utf-8').read()
        for w in (320, 390, 412):
            sctx = await browser.new_context(viewport={'width': w, 'height': 844}, has_touch=True, is_mobile=True)
            await sctx.route('**/*', lambda r: r.abort())
            sp = await sctx.new_page()
            await sp.set_content(PAGE)
            await sp.add_style_tag(content=css)
            await sp.add_script_tag(path=KEYPAD_JS)
            await sp.add_script_tag(path=CALC_JS)
            st = await sp.evaluate('''() => { window.__s = MaffsCalc.mount(document.getElementById('calc'), {keys: 'scientific'});
                __s.open(); const ks = [...document.querySelectorAll('.maffs-calc-key')].map(k => k.getBoundingClientRect());
                const p = document.querySelector('.maffs-calc-panel').getBoundingClientRect();
                return { n: ks.length, sci: document.querySelectorAll('.maffs-calc-sci .maffs-calc-key').length,
                  w: Math.min(...ks.map(k => k.width)), h: Math.min(...ks.map(k => k.height)), right: p.right,
                  sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
                  compact: __s.isCompact(), mode: document.querySelector('.maffs-calc-mode').textContent }; }''')
            if st['sci'] != 13 or st['n'] != 35:
                fails.append('scientific panel at %dpx: %d keys, %d scientific (expected 35, 13)' % (w, st['n'], st['sci']))
            if st['w'] < 44 or st['h'] < 48 or not st['compact']:
                fails.append('scientific panel at %dpx: smallest key %.0fx%.0f (want 44x48, compact %s)'
                             % (w, st['w'], st['h'], st['compact']))
            if st['sw'] > st['cw'] or st['right'] > st['cw']:
                fails.append('scientific panel at %dpx: the page scrolls sideways (%d > %d) or the panel overflows'
                             % (w, st['sw'], st['cw']))
            if st['mode'] != 'DEG':
                fails.append('scientific panel: starts in %r, expected DEG' % st['mode'])
            if w == 390:
                seq = await sp.evaluate('''() => { const r = [], P = k => __s.press(k);
                    ['sin', '3', '0', '='].forEach(P); r.push(__s.display().result);
                    P('DEG'); r.push(__s.mode(), document.querySelector('.maffs-calc-mode').textContent);
                    ['C', 'sin', 'π', '÷', '6', '='].forEach(P); r.push(__s.display().result, __s.display().expr);
                    ['C', '1', '.', '0', '5', 'xʸ', '1', '0', '='].forEach(P); r.push(__s.display().result);
                    ['C', 'ln', 'DEL'].forEach(P); r.push(__s.display().expr); return r; }''')
                want = ['0.5', 'rad', 'RAD', '0.5', 'sin(π÷6 =', '1.628894627', '\xa0']
                if seq != want:
                    fails.append('scientific keys (sin 30, RAD, sin(π÷6), 1.05ʸ10, ln DEL) went %r, expected %r' % (seq, want))
            await sctx.close()
        await browser.close()
    return fails


ENTER_PLANT = ("Enter presses the focused key (the old branch)", "if (e.key === ' ' && onKey) return;",
               "if ((e.key === 'Enter' || e.key === ' ') && onKey) return;")


async def enter_cases(page, tag):
    """Enter after a mouse click is =, Space on a Tab-focused key presses it, Enter on the panel is =."""
    out = []
    await page.click('.maffs-calc-key[data-act="clear"]')
    await page.click('.maffs-calc-key[data-val="7"]')            # focus stays on the 7 key
    await page.keyboard.press('Enter')
    d = await page.evaluate("(() => { const d = __calc.display(); return [d.expr, d.result]; })()")
    if d != ['7 =', '7']:
        out.append('%sclick 7, then Enter: screen shows %r, expected [\'7 =\', \'7\'] (Enter is =, 7 not typed again)' % (tag, d))
    await page.click('.maffs-calc-key[data-act="clear"]')
    await page.focus('.maffs-calc-key[data-val="7"]')
    await page.keyboard.press('Tab')                              # Tab to the next key, 8
    await page.keyboard.press(' ')
    d = await page.evaluate("[__calc.display().expr, document.activeElement.getAttribute('data-val')]")
    if d != ['8', '8']:
        out.append('%sTab to the 8 key, then Space: shows %r, expected 8 typed with focus on the 8 key' % (tag, d))
    await page.click('.maffs-calc-key[data-act="clear"]')
    await page.focus('.maffs-calc-panel')
    await page.keyboard.type('6/2(1+2)')
    await page.keyboard.press('Enter')
    d = await page.evaluate("__calc.display().result")
    if d != '1':
        out.append('%sfocus on the panel, 6/2(1+2) then Enter: shows %r, expected 1' % (tag, d))
    return out


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    fails = asyncio.run(run())
    for f in fails:
        print('FAIL    ' + f)
    if fails:
        print('\nFAILED: %d problem(s)' % len(fails))
        return 1
    print('PASS: %d expressions (arithmetic, precedence, implied × before × and ÷, x², √, brackets, errors, '
          '10 s.f. display), %d implied-multiplication plants caught; '
          '%d scientific expressions (^, ln, log, e^, trig DEG/RAD, π, e, errors), %d scientific plants caught, '
          'basic panel unchanged, scientific panel fits 320/390/412px; '
          '%d key sequences; keyboard, toggle, privacy; keys >= 44px at 320/375/390px; docked beside a 720px '
          'column at 1280/1366/1920 and, the column making room, 1240 (sticky, never over it), in the flow at 1100 and 390; '
          '%d planted dock faults caught; the column makes room (capped at 1470, unchanged by opening, uncapped at 1920, '
          'never capped at 1366 or below colMin), %d planted column faults caught; '
          'sibling mount at 1280/1920/2560 (exact gap, viewport fit, no sideways scroll, resize), old percentage-left plant caught; '
          'answer target on touch phones in Chromium and WebKit (read-only, inputmode none, never focused, '
          'operators disabled, display switching, 48px keys), unchanged with a mouse; %d planted answer faults caught; '
          'the toggle unchanged without {toggle}, a 44x44 icon named "Calculator" at phone widths with {toggle: \'icon\'}, '
          'the full toggle above them; %d planted toggle faults caught; a right answer clears every calculator unless a later part is to come (never `more` sent on), %d planted faults caught'
          % (len(CASES), len(IMPLIED_PLANTS), len(SCI_CASES), len(SCI_PLANTS), len(SEQS), len(DOCK_FAULTS), len(COLUMN_FAULTS),
             len(ANSWER_FAULTS), len(TOGGLE_FAULTS), len(ANSWERED_FAULTS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
