#!/usr/bin/env python3
"""The bank of It's All Greek to Me (docs/queue/greek-spec.md): three stages, every answer computed here.

`python tools/its-all-greek-to-me/bank.py --write` puts it into games/its-all-greek-to-me/index.html.
scripts/verify-its-all-greek-to-me.py recomputes every answer with SymPy from its own list of the formulas.
"""
import json
import math
import os
import random
import re
import sys

PAGE = os.path.join(os.path.dirname(__file__), '..', '..', 'games', 'its-all-greek-to-me', 'index.html')

# symbol: (TeX, what it is)
T = {'s': 's', 'r': 'r', 'th': r'\theta', 'A': 'A', 'v': 'v', 'f': 'f', 'lam': r'\lambda', 'rho': r'\rho', 'm': 'm', 'V': 'V', 'P': 'P',
     'g': 'g', 'h': 'h', 'R': 'R', 'L': 'L', 'sig': r'\sigma', 'F': 'F', 'E': 'E', 'eps': r'\varepsilon', 'C': 'C', 'd': 'd',
     'tau': r'\tau', 'w': r'\omega', 'a': 'a', 'w0': r'\omega_0', 'al': r'\alpha', 't': 't', 'dL': r'\Delta L', 'L0': 'L_0',
     'dT': r'\Delta T', 'N': 'N', 'N0': 'N_0', 'Vv': 'V', 'V0': 'V_0', 'Phi': r'\Phi', 'B': 'B', 'IC': 'I_C', 'IB': 'I_B',
     'b': r'\beta', 'G': 'G', 'gam': r'\gamma', 'mu': r'\mu', 'R0': 'R', 'eta': r'\eta', 'Out': r'\text{output}', 'In': r'\text{input}'}
g_ = 9.81

# A variable's values: (unit, lo, hi, step, factor to SI, unit's TeX)
def v(unit, lo, hi, step, factor=1.0):
    return (unit, lo, hi, step, factor)


