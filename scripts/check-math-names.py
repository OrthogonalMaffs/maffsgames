#!/usr/bin/env python3
# ci-line: Maths spoken names (schools/assets/math-names.js: a table of readings from the live banks, and the names Chromium computes for controls holding maths; six plants) | --selftest && --check
# ci-deps: schools/assets/math-names.js scripts/fonts/
"""Does schools/assets/math-names.js name a control that holds maths, and read the maths correctly?
(MATH-NAMES, Project Claude, 27 Dec 2026.)

    python scripts/check-math-names.py --check       # the readings and the behaviour (CI)
    python scripts/check-math-names.py --selftest    # planted faults in the asset are caught

TABLE is expressions from the live banks, each reading checked by hand. BEHAVIOUR asks Chromium itself (the
accessibility tree, not Playwright's own name computation) what a control is called. KaTeX comes from the pinned
copy in scripts/fonts/; nothing is fetched. That a page with KaTeX loads the asset is check-screen-reader.py (b).
"""
import argparse
import sys

import bank_common as bc

ASSET = bc.ROOT + '/schools/assets/math-names.js'

# (the game it comes from, the TeX, what a screen reader is to say)
TABLE = [
    ('index-laws', r'4^4', '4 to the power 4'),
    ('standard-form-blitz', r'7 \times 10^5', '7 times 10 to the power 5'),
    ('standard-form-blitz', r'7 \times 10^{-4}', '7 times 10 to the power minus 4 end power'),
    ('standard-form-blitz', r'7 \times 10^{15}', '7 times 10 to the power 15'),
    ('standard-form-blitz', r'0.01 \times 10^9', '0.01 times 10 to the power 9'),
    ('angle-ace', r'130^\circ \div 2 = 65^\circ', '130 degrees divided by 2 equals 65 degrees'),
    ('fraction-equivalence', r'\tfrac{8}{18}', '8 over 18'),
    ('how-many-parts', r'-\dfrac{9}{4}', 'minus 9 over 4'),
    ('log-laws', r'\dfrac{7+2\sqrt{10}}{3}', 'the fraction 7 plus 2 the square root of 10 over 3 end fraction'),
    ('partial-fractions-duel', r'\dfrac{2x}{x^2 + 3}', 'the fraction 2 x over x squared plus 3 end fraction'),
    ('integration-duel', r'\frac{1}{t^2+1} + c', 'the fraction 1 over t squared plus 1 end fraction plus c'),
    ('integration-duel', r'\dfrac{12}{4}e^{4t}', '12 over 4 e to the power 4 t end power'),
    ('integration-duel', r'6e^{2x}+C', '6 e to the power 2 x end power plus C'),
    ('integration-duel', r'12e^{4}', '12 e to the power 4'),
    ('sequence-solver', r'x^{2n+1}', 'x to the power 2 n plus 1 end power'),
    ('sequence-solver', r'x^{2n}+1', 'x to the power 2 n end power plus 1'),
    ('binomial-blaster', r'n^r x^r', 'n to the power r x to the power r'),
    ('binomial-blaster', r'\binom{n}{r}x^r', 'n choose r x to the power r'),
    ('proof-builder', r'\displaystyle\sum_{r=1}^{5} r', 'the sum from r equals 1 to 5 of r'),
    ('integration-duel', r'\int_{0}^{2} x^2 \, dx', 'the integral from 0 to 2 of x squared d x'),
    ('surd-simplifier', r'\sqrt{4.96} \approx 2.23', 'the square root of 4.96 is approximately 2.23'),
    ('surd-simplifier', r'5\sqrt{x^{5}}', '5 the square root of x to the power 5 end root'),
    ('surd-simplifier', r'\sqrt{x}+1', 'the square root of x plus 1'),
    ('surd-simplifier', r'\sqrt{x+1}', 'the square root of x plus 1 end root'),
    ('integration-duel', r'\sqrt[3]{z}+C', 'the cube root of z plus C'),
    ('surd-simplifier', r'2-\sqrt{3}', '2 minus the square root of 3'),
    ('quadratic-factoriser', r'(\lambda - 3)(\lambda + 1) = 0',
     'open bracket lambda minus 3 close bracket open bracket lambda plus 1 close bracket equals 0'),
    ('eigenvalue-extractor', r'\lambda = \dfrac{9 \pm \sqrt{17}}{2}',
     'lambda equals the fraction 9 plus or minus the square root of 17 over 2 end fraction'),
    ('trig-identity-duel', r'\sin\left(\dfrac{\pi}{4}\right)', 'sin open bracket pi over 4 close bracket'),
    ('trig-identity-duel', r'1 - 2\sin^2(\theta)', '1 minus 2 sin squared open bracket theta close bracket'),
    ('differentiation-duel', r'3x^2 \ln(x) + x^3', '3 x squared ln open bracket x close bracket plus x cubed'),
    ('differentiation-duel', r'\dfrac{2e^{2x}}{(x+3)^2}',
     'the fraction 2 e to the power 2 x end power over open bracket x plus 3 close bracket squared end fraction'),
    ('log-laws', r'\log_2 8', 'log base 2 of 8'),
    ('test-the-claim', r'H_0: p = 0.20', 'H sub 0 colon p equals 0.20'),
    ('test-the-claim', r'H_1: p < 0.20', 'H sub 1 colon p is less than 0.20'),
    ('test-the-claim', r'P(R \geq 4) = 0.0053',
     'P open bracket R is greater than or equal to 4 close bracket equals 0.0053'),
    ('test-the-claim', r'X \sim \text{Po}(0.5)', 'X tilde Po open bracket 0.5 close bracket'),
    ('truth-will-set-you-free', r'A \cdot \overline{B}', 'A dot B bar'),
    ('truth-will-set-you-free', r'\overline{A+B}', 'the quantity A plus B end quantity bar'),
    ('truth-will-set-you-free', r'\overline{A}+B', 'A bar plus B'),
    ('force-resolver', r'\text{500.15 Nm}', '500.15 Nm'),
    ('matrix-crunch', r'\begin{pmatrix}3&-5\\-1&2\end{pmatrix}',
     '2 by 2 matrix, row 1, 3, minus 5, row 2, minus 1, 2, end matrix'),
    ('component-crusher', r'\begin{pmatrix}3\\-2\end{pmatrix}', 'column vector, 3, minus 2, end vector'),
    ('component-crusher', r'|\mathbf{a}| = 5', 'vertical bar a vertical bar equals 5'),
    ('complex-converter', r'5\angle 53.13^\circ', '5 angle 53.13 degrees'),
    ('complex-converter', r'3e^{j\pi/6}', '3 e to the power j pi slash 6 end power'),
    ('factor-theorem', r'f\'(x) = 3x^2', None),     # filled below: the prime, written as the pages write it
    ('how-many-parts', r'2\frac{1}{2}', '2 and 1 over 2'),
    ('test-the-claim', r'\mu = 28{,}000', 'mu equals 28000'),
    ('higher-power', r'1{,}048{,}576', '1048576'),
    ('its-on-sale', r'\pounds 1{,}250 - \pounds 125', 'pounds 1250 minus pounds 125'),
    ('stat-attack', r'\sum fx^2 = 77\,400', 'the sum f x squared equals 77400'),
    ('higher-power', r'10{,}000^2', '10000 squared'),
    ('normal-navigator', r'B(20,100)', 'B open bracket 20, 100 close bracket'),
    ('surd-simplifier', r'x_{1,234}', 'x sub 1, 234 end sub'),
    ('free-daily-pizza', r'0.\dot{3}', '0.3, 3 recurring'),
    ('free-daily-pizza', r'0.1\dot{6}', '0.16, 6 recurring'),
    ('free-daily-pizza', r'0.\dot{1}2\dot{3}', '0.123, 1 2 3 recurring'),
    ('free-daily-pizza', r'33.\dot{3}\%', '33.3, 3 recurring percent'),
    ('sequence-solver', r'0.\overline{3}', '0.3, 3 recurring'),
    ('boolean-blitz', r'\overline{0}', '0 bar'),
    ('integration-duel', r'\left[x^2\right]_0^2', 'open square bracket x squared close square bracket from 0 to 2'),
    ('integration-duel', r'[x^2]_1^{a+1}', 'open square bracket x squared close square bracket from 1 to a plus 1 end limit'),
    ('integration-duel', r'\left. x^2 \right|_0^2', 'x squared vertical bar from 0 to 2'),
    ('force-resolver', r'|v|_1^2', ''),
    ('integration-duel', r'\left(x\right)_0^2', ''),
    ('differentiation-duel', r'\lim_{x\to 0}', 'the limit as x to 0 of'),
]
TABLE = [(g, "f'(x) = 3x^2", 'f prime open bracket x close bracket equals 3 x squared') if e is None else (g, t, e)
         for g, t, e in TABLE]

