#!/usr/bin/env python3
# ci-line: It's All Greek to Me (answers and options recomputed with SymPy; every stage played; slips, 3 s.f. messages, one board submission; planted faults caught) |
# ci-deps: greek-letters/index.html games/its-all-greek-to-me/ tools/its-all-greek-to-me/ schools/assets/answer.js schools/assets/firebase-leaderboard.js schools/assets/keypad.js schools/assets/next-control.js
r"""Independent verification of games/its-all-greek-to-me/ (docs/queue/greek-spec.md, PR 1).

Nothing is trusted from tools/its-all-greek-to-me/bank.py: the formulas below are written here from the spec, each answer is
solved with SymPy and compared at 3 significant figures, the units are converted with this file's own table, and every
option is read from the TeX the student sees (not from the expression the generator stored beside it).
"""
import json
import math
import os
import re
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402

SLUG = 'its-all-greek-to-me'
PAGE = os.path.join(bc.ROOT, 'games', SLUG, 'index.html')
URL = '/games/%s/index.html' % SLUG
EVENTS = 'window.__ev = []; window.mfg = function (n, p) { window.__ev.push([n, p]); };'
FAKE_SDK = """window.firebase = { initializeApp: function () { return {}; }, app: function () { return {}; },
  database: function () { return { ref: function () { return { push: function () { return Promise.resolve(); },
    once: function () { return Promise.resolve({ val: function () { return null; } }); } }; } }; } };"""

NAMES = ('s r th A v f lam rho m V P g h R L sig F E eps C d tau w a w0 al t dL L0 dT N N0 Vv V0 Phi B IC IB b G gam mu R0 eta Out In')
S = dict((n, sp.Symbol(n, positive=True)) for n in NAMES.split())
globals().update(S)
g_val = 9.81
# The spec's formulas, as (left side, right side).
EQ = {'arc': (s, r * th), 'sector': (A, r ** 2 * th / 2), 'wave': (v, f * lam), 'density': (rho, m / V), 'pressure': (P, rho * g * h),
      'resist': (R, rho * L / A), 'stress': (sig, F / A), 'young': (E, sig / eps), 'capac': (C, eps * A / d), 'torque': (tau, F * r),
      'timec': (tau, R * C), 'angf': (w, 2 * sp.pi * f), 'tang': (v, r * w), 'centa': (a, r * w ** 2), 'angacc': (w, w0 + al * t),
      'expand': (dL, al * L0 * dT), 'decay': (N, N0 * sp.exp(-lam * t)), 'disch': (Vv, V0 * sp.exp(-t / tau)), 'flux': (Phi, B * A),
      'trans': (IC, b * IB), 'shear': (tau, G * gam), 'frict': (F, mu * R0), 'effic': (eta, Out / In)}
# Units: what one of them is in base units. A unit not listed is already base (or a pure number).
FACTOR = {'mm': 1e-3, 'mm²': 1e-6, 'cm': 1e-2, 'cm²': 1e-4, 'kN': 1e3, 'MPa': 1e6, 'GPa': 1e9, 'kΩ': 1e3, 'μF': 1e-6, 'pF/m': 1e-12,
          'pF': 1e-12, '× 10⁻⁸ Ω m': 1e-8, 'mT': 1e-3, 'mWb': 1e-3, 'μA': 1e-6, 'mA': 1e-3, '× 10⁻³ rad': 1e-3, '× 10⁻⁶ /°C': 1e-6}
# Real materials: (formula, value name, lowest, highest) in the unit shown.
REAL = [('resist', 'rho', 1.6, 3.0), ('expand', 'al', 11, 24), ('shear', 'G', 26, 80), ('young', 'E', 60, 210)]
UNITS = {'rho': ['kg/m³', '× 10⁻⁸ Ω m'], 'h': ['m'], 'L': ['m'], 'mu': [''], 'eta': ['']}

LETTERS = 'α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ σ τ υ φ χ ψ ω'.split()
QUIET = ['ι', 'κ', 'ξ', 'ο', 'υ']
TEX = [(r'\tfrac{1}{2}', '(1/2)'), (r'\dfrac', 'FRAC'), (r'\sqrt', 'SQRT'), (r'\left(', '('), (r'\right)', ')'), (r'\times', '*'), (r'\ln', 'LOG'), (r'\,', ' '),
       (r'\text{output}', ' Out '), (r'\text{input}', ' In '), (r'\Delta L', ' dL '), (r'\Delta T', ' dT '), (r'\omega_0', ' w0 '),
       ('L_0', ' L0 '), ('N_0', ' N0 '), ('V_0', ' V0 '), ('I_C', ' IC '), ('I_B', ' IB '), (r'\theta', ' th '), (r'\lambda', ' lam '),
       (r'\rho', ' rho '), (r'\sigma', ' sig '), (r'\varepsilon', ' eps '), (r'\tau', ' tau '), (r'\omega', ' w '), (r'\alpha', ' al '),
       (r'\Phi', ' Phi '), (r'\beta', ' b '), (r'\gamma', ' gam '), (r'\mu', ' mu '), (r'\eta', ' eta '), (r'\pi', ' PI ')]


