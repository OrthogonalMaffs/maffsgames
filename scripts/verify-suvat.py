#!/usr/bin/env python3
# ci-line: SUVAT Selector (every key from the data both ways, at its stated precision; marking through MaffsAnswer in Chromium) |
"""SUVAT Selector: every typed key recomputed from the data, at the precision the step states, marked by MaffsAnswer.

The tranche 5 audit (6 Oct 2026) found a sprinter with no real solution keyed u = 4 (level4[7]), a signed v_y keyed
positive (ALEVEL[34]), an item whose "find" was also a known (ALEVEL[39]), answers rounded early (ALEVEL[18], [41],
[48]), a launch height that never said the particle lands (ALEVEL[22]), local parseFloat-and-tolerance marking with no
precision stated (SR-1), multi-step items logged from their last step only, and wrong answers on fixed timers.
Project Claude supplied replacement data for level4[7] and ALEVEL[39] (7 Oct 2026).

Keys. Each step is solved again from its own data with SymPy (the item's equation, solved for its unknown), by two
  routes: from the exact data (a component from its speed and angle), and from the values the student is shown (the
  rounded components on the chips, the previous step's key). A step that states a precision (dp) must have both
  routes round, half up, to its key at dp; a step that states none must have both routes equal the key exactly.
  Second steps follow SECOND (each step's own formula as its prompt states it). Level 4 keys are exact.
Phase 0. u_x and u_y are the speed's components, to 2 d.p.
Working. Every step's key, as the step states it, appears in the item's working.
Chromium (390x844, both levels). Every step of every item is played through the game's own handler: the key at its
  precision is marked right; the key one unit out in its last place is marked wrong and waits for Next (MaffsNext);
  an unrounded answer (where a precision is stated) is not marked at all ('format'), and nor is "abc"; the prompt
  states the precision. Every phase 0 too.

Gravity (SR-37; contract GRAVITY-RULE, 4 Dec 2026). GRAVITY lists the items that use the acceleration due to gravity.
  Each states one value in its scenario ("g = 9.81 m/s²", "a = −9.8"), and that value is its level's: 9.8 at A-Level,
  9.81 at Level 4, never 10. Its steps are solved with THAT value (the sign from its known a; item 23's h = ½gt²), never
  a constant here or in the page; the a on its chip, and every 9.8.. written in its prompts and working, is the same
  value. An item outside GRAVITY neither states g nor has a known a of 9.8 or 9.81. Three plants: a key worked with
  the other level's g, an item stating it, g = 10 put back.

A self-test plants two of the audit's own faults back (t5-002: v_y keyed +0.32; t5-007: the range keyed 103.5 to
1 d.p.); each must FAIL naming its item.

    python scripts/verify-suvat.py [--no-selftest] [--against FILE] [--katex-dir DIR]
"""
import argparse
import os
import re
import sys
from decimal import ROUND_HALF_UP, Decimal

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'suvat'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
s_, u_, v_, a_, t_ = sp.symbols('s u v a t')
EQ = {'v = u + at': sp.Eq(v_, u_ + a_ * t_), 's = ut + ½at²': sp.Eq(s_, u_ * t_ + a_ * t_ ** 2 / 2),
      'v² = u² + 2as': sp.Eq(v_ ** 2, u_ ** 2 + 2 * a_ * s_), 's = ½(u+v)t': sp.Eq(s_, (u_ + v_) * t_ / 2),
      's = vt − ½at²': sp.Eq(s_, v_ * t_ - a_ * t_ ** 2 / 2)}
V = {'s': s_, 'u': u_, 'v': v_, 'a': a_, 't': t_}
TAGS = {('l4', 7): 't5-001', ('al', 34): 't5-002', ('al', 39): 't5-003', ('al', 18): 't5-007', ('al', 41): 't5-007',
        ('al', 48): 't5-007', ('al', 22): 't5-008'}
# SR-37 (canon 0.3): A-Level takes g = 9.8, every other level 9.81, never 10
SR37 = {'al': sp.Rational(98, 10), 'l4': sp.Rational(981, 100)}
# The items that use g (ALEVEL[23] in its second step only: its first step is the horizontal motion)
GRAVITY = {'l4': {1, 5},
           'al': {15, 17, 18, 19, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43,
                  44, 45, 46, 47, 48, 49}}