PAGE = '''<!doctype html><meta charset="utf-8">
<script src="%skatex.min.js"></script>
<button id="early"></button><script>katex.render('4^4', document.getElementById('early'))</script>
<div id="box"></div>''' % bc.KATEX_CDN


def names(page):
    """{element id: the name Chromium computes for it}."""
    cdp = page.context.new_cdp_session(page)
    cdp.send('DOM.enable')
    doc = cdp.send('DOM.getDocument', {'depth': -1})['root']['nodeId']
    out = {}
    for node in cdp.send('DOM.querySelectorAll', {'nodeId': doc, 'selector': '[id^="t-"], #early'})['nodeIds']:
        attrs = cdp.send('DOM.getAttributes', {'nodeId': node})['attributes']
        key = dict(zip(attrs[::2], attrs[1::2]))['id']
        tree = cdp.send('Accessibility.getPartialAXTree', {'nodeId': node, 'fetchRelatives': False})['nodes']
        out[key] = tree[0].get('name', {}).get('value', '')
    return out


MAKE = '''() => {
  const add = (id, tag, html, attrs) => {
    const el = document.createElement(tag); el.id = id;
    Object.entries(attrs || {}).forEach(([k, v]) => el.setAttribute(k, v));
    el.innerHTML = html; document.getElementById('box').appendChild(el); return el; };
  const k = t => katex.renderToString(t);
  add('t-late', 'button', k('\\\\frac{1}{2}'));
  add('t-mixed', 'button', 'Option ' + k('x^2'));
  add('t-option', 'div', k('x^3'), {role: 'option', tabindex: '0'});
  add('t-radio', 'div', k('\\\\pi'), {role: 'radio', tabindex: '0'});
  add('t-rbutton', 'div', k('2x'), {role: 'button', tabindex: '0'});
  add('t-own', 'button', k('x^2'), {'aria-label': 'Choose the square'});
  add('t-after', 'button', '<span></span>'); katex.render('y^2', document.querySelector('#t-after span'));
  add('t-redrawn', 'button', k('x^2'));
  add('t-plain', 'button', k('x^2'));
  add('t-odd', 'button', k('\\\\begin{aligned}a&=1\\\\end{aligned}'));
}'''
REDRAW = '''() => { document.getElementById('t-redrawn').innerHTML = katex.renderToString('z^3');
                   document.getElementById('t-plain').textContent = 'Next'; }'''