def parse_tex(t, key):
    """The option's TeX, as a SymPy expression."""
    for a_, b_ in TEX:
        t = t.replace(a_, b_)

    def group(i):
        depth = 0
        for j in range(i, len(t)):
            depth += {'{': 1, '}': -1}.get(t[j], 0)
            if depth == 0:
                return t[i + 1:j], j + 1
        raise ValueError('unbalanced: ' + t)

    while 'FRAC' in t:
        i = t.index('FRAC')
        top, j = group(i + 4)
        bot, k = group(j)
        t = t[:i] + '((%s)/(%s))' % (top, bot) + t[k:]
    t = re.sub(r'(?<![A-Za-z\\])e\^\{', 'EXPX{', t)
    while 'EXPX' in t:
        i = t.index('EXPX')
        inner, j = group(i + 4)
        t = t[:i] + ' EXP(%s)' % inner + t[j:]
    while 'SQRT' in t:
        i = t.index('SQRT')
        inner, j = group(i + 4)
        t = t[:i] + ' SQ(%s)' % inner + t[j:]
    t = t.replace('^', '**')
    toks = re.findall(r'LOG|SQ|PI|EXP|[A-Za-z][A-Za-z0-9]*|\d+(?:\.\d+)?|\*\*|[-+*/()]', t)
    out, prev = [], None
    for tk in toks:
        starts = tk == '(' or tk[0].isalnum()
        ends = prev is not None and (prev == ')' or (prev[0].isalnum() and prev not in ('LOG', 'SQ', 'EXP')))
        if starts and ends:
            out.append('*')
        if tk.isalpha() or (tk[0].isalpha()):
            if tk not in ('LOG', 'SQ', 'PI', 'EXP') and tk not in S:
                # letters written side by side: gh, RA, Cd
                for n_, ch in enumerate(tk):
                    if ch not in S:
                        raise ValueError('unknown symbol %r in %r' % (ch, t))
                    out.append(('*' if n_ else '') + ('R0' if ch == 'R' and key == 'frict' else 'Vv' if ch == 'V' and key == 'disch' else ch))
                prev = tk
                continue
            if tk == 'R' and key == 'frict':
                tk = 'R0'
            if tk == 'V' and key == 'disch':
                tk = 'Vv'
        out.append(tk)
        prev = tk
    env = dict(S, LOG=sp.log, SQ=sp.sqrt, PI=sp.pi, EXP=sp.exp)
    return eval(''.join(out), {'__builtins__': {}}, env)


def same(x, y):
    """Equal as formulas: tried at three points (every symbol a different number)."""
    syms = sorted((x.free_symbols | y.free_symbols), key=str)
    for seed in (1, 2, 3):
        vals = dict((q, sp.Float(0.7 + ((i * 37 + seed * 11) % 23) / 7.0)) for i, q in enumerate(syms))
        if N0 in vals:
            vals[N0] = sp.Float(900 + seed)
        if V0 in vals:
            vals[V0] = sp.Float(800 + seed)
        a_, b_ = sp.N(x.subs(vals)), sp.N(y.subs(vals))
        if not (a_.is_real and b_.is_real) or abs(a_ - b_) > 1e-9 * max(1, abs(a_)):
            return False
    return True


def sig3(x):
    e = math.floor(math.log10(abs(x)))
    f = 10.0 ** (e - 2)
    return float('%.10g' % (math.floor(abs(x) / f + 0.5) * f * (1 if x > 0 else -1)))


def bank_of(html):
    block = re.search(r'var BANK = \[\n(.*?)\n  \];', html, re.S).group(1)
    items = [json.loads(ln.strip().rstrip(',')) for ln in block.split('\n')]
    # the A-Level forms, held apart in the page
    al = re.search(r'var BANK_ALEVEL = \{\n(.*?)\n  \};', html, re.S)
    forms = json.loads('{%s}' % al.group(1)) if al else {}
    for q in items:
        if q['id'] in forms:
            q['al'] = forms[q['id']]
    return items


def solved(key, target, cache={}):
    if (key, target) not in cache:
        lhs, rhs = EQ[key]
        sols = sp.solve(sp.Eq(lhs, rhs), S[target])
        if len(sols) != 1:
            raise ValueError('%s for %s: %d solutions' % (key, target, len(sols)))
        cache[key, target] = sols[0]
    return cache[key, target]


STATED = sorted(list(FACTOR) + ['per second', 'rad/s²', 'rad/s', 'kg/m³', 'm/s²', 'm/s', 'N m', 'm³', 'kg', 'Hz', 'rad', 'Pa', 'Ω', '°C', 'J', 'N', 'V', 's', 'm'],
                key=len, reverse=True)


def stated(q, name, value):
    """The unit the prompt gives this value in ('' for a pure number), or None if the value is not stated."""
    num = ('%.6f' % value).rstrip('0').rstrip('.')
    m_ = re.search(r'(?:^|[ (])%s(?!\d|\.\d)(?: (%s)(?![\w²³/]))?' % (re.escape(num), '|'.join(map(re.escape, STATED))), q['prompt'])
    return None if not m_ else (m_.group(1) or '')


def slip_value(line, q, expr, env, ans):
    """What a student making the named mistake would get, worked here; None if the line is not one of the named slips."""
    if line.startswith('Change the units first'):
        return float(sp.N(expr.subs(dict((S[n_], x_) for n_, x_ in q['values'].items()), simultaneous=True).subs(g, env[g])))
    if line.startswith('Square it'):
        # in the units as written (cm and cm² go together)
        if q['f'] == 'centa':
            return q['values']['r'] * q['values']['w']
        return q['values']['r'] * q['values']['th'] / 2
    if line.startswith('\u03b8 is already in radians'):
        return float(sp.N(expr.subs(dict(list(env.items()) + [(th, env[th] * sp.pi / 180)])))) / FACTOR.get(q['unit'], 1.0)
    if line == 'The fraction is upside down.':
        return 1 / ans
    if line == 'The square root is missing.':
        return ans ** 2
    if line.startswith('Divide by 2'):
        return float(q['values']['w']) * 2 * math.pi
    if line.startswith('The sign is wrong'):
        return -q['answer']
    if line.startswith('That is the angle in degrees'):
        return ans * 180 / math.pi
    if line.startswith('The whole fraction goes under the root'):
        if q['f'] == 'centa':
            return math.sqrt(q['values']['a']) / q['values']['r']
        return math.sqrt(2 * q['values']['A']) / q['values']['th']
    return None


