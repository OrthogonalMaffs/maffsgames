#!/usr/bin/env python3
# ci-line: RTFQ game (four stages played through; typed answers marked by hand-written expectations: format never marked, empty second box prompted, pi, misread lines; Friday's lines checked over every item; every answer-paper line tapped; four planted faults caught) |
# ci-deps: scripts/verify-rtfq.py games/rtfq/index.html schools/assets/rtfq-gen.js schools/assets/answer.js schools/assets/fraction-input.js schools/assets/firebase-leaderboard.js
"""Plays games/rtfq/index.html (docs/history/contracts/2026-12-29-rtfq.md, PR 2). The bank itself is checked by verify-rtfq.py.

The right answers typed here come from the item the page is showing; the expectations about HOW an entry is marked
(an unsimplified fraction is not marked, one box of two is prompted, a decimal without pi is wrong) are written here.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location('verify_rtfq', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify-rtfq.py'))
_bank = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_bank)
FRIDAY = _bank.FRIDAY                       # one copy of Jon's lines, with the bank's verifier

URL = '/games/rtfq/index.html'
PAGE = os.path.join(bc.ROOT, 'games', 'rtfq', 'index.html')
EVENTS = 'window.__ev = []; window.mfg = function (n, p) { window.__ev.push([n, p]); };'   # after analytics.js, which defines it
READ = '''() => ({state: RTFQ.ui.state(), marks: RTFQ.ui.marks(),
  slip: (document.querySelector("#feedback [data-help=reason]") || {}).textContent || "",
  msg: (document.querySelector(".entry-msg") || {}).textContent || "",
  work: document.querySelectorAll("#feedback .fb-work .w").length,
  ev: window.__ev.filter(e => e[0] === "question_answered").map(e => e[1].correct)})'''


def click(pg, sel):
    pg.locator(sel).first.click()


def pick(pg, q, right):
    """Click the step-1 control for the item on screen, as a student would."""
    step = pg.evaluate('RTFQ.ui.step()')
    if step == 'line':
        want, pool, box = str(q['wrong']), [str(i) for i in range(len(q['lines']))], '#script .line'
    else:
        want, pool, box = q['trap'], q['phrases'] if step == 'tap' else q['choices'], '#ask .phrase' if step == 'tap' else '#work .choice'
    val = want if right else [x for x in pool if x != want][0]
    for el in pg.locator(box).all():
        if el.get_attribute('data-val') == val:
            el.click()
            return
    raise AssertionError('no control for %r' % val)


def type_in(pg, values, pi=False):
    boxes = pg.locator('#work input:visible')
    for i, v in enumerate(values):
        boxes.nth(i).fill(v)
    if pi:
        click(pg, '#piBtn')
    click(pg, '#checkBtn')


def right_values(q):
    a = q['answer'] if isinstance(q['answer'], list) else [q['answer']]
    if q['kind'] in ('fraction', 'simplest'):
        return (a[0].split('/') + ['1'])[:2], False
    if q['kind'] == 'pi':
        return [a[0].replace('\u03c0', '')], True
    return a, False


# A stand-in for the Firebase SDK, so the initials box opens here as it does wherever the SDK loads (nothing is written:
# the host is not the live site). Without it a network that blocks the SDK shows no box, and the run passes by luck.
FAKE_SDK = """window.firebase = { initializeApp: function () { return {}; }, app: function () { return {}; },
  database: function () { return { ref: function () { return { push: function () { return Promise.resolve(); },
    once: function () { return Promise.resolve({ val: function () { return null; } }); } }; } }; } };"""


# Every item of the bank, answered right and wrong, as an odd and as an even question of a run, asking for each word
# line in turn: what Friday says is read off the page after each step.
SWEEP = """() => {
  const out = [], look = (rec) => {
    const fb = document.querySelector('#feedback'), f = [...fb.querySelectorAll('.friday')];
    const after = sel => f.length && [...fb.querySelectorAll(sel)].every(e => e.compareDocumentPosition(f[0]) & Node.DOCUMENT_POSITION_FOLLOWING);
    const nxt = fb.querySelector('.fb-next');
    out.push(Object.assign(rec, {n: f.length, text: f.length ? f[0].textContent : '', key: f.length ? f[0].dataset.line : '',
      below: !!after('.fb-line, .fb-work') && !!(f[0].compareDocumentPosition(nxt) & Node.DOCUMENT_POSITION_FOLLOWING)}));
  };
  for (const s of [1, 2, 3, 4]) for (const item of RTFQ.gen.bank(s)) {
    const q = JSON.parse(JSON.stringify(item).split('{N}').join('Sam').split('{S}').join('Alex'));
    for (const want of ['the', 'and', 'of', null]) for (const second of [false, true]) for (const right of [true, false]) {
      RTFQ.ui.prefer(want); RTFQ.ui.load(JSON.parse(JSON.stringify(q)), second);
      const before = document.querySelectorAll('#game .friday').length;
      for (let step = 0; step < 2; step++) {
        RTFQ.ui.answer(right);
        look({item: q, second, right, step, want, before});
        if (step === 0) { MaffsNext.clear(document.querySelector('#feedback')); if (!RTFQ.ui.advance()) break; }
      }
    }
  }
  RTFQ.ui.prefer(null);
  return out;
}"""


# RTFQ-PAPER: every line of every Stage 3 answer paper is tapped. The red circle goes round the wrong line whichever was
# tapped, another tap gets the dashed ring as well, the paper stays circled (and untappable) while the answer is typed,
# and nothing on screen numbers the lines. The calculator shows for Stage 4's typed step and nowhere else.
PAPER = r"""() => {
  const fails = [], $ = s => document.querySelector(s), all = s => Array.from(document.querySelectorAll(s));
  const marks = () => ({circled: all('#script .line').filter(l => l.querySelector('.circle')).map(l => l.dataset.val),
    ringed: all('#script .line.tapped').map(l => l.dataset.val)});
  const calc = () => !$('#calcWrap').hidden;
  const load = (s, i) => RTFQ.ui.load(JSON.parse(JSON.stringify(RTFQ.gen.bank(s)[i]).split('{N}').join('Sam').split('{S}').join('Alex')));
  RTFQ.gen.bank(3).forEach((q, i) => {
    q.lines.forEach((_, k) => {
      load(3, i);
      if (all('#script button.line').length !== q.lines.length) { fails.push(q.key + ': not every line is a button'); return; }
      if (marks().circled.length || calc()) fails.push(q.key + ': a circle or a calculator before any tap');
      $('#script .line[data-val="' + k + '"]').click();
      const m = marks(), want = k === q.wrong ? [] : [String(k)];
      if (String(m.circled) !== String(q.wrong) || String(m.ringed) !== String(want))
        fails.push(q.key + ': tapped ' + k + ', circled ' + m.circled + ', ringed ' + m.ringed + ' (wrong line ' + q.wrong + ')');
      if (/\bline \d/i.test($('#qcard').textContent)) fails.push(q.key + ': a line is referred to by number');
    });
    MaffsNext.clear($('#feedback')); RTFQ.ui.advance();
    if (all('#script button.line').length || String(marks().circled) !== String(q.wrong) || calc())
      fails.push(q.key + ': at the typed step the paper is not circled and fixed, or a calculator shows');
  });
  [1, 2, 4].forEach(s => {
    load(s, 0);
    if (calc()) fails.push('stage ' + s + ' step 1: a calculator shows');
    RTFQ.ui.toTyping();
    if (calc() !== (s === 4) || (s === 4 && !$('#calc button'))) fails.push('stage ' + s + ' typed step: calculator ' + calc());
    if (s > 1 && (all('#script .line').length === 0 || all('#script button').length || !$('#script .ans-val').textContent.trim()))
      fails.push('stage ' + s + ': the paper is missing, tappable, or has no answer on its answer line');
  });
  return fails;
}"""


def friday_faults(rows):
    """Rules 1 to 3 of RTFQ-FRIDAY, on what was shown."""
    fails, shown, per_question = [], set(), {}
    for i, r in enumerate(rows):
        q, where = r['item'], '%s step %d' % (r['item']['key'], r['step'] + 1)
        if r['before']:
            fails.append('%s: a joke is on screen before any step is marked' % where)
        if not r['n']:
            continue
        key, text = r['key'], re.sub(r'\s*\u2014 Friday$', '', r['text']).strip('\u201c\u201d')
        if r['text'].startswith('\u201c'):
            text = r['text'][1:-1]
        shown.add(key)
        stem = q['q'].replace('[[', '').replace(']]', '')
        trap = str(q.get('trap') or '')
        if r['n'] > 1 or r['step'] != (1 if r['second'] else 0):
            fails.append('%s: %d jokes, or a joke on the wrong step of an %s question' % (where, r['n'], 'even' if r['second'] else 'odd'))
        if not r['below']:
            fails.append('%s: the joke is not below the reason and the working' % where)
        if text != FRIDAY.get(key):
            fails.append('%s: %r is not the approved line %r' % (where, text, key))
        word = {'the': 'the', 'and': 'and', 'of': 'of'}.get(key)
        if word:
            has = lambda s: re.search(r'(?<![A-Za-z])%s(?![A-Za-z])' % word, s, re.I)
            if r['step'] or q['stage'] == 3 or not has(stem) or has(trap):
                fails.append('%s: %r said, with the word absent from the question or in its trap phrase %r' % (where, key, trap))
        if key == 'stop' and not (r['step'] == 0 and q['stage'] != 3 and re.search(r'\.(\s|$)', stem)):
            fails.append('%s: the full stop line without one' % where)
        if key == 'qmark' and not (r['step'] == 0 and q['stage'] != 3 and '?' in stem):
            fails.append('%s: the question mark line without one' % where)
        if key == 'equals' and not (r['step'] == 0 and q['stage'] == 3 and '=' in ' '.join(q['lines'])):
            fails.append('%s: the equals line without one' % where)
        if key == 'lastline' and not (r['step'] == 0 and q['stage'] == 3 and q['wrong'] != len(q['lines']) - 1):
            fails.append('%s: the last-line line when the wrong line is the last' % where)
        if key == 'zero' and not ('=' in stem and re.search(r'solve|solution', stem, re.I)):
            fails.append('%s: the multiply-by-zero line with no equation to solve' % where)
        if (key.startswith('right') and not (r['step'] == 1 and r['right'])) or (key.startswith('wrong') and not (r['step'] == 1 and not r['right'])):
            fails.append('%s: %r said after the wrong step or outcome' % (where, key))
    return fails, shown


def friday_run(pg):
    """A run of four stages: no line twice in a stage, the start line quoted until one is finished and signed after."""
    fails = []
    start = pg.evaluate('document.querySelector("#startLine").textContent')
    if start != '\u201c%s\u201d' % FRIDAY['start']:
        fails.append('start line before any stage is finished: %r' % start)
    for stage in (1, 2, 3, 4):
        said = pg.evaluate("""(n) => { RTFQ.ui.start(n); const said = [];
          for (let k = 0; k < 8; k++) for (let step = 0; step < 2; step++) {
            RTFQ.ui.answer(k % 3 !== 0);
            const f = document.querySelector('#feedback .friday'); if (f) said.push(f.dataset.line);
            MaffsNext.clear(document.querySelector('#feedback')); RTFQ.ui.advance();
          }
          return said; }""", stage)
        if len(said) != len(set(said)) or len(said) < 4:
            fails.append('stage %d run: a line repeated, or fewer than four said: %s' % (stage, said))
        res = pg.evaluate('({l: document.querySelector("#resLine").textContent, a: document.querySelector("#results .riddle").textContent})')
        if res['a'] != 'The horse is called Friday.' or not res['l'].endswith('\u2014 Friday') or res['l'][:-9] not in [FRIDAY[k] for k in ('resAll', 'resHalf', 'resUnder')]:
            fails.append('stage %d results: %s' % (stage, res))
        pg.evaluate("document.querySelector('#mfg-initials-overlay .mfg-ini-skip') && document.querySelector('#mfg-initials-overlay .mfg-ini-skip').click()")
    pg.evaluate("document.querySelector('#menuBtn').click()")
    start = pg.evaluate('document.querySelector("#startLine").textContent')
    if start != '%s \u2014 Friday' % FRIDAY['start']:
        fails.append('start line after a stage is finished: %r' % start)
    return fails


def next_button(pg):
    pg.locator('#feedback .fb-next button').click()


def check(page_edit=None, quick=False):
    from playwright.sync_api import sync_playwright
    fails = []
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 360, 'height': 640})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
            ctx.route('**/firebasejs/**', lambda r: r.fulfill(content_type='application/javascript',
                      body=FAKE_SDK if 'firebase-app' in r.request.url else ''))
            if page_edit:
                src = page_edit(open(PAGE, encoding='utf-8').read())
                ctx.route(base + URL, lambda r: r.fulfill(body=src, content_type='text/html'))
            pg = ctx.new_page()
            errors = []
            pg.on('pageerror', lambda e: errors.append(str(e)))
            pg.goto(base + URL)
            pg.wait_for_function('window.RTFQ')
            pg.evaluate(EVENTS)

            def load(stage, expr):
                """Put one item of a stage on screen; expr picks it from the bank (names filled by session is not needed)."""
                pg.evaluate('([s, e]) => { window.__ev.length = 0; const i = RTFQ.gen.bank(s).filter(new Function("i", "return " + e))[0];'
                            ' RTFQ.ui.load(JSON.parse(JSON.stringify(i).split("{N}").join("Sam").split("{S}").join("Alex"))); }', [stage, expr])
                return pg.evaluate('RTFQ.ui.question()')

            def to_typing(q):
                pick(pg, q, True)
                next_button(pg)

            def case(name, stage, expr, values, pi, expect):
                q = load(stage, expr)
                to_typing(q)
                v = values(q) if callable(values) else values
                type_in(pg, v, pi)
                got = pg.evaluate(READ)
                bad = expect(q, got)
                if bad:
                    fails.append('%s: %s (state %s, message %r, slip %r, events %s)' % (name, bad, got['state'], got['msg'], got['slip'][:60], got['ev']))

            def marked(ok):
                return lambda q, g: None if g['state'] == 'marked' and g['ev'] == [ok] else 'expected a mark of %s' % ok

            def not_marked(q, g):
                return None if g['state'] == 'asking' and g['msg'] and g['ev'] == [] else 'expected a message and no mark'

            def misread_line(q, g):
                return None if g['ev'] == [False] and g['slip'] == q['says'] and g['work'] > 0 else 'expected the misreading\'s own line and the working'

            simplest = 'i.kind === "simplest"'
            case('an unsimplified fraction', 1, simplest, lambda q: q['misread'].split('/'), False, not_marked)
            case('the simplest form', 1, simplest, lambda q: q['answer'].split('/'), False, marked(True))
            case('an equal fraction where any form will do', 1, 'i.kind === "fraction"',
                 lambda q: [str(3 * int(x)) for x in q['answer'].split('/')], False, marked(True))
            case('money to the penny', 1, 'i.t === "change"', lambda q: [q['answer']], False, marked(True))
            case('the cost typed for the change', 1, 'i.t === "change"', lambda q: [q['misread']], False, misread_line)
            case('one box of two solutions', 4, 'i.kind === "roots"', lambda q: [q['answer'][0], ''], False, not_marked)
            case('the two solutions in the other order', 4, 'i.kind === "roots"', lambda q: q['answer'][::-1], False, marked(True))
            case('one solution typed twice', 4, 'i.kind === "roots"', lambda q: [q['answer'][0]] * 2, False, marked(False))
            case('x only for coordinates', 4, 'i.kind === "point"', lambda q: [q['answer'][0], ''], False, not_marked)
            case('coordinates swapped', 4, 'i.kind === "point" && i.answer[0] !== i.answer[1]', lambda q: q['answer'][::-1], False, marked(False))
            case('the number with pi', 4, 'i.kind === "pi"', lambda q: right_values(q)[0], True, marked(True))
            case('the number without pi', 4, 'i.kind === "pi"', lambda q: right_values(q)[0], False, marked(False))
            case('the decimal for in terms of pi', 4, 'i.kind === "pi"', lambda q: [q['misread']], False, misread_line)

            def below(stage, step):
                """At 360 by 640, after a wrong step: Next is on screen and nothing scrolls sideways."""
                pg.wait_for_timeout(350)
                bottom, high, wide = pg.evaluate('(() => { const r = document.querySelector("#feedback .fb-next button").getBoundingClientRect();'
                                                 ' return [r.bottom, window.innerHeight, document.documentElement.scrollWidth - window.innerWidth]; })()')
                if bottom > high - 40 or wide > 0:     # 40px: the site footer
                    fails.append('stage %d step %d wrong: Next ends at %d of %d, sideways %d' % (stage, step, bottom, high, wide))

            if quick in (False, 'paper'):
                fails.extend(pg.evaluate(PAPER)[:8])

            if quick not in ('typed', 'paper'):
                if not quick:
                    fails.extend(friday_run(pg))
                found, shown = friday_faults(pg.evaluate(SWEEP))
                fails.extend(found[:8])
                if not quick and set(FRIDAY) - {'start', 'resAll', 'resHalf', 'resUnder'} - shown:
                    fails.append('lines never said over the whole bank: %s' % sorted(set(FRIDAY) - {'start', 'resAll', 'resHalf', 'resUnder'} - shown))

            for stage in (() if quick else (1, 2, 3, 4)):
                # a whole stage, right all through, by the page's own controls
                pg.evaluate('(n) => { window.__ev.length = 0; RTFQ.ui.start(n); }', stage)
                for n in range(8):
                    q = pg.evaluate('RTFQ.ui.question()')
                    to_typing(q)
                    values, pi = right_values(q)
                    type_in(pg, values, pi)
                    g = pg.evaluate(READ)
                    if g['state'] != 'marked' or not g['slip'] or g['work']:
                        fails.append('stage %d %s: the right answer %s gave state %s, message %r' % (stage, q['key'], values, g['state'], g['msg']))
                        break
                    next_button(pg)
                done = pg.evaluate('({s: RTFQ.ui.state(), m: RTFQ.ui.marks(), ev: window.__ev.filter(e => e[0] === "question_answered").map(e => e[1].correct)})')
                if done != {'s': 'done', 'm': 16, 'ev': [True] * 8}:
                    fails.append('stage %d played right gave %s' % (stage, done))
                # the initials box is up as soon as the results are, over Play again and Next stage, so it cannot open later
                # over a question; Skip it, as a student would, before anything else is pressed
                skip = pg.locator('#mfg-initials-overlay .mfg-ini-skip')
                if skip.count() != 1:
                    fails.append('stage %d finished: %d initials boxes over the results, expected 1' % (stage, skip.count()))
                    break
                skip.click()
                pg.wait_for_selector('#mfg-initials-overlay', state='detached')
                # both steps wrong: the slip and Next each time, the working only once the answer can be shown, one event
                pg.evaluate('(n) => { window.__ev.length = 0; RTFQ.ui.start(n); RTFQ.ui.answer(false); }', stage)
                below(stage, 1)
                first = pg.evaluate(READ)
                if len(first['slip']) < 15 or first['work'] or first['ev']:
                    fails.append('stage %d step 1 wrong: slip %r, %d working lines, events %s' % (stage, first['slip'][:40], first['work'], first['ev']))
                next_button(pg)
                pg.evaluate('RTFQ.ui.answer(false)')
                below(stage, 2)
                second = pg.evaluate(READ)
                if len(second['slip']) < 10 or not second['work'] or second['ev'] != [False]:
                    fails.append('stage %d step 2 wrong: slip %r, %d working lines, events %s' % (stage, second['slip'][:40], second['work'], second['ev']))
                # every tappable control is at least 44 px tall and reachable by keyboard (a real button)
                pg.evaluate('(n) => RTFQ.ui.start(n)', stage)
                small = pg.evaluate('Array.prototype.filter.call(document.querySelectorAll(".phrase, .choice, .line"), e => e.offsetParent && e.tagName === "BUTTON" && e.getBoundingClientRect().height < 43.5).length')
                if small:
                    fails.append('stage %d: %d tappable controls under 44 px' % (stage, small))
            if errors:
                fails.append('page errors: %s' % errors[:3])
            browser.close()
    finally:
        proc.terminate()
    return fails


def plant_marks_the_format(src):
    a = "if (r === 'format') return { message: A.message('format', raw[0], { fraction: 'simplest' }) };"
    assert src.count(a) == 1
    return src.replace(a, '')


def plant_the_in_the_trap(src):
    a = "return re.test(text) && !re.test(String(Q.trap || ''));"
    assert src.count(a) == 1
    return src.replace(a, 'return re.test(text);')


def plant_pi_ignored(src):
    a = "if (r === 'correct' && !v.pi) r = 'wrong';"
    assert src.count(a) == 1
    return src.replace(a, '')


def plant_circles_the_tap(src):
    a = "if (b.dataset.val === String(Q.wrong)) {"
    assert src.count(a) == 1
    return src.replace(a, "if (b.dataset.val === (tapped === undefined ? String(Q.wrong) : tapped)) {")


def main():
    fails = check()
    for f in fails:
        print('  FAIL ', f)
    if fails:
        print('verify-rtfq-game: %d failure(s)' % len(fails))
        return 1
    missed = [p.__name__ for p in (plant_marks_the_format, plant_pi_ignored) if not check(p, quick='typed')]
    if not any('trap phrase' in f for f in check(plant_the_in_the_trap, quick=True)):
        missed.append('plant_the_in_the_trap')
    if not any('circled' in f for f in check(plant_circles_the_tap, quick='paper')):
        missed.append('plant_circles_the_tap')
    for name in missed:
        print('  FAIL  plant not caught:', name)
    if missed:
        return 1
    print('verify-rtfq-game: PASS. 4 stages played, 13 marking cases, every line of the 48 Stage 3 papers tapped, Friday over all 192 items, 4 of 4 plants caught.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
