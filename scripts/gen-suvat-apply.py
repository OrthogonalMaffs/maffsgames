#!/usr/bin/env python3
"""Writes SUVAT Selector's "Does SUVAT apply?" bank (contract SPEC-GAP-QUESTIONS, A-Level Q4) into the game page.

    python scripts/gen-suvat-apply.py          # rewrite the block between the markers
Every velocity and wrong option is computed from a(t); each wrong option is one named slip. verify-suvat.py works
the answers out again from the a(t) in the scenario.
"""
import json
import os
from fractions import Fraction

PAGE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'games', 'suvat', 'index.html')
BEGIN, END = '// APPLY:BEGIN (scripts/gen-suvat-apply.py)', '// APPLY:END'

YES = 'The acceleration is constant, so the SUVAT equations apply.'
NO = 'The acceleration changes, so SUVAT does not apply: use calculus.'

# Descriptions: (text, constant acceleration?, why)
STORIES = [
    ('A stone is dropped from a cliff. Air resistance is ignored.', True, 'Gravity alone gives a constant 9.8 m s⁻².'),
    ('A car brakes with a constant deceleration of 4 m s⁻².', True, 'A constant deceleration is a constant acceleration.'),
    ('A ball is thrown straight up. Air resistance is ignored.', True, 'Gravity alone acts, going up and coming down.'),
    ('A block slides down a smooth plane held at 20° to the horizontal.', True, 'The force down the plane does not change.'),
    ('A train speeds up uniformly from 5 m s⁻¹ to 25 m s⁻¹.', True, '"Uniformly" means the acceleration is constant.'),
    ('A golf ball is in flight with no air resistance. Think about its vertical motion.', True,
     'Vertically only gravity acts.'),
    ('A skydiver falls with air resistance that grows as they speed up.', False, 'The resultant force gets smaller.'),
    ('A mass on a spring bobs up and down about its rest position.', False, 'The spring force depends on where the mass is.'),
    ("A car's acceleration gets smaller as it gets faster.", False, 'The question says the acceleration changes.'),
    ('A rocket has constant thrust while it burns fuel and loses mass.', False,
     'The same force on a smaller mass gives a bigger acceleration.'),
    ('A pendulum bob swings from side to side.', False, 'The force along the path changes with the angle.'),
    ('A ball rolls down a slide that gets steeper as it goes.', False, 'A steeper slope gives a bigger acceleration.'),
]
# a(t) as {power: coefficient}, initial velocity u, time T
CONSTANT = [{0: 5}, {0: -2}]
VARYING = [({1: 6}, 5, 2), ({1: 6, 0: -2}, 4, 3), ({1: 4, 0: 3}, 2, 2), ({2: 12}, 1, 2), ({2: 3, 1: -4}, 7, 3),
           ({0: 8, 1: -2}, 3, 4), ({1: 1}, 6, 4), ({2: 9, 1: 2}, 2, 2), ({0: 10, 1: -6}, 4, 3), ({2: 12, 1: -6}, 3, 2)]


def show(p):
    out = ''
    for n in sorted(p, reverse=True):
        c, size = p[n], abs(p[n])
        body = str(size) if n == 0 else ('' if size == 1 else str(size)) + ('t' if n == 1 else 't^{%d}' % n)
        out += (('-' if c < 0 else '') if not out else (' - ' if c < 0 else ' + ')) + body
    return out


def at(p, t):
    return sum(Fraction(c) * t ** n for n, c in p.items())


def num(x):
    return str(x.numerator) if x.denominator == 1 else str(float(x))


def varying_item(a, u, T):
    integral = {n + 1: Fraction(c, n + 1) for n, c in a.items()}
    assert all(c.denominator == 1 for c in integral.values()) or at(integral, T).denominator in (1, 2), a
    integral = {n: int(c) if c.denominator == 1 else c for n, c in integral.items()}
    v = u + at(integral, T)
    undivided = {n + 1: c for n, c in a.items()}
    derived = {n - 1: c * n for n, c in a.items() if n}
    wrong, slips = [], {}
    for x, slip in ((u + at(a, T) * T, 'That is v = u + at with the acceleration at one instant. It changes, so integrate.'),
                    (v - u, 'You left out the initial velocity: it is the constant of integration.'),
                    (u + at(undivided, T), 'Divide by the new power when you integrate.'),
                    (at(a, T), 'That number is the acceleration at that time, not the velocity.'),
                    (u + at(derived, T), 'You differentiated. Velocity is the integral of acceleration.')):
        text = num(Fraction(x)) + ' m s⁻¹'
        if Fraction(x) != v and text not in wrong and len(wrong) < 3:
            wrong.append(text)
            slips[text] = slip
    assert len(wrong) == 3, (a, u, T)
    inside = show({n: c for n, c in integral.items()}) if all(isinstance(c, int) for c in integral.values()) \
        else r'\dfrac{t^{2}}{2}'
    exp = (r'\(v = \int a\,dt = %s + c\), and \(c = %d\) from the initial velocity. At \(t = %d\): \(v = %s\) m s⁻¹.'
           % (inside, u, T, num(v)))
    return {'scenario': r'A particle has acceleration \(a = %s\) m s⁻². At \(t = 0\) its velocity is %d m s⁻¹.' % (show(a), u),
            'applies': False, 'why': NO + ' The acceleration depends on t.',
            'follow': {'prompt': r'Find its velocity when \(t = %d\).' % T, 'correct': num(v) + ' m s⁻¹', 'wrong': wrong,
                       'slips': slips, 'exp': exp}}


def bank():
    out = [{'scenario': s, 'applies': k, 'why': (YES if k else NO) + ' ' + why} for s, k, why in STORIES]
    out += [{'scenario': r'A particle has acceleration \(a = %s\) m s⁻² at every time \(t\).' % show(a), 'applies': True,
             'why': YES + ' There is no t in the expression for a.'} for a in CONSTANT]
    return out + [varying_item(*v) for v in VARYING]


def main():
    src = open(PAGE, encoding='utf-8', newline='').read()
    i, j = src.index(BEGIN) + len(BEGIN), src.index(END)
    rows = ',\n'.join('  ' + json.dumps(q, ensure_ascii=False) for q in bank())
    open(PAGE, 'w', encoding='utf-8', newline='').write(src[:i] + '\nconst APPLY = [\n' + rows + '\n];\n' + src[j:])
    print('%d items written' % len(bank()))


if __name__ == '__main__':
    main()
