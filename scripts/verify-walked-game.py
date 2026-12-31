#!/usr/bin/env python3
# ci-shards: Two-way tables game (BUS-REPLAY: no box outlined while answering, the chosen box is the answer box by mouse, keyboard and keypad, the cursor waiting in Stages 1 and 4, a wrong step costing one mark, no Stage 4 fraction written twice, the what-ifs from their own context, one column width at computer size; planted faults caught) | | 4
# ci-deps: games/walked-on-the-bus/index.html schools/assets/two-way-gen.js schools/assets/keypad.js schools/assets/large-screen.js schools/assets/answer.js
"""Plays games/walked-on-the-bus/index.html (next.md, BUS-REPLAY, 31 Dec 2026). The bank is checked by verify-two-way.py.

    python -X utf8 scripts/verify-walked-game.py            # the page, then the planted faults
"""
import argparse
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = '/games/walked-on-the-bus/index.html'
PAGE = os.path.join(ROOT, 'games', 'walked-on-the-bus', 'index.html')

COMPUTER = {'viewport': {'width': 1366, 'height': 650}}
PHONE = {'viewport': {'width': 390, 'height': 844}, 'has_touch': True, 'is_mobile': True}

WIDTHS = """() => {
  const t = document.querySelector('table.tw');
  return { cols: [...t.querySelectorAll('thead th')].map(h => Math.round(h.getBoundingClientRect().width)),
           rows: [...t.querySelectorAll('tbody tr')].map(r => Math.round(r.getBoundingClientRect().height)),
           head: parseFloat(getComputedStyle(t.querySelector('thead th')).fontSize),
           num: parseFloat(getComputedStyle(t.querySelector('tbody td')).fontSize),
           over: t.getBoundingClientRect().right > innerWidth + 1 }; }"""
LOAD = "([s, i]) => { const u = WB.ui; u.load(WB.gen.bank(s)[i]); }"


def same(values, slack=1):
    return max(values) - min(values) <= slack


class Caught(Exception):
    pass


def cell_input(page):
    return page.evaluate("""() => { const i = document.querySelectorAll('.tw input'); if (i.length !== 1) return null;
      return { key: i[0].closest('td').dataset.key, value: i[0].value, name: i[0].getAttribute('aria-label'), focus: document.activeElement === i[0] }; }""")


def answering(page, bad, touch):
    n = page.evaluate('() => WB.gen.bank(1).length')
    for i in range(n):
        page.evaluate(LOAD, [1, i])
        if page.locator('.tw td.hl').count():
            bad('stage 1: a box is outlined before the answer (item %d)' % i)
            break
    # Stages 1 and 4: the cursor is waiting (computer only); the answer outlines its box once marked
    page.evaluate(LOAD, [1, 0])
    focused = page.evaluate('() => document.activeElement.matches("#work input")')
    if focused == touch:
        bad('stage 1: the answer box %s focused when the question appears' % ('is' if focused else 'is not'))
    page.evaluate('() => WB.ui.answer(true)')
    if page.locator('.tw td.hl').count() != 1:
        bad('stage 1: the marked answer outlines %d boxes, 1 wanted' % page.locator('.tw td.hl').count())
    page.evaluate(LOAD, [4, 0])
    page.evaluate('() => WB.ui.answer(true)')
    page.wait_for_function('() => WB.ui.step() === "typed" && WB.ui.state() === "asking"')
    focused = page.evaluate('() => document.activeElement.matches("#work input")')
    if focused == touch:
        bad('stage 4: the typed answer %s focused' % ('is' if focused else 'is not'))