G_LIT = r'(?<![\d.])9\.8\d*'


def stated_g(q):
    """Every value of g the scenario states, as written: 'g = 9.81', or a non-zero 'a = −9.8'."""
    sc = q['scenario']
    vals = re.findall(r'\bg\s*=\s*(\d+(?:\.\d+)?)', sc)
    vals += [x for x in re.findall(r'\ba\s*=\s*[\u2212-]?\s*(\d+(?:\.\d+)?)', sc) if float(x) != 0]
    return sorted(set(vals))


def check_gravity(fails, lvl, i, q):
    """SR-37 for one item; returns the g its steps are solved with (None for an item that does not use g)."""
    w = where(lvl, i)
    ka = q['known'].get('a')
    if i not in GRAVITY[lvl]:
        if re.search(r'\bg\s*=', q['scenario']):
            fails.append('%s: states g but is not in GRAVITY: list it, so that it is solved with the g it states' % w)
        if ka is not None and abs(ka) in (9.8, 9.81):
            fails.append('%s: a known a of %s but not in GRAVITY: list it (SR-37)' % (w, ka))
        return None
    st = stated_g(q)
    if len(st) != 1:
        fails.append('%s: uses g and must state one value of it in its scenario; it states %s (SR-37)'
                     % (w, ', '.join(st) or 'none'))
        return SR37[lvl]
    g = sp.Rational(st[0])
    if g != SR37[lvl]:
        fails.append('%s: states g = %s; SR-37 gives g = %s at this level (A-Level 9.8, every other level 9.81, '
                     'never 10)' % (w, st[0], sp.N(SR37[lvl], 3)))
    if ka is not None and ka != 0 and sp.nsimplify(abs(ka)) != g:
        fails.append('%s: its chip shows a = %s, but its scenario states %s' % (w, ka, st[0]))
    texts = [q.get('working', '')] + [st_.get('prompt', '') for st_ in q.get('steps', [])]
    for lit in sorted(set(re.findall(G_LIT, ' '.join(texts)))):
        if lit != st[0]:
            fails.append('%s: its working or a prompt writes %s, but its scenario states %s' % (w, lit, st[0]))
    return g


# Items asking for a magnitude (the prompt says |...| or "Give magnitude"): the key is the size of the solution
SIGNED = {('al', 34, 0)}        # v_y asked with its sign


def where(lvl, i, j=None):
    t = TAGS.get((lvl, i))
    return '%s[%d]%s%s' % ({'al': 'ALEVEL', 'l4': 'LEVEL4'}[lvl], i, '' if j is None else ' step %d' % (j + 1),
                           ' (suvat-%s)' % t if t else '')


def rnd(x, dp):
    return Decimal(str(sp.N(x, 40))).quantize(Decimal(1).scaleb(-dp), ROUND_HALF_UP)


def ux(q, exact):
    p = q['phase0']
    return p['speed'] * sp.cos(sp.rad(p['angle'])) if exact else sp.nsimplify(p['ux'])


# A second step, as its prompt states it: (first step's value, item, exact route?) -> value
SECOND = {
    18: lambda r, q, x: 30 / r,                                       # u_x = 30 / t
    23: lambda r, q, x: sp.Rational(1, 2) * q['_g'] * r ** 2,          # h = 1/2 g t^2, the g the item states
    24: lambda r, q, x: sp.sqrt(10 ** 2 + r ** 2),                    # speed from v_x = 10
    25: lambda r, q, x: sp.sqrt(18 ** 2 + r ** 2),
    27: lambda r, q, x: 40 / r,
    34: lambda r, q, x: sp.sqrt(ux(q, x) ** 2 + r ** 2),
    37: lambda r, q, x: ux(q, x) * r,
    39: lambda r, q, x: ux(q, x),                                     # at the top the speed is u_x
    41: lambda r, q, x: ux(q, x) * r,
    42: lambda r, q, x: sp.asin(r / 24) * 180 / sp.pi,
    45: lambda r, q, x: sp.sqrt(ux(q, x) ** 2 + r ** 2),
    48: lambda r, q, x: ux(q, x) * r,
    49: lambda r, q, x: r / sp.sin(sp.pi / 3),
}


