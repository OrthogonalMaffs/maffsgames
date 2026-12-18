#!/usr/bin/env python3
# ci-line: Regression Rumble (every figure recomputed from the scenario's own points; fault-injection self-test) |
"""Independent verification of regression-rumble's statistics (todo 1.26, contract REGRESSION-RUMBLE-DATA).

The game is WITHDRAWN (30 Sep 2026): it reads the kept game at games/regression-rumble/_withdrawn.html, not the holding
page. Relisting is canon SR-21, after Jon has played the rebuild.

Every scenario (core 12, alevel 14, level4 14) is built by the page from a spec (context, n, axes, the strength it aims
at, a seed): the points, then every figure the page states or marks, computed from those points. This verifier asks the
page only for the points and the figures it states, and recomputes everything with scripts/stats_common.py (exact
Fractions, no number taken from the page):
  - the sums (n, sum x, sum y, sum x^2, sum y^2, sum xy) the page states, and the r they give, to 2 d.p., against the
    stated r; the points' r within 0.03 of the strength the spec aims at and in the same strength band;
  - the least-squares line against the page's full-precision fit, and the shown equation against it to 3 significant
    figures; the gradient's sign against r's;
  - every point strictly inside both axes (none clipped to an edge);
  - the critical value (exact 5% two-tailed PMCC value for n, 4 d.p.) and `sig` = |r| > cv, where the scenario has one;
  - the prediction predictY = a + b x predictX from the shown equation, and sq4Type against whether sq4X lies in xRange;
  - Level 4's marked answers (Calculate b and a, Calculate r) against the exact values from the sums;
  - the page rendered at every level, logging what the canvas writes: before the student is asked to calculate b and a
    (Level 4, first sub-question), the line's equation must not be on screen.

    python scripts/verify-regression-rumble.py [--no-selftest]
"""
import argparse
import copy
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import stats_common as st  # noqa: E402

SLUG = 'regression-rumble'
COUNTS = {'core': 12, 'alevel': 14, 'level4': 14}
R_TOL = 0.03          # the points' r against the strength the spec aims at
SUM_KEYS = (('sumX', 1), ('sumY', 2), ('sumX2', 3), ('sumY2', 4), ('sumXY', 5))


def band(r):
    a = abs(r)
    return 'weak' if a < 0.4 else 'moderate' if a < 0.7 else 'strong' if a < 0.9 else 'very strong'


def sig3(v):
    return float('%.3g' % v)


class Report:
    def __init__(self):
        self.fails = []

    def fail(self, sid, what, detail):
        self.fails.append('%s %s: %s' % (sid, what, detail))


