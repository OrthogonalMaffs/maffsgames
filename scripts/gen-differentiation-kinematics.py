#!/usr/bin/env python3
"""Writes Differentiation Duel's kinematics bank (contract SPEC-GAP-QUESTIONS, A-Level Q4) into the game page.

    python scripts/gen-differentiation-kinematics.py          # rewrite the block between the markers
Every key and wrong option is computed from the coefficients of s(t); each wrong option is one named slip.
verify-differentiation-duel.py works the answers out again from the displayed s(t).
"""
import json
import os

PAGE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'games', 'differentiation-duel', 'index.html')
BEGIN, END = '// KINEMATICS:BEGIN (scripts/gen-differentiation-kinematics.py)', '// KINEMATICS:END'


# A polynomial is {power: coefficient}.
def diff(p):
    return {n - 1: c * n for n, c in p.items() if n}


def at(p, t):
    return sum(c * t ** n for n, c in p.items())


def show(p, sub=None):
    out = ''
    for n in sorted(p, reverse=True):
        c = p[n]
        if not c:
            continue
        size = abs(c)
        if sub is None:
            body = str(size) if n == 0 else ('' if size == 1 else str(size)) + ('t' if n == 1 else 't^{%d}' % n)
        else:
            body = str(size) if n == 0 else ('' if size == 1 else str(size)) + ('(%d)' % sub if n == 1 else '(%d)^{%d}' % (sub, n))
        out += (('-' if c < 0 else '') if not out else (' - ' if c < 0 else ' + ')) + body
    return out or '0'


V_UNIT, A_UNIT = r'\text{ m s}^{-1}', r'\text{ m s}^{-2}'


def pick(key, candidates, what):
    wrong, slips = [], {}
    for text, slip in candidates:
        if text != key and text not in wrong:
            wrong.append(text)
            slips[text] = slip
        if len(wrong) == 3:
            return wrong, slips
    raise SystemExit('%s: fewer than three distinct wrong options' % what)


def item(ask, s, prompt, key, candidates, exp):
    wrong, slips = pick(key, candidates, show(s))
    return {'rule': 'Kinematics', 'ask': ask, 'q': 's = ' + show(s), 'prompt': prompt, 'correct': key, 'wrong': wrong,
            'slips': slips, 'exp': exp}


def function_item(ask, s):
    v, a = diff(s), diff(diff(s))
    target, name = (v, 'v') if ask == 'v' else (a, 'a')
    before = s if ask == 'v' else v
    not_reduced = {n + 1: c for n, c in diff(before).items()}
    not_multiplied = {n - 1: 1 * (before[n]) for n in before if n}
    constant = dict(target)
    constant[0] = constant.get(0, 0) + s.get(0, 0)   # no constant in s: equals the key, so never offered
    cands = [('%s = %s' % (name, show(a if ask == 'v' else v)),
              'That is the acceleration: you differentiated twice.' if ask == 'v' else
              'That is the velocity: differentiate once more for the acceleration.'),
             ('%s = %s' % (name, show(not_reduced)), 'You multiplied by each power but did not reduce it.'),
             ('%s = %s' % (name, show(not_multiplied)), 'You reduced each power but did not multiply by it.'),
             ('%s = %s' % (name, show(constant)), 'The derivative of a constant is zero.')]
    key = '%s = %s' % (name, show(target))
    if ask == 'v':
        exp = r'Velocity is the rate of change of displacement: \(v = \dfrac{ds}{dt} = %s\).' % show(v)
        prompt = r'Find the velocity \(v\) at time \(t\), when'
    else:
        exp = (r'\(v = \dfrac{ds}{dt} = %s\), and acceleration is the rate of change of velocity: '
               r'\(a = \dfrac{dv}{dt} = %s\).' % (show(v), show(a)))
        prompt = r'Find the acceleration \(a\) at time \(t\), when'
    return item(ask, s, prompt, key, cands, exp)