def check_bank(html, out):
    B_ = bank_of(html)
    by = dict((st, [q for q in B_ if q['stage'] == st]) for st in (1, 2, 3))
    for st, least in ((1, 48), (2, 40), (3, 48)):
        if len(by[st]) < least:
            out.append('stage %d: %d items, under %d' % (st, len(by[st]), least))
    if len(set(q['id'] for q in B_)) != len(B_):
        out.append('an id is used twice')
    m_ = re.search(r'var FIND_TEX = (\{.*?\});\n', html)
    symbols = json.loads(m_.group(1)) if m_ else {}
    for q in B_:
        if not symbols.get(q.get('find')):
            out.append('%s: find %r has no symbol in the page\'s table, so the question would read "undefined ="' % (q['id'], q.get('find')))
    if len(set(q['prompt'] for q in B_)) != len(B_):
        out.append('a question is asked twice')
    # SR-37: a pressure question has an A-Level form at g = 9.8; every form is recomputed with its own g
    extra = []
    for q in B_:
        if q['f'] == 'pressure' and q['stage'] != 2:
            if 'al' not in q or 'g = 9.81 m' not in q['prompt'] or 'g = 9.8 m' not in q['al'].get('prompt', ''):
                out.append('%s: no A-Level form at g = 9.8 beside its 9.81 form' % q['id'])
            else:
                extra.append(dict(dict(q, **q['al']), id=q['id'] + '@alevel', _g=9.8))
    for q in B_ + extra:
        iid, key = q['id'], q['f']
        lhs, rhs = EQ[key]
        shown_rhs = q['tex'].split('=', 1)[1]
        if 'e^' in shown_rhs:   # the two exponentials, matched as written
            if shown_rhs.strip() != {'decay': r'N_0 e^{-\lambda t}', 'disch': r'V_0 e^{-t/\tau}'}.get(key):
                out.append('%s: the formula shown, %s, is not the spec\'s' % (iid, q['tex']))
        elif not same(parse_tex(shown_rhs, key), rhs.subs(g, g)):
            out.append('%s: the formula shown, %s, is not the spec\'s' % (iid, q['tex']))
        if key in ('torque', 'timec', 'shear') and {'torque': 'torque', 'timec': 'time constant', 'shear': 'shear stress'}[key] not in q['prompt']:
            out.append('%s: does not say which tau it means' % iid)
        if q['stage'] == 2:
            want = solved(key, q['find'])
            opts = q['options']
            if len(opts) != 4 or [o['val'] for o in opts] != ['right', 'w1', 'w2', 'w3']:
                out.append('%s: not one right and three wrong' % iid)
                continue
            exprs = [parse_tex(o['tex'], key) for o in opts]
            if not same(exprs[0], want):
                out.append('%s: the right option %s is not %s solved for %s (%s)' % (iid, opts[0]['tex'], key, q['find'], want))
            for o, e_ in zip(opts[1:], exprs[1:]):
                if same(e_, want):
                    out.append('%s: the wrong option %s equals the answer' % (iid, o['tex']))
                if not o['line'].endswith('.'):
                    out.append('%s: %s has no line' % (iid, o['val']))
            for i in range(1, 4):
                if any(same(exprs[i], exprs[j]) for j in range(1, i)):
                    out.append('%s: two wrong options are the same formula' % iid)
            continue
        # typed: every value stated with its unit, then the answer from those
        si, shown = {}, {}
        for name, value in q['values'].items():
            unit = stated(q, name, value)
            if unit is None:
                out.append('%s: %s = %s is not in the question' % (iid, name, value))
                unit = ''
            si[name] = value * FACTOR.get(unit, 1.0)
            shown[name] = unit
        find = q['find']
        if q['stage'] == 1:
            expr = rhs
        else:
            expr = solved(key, find)
        env = dict((S[n_], val) for n_, val in si.items())
        env[g] = q.get('_g', g_val)
        missing = expr.free_symbols - set(env)
        if missing:
            out.append('%s: no value for %s' % (iid, sorted(map(str, missing))))
            continue
        raw = float(sp.N(expr.subs(env)))
        ans = raw / FACTOR.get(q['unit'], 1.0)
        # the working's substituted line (both stages): the right letter, and the numbers in it give the same value
        sub = q.get('sub')
        if not sub:
            out.append('%s: no substituted line in the working' % iid)
        else:
            lhs_tex, _eq, rhs_tex = sub.partition(' = ')
            if lhs_tex.strip() != (q.get('subject') or q['tex']).split('=')[0].strip():
                out.append('%s: the substituted line starts %r, not the quantity found' % (iid, lhs_tex))
            try:
                got_sub = float(sp.N(parse_tex(rhs_tex, key)))
            except Exception as e_:
                got_sub, _eq = None, str(e_)
            # the value in base units, or in the answer's own unit where the numbers go in as written (the sector, in cm)
            if got_sub is None or min(abs(got_sub - raw) / abs(raw), abs(got_sub - ans) / abs(ans)) > 1e-5:
                out.append('%s: the substituted line %r gives %s, recomputed %s' % (iid, sub, got_sub, raw))
        if sig3(ans) != q['answer']:
            out.append('%s: answer %s, recomputed %s (%s)' % (iid, q['answer'], sig3(ans), ans))
        e = math.floor(math.log10(abs(ans)))
        frac = abs(ans) / 10.0 ** (e - 2) % 1
        if abs(frac - 0.5) < 0.02:
            out.append('%s: %s sits on a rounding boundary' % (iid, ans))
        if q['unit'] and q['unit'] not in q['prompt']:
            out.append('%s: the question does not ask for %s' % (iid, q['unit']))
        for slip in q['slips']:
            if slip['v'] == q['answer']:
                out.append('%s: a slip equals the answer' % iid)
            want = slip_value(slip['line'], q, expr, env, ans)
            if want is None or sig3(want) != slip['v']:
                out.append('%s: the slip %r gives %s, recomputed %s' % (iid, slip['line'], slip['v'], want))
        values = dict(q['values'])
        for rkey, name, lo, hi in REAL:
            if key != rkey:
                continue
            val = values.get(name, q['answer'] if find == name else None)
            if val is not None and not lo * 0.98 <= val <= hi * 1.02:
                out.append('%s: %s = %s is not a real material (%s to %s)' % (iid, name, val, lo, hi))
    return len(B_)