def first(q, exact):
    kn = dict(q['known'])
    if q.get('_g') is not None and kn.get('a'):          # a gravity item: the g it states, with its known a's sign
        kn['a'] = q['_g'] if kn['a'] > 0 else -q['_g']
    if exact and 'phase0' in q:
        p = q['phase0']
        uy = p['speed'] * sp.sin(sp.rad(p['angle']))
        if 'u' in kn and abs(float(kn['u']) - float(uy)) < 0.01:
            kn['u'] = uy
    e = EQ[q['equation']].subs({V[k]: (x if isinstance(x, sp.Basic) else sp.nsimplify(x)) for k, x in kn.items()})
    return [r for r in sp.solve(e, V[q['find']]) if r.is_real and r != 0]


def fmt(key, dp):
    return str(key) if dp is None else ('%.' + str(dp) + 'f') % float(key)


def check_step(fails, w, key, dp, e, r):
    if dp is None:
        if not (sp.simplify(e - r) == 0 and sp.nsimplify(key) == sp.nsimplify(e)):
            fails.append('%s: keyed %s exactly, but its data gives %s (from the values shown: %s); a rounded answer '
                         'must state its precision (SR-1)' % (w, key, sp.N(e, 8), sp.N(r, 8)))
        return
    k = Decimal(str(key)).quantize(Decimal(1).scaleb(-dp))
    if rnd(e, dp) != rnd(r, dp):
        fails.append('%s: to %d d.p. the exact data gives %s but the values shown give %s: state a precision at '
                     'which they agree' % (w, dp, rnd(e, dp), rnd(r, dp)))
    elif rnd(e, dp) != k:
        fails.append('%s: keyed %s; its data gives %s to %d d.p. (%s)' % (w, key, rnd(e, dp), dp, sp.N(e, 8)))


def check_bank(fails, bank):
    for lvl in ('l4', 'al'):
        for i, q in enumerate(bank[lvl]):
            q['_g'] = check_gravity(fails, lvl, i, q)
            try:
                sols = first(q, True)
                sols_r = first(q, False)
            except Exception as ex:   # noqa: BLE001
                fails.append('%s: cannot be solved (%s)' % (where(lvl, i), ex))
                continue
            if not sols:
                fails.append('%s: the equation has no real solution for %s from this data' % (where(lvl, i), q['find']))
                continue
            steps = q['steps'] if lvl == 'al' else [{'answer': q['answer'], 'dp': q.get('dp'), 'prompt': q['find']}]
            if lvl == 'al' and 'tol' in steps[0] or lvl == 'l4' and 'tol' in q:
                fails.append('%s: marked by a tolerance, not at a stated precision (suvat-t5-006)' % where(lvl, i))
            k1 = steps[0]['answer']
            signed = (lvl, i, 0) in SIGNED
            pick = lambda ss: min(ss, key=lambda r: abs(float(r) - k1) if signed else abs(abs(float(r)) - abs(k1)))
            e1, r1 = pick(sols), pick(sols_r)
            if not signed:
                e1, r1 = abs(e1), abs(r1)
            if q['find'] in q['known']:
                fails.append('%s: the unknown %s is also given' % (where(lvl, i), q['find']))
            if re.search(r'decelerat\w*[^.]*?\bat\s*[\u2212-]\s*\d', q['scenario']):
                fails.append('%s: a deceleration given as a negative number (a double negative; suvat-s1-004): %r'
                             % (where(lvl, i), q['scenario']))
            for j, st in enumerate(steps):
                w = where(lvl, i, j if lvl == 'al' and len(steps) > 1 else None)
                if j == 0:
                    e, r = e1, r1
                elif i in SECOND:
                    e = SECOND[i](abs(e1), q, True)
                    r = SECOND[i](abs(sp.nsimplify(k1)), q, False)
                else:
                    fails.append('%s: a second step with no formula in SECOND' % w)
                    continue
                check_step(fails, w, st['answer'], st.get('dp'), e, r)
                # the working quotes the key as the step states it
                shown = fmt(st['answer'], st.get('dp'))
                if not re.search(r'(?<![\d.])' + re.escape(shown.lstrip('-')) + r'(?![\d])', q.get('working', '')):
                    fails.append('%s: the working does not give the key %s' % (w, shown))
            if 'phase0' in q:
                p = q['phase0']
                for name, val in (('u_x', p['speed'] * sp.cos(sp.rad(p['angle']))),
                                  ('u_y', p['speed'] * sp.sin(sp.rad(p['angle'])))):
                    key = p['ux'] if name == 'u_x' else p['uy']
                    if rnd(val, 2) != Decimal(str(key)).quantize(Decimal('0.01')):
                        fails.append('%s: phase 0 %s keyed %s; %s to 2 d.p.' % (where(lvl, i), name, key, rnd(val, 2)))
                if 'tol' in p:
                    fails.append('%s: phase 0 marked by a tolerance (suvat-t5-006)' % where(lvl, i))
    sc = bank['al'][22]['scenario']
    if 'lands' not in sc:
        fails.append('%s: the launch height needs the particle to land at 3 s; the scenario never says so' % where('al', 22))