# key: (formula TeX, title, LHS symbol, {symbol: values}, python f(SI values) for the LHS, (out unit, out factor), context)
F = {
 'arc': (r's = r\theta', 'Arc length', 's', {'r': v('m', 0.3, 6, 0.1), 'th': v('rad', 0.4, 5, 0.1)},
         lambda x: x['r'] * x['th'], ('m', 1), 'A wheel of radius {r} turns through {th}.'),
 'sector': (r'A = \tfrac{1}{2}r^2\theta', 'Area of a sector', 'A', {'r': v('cm', 4, 30, 0.5), 'th': v('rad', 0.4, 4, 0.1)},
            lambda x: x['r'] ** 2 * x['th'] / 2, ('cm²', 1), 'A sector has radius {r} and angle {th}.'),
 'wave': (r'v = f\lambda', 'Wave speed', 'v', {'f': v('Hz', 50, 900, 5), 'lam': v('m', 0.4, 6, 0.1)},
          lambda x: x['f'] * x['lam'], ('m/s', 1), 'A wave has frequency {f} and wavelength {lam}.'),
 'density': (r'\rho = \dfrac{m}{V}', 'Density', 'rho', {'m': v('kg', 2, 90, 0.5), 'V': v('m³', 0.002, 0.05, 0.001)},
             lambda x: x['m'] / x['V'], ('kg/m³', 1), 'A block has mass {m} and volume {V}.'),
 'pressure': (r'P = \rho g h', 'Pressure in a liquid', 'P', {'rho': v('kg/m³', 790, 1350, 5), 'h': v('m', 2, 40, 0.5)},
              lambda x: x['rho'] * g_ * x['h'], ('Pa', 1), 'A liquid of density {rho} is {h} deep. Take g = 9.81 m/s².'),
 'resist': (r'R = \dfrac{\rho L}{A}', 'Resistance of a wire', 'R', {'rho': v('× 10⁻⁸ Ω m', 1.6, 3.0, 0.1, 1e-8), 'L': v('m', 5, 120, 5), 'A': v('mm²', 0.5, 4, 0.25, 1e-6)},
            lambda x: x['rho'] * x['L'] / x['A'], ('Ω', 1), 'A copper-alloy wire has resistivity {rho}, length {L} and cross-section {A}.'),
 'stress': (r'\sigma = \dfrac{F}{A}', 'Stress', 'sig', {'F': v('kN', 2, 90, 1, 1e3), 'A': v('mm²', 50, 900, 10, 1e-6)},
            lambda x: x['F'] / x['A'], ('MPa', 1e6), 'A tie carries a force of {F} on a cross-section of {A}.'),
 'young': (r'E = \dfrac{\sigma}{\varepsilon}', "Young's modulus", 'E', {'sig': v('MPa', 40, 250, 5, 1e6), 'eps': v('', 0.0004, 0.0016, 0.0001)},
           lambda x: x['sig'] / x['eps'], ('GPa', 1e9), 'A sample is under a stress of {sig} with a strain of {eps}.'),
 'capac': (r'C = \dfrac{\varepsilon A}{d}', 'Capacitance', 'C', {'eps': v('pF/m', 8.9, 45, 0.1, 1e-12), 'A': v('cm²', 50, 800, 10, 1e-4), 'd': v('mm', 0.5, 3, 0.1, 1e-3)},
           lambda x: x['eps'] * x['A'] / x['d'], ('pF', 1e-12), 'A capacitor has plates of area {A}, {d} apart, with permittivity {eps}.'),
 'torque': (r'\tau = Fr', 'Torque', 'tau', {'F': v('N', 15, 400, 5), 'r': v('mm', 50, 600, 10, 1e-3)},
            lambda x: x['F'] * x['r'], ('N m', 1), 'A force of {F} acts at {r} from the pivot. Here τ is the torque.'),
 'timec': (r'\tau = RC', 'Time constant', 'tau', {'R': v('kΩ', 2, 90, 1, 1e3), 'C': v('μF', 10, 900, 10, 1e-6)},
           lambda x: x['R'] * x['C'], ('s', 1), 'A circuit has resistance {R} and capacitance {C}. Here τ is the time constant.'),
 'angf': (r'\omega = 2\pi f', 'Angular frequency', 'w', {'f': v('Hz', 2, 120, 1)},
          lambda x: 2 * math.pi * x['f'], ('rad/s', 1), 'An alternator runs at a frequency of {f}.'),
 'tang': (r'v = r\omega', 'Speed round a circle', 'v', {'r': v('m', 0.2, 3, 0.05), 'w': v('rad/s', 3, 60, 1)},
          lambda x: x['r'] * x['w'], ('m/s', 1), 'A point {r} from the centre turns at {w}.'),
 'centa': (r'a = r\omega^2', 'Acceleration towards the centre', 'a', {'r': v('m', 0.2, 3, 0.05), 'w': v('rad/s', 3, 40, 1)},
           lambda x: x['r'] * x['w'] ** 2, ('m/s²', 1), 'A point {r} from the centre turns at {w}.'),
 'angacc': (r'\omega = \omega_0 + \alpha t', 'Angular speed', 'w', {'w0': v('rad/s', 2, 30, 1), 'al': v('rad/s²', 0.5, 8, 0.5), 't': v('s', 3, 20, 1)},
            lambda x: x['w0'] + x['al'] * x['t'], ('rad/s', 1), 'A flywheel starting at {w0} accelerates at {al} for {t}.'),
 'expand': (r'\Delta L = \alpha L_0 \Delta T', 'Thermal expansion', 'dL', {'al': v('× 10⁻⁶ /°C', 11, 24, 0.5, 1e-6), 'L0': v('m', 4, 60, 1), 'dT': v('°C', 15, 120, 5)},
            lambda x: x['al'] * x['L0'] * x['dT'], ('mm', 1e-3), 'A rail of length {L0} warms by {dT}. Its expansion coefficient is {al}.'),
 'decay': (r'N = N_0 e^{-\lambda t}', 'Radioactive decay', 'N', {'N0': v('', 200, 900, 10), 'lam': v('per second', 0.01, 0.09, 0.005), 't': v('s', 10, 90, 5)},
           lambda x: x['N0'] * math.exp(-x['lam'] * x['t']), ('', 1), 'A sample starts with {N0} nuclei and decays at {lam}. Find how many are left after {t}.'),
 'disch': (r'V = V_0 e^{-t/\tau}', 'Capacitor discharge', 'Vv', {'V0': v('V', 6, 40, 1), 't': v('s', 1, 9, 0.5), 'tau': v('s', 1.5, 8, 0.5)},
           lambda x: x['V0'] * math.exp(-x['t'] / x['tau']), ('V', 1), 'A capacitor at {V0} discharges with time constant {tau}. Time passed: {t}.'),
 'flux': (r'\Phi = BA', 'Magnetic flux', 'Phi', {'B': v('mT', 20, 800, 10, 1e-3), 'A': v('cm²', 20, 500, 10, 1e-4)},
          lambda x: x['B'] * x['A'], ('mWb', 1e-3), 'A coil of area {A} sits in a field of {B}.'),
 'trans': (r'I_C = \beta I_B', 'Transistor current', 'IC', {'b': v('', 40, 300, 5), 'IB': v('μA', 10, 200, 5, 1e-6)},
           lambda x: x['b'] * x['IB'], ('mA', 1e-3), 'A transistor has current gain β = {b} and base current {IB}.'),
 'shear': (r'\tau = G\gamma', 'Shear stress', 'tau', {'G': v('GPa', 26, 80, 2, 1e9), 'gam': v('× 10⁻³ rad', 0.2, 2.5, 0.1, 1e-3)},
           lambda x: x['G'] * x['gam'], ('MPa', 1e6), 'A shaft has shear modulus {G} and shear strain {gam}. Here τ is the shear stress.'),
 'frict': (r'F = \mu R', 'Friction', 'F', {'mu': v('', 0.15, 0.85, 0.05), 'R0': v('N', 20, 900, 10)},
           lambda x: x['mu'] * x['R0'], ('N', 1), 'A box on the point of slipping has μ = {mu} and normal reaction {R0}.'),
 'effic': (r'\eta = \dfrac{\text{output}}{\text{input}}', 'Efficiency', 'eta', {'Out': v('J', 100, 800, 10), 'In': v('J', 900, 1800, 50)},
           lambda x: x['Out'] / x['In'], ('', 1), 'A motor gets {In} of energy in and gives {Out} of useful energy out.'),
}


