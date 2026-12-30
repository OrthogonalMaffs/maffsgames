#!/usr/bin/env python3
# ci-shards: Stage exit (the shared stage button and the standard back link on every stage game, played in Chromium: shown on the worked example and on a question of all eight games, one tap to the stage picker and one to the portal, no game_completed, no board submission, no score recorded, a pending Next control cleared so it cannot advance a stage that was left; the four Core Maths papers' two-tap Exit paper, in play and on the section banner only, back to the start with nothing recorded and a fresh run after; fits at 320x568, 360x640, 375x667, 390x844 and 1280x720; planted faults, each caught) | | 4
# ci-deps: schools/assets/stage-exit.js schools/assets/stage-exit.css schools/assets/calculator.js schools/assets/calculator.css games/its-on-sale/ games/as-you-can-see/ games/possibly-maybe/ games/bracket-factor/ games/y-so-steep/ games/whose-side-are-you-on/ games/i-found-a-mark/ games/free-daily-pizza/ games/who-ate-all-the-pies/ games/cast-away/ games/its-a-sine/ games/i-dropped-my-ice-cream/ games/sums-in-disguise/ games/core-maths-paper1/ games/core-maths-paper2a/ games/core-maths-paper2b/ games/core-maths-paper2c/ games/some-thingies/ games/its-just-base-60-bruv/ games/d-by-dx-why/ games/3-gon-line-up/ games/venn-diagrams-again/
"""Verification for the shared stage-exit shell (contract STAGE-EXIT, Jon, 28 Oct 2026).

The stage games hid "Back to Games" while a question was on screen and had no way back to the stage picker,
so the only ways out were ten questions or the browser's Back button. schools/assets/stage-exit.{js,css} give every
one of them a "Stages" button next to the standard back link while a stage or worked example is on screen.

For each of the eight games this opens the page, starts a stage and, on the worked example (where the game has one)
and on a question, asserts:
  - the stage button and the Back to Games link are both on screen, inside the viewport, text at least 12 px;
  - one tap on the button reaches the stage picker (#menu active, body not playing), and no game_completed event,
    no leaderboard submission and no score-history record happened;
  - one tap on the back link goes to the portal (/);
  - a "Next" control pending when the student leaves is gone, and its fallback never advances the stage.
And at five sizes: both controls inside the viewport, no sideways scroll.

Planted faults (each must be caught): button never shown, back link hidden in play, leave fires game_completed,
leave submits to a board, leave leaves the Next control running, leave does nothing, a page that lost the script tag,
Who Ate All the Pies? hiding its back link in play again (PIES-EXIT, 3 Nov 2026: its HUD row now has a phone budget,
the calculator toggle an icon at phone widths, so it carries the shell like the rest).

The four Core Maths papers (contract CORE-PAPER-EXIT, Jon, 17 Nov 2026) use the shell's options: data-game="#gameScreen"
(no HUD, so the header row carries the controls in the back link's place), data-leave="exitPaper",
data-confirm="second-tap" and data-label="← Exit paper". For each paper this asserts:
  - the button is hidden on the start and results screens, the "← Games" link shown on every screen;
  - during play, on the section banner and on a question, both are on screen, and the row is no taller than the
    page's own back link was (no extra height);
  - one tap shows "Tap again to exit" and does not leave; the label comes back after 3 s; two taps within 3 s land
    on the start screen;
  - leaving fires no game_completed, submits to no board and records no score, and the section banner's pending
    timer cannot bring a question back;
  - Begin Practice after leaving starts at Q1 with score 0;
  - the "← Games" link goes to the portal.
A stage game keeps its own default: its header row stays hidden on a question (the HUD carries the controls).
Paper plants: a single tap leaves, leaving fires game_completed, the row hidden during play, and a stage game's
default changed (the header row visible during #game).
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEMPT = []
GAMES = ['its-on-sale', 'as-you-can-see', 'possibly-maybe',
         'bracket-factor', 'walked-on-the-bus', 'y-so-steep', 'whose-side-are-you-on', 'i-found-a-mark', 'free-daily-pizza', 'who-ate-all-the-pies', 'cast-away', 'its-a-sine', 'i-dropped-my-ice-cream', 'bigger-bit', 'its-all-greek-to-me', 'sums-in-disguise', 'some-thingies', 'its-just-base-60-bruv', 'd-by-dx-why', '3-gon-line-up', 'venn-diagrams-again', 'maffs-it-then-plot-it-bruv', 'rtfq']
SIZES = [(320, 568), (360, 640), (375, 667), (390, 844), (1280, 720)]
ASSETS = {'stage-exit.js': os.path.join(ROOT, 'schools', 'assets', 'stage-exit.js'),
          'stage-exit.css': os.path.join(ROOT, 'schools', 'assets', 'stage-exit.css')}
PAPERS = ['core-maths-paper1', 'core-maths-paper2a', 'core-maths-paper2b', 'core-maths-paper2c']
PAPER_LABEL = '← Exit paper'
ARMED = 'Tap again to exit'
LABEL = {'bracket-factor': '← Rounds', 'i-found-a-mark': '← Menu', 'free-daily-pizza': '← Menu'}
ACTIVE = "() => { const a = document.querySelector('.screen.active'); return a ? a.id : null; }"

MEASURE = """() => {
  const vis = (e) => { const cs = getComputedStyle(e), r = e.getBoundingClientRect();
    return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 0 && r.height > 0; };
  const pick = (sel) => { const all = [...document.querySelectorAll(sel)]; return all.find(vis) || all[0] || null; };
  const b = pick('.stage-exit-stages'), a = pick('a.back-link, a.stage-exit-home');
  const box = (e) => { if (!e) return null; const cs = getComputedStyle(e), r = e.getBoundingClientRect();
    return { shown: vis(e), x: r.left, y: r.top, r: r.right, b: r.bottom, fs: parseFloat(cs.fontSize), h: r.height,
             txt: (e.textContent || '').trim() }; };
  const doc = document.documentElement;
  return { btn: box(b), link: box(a), vw: window.innerWidth, vh: window.innerHeight, sx: doc.scrollWidth - doc.clientWidth };
}"""


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def open_page(pw, base, slug, size, sources=None):
    sources = sources or {}
    br = pw.chromium.launch()
    touch = size[0] <= 600
    ctx = br.new_context(viewport={'width': size[0], 'height': size[1]}, has_touch=touch, is_mobile=touch)
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
    ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
    page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % re.escape(slug))
    if 'page' in sources:
        ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
            status=200, content_type='text/html; charset=utf-8', body=sources['page']))
    def serve(name, ctype):
        body = sources[name]
        ctx.route(lambda url: url.split('?')[0].endswith('/' + name), lambda route: route.fulfill(
            status=200, content_type=ctype + '; charset=utf-8', body=body))
    for name, ctype in (('stage-exit.js', 'application/javascript'), ('stage-exit.css', 'text/css')):
        if name in sources:
            serve(name, ctype)
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '/games/%s/?cb=verify' % slug, wait_until='load', timeout=20000)
    page.evaluate("""() => { window.__ev = []; window.__sub = []; window.__hist = [];
        window.mfg = (n, p) => { window.__ev.push(n); };
        window.MaffsLeaderboard = window.MaffsLeaderboard || {};
        MaffsLeaderboard.submitScore = () => { window.__sub.push(1); return Promise.resolve(); };
        if (window.MaffsScoreHistory) MaffsScoreHistory.record = () => { window.__hist.push(1); }; }""")
    return br, page, errors


def start_stage(page, out, where):
    """Start a stage the way a student does; return the active screen id."""
    for sel in ('#stageList [data-stage="1"]', '#stageListF [data-stage="1"]'):
        loc = page.locator(sel)
        if loc.count() and loc.first.is_visible() and loc.first.is_enabled():
            loc.first.click()
            break
    if page.evaluate(ACTIVE) == 'menu' and page.locator('#startBtn').count() and page.locator('#startBtn').is_visible():
        page.locator('#startBtn').click()
    page.wait_for_timeout(250)
    scr = page.evaluate(ACTIVE)
    if scr == 'menu':
        out.append('%s: could not start a stage' % where)
    return scr


def through_example(page, scr):
    for _ in range(24):
        if scr != 'example':
            break
        page.locator('#example button.btn.solid').first.click()
        page.wait_for_timeout(120)
        scr = page.evaluate(ACTIVE)
    return scr


def check_controls(page, slug, where, out, min_h=30):
    m = page.evaluate(MEASURE)
    want = PAPER_LABEL if slug in PAPERS else LABEL.get(slug, '← Stages')
    if not m['btn'] or not m['btn']['shown']:
        out.append('%s: no "%s" button on screen' % (where, want))
        return False
    if m['btn']['txt'] != want:
        out.append('%s: button reads %r, not %r' % (where, m['btn']['txt'], want))
    if not m['link'] or not m['link']['shown']:
        out.append('%s: the Back to Games link is not on screen' % where)
        return False
    for name in ('btn', 'link'):
        e = m[name]
        if e['x'] < -0.5 or e['r'] > m['vw'] + 0.5 or e['y'] < -8 or e['b'] > m['vh'] + 0.5:
            out.append('%s: the %s is outside the viewport (%d..%d x %d..%d of %dx%d)' % (
                where, name, e['x'], e['r'], e['y'], e['b'], m['vw'], m['vh']))
        if e['fs'] < 12:
            out.append('%s: the %s text is %.1f px' % (where, name, e['fs']))
        if e['h'] < min_h:
            out.append('%s: the %s is only %d px tall' % (where, name, e['h']))
    if m['sx'] > 1:
        out.append('%s: the page scrolls sideways by %d px' % (where, m['sx']))
    return True


def leave_and_check(page, where, out):
    page.locator('.stage-exit-stages:visible').first.click()
    page.wait_for_timeout(300)
    if page.evaluate(ACTIVE) != 'menu':
        out.append('%s: one tap on the stage button did not reach the picker (still on %s)' % (where, page.evaluate(ACTIVE)))
    if page.evaluate("document.body.classList.contains('playing')"):
        out.append('%s: still playing after leaving' % where)
    if 'game_completed' in page.evaluate('window.__ev'):
        out.append('%s: leaving fired game_completed' % where)
    if page.evaluate('window.__sub.length'):
        out.append('%s: leaving submitted to a leaderboard' % where)
    if page.evaluate('window.__hist.length'):
        out.append('%s: leaving recorded a score' % where)


def exit_game(base, slug, size, out, sources=None):
    where = '%s %dx%d' % (slug, size[0], size[1])
    with sync_playwright() as pw:
        br, page, errors = open_page(pw, base, slug, size, sources)
        try:
            shown = page.evaluate("[...document.querySelectorAll('.stage-exit-stages')].some(b => b.getBoundingClientRect().width > 0)")
            if shown:
                out.append('%s: the stage button shows on the picker' % where)
            scr = start_stage(page, out, where)
            if scr == 'example':
                if check_controls(page, slug, where + ' worked example', out):
                    leave_and_check(page, where + ' worked example', out)
                scr = start_stage(page, out, where)
            scr = through_example(page, scr)
            if scr != 'game':
                out.append('%s: could not reach a question (on %s)' % (where, scr))
                return
            if not check_controls(page, slug, where + ' question', out):
                return
            if page.evaluate(ROW_SHOWN):
                out.append('%s question: the header row shows during a question (the default: the HUD carries the controls)' % where)
            # a Next control pending when the student leaves must not advance the stage later
            page.evaluate("""() => { const host = document.querySelector('#game .qcard') || document.getElementById('game');
                const mount = document.createElement('div'); host.appendChild(mount); window.__adv = 0;
                if (window.MaffsNext) MaffsNext.wrong({ mount: mount, onAdvance: () => { window.__adv++; }, fallbackMs: 1200 }); }""")
            leave_and_check(page, where + ' question', out)
            if page.evaluate("document.querySelectorAll('.maffs-next-wrap').length"):
                out.append('%s: a Next control was left running after leaving' % where)
            page.wait_for_timeout(2200)
            if page.evaluate('window.__adv'):
                out.append('%s: a Next control advanced the stage after the student left' % where)
            if page.evaluate(ACTIVE) != 'menu':
                out.append('%s: the page left the picker by itself (now %s)' % (where, page.evaluate(ACTIVE)))
            if 'game_completed' in page.evaluate('window.__ev'):
                out.append('%s: game_completed fired after leaving' % where)
            # the standard link takes a student to the portal in one tap, from a question too
            scr = through_example(page, start_stage(page, out, where))
            page.locator('a.back-link:visible, a.stage-exit-home:visible').first.click()
            page.wait_for_load_state('load')
            path = re.sub(r'^https?://[^/]+', '', page.url).split('?')[0]
            if path != '/':
                out.append('%s: the back link went to %s, not the portal' % (where, path))
            for e in errors:
                out.append('%s: page error %s' % (where, e[:120]))
        finally:
            br.close()


ROW_SHOWN = "(() => { const r = document.querySelector('.stage-exit-row'); return !!r && getComputedStyle(r).display !== 'none'; })()"
BTN_SHOWN = "[...document.querySelectorAll('.stage-exit-stages')].some(b => getComputedStyle(b).display !== 'none' && b.getBoundingClientRect().width > 0)"
LINK_TXT = "(() => { const a = document.querySelector('a.back-link'); return a && getComputedStyle(a).display !== 'none' && a.getBoundingClientRect().width > 0 ? a.textContent.trim() : null; })()"
# The row against the back link it replaced: a bare a.back-link probe, styled by the page alone, outside the row.
ROW_VS_LINK = """() => { const row = document.querySelector('.stage-exit-row'); if (!row) return null;
  const p = document.createElement('a'); p.className = 'back-link'; p.href = '#'; p.textContent = 'MaffsGames';
  row.parentNode.insertBefore(p, row); const cs = getComputedStyle, pr = p.getBoundingClientRect(), rr = row.getBoundingClientRect();
  const outer = (e, r) => r.height + parseFloat(cs(e).marginTop) + parseFloat(cs(e).marginBottom);
  const res = [outer(row, rr), outer(p, pr)]; p.remove(); return res; }"""


def paper_screen(page):
    return page.evaluate("() => { const a = document.querySelector('.screen.active'); return a ? a.id : null; }")


def paper_off_play(page, where, out):
    """Start or results screen: no exit button, the home link shown and labelled."""
    if page.evaluate(BTN_SHOWN):
        out.append('%s: the Exit paper button shows on %s' % (where, paper_screen(page)))
    txt = page.evaluate(LINK_TXT)
    if txt != '← Games':
        out.append('%s: the home link on %s reads %r, not shown as "← Games"' % (where, paper_screen(page), txt))


def paper_exit(base, slug, size, out, sources=None):
    where = '%s %dx%d' % (slug, size[0], size[1])
    with sync_playwright() as pw:
        br, page, errors = open_page(pw, base, slug, size, sources)
        try:
            paper_off_play(page, where + ' start', out)
            # the button appears with #gameScreen but outside it: it must open in a MaffsLock fresh window, so the
            # second click of a double-click on Begin Practice or Play again cannot land on it (check-answer-lock.py)
            page.evaluate("() => { window.__fresh0 = MaffsLock.FRESH_MS; MaffsLock.FRESH_MS = 5000; }")
            page.locator('.start-btn').click()
            if not page.evaluate("() => MaffsLock.isFresh(document.getElementById('stageExitBtn'))"):
                out.append('%s: the Exit paper button is open to a second click when the paper starts (no fresh window)' % where)
            page.evaluate("() => { MaffsLock.FRESH_MS = window.__fresh0; MaffsLock.fresh(document.querySelector('.stage-exit-row'), 0); }")
            page.wait_for_timeout(150)
            if paper_screen(page) != 'gameScreen':
                out.append('%s: Begin Practice did not start the paper' % where)
                return
            # the section banner is up (2 s): the controls are there too
            if page.evaluate("document.getElementById('sectionBanner').style.display") == 'block':
                if not check_controls(page, slug, where + ' section banner', out):
                    return
            else:
                out.append('%s: no section banner after Begin Practice' % where)
            m = page.evaluate(ROW_VS_LINK)
            if m and m[0] > m[1] + 0.5:
                out.append('%s: the row takes %.1f px, the back link it replaced %.1f px (extra height)' % (where, m[0], m[1]))
            page.wait_for_function("document.getElementById('questionArea').style.display === 'block'", timeout=8000)
            if not check_controls(page, slug, where + ' question', out):
                return
            # play three questions, so a fresh run is told apart from this one
            for _ in range(3):
                page.wait_for_function("document.getElementById('questionArea').style.display === 'block' && document.querySelector('#optionsContainer .option-btn')", timeout=8000)
                page.locator('#optionsContainer .option-btn').first.click()
                page.wait_for_timeout(60)
                page.evaluate('nextQuestion()')
            page.wait_for_function("document.getElementById('questionArea').style.display === 'block'", timeout=8000)
            if page.evaluate('currentQ') != 3:
                out.append('%s: could not play three questions (currentQ %s)' % (where, page.evaluate('currentQ')))
            btn = page.locator('#stageExitBtn')   # the header row's button: no HUD on a paper
            btn.click()
            page.wait_for_timeout(200)
            if paper_screen(page) != 'gameScreen':
                out.append('%s: one tap left the paper (now %s)' % (where, paper_screen(page)))
                return
            if btn.text_content().strip() != ARMED:
                out.append('%s: one tap shows %r, not %r' % (where, btn.text_content().strip(), ARMED))
            page.wait_for_timeout(3100)
            if btn.text_content().strip() != PAPER_LABEL:
                out.append('%s: the button reads %r 3 s after one tap, not back to %r' % (where, btn.text_content().strip(), PAPER_LABEL))
            if paper_screen(page) != 'gameScreen':
                out.append('%s: the paper left by itself after one tap' % where)
            # leave from the section banner, whose 2 s timer is pending: it must not bring a question back
            page.evaluate("currentQ = (typeof SECTION_STARTS !== 'undefined') ? SECTION_STARTS[1] : 18; showSectionBanner(currentQ)")
            btn.click()
            page.wait_for_timeout(400)
            btn.click()
            page.wait_for_timeout(200)
            if paper_screen(page) != 'startScreen':
                out.append('%s: two taps within 3 s did not reach the start screen (on %s)' % (where, paper_screen(page)))
            if 'game_completed' in page.evaluate('window.__ev'):
                out.append('%s: leaving fired game_completed' % where)
            if page.evaluate('window.__sub.length'):
                out.append('%s: leaving submitted to a leaderboard' % where)
            if page.evaluate('window.__hist.length'):
                out.append('%s: leaving recorded a score' % where)
            page.wait_for_timeout(2300)
            if page.evaluate("document.getElementById('questionArea').style.display") == 'block':
                out.append('%s: the section banner\'s timer brought a question back after leaving' % where)
            if paper_screen(page) != 'startScreen':
                out.append('%s: the page left the start screen by itself (now %s)' % (where, paper_screen(page)))
            paper_off_play(page, where + ' after leaving', out)
            if btn.text_content().strip() != PAPER_LABEL:
                out.append('%s: the button still reads %r after leaving' % (where, btn.text_content().strip()))
            # a fresh run
            page.locator('.start-btn').click()
            page.wait_for_function("document.getElementById('questionArea').style.display === 'block'", timeout=8000)
            st = page.evaluate("[currentQ, score, answers.length, document.getElementById('qCounter').textContent]")
            if st[:3] != [0, 0, 0] or not st[3].startswith('Q1 '):
                out.append('%s: Begin Practice after leaving is not a fresh run (currentQ, score, answers, counter = %s)' % (where, st))
            # the results screen: no exit button
            page.evaluate("showScreen('resultsScreen')")
            paper_off_play(page, where + ' results', out)
            page.evaluate("showScreen('gameScreen')")
            page.locator('a.back-link:visible').first.click()
            page.wait_for_load_state('load')
            path = re.sub(r'^https?://[^/]+', '', page.url).split('?')[0]
            if path != '/':
                out.append('%s: the home link went to %s, not the portal' % (where, path))
            for e in errors:
                out.append('%s: page error %s' % (where, e[:120]))
        finally:
            br.close()


def paper_fit(base, size, out):
    for slug in PAPERS:
        where = '%s %dx%d' % (slug, size[0], size[1])
        with sync_playwright() as pw:
            br, page, errors = open_page(pw, base, slug, size)
            try:
                page.locator('.start-btn').click()
                page.wait_for_function("document.getElementById('questionArea').style.display === 'block'", timeout=8000)
                check_controls(page, slug, where + ' question', out)
            finally:
                br.close()


def fit_size(base, size, out):
    for slug in GAMES:
        where = '%s %dx%d' % (slug, size[0], size[1])
        with sync_playwright() as pw:
            br, page, errors = open_page(pw, base, slug, size)
            try:
                scr = start_stage(page, out, where)
                check_controls(page, slug, where + ' ' + str(scr), out)
                scr = through_example(page, scr)
                if scr == 'game':
                    check_controls(page, slug, where + ' question', out)
            finally:
                br.close()


MULTI = 'scripts/fixtures/stage-exit-multi.html'
INLINE_GAME = 'scripts/fixtures/stage-exit-inline-game.html'


def multi_exit(base, slug, size, out, sources=None):
    """STAGE-EXIT-MULTI: data-game="#screenA,#screenB" on a page with two in-play screens and no HUD. The Stages button is
    hidden on the start screen, shown on each in-play screen, and leaving from the second screen runs the page's own path."""
    sources = dict(sources or {})
    sources.setdefault('page', read(os.path.join(ROOT, MULTI)))
    where = 'multi-screen fixture %dx%d' % size
    with sync_playwright() as pw:
        br, page, errors = open_page(pw, base, slug, size, sources)
        try:
            if page.evaluate(BTN_SHOWN):
                out.append('%s: the Exit button shows on the start screen' % where)
            for sid, go in (('screenA', '#goA'), ('screenB', '#toB')):
                page.evaluate("() => { MaffsLock.FRESH_MS = 0; }")
                page.locator(go).click()
                page.wait_for_timeout(100)
                if not page.evaluate(BTN_SHOWN):
                    out.append('%s: the Exit button does not show on #%s' % (where, sid))
                if not page.evaluate("(id) => document.getElementById(id).classList.contains('stage-exit-play')", sid):
                    out.append('%s: #%s is not marked stage-exit-play' % (where, sid))
            if page.evaluate(BTN_SHOWN):
                page.locator('.stage-exit-row .stage-exit-stages').click()
                page.wait_for_timeout(100)
            if page.evaluate("() => window.__left || 0") != 1:
                out.append('%s: leaving from the second screen did not run the page\'s own leave path once' % where)
            if page.evaluate(ACTIVE) != 'start':
                out.append('%s: after leaving from the second screen the page shows %s, not the start screen' % (where, page.evaluate(ACTIVE)))
            if page.evaluate(BTN_SHOWN):
                out.append('%s: the Exit button still shows after leaving' % where)
            out.extend('%s: page error %s' % (where, e) for e in errors)
        finally:
            br.close()