# ------------------------------------------------------------------ Chromium
SWEEP_JS = r"""(lvl) => {
  const out = [];
  const realTimeout = window.setTimeout; window.setTimeout = () => 0;
  const pool = lvl === 'al' ? QUESTIONS_ALEVEL : QUESTIONS_LEVEL4;
  const btnOf = id => document.querySelector('#' + id + ' .calc-btn');
  try {
    startGame();
    pool.forEach((q, i) => {
      const steps = lvl === 'al' ? q.steps : [{answer: q.answer, dp: q.dp}];
      steps.forEach((st, j) => {
        const fmt = (x, dp) => dp === undefined ? String(x) : Number(x).toFixed(dp);
        const unit = st.dp === undefined ? 1 : Math.pow(10, -st.dp);
        const tries = [['key', fmt(st.answer, st.dp)], ['off', fmt(Number(st.answer) + unit, st.dp)], ['abc', 'abc']];
        if (st.dp !== undefined) tries.push(['unrounded', fmt(Number(st.answer) + unit / 10 * 3, st.dp + 1)]);
        tries.forEach(([kind, typed]) => {
          currentQ = q; questions = [q, q]; qNum = 1; currentStep = j; _svQOk = true;
          const before = score, counted = _svCorrectCount;
          if (lvl === 'al') { showPhase2AL(); currentStep = j; loadStep(); } else showPhase2L4(false);
          btnOf('phase2').disabled = false;
          const prompt = document.getElementById('calcQ').textContent;
          document.getElementById('calcInput').value = typed;
          submitCalc();
          const fb = document.getElementById('fb2');
          out.push([i, j, kind, typed, fb.className, fb.textContent, !!document.querySelector('#exp2 .maffs-next-wrap'),
                    score - before, prompt]);
          if (window.MaffsNext) MaffsNext.clear(document.getElementById('exp2'));
          btnOf('phase2').disabled = false;
        });
      });
      if (q.phase0) {
        [['key', q.phase0.ux.toFixed(2), q.phase0.uy.toFixed(2)], ['off', (q.phase0.ux + 0.01).toFixed(2), q.phase0.uy.toFixed(2)]]
          .forEach(([kind, x, y]) => {
            currentQ = q; questions = [q, q]; qNum = 1; showPhase0();
            btnOf('phase0').disabled = false;
            document.getElementById('p0ux').value = x; document.getElementById('p0uy').value = y;
            submitPhase0();
            const fb = document.getElementById('fb0');
            out.push([i, -1, kind, x + ',' + y, fb.className, fb.textContent, !!document.querySelector('#phase0 .maffs-next-wrap'), 0, '']);
            if (window.MaffsNext) MaffsNext.clear(document.getElementById('phase0'));
            btnOf('phase0').disabled = false;
          });
      }
    });
  } finally { window.setTimeout = realTimeout; }
  return out;
}"""