# Stage 1's substitution line: the formula with the base-unit numbers in.
SUB = {'arc': r'{r} \times {th}', 'sector': r'\tfrac{{1}}{{2}} \times {r}^2 \times {th}', 'wave': r'{f} \times {lam}', 'density': r'\dfrac{{{m}}}{{{V}}}',
       'pressure': r'{rho} \times 9.81 \times {h}', 'resist': r'\dfrac{{{rho} \times {L}}}{{{A}}}', 'stress': r'\dfrac{{{F}}}{{{A}}}',
       'young': r'\dfrac{{{sig}}}{{{eps}}}', 'capac': r'\dfrac{{{eps} \times {A}}}{{{d}}}', 'torque': r'{F} \times {r}', 'timec': r'{R} \times {C}',
       'angf': r'2\pi \times {f}', 'tang': r'{r} \times {w}', 'centa': r'{r} \times {w}^2', 'angacc': r'{w0} + {al} \times {t}',
       'expand': r'{al} \times {L0} \times {dT}', 'decay': r'{N0}\,e^{{-{lam} \times {t}}}', 'disch': r'{V0}\,e^{{-{t}/{tau}}}',
       'flux': r'{B} \times {A}', 'trans': r'{b} \times {IB}', 'shear': r'{G} \times {gam}', 'frict': r'{mu} \times {R0}', 'effic': r'\dfrac{{{Out}}}{{{In}}}'}


# The base unit of a unit that needs converting before it goes in the formula.
BASE = {'mm': 'm', 'mm²': 'm²', 'cm': 'm', 'cm²': 'm²', 'kN': 'N', 'MPa': 'Pa', 'GPa': 'Pa', 'kΩ': 'Ω', 'μF': 'F', 'pF/m': 'F/m', 'pF': 'F',
        '× 10⁻⁸ Ω m': 'Ω m', 'mT': 'T', 'mWb': 'Wb', 'μA': 'A', 'mA': 'A', '× 10⁻³ rad': 'rad', '× 10⁻⁶ /°C': '/°C'}


def standard(x):
    """A number as TeX: ordinary where it reads easily, standard form otherwise."""
    if x == 0 or 1e-3 <= abs(x) < 1e7:
        return num(float('%.6g' % x))
    e = math.floor(math.log10(abs(x)))
    return r'%s \times 10^{%d}' % (num(float('%.6g' % (x / 10.0 ** e))), e)