def inline_game_exit(base, slug, size, out, sources=None):
    """STAGE-EXIT-INLINE-ID: data-game="#game" on a page whose play screen is #game with no HUD. The inline row is the
    page's only control there, so the shared rule that hides the header row while #game is active must leave it
    showing: both the Exit button and the back link are on screen during play, and the button leaves."""
    sources = dict(sources or {})
    sources.setdefault('page', read(os.path.join(ROOT, INLINE_GAME)))
    where = 'inline-row fixture (#game, no HUD) %dx%d' % size
    with sync_playwright() as pw:
        br, page, errors = open_page(pw, base, slug, size, sources)
        try:
            if page.evaluate(BTN_SHOWN):
                out.append('%s: the Exit button shows on the start screen' % where)
            page.evaluate("() => { MaffsLock.FRESH_MS = 0; }")
            page.locator('#goGame').click()
            page.wait_for_timeout(100)
            if page.evaluate(ACTIVE) != 'game':
                out.append('%s: the play screen did not open' % where)
            if not page.evaluate("() => !!document.querySelector('.stage-exit-row.stage-exit-inline')"):
                out.append('%s: the row is not the inline one, so the fixture does not test the case' % where)
            if not page.evaluate(BTN_SHOWN):
                out.append('%s: the Exit button does not show on #game (the shared rule hides the inline row)' % where)
            if not page.evaluate(LINK_TXT):
                out.append('%s: the Back to Games link is not on screen on #game' % where)
            if page.evaluate(BTN_SHOWN):
                page.locator('.stage-exit-row .stage-exit-stages').click()
                page.wait_for_timeout(100)
            if page.evaluate("() => window.__left || 0") != 1:
                out.append('%s: the button did not run the page\'s own leave path once' % where)
            out.extend('%s: page error %s' % (where, e) for e in errors)
        finally:
            br.close()