# Answer once (canon 7.6.0, MaffsLock; suvat-t5-004): a double click and an Enter on CHECK, and a direct second call,
# mark once; two choices clicked in phase 1 count once; the end screen submits once.
LOCK_JS = r"""async (lvl) => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const freshMs = () => (window.MaffsLock ? MaffsLock.FRESH_MS : 0) + 50;
  const res = {};
  let submits = 0;
  window.MaffsLeaderboard = { submitScore: () => { submits++; return Promise.resolve(); } };
  startGame();
  const pool = lvl === 'al' ? QUESTIONS_ALEVEL : QUESTIONS_LEVEL4;
  const q = lvl === 'al' ? pool.find(x => !x.phase0 && x.steps.length === 1) : pool[0];
  currentQ = q; questions = [q, q]; qNum = 1; currentStep = 0;
  if (lvl === 'al') showPhase2AL(); else showPhase2L4(false);
  await wait(freshMs());
  const st = lvl === 'al' ? q.steps[0] : { answer: q.answer, dp: q.dp };
  const box = document.getElementById('calcInput'), btn = document.querySelector('#phase2 .calc-btn');
  box.value = st.dp === undefined ? String(st.answer) : Number(st.answer).toFixed(st.dp);
  const before = score;
  btn.click(); btn.click();
  box.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
  submitCalc();
  res.gain = score - before;
  res.base = BASE_SCORE_CALC;
  if (lvl === 'al') showPhase1AL(); else showPhase1L4();
  await wait(freshMs());
  const btns = [...document.querySelectorAll('#eqChoices .eq-btn')];
  btns.find(b => b.dataset.val !== currentQ.equation).click();
  btns.find(b => b.dataset.val === currentQ.equation).click();
  res.eq = document.getElementById('fb1').className;
  if (window.MaffsLock) MaffsLock.clearTimers();
  endGame(); endGame();
  res.submits = submits;
  return res;
}"""

KATEX_DIR = None


def play(fails, html):
    if re.search(r'table 5 m high', html):   # s1-005 (Part 2 #17): no table is 5 m high
        fails.append('suvat-s1-005: the stone leaves "a table 5 m high"; no table is 5 m high ("a wall 5 m high")')
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    bank = {}
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for lvl, q in (('al', 'alevel'), ('l4', 'level4')):
                ctx = browser.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True)
                page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
                bc.offline(ctx, base)
                if KATEX_DIR:
                    ctx.route(lambda url: '/katex@0.16.9/dist/' in url, lambda route: route.fulfill(
                        path=os.path.join(KATEX_DIR, route.request.url.split('/dist/', 1)[1].split('?')[0])))
                ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                    status=200, content_type='text/html; charset=utf-8', body=html))
                ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
                page = ctx.new_page()
                errors = []
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.goto(base + '/games/%s/?level=%s&cb=verify' % (SLUG, q), wait_until='load', timeout=20000)
                page.wait_for_function('typeof QUESTIONS_ALEVEL !== "undefined"', timeout=15000)
                bank = page.evaluate('({al: QUESTIONS_ALEVEL, l4: QUESTIONS_LEVEL4})')
                if page.evaluate('typeof MaffsAnswer === "undefined" || typeof markTyped === "undefined"'):
                    fails.append('typed answers are not marked by MaffsAnswer at a stated precision (suvat-t5-006)')
                    ctx.close()
                    continue
                rows = page.evaluate(SWEEP_JS, lvl)
                lk = page.evaluate(LOCK_JS, lvl)
                if lk['gain'] != lk['base']:
                    fails.append('%s: a double click and Enter on CHECK scored %d, not %d (suvat-t5-004)' % (
                        lvl, lk['gain'], lk['base']))
                if 'wrong' not in lk['eq']:
                    fails.append('%s: a second equation clicked after a wrong one was marked (suvat-t5-004)' % lvl)
                if lk['submits'] != 1:
                    fails.append('%s: the end screen submitted %d scores (suvat-t5-004)' % (lvl, lk['submits']))
                for i, j, kind, typed, cls, text, nxt, gained, prompt in rows:
                    w = where(lvl, i, j if j >= 0 else None) + (' phase 0' if j < 0 else '')
                    item = bank[lvl][i]
                    st = (item['steps'][j] if lvl == 'al' else {'dp': item.get('dp')}) if j >= 0 else {'dp': 2}
                    if kind == 'key' and 'correct' not in cls:
                        fails.append('%s: the key %s is not marked right (%r)' % (w, typed, text))
                    if kind == 'off' and ('wrong' not in cls or not nxt):
                        fails.append('%s: %s is not marked wrong with Next (%r)' % (w, typed, text))
                    if kind in ('unrounded', 'abc') and ('correct' in cls or 'wrong' in cls or gained):
                        fails.append('%s: %s (%s) was marked; it should get the message and no mark' % (w, typed, kind))
                    if j >= 0 and kind == 'key' and st.get('dp') is not None:
                        want = 'nearest whole number' if st['dp'] == 0 else '%d d.p.' % st['dp']
                        if want not in prompt:
                            fails.append('%s: the prompt does not state the precision (%r)' % (w, prompt))
                if errors:
                    fails.append('page errors: %s' % '; '.join(errors[:3]))
                ctx.close()
            browser.close()
    finally:
        proc.terminate()
        proc.wait()
    return bank