def converted(sym_, value, unit, factor):
    """The line that changes a value's unit, or None where it goes in as written."""
    if factor == 1:
        return None
    return r'\(%s\) = %s = \(%s\) %s' % (T[sym_], quantity(value, unit), standard(value * factor), BASE[unit])


# Rearrangements: (formula, target): (shape, parts) where parts are TeX and Python-expression pairs.
def q(p, qq):
    return ('quot', p, qq)


def pr(p, qq):
    return ('prod', p, qq)


def rt(p, qq):
    return ('root', p, qq)


def sym(*s):
    return (' '.join(T[x] for x in s), '*'.join(x for x in s))


R = {
 ('arc', 'th'): q(sym('s'), sym('r')), ('sector', 'th'): q((r'2A', '2*A'), (r'r^2', 'r**2')), ('sector', 'r'): rt((r'2A', '2*A'), sym('th')),
 ('wave', 'lam'): q(sym('v'), sym('f')), ('wave', 'f'): q(sym('v'), sym('lam')), ('density', 'm'): pr(sym('rho'), sym('V')),
 ('density', 'V'): q(sym('m'), sym('rho')), ('pressure', 'rho'): q(sym('P'), (r'gh', 'g*h')), ('pressure', 'h'): q(sym('P'), (r'\rho g', 'rho*g')),
 ('resist', 'rho'): q((r'RA', 'R*A'), sym('L')), ('resist', 'L'): q((r'RA', 'R*A'), sym('rho')), ('stress', 'F'): pr(sym('sig'), sym('A')),
 ('stress', 'A'): q(sym('F'), sym('sig')), ('young', 'eps'): q(sym('sig'), sym('E')), ('young', 'sig'): pr(sym('E'), sym('eps')),
 ('capac', 'eps'): q((r'Cd', 'C*d'), sym('A')), ('capac', 'd'): q((r'\varepsilon A', 'eps*A'), sym('C')), ('torque', 'F'): q(sym('tau'), sym('r')),
 ('torque', 'r'): q(sym('tau'), sym('F')), ('timec', 'C'): q(sym('tau'), sym('R')), ('timec', 'R'): q(sym('tau'), sym('C')),
 ('angf', 'f'): ('pi', sym('w')), ('tang', 'w'): q(sym('v'), sym('r')), ('tang', 'r'): q(sym('v'), sym('w')),
 ('centa', 'w'): rt(sym('a'), sym('r')), ('centa', 'r'): q(sym('a'), (r'\omega^2', 'w**2')), ('angacc', 'al'): ('diff', sym('t')),
 ('angacc', 't'): ('diff', sym('al')), ('expand', 'al'): q((r'\Delta L', 'dL'), (r'L_0 \Delta T', 'L0*dT')),
 ('expand', 'dT'): q((r'\Delta L', 'dL'), (r'\alpha L_0', 'al*L0')), ('decay', 'lam'): ('ln', sym('t')), ('decay', 't'): ('ln', sym('lam')),
 ('disch', 'tau'): ('lnv', None), ('flux', 'B'): q(sym('Phi'), sym('A')), ('trans', 'b'): q(sym('IC'), sym('IB')),
 ('shear', 'gam'): q(sym('tau'), sym('G')), ('frict', 'mu'): q(sym('F'), sym('R0')), ('effic', 'Out'): pr(sym('eta'), sym('In')), ('effic', 'In'): q(sym('Out'), sym('eta')),
 ('angacc', 'w0'): ('start', None), ('flux', 'A'): q(sym('Phi'), sym('B')), ('shear', 'G'): q(sym('tau'), sym('gam')),
 ('frict', 'R0'): q(sym('F'), sym('mu')),
}
UPSIDE = 'The fraction is upside down.'
TIMES = 'You multiplied where you should divide.'
MINUS = 'You took away where you should divide.'
ROOT = 'The square root is missing.'
SQUARED = 'You squared where you should take the root.'
DIVIDE = 'You divided where you should multiply.'
PLUS = 'You added where you should multiply.'