def mutate(js=(), css=()):
    src = {'stage-exit.js': read(ASSETS['stage-exit.js']), 'stage-exit.css': read(ASSETS['stage-exit.css'])}
    for old, new in js:
        assert src['stage-exit.js'].count(old) == 1, old
        src['stage-exit.js'] = src['stage-exit.js'].replace(old, new)
    for old, new in css:
        assert src['stage-exit.css'].count(old) == 1, old
        src['stage-exit.css'] = src['stage-exit.css'].replace(old, new)
    return src


GO = "    var go = document.getElementById('menuBtn')"
PLANTS = [
    ('the stage button is never shown (example)', 'possibly-maybe',
     dict(css=[('body:has(#example.active) .stage-exit-row .stage-exit-stages{display:inline-flex}', 'body:has(#example.active) .stage-exit-row .stage-exit-stages{display:none}')]),
     r'no ".*" button on screen'),
    ('the stage button is never shown (HUD)', 'free-daily-pizza',
     dict(css=[('.hud .stage-exit-stages,.hud .stage-exit-home{display:inline-flex;', '.hud .stage-exit-stages,.hud .stage-exit-home{display:none;')]),
     r'no ".*" button on screen'),
    ('the back link is missing from the HUD', 'its-on-sale',
     dict(js=[('hud.appendChild(home);', 'void home;')]),
     r'Back to Games link is not on screen'),
    ('leaving fires game_completed', 'as-you-can-see',
     dict(js=[(GO, "    if (window.mfg) mfg('game_completed', {});\n" + GO)]),
     r'fired game_completed'),
    ('leaving submits to a board', 'possibly-maybe',
     dict(js=[(GO, "    if (window.MaffsLeaderboard) MaffsLeaderboard.submitScore('x', 'y', 1, 1);\n" + GO)]),
     r'submitted to a leaderboard'),
    ('leaving leaves a Next control running', 'bracket-factor',
     dict(js=[('MaffsNext.clear(wraps[i].parentNode);', 'void 0;')]),
     r'Next control (was left running|advanced)'),
    ('leaving does nothing', 'y-so-steep',
     dict(js=[('if (go) go.click();', 'void go;')]),
     r'did not reach the picker'),
    ('a page that lost the script tag', 'i-found-a-mark', 'NOSCRIPT', r'no ".*" button on screen'),
    ('a stage game\'s header row shows during a question', 'its-on-sale',
     dict(css=[('body:has(#game.active) .stage-exit-row:not(.stage-exit-inline){display:none}', 'body:has(#game.active) .stage-exit-row:not(.stage-exit-inline){display:flex}')]),
     r'header row shows during a question'),
    ('inline: the shared rule hides an inline row on #game again', 'its-on-sale',
     dict(css=[('body:has(#game.active) .stage-exit-row:not(.stage-exit-inline){display:none}', 'body:has(#game.active) .stage-exit-row{display:none}')]),
     r'does not show on #game'),
    ('paper: a single tap leaves', 'core-maths-paper2a',
     dict(js=[('if (!secondTap) { leave(); return; }', 'leave(); return;')]),
     r'one tap left the paper'),
    ('paper: leaving fires game_completed', 'core-maths-paper1',
     dict(js=[('    if (leaveName) {', "    if (window.mfg) mfg('game_completed', {});\n    if (leaveName) {")]),
     r'fired game_completed'),
    ('paper: the button opens with no fresh window', 'core-maths-paper2b',
     dict(js=[('if (on && !wasActive && window.MaffsLock) MaffsLock.fresh(row);', 'void wasActive;')]),
     r'open to a second click when the paper starts'),
    ('paper: the row hidden during play', 'core-maths-paper2c',
     dict(css=[('.stage-exit-row.stage-exit-inline{margin:.5rem 0}', '.stage-exit-row.stage-exit-inline{margin:.5rem 0}body:has(#gameScreen.active) .stage-exit-row{display:none}')]),
     r'no ".*" button on screen'),
    ('Pies hides its back link in play again', 'who-ate-all-the-pies',
     ('PAGE', [('.badge-row{text-align:center;min-height:0}\n', '.badge-row{text-align:center;min-height:0}\nbody.playing a.back-link{display:none}\n')]),
     r'Back to Games link is not on screen'),
    ('multi: stage-exit.js reads only the first screen', 'its-on-sale',
     dict(js=[('var games = document.querySelectorAll(gameSel);', 'var games = [].slice.call(document.querySelectorAll(gameSel), 0, 1);')]),
     r'does not show on #screenB'),
    ('multi: the second screen is never marked', 'its-on-sale',
     dict(js=[('for (var k = 0; k < games.length; k++) watch(games[k], row);', 'watch(games[0], row);')]),
     r'#screenB is not marked'),
]