# The described situations, judged here independently of the page: is the acceleration constant?
STORY_WORDS = {True: ('dropped', 'constant deceleration', 'thrown straight up', 'smooth plane', 'uniformly', 'golf ball'),
               False: ('skydiver', 'spring', 'gets smaller', 'loses mass', 'pendulum', 'steeper')}
APPLY_COUNT = 24


def check_apply(fails, items):
    """Yes/no checked against a(t) or the list above; every velocity integrated again from the a(t) shown."""
    t = sp.symbols('t')
    if len(items) != APPLY_COUNT:
        fails.append('apply: %d items, expected %d' % (len(items), APPLY_COUNT))
    for i, q in enumerate(items):
        w = 'apply[%d]' % i
        m = re.search(r'\\\(a = (.*?)\\\)', q['scenario'])
        if m:
            text = re.sub(r'\^\{(\d+)\}', r'**\1', m.group(1))
            a = sp.sympify(re.sub(r'(\d)t', r'\1*t', text), locals={'t': t})
            constant = t not in a.free_symbols
        else:
            hits = [k for k, words in STORY_WORDS.items() if any(x in q['scenario'] for x in words)]
            if len(hits) != 1:
                fails.append('%s: the situation is not on the verifier\'s list: %s' % (w, q['scenario']))
                continue
            constant = hits[0]
        if q['applies'] is not constant:
            fails.append('%s: keyed applies=%s, the acceleration is %s' % (w, q['applies'], 'constant' if constant else 'not'))
        if not q['why']:
            fails.append('%s: no explanation' % w)
        f = q.get('follow')
        if not f:
            if m and not constant:
                fails.append('%s: a varying a(t) with no velocity step' % w)
            continue
        u = int(re.search(r'velocity is (-?\d+) m', q['scenario']).group(1))
        at = int(re.search(r't = (\d+)', f['prompt']).group(1))
        v = u + sp.integrate(a, (t, 0, at))
        opts = [f['correct']] + f['wrong']
        vals = [sp.Rational(o.split(' m s')[0]) for o in opts]
        if len(set(vals)) != 4:
            fails.append('%s: %d distinct values, not 4' % (w, len(set(vals))))
        if vals[0] != v:
            fails.append('%s: keyed %s, the velocity is %s' % (w, f['correct'], v))
        for o, x in zip(opts[1:], vals[1:]):
            if x == v:
                fails.append('%s: the wrong option %s is also right' % (w, o))
        if sorted(f['slips']) != sorted(f['wrong']):
            fails.append('%s: every wrong option names its slip' % w)
        if not re.search(r'v = %s\\\)' % v, f['exp']):
            fails.append('%s: the explanation does not end at %s' % (w, v))


APPLY_JS = r"""() => {
  window.setTimeout = () => 0; window.setInterval = () => 0;
  const out = [], list = () => [...document.querySelectorAll('#paChoices .eq-btn')];
  document.getElementById('mainGame').classList.add('visible');
  APPLY.forEach((q, i) => {
    const step = (show, key, name) => {
      const n = list.length;
      currentQ = q; round = 'apply'; show();
      const opts = list().map(b => b.dataset.val);
      for (const pick of opts) {
        show();
        const b = list().find(x => x.dataset.val === pick);
        b.click();
        const right = b.classList.contains('correct') && !b.classList.contains('wrong');
        if (right !== (pick === key)) out.push('apply[' + i + '] ' + name + ': ' + pick + ' marked ' + (right ? 'right' : 'wrong'));
        if (window.MaffsNext) MaffsNext.clear(document.getElementById('expA'));
      }
      if (!opts.includes(key)) out.push('apply[' + i + '] ' + name + ': the key is not offered');
    };
    step(showApply, q.applies ? 'Yes: constant acceleration' : 'No: it varies', 'yes/no');
    if (q.follow) step(showFollow, q.follow.correct, 'velocity');
  });
  return out;
}"""