def options(key):
    """(right TeX, right expression, [(wrong TeX, wrong expression, line)])."""
    r = R[key]
    k = r[0]
    if k == 'quot':
        (pt, pe), (qt, qe) = r[1], r[2]
        return (r'\dfrac{%s}{%s}' % (pt, qt), '(%s)/(%s)' % (pe, qe),
                [(r'\dfrac{%s}{%s}' % (qt, pt), '(%s)/(%s)' % (qe, pe), UPSIDE), (r'%s \times %s' % (pt, qt), '(%s)*(%s)' % (pe, qe), TIMES),
                 (r'%s - %s' % (pt, qt), '(%s)-(%s)' % (pe, qe), MINUS)])
    if k == 'prod':
        (pt, pe), (qt, qe) = r[1], r[2]
        return (r'%s\,%s' % (pt, qt), '(%s)*(%s)' % (pe, qe),
                [(r'\dfrac{%s}{%s}' % (pt, qt), '(%s)/(%s)' % (pe, qe), DIVIDE), (r'\dfrac{%s}{%s}' % (qt, pt), '(%s)/(%s)' % (qe, pe), DIVIDE),
                 (r'%s + %s' % (pt, qt), '(%s)+(%s)' % (pe, qe), PLUS)])
    if k == 'root':
        (pt, pe), (qt, qe) = r[1], r[2]
        return (r'\sqrt{\dfrac{%s}{%s}}' % (pt, qt), 'sqrt((%s)/(%s))' % (pe, qe),
                [(r'\dfrac{%s}{%s}' % (pt, qt), '(%s)/(%s)' % (pe, qe), ROOT), (r'\sqrt{%s %s}' % (pt, qt), 'sqrt((%s)*(%s))' % (pe, qe), TIMES),
                 (r'\left(\dfrac{%s}{%s}\right)^2' % (pt, qt), '((%s)/(%s))**2' % (pe, qe), SQUARED)])
    if k == 'pi':
        wt, we = r[1]
        return (r'\dfrac{%s}{2\pi}' % wt, 'w/(2*pi)', [(r'2\pi %s' % wt, '2*pi*w', 'You multiplied by 2π where you should divide.'),
                (r'\dfrac{2\pi}{%s}' % wt, '2*pi/w', UPSIDE), (r'%s - 2\pi' % wt, 'w-2*pi', MINUS)])
    if k == 'start':
        return (r'\omega - \alpha t', 'w-al*t', [(r'\omega + \alpha t', 'w+al*t', 'αt is added to ω₀, so take it away from ω.'),
                (r'\dfrac{\omega}{\alpha t}', 'w/(al*t)', MINUS.replace('took away where you should divide', 'divided where you should take away')),
                (r'\alpha t - \omega', 'al*t-w', 'The subtraction is the wrong way round.')])
    if k == 'diff':
        xt, xe = r[1]
        return (r'\dfrac{\omega - \omega_0}{%s}' % xt, '(w-w0)/(%s)' % xe,
                [(r'\dfrac{\omega + \omega_0}{%s}' % xt, '(w+w0)/(%s)' % xe, 'ω₀ comes off both sides: take it away.'),
                 (r'\omega - \dfrac{\omega_0}{%s}' % xt, 'w-w0/(%s)' % xe, 'All of ω − ω₀ is divided, not just ω₀.'),
                 (r'\dfrac{%s}{\omega - \omega_0}' % xt, '(%s)/(w-w0)' % xe, UPSIDE)])
    if k == 'ln':
        xt, xe = r[1]
        return (r'\dfrac{\ln(N_0 / N)}{%s}' % xt, 'log(N0/N)/(%s)' % xe,
                [(r'\dfrac{\ln(N / N_0)}{%s}' % xt, 'log(N/N0)/(%s)' % xe, 'The sign is wrong: a decay needs ln(N₀ ÷ N).'),
                 (r'\dfrac{%s}{\ln(N_0 / N)}' % xt, '(%s)/log(N0/N)' % xe, UPSIDE),
                 (r'\dfrac{N_0 / N}{%s}' % xt, '(N0/N)/(%s)' % xe, 'The exponential needs a logarithm to undo it.')])
    return (r'\dfrac{t}{\ln(V_0 / V)}', 't/log(V0/V)', [(r'\dfrac{\ln(V_0 / V)}{t}', 'log(V0/V)/t', UPSIDE),
            (r'\dfrac{t}{\ln(V / V_0)}', 't/log(V/V0)', 'The sign is wrong: a discharge needs ln(V₀ ÷ V).'),
            (r't \ln(V_0 / V)', 't*log(V0/V)', TIMES)])