def run_plant(p):
    what, slug, edit, want = p
    out = []
    runner = multi_exit if what.startswith('multi:') else inline_game_exit if what.startswith('inline:') else None
    if isinstance(edit, tuple) and edit[0] == 'PAGE':
        page_src = read(os.path.join(ROOT, 'games', slug, 'index.html'))
        for old, new in edit[1]:
            assert page_src.count(old) == 1, (slug, old)
            page_src = page_src.replace(old, new)
        srcs = {'page': page_src}
    elif edit == 'NOSCRIPT':
        page_src = read(os.path.join(ROOT, 'games', slug, 'index.html'))
        tag = re.search(r'\n?<script src="\.\./\.\./schools/assets/stage-exit\.js"[^>]*></script>', page_src)
        assert tag, slug
        srcs = {'page': page_src.replace(tag.group(0), '')}
    else:
        srcs = mutate(edit.get('js', ()), edit.get('css', ()))
    proc, base = bc.start_stub_server()
    try:
        (runner or (paper_exit if slug in PAPERS else exit_game))(base, slug, (375, 667), out, sources=srcs)
    finally:
        proc.terminate()
    hit = [g for g in out if re.search(want, g)]
    print('  self-test %-44s %s' % (what, ('caught: ' + hit[0][:80]) if hit else '*** MISSED ***' + (' (other: %s)' % out[0][:80] if out else '')))
    return bool(hit)