def play_apply(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            bc.offline(ctx, base)
            ctx.route(lambda url: bool(re.search(r'/games/suvat/(\?[^/]*)?$', url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/suvat/?level=alevel&cb=verify', wait_until='load', timeout=20000)
            page.wait_for_function('typeof APPLY !== "undefined" && typeof MaffsText !== "undefined"', timeout=15000)
            items = page.evaluate('APPLY')
            fails.extend(page.evaluate(APPLY_JS))
            if errors:
                fails.append('apply: page errors: %s' % '; '.join(errors[:3]))
            browser.close()
    finally:
        proc.terminate()
        proc.wait()
    check_apply(fails, items)


APPLY_PLANTS = [
    ('a varying a(t) keyed as SUVAT', '"applies": false, "why": "The acceleration changes, so SUVAT does not apply: use calculus. The acceleration depends on t.", "follow": {"prompt": "Find its velocity when \\\\(t = 2\\\\).", "correct": "17 m s',
     '"applies": true, "why": "The acceleration changes, so SUVAT does not apply: use calculus. The acceleration depends on t.", "follow": {"prompt": "Find its velocity when \\\\(t = 2\\\\).", "correct": "17 m s'),
    ('a velocity that forgot u', '"correct": "17 m s', '"correct": "16 m s'),
]


PLANTS = [
    ('suvat-s1-005', 's1-005: a table 5 m high', 'from a wall 5 m high.', 'from a table 5 m high.'),
    ('ALEVEL[34] step 1', 't5-002: v_y keyed +0.32', 'answer:-0.32,dp:2', 'answer:0.32,dp:2'),
    ('ALEVEL[48] step 2', 't5-007: the range keyed 103.5 to 1 d.p.', 'answer:103,dp:0', 'answer:103.5,dp:1'),
    ('LEVEL4[6]', 's1-004: decelerates at \u221220 m/s\u00b2', 'decelerates from 500 m/s at 20 m/s\u00b2',
     'decelerates from 500 m/s at \u221220 m/s\u00b2'),
    # SR-37 (GRAVITY-RULE): a key worked with the other level's g (1/2 x 9.8 x 9 = 44.1); an A-Level item stating
    # 9.81; g = 10 put back
    ('LEVEL4[5]', 'SR-37: a Level 4 key worked with 9.8', 'answer:44.15,dp:2', 'answer:44.10,dp:2'),
    ('ALEVEL[15]', 'SR-37: an A-Level item states 9.81', '(u_y = 0, a = \u22129.8, s = \u221245)',
     '(u_y = 0, a = \u22129.81, s = \u221245)'),
    ('LEVEL4[5]', 'SR-37: g = 10 put back', 'Take g = 9.81 m/s\u00b2. Find the distance fallen',
     'Take g = 10 m/s\u00b2. Find the distance fallen'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    ap.add_argument('--katex-dir', help='serve KaTeX from this local dist/ folder')
    args = ap.parse_args()
    global KATEX_DIR
    KATEX_DIR = args.katex_dir
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    bank = play(fails, html)
    if bank:
        check_bank(fails, bank)
    play_apply(fails, html)
    print('%s: every key from the data both ways, at its stated precision; marking through MaffsAnswer in Chromium'
          % SLUG)
    ok = True
    if not args.no_selftest and not args.against:
        for prefix, what, old, new in PLANTS:
            try:   # canon 7.9: a plant that is missing, repeated or unchanged fails as STALE PLANT
                src = pc.apply_plant(html, old, new, name=what)
            except pc.StalePlant as e:
                print('  %s' % e)
                ok = False
                continue
            rep = []
            planted = play(rep, src)
            if planted:
                check_bank(rep, planted)
            hit = [f for f in rep if f.startswith(prefix)]
            ok = ok and pc.is_caught(hit)
            print('  self-test %-44s %s' % (what, ('caught: ' + hit[0][:100]) if hit else '*** MISSED ***'))
        for what, old, new in APPLY_PLANTS:
            try:
                src = pc.apply_plant(html, old, new, name=what)
            except pc.StalePlant as e:
                print('  %s' % e)
                ok = False
                continue
            rep = []
            play_apply(rep, src)
            hit = [f for f in rep if f.startswith('apply[')]
            ok = ok and pc.is_caught(hit)
            print('  self-test %-44s %s' % (what, ('caught: ' + hit[0][:100]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
