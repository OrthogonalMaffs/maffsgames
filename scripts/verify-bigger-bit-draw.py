#!/usr/bin/env python3
# ci-shards: Bigger Bit drawing (every number line a student draws in stages 2 to 4 and all of Stage 6 answered at 390x844 by drags, by tapping and by the keyboard, and at 1366x650 by drags; each named slip once, by tapping at 390x844; a drag from the wrong number and an arrow kept as a second end are planted) | | 2
# ci-deps: schools/assets/inequality-gen.js schools/assets/inequality-line.js games/bigger-bit/index.html schools/assets/plot.js
"""Drawing the answer in "But They've Got a Bigger Bit!" (next.md, BIGGER-BIT-REPLAY item 6).

The drawing wanted is read from the item: its answer for the right one, and each of its slips that is itself a drawing.
It is then made with the hands the page offers, never with BB.ui.submit: a pointer drag, taps and buttons, or keys.
In Stage 6 the parts of the x-axis wanted are worked out here from the item's own roots and whether it is between them.
The page is then asked only how it marked the step, and what reason it gave.
"""
import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import bank_common as bc  # noqa: E402

PAGE = '/games/bigger-bit/index.html'
RUNS = (((390, 844), 'drag'), ((390, 844), 'tap'), ((390, 844), 'keys'), ((1366, 650), 'drag'))
# Each named slip is drawn once, on the first item that has it, in this run only (CHECK-ROOM, 1 Jan 2027). Tapping: it can
# make every drawing the line can carry, so no slip is left undrawable.
SLIPS = ((390, 844), 'tap')
STAGES = (2, 3, 4, 6)


def val(end):
    return end['v'][0] / end['v'][1]