def check_scenario(rep, level, sc):
    sid, n = sc['id'], sc['n']
    pts = sc['points']
    xs, ys = [p['x'] for p in pts], [p['y'] for p in pts]
    if len(pts) != n:
        rep.fail(sid, 'points', 'n = %s but %d points' % (n, len(pts)))
        return
    (x0, x1), (y0, y1) = sc['xRange'], sc['yRange']
    edge = [p for p in pts if not (x0 < p['x'] < x1 and y0 < p['y'] < y1)]
    if edge:
        rep.fail(sid, 'scatter', '%d of %d points on or outside the edge of the axes, e.g. %s' % (len(edge), n, edge[0]))
    try:
        s = st.pmcc_from_sums(*st.sums(xs, ys))
    except st.SumsError as e:
        rep.fail(sid, 'points', 'impossible: %s' % e)
        return
    r_true, a, b = s['r'], float(s['a']), float(s['b'])
    exact = st.sums(xs, ys)
    for key, k in SUM_KEYS:
        if abs(float(exact[k]) - sc[key]) > 1e-6 * max(1, abs(sc[key])):
            rep.fail(sid, 'sums', '%s stated %s, the points give %s' % (key, sc[key], float(exact[k])))
    if st.fmt(r_true, 2) != st.fmt(sc['r'], 2):
        rep.fail(sid, 'r', 'stated %s, the points give %s' % (sc['r'], st.fmt(r_true, 4)))
    if abs(r_true - sc['rTarget']) > R_TOL or band(r_true) != band(sc['rTarget']):
        rep.fail(sid, 'scatter', 'aims at r = %s (%s), the points have r = %.3f (%s)'
                 % (sc['rTarget'], band(sc['rTarget']), r_true, band(r_true)))
    if (b > 0) != (r_true > 0):
        rep.fail(sid, 'sign', 'r = %.3f but gradient b = %s' % (r_true, b))
    if abs(sc['fit']['a'] - a) > 1e-6 * max(1, abs(a)) or abs(sc['fit']['b'] - b) > 1e-6 * max(1, abs(b)):
        rep.fail(sid, 'line', 'the page fits y = %s + %sx, the points give y = %.6g + %.6gx' % (sc['fit']['a'], sc['fit']['b'], a, b))
    if sc['equation']['a'] != sig3(a) or sc['equation']['b'] != sig3(b):
        rep.fail(sid, 'line', 'shown y = %s + %sx, the points give (3 s.f.) y = %s + %sx'
                 % (sc['equation']['a'], sc['equation']['b'], sig3(a), sig3(b)))
    if 'cv' in sc:
        want = st.r_cv_txt(n, 0.05)
        if st.fmt(sc['cv'], 4) != want:
            rep.fail(sid, 'critical value', 'stated %s, exact 5%% two-tail for n = %d is %s' % (sc['cv'], n, want))
        if bool(sc.get('sig')) != (abs(float(st.fmt(r_true, 2))) > sc['cv']):
            rep.fail(sid, 'significance', 'sig = %s, but |r| = %.4f vs cv %s' % (sc.get('sig'), abs(r_true), sc['cv']))
        if abs(abs(r_true) - sc['cv']) < 0.02:
            rep.fail(sid, 'significance', '|r| = %.4f is within 0.02 of the critical value %s: too close to call at 2 d.p.' % (abs(r_true), sc['cv']))
    elif level != 'core':
        rep.fail(sid, 'critical value', 'a %s scenario with no critical value' % level)
    pred = sc['equation']['a'] + sc['equation']['b'] * sc['predictX']
    if abs(pred - sc['predictY']) > 0.006:
        rep.fail(sid, 'prediction', 'predictY = %s, the shown equation gives %.3f at x = %s' % (sc['predictY'], pred, sc['predictX']))
    if not (x0 <= sc['predictX'] <= x1):
        rep.fail(sid, 'prediction', 'predictX = %s is outside the data %s' % (sc['predictX'], sc['xRange']))
    inside = x0 <= sc['sq4X'] <= x1
    if (sc['sq4Type'] == 'interpolation') != inside:
        rep.fail(sid, 'reliability', 'sq4Type %s, but x = %s is %s %s' % (sc['sq4Type'], sc['sq4X'],
                                                                          'inside' if inside else 'outside', sc['xRange']))


def check_marking(rep, marking):
    """Level 4's marked answers, from the page's own sub-question objects, against the exact values from the sums."""
    for row in marking:
        sc = row['sc']
        sid = sc['id']
        s = st.pmcc_from_sums(sc['n'], sc['sumX'], sc['sumY'], sc['sumX2'], sc['sumY2'], sc['sumXY'])
        b, a, r = float(s['b']), float(s['a']), s['r']
        if abs(row['b'] - sig3(b)) > 1e-9 or abs(row['a'] - sig3(a)) > 1e-9:
            rep.fail(sid, 'marking', 'Calculate b and a is keyed b = %s, a = %s; the sums give %s, %s (3 s.f.)' % (row['b'], row['a'], sig3(b), sig3(a)))
        if abs(row['r'] - round(r + 1e-12, 2)) > 1e-9:
            rep.fail(sid, 'marking', 'Calculate r is keyed %s; the sums give %.4f' % (row['r'], r))
        # a student working to 3 s.f. throughout must be accepted, and the neighbouring digit must not be
        if not (row['tolB'] >= 0.005 * abs(b)):
            rep.fail(sid, 'marking', 'b tolerance %s is under half a unit of the third figure of %s' % (row['tolB'], b))
        if not (row['tolB'] <= 0.03 * abs(b) + 0.0006):
            rep.fail(sid, 'marking', 'b tolerance %s is too lax for b = %s' % (row['tolB'], b))
        xbar = sc['sumX'] / sc['n']
        if not (row['tolA'] >= 0.0049 * abs(b) * abs(xbar)):
            rep.fail(sid, 'marking', 'a tolerance %s is under the error from rounding b to 3 s.f. (%.4g)' % (row['tolA'], 0.0049 * abs(b) * abs(xbar)))