def value_item(ask, s, t):
    v, a = diff(s), diff(diff(s))
    S, V, A = at(s, t), at(v, t), at(a, t)
    if ask == 'v_at':
        value, unit, word, p, name = V, V_UNIT, 'velocity', v, 'v'
        cands = [(str(S) + unit, 'That number is the displacement: differentiate before you substitute.'),
                 (str(A) + unit, 'That number is the acceleration: you differentiated twice.'),
                 (str(round(S / t, 1)).replace('.0', '') + unit, 'Velocity at an instant is ds/dt, not s divided by t.'),
                 (str(V + s.get(0, 0)) + unit, 'The derivative of a constant is zero.'),
                 (str(-V) + unit, 'Check the signs when you substitute.')]
        exp = r'\(v = \dfrac{ds}{dt} = %s\). At \(t = %d\): \(v = %s = %d\)' % (show(v), t, show(v, t), V)
    else:
        value, unit, word, p, name = A, A_UNIT, 'acceleration', a, 'a'
        cands = [(str(V) + unit, 'That number is the velocity: differentiate once more.'),
                 (str(S) + unit, 'That number is the displacement: differentiate twice before you substitute.'),
                 (str(round(V / t, 1)).replace('.0', '') + unit, 'Acceleration at an instant is dv/dt, not v divided by t.'),
                 (str(-A) + unit, 'Check the signs when you substitute.'),
                 (str(A + v.get(0, 0)) + unit, 'The derivative of a constant is zero.')]
        exp = (r'\(v = \dfrac{ds}{dt} = %s\), so \(a = \dfrac{dv}{dt} = %s\). At \(t = %d\): \(a = %s = %d\)'
               % (show(v), show(a), t, show(a, t), A))
    exp += r' m s⁻%s.' % ('¹' if ask == 'v_at' else '²')
    prompt = r'Find the %s when \(t = %d\), given that' % (word, t)
    return item(ask, s, prompt, str(value) + unit, cands, exp)


def times(ts):
    return r' \text{ and } '.join('t = %s' % t for t in ts)


def rest_item(s, roots, s_zero, a_zero):
    v = diff(s)
    assert all(at(v, t) == 0 for t in roots), s
    cands = []
    if s_zero:
        cands.append((times(s_zero), 'Those are the times when s = 0. At rest means v = 0.'))
    if a_zero:
        cands.append((times(a_zero), 'That is when a = 0. At rest means v = 0.'))
    cands.append(('t = 0', 'At rest means v = 0, which is not simply the start: solve v = 0.'))
    cands.append((times([t + 1 for t in roots]), 'Put your time back into v: it does not give zero.'))
    cands.append((times([2 * t for t in roots]), 'Put your time back into v: it does not give zero.'))
    exp = (r'The particle is at rest when \(v = 0\). \(v = \dfrac{ds}{dt} = %s = 0\), so \(%s\).'
           % (show(v), times(roots)))
    return item('rest', s, r'Find when the particle is at rest (\(t \ge 0\)), given that', times(roots), cands, exp)


def bank():
    out = [function_item('v', s) for s in ({3: 1, 2: -4, 1: 5}, {3: 2, 1: -7, 0: 3}, {2: 5, 1: -12, 0: 4},
                                           {4: 1, 2: -3, 1: 2}, {3: 4, 2: 3, 0: -6}, {4: 2, 3: -5, 1: 8})]
    out += [function_item('a', s) for s in ({3: 2, 2: -5, 1: 4}, {3: 1, 2: 6, 0: -2}, {4: 1, 3: -2, 1: 7},
                                            {3: 5, 1: -9, 0: 1}, {4: 3, 2: -8, 1: 1})]
    out += [value_item('v_at', s, t) for s, t in (({3: 1, 2: -2, 1: 3, 0: 4}, 2), ({2: 4, 1: -9, 0: 7}, 3),
                                                  ({3: 2, 1: -5, 0: 6}, 2), ({4: 1, 2: -4, 0: 3}, 3),
                                                  ({3: -1, 2: 6, 1: 2}, 4))]
    out += [value_item('a_at', s, t) for s, t in (({3: 2, 2: -3, 1: 4}, 3), ({3: 1, 2: -5, 1: 8, 0: 2}, 4),
                                                  ({4: 1, 3: -2, 1: 5}, 2), ({3: -2, 2: 9, 0: 1}, 1))]
    out += [rest_item({3: 1, 2: -6, 1: 9}, [1, 3], [0, 3], [2]),
            rest_item({3: 2, 2: -15, 1: 24}, [1, 4], [], ['2.5']),
            rest_item({2: 1, 1: -8, 0: 12}, [4], [2, 6], []),
            rest_item({3: 1, 2: -9, 1: 24}, [2, 4], [0], [3])]
    return out


def main():
    src = open(PAGE, encoding='utf-8', newline='').read()
    i, j = src.index(BEGIN) + len(BEGIN), src.index(END)
    rows = ',\n'.join('  ' + json.dumps(q, ensure_ascii=False) for q in bank())
    open(PAGE, 'w', encoding='utf-8', newline='').write(src[:i] + '\nconst KINEMATICS = [\n' + rows + '\n];\n' + src[j:])
    print('%d kinematics items written' % len(bank()))


if __name__ == '__main__':
    main()