WANT = {'early': '4 to the power 4', 't-late': '1 over 2', 't-mixed': 'Option x squared', 't-option': 'x cubed',
        't-radio': 'pi', 't-rbutton': '2 x', 't-own': 'Choose the square', 't-after': 'y squared',
        't-redrawn': 'z cubed', 't-plain': 'Next', 't-odd': ''}


def run(asset_src):
    """-> a list of failures, running the table and the behaviour cases against this source of the asset."""
    from playwright.sync_api import sync_playwright
    fails = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context()
        bc.offline(ctx, 'http://stub.invalid')
        ctx.route('http://stub.invalid/page', lambda r: r.fulfill(body=PAGE, content_type='text/html; charset=utf-8'))
        page = ctx.new_page()
        warnings, errors = [], []
        page.on('console', lambda m: warnings.append(m.text) if 'MaffsMathNames' in m.text else None)
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto('http://stub.invalid/page')
        page.add_script_tag(content=asset_src)
        said = page.evaluate('''ts => ts.map(t => { const d = document.createElement('div');
            katex.render(t, d, {throwOnError: true}); return window.MaffsMathNames.read(d.querySelector('.katex')); })''',
            [t for _, t, _ in TABLE])
        for (game, tex, want), got in zip(TABLE, said):
            if got != want:
                fails.append('%s %r reads %r, not %r' % (game, tex, got, want))
        page.evaluate(MAKE)
        page.wait_for_timeout(50)
        page.evaluate(REDRAW)
        page.wait_for_timeout(50)
        got = names(page)
        for key, want in WANT.items():
            if got.get(key) != want:
                fails.append('the control %s is named %r, not %r' % (key, got.get(key), want))
        if not any('cannot read' in w for w in warnings):
            fails.append('maths it cannot read gave no console warning')
        if errors:
            fails.append('page errors: %s' % errors[:2])
        browser.close()
    return fails


PLANTS = [
    ('a thousands comma read as punctuation', "el.getAttribute('lspace') === '0em' &&", 'false &&'),
    ('recurring digits read as marks', 'var rec = tail(els, end + 1);', 'var rec = null;'),
    ('limits on a bracket read as sub and power', 'if (evaluated(el)) return', 'if (false) return'),
    ('a squared that says cubed', "return base + ' squared';", "return base + ' cubed';"),
    ('no end marker on a compound power', "' end power'", "''"),
    ('controls added later are not named', 'Array.prototype.forEach.call(r.addedNodes, function (n) { touched(n, found); });', ''),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    with open(ASSET, encoding='utf-8') as fh:
        src = fh.read()
    if a.selftest:
        good = True
        for name, old, new in PLANTS:
            if src.count(old) != 1:
                print('FAIL  stale plant: %s' % name)
                good = False
                continue
            caught = bool(run(src.replace(old, new)))
            print('  %-45s %s' % (name, 'caught' if caught else 'NOT CAUGHT'))
            good = good and caught
        print('PASS: planted faults caught' if good else 'FAIL: a planted fault was not caught')
        return 0 if good else 1
    fails = run(src)
    for f in fails:
        print('FAIL  ' + f)
    if not fails:
        print('PASS: %d readings and %d controls' % (len(TABLE), len(WANT)))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
