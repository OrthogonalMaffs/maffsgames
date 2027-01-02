#!/usr/bin/env python3
# ci-line: Growth and Decay (keys recomputed from each printed model; no Estimate without a method; percentage contexts stay in 0-100) |
"""Independent verification of growth-and-decay's keys (todo §1.36; audit §1.2 items 1-4).

Each scenario prints its model (modelLatex). That equation, not the game's graphFn, is
the source of truth. It is parsed into SymPy; a constant the model leaves as k (or N₀) is
solved from the condition the scenario's own prompt states ("Given that L = 100 when
T = 24, find the value of k"), or taken from the prompt where the prompt gives it
("… and k = 800"). Then every typed sub-question is recomputed from its own prompt:

  - "… when X = v"                 the model's value at v;
  - "Find X when Y = c"            the X where the model equals c;
  - "Given Y = a when X = b, find k" (or "confirm N₀"): the constant;
  - a value at t = 0 ("Confirm the initial value", "Find P₀ when t = 0").

Where the prompt states a precision (n significant figures, n decimal places) the key
must be the true value rounded to it (§1.36: the three keys at :229, :380 and :404 were
not); where none is stated the key must be the true value at the precision it is stored
to. A stored sf field must agree with the s.f. the prompt asks. The game's graphFn, which
draws the curve, must agree with the model to 0.01% across the graph's range (CM2's drew
k = 161.2 for a stated condition that gives 162.4).

The marking is then played in the page through the game's own loadSQ / checkNumSQ /
checkSQ4: the true value, rounded as the prompt asks, must be marked correct. The bands
themselves are the shared precision marker's business (§1.36), not checked here.

A fault-injection self-test (a wrong key, a key at the wrong precision, a graph that
disagrees with its model, a reworded prompt) must FAIL each time; it runs unless
--no-selftest.

    python scripts/verify-growth-and-decay.py [--verbose] [--no-selftest]
"""
import argparse
import copy
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication,
                                        parse_expr, standard_transformations)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'growth-and-decay'
TRANSFORMS = standard_transformations + (implicit_multiplication, convert_xor)
K = sp.Symbol('K')          # the model's unknown constant (k, or N₀)

# A cooling prompt that asks for the constant the printed model shows restates the model with k: "find k (where model is
# T = 20 + ke^(−0.08t))". Its rate must be the printed model's.
RESTATED = re.compile(r'where model is T = 20 \+ ke\^\(−([\d.]+)t\)')


class Report:
    def __init__(self):
        self.fails = []

    def fail(self, sid, what, detail):
        self.fails.append('%s %s: %s' % (sid, what, detail))


def _braces(s, i):
    depth = 0
    for j in range(i, len(s)):
        depth += {'{': 1, '}': -1}.get(s[j], 0)
        if depth == 0:
            return j + 1
    raise ValueError('unbalanced braces in %r' % s)


def parse_model(tex):
    """'L = k \\times 0.98^T' -> (left name, SymPy expression in K and one variable)."""
    left, right = [p.strip() for p in tex.split('=', 1)]
    right = right.replace(r'\times', '*').replace('N_0', 'K').replace('−', '-')
    right = re.sub(r'(?<![A-Za-z])k(?=e\^)', 'K*', right)        # ke^{...}  -> K*exp(...)
    right = re.sub(r'(?<![A-Za-z])k(?![A-Za-z])', 'K', right)     # k \times …
    right = re.sub(r'(?<![A-Za-z])e\^([A-Za-z])', r'exp(\1)', right)  # e^y      -> exp(y)
    out, i = '', 0
    while i < len(right):
        if right.startswith('e^{', i) and (i == 0 or not right[i - 1].isalpha()):
            j = _braces(right, i + 2)
            out += 'exp(%s)' % right[i + 3:j - 1]
            i = j
        elif right.startswith('^{', i):
            j = _braces(right, i + 1)
            out += '^(%s)' % right[i + 2:j - 1]
            i = j
        else:
            out += right[i]
            i += 1
    names = {c: sp.Symbol(c) for c in set(re.findall(r'[A-Za-z]', out)) - set('expE') - {'K'}}
    names.update(K=K, exp=sp.exp, E=sp.E)
    return left, parse_expr(out, local_dict=names, transformations=TRANSFORMS)