# The spec's glossary, typed again here: letter -> the TeX of each formula, in order. "|B" marks Beyond.
GLOSSARY = {
    'alpha': [r'\omega = \omega_0 + \alpha t', r'\Delta L = \alpha L_0 \Delta T'],
    'beta': [r'I_C = \beta I_B', r'\beta = P(\text{Type II error})|B'],
    'gamma': [r'\tau = G\gamma', r'\gamma = \dfrac{1}{\sqrt{1 - v^2/c^2}}|B'],
    'delta': [r'\Delta = b^2 - 4ac', r'\delta y \approx \dfrac{dy}{dx}\,\delta x'],
    'epsilon': [r'\varepsilon = \dfrac{\Delta L}{L}', r'E = \dfrac{\sigma}{\varepsilon}', r'C = \dfrac{\varepsilon A}{d}'],
    'zeta': [r"x'' + 2\zeta\omega_n x' + \omega_n^2 x = 0", r'\zeta(2) = \dfrac{\pi^2}{6}|B'],
    'eta': [r'\eta = \dfrac{\text{useful output}}{\text{input}} \times 100\%'],
    'theta': [r's = r\theta', r'A = \tfrac{1}{2}r^2\theta', r'\sin^2(\theta) + \cos^2(\theta) = 1'],
    'iota': [], 'kappa': [], 'xi': [], 'omicron': [], 'upsilon': [],
    'lambda': [r'v = f\lambda', r'N = N_0 e^{-\lambda t}', r'P(X = r) = \dfrac{e^{-\lambda}\lambda^r}{r!}', r'Av = \lambda v'],
    'mu': [r'F \le \mu R', r'X \sim N(\mu, \sigma^2)'],
    'nu': [r'E = h\nu|B'],
    'pi': [r'C = 2\pi r', r'A = \pi r^2', r'e^{i\pi} + 1 = 0|B'],
    'rho': [r'\rho = \dfrac{m}{V}', r'P = \rho g h', r'R = \dfrac{\rho L}{A}'],
    'sigma': [r'\sigma = \dfrac{F}{A}', r'\sigma', r'\sum_{r=1}^{n} r = \dfrac{n(n+1)}{2}', r'P = \sigma A T^4|B'],
    'tau': [r'\tau = Fr', r'\tau = RC', r'V = V_0 e^{-t/\tau}'],
    'phi': [r'\Phi = BA', r'\Phi(z)', r'\varphi = \dfrac{1 + \sqrt{5}}{2}|B'],
    'chi': [r'\chi^2 = \sum \dfrac{(O - E)^2}{E}'],
    'psi': [r'i\hbar\,\dfrac{\partial\psi}{\partial t} = \hat{H}\psi|B'],
    'omega': [r'\omega = 2\pi f', r'v = r\omega', r'a = r\omega^2', r'\Omega'],
    'differential-equations': [r'\dfrac{dN}{dt} = -\lambda N', r'\dfrac{dV}{dt} = -\dfrac{V}{RC}', r'\dfrac{d^2x}{dt^2} = -\omega^2 x',
        r"x'' + 2\zeta\omega_n x' + \omega_n^2 x = 0", r'\dfrac{\partial u}{\partial t} = \alpha \dfrac{\partial^2 u}{\partial x^2}|B',
        r'\nabla^2 \varphi = 0|B', r'\rho\left(\dfrac{\partial \mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}\right) = -\nabla p + \mu\nabla^2\mathbf{u},\quad \nabla\cdot\mathbf{u} = 0|B',
        r'i\hbar\,\dfrac{\partial\psi}{\partial t} = \hat{H}\psi|B'],
}
# The plain text search engines read starts with the same Greek letter or symbol as the formula sets.
GLYPHS = {r'\alpha': 'α', r'\beta': 'β', r'\gamma': 'γ', r'\Delta': 'Δ', r'\delta': 'δ', r'\varepsilon': 'ε', r'\zeta': 'ζ', r'\eta': 'η',
          r'\theta': 'θ', r'\lambda': 'λ', r'\mu': 'μ', r'\nu': 'ν', r'\pi': 'π', r'\rho': 'ρ', r'\sigma': 'σ', r'\tau': 'τ', r'\Phi': 'Φ',
          r'\varphi': 'φ', r'\chi': 'χ', r'\psi': 'ψ', r'\omega': 'ω', r'\Omega': 'Ω', r'\nabla': '∇', r'\partial': '∂'}
GPAGE = os.path.join(bc.ROOT, 'greek-letters', 'index.html')