def check_bank(rep, bank):
    for level, scs in bank.items():
        if len(scs) != COUNTS[level]:
            rep.fail(level, 'count', '%d scenarios, want %d' % (len(scs), COUNTS[level]))
        ids = [sc['id'] for sc in scs]
        if len(set(ids)) != len(ids):
            rep.fail(level, 'ids', 'a scenario id is repeated')
        for sc in scs:
            check_scenario(rep, level, sc)


RENDER_JS = """async (level) => {
  if (typeof katex === 'undefined') window.katex = {renderToString: t => t};
  window.__texts = [];
  const orig = CanvasRenderingContext2D.prototype.fillText;
  CanvasRenderingContext2D.prototype.fillText = function (t, x, y) { window.__texts.push(String(t)); return orig.apply(this, arguments); };
  const out = [];
  for (const sc of SCENARIOS[level]) {
    state.level = level; state.scenarios = [sc]; state.currentIdx = 0; state.score = 0;
    window.__texts = [];
    try { loadScenario(); } catch (e) { out.push({id: sc.id, error: String(e)}); continue; }
    const first = state.subQuestions[0];
    out.push({id: sc.id, firstLabel: first.label, texts: window.__texts.slice()});
  }
  CanvasRenderingContext2D.prototype.fillText = orig;
  return out;
}"""


MARKING_JS = """() => SCENARIOS.level4.map(sc => {
  if (typeof katex === 'undefined') window.katex = {renderToString: t => t};
  state.level = 'level4';
  const q7 = buildSQ7(sc), q8 = buildSQ8(sc);
  return {sc: JSON.parse(JSON.stringify(sc)), b: q7.answer1, a: q7.answer2, tolB: q7.tolerance1, tolA: q7.tolerance2, r: q8.answer};
})"""


def check_rendered(rep, rendered):
    for level, rows in rendered.items():
        for row in rows:
            if row.get('error'):
                rep.fail(row['id'], 'render', row['error'])
                continue
            asks_line = row['firstLabel'] == 'Calculate b and a'
            eq = [t for t in row['texts'] if t.startswith('y = ')]
            if asks_line and eq:
                rep.fail(row['id'], 'picture (before answering)',
                         'the first question asks for b and a, and the canvas already shows %r' % eq[0])


def load_and_render(patch_js=None):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            page = browser.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/' + SLUG + '/_withdrawn.html?cb=verify', wait_until='load', timeout=20000)
            page.wait_for_function('typeof SCENARIOS !== "undefined" && typeof loadScenario === "function"', timeout=8000)
            if patch_js:
                page.evaluate(patch_js)
            bank = page.evaluate('JSON.parse(JSON.stringify(SCENARIOS))')
            rendered = {lv: page.evaluate(RENDER_JS, lv) for lv in bank}
            marking = page.evaluate(MARKING_JS)
            browser.close()
            if errors:
                sys.exit('page errors while rendering: %s' % '; '.join(errors))
            return bank, rendered, marking
    finally:
        proc.terminate()
        proc.wait()