def sig3(x):
    if x == 0:
        return 0.0
    e = math.floor(math.log10(abs(x)))
    f = 10.0 ** (e - 2)
    return round(math.floor(abs(x) / f + 0.5) * f, max(0, 2 - e)) * (1 if x > 0 else -1)


def near_boundary(x):
    """Too close to a 3 s.f. rounding boundary to mark fairly."""
    e = math.floor(math.log10(abs(x)))
    m = abs(x) / 10.0 ** (e - 2)
    return abs(m - math.floor(m) - 0.5) < 0.03


def pick(rng, spec):
    unit, lo, hi, step, factor = spec
    n = int(round((hi - lo) / step))
    val = lo + step * rng.randint(0, n)
    return round(val, 6)


def num(x):
    if x == int(x):
        return str(int(x))
    return ('%.6f' % x).rstrip('0').rstrip('.')


def shown(sym_, value, unit):
    return r'\(%s\) = %s%s' % (T[sym_], num(value), (' ' + unit) if unit else '')


def quantity(value, unit):
    return num(value) + ((' ' + unit) if unit else '')


def make(stage, key, target, rng, n):
    tex, title, lhs, vals, fn, (outu, outf), ctx = F[key]
    for _ in range(400):
        x = {s: pick(rng, vals[s]) for s in vals}
        if key == 'young':   # a real material: steel, aluminium, brass or copper, never a made-up stiffness
            x['sig'] = float(round(rng.choice([70, 100, 117, 200]) * x['eps'] * 1000))
        si = {s: x[s] * vals[s][4] for s in vals}
        y = fn(si)   # the LHS, SI
        if stage == 1:
            ans = y / outf
            if ans <= 0 or near_boundary(ans):
                continue
            a = sig3(ans)
            prompt = ctx.format(**{s: quantity(x[s], vals[s][0]) for s in vals})
            prompt += ' Find \\(%s\\)%s, to 3 s.f.' % (T[lhs], (' in ' + outu) if outu else '')
            slips = []
            raw = fn(x)   # the numbers as written, units not converted
            if any(vals[s][4] != 1 for s in vals) and raw > 0 and sig3(raw) != a and abs(raw) < 1e12:
                slips.append({'v': sig3(raw), 'line': 'Change the units first: the formula wants the base units.'})
            if key in ('centa', 'sector'):
                missed = fn(dict(si, **{('w' if key == 'centa' else 'r'): si['w' if key == 'centa' else 'r'] ** 0.5})) / outf
                if sig3(missed) != a:
                    slips.append({'v': sig3(missed), 'line': 'Square it: the formula has a squared term.'})
            if key in ('arc', 'sector'):
                deg = sig3(fn(dict(si, th=si['th'] * math.pi / 180)) / outf)
                if deg != a:
                    slips.append({'v': deg, 'line': 'θ is already in radians: do not change it as if it were degrees.'})
            values = {s: x[s] for s in vals}
            unit = outu
        else:
            # given the LHS and the others, find the target; the student rearranges, then substitutes.
            given = dict(x)
            target_val = x[target]
            yshown = y / outf
            if key in ('decay', 'disch'):
                yshown = sig3(yshown)
                if key == 'decay':
                    yshown = int(round(y))
                    if not 5 <= yshown < x['N0'] * 0.9:
                        continue
            else:
                yshown = sig3(yshown)
            si_y = yshown * outf
            si_given = {s: si[s] for s in vals if s != target}
            # solve numerically for the target (the formula is monotonic in it)
            lo, hi = 1e-12, 1e12
            f_of = lambda z: fn(dict(si_given, **{target: z}))
            rising = f_of(2.0) > f_of(1.0)
            for _i in range(300):
                mid = math.sqrt(lo * hi)
                if (f_of(mid) < si_y) == rising:
                    lo = mid
                else:
                    hi = mid
            z = mid / vals[target][4]
            if not (1e-3 <= abs(z) < 1e6) or near_boundary(z) or abs(z - target_val) / abs(target_val) > 0.2:
                continue
            a = sig3(z)
            if key == 'angacc' and target in ('al', 't') and (a <= 0):
                continue
            unit = vals[target][0]
            parts = [shown(lhs, yshown, outu)] + [shown(s, x[s], vals[s][0]) for s in vals if s != target]
            prompt = ctx_for(key) + ' ' + ', '.join(parts) + '.' + (' Take g = 9.81 m/s².' if key == 'pressure' else '')
            prompt += ' Find \\(%s\\)%s, to 3 s.f.' % (T[target], (' in ' + unit) if unit else '')
            slips = []
            if sig3(1 / z) != a and 1e-6 < abs(1 / z) < 1e9:
                slips.append({'v': sig3(1 / z), 'line': 'The fraction is upside down.'})
            if key == 'centa' and target == 'w':
                slips.append({'v': sig3(z * z), 'line': 'The square root is missing.'})
            if key == 'sector' and target == 'r':
                slips.append({'v': sig3(z * z), 'line': 'The square root is missing.'})
            if (key, target) == ('centa', 'w'):
                slips.append({'v': sig3(math.sqrt(si_y) / si['r']), 'line': 'The whole fraction goes under the root.'})
            if (key, target) == ('sector', 'r'):
                slips.append({'v': sig3(math.sqrt(2 * yshown) / x['th']),
                              'line': 'The whole fraction goes under the root.'})
            if target == 'th':
                slips.append({'v': sig3(z * 180 / math.pi), 'line': 'That is the angle in degrees: θ is in radians here.'})
            if key == 'angf':
                slips.append({'v': sig3(yshown * 2 * math.pi), 'line': 'Divide by 2π, do not multiply.'})
            if key == 'decay':
                slips.append({'v': -a, 'line': 'The sign is wrong: a decay has a positive λ.'})
            values = {s: x[s] for s in vals if s != target}
            values[lhs] = yshown
        slips = [s for i, s in enumerate(slips) if s['v'] != a and s['v'] not in [t['v'] for t in slips[:i]]]
        given = dict(values)
        conv = [converted(s_, given[s_], vals[s_][0], vals[s_][4]) if s_ in vals else converted(s_, given[s_], outu, outf) for s_ in given]
        sub = None
        if stage == 1:
            si_tex = {k_: standard(x[k_] * vals[k_][4]) for k_ in vals}
            si_tex = {k_: ('(%s)' % t_) if r'\times' in t_ else t_ for k_, t_ in si_tex.items()}
            sub = '%s = %s' % (T[lhs], SUB[key].format(**si_tex))
        else:
            nums = {s_: standard(given[s_] * (vals[s_][4] if s_ in vals else outf)) for s_ in given}
            tx = {T[s_]: t_ for s_, t_ in nums.items()}
            if key == 'pressure':
                tx['g'] = '9.81'
            sub = '%s = %s' % (T[target], fill3(options((key, target))[0], tx))
        item = {'id': 'g%d_%03d' % (stage, n), 'stage': stage, 'f': key, 'find': (lhs if stage == 1 else target), 'title': title,
                'tex': tex, 'prompt': prompt, 'values': values, 'convert': [c for c in conv if c], 'sub': sub, 'answer': a, 'unit': unit, 'slips': slips}
        return item
    raise SystemExit('no item for %s %s stage %d' % (key, target, stage))