def check_glossary(page, game, out):
    import html as H
    secs = dict(re.findall(r'<section id="([a-z-]+)">(.*?)</section>', page, re.S))
    if sorted(secs) != sorted(GLOSSARY):
        out.append('glossary: the sections are %s' % sorted(set(secs) ^ set(GLOSSARY)))
        return 0
    total = 0
    for name, want in GLOSSARY.items():
        got = re.findall(r'<li><span class="f" data-tex="([^"]*)">([^<]*)</span>.*?<span class="tag (\w+)">', secs[name], re.S)
        texs = [H.unescape(t) + ('|B' if tag == 'beyond' else '') for t, _, tag in got]
        if texs != want:
            out.append('glossary #%s: formulas differ: %s' % (name, sorted(set(texs) ^ set(want)) or 'order'))
        for t, plain, _ in got:
            t, plain = H.unescape(t), H.unescape(plain)
            for macro, glyph in GLYPHS.items():
                if re.search(re.escape(macro) + r'(?![A-Za-z])', t) and glyph not in plain:
                    out.append('glossary #%s: the plain text %r has no %s' % (name, plain, glyph))
        total += len(got)
    # the game's panels show only formulas the page has, each under the same letter
    for name, body in re.findall(r'^    (\w+): \[(\[.*\])\],?$', game, re.M):
        page_set = [w_.replace('|B', '') for w_ in GLOSSARY[name]]
        for t in re.findall(r"\['((?:[^'\\]|\\.)*)'|\[\"((?:[^\"\\]|\\.)*)\"", body):
            tex_ = (t[0] or t[1]).replace('\\\\', '\\')
            if tex_ not in page_set:
                out.append('game panel %s: %s is not on the glossary page' % (name, tex_))
    if 'href="/games/its-all-greek-to-me/"' not in page or 'href="/greek-letters/#\' + name' not in game:
        out.append('the game and the page do not link each other')
    return total


def check_play(out, src, quick):
    from playwright.sync_api import sync_playwright
    B_ = bank_of(src)
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            ctx = br.new_context(viewport={'width': 360, 'height': 640})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
            bc.offline(ctx, base)
            ctx.route('**/firebasejs/**', lambda r_: r_.fulfill(content_type='application/javascript',
                      body=FAKE_SDK if 'firebase-app' in r_.request.url else ''))
            ctx.route(base + URL, lambda r_: r_.fulfill(body=src, content_type='text/html'))
            pg = ctx.new_page()
            errors = []
            pg.on('pageerror', lambda e_: errors.append(str(e_)))
            pg.add_init_script('addEventListener("DOMContentLoaded", function () { %s })' % EVENTS)
            pg.goto(base + URL)
            pg.wait_for_function('!!window.GREEK')
            tiles = pg.evaluate('''() => [...document.querySelectorAll("#alpha .gl")].map(x => [x.querySelector(".nm").textContent, x.tagName, x.querySelector(".say").textContent])''')
            if len(tiles) != 24:
                out.append('the alphabet shows %d letters' % len(tiles))
            names = 'alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega'.split()
            if [t_[0] for t_ in tiles] != names:
                out.append('the alphabet is out of order')
            quiet = set('iota kappa xi omicron upsilon'.split())
            if [t_[0] for t_ in tiles if t_[1] != 'BUTTON'] != [n_ for n_ in names if n_ in quiet]:
                out.append('the letters with no panel are %s' % [t_[0] for t_ in tiles if t_[1] != 'BUTTON'])
            pg.locator('button[data-letter="rho"]').click()
            if pg.locator('#gpanel li').count() != 3:
                out.append('rho\'s panel does not list its three formulas')
            if pg.evaluate('document.documentElement.scrollWidth') > 360:
                out.append('the start screen scrolls sideways at 360')

            read = '''() => ({state: GREEK.ui.state(), marks: GREEK.ui.marks(), msg: (document.querySelector(".entry-msg") || {}).textContent || "",
              why: (document.querySelector("#feedback [data-help=reason]") || {}).textContent || "",
              work: document.querySelectorAll("#feedback .fb-work .w").length, mark: (document.querySelector("#feedback .fb-head") || {dataset:{}}).dataset.mark || ""})'''
            typed = [q for q in B_ if q['stage'] != 2]
            opts = [q for q in B_ if q['stage'] == 2]
            if quick:
                typed, opts = typed[:6], opts[:4]
            n = 0
            for q in typed:
                tries = [(None, q['answer'])] + [(sl, sl['v']) for sl in q['slips']]
                for sl, val in tries:
                    pg.evaluate('(i) => GREEK.ui.load(i)', q['id'])
                    pg.locator('#work input').fill(repr(val) if val != int(val) else str(int(val)))
                    pg.locator('#checkBtn').click()
                    got = pg.evaluate(read)
                    if sl is None and got['work'] != 2 + len(q['convert']) + (1 if q['sub'] else 0):
                        out.append('%s: the working shows %d lines, not the formula, %d conversions, the substituted line and the answer' % (q['id'], got['work'], len(q['convert'])))
                    if sl is None and (got['mark'] != 'right' or got['work'] < 2):
                        out.append('%s: the answer %s is marked %s %s' % (q['id'], val, got['mark'] or got['state'], got['msg']))
                    if sl is not None and (got['mark'] != 'wrong' or got['why'].strip() != sl['line']):
                        out.append('%s: the slip %s shows %r' % (q['id'], val, got['why'] or got['msg']))
                    n += 1
                if q['answer'] >= 1000 or (q['id'].endswith('1') and q['answer'] != int(q['answer'])):
                    near = q['answer'] * 1.0003
                    pg.evaluate('(i) => GREEK.ui.load(i)', q['id'])
                    pg.locator('#work input').fill('%.6g' % near)
                    pg.locator('#checkBtn').click()
                    got = pg.evaluate(read)
                    if got['state'] != 'asking' or '3 significant figures' not in got['msg']:
                        out.append('%s: %.6g (right value, too precise) is not left unmarked with the message' % (q['id'], near))
                pg.evaluate('(i) => GREEK.ui.load(i)', q['id'])
                pg.locator('#work input').fill('987654321')
                pg.locator('#checkBtn').click()
                got = pg.evaluate(read)
                if got['mark'] != 'wrong' or ('%s' % ('The answer is' )) not in got['why']:
                    out.append('%s: a wrong entry shows %r' % (q['id'], got['why']))
            for q in opts:
                for o in q['options']:
                    pg.evaluate('(i) => GREEK.ui.load(i)', q['id'])
                    pg.locator('#work .opt[data-val="%s"]' % o['val']).click()
                    got = pg.evaluate(read)
                    want = 'right' if o['val'] == 'right' else 'wrong'
                    if got['mark'] != want or (o['line'] and got['why'].strip() != o['line']):
                        out.append('%s: option %s marked %s with %r' % (q['id'], o['val'], got['mark'], got['why']))
            # SR-37: the A-Level route asks the same pressure questions at g = 9.8
            pg.goto(base + URL + '?level=alevel')
            pg.wait_for_function('!!window.GREEK')
            for q in [x for x in B_ if x.get('al')]:
                pg.evaluate('(i) => GREEK.ui.load(i)', q['id'])
                if 'g = 9.8 m' not in pg.evaluate('GREEK.ui.question().prompt'):
                    out.append('%s: the A-Level route does not say g = 9.8' % q['id'])
                pg.locator('#work input').fill('%d' % q['al']['answer'] if q['al']['answer'] == int(q['al']['answer']) else repr(q['al']['answer']))
                pg.locator('#checkBtn').click()
                if pg.evaluate(read)['mark'] != 'right':
                    out.append('%s: the A-Level answer %s is not marked right' % (q['id'], q['al']['answer']))
            pg.evaluate('GREEK.ui.stage()')
            pg.goto(base + URL + '?level=alevel')
            pg.wait_for_function('!!window.GREEK')
            pg.locator('.stage-btn[data-stage="1"]').click()
            pg.locator('#stepBtn').click()
            if '9.8 m' not in pg.locator('#work').inner_text() or '9.81' in pg.locator('#work').inner_text():
                out.append('the A-Level worked example does not use g = 9.8')
            # every stage played: the worked example, ten questions, one submission
            for st in (1, 2, 3):
                pg.goto(base + URL)
                pg.wait_for_function('!!window.GREEK')
                pg.evaluate('() => { window.__sub = []; MaffsLeaderboard.submitScore = (a, b, c, d) => { window.__sub.push([a, b, c, d]); return Promise.resolve(); }; }')
                pg.locator('.stage-btn[data-stage="%d"]' % st).click()
                steps = 0
                while pg.evaluate('GREEK.ui.state()') == 'worked' and steps < 9:
                    pg.locator('#stepBtn').click()
                    steps += 1
                if steps < 3:
                    out.append('stage %d: the worked example has %d steps' % (st, steps))
                seen = []
                for k in range(10):
                    q = pg.evaluate('GREEK.ui.question()')
                    seen.append(q['id'])
                    pg.evaluate('(r) => GREEK.ui.answer(r)', k % 3 != 1)
                    if pg.evaluate('document.documentElement.scrollWidth') > 360:
                        out.append('stage %d: %s scrolls sideways' % (st, q['id']))
                    pg.locator('#feedback .fb-next button').click()
                if pg.evaluate('GREEK.ui.state()') != 'done' or len(set(seen)) != 10:
                    out.append('stage %d: the run did not end after ten different questions' % st)
                sub = pg.evaluate('window.__sub')
                if sub != [[SLUG, 'stage-%d' % st, 7, 10]]:
                    out.append('stage %d: the board got %s' % (st, sub))
                ev = pg.evaluate('window.__ev')
                if sum(1 for x in ev if x[0] == 'question_answered') != 10 or sum(1 for x in ev if x[0] == 'game_completed') != 1:
                    out.append('stage %d: the events are wrong' % st)
            out.extend('page error: %s' % e_ for e_ in errors if 'production host' not in e_)
            br.close()
            return n
    finally:
        proc.terminate()


