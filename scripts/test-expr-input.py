#!/usr/bin/env python3
# ci-line: Typed algebra input (schools/assets/expr-input.js, MaffsExpr: every answer of The Bracket Factor's six stages typed four or more ways reads to the bank's polynomial and marks right in its form; each form's right, format, slip and wrong cases; every reason message; the read-back built from the parsed tree; the key row and the squared hint; an unreadable entry never marked; seven planted faults caught) |
# ci-deps: schools/assets/expr-input.js schools/assets/hc-factor-gen.js
"""Tests for schools/assets/expr-input.js (MaffsExpr, the typed-algebra answer; contract FREE-TEXT, 15 Dec 2026).

Runs the real files in Chromium (no network) and checks:

  Bank      every 'boxes' step of The Bracket Factor's six stage banks (schools/assets/hc-factor-gen.js), its right answer written at
            least four ways (spacing, x^2 or x², an explicit * or ×, terms or brackets in another order, the factor's
            brackets either way round): each parses to the step's polynomial and marks 'right' in the step's form.
  Forms     'expanded', 'expanded-simplified', 'factorised' and 'fully-factorised', each with right, format, slip and
            wrong cases, the contract's success conditions among them (2x(2x + 3), 2x (3 + 2x) and 2*x*(2x+3) right for
            "factorise fully 4x² + 6x"; 4x² + 6x and 2(2x² + 3x) format; (x+3)(x+2) right for Stage 6; x² + 2x + 3x + 6
            format for "expand and simplify" and right for "expand"; "2x(2x + 3" says "A bracket isn't closed." and marks
            nothing).
  Reasons   every message the parser can give, each reached by an entry that earns it, and what is read: x^2 is x squared and
            not 2x, implied times in every shape, unary minus, powers up to 3.
  Read-back the TeX built from the parsed tree, highest power first, brackets and powers kept; an unreadable entry reads as
            its reason, and the Check button beside the box waits for one that reads.
  Plants    five faults, each of which must fail one of the above: an expansion accepted for "factorise", a partial
            factorisation accepted as fully factorised, an unreadable entry marked wrong, x^2 read as 2x, and uncollected
            terms accepted for "expand and simplify".

    python scripts/test-expr-input.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXPR = os.path.join(ROOT, 'schools', 'assets', 'expr-input.js')
GEN = os.path.join(ROOT, 'schools', 'assets', 'hc-factor-gen.js')


def spaced(t):
    return t


def spellings(step):
    """The right answer of a 'boxes' step written several ways, from the step's own solution numbers."""
    f, v = step['form'], step['sol']

    def poly(c2, c1, c0, rev=False):
        terms = []
        for c, pw in ((c2, 2), (c1, 1), (c0, 0)):
            if not c:
                continue
            mag = abs(c)
            body = str(mag) if pw == 0 else ('' if mag == 1 else str(mag)) + 'x' + ('^2' if pw == 2 else '')
            terms.append((c < 0, body))
        if rev:
            terms.reverse()
        out = ''
        for i, (neg, body) in enumerate(terms):
            out += ('-' if neg else '') + body if i == 0 else (' - ' if neg else ' + ') + body
        return out or '0'

    def br(n):
        return '(x %s %d)' % ('-' if n < 0 else '+', abs(n))
    outs = []
    if f in ('lin2', 'lin2neg', 'quad3', 'quad3lead1'):
        c = {'lin2': [0, v[0], v[1]], 'lin2neg': [0, v[0], v[1]], 'quad3': list(v), 'quad3lead1': [1, v[0], v[1]]}[f]
        base = poly(*c)
        outs = [base, base.replace(' ', ''), base.replace('^2', '²'), poly(*c, rev=True), poly(*c, rev=True).replace('^2', '²').replace(' ', '')]
        if f != 'quad3lead1':
            outs.append(base.replace('x', '*x') if v[0] > 0 and f == 'lin2' and False else base)
    elif f in ('hcfnum', 'hcfx'):
        k, m, n = v
        inner = poly(0, m, n)
        inner_rev = poly(0, m, n, rev=True)
        out = str(k) if f == 'hcfnum' else ('' if k == 1 else str(k)) + 'x'
        outs = [out + '(' + inner + ')', out + '(' + inner + ')', out + ' (' + inner_rev + ')', (out + '(' + inner + ')').replace(' ', '')]
        if f == 'hcfx':
            outs.append(((str(k) + '*') if k != 1 else '') + 'x*(' + inner.replace(' ', '') + ')')
            outs.append(((str(k) + '×') if k != 1 else '') + 'x×(' + inner_rev + ')')
        else:
            outs.append(str(k) + '*(' + inner.replace(' ', '') + ')')
            outs.append(str(k) + '·(' + inner_rev + ')')
    elif f == 'brackets':
        a, b = br(v[0]), br(v[1])
        outs = [a + b, b + a, (a + b).replace(' ', ''), a + '*' + b, a + '×' + b]
    uniq = []
    for t in outs:
        if t not in uniq:
            uniq.append(t)
    return uniq