def main():
    ap = argparse.ArgumentParser()
    bc.shard_args(ap)
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    shard = bc.Shard(__file__, args)
    units = (['exempt', 'multi', 'inline-game'] + ['exit ' + g for g in GAMES] + ['paper ' + g for g in PAPERS] + ['fit %dx%d' % s for s in SIZES]
             + ['plant: ' + p[0] for p in PLANTS])
    if args.list_units:
        print('\n'.join(units))
        return 0
    mine = shard.pick(units)
    out = []
    ok = True
    proc, base = bc.start_stub_server()
    if 'exempt' in mine:
        with shard.unit('exempt'):
            for g in EXEMPT:
                src = read(os.path.join(ROOT, 'games', g, 'index.html'))
                if 'stage-exit' in src:
                    out.append('%s: is exempt by name but carries the stage-exit shell; take it out of EXEMPT' % g)
    try:
        if 'multi' in mine:
            with shard.unit('multi'):
                multi_exit(base, 'its-on-sale', (375, 667), out)
            print('stage-exit: a page with two in-play screens and no HUD (data-game a selector list): the button shows on each, leaves from the second')
        if 'inline-game' in mine:
            with shard.unit('inline-game'):
                inline_game_exit(base, 'its-on-sale', (375, 667), out)
            print('stage-exit: a play screen #game with no HUD keeps its inline row: the button shows and leaves')
        for g in GAMES:
            if 'exit ' + g in mine:
                with shard.unit('exit ' + g):
                    exit_game(base, g, (375, 667), out)
                print('stage-exit: %s left from the worked example and a question, to the picker and the portal' % g)
        for g in PAPERS:
            if 'paper ' + g in mine:
                with shard.unit('paper ' + g):
                    paper_exit(base, g, (375, 667), out)
                print('stage-exit: %s two-tap exit to the start screen, nothing recorded, a fresh run after' % g)
        for s in SIZES:
            if 'fit %dx%d' % s in mine:
                with shard.unit('fit %dx%d' % s):
                    fit_size(base, s, out)
                    paper_fit(base, s, out)
                print('stage-exit: both controls in view on all %d games and %d papers at %dx%d' % ((len(GAMES), len(PAPERS)) + s))
    finally:
        proc.terminate()
    for p in PLANTS:
        if 'plant: ' + p[0] in mine:
            with shard.unit('plant: ' + p[0]):
                ok = run_plant(p) and ok
    for f in out[:60]:
        print('FAIL  ' + f)
    if len(out) > 60:
        print('... and %d more' % (len(out) - 60))
    if out or not ok:
        print('stage-exit: FAILED')
        return 1
    print('stage-exit: OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