def fill3(t, vals):
    """The rearranged formula with each letter's base-unit number put in: the working's substituted line, as Stage 1 has."""
    t = t.replace(r'\,', '')
    syms = sorted(vals, key=len, reverse=True)
    pieces, i, txt = [], 0, ''
    while i < len(t):
        hit = next((s_ for s_ in syms if t.startswith(s_, i)), None)
        if hit:
            if txt:
                pieces.append(('t', txt))
                txt = ''
            pieces.append(('v', vals[hit]))
            i += len(hit)
            continue
        m = re.match(r'\\[A-Za-z]+', t[i:])
        step = len(m.group(0)) if m else 1
        txt += t[i:i + step]
        i += step
    if txt:
        pieces.append(('t', txt))
    pieces = [p_ for n_, p_ in enumerate(pieces) if not (p_[0] == 't' and not p_[1].strip() and 0 < n_ < len(pieces) - 1
              and pieces[n_ - 1][0] == 'v' and pieces[n_ + 1][0] == 'v')]
    out, prev = '', None
    for kind, s_ in pieces:
        if kind == 'v':
            if prev == 'v' or (prev == 't' and out[-1:].isdigit()):
                out += r' \times '
            out += ('(%s)' % s_) if r'\times' in s_ else s_
        else:
            out += s_
        prev = kind
    assert not re.search(r'[A-Za-z]', re.sub(r'\\[A-Za-z]+', '', out)), 'a letter left in ' + out
    return out