class Game:
    def __init__(self, browser, base, size, page_edit=None):
        self.ctx = browser.new_context(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce')
        self.ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(base)
                       else (bc.serve_real_font(r) if bc.is_font_cdn(r.request.url) else r.abort()))
        if page_edit:
            path, edit = page_edit
            src = (ROOT / path).read_text(encoding='utf-8')
            self.ctx.route(base + '/' + path, lambda r: r.fulfill(body=edit(src), content_type='text/javascript' if path.endswith('.js') else 'text/html'))
        self.pg = self.ctx.new_page()
        self.errors = []
        self.pg.on('pageerror', lambda e: self.errors.append(str(e)))
        self.pg.goto(base + PAGE)
        self.pg.wait_for_function('() => window.BB')
        self.pg.evaluate('() => { MaffsLock.FRESH_MS = 0; MaffsLock.timer = function () { return 0; }; }')

    def ev(self, js, arg=None):
        return self.pg.evaluate(js, arg)

    def open(self, stage, key, step):
        """The item on screen at the step of that name, the steps before it answered right."""
        self.ev('([s, k]) => BB.ui.load(BB.gen.bank(s).find(i => i.key === k))', [stage, key])
        for _ in range(4):
            try:
                self.pg.wait_for_function('BB.ui.state() === "asking"', timeout=8000)
            except Exception:
                raise AssertionError('%s step %s: the page is not asking: %s' % (key, step, self.ev('[BB.ui.state(), BB.ui.step(), BB.ui.question().key]')))
            if self.ev('BB.ui.step()') == step:
                return True
            self.ev('BB.ui.answer(true)')
            self.ev('() => { const b = document.getElementById("carryBtn"); if (b) b.click(); }')
        return False

    def marked(self):
        return self.ev('[BB.ui.state(), (document.querySelector("#feedback [data-help=reason]") || {}).textContent || ""]')

    # ---- the number line ----
    def line_xy(self, v, lo, hi):
        box = self.pg.locator('#work .maffs-ineqline-svg').bounding_box()
        # the picture is 360 units wide with 22 either side of the numbers, and its line is 40 units down a 78-unit height
        return box['x'] + (22 + (v - lo) / (hi - lo) * 316) / 360 * box['width'], box['y'] + 40 / 78 * box['height']

    def drag(self, a, b):
        m = self.pg.mouse
        m.move(*a)
        m.down()
        m.move((a[0] + b[0]) / 2, a[1], steps=2)
        m.move(*b, steps=2)
        m.up()

    def button(self, name, keys):
        loc = self.pg.locator('#work [data-btn="%s"]' % name)
        if keys:
            loc.focus()
            self.pg.keyboard.press('Enter')
        else:
            loc.click()

    def draw_line(self, q, mode, lo, hi, step=1):
        """Draw the inequality q ({lo, hi}) on the line in #work, which runs from lo to hi."""
        ends = [e for e in (q.get('lo'), q.get('hi')) if e]
        two = len(ends) == 2
        a = val(ends[0])
        way = 'right' if q.get('lo') else 'left'
        if mode == 'drag':
            to = val(ends[1]) if two else (hi if way == 'right' else lo)
            self.drag(self.line_xy(a, lo, hi), self.line_xy(to, lo, hi))
        elif mode == 'tap':
            self.pg.mouse.click(*self.line_xy(a, lo, hi))
            if two:
                self.button('two', False)
                self.pg.mouse.click(*self.line_xy(val(ends[1]), lo, hi))
            else:
                self.button('arrow-' + way, False)
        else:
            # by keys alone: Enter places an end (or changes the circle of the one chosen), the arrows move it
            svg = self.pg.locator('#work .maffs-ineqline-svg')
            press = self.pg.keyboard.press
            svg.focus()
            press('Enter')
            at = float(self.ev('() => document.querySelector("#work [data-end]").dataset.end'))

            def move(frm, to):
                svg.focus()
                for _ in range(round(abs(to - frm) / step)):
                    press('ArrowRight' if to > frm else 'ArrowLeft')
            move(at, a)
            if not ends[0]['strict']:
                press('Enter')
            if two:
                self.button('two', True)
                b = val(ends[1])
                move(a, b)
                if ends[1]['strict'] != ends[0]['strict']:
                    press('Enter')
            else:
                self.button('arrow-' + way, True)
            return
        # each circle starts open: a filled one is chosen by hand
        for e in ends:
            if not e['strict']:
                self.pg.mouse.click(*self.line_xy(val(e), lo, hi))

    # ---- the graph ----
    def draw_parts(self, parts, mode, roots):
        r0, r1 = roots
        root = lambda i: self.pg.locator('#plotHolder .xroot[data-root="%d"]' % i)

        def at(i):
            b = root(i).bounding_box()
            return b['x'] + b['width'] / 2, b['y'] + b['height'] / 2
        # where each part is reached from: (root, direction)
        way = {0: (0, -1), 1: (0, 1), 2: (1, 1)}
        for k in parts:
            i, d = way[k]
            if mode == 'drag':
                x, y = at(i)
                unit = (at(1)[0] - at(0)[0]) / (r1 - r0)
                self.drag((x, y), (x + max(26, unit) * d if k != 1 else at(1)[0], y))
            elif mode == 'tap':
                x0, y = at(0)
                x1 = at(1)[0]
                xs = {0: x0 - max(26, (x1 - x0) / (r1 - r0)), 1: (x0 + x1) / 2, 2: x1 + max(26, (x1 - x0) / (r1 - r0))}
                self.pg.mouse.click(*at(i))
                self.pg.mouse.click(xs[k], y)
            else:
                root(i).focus()
                self.pg.keyboard.press('ArrowLeft' if d < 0 else 'ArrowRight')

    def check(self, mode):
        b = self.pg.locator('#checkBtn')
        if b.is_disabled():
            return False
        if mode == 'keys':
            b.focus()
            self.pg.keyboard.press('Enter')
        else:
            b.click()
        return True


def key_of(item):
    """The drawing the item's answer asks for; a solved inequality (symbol and number) is turned into one here."""
    a = item['answer']
    if a.get('ineq'):
        return a['ineq']
    if a.get('sym') not in ('lt', 'gt', 'le', 'ge'):
        return None
    end = {'v': a['value'], 'strict': a['sym'] in ('lt', 'gt')}
    return {'lo': end, 'hi': None} if a['sym'] in ('gt', 'ge') else {'lo': None, 'hi': end}


def drawable(q, item, mode):
    """Whether this line can carry q: every end on a step and on the line, and, dragged, no second end on the last number
    (letting go there is an arrow)."""
    lo, hi = item['window']
    ends = [e for e in (q.get('lo'), q.get('hi')) if e]
    step = item.get('step') or 1
    on = all(lo <= val(e) <= hi and (val(e) / step) % 1 == 0 for e in ends)
    return on and not (mode == 'drag' and len(ends) == 2 and val(ends[1]) == hi)


def line_cases(item, mode):
    """(drawing, right?, reason wanted) for a drawn step: the answer, and every slip of the item that is a drawing."""
    key = key_of(item)
    cases = [(key, True, None)]
    for s in item.get('slips') or []:
        if s.get('ineq') and s['ineq'] != key and drawable(s['ineq'], item, mode):
            cases.append((s['ineq'], False, s['why']))
    return cases