def boxes(page, bad, touch):
    # Stage 2: the tapped box is the answer box
    page.evaluate(LOAD, [2, 0])
    before = page.evaluate(WIDTHS)
    boxes = page.locator('.tw .cellbtn')
    keys = [boxes.nth(k).get_attribute('data-key') for k in range(boxes.count())]
    press = (lambda loc: loc.tap()) if touch else (lambda loc: loc.click())

    def type_in(digits):
        if touch:
            for d in digits:
                page.locator('#work .maffs-keypad-key[data-val="%s"]' % d).tap()
        else:
            page.keyboard.type(digits)

    press(page.locator('.tw .cellbtn[data-key="%s"]' % keys[0]))
    got = cell_input(page)
    if not got or got['key'] != keys[0]:
        return bad('stage 2: tapping a box does not put the answer box in it (%s)' % got)
    if not got['name'] or ('total' not in got['name'] and ',' not in got['name']):
        bad('stage 2: the box is not named by its row and column (%r)' % got['name'])
    if not touch and not got['focus']:
        bad('stage 2: the box in the table is not focused')
    if page.locator('#work .entry').count():
        bad('stage 2: a second answer box is still under the table')
    type_in('123')
    if (cell_input(page) or {}).get('value') != '123':
        bad('stage 2: typing does not go into the tapped box (%s)' % cell_input(page))
    after = page.evaluate(WIDTHS)
    if after['cols'] != before['cols']:
        bad('stage 2: the columns move when a box is opened and filled (%s then %s)' % (before['cols'], after['cols']))
    if len(keys) > 1:
        press(page.locator('.tw .cellbtn[data-key="%s"]' % keys[1]))
        got = cell_input(page)
        if not got or got['key'] != keys[1] or got['value'] != '':
            bad('stage 2: moving to another box keeps the number or the old box (%s)' % got)
    # a right answer typed in its box, marked by Enter or Check
    target = page.evaluate("""() => { const q = WB.ui.question(), k = WB.ui.known();
      const g = q.gaps.find(x => !k[x] && WB.gen.fillable(q, k, x)); return [g, String(WB.gen.valueOf(q.table, g))]; }""")
    if (cell_input(page) or {}).get('key') != target[0]:
        press(page.locator('.tw .cellbtn[data-key="%s"]' % target[0]))
    type_in(target[1])
    if touch:
        page.locator('#work #checkBtn').tap()
    else:
        page.keyboard.press('Enter')
    if page.evaluate('() => WB.ui.marks()') != 1:
        bad('stage 2: the right number typed in its box is not marked right')


def wrong_number(page, bad, touch):
    # Stage 3: a fact given as a fraction or percentage: the box to fill is the open input, and a wrong number
    # says what to do, then the sum, never the same line twice
    found = page.evaluate("""() => { const b = WB.gen.bank(3); for (let i = 0; i < b.length; i++) { const s = b[i].sentences.find(x => x.form !== 'number'); if (s) return [i, s.key]; } return null; }""")
    page.evaluate(LOAD, [3, found[0]])
    for _ in range(12):
        if page.evaluate('() => WB.ui.step()') == 'work':
            break
        page.evaluate('() => WB.ui.answer(true)')
        page.wait_for_function('() => WB.ui.state() === "asking"')
    got = cell_input(page)
    if page.evaluate('() => WB.ui.step()') != 'work' or not got:
        bad('stage 3: the box the fraction goes in is not the open input (%s)' % got)
    else:
        page.evaluate('() => WB.ui.answer(false)')
        lines = page.locator('.fb.wrong .slip, .fb.wrong .fb-work .w').all_inner_texts()
        if len(lines) < 2 or lines[1] in lines[0]:
            bad('stage 3: the wrong-number feedback repeats the sum (%s)' % lines)


def fractions(page, bad, touch):
    # Stage 4: no fraction written twice in one message, right or wrong, at either step, on every item
    seen = []
    for i in range(page.evaluate('() => WB.gen.bank(4).length')):
        for steps in ((False,), (True, True), (True, False)):
            page.evaluate(LOAD, [4, i])
            for k, right in enumerate(steps):
                if k:
                    page.wait_for_function('() => WB.ui.step() === "typed" && WB.ui.state() === "asking"')
                page.evaluate('(r) => WB.ui.answer(r)', right)
            text = page.evaluate("() => [...document.querySelectorAll('#feedback .fb-line, #feedback .fb-work .w')].map(e => e.textContent).join(' | ')")
            fracs = re.findall(r'\d+/\d+', text)
            if len(fracs) != len(set(fracs)):
                seen.append('stage 4 item %d: a fraction is written twice: %s' % (i, text))
    if seen:
        bad('%s (%d messages)' % (seen[0], len(seen)))