def ctx_for(key):
    if key in ('torque',):
        return 'Here \\(\\tau\\) is the torque.'
    if key == 'timec':
        return 'Here \\(\\tau\\) is the time constant.'
    if key == 'shear':
        return 'Here \\(\\tau\\) is the shear stress.'
    return F[key][1] + '.'


def a_level(item):
    """SR-37: A-Level takes g = 9.8, every other level 9.81. The same question with the same given values, worked at 9.8."""
    if item['f'] != 'pressure':
        return item
    v_ = item['values']
    if item['stage'] == 1:
        z = v_['rho'] * 9.8 * v_['h']
    else:
        other = 'h' if item['find'] == 'rho' else 'rho'
        z = v_['P'] / (9.8 * v_[other])
    assert not near_boundary(z), 'choose another seed: %s sits on a rounding boundary at 9.8' % item['id']
    a = sig3(z)
    slips = [dict(s, v=sig3(1 / z)) if s['line'] == 'The fraction is upside down.' else s for s in item['slips']]
    al = {'prompt': item['prompt'].replace('g = 9.81 m/s²', 'g = 9.8 m/s²'), 'answer': a, 'slips': slips}
    assert al['prompt'] != item['prompt']
    if item['sub']:
        al['sub'] = item['sub'].replace('9.81', '9.8')
        assert al['sub'] != item['sub']
    item['al'] = al
    return item


def make_two(key, target, n):
    right, expr, wrong = options((key, target))
    opts = [{'val': 'right', 'tex': right, 'expr': expr, 'line': ''}]
    for i, (t, e, line) in enumerate(wrong):
        opts.append({'val': 'w%d' % (i + 1), 'tex': t, 'expr': e, 'line': line})
    tex, title = F[key][0], F[key][1]
    lead = ctx_for(key)
    return {'id': 'g2_%03d' % n, 'stage': 2, 'f': key, 'find': target, 'title': title, 'tex': tex,
            'prompt': lead + ' Make \\(%s\\) the subject.' % T[target], 'options': opts}


def bank():
    rng = random.Random(20261229)
    one, three = [], []
    keys = list(F)
    for i in range(48):
        one.append(make(1, keys[i % len(keys)], None, rng, i + 1))
    two = [make_two(k, t, i + 1) for i, (k, t) in enumerate(R)]
    pairs = list(R)
    for i in range(48):
        k, t = pairs[i % len(pairs)]
        it = make(3, k, t, rng, i + 1)
        it['subject'] = '%s = %s' % (T[t], options((k, t))[0])
        three.append(it)
    assert len({it['prompt'] for it in one + three}) == 96, 'a repeated question'
    return [a_level(i) if i['stage'] != 2 else i for i in one] + two + [a_level(i) for i in three]


if __name__ == '__main__':
    items = bank()
    # the A-Level forms live apart, so each block of the page states one g (scripts/check-gravity.py, BANKS)
    al = {it['id']: it.pop('al') for it in items if 'al' in it}
    text = ',\n'.join('      ' + json.dumps(it, ensure_ascii=False, separators=(',', ':')) for it in items)
    al_text = ',\n'.join('      %s:%s' % (json.dumps(k), json.dumps(v, ensure_ascii=False, separators=(',', ':'))) for k, v in al.items())
    if '--write' in sys.argv:
        s = open(PAGE, encoding='utf-8').read()
        a = s.index('var BANK = [') + len('var BANK = [')
        b = s.index('\n  ];', a)
        s = s[:a] + '\n' + text + s[b:]
        a = s.index('var BANK_ALEVEL = {') + len('var BANK_ALEVEL = {')
        b = s.index('\n  };', a)
        s = s[:a] + '\n' + al_text + s[b:]
        # the symbol each `find` is shown as: this file's own table, never a second copy kept by hand
        a = s.index('var FIND_TEX = ') + len('var FIND_TEX = ')
        b = s.index(';\n', a)
        s = s[:a] + json.dumps(T, ensure_ascii=False, separators=(',', ':')) + s[b:]
        open(PAGE, 'w', encoding='utf-8').write(s)
        print('wrote', len(items))
    else:
        print(text)