def play(browser, base, size, mode, stages=STAGES, only=None, page_edit=None, slips=False):
    g = Game(browser, base, size, page_edit)
    fails, done, seen = [], 0, set()
    for stage in stages:
        items = g.ev('(s) => BB.gen.bank(s)', stage)
        for item in items:
            if only and done >= only:
                break
            tag = '%dx%d %s %s' % (size[0], size[1], mode, item['key'])
            if stage == 6:
                r0, r1 = item['roots']
                filled = item['sym'] in ('le', 'ge')
                right = [1] if item['between'] else [0, 2]
                wrong = slips and (item['between'], filled) not in seen      # wrong parts and ends: once per shape
                seen.add((item['between'], filled))
                for parts, ok in ((right, True), ([0, 2] if item['between'] else [1], False))[:2 if wrong else 1]:
                    if not g.open(6, item['key'], 'parts'):
                        fails.append(tag + ': the drawing step is never reached')
                        break
                    g.draw_parts(parts, mode, (r0, r1))
                    marked = g.check(mode) and g.marked()
                    if not marked or (marked[0] == 'right') != ok:
                        fails.append('%s: parts %s drawn were marked %s' % (tag, parts, marked))
                for choice, ok in ((filled, True), (not filled, False))[:2 if wrong else 1]:
                    if not g.open(6, item['key'], 'ends'):
                        fails.append(tag + ': the ends step is never reached')
                        break
                    for i in (0, 1):
                        c = g.pg.locator('#plotHolder .xend[data-end="%d"]' % i)
                        for _ in range(2 if choice else 1):
                            if mode == 'keys':
                                c.focus()
                                g.pg.keyboard.press('Enter')
                            else:
                                c.click()
                    marked = g.check(mode) and g.marked()
                    if not marked or (marked[0] == 'right') != ok:
                        fails.append('%s: %s ends were marked %s' % (tag, 'filled' if choice else 'open', marked))
                done += 1
                continue
            if item['kind'] not in ('draw', 'solve', 'twosided') or key_of(item) is None:
                continue
            lo, hi = item['window']
            if not drawable(key_of(item), item, mode):
                fails.append(tag + ': the answer cannot be drawn on its own line this way')
            cases = line_cases(item, mode)
            cases = cases[:1] + [c for c in cases[1:] if slips and (stage, c[2]) not in seen]
            seen.update((stage, c[2]) for c in cases[1:])
            for q, ok, why in cases:
                if not g.open(stage, item['key'], 'draw'):
                    fails.append(tag + ': the drawing step is never reached')
                    break
                g.draw_line(q, mode, lo, hi, item.get('step') or 1)
                marked = g.check(mode) and g.marked()
                if not marked or (marked[0] == 'right') != ok:
                    fails.append('%s: %s drawn was marked %s' % (tag, q, marked))
                elif why and why[:30] not in marked[1]:
                    fails.append('%s: the slip %r was told %r' % (tag, why[:40], marked[1][:60]))
            done += 1
        if len(fails) > 8:
            break
    fails += ['%s %s: page error %s' % (size, mode, e) for e in g.errors[:2]]
    g.ctx.close()
    return fails


def plant(a, b):
    def edit(src):
        assert src.count(a) == 1, a
        return src.replace(a, b)
    return edit


PLANTS = {
    'a drag starts one number out': ('schools/assets/inequality-line.js', plant('var from = drag.from, to = nearest(ev.clientX);', 'var from = drag.from + step, to = nearest(ev.clientX);')),
    'an arrow is kept as a second end': ('schools/assets/inequality-line.js', plant("if (to === max && to > from) state.dir = 'right';", "if (to === -999) state.dir = 'right';")),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    bc.shard_args(ap)
    args = ap.parse_args()
    from playwright.sync_api import sync_playwright
    units = ['%dx%d %s' % (s[0], s[1], m) for s, m in RUNS]
    if not args.no_selftest:
        units += ['plant: ' + n for n in PLANTS]
    shard = bc.Shard(__file__, args)
    mine = shard.pick(units)
    fails, ok = [], True
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for s, m in RUNS:
                name = '%dx%d %s' % (s[0], s[1], m)
                if name in mine:
                    with shard.unit(name):
                        fails += play(browser, base, s, m, slips=(s, m) == SLIPS)
                        print('  drawn %s: done' % name, flush=True)
            for n, edit in PLANTS.items():
                if 'plant: ' + n in mine:
                    with shard.unit('plant: ' + n):
                        hit = play(browser, base, RUNS[0][0], 'drag', stages=(2, 3), only=4, page_edit=edit)
                        ok = ok and bool(hit)
                        print('  self-test %-40s %s' % (n, ('caught: ' + hit[0][:100]) if hit else '*** MISSED ***'))
    finally:
        proc.terminate()
    for f in fails:
        print('FAIL  ' + f[:260])
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