# GREEK-LINES: Jon's puns, typed again here word for word (31 Dec 2026), keyed by formula.
THETA = 'Theta? Oh, I think I saw Les Mis there.'
OMEGA = 'Omega-sh, is that the time?'
SIGMA = 'What the sigma? Force over area.'
RHO = 'Rho, rho, rho your boat, gently down the density.'
PUNS = {
    'arc': [THETA], 'sector': [THETA], 'angf': ['According to my friend Mr Thagoras\u2026 you know\u2026 first name Pie.'],
    'tang': [OMEGA], 'centa': [OMEGA], 'angacc': [OMEGA], 'stress': [SIGMA], 'young': [SIGMA],
    'expand': ["Thinks he's an alpha. Just swells up when he's heated.", "You play the hand you're delta."],
    'trans': ["That's good, but you could do beta."], 'shear': ['My gamma makes a lovely roast. My gampa just watches.'],
    'capac': ['I had an epsilon of toast. It was a very small piece.'], 'effic': ['Who had the last biscuit? I eta it.'],
    'wave': ['Mary had a little lambda. Its fleece was a wavelength.'], 'frict': ['What did the Greek cow say? Exactly.'],
    'density': [RHO], 'pressure': [RHO], 'torque': ['Tau many cooks spoil the torque.'], 'flux': ['Phi, fo, fum. I smell the flux of an Englishman.'],
}


def check_deck(src, B_):
    """The deck's order: a unit to change counts one harder, and the first two never need one. Returns the faults found."""
    from playwright.sync_api import sync_playwright
    found = []
    by_id = dict((q['id'], q) for q in B_)
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            ctx = br.new_context(viewport={'width': 1366, 'height': 900})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
            bc.offline(ctx, base)
            ctx.route('**/firebasejs/**', lambda r_: r_.fulfill(content_type='application/javascript',
                      body=FAKE_SDK if 'firebase-app' in r_.request.url else ''))
            ctx.route(base + URL, lambda r_: r_.fulfill(body=src, content_type='text/html'))
            pg = ctx.new_page()
            pg.goto(base + URL)
            pg.wait_for_function('!!window.GREEK')
            hard = dict(arc=1, wave=1, angf=1, tang=1, torque=1, trans=1, frict=1, flux=2, density=2, stress=2, young=2, pressure=2, shear=2,
                        timec=2, effic=2, sector=3, centa=3, angacc=3, resist=3, capac=3, expand=3, decay=4, disch=4)
            for run in range(40):
                st = 1 if run % 2 == 0 else 3
                pg.evaluate('(n) => GREEK.ui.start(n)', st)
                ids = pg.evaluate('GREEK.ui.deck()')
                qs = [by_id[i_] for i_ in ids]
                plain = [q for q in qs if not q['convert']]
                if len(plain) >= 2 and any(q['convert'] for q in qs[:2]):
                    found.append('a deck opens with a question that needs a unit changed: %s' % ids[:2])
                    break
                cost = [hard[q['f']] + (1 if q['convert'] else 0) for q in qs[2:]]
                if cost != sorted(cost):
                    found.append('the deck is not easiest first once a unit change counts one harder: %s' % cost)
                    break
            br.close()
    finally:
        proc.terminate()
    return found