def wrong_steps(page, bad, touch):
    # a wrong step costs one mark, not the question: first, middle or last, the question still reaches its end,
    # the game fills no box but that step's, and one question_answered says it was not right first time
    page.evaluate('() => { window.__ev = []; window.mfg = (n, p) => window.__ev.push([n, p]); }')
    filled = '() => Object.values(WB.ui.known()).filter(Boolean).length'
    for s in (2, 3, 4):
        for item in (0, 1):
            page.evaluate(LOAD, [s, item])
            steps = 0
            while page.evaluate('() => WB.ui.state()') == 'asking' and steps < 30:
                page.evaluate('() => WB.ui.answer(true)')
                steps += 1
                page.wait_for_function('() => WB.ui.state() !== "right" || !!document.querySelector("#results.active") || !!document.querySelector("#feedback .whatif")', timeout=12000)
                if page.locator('#results.active, #feedback .whatif').count():
                    break
            for where in sorted({0, steps // 2, steps - 1}):
                page.evaluate(LOAD, [s, item])
                page.evaluate('() => { window.__ev.length = 0; }')
                for k in range(steps):
                    before = page.evaluate(filled)
                    wrong = k == where
                    page.evaluate('(r) => WB.ui.answer(r)', not wrong)
                    if wrong:
                        added = page.evaluate(filled) - before
                        if added > 1:
                            bad('stage %d item %d: a wrong step %d fills %d boxes' % (s, item, k, added))
                        button = page.locator('#feedback .fb-next button')
                        if not button.count():
                            bad('stage %d item %d: no Next after a wrong step %d' % (s, item, k))
                            break
                        button.click()
                    if k < steps - 1:
                        try:
                            page.wait_for_function('() => WB.ui.state() === "asking"', timeout=6000)
                        except Exception:
                            bad('stage %d item %d: the question ends at step %d of %d after a wrong step %d' % (s, item, k + 1, steps, where + 1))
                            break
                sent = [p for n, p in page.evaluate('() => window.__ev') if n == 'question_answered']
                if len(sent) != 1 or sent[0]['correct'] is not False:
                    bad('stage %d item %d: with step %d wrong, question_answered is %s' % (s, item, where + 1, sent))
                if page.evaluate('() => WB.ui.marks()') != steps - 1:
                    bad('stage %d item %d: %s marks for %d steps with one wrong' % (s, item, page.evaluate('() => WB.ui.marks()'), steps))


def whatifs(page, bad, touch):
    # the what-ifs: only the question's own context, never repeated in a round, Ramadan never without its reply
    for s in (1, 2):
        page.evaluate('(s) => WB.ui.start(s)', s)
        said = []
        for _ in range(80):
            ctx = page.evaluate('() => WB.ui.question().ctx')
            page.evaluate('() => WB.ui.answer(false)')
            lines = page.locator('#feedback .whatif p').all_inner_texts()
            if lines:
                own = page.evaluate('(c) => (WB.LINES[c] || []).concat(c === "lunch" ? WB.LINES.nolunch : []).map(x => [].concat(x))', ctx)
                plain = [lines[0].strip('\u201c\u201d')] + lines[1:]
                if plain not in own:
                    bad('a what-if that is not the %s context\'s own, or without its reply: %s' % (ctx, lines))
                if plain[0] in said:
                    bad('a what-if repeated in one round: %s' % plain[0])
                said.append(plain[0])
            page.locator('#feedback .fb-next button').click()
            page.wait_for_function('() => WB.ui.state() === "asking" || WB.ui.state() === "done"')
            if page.evaluate('() => WB.ui.state()') == 'done':
                break
        if not said and not touch:
            bad('stage %d: a whole round showed no what-if' % s)


def widths(page, bad, touch):
    # widths: one for every number column, one height for every row, in all four stages
    for s in (1, 2, 3, 4):
        count = page.evaluate('(s) => WB.gen.bank(s).length', s)
        for i in range(0, count, 6):
            page.evaluate(LOAD, [s, i])
            w = page.evaluate(WIDTHS)
            if w['over'] and not touch:
                bad('stage %d item %d: the table runs off the side' % (s, i))
            if not same(w['rows'], 2):
                bad('stage %d item %d: rows of different heights %s' % (s, i, w['rows']))
                break
            if not touch and not same(w['cols']):
                bad('stage %d item %d: columns of different widths %s' % (s, i, w['cols']))
                break
            if not touch and (w['head'] < 16 or w['num'] < 20):
                bad('stage %d item %d: headings %spx and numbers %spx (16 and 20 wanted)' % (s, i, w['head'], w['num']))
                break


SECTIONS = [answering, boxes, wrong_number, fractions, wrong_steps, whatifs, widths]
ON_PHONE = [answering, boxes, widths]        # the rest is the page's logic, the same at every size


def play(page, fails, name, first_only, sections):
    def bad(msg):
        fails.append('%s: %s' % (name, msg))
        if first_only:       # a plant needs one catch, not the rest of the game
            raise Caught()
    for section in sections:
        t = time.time()
        section(page, bad, name == 'phone')
        if not first_only:
            print('  %s %s: %.0f s' % (name, section.__name__, time.time() - t), flush=True)


def run(browser, base, size, name, sections, page_text=None):
    ctx = browser.new_context(**size)
    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    if page_text is not None:
        ctx.route(base + URL, lambda r: r.fulfill(body=page_text, content_type='text/html; charset=utf-8'))
    page = ctx.new_page()
    page.set_default_timeout(10000)
    fails, errs = [], []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto(base + URL)
    page.wait_for_function('() => window.WB')
    # the 300 ms guard against a stray second click is check-answer-lock's business, and the pause on a right answer is cut short
    page.evaluate('() => { MaffsLock.FRESH_MS = 0; const t = MaffsLock.timer; MaffsLock.timer = (fn, ms) => t(fn, 30); }')
    try:
        play(page, fails, name, page_text is not None, sections)
    except Caught:
        pass
    except Exception as e:  # a plant can leave the page unplayable: that is a catch, and is reported
        fails.append('%s: %s' % (name, str(e).split('\n')[0]))
    fails += ['%s: page error %s' % (name, e) for e in errs]
    ctx.close()
    return fails


PLANTS = [
    ('a box outlined while answering', answering, "R.hl = null; R.fresh = null;", "R.hl = 'g'; R.fresh = null;"),
    ('a separate answer box again', boxes, "var inp = document.createElement('input'), wrap = null;", "var inp = document.createElement('input'), wrap = null; o.cell = false;"),
    ('no cursor waiting', answering, 'if (box) box.focus({ preventScroll: true });', ''),
    ('a wrong step ends the question', wrong_steps, "      if (r.last) closeQuestion(false);\n", "      r.last = true; closeQuestion(false);\n"),
    ('a fraction written twice', fractions, "return right ? [countLine()] : [countLine(), 'So the fraction is ' + frac + '.'];", "return [frac + ' is ' + frac + '.'];"),
    ('a what-if from anywhere', whatifs, "var pool = (LINES[Q.ctx] || []).slice();", "var pool = [].concat(LINES.travel, LINES.pets);"),
    ('unequal columns', widths, "tab.classList.add('even'); tab.style.width = total + 'px';", 'cg.remove();'),
]


def main():
    ap = argparse.ArgumentParser()
    bc.shard_args(ap)
    args = ap.parse_args()
    # The units (CI parts, contract SHARD): each section of the page's check on a computer and on a phone, each section on
    # a fresh page, then each planted page. One size in one unit was 198 s, over the per-line limit.
    sizes = (('computer', COMPUTER, SECTIONS), ('phone', PHONE, ON_PHONE))
    units = ['%s: %s' % (n, f.__name__) for n, _, fs in sizes for f in fs] + ['plant: ' + p[0] for p in PLANTS]
    shard = bc.Shard(__file__, args)
    mine = shard.pick(units)
    text = open(PAGE, encoding='utf-8').read()
    for what, _, a, _ in PLANTS:
        assert text.count(a) == 1, 'the plant "%s" no longer finds its line' % what
    proc, base = bc.start_stub_server()
    fails, missed = [], []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for name, size, sections in sizes:
                for section in sections:
                    unit = '%s: %s' % (name, section.__name__)
                    if unit in mine:
                        with shard.unit(unit):
                            fails += run(browser, base, size, name, [section])
            for what, section, a, b in PLANTS:
                if 'plant: ' + what not in mine:
                    continue
                with shard.unit('plant: ' + what):
                    hit = run(browser, base, COMPUTER, 'computer', [section], text.replace(a, b))
                    print('  self-test %-36s %s' % (what, ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
                    if not hit:
                        missed.append(what)
            browser.close()
    finally:
        proc.terminate()
    for f in fails:
        print('FAIL  ' + f)
    if missed:
        print('FAIL  self-test: not caught: %s' % ', '.join(missed))
    print('FAILED' if fails or missed else 'PASS')
    return 1 if fails or missed else 0


if __name__ == '__main__':
    sys.exit(main())