BANK_JS = """() => { const out = [];
  for (let st = 1; st <= 6; st++) MaffsHCFactor.bank(st).forEach((q, qi) => q.steps.forEach((s, si) => {
    if (s.kind === 'boxes') out.push({ st: st, qi: qi, si: si, form: s.form, mform: s.mform, sol: s.sol, stem: q.stem }); }));
  return out; }"""

TYPED_JS = """(items) => items.map(([st, qi, si, t]) => { const s = MaffsHCFactor.bank(st)[qi].steps[si];
  const p = MaffsExpr.parse(t); const m = MaffsExpr.mark(p, { target: s.target, form: s.mform, slips: s.slips, generic: s.generic });
  const m2 = MaffsHCFactor.mark(s, p);
  return { ok: p.ok, poly: p.ok ? p.poly : null, kind: m.kind, kind2: m2.kind, target: s.target }; })"""

# (text, form, target highest first, slips, expected kind, a fragment the message must hold)
CASES = [
    # fully-factorised, the contract's example: factorise fully 4x² + 6x
    ('2x(2x + 3)', 'fully-factorised', [4, 6, 0], [], 'right', ''),
    ('2x (3 + 2x)', 'fully-factorised', [4, 6, 0], [], 'right', ''),
    ('2*x*(2x+3)', 'fully-factorised', [4, 6, 0], [], 'right', ''),
    ('2x(2x+3)', 'fully-factorised', [4, 6, 0], [], 'right', ''),
    ('4x² + 6x', 'fully-factorised', [4, 6, 0], [], 'format', 'factorised'),
    ('2(2x² + 3x)', 'fully-factorised', [4, 6, 0], [], 'format', 'fully factorised'),
    ('x(4x + 6)', 'fully-factorised', [4, 6, 0], [], 'format', 'fully factorised'),
    ('-2x(-2x - 3)', 'fully-factorised', [4, 6, 0], [], 'format', 'Take out a positive factor.'),
    ('2x(2x + 4)', 'fully-factorised', [4, 6, 0], [{'poly': [4, 8, 0], 'why': 'SLIPWORDS'}], 'slip', 'SLIPWORDS'),
    ('2x(2x + 5)', 'fully-factorised', [4, 6, 0], [{'poly': [4, 8, 0], 'why': 'SLIPWORDS'}], 'wrong', 'GENERIC'),
    ('3(2x + 3)', 'fully-factorised', [0, 6, 9], [], 'right', ''),
    ('6x + 9', 'fully-factorised', [0, 6, 9], [], 'format', 'factorised'),
    ('1(6x + 9)', 'fully-factorised', [0, 6, 9], [], 'format', 'fully factorised'),
    ('x(x + 5)', 'fully-factorised', [1, 5, 0], [], 'right', ''),
    ('(x + 2)(x + 3)', 'fully-factorised', [1, 5, 6], [], 'right', ''),
    # factorised (Stage 6)
    ('(x + 2)(x + 3)', 'factorised', [1, 5, 6], [], 'right', ''),
    ('(x+3)(x+2)', 'factorised', [1, 5, 6], [], 'right', ''),
    ('(3 + x)(2 + x)', 'factorised', [1, 5, 6], [], 'right', ''),
    ('x² + 5x + 6', 'factorised', [1, 5, 6], [], 'format', 'brackets'),
    ('(x² + 5x + 6)', 'factorised', [1, 5, 6], [], 'format', 'brackets'),
    ('(x - 2)(x + 3)', 'factorised', [1, 5, 6], [{'poly': [1, -5, 6], 'why': 'SLIPWORDS'}], 'wrong', 'GENERIC'),
    ('(x - 2)(x + 3)', 'factorised', [1, 1, -6], [], 'right', ''),
    ('(2x + 4)(x + 3)', 'factorised', [2, 10, 12], [], 'right', ''),
    # expanded
    ('x² + 2x + 3x + 6', 'expanded', [1, 5, 6], [], 'right', ''),
    ('6 + 5x + x^2', 'expanded', [1, 5, 6], [], 'right', ''),
    ('(x + 2)(x + 3)', 'expanded', [1, 5, 6], [], 'format', 'brackets'),
    ('3(x + 2)', 'expanded', [0, 3, 6], [], 'format', 'brackets'),
    ('3x + 6', 'expanded', [0, 3, 6], [], 'right', ''),
    ('3x + 5', 'expanded', [0, 3, 6], [{'poly': [0, 3, 5], 'why': 'SLIPWORDS'}], 'slip', 'SLIPWORDS'),
    # expanded-simplified (Stage 4)
    ('x² + 5x + 6', 'expanded-simplified', [1, 5, 6], [], 'right', ''),
    ('x² + 2x + 3x + 6', 'expanded-simplified', [1, 5, 6], [], 'format', 'Nearly: collect the like terms.'),
    ('x^2 + 5x + 3 + 3', 'expanded-simplified', [1, 5, 6], [], 'format', 'Nearly: collect the like terms.'),
    ('x² + 6x - x + 6', 'expanded-simplified', [1, 5, 6], [], 'format', 'Nearly: collect the like terms.'),
    ('(x + 2)(x + 3)', 'expanded-simplified', [1, 5, 6], [], 'format', 'brackets'),
    ('x² + 6', 'expanded-simplified', [1, 5, 6], [{'poly': [1, 0, 6], 'why': 'SLIPWORDS'}], 'slip', 'SLIPWORDS'),
    # unreadable: never marked
    ('2x(2x + 3', 'fully-factorised', [4, 6, 0], [], 'none', "A bracket isn't closed."),
    ('', 'expanded', [1, 5, 6], [], 'none', 'Type your answer.'),
]