def check_lines(out, src, B_):
    """GREEK-LINES: the puns word for word, one a question at most, none twice in a round, never on Aa's plain page; the start fits."""
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            ctx = br.new_context(viewport={'width': 1366, 'height': 900})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)
            bc.offline(ctx, base)
            ctx.route('**/firebasejs/**', lambda r_: r_.fulfill(content_type='application/javascript',
                      body=FAKE_SDK if 'firebase-app' in r_.request.url else ''))
            ctx.route(base + URL, lambda r_: r_.fulfill(body=src, content_type='text/html'))
            pg = ctx.new_page()
            pg.goto(base + URL)
            pg.wait_for_function('!!window.GREEK')
            if pg.evaluate('GREEK.LINES') != PUNS:
                out.append('LINES is not the puns Jon approved (GREEK-LINES), word for word, by formula')
            if any('sigma male' in t_.lower() for ts in PUNS.values() for t_ in ts):
                out.append('a pun uses the words "sigma male"')
            pg.set_viewport_size({'width': 1366, 'height': 1400})   # tall: a pun steps aside where Next would leave the screen
            for key in sorted(set(q['f'] for q in B_)):
                for stage in (1, 2, 3):
                    q = next((x for x in B_ if x['f'] == key and x['stage'] == stage), None)
                    if not q:
                        continue
                    pg.evaluate('GREEK.ui.fresh()')
                    pg.evaluate('(i) => GREEK.ui.load(i)', q['id'])
                    pg.evaluate('GREEK.ui.answer(true)')
                    shown = pg.evaluate('[...document.querySelectorAll("#feedback .pun")].map(p => p.textContent)')
                    want = ['\u201c%s\u201d' % t_ for t_ in PUNS.get(key, [])]
                    if len(shown) > 1 or (shown and shown[0] not in want) or (not shown and want):
                        out.append('%s stage %d: the pun shown is %r, not one of %r' % (key, stage, shown, want))
            # the word "undefined" is never on screen, before or after an answer, on any item
            for q in B_:
                pg.evaluate('(i) => GREEK.ui.load(i)', q['id'])
                before = 'undefined' in pg.evaluate('document.body.innerText')
                pg.evaluate('GREEK.ui.answer(false)')
                if before or 'undefined' in pg.evaluate('document.body.innerText'):
                    out.append('%s: the word "undefined" is on the screen' % q['id'])
            # the same pun is never told twice in one round: certain, not drawn (a shared pun, and a formula with one pun, asked twice)
            for pair in (('arc', 'sector'), ('capac', 'capac'), ('density', 'pressure')):
                firsts = [next(x for x in B_ if x['f'] == k_ and x['stage'] == 1 and x is not None) for k_ in pair]
                if pair[0] == pair[1]:
                    firsts = [x for x in B_ if x['f'] == pair[0] and x['stage'] == 1][:2]
                pg.evaluate('GREEK.ui.fresh()')
                got = []
                for x in firsts:
                    pg.evaluate('(i) => GREEK.ui.load(i)', x['id'])
                    pg.evaluate('GREEK.ui.answer(true)')
                    got.append(len(pg.evaluate('[...document.querySelectorAll("#feedback .pun")]')))
                if got != [1, 0]:
                    out.append('%s told twice in one round: puns shown %s, not [1, 0] (told twice)' % (pair, got))
            # a round: never the same pun twice, never two under one question
            pg.set_viewport_size({'width': 1366, 'height': 1400})
            seen = []
            for st in (1, 3) * 6:   # several rounds a stage: a repeat needs two formulas that share a pun, so one round can miss it
                pg.goto(base + URL)
                pg.wait_for_function('!!window.GREEK')
                pg.evaluate('(n) => GREEK.ui.start(n)', st)
                for k in range(10):
                    pg.evaluate('(r) => GREEK.ui.answer(r)', k % 3 != 1)
                    shown = pg.evaluate('[...document.querySelectorAll("#feedback .pun")].map(p => p.textContent)')
                    if len(shown) > 1:
                        out.append('stage %d: two puns under one question' % st)
                    seen = seen + shown if k else shown
                    pg.locator('#feedback .fb-next button').click()
                if len(set(seen)) != len(seen):
                    out.append('stage %d: a pun was told twice in one round: %s' % (st, seen))
                if not seen:
                    out.append('stage %d: no pun was told in a whole round' % st)
            # the worked example's empty formula box is not drawn
            pg.goto(base + URL)
            pg.wait_for_function('!!window.GREEK')
            pg.locator('.stage-btn[data-stage="3"]').click()
            if pg.evaluate('getComputedStyle(document.getElementById("formula")).display') != 'none':
                out.append('the worked example shows an empty formula box')
            # Aa: none of the temple, only the page as it was
            pg.goto(base + URL)
            pg.wait_for_function('!!window.GREEK')
            pg.evaluate('document.body.classList.add("accessible")')
            pg.locator('.stage-btn[data-stage="1"]').click()
            shown = pg.evaluate('["roof", "foot", "col"].map(c => getComputedStyle(document.querySelector("." + c)).display)')
            if shown != ['none', 'none', 'none']:
                out.append('Aa still draws the temple: %s' % shown)
            # the start screen at 1366 x 768: the whole alphabet, and all three stages, without scrolling
            pg.set_viewport_size({'width': 1366, 'height': 768})
            pg.goto(base + URL)
            pg.wait_for_function('!!window.GREEK')
            m = pg.evaluate('({tiles: document.querySelectorAll("#alpha .gl").length, ih: innerHeight, '
                            'b: [...document.querySelectorAll(".stage-btn")].map(x => x.getBoundingClientRect().bottom)})')
            if m['tiles'] != 24 or max(m['b']) > m['ih']:
                out.append('the start screen at 1366 x 768 shows %d letters and stages ending at %s of %s' % (m['tiles'], [round(x) for x in m['b']], m['ih']))
            br.close()
    finally:
        proc.terminate()