def selftest(bank, rendered, marking):
    lines, ok = [], True
    base = Report()
    check_bank(base, bank)
    check_rendered(base, rendered)
    check_marking(base, marking)

    def expect(name, rep_fn):
        nonlocal ok
        rep = Report()
        rep_fn(rep)
        rep.fails = [f for f in rep.fails if f not in base.fails]
        caught = bool(rep.fails)
        ok = ok and caught
        lines.append('  self-test %-34s %s' % (name, ('caught: ' + rep.fails[0][:110]) if caught else '*** MISSED ***'))

    def mutated(fn):
        b = copy.deepcopy(bank)
        fn(b)
        return b

    def wrong_cv(b):
        b['alevel'][0]['cv'] = 0.4683           # AL1, n = 20: the n = 18 value
    expect('wrong critical value (AL1)', lambda rep: check_bank(rep, mutated(wrong_cv)))

    def wrong_key(b):
        sc = next(x for x in b['alevel'] if not x['sig'])
        sc['sig'] = True                        # a scenario whose |r| is under its critical value, keyed significant
    expect('wrong key (sig flipped)', lambda rep: check_bank(rep, mutated(wrong_key)))

    def wrong_pred(b):
        b['core'][0]['predictY'] += 1.5
    expect('wrong prediction (CM1)', lambda rep: check_bank(rep, mutated(wrong_pred)))

    def moved_point(b):
        b['core'][1]['points'][3]['y'] += (b['core'][1]['yRange'][1] - b['core'][1]['yRange'][0]) * 0.2
    expect('a point moved, r stated unchanged', lambda rep: check_bank(rep, mutated(moved_point)))

    def wrong_sum(b):
        b['level4'][2]['sumXY'] += 100
    expect('a stated sum that the points do not give', lambda rep: check_bank(rep, mutated(wrong_sum)))

    def wrong_r(b):
        sc = b['alevel'][3]
        sc['r'] = round(sc['r'] + 0.05, 2)
    expect('r stated 0.05 off the points', lambda rep: check_bank(rep, mutated(wrong_r)))

    def edge_point(b):
        sc = b['core'][4]
        sc['points'][0]['y'] = sc['yRange'][1]
    expect('a point on the axis edge (clipped)', lambda rep: check_bank(rep, mutated(edge_point)))

    def wrong_inside(b):
        b['core'][0]['sq4Type'] = 'interpolation'   # CM1 sq4X = 25 is outside 0-20
    expect('interpolation named for an outside x', lambda rep: check_bank(rep, mutated(wrong_inside)))

    def bad_marking(m):
        m[0]['b'] = m[0]['b'] * 1.1
    expect('Calculate b keyed 10% off', lambda rep: check_marking(rep, (lambda c: (bad_marking(c), c)[1])(copy.deepcopy(marking))))

    def lax_marking(m):
        m[0]['tolB'] = 0.0
    expect('Calculate b tolerance zero', lambda rep: check_marking(rep, (lambda c: (lax_marking(c), c)[1])(copy.deepcopy(marking))))

    leak = copy.deepcopy(rendered)
    for row in leak['alevel']:
        row['firstLabel'] = 'Calculate b and a'   # an A-level round asking for the line it draws
    expect('pre-answer leak (line drawn, then asked)', lambda rep: check_rendered(rep, leak))
    return ok, lines


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    args = ap.parse_args()
    bank, rendered, marking = load_and_render()
    rep = Report()
    check_bank(rep, bank)
    check_rendered(rep, rendered)
    check_marking(rep, marking)
    for f in rep.fails:
        print('FAIL ' + f)
    ok = not rep.fails
    if not args.no_selftest:
        s_ok, lines = selftest(bank, rendered, marking)
        print('\nFault-injection self-test (patched copies; the file is never touched):')
        for ln in lines:
            print(ln)
        ok = ok and s_ok
    total = sum(len(v) for v in bank.values())
    bad = {f.split(' ', 1)[0] for f in rep.fails}
    print('\n%s: %d FAIL(s) across %d of %d scenarios' % ('PASS' if ok else 'FAILED', len(rep.fails), len(bad), total))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