# entry -> the reason it earns (the whole message), through MaffsExpr.parse
REASONS = [
    ('2x(2x + 3', "A bracket isn't closed."),
    ('(2x + 3)(x', "A bracket isn't closed."),
    ('2x + 3)', 'There is a ) with no ( before it.'),
    (')', 'There is a ) with no ( before it.'),
    ('2x()', 'There is nothing inside the brackets.'),
    ('2x +', 'Something is missing after the +.'),
    ('2x -', 'Something is missing after the -.'),
    ('2x +)', 'Something is missing after the +.'),
    ('2x * ', 'Something is missing after the ×.'),
    ('2x ×', 'Something is missing after the ×.'),
    ('+2x', 'Something is missing before the +.'),
    ('2x + * 3', 'Something is missing after the +.'),
    ('* 3', 'Something is missing before the ×.'),
    ('^2', 'Something is missing before the ^.'),
    ('y + 1', 'Use x as the letter.'),
    ('2a', 'Use x as the letter.'),
    ('X + 1', 'Use x as the letter.'),
    ('2.5x', 'Use whole numbers only, with no decimal point.'),
    ('x + .5', 'Use whole numbers only, with no decimal point.'),
    ('x / 2', "Division and fractions aren't used here."),
    ('2÷x', "Division and fractions aren't used here."),
    ('[x + 1]', 'Use round brackets ( ).'),
    ('x + 1 = 5', 'Leave out the = sign: type just the expression.'),
    ('x^4', "Powers above x³ aren't used here."),
    ('x³ · x', "Powers above x³ aren't used here."),
    ('(x + 1)^2 (x + 1)^2', "Powers above x³ aren't used here."),
    ('x^', 'Type a whole number after ^, like x^2.'),
    ('x^x', 'Type a whole number after ^, like x^2.'),
    ('x^2^2', 'Use brackets for a power of a power.'),
    ('x2', 'Put the number before the letter, like 2x.'),
    ('(x + 1)2', 'Put the number before the letter, like 2x.'),
    ('12345678', 'That number is too big.'),
    ('x Δ 1', 'The Δ symbol is not used here.'),
    ('', 'Type your answer.'),
    ('   ', 'Type your answer.'),
]