PLANTS = [
    ('an upside-down rearrangement', r'"val":"right","tex":"\\dfrac{s}{r}"', r'"val":"right","tex":"\\dfrac{r}{s}"', 'is not arc solved for th'),
    ('a slip equal to the answer', r'"val":"w1","tex":"\\dfrac{r}{s}"', r'"val":"w1","tex":"\\dfrac{s}{r}"', 'equals the answer'),
    ('a substituted line with a number wrong', r'"sub":"f = \\dfrac{2400}{3}"', r'"sub":"f = \\dfrac{2400}{2}"', 'substituted line'),
    ('a working with no substituted line', r'"sub":"f = \\dfrac{2400}{3}"', '"sub":null', 'no substituted line'),
    ('a symbol missing from the page\'s table', r',"In":"\\text{input}"', '', 'has no symbol in the page'),
    ('an answer 0.1 out', '"answer":21.2,', '"answer":21.3,', 'recomputed 21.2'),
]


def al_plant(html):
    """An A-Level pressure item answered with g = 9.81."""
    for q in bank_of(html):
        a_ = q.get('al', {}).get('answer')
        if a_ is not None and q['answer'] != a_:
            line = next(ln for ln in html.split('\n') if ln.strip().startswith('"%s":{' % q['id']))
            return html.replace(line, line.replace('"answer":%s' % a_, '"answer":%s' % q['answer'], 1), 1), q['id']
    return None, None


def main():
    html = open(PAGE, encoding='utf-8').read()
    out = []
    items = check_bank(html, out)
    print('%s: %d items; every answer and option recomputed' % (SLUG, items))
    gpage = open(GPAGE, encoding='utf-8').read()
    print('greek-letters: %d formulas match the list' % check_glossary(gpage, html, out))
    changed = []
    check_glossary(gpage.replace('data-tex="v = f\\lambda"', 'data-tex="v = f/\\lambda"', 1), html, changed)
    if not any('#lambda' in c_ for c_ in changed):
        out.append('self-test: a changed glossary formula was not caught')
    else:
        print('  self-test %-34s caught' % 'a glossary formula changed')
    n = check_play(out, html, False)
    bank_items = bank_of(html)
    check_lines(out, html, bank_items)
    got = check_deck(html, bank_items)
    out.extend(got)
    # the rule removed, and the deck opening on its unit changes wherever it has any (certain, not a lucky draw)
    plant = html.replace('var plain = picked.filter(function (q) { return !converts(q); }).slice(0, 2);',
                         'return picked.slice().sort(function (a, b) { return converts(b) - converts(a); });', 1)
    if plant == html:
        out.append('self-test: stale plant (the deck rule)')
    else:
        hit = bool(check_deck(plant, bank_items))
        print('  self-test %-34s %s' % ('a deck that opens on a conversion', 'caught' if hit else '*** MISSED ***'))
        if not hit:
            out.append('self-test: a deck opening on a unit change was not caught')
    lines_plant = html.replace("What the sigma? Force over area.", "What the sigma? Force over area!", 1)
    got = []
    check_lines(got, lines_plant, bank_items)
    hit = any('LINES is not the puns' in g_ for g_ in got)
    print('  self-test %-34s %s' % ('a pun changed by a letter', 'caught' if hit else '*** MISSED ***'))
    if not hit:
        out.append('self-test: a changed pun was not caught')
    twice = html.replace('said[text] = true;', 'said[text] = false;', 1)
    got = []
    check_lines(got, twice, bank_items)
    hit = any('(told twice)' in g_ for g_ in got)
    print('  self-test %-34s %s' % ('a pun told twice in a round', 'caught' if hit else '*** MISSED ***'))
    if not hit:
        out.append('self-test: a pun told twice was not caught')
    print('%s: %d typed entries marked, every option clicked, three stages played' % (SLUG, n))
    caught = 0
    planted, pid = al_plant(html)
    got = []
    if planted:
        check_bank(planted, got)
    hit = bool(planted) and any(g_.startswith(pid + '@alevel: answer') for g_ in got)
    print('  self-test %-34s %s' % ('an A-Level item at g = 9.81', 'caught' if hit else '*** MISSED *** %s' % got[:2]))
    if not hit:
        out.append('self-test: an A-Level item at 9.81 was not caught')
    for what, old, new, want in PLANTS:
        if old not in html:
            out.append('self-test: stale plant %r' % what)
            continue
        got = []
        check_bank(html.replace(old, new, 1), got)
        hit = any(want in g_ for g_ in got)
        print('  self-test %-34s %s' % (what, 'caught' if hit else '*** MISSED *** %s' % got[:2]))
        caught += hit
    for f_ in out[:60]:
        print('FAIL  ' + f_)
    if len(out) > 60:
        print('FAIL  ... and %d more' % (len(out) - 60))
    ok = not out and caught == len(PLANTS)
    print('PASS' if ok else 'FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