def number(text):
    """'10,000' -> 10000; '1×10⁶' -> 1000000; '0.1s' -> 0.1."""
    text = text.strip().rstrip('.s').replace(',', '')
    m = re.match(r'^([\d.]+)\s*×\s*10([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', text)
    if m:
        exp = int(m.group(2).translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')))
        return sp.nsimplify(m.group(1)) * 10 ** exp
    return sp.nsimplify(text)


NUM = r'([\d.,]+(?:\s*×\s*10[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?s?)'


def asked(prompt):
    m = re.search(r'(\d) significant figures?', prompt)
    if m:
        return ('sf', int(m.group(1)))
    m = re.search(r'(\d) decimal places?', prompt)
    if m:
        return ('dp', int(m.group(1)))
    return None


def to_decimal(x):
    return Decimal(str(sp.N(x, 30)))


def round_as(x, how):
    d = to_decimal(x)
    if how[0] == 'dp':
        return d.quantize(Decimal(1).scaleb(-how[1]), rounding=ROUND_HALF_UP)
    if d == 0:
        return d
    return d.quantize(Decimal(1).scaleb(d.adjusted() - how[1] + 1), rounding=ROUND_HALF_UP)


def stored_dp(v):
    s = repr(float(v))
    if 'e' in s:
        s = format(Decimal(s), 'f')
    return 0 if s.endswith('.0') else len(s.split('.')[1]) if '.' in s else 0


def recompute(s, key):
    """(true value, how it is asked) for sub-question `key`, from its prompt alone."""
    sq = s[key]
    prompt = sq['prompt']
    left, model = parse_model(s['modelLatex'])
    restated = RESTATED.search(prompt)
    if restated:
        if '20 + ' not in s['modelLatex'] or '{-%st}' % restated.group(1) not in s['modelLatex']:
            raise ValueError('the model restated in the prompt is not the printed one')
        model = parse_expr('20 + K*exp(-%s*t)' % restated.group(1),
                           local_dict={'K': K, 't': sp.Symbol('t'), 'exp': sp.exp}, transformations=TRANSFORMS)
    var = [v for v in model.free_symbols if v != K]
    if len(var) != 1:
        raise ValueError('model %r: expected one variable' % s['modelLatex'])
    var = var[0]
    # the constant: stated in this prompt, else solved from the condition in sq3's prompt
    kval = None
    m = re.search(r'and k = ' + NUM, prompt)
    if m:
        kval = number(m.group(1))
    elif K in model.free_symbols:
        cond = re.search(r'Given (?:that )?(\w+) = ' + NUM + r' when (\w) = ' + NUM, s['sq3']['prompt'])
        if not cond:
            raise ValueError('the model has a constant and sq3 states no condition')
        kval = sp.solve(sp.Eq(model.subs(var, number(cond.group(4))), number(cond.group(2))), K)[0]
    find_k = re.search(r'find (?:the value of )?k\b|confirm N₀', prompt)
    if find_k:
        if K not in model.free_symbols:
            raise ValueError('asks for k but the model has none')
        return kval, asked(prompt)
    f = model.subs(K, kval) if kval is not None else model
    # "Find the least whole number n for which E is at least 100" (growth-and-decay-s1-007, Part 2 #16): the least
    # integer from which the model reaches the value, never a fractional count of devices or amplifiers
    least = re.match(r'Find the least whole number (\w) for which (\w) is at least ' + NUM, prompt)
    if least and sp.Symbol(least.group(1)) == var:
        roots = [r for r in sp.solve(sp.Eq(f, number(least.group(3))), var) if r.is_real]
        if len(roots) != 1:
            raise ValueError('%d real solutions' % len(roots))
        return sp.ceiling(roots[0]), None
    # "Find A when B = c": B the model's variable -> the value there ("Find L when T = 24",
    # "Find P₀ when t = 0"); B the modelled quantity -> solve for the variable ("Find t
    # when P = 10,000", "Find the half-life — when R = 40").
    m = re.match(r'Find (.+?) when (\w) = ' + NUM, prompt)
    if m and sp.Symbol(m.group(2)) != var:
        roots = [r for r in sp.solve(sp.Eq(f, number(m.group(3))), var) if r.is_real]
        if len(roots) != 1:
            raise ValueError('%d real solutions' % len(roots))
        return roots[0], asked(prompt)
    at = re.search(r'(?:when|after) (\w) = ' + NUM, prompt)
    if at and sp.Symbol(at.group(1)) == var:
        return f.subs(var, number(at.group(2))), asked(prompt)
    raise ValueError('prompt not understood: %r' % prompt)


def check_scenario(rep, s, graph_vals, verbose=False):
    sid = s['id']
    for key in ('sq1', 'sq3', 'sq4'):
        sq = s.get(key)
        if not sq:
            continue
        try:
            true, how = recompute(s, key)
        except Exception as e:  # noqa: BLE001  (an unreadable prompt is a finding)
            rep.fail(sid, key, 'cannot recompute %r: %s' % (sq['prompt'], e))
            continue
        if how:
            want = round_as(true, how)
            if Decimal(repr(float(sq['answer']))) != want:
                rep.fail(sid, key, '%r keyed %s; the model gives %s, %s to %d %s'
                         % (sq['prompt'], sq['answer'], sp.N(true, 8), want, how[1], how[0]))
        else:
            want = round_as(true, ('dp', stored_dp(sq['answer'])))
            if Decimal(repr(float(sq['answer']))).quantize(Decimal(1).scaleb(-stored_dp(sq['answer']))) != want:
                rep.fail(sid, key, '%r keyed %s; the model gives %s' % (sq['prompt'], sq['answer'], sp.N(true, 8)))
        if 'sf' in sq and how and how[0] == 'sf' and sq['sf'] != how[1]:
            rep.fail(sid, key, 'sf field %s, but the prompt asks %d s.f.' % (sq['sf'], how[1]))
    # Jon, 13 Oct 2026: a prompt that says "Estimate" names an estimation method (SR-12) or says "use the model to
    # estimate"; a calculation from the model to a stated precision says "Use the model to calculate".
    for key in ('sq1', 'sq3', 'sq4'):
        sq = s.get(key)
        if sq and re.match(r'\s*Estimate\b', sq['prompt']) and not re.search(
                r'use the model to estimate|by rounding|significant figure first', sq['prompt'], re.I):
            rep.fail(sid, key, '%r: "Estimate" with no estimation method; a calculation from the model says "Use the '
                     'model to calculate" (Jon, 13 Oct 2026)' % sq['prompt'])
    # the context makes sense at its values (Jon, 13 Oct 2026; L4_9 was a battery efficiency of 240%)
    units = {(s.get(k) or {}).get('unit') for k in ('sq1', 'sq3', 'sq4')}
    if '(%)' in s.get('context', '') or '%' in units:
        over = [(x, y) for x, y in graph_vals if not -1e-9 <= y <= 100.5]   # 0.5: a constant rounded to 1 d.p. (CM2: 100.003 at T = 24)
        if over:
            rep.fail(sid, 'context', 'a percentage (%s) but the model gives %.4g at %s = %g, outside 0-100%%'
                     % (s['context'][:50], over[0][1], s.get('graphXLabel', 'x'), over[0][0]))
    # the graph must draw the model (with the constant the stated condition gives)
    try:
        _, model = parse_model(s['modelLatex'])
        var = [v for v in model.free_symbols if v != K][0]
        if K in model.free_symbols:
            m = re.search(r'Given (?:that )?(\w+) = ' + NUM + r' when (\w) = ' + NUM, s['sq3']['prompt'])
            kval = sp.solve(sp.Eq(model.subs(var, number(m.group(4))), number(m.group(2))), K)[0]
            model = model.subs(K, kval)
        g = sp.lambdify(var, model, 'math')
        for x, y in graph_vals:
            want = g(x)
            if abs(y - want) > 1e-4 * max(abs(want), 1e-12):
                rep.fail(sid, 'graph', 'graphFn(%s) = %.6g but the model gives %.6g' % (x, y, want))
                break
    except Exception as e:  # noqa: BLE001
        rep.fail(sid, 'graph', 'cannot check: %s' % e)
    if verbose:
        print('  %-5s %s' % (sid, s['modelLatex']))


def check_bank(rep, bank, graphs, verbose=False):
    scenarios = [s for lvl in bank.values() for s in lvl]
    for s in scenarios:
        check_scenario(rep, s, graphs.get(s['id'], []), verbose)
    return scenarios


GRAPH_JS = """(id) => {
  const s = Object.values(Q).flat().find(q => q.id === id);
  const lo = s.graphXMin || 0, hi = s.graphXMax;
  const out = [];
  for (let k = 0; k <= 20; k++) { const x = lo + (hi - lo) * k / 20; out.push([x, s.graphFn(x)]); }
  return out;
}"""

PLAY_JS = """async (a) => {
  const q = Object.values(Q).flat().find(s => s.id === a.id);
  const realTimeout = window.setTimeout;
  window.setTimeout = () => 0;
  const out = {};
  try {
    G.questions = [q]; G.qIdx = 0; G.level = a.level;
    MaffsLock.FRESH_MS = 0;   // every try is played at once, each on a freshly loaded sub-question
    const order = q.sq_order.filter(n => n <= 3 || (n === 4 && G.level !== 'core'));
    for (const [tag, v] of Object.entries(a.values)) {
      const n = Number(tag.split(':')[0]);
      G.sqIdx = order.indexOf(n);
      if (G.sqIdx < 0) continue;
      loadSQ(q);
      document.getElementById('sqFb').innerHTML = '';
      document.getElementById('sqInput').value = v;
      if (n === 4) checkSQ4(); else checkNumSQ(n);
      out[tag] = document.getElementById('sqFb').textContent;
    }
  } finally { window.setTimeout = realTimeout; }
  return out;
}"""


def typed_values(s):
    """What is typed into each sub-question, tagged 'n:kind': the true value as asked ('right', marked correct); one
    unit away at the asked precision ('up', 'down') and, on sq4, 0 and the sign error ('zero', 'neg'), none marked
    correct; the true value to more figures than asked ('long', the format message, unmarked). Jon, 2 Oct 2026 (todo
    1.36): marked to the precision the question states (growth-and-decay-s1-005)."""
    vals = {}
    for n in (1, 3, 4):
        sq = s.get('sq%d' % n)
        if not sq:
            continue
        try:
            true, how = recompute(s, 'sq%d' % n)
        except Exception:  # noqa: BLE001  (reported by check_scenario)
            continue
        if not how:
            vals['%d:right' % n] = format(to_decimal(true).normalize(), 'f')
            continue
        r = round_as(true, how)
        unit = Decimal(1).scaleb(-how[1]) if how[0] == 'dp' else Decimal(1).scaleb(r.adjusted() - how[1] + 1)
        vals['%d:right' % n] = format(r, 'f')
        vals['%d:up' % n] = format(r + unit, 'f')
        vals['%d:down' % n] = format(r - unit, 'f')
        longer = round_as(true, ('sf', 9)) if how[0] == 'sf' else round_as(true, ('dp', how[1] + 6))
        if longer != r:
            vals['%d:long' % n] = format(longer, 'f')
        if n == 4:
            vals['4:zero'] = '0'
            vals['4:neg'] = format(-r, 'f')
    return vals


def check_played(rep, scenarios, played):
    for s in scenarios:
        for tag, text in (played.get(s['id']) or {}).items():
            n, kind = tag.split(':')
            if kind == 'right' and 'Correct' not in text:
                rep.fail(s['id'], 'marking (sq%s)' % n, 'typed the true value as asked; the game said %r' % text.strip()[:100])
            elif kind in ('up', 'down', 'zero', 'neg') and 'Correct' in text:
                rep.fail(s['id'], 'marking (sq%s %s)' % (n, kind), 'a wrong value was marked correct: %r' % text.strip()[:100])
            elif kind == 'long' and ('Correct' in text or 'Incorrect' in text or 'Right value' not in text):
                rep.fail(s['id'], 'marking (sq%s long)' % n, 'the true value to more figures than asked should get the format '
                         'message, unmarked (SR-3); the game said %r' % text.strip()[:100])


# ANSWER-BOX-TEXT (Jon, 15 Nov 2026): the answer box is a text box (inputmode="decimal": no answer in the bank is
# negative), and what is typed reaches MaffsAnswer unchanged: "1,000" gets the 'unreadable' message and is not marked;
# a money answer typed with its £ is read as money. A number box turned both into "".
BOXES_JS = """() => {
  const realTimeout = window.setTimeout; window.setTimeout = () => 0;
  const out = [], raws = [], wrapped = {};
  for (const f of ['exact', 'decimal', 'money', 'parse']) { wrapped[f] = MaffsAnswer[f]; MaffsAnswer[f] = function (raw) { raws.push(String(raw)); return wrapped[f].apply(this, arguments); }; }
  try {
    MaffsLock.FRESH_MS = 0;
    const all = Object.entries(Q).flatMap(([lv, items]) => items.map(q => [lv, q]));
    const plain = all.find(([lv, q]) => !sqCur(q.sq1)), money = all.find(([lv, q]) => sqCur(q.sq1));
    for (const [what, hit, typed] of [['a reading', plain, '1,000'], ['a money answer', money, null]]) {
      if (!hit) { out.push('no ' + what + ' to test'); continue; }
      const [lv, q] = hit;
      G.questions = [q]; G.qIdx = 0; G.level = lv; G.sqIdx = q.sq_order.indexOf(1); loadSQ(q);
      const b = document.getElementById('sqInput');
      if (b.type !== 'text') out.push(q.id + ' sq1: the box is type="' + b.type + '", not a text box');
      if (b.getAttribute('inputmode') !== 'decimal') out.push(q.id + ' sq1: the box has no inputmode="decimal"');
      const t = typed !== null ? typed : sqCur(q.sq1) + q.sq1.answer;
      document.getElementById('sqFb').innerHTML = ''; raws.length = 0; b.value = t;
      const before = G.totalSQs; checkNumSQ(1);
      if (!raws.includes(t)) out.push(q.id + ' sq1: typed ' + JSON.stringify(t) + ', MaffsAnswer read ' + JSON.stringify(raws));
      const fb = document.getElementById('sqFb').textContent;
      if (typed !== null) {
        if (G.totalSQs !== before) out.push(q.id + ' sq1: typed ' + JSON.stringify(t) + ' was marked');
        if (fb.indexOf(MaffsAnswer.message('unreadable', t).replace(/<[^>]*>/g, '').slice(0, 20)) < 0) out.push(q.id + ' sq1: typed ' + JSON.stringify(t) + ', no unreadable message (' + fb + ')');
      } else if (!/Correct/.test(fb)) out.push(q.id + ' sq1: the key typed with its £ (' + t + ') was not marked correct (' + fb + ')');
    }
  } finally { for (const f in wrapped) MaffsAnswer[f] = wrapped[f]; window.setTimeout = realTimeout; }
  return out;
}"""


# CALC-CLEAR-ON-RIGHT (Jon, 14 Dec 2026): a right answer clears the calculator, but not between the parts of one scenario
# (CM2 finds k in sub-question 3 and uses it in sub-question 1): every right part but the last leaves the working, the last
# clears it, a wrong answer never does. Played on every scenario, right answers typed as the bank holds them.
CALC_JS = """() => {
  const realTimeout = window.setTimeout; window.setTimeout = () => 0;
  const out = [], seen = [];
  try {
    MaffsLock.FRESH_MS = 0;
    const show = () => calc.display().result;
    const prime = () => { calc.press('C'); ['2', '+', '3', '='].forEach(k => calc.press(k)); };
    for (const [lv, items] of Object.entries(Q)) for (const q of items) {
      G.questions = [q]; G.qIdx = 0; G.level = lv; G.sqIdx = 0; loadSQ(q);
      const order = q.sq_order.filter(n => n <= 3 || (n === 4 && lv !== 'core'));
      prime();
      for (let i = 0; i < order.length; i++) {
        const n = order[i], sq = q['sq' + n], last = i === order.length - 1;
        document.getElementById('sqFb').innerHTML = '';
        if (n === 2) {
          const b = document.getElementById('sqInput');
          const wrong = [...document.querySelectorAll('.mcq-btn')].findIndex((x, k) => k !== 0);
          checkMCQ(0, true);
        } else {
          document.getElementById('sqInput').value = String(sq.answer);
          if (n === 4) checkSQ4(); else checkNumSQ(n);
        }
        const want = last ? '0' : '5';
        if (show() !== want) out.push(q.id + ' part ' + (i + 1) + ' of ' + order.length + ' (sq' + n + '): the calculator shows ' + show() + ', expected ' + want);
        G.sqIdx++; if (!last) loadSQ(q);
      }
      seen.push(q.id);
    }
    // a wrong answer never clears
    const q = Object.values(Q)[0][0];
    G.questions = [q]; G.qIdx = 0; G.level = Object.keys(Q)[0]; G.sqIdx = q.sq_order.indexOf(1); loadSQ(q); prime();
    document.getElementById('sqInput').value = '999999'; checkNumSQ(1);
    if (show() !== '5') out.push(q.id + ': a wrong answer cleared the calculator');
  } finally { window.setTimeout = realTimeout; }
  return out.concat(seen.length ? [] : ['no scenario was played']);
}"""


def load(patch_js=None, play=True, only=None, flow_patch=None):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            page = browser.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/' + SLUG + '/?cb=verify', wait_until='load', timeout=20000)
            page.wait_for_function('typeof Q !== "undefined" && typeof checkSQ4 === "function"', timeout=8000)
            if patch_js:
                page.evaluate(patch_js)
            bank = page.evaluate('JSON.parse(JSON.stringify(Q))')
            graphs, played = {}, {}
            played['__boxes__'] = page.evaluate(BOXES_JS)
            played['__calc__'] = page.evaluate(CALC_JS)
            played['__work__'] = page.evaluate(WORK_JS)
            if flow_patch:
                page.evaluate(flow_patch)
            played['__flow__'] = page.evaluate(FLOW_JS)
            for lvl, items in bank.items():
                for s in items:
                    if not play or (only is not None and s['id'] not in only):
                        continue
                    graphs[s['id']] = page.evaluate(GRAPH_JS, s['id'])
                    played[s['id']] = page.evaluate(PLAY_JS, dict(id=s['id'], level=lvl, values=typed_values(s)))
            browser.close()
            if errors:
                sys.exit('page errors: %s' % '; '.join(errors[:5]))
            return bank, graphs, played
    finally:
        proc.terminate()
        proc.wait()


# SR-36 / canon 7.6 (FEEDBACK-TEACHES): every part has working, shown after a right answer, a wrong choice and a
# revealed answer, and the part waits on Next. Every "=" and "\approx" in it is recomputed here from the model.
WORK_JS = """() => Object.fromEntries(Object.values(Q).flat().map(q => [q.id,
  Object.fromEntries([1,2,3,4].filter(n => q['sq' + n]).map(n => [n, working(q, n)]))]))"""

FLOW_JS = """() => {
  const realTimeout = window.setTimeout; window.setTimeout = () => 0;
  const out = [];
  try {
    MaffsLock.FRESH_MS = 0;
    for (const q of [Q.core[0], Q.alevel[0], Q.level4[0]]) {
      G.questions = [q]; G.qIdx = 0; G.level = Q.core.includes(q) ? 'core' : Q.alevel.includes(q) ? 'alevel' : 'level4';
      const order = q.sq_order.filter(n => n <= 3 || (n === 4 && G.level !== 'core'));
      for (const n of order) {
        const sq = q['sq' + n];
        const tries = n === 2 ? ['right', 'wrong'] : ['right', 'hint'];
        for (const how of tries) {
          G.sqIdx = order.indexOf(n); loadSQ(q);
          const fb = document.getElementById('sqFb');
          if (n === 2) {
            const opts = [...document.querySelectorAll('.mcq-btn')];
            const b = opts.find(o => (o.textContent === sq.correct) === (how === 'right'));
            if (!b) { out.push(q.id + ' sq2: no option to press'); continue; }
            b.click();
          } else if (how === 'right') {
            document.getElementById('sqInput').value = sqMark(sq, '0').key;
            if (n === 4) checkSQ4(); else checkNumSQ(n);
          } else { useHint(n); }
          const box = how === 'hint' ? document.getElementById('hintBox') : fb;
          const w = box.querySelector('.working');
          const where = q.id + ' sq' + n + ' (' + how + ')';
          if (!w || !w.querySelector('.wl') || w.querySelector('.katex-error') || w.textContent.includes('\\\\(')) out.push(where + ': no working, or it does not render');
          if (how !== 'hint' && (!fb.querySelector('.maffs-next') || G.sqIdx !== order.indexOf(n))) out.push(where + ': the part does not wait on Next');
          MaffsLock.clearTimers();
        }
      }
    }
  } finally { window.setTimeout = realTimeout; }
  return out;
}"""

MATHS_RE = re.compile(r'\\\((.+?)\\\)')


def side_value(text, env):
    """A side of a working equation: numbers, \\ln, powers, and the model's letters taken from env."""
    t = text.strip().replace(r'\%', '/100').replace(r'\times', '*').replace(r'\div', '/').replace('N_0', 'K')
    t = re.sub(r'e\^\{', 'exp{', t)
    t = re.sub(r'\\ln\s*\(', 'log(', t)
    t = re.sub(r'\\ln\s*([\d.]+)', r'log(\1)', t)
    while 'exp{' in t:
        i = t.index('exp{')
        j = _braces(t, i + 3)
        t = t[:i] + 'exp(' + t[i + 4:j - 1] + ')' + t[j:]
    while '^{' in t:
        i = t.index('^{')
        j = _braces(t, i + 1)
        t = t[:i] + '^(' + t[i + 2:j - 1] + ')' + t[j:]
    t = re.sub(r'(?<![A-Za-z])k(?![A-Za-z])', 'K', t)
    names = dict(exp=sp.exp, log=sp.log, E=sp.E)
    for name in env:
        names[name] = sp.Symbol(name)
    expr = parse_expr(t, local_dict=names, transformations=TRANSFORMS)
    letters = bool(expr.free_symbols)
    val = expr.subs({sp.Symbol(k): v for k, v in env.items()})
    if val.free_symbols:
        raise ValueError('a letter with no value in %r' % text)
    return float(val), letters


def check_chain(span, env):
    """Every '=' / '\\approx' of one maths span is true."""
    parts = re.split(r'(=|\\approx)', span)
    if len(parts) == 1:
        return True
    sides = [side_value(p, env) for p in parts[0::2]]
    for k, op in enumerate(parts[1::2]):
        (a, al), (b, bl) = sides[k], sides[k + 1]
        if al or bl:      # a letter against figures: the constant may be shown rounded to 4 s.f.
            ok = abs(a - b) <= 6e-4 * max(abs(a), abs(b), 1e-9)
        elif op == '=':
            ok = abs(a - b) <= 1e-9 * max(abs(a), abs(b), 1)
        else:
            ok = round_as(sp.Float(a, 15), ('sf', 4)) == Decimal(parts[2 * k + 2].strip())
        if not ok:
            return False
    return True


def check_working(rep, scenarios, work):
    for s in scenarios:
        left, model = parse_model(s['modelLatex'])
        var = next(v for v in model.free_symbols if v != K)
        kval = recompute(s, 'sq3')[0] if K in model.free_symbols and re.search(r'find (?:the value of )?k\b|confirm N₀', s['sq3']['prompt']) else None
        if kval is None and K in model.free_symbols:
            cond = re.search(r'Given (?:that )?(\w+) = ' + NUM + r' when (\w) = ' + NUM, s['sq3']['prompt'])
            kval = sp.solve(sp.Eq(model.subs(var, number(cond.group(4))), number(cond.group(2))), K)[0]
        f = model.subs(K, kval) if kval is not None else model
        for n in (1, 2, 3, 4):
            sq = s.get('sq%d' % n)
            if not sq:
                continue
            lines = (work.get(s['id']) or {}).get(str(n)) or []
            where = (s['id'], 'working (sq%d)' % n)
            if not lines:
                rep.fail(*where, 'no working')
                continue
            text = ' '.join(lines)
            try:
                env = {}
                if n != 2:
                    true, how = recompute(s, 'sq%d' % n)
                    key = round_as(true, how) if how else to_decimal(true)
                    at = re.search(r'(?:when|after) (\w) = ' + NUM, sq['prompt'])
                    target = re.search(r'(?:when ' + str(left).replace('₀', '') + r' = |at least |find (?:the value of )?\w when \w+ = )' + NUM, sq['prompt'])
                    if n == 4:
                        v = number(re.search(r'(?:= |at least )' + NUM, sq['prompt']).group(1))
                        x = [r for r in sp.solve(sp.Eq(f, v), var) if r.is_real][0]
                    else:
                        x = number((at or re.search(r'when (\w) = ' + NUM, sq['prompt'])).group(2))
                        v = f.subs(var, x)
                    env = {str(var): x, left: v}
                    if kval is not None:
                        env['K'] = kval
                    elif n == 3 and re.search(r'find k\b', sq['prompt']):   # the letter is only in the question
                        env['K'] = sp.Rational(str(sq['answer']))
                    last = re.split(r'=|\\approx', MATHS_RE.findall(lines[-1])[-1])[-1].strip()
                    want = sp.ceiling(x) if 'least whole number' in sq['prompt'] else key
                    if abs(float(last) - float(want)) > 1e-9 * max(abs(float(want)), 1):
                        rep.fail(*where, 'ends on %s, the answer is %s' % (last, want))
                else:
                    m = re.search(r'([\d.]+)\^\{?[A-Za-df-z]', s['modelLatex'].replace(r'\times', ' '))
                    if s['modelLatex'] == 'C = e^y':
                        continue
                    if m:
                        b = Decimal(m.group(1))
                        pct = re.search(r'a (rise|fall) of ([\d.]+)% each time', text)
                        if b < 2:
                            if not pct or Decimal(pct.group(2)) != abs(b - 1) * 100 or (pct.group(1) == 'rise') != (b > 1):
                                rep.fail(*where, 'the percentage change does not follow from %s' % b)
                        elif 'So it is %s times as big each time.' % b not in text:
                            rep.fail(*where, 'the multiplier %s is not stated' % b)
                    else:
                        r = re.search(r'e\^\{(-?[\d.]+)', s['modelLatex'])
                        r = float(r.group(1))
                        if ('negative, so it decays' in text) != (r < 0) or ('positive, so it grows' in text) != (r > 0):
                            rep.fail(*where, 'the direction does not follow from the rate %s' % r)
                for span in MATHS_RE.findall(text):
                    if n == 2 and re.search(r'[A-Za-z]', re.sub(r'\\[a-z]+', '', span)):
                        continue
                    if not check_chain(span, env):
                        rep.fail(*where, 'not true: %s' % span)
            except Exception as ex:  # noqa: BLE001
                rep.fail(*where, 'cannot read the working (%s): %s' % (ex, text[:150]))


def sweep_fails(rep, bank, html):
    """SWEEP-1 rulings (13 Oct 2026): R7 (no running Time on the HUD), the two drafted contexts (Part B), and Part 2 #16
    (a count of devices or amplifiers is keyed as the least whole number)."""
    by = {s['id']: s for lvl in bank.values() for s in lvl}
    if 'id="hudTimer"' in html:
        rep.fail('hud', 's1-008', 'the running Time is on the HUD; Hidden Count-Up means it is never shown (R7)')
    al12, l414 = by.get('AL12', {}), by.get('L4_14', {})
    if 'light intensity' not in al12.get('context', '') or 'Pressure' in al12.get('context', '') or 'atm' in al12.get('graphYLabel', ''):
        rep.fail('AL12', 's1-003', 'pressure falling with depth in water is false; the context is light intensity in sea water (Jon\'s wording)')
    if 'bacteria' not in l414.get('context', '') or 'Hardness' in l414.get('context', '') or 'HV' in l414.get('graphYLabel', ''):
        rep.fail('L4_14', 's1-004', 'a hardness of 3,610 HV is not physical; the context is bacteria in thousands (Jon\'s wording)')
    for sid in ('AL11', 'L4_6'):
        if not by.get(sid, {}).get('sq4', {}).get('prompt', '').startswith('Find the least whole number'):
            rep.fail(sid, 's1-007', 'a count of devices or amplifiers is keyed as a fraction; Part 2 #16 keys the least whole number')


def selftest(bank, graphs, played):
    lines, ok = [], True
    base = Report()
    check_played(base, check_bank(base, bank, graphs), played)
    clean = [s for lvl in bank.values() for s in lvl
             if s.get('sq4') and not any(f.startswith(s['id'] + ' ') for f in base.fails)]
    if not clean:
        return False, ['  self-test skipped: no clean scenario with an sq4']
    target = clean[0]['id']

    def expect(name, fn):
        nonlocal ok
        rep = Report()
        fn(rep)
        rep.fails = [f for f in rep.fails if f not in base.fails]
        caught = bool(rep.fails)
        ok = ok and caught
        lines.append('  self-test %-34s %s' % (name, ('caught: ' + rep.fails[0][:110]) if caught else '*** MISSED ***'))

    def only(b, sid):
        """The bank cut to one scenario: a planted fault is in one, and no check reads across two, so re-reading all
        the others for every plant only costs time (it outgrew the CI line's budget at 40 a level)."""
        return {lvl: [s for s in items if s['id'] == sid] for lvl, items in b.items()}

    def mutated(fn):
        b = only(copy.deepcopy(bank), target)
        fn(next(s for lvl in b.values() for s in lvl))
        return b

    expect('wrong sq4 key (+0.3)', lambda rep: check_bank(rep, mutated(lambda s: s['sq4'].__setitem__('answer', round(s['sq4']['answer'] + 0.3, 4))), graphs))
    expect('sq1 key at 4 s.f. for a 3 s.f. ask', lambda rep: check_bank(rep, mutated(
        lambda s: s['sq1'].__setitem__('answer', float(round_as(recompute(s, 'sq1')[0], ('sf', 4))))), graphs))
    bad = dict(graphs)
    bad[target] = [(x, y * 1.01) for x, y in graphs[target]]
    expect('graph disagrees with its model', lambda rep: check_bank(rep, only(bank, target), bad))
    html = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'games', 'growth-and-decay', 'index.html'), encoding='utf-8').read()
    expect('s1-008: the HUD Time back', lambda rep: sweep_fails(rep, bank, html + '<div id="hudTimer"></div>'))

    def al12_old(b):
        s = next(x for lvl in b.values() for x in lvl if x['id'] == 'AL12')
        s['context'] = 'Pressure (atm) decreases with depth (m).'
    b12 = copy.deepcopy(bank)
    al12_old(b12)
    expect('s1-003: AL12 as pressure under water', lambda rep: sweep_fails(rep, b12, html))

    def l414_old(b):
        s = next(x for lvl in b.values() for x in lvl if x['id'] == 'L4_14')
        s['context'] = 'Hardness (HV) increases with tempering temperature (°C).'
    b414 = copy.deepcopy(bank)
    l414_old(b414)
    expect('s1-004: L4_14 as 3,610 HV steel', lambda rep: sweep_fails(rep, b414, html))

    def al11_old(b):
        s = next(x for lvl in b.values() for x in lvl if x['id'] == 'AL11')
        s['sq4']['prompt'] = 'Find n when E = 100. Give your answer to 3 significant figures.'
    b11 = copy.deepcopy(bank)
    al11_old(b11)
    expect('s1-007: AL11 keyed 4.64 devices', lambda rep: sweep_fails(rep, b11, html))
    expect('reworded prompt', lambda rep: check_bank(rep, mutated(lambda s: s['sq4'].__setitem__('prompt', 'Describe the curve.')), graphs))
    expect('"Estimate" with no method', lambda rep: check_bank(rep, mutated(
        lambda s: s['sq1'].__setitem__('prompt', s['sq1']['prompt'].replace('Use the model to calculate', 'Estimate'))), graphs))

    def old_l4_9(s):
        s['context'] = 'Battery efficiency (%) decreases with charge cycles (hundreds). c = hundreds of cycles.'
        s['sq1']['unit'] = s['sq3']['unit'] = '%'
    b49 = copy.deepcopy(bank)
    b49 = only(b49, 'L4_9')
    old_l4_9(next(s for lvl in b49.values() for s in lvl))
    expect('L4_9 as a 240% efficiency', lambda rep: check_bank(rep, b49, graphs))
    _, _, lie = load("""(() => { const s = Object.values(Q).flat().find(q => q.id === %r);
        s.sq4.answer = s.sq4.answer + 1; })()""" % target, only={target})
    expect('sq4 marked against a wrong key', lambda rep: check_played(rep, clean[:1], lie))
    _, _, old = load("""(() => { window.sqMark = function (sq, raw) { const v = parseFloat(raw);
        const tol = sq === G.questions[G.qIdx].sq4 ? 0.15 : 0.02 * Math.abs(sq.answer) + 0.01;
        return {res: Math.abs(v - sq.answer) <= tol ? 'correct' : 'wrong', key: String(sq.answer), opts: {}}; }; })()""",
        only={'CM1', 'L4_1'})
    # ANSWER-BOX-TEXT: the box back to a number box must fail the answer-box test
    _, _, nb = load("""(() => { const L = loadSQ; loadSQ = function (q) { L(q); const b = document.getElementById('sqInput');
        if (b) b.type = 'number'; }; })()""", play=False)
    caught = bool(nb.get('__boxes__'))
    ok = ok and caught
    lines.append('  self-test %-34s %s' % ('ANSWER-BOX-TEXT: the box back to type=number', ('caught: ' + nb['__boxes__'][0][:90]) if caught else '*** MISSED ***'))
    # CALC-CLEAR-ON-RIGHT: every part clearing, and the last part never clearing, must each fail the calculator test
    for name, patch in (('CALC: every right part clears (no `more`)', "sqMore = function () { return false; };"),
                        ('CALC: the last part keeps the working', "sqMore = function () { return true; };")):
        _, _, cm = load("(() => { %s })()" % patch, play=False)
        caught = bool(cm.get('__calc__'))
        ok = ok and caught
        lines.append('  self-test %-34s %s' % (name, ('caught: ' + cm['__calc__'][0][:90]) if caught else '*** MISSED ***'))
    scen = [s for lvl in bank.values() for s in lvl]
    # FEEDBACK-TEACHES: a wrong figure, no working, and a part that moves on by itself must each be caught
    one = [s for s in scen if s['id'] == 'CM1']
    wrong = {'CM1': {k: [ln.replace(r'\approx ', r'\approx 1') for ln in v] for k, v in played['__work__']['CM1'].items()}}
    rep = Report()
    check_working(rep, one, wrong)
    caught = bool(rep.fails)
    ok = ok and caught
    lines.append('  self-test %-34s %s' % ('working: a wrong figure', 'caught' if caught else '*** MISSED ***'))
    for name, patch in (('working: not shown', "window.workingHTML = function () { return ''; };"),
                        ('working: the part moves on by itself', "window.waitNext = function (fb, q) { G.sqIdx++; loadSQ(q); };")):
        _, _, fl = load(play=False, flow_patch='(() => { %s })()' % patch)
        caught = bool(fl.get('__flow__'))
        ok = ok and caught
        lines.append('  self-test %-34s %s' % (name, ('caught: ' + fl['__flow__'][0][:90]) if caught else '*** MISSED ***'))
    for name, sid, tag in (('old sq1 band (CM1 735, 736 accepted)', 'CM1', 'marking (sq1 up)'),
                           ('old sq4 band (L4_1, 0 accepted)', 'L4_1', 'marking (sq4 zero)')):
        rep = Report()
        check_played(rep, scen, old)
        caught = any(f.startswith(sid + ' ' + tag) for f in rep.fails)
        ok = ok and caught
        lines.append('  self-test %-34s %s' % (name, 'caught' if caught else '*** MISSED ***'))
    return ok, lines


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--no-selftest', action='store_true')
    args = ap.parse_args()
    bank, graphs, played = load()
    rep = Report()
    sweep_fails(rep, bank, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'games', 'growth-and-decay', 'index.html'), encoding='utf-8').read())
    scenarios = check_bank(rep, bank, graphs, args.verbose)
    check_played(rep, scenarios, played)
    check_working(rep, scenarios, played['__work__'])
    for f in played['__flow__']:
        rep.fail('FLOW', 'working and Next', f)
    for f in played.get('__boxes__', []):
        rep.fail('BOX', 'answer box', f)
    for f in played.get('__calc__', []):
        rep.fail('CALC', 'calculator clears on a right answer', f)
    for f in rep.fails:
        print('FAIL ' + f)
    ok = not rep.fails
    if not args.no_selftest:
        s_ok, lines = selftest(bank, graphs, played)
        print('\nFault-injection self-test (patched copies; the file is never touched):')
        for ln in lines:
            print(ln)
        ok = ok and s_ok
    bad = {f.split(' ', 1)[0] for f in rep.fails}
    print('\n%s: %d FAIL(s) across %d of %d scenarios' % ('PASS' if ok else 'FAILED', len(rep.fails), len(bad), len(scenarios)))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