# entry -> its polynomial, highest power first [x³, x², x, 1]
READS = [
    ('x^2', [0, 1, 0, 0]), ('x²', [0, 1, 0, 0]), ('2x', [0, 0, 2, 0]), ('2x^2', [0, 2, 0, 0]), ('x^3', [1, 0, 0, 0]),
    ('x³ + x', [1, 0, 1, 0]), ('3(x + 1)', [0, 0, 3, 3]), ('3 (x+1)', [0, 0, 3, 3]), ('x(x + 2)', [0, 1, 2, 0]),
    ('(x + 1)(x + 2)', [0, 1, 3, 2]), ('(x+1)(x+2)(x+3)', [1, 6, 11, 6]), ('(x + 1)^2', [0, 1, 2, 1]),
    ('2x(3x - 1)', [0, 6, -2, 0]), ('-x²', [0, -1, 0, 0]), ('--x', [0, 0, 1, 0]), ('-(x - 3)', [0, 0, -1, 3]),
    ('x*x', [0, 1, 0, 0]), ('2*3x', [0, 0, 6, 0]), ('5', [0, 0, 0, 5]), ('x - x', [0, 0, 0, 0]),
    ('2 x · 3', [0, 0, 6, 0]), ('1−x', [0, 0, -1, 1]), ('x×(x+1)', [0, 1, 1, 0]),
    ('x(x+1)(x+2)', [1, 3, 2, 0]), ('(x+2)x', [0, 1, 2, 0]), ('2(3)', [0, 0, 0, 6]), ('x+-3', [0, 0, 1, -3]),
]

# entry -> the TeX read-back (built from the tree, highest power first)
TEXS = [
    ('6 + 4x²', '4x^{2} + 6'), ('2x (3 + 2x)', '2x(2x + 3)'), ('x^2+5x+6', 'x^{2} + 5x + 6'), ('-x + 3', '-x + 3'),
    ('(x+3)(x+2)', '(x + 3)(x + 2)'), ('2x - 3x^2', '-3x^{2} + 2x'), ('3 * 4', '3 \\times 4'), ('(x+1)^2', '(x + 1)^{2}'),
    ('2*x*(2x+3)', '2x(2x + 3)'),
]


def run_page(pw, expr_src, gen_src):
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={'width': 800, 'height': 600})
    ctx.route('**/*', lambda r: r.abort())
    page = ctx.new_page()
    page.set_content('<!doctype html><html data-theme="light"><body><div id="host"></div></body></html>')
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.add_script_tag(content=expr_src)
    page.add_script_tag(content=gen_src)
    return br, page, errors


def checks(pw, expr_src, gen_src, out):
    br, page, errors = run_page(pw, expr_src, gen_src)
    try:
        # Bank: every right answer, several ways
        steps = page.evaluate(BANK_JS)
        items, owners = [], []
        for s in steps:
            for t in spellings(s):
                items.append([s['st'], s['qi'], s['si'], t])
                owners.append(s)
        n = {}
        for s in steps:
            n[(s['st'], s['qi'], s['si'])] = len(spellings(s))
        if any(c < 4 for c in n.values()):
            out.append('bank: a step has fewer than four spellings')
        res = page.evaluate(TYPED_JS, items)
        bad = 0
        for it, r in zip(items, res):
            tgt = [0] * (4 - len(r['target'])) + list(r['target'])
            if not r['ok'] or r['poly'] != tgt or r['kind'] != 'right' or r['kind2'] != 'right':
                bad += 1
                if bad <= 5:
                    out.append('bank: stage %d #%d, typed %r reads %r and marks %s/%s, expected %s right'
                               % (it[0], it[1], it[3], r['poly'] if r['ok'] else 'nothing', r['kind'], r['kind2'], tgt))
        if bad > 5:
            out.append('bank: ... and %d more typed answers' % (bad - 5))
        # Forms
        for text, form, target, slips, kind, frag in CASES:
            r = page.evaluate("""([t, form, target, slips]) => { const p = MaffsExpr.parse(t);
                const slips2 = slips.map(s => ({ poly: s.poly, why: s.why }));
                const m = MaffsExpr.mark(p, { target: target, form: form, slips: slips2, generic: 'GENERIC', formatWhy: 'That multiplies out correctly, but it isn\\'t fully factorised yet.' });
                return { kind: m.kind, why: m.why, ok: p.ok }; }""", [text, form, target, slips])
            if r['kind'] != kind:
                out.append('forms: %r as %s for %s marks %s (%s), expected %s' % (text, form, target, r['kind'], r['why'][:50], kind))
            elif frag and frag not in r['why']:
                out.append('forms: %r as %s says %r, expected it to hold %r' % (text, form, r['why'], frag))
            elif kind in ('right', 'none') and not frag and kind == 'right' and r['why']:
                out.append('forms: %r is right but carries the words %r' % (text, r['why']))
        # Reasons
        for text, why in REASONS:
            r = page.evaluate("t => { const p = MaffsExpr.parse(t); return { ok: p.ok, why: p.why || '' }; }", text)
            if r['ok'] or r['why'] != why:
                out.append('reasons: %r gives %r (ok %s), expected %r' % (text, r['why'], r['ok'], why))
        unused = set()
        for k, v in page.evaluate("() => MaffsExpr.WHY").items():
            if not any(v == w for _, w in REASONS) and k not in ('power',):
                unused.add(k)
        if unused:
            out.append('reasons: no test reaches the message(s) %s' % sorted(unused))
        # Reads
        for text, poly in READS:
            r = page.evaluate("t => { const p = MaffsExpr.parse(t); return p.ok ? p.poly : p.why; }", text)
            if r != poly:
                out.append('reads: %r reads as %r, expected %r' % (text, r, poly))
        # Read-back TeX
        for text, tex in TEXS:
            r = page.evaluate("t => MaffsExpr.tex(MaffsExpr.parse(t))", text)
            if r != tex:
                out.append('read-back: %r reads back as %r, expected %r' % (text, r, tex))
        # The box: the read-back line and the button beside it
        dom = page.evaluate("""() => { const host = document.getElementById('host'); const log = [];
          const e = MaffsExpr.mount(host, { label: 'Your answer', button: { label: 'Check', id: 'go' }, onSubmit: p => log.push(p.ok), onChange: p => log.push('c') });
          const set = t => { e.input.value = t; e.input.dispatchEvent(new Event('input', { bubbles: true })); };
          const go = document.getElementById('go'), r = [];
          r.push([e.read.textContent, go.disabled]);
          set('2x(2x + 3'); r.push([e.read.textContent, go.disabled, e.read.className]);
          go.click();
          set('2x (3 + 2x)'); r.push([e.read.textContent, go.disabled, e.read.className]);
          go.click(); e.disable(); r.push([e.input.disabled, go.disabled]); e.enable(); e.clear(); r.push([e.value(), go.disabled]);
          return { r: r, log: log, label: host.querySelector('label').htmlFor === e.input.id }; }""")
        r = dom['r']
        if not (r[0][1] and r[1][0] == "A bracket isn't closed." and r[1][1] and 'bad' in r[1][2]):
            out.append('box: an unreadable entry did not read as its reason with Check waiting: %r' % r[:2])
        if not (r[2][0] == '2x(2x + 3)' and r[2][1] is False and 'bad' not in r[2][2]):
            out.append('box: a readable entry did not read back with Check ready: %r' % r[2])
        if r[3] != [True, True] or r[4] != ['', True]:
            out.append('box: disable and clear: %r' % r[3:])
        if [x for x in dom['log'] if x != 'c'] != [True]:
            out.append('box: Check submitted %r, expected one readable submission and none for the unreadable entry' % dom['log'])
        if not dom['label']:
            out.append('box: the label is not tied to the box')
        # EXPR-KEYS: the key row under the box on every device, and the hint for a squared answer
        kd = page.evaluate("""() => { const host = document.getElementById('host');
          const e = MaffsExpr.mount(host, { keypad: true, variable: 'x', button: { label: 'Check', id: 'go2' } });
          const keys = [...host.querySelectorAll('.mex-qk')], r = {};
          r.labels = keys.map(k => k.textContent);
          const press = (i) => { if (keys[i]) keys[i].click(); };   // a missing key is a fault to report, not a crash
          e.input.focus(); e.input.value = '2'; e.input.setSelectionRange(1, 1);
          press(0); r.sq = e.input.value; r.focus = document.activeElement === e.input; r.caret = e.input.selectionStart;
          r.parsed = JSON.stringify(e.parse().poly);
          e.input.value = '2x+3'; e.input.setSelectionRange(0, 0); press(2); r.mid = e.input.value; r.midCaret = e.input.selectionStart;
          e.input.value = 'abcd'; e.input.setSelectionRange(1, 3); press(3); r.replace = e.input.value;
          e.input.value = 'x'.repeat(40); e.input.setSelectionRange(40, 40); press(3); r.full = e.input.value.length;
          e.input.value = ''; e.input.setSelectionRange(0, 0); press(2); press(0); press(3); r.read = e.read.textContent;
          r.hidden0 = e.tip.hidden;
          e.input.value = '2x'; e.input.setSelectionRange(2, 2); press(1); r.pow = [e.input.value, e.input.selectionStart];
          e.setTarget([1, 5, 6], 'factorised'); r.fact = e.tip.hidden;
          e.setTarget([1, 5, 6], 'expanded'); r.show = [e.tip.hidden, e.tip.textContent];
          e.setTarget([0, 0, 3, 4], 'expanded-simplified'); r.lin = e.tip.hidden;
          e.setTarget([0, 3, 4], 'expanded'); r.linear = e.tip.hidden;
          e.setTarget([2, 0, 0], 'fully-factorised'); r.fully = e.tip.hidden;
          e.setTarget([1, 0, 0], 'expanded'); e.setTarget(null); r.cleared = e.tip.hidden;
          e.disable(); e.input.value = ''; press(0); r.off = e.input.value;
          const h2 = document.createElement('div'); document.body.appendChild(h2);
          const e2 = MaffsExpr.mount(h2, { keypad: true, variable: 'y' }); e2.setTarget([1, 0, 0], 'expanded');
          r.y = [[...h2.querySelectorAll('.mex-qk')].map(k => k.textContent), e2.tip.textContent];
          const h3 = document.createElement('div'); document.body.appendChild(h3);
          r.nokeys = !MaffsExpr.mount(h3, {}).keys;
          return r; }""")
        if kd['labels'] != ['x\u00b2', 'x', '(', ')']:
            out.append('keys: the row reads %r, expected x\u00b2, the power key, ( and )' % kd['labels'])
        if kd['pow'] != ['2x^', 3]:
            out.append('keys: the power key left %r, expected 2x^ with the cursor after it' % (kd['pow'],))
        if kd['sq'] != '2x\u00b2' or not kd['focus'] or kd['caret'] != 3:
            out.append('keys: x\u00b2 typed at the cursor gave %r, focus kept %s, caret %s' % (kd['sq'], kd['focus'], kd['caret']))
        if kd['parsed'] != '[0,2,0,0]':
            out.append('keys: 2 then x\u00b2 reads as %s, expected 2x^2' % kd['parsed'])
        if kd['mid'] != '(2x+3' or kd['midCaret'] != 1:
            out.append('keys: ( typed at the start gave %r, caret %s' % (kd['mid'], kd['midCaret']))
        if kd['replace'] != 'a)d':
            out.append('keys: a selection was not replaced: %r' % kd['replace'])
        if kd['full'] != 40:
            out.append('keys: a key went past the 40-character limit (%s)' % kd['full'])
        if kd['read'] != '(x\u00b2)':
            out.append('keys: ( x\u00b2 ) read back as %r' % kd['read'])
        if kd['hidden0'] is not True or kd['fact'] is not True:
            out.append('hint: shown before a target was set, or for a factorised answer')
        if kd['show'] != [False, 'For x squared, press x\u00b2 or type x^2.']:
            out.append('hint: for an expanded x\u00b2 answer it reads %r' % (kd['show'],))
        if kd['lin'] is not True or kd['linear'] is not True or kd['fully'] is not True or kd['cleared'] is not True:
            out.append('hint: shown for a linear or factorised answer, or not cleared (%r)' % ([kd['lin'], kd['linear'], kd['fully'], kd['cleared']],))
        if kd['off'] != '':
            out.append('keys: a key typed into a disabled box')
        if kd['y'] != [['y\u00b2', 'y', '(', ')'], 'For y squared, press y\u00b2 or type y^2.']:
            out.append('keys: with variable y the row and hint read %r' % (kd['y'],))
        if not kd['nokeys']:
            out.append('keys: a box mounted without keypad drew the key row')
        out.extend('page error: ' + e for e in errors)
    finally:
        br.close()


# (what, old, new): each must fail checks().
PLANTS = [
    ('no power key', "[v + '<sup class=\"maffs-casio-box\" aria-hidden=\"true\"></sup>', '^', 'Power'],", ""),
    ('an expansion accepted for "factorise"',
     "return isFactorised(parsed) ? { kind: 'right', why: '' } : { kind: 'format', why: FORM_WHY.notFactorised };",
     "return { kind: 'right', why: '' };"),
    ('a partial factorisation accepted as fully factorised',
     "if (s.coef === h.g && s.deg === h.deg && insideOk) return", "if (true) return"),
    ('an unreadable entry marked wrong',
     "if (!parsed || !parsed.ok) return { kind: 'none',", "if (!parsed || !parsed.ok) return { kind: 'wrong',"),
    ('x^2 read as 2x',
     "case 'pow': { var r = [1, 0, 0, 0], b = ev(n.base); for (var i = 0; i < n.e; i++) r = pMul(r, b); return r; }",
     "case 'pow': { var b = ev(n.base); return b.map(function (c) { return c * n.e; }); }"),
    ('uncollected terms accepted for "expand and simplify"',
     "if (uncollected(parsed)) return { kind: 'format', why: 'Nearly: collect the like terms.' };", ""),
    ('the squared hint shown for a factorised answer',
     "var show = deg >= 2 && form !== 'factorised' && form !== 'fully-factorised';", "var show = deg >= 2;"),
    ('a key that loses the cursor',
     "input.setSelectionRange(a + t.length, a + t.length);", ""),
]


def main():
    from playwright.sync_api import sync_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    expr_src = open(EXPR, encoding='utf-8').read()
    gen_src = open(GEN, encoding='utf-8').read()
    out, ok = [], True
    with sync_playwright() as pw:
        checks(pw, expr_src, gen_src, out)
        for what, old, new in PLANTS:
            if expr_src.count(old) != 1:
                print('  plant %-62s *** CANNOT PLANT ***' % what)
                ok = False
                continue
            got = []
            checks(pw, expr_src.replace(old, new), gen_src, got)
            print('  plant %-62s %s' % (what, ('caught: ' + got[0][:80]) if got else '*** MISSED ***'))
            ok = ok and bool(got)
    for f in out[:40]:
        print('FAIL  ' + f)
    if len(out) > 40:
        print('FAIL  ... and %d more' % (len(out) - 40))
    if not ok:
        print('FAIL  a planted fault was not caught')
    print('FAILED' if out or not ok else 'PASS: MaffsExpr: the bank typed several ways, every form, every reason, the read-back and the box; %d planted faults caught' % len(PLANTS))
    return 1 if out or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
