#!/usr/bin/env python3
# ci-line: Analytics fields (every game_completed sends questions_correct, as .claude/rules/analytics.md says; NOT_YET lists the games still to fix and only shrinks; one plant) | --selftest && --check
# ci-deps: games/ .claude/rules/analytics.md
"""Does every game_completed send the rule's three fields: score, questions_answered, questions_correct?
(contract ANALYTICS-FIELDS, Jon's ruling 14 Dec 2026: the rule wins; `accuracy` is dropped, the Sheet never stored it.)

    python scripts/check-analytics-fields.py --check       # the site (CI, every PR)
    python scripts/check-analytics-fields.py --selftest    # planted faults are caught
    python scripts/check-analytics-fields.py --report      # also print the NOT_YET list

Rule. In every mfg('game_completed', {...}) call (or a page's own wrapper such as ev(...)) under games/, comments
ignored, the object has a `questions_correct` key. A game on NOT_YET is reported, never failed; the list may only
shrink: a game on it with every call fixed fails ("remove it from NOT_YET"), a game not on it that omits the key fails.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

NOT_YET = set([
    'bearing-blitz',
    'characteristic-quest',
    'chart-interrogator',
    'complex-converter',
    'correlation-or-coincidence',
    'differentiation-duel',
    'dimension-checker',
    'eigenvalue-extractor',
    'eigenvector-engine',
    'equatle',
    'estimation-golf',
    'factor-race',
    'fermi-lab',
    'formula-forge',
    'formula-unlocked',
    'fraction-equivalence',
    'glorious-gantt',
    'graph-sketcher',
    'graph-transformer',
    'growth-and-decay',
    'higher-power',
    'index-laws',
    'integration-duel',
    'linear-equation-solver',
    'log-laws',
    'matrix-crunch',
    'modular-battle',
    'moments-master',
    'normal-navigator',
    'partial-fractions-duel',
    'percentage-flip',
    'prime-factorisation',
    'proof-builder',
    'proportion-blaster',
    'quadratic-factoriser',
    'regression-rumble',
    'scale-factor-scaling',
    'sequence-solver',
    'standard-form-blitz',
    'stat-attack',
    'surd-simplifier',
    'suvat',
    'tax-theft',
    'test-the-claim',
    'trig-identity-duel',
    'trig-wars',
    'trig-worms',
    'unit-converter',
])

CALL = re.compile(r'''(?<![\w$.])(?:mfg|ev)\s*\(\s*['"]game_completed['"]\s*,\s*\{''')
QUOTES = '\'"`'


def strip_comments(s):
    """Blank // and /* */ comments (length kept). A // after a colon is a URL, not a comment."""
    out, i, n, q = [], 0, len(s), None
    while i < n:
        c = s[i]
        if q:
            out.append(c)
            if c == '\\' and i + 1 < n:
                out.append(s[i + 1])
                i += 2
                continue
            if c == q:
                q = None
            i += 1
        elif c in QUOTES:
            q = c
            out.append(c)
            i += 1
        elif c == '/' and s[i + 1:i + 2] == '/' and s[i - 1:i] != ':':
            while i < n and s[i] != '\n':
                out.append(' ')
                i += 1
        elif c == '/' and s[i + 1:i + 2] == '*':
            j = s.find('*/', i + 2)
            j = n if j < 0 else j + 2
            out.append(''.join(ch if ch == '\n' else ' ' for ch in s[i:j]))
            i = j
        else:
            out.append(c)
            i += 1
    return ''.join(out)


def faults(src):
    """[line] of every game_completed call whose object lacks questions_correct."""
    code = strip_comments(src)
    bad = []
    for m in CALL.finditer(code):
        depth, j, q = 1, m.end(), None
        while j < len(code) and depth:
            c = code[j]
            if q:
                if c == '\\':
                    j += 1
                elif c == q:
                    q = None
            elif c in QUOTES:
                q = c
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
            j += 1
        if not re.search(r'questions_correct\s*:', code[m.end():j]):
            bad.append(code.count('\n', 0, m.start()) + 1)
    return bad


def scan(root, not_yet):
    errors, reported, bad = [], [], {}
    for dp, dn, fn in os.walk(os.path.join(root, 'games')):
        for f in fn:
            if not f.endswith(('.html', '.js')):
                continue
            p = os.path.join(dp, f)
            with open(p, encoding='utf-8', errors='replace') as fh:
                src = fh.read()
            if 'game_completed' not in src:
                continue
            rel = os.path.relpath(p, root).replace(os.sep, '/')
            for line in faults(src):
                bad.setdefault(rel.split('/')[1], []).append('%s:%d' % (rel, line))
    for slug, hits in sorted(bad.items()):
        if slug in not_yet:
            reported.append('%s: %d game_completed call(s) without questions_correct (NOT_YET): %s' % (slug, len(hits), hits[0]))
        else:
            errors.append('%s: game_completed at %s sends no questions_correct (the rule: score, questions_answered, questions_correct)' % (slug, hits[0]))
    for slug in sorted(not_yet):
        if slug not in bad:
            errors.append('%s is on NOT_YET but every game_completed sends questions_correct: remove it from NOT_YET' % slug)
    return errors, reported


def selftest():
    import tempfile
    ok = True

    def case(name, text, not_yet, expect_err):
        nonlocal ok
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'games', 'g', 'index.html')
            os.makedirs(os.path.dirname(p))
            with open(p, 'w', encoding='utf-8', newline='') as fh:
                fh.write(text)
            errs, _ = scan(d, not_yet)
        print('  %-52s %s' % (name, 'ok' if bool(errs) == expect_err else 'WRONG (%s)' % errs))
        ok = ok and bool(errs) == expect_err

    case('PLANT: game_completed without questions_correct',
         "<script>mfg('game_completed',{score:1,questions_answered:2,accuracy:50});</script>", set(), True)
    case('all three fields pass',
         "<script>mfg('game_completed',{score:1,questions_answered:2,questions_correct:1});</script>", set(), False)
    case('a wrapper call is read too', "<script>ev('game_completed',{score:1});</script>", set(), True)
    case('a comment is ignored', "<script>// mfg('game_completed',{score:1})\n</script>", set(), False)
    case('a NOT_YET game is reported, not failed', "<script>mfg('game_completed',{score:1});</script>", {'g'}, False)
    case('a NOT_YET game now fixed fails (stale)', "<script>mfg('game_completed',{questions_correct:1});</script>", {'g'}, True)
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--report', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        good = selftest()
        print('PASS: planted faults caught' if good else 'FAIL: a planted fault was not caught')
        return 0 if good else 1
    errors, reported = scan(ROOT, NOT_YET)
    for r in (reported if a.report else reported[:1]):
        print('NOT_YET: ' + r)
    for e in errors:
        print('FAIL: ' + e)
    if errors:
        return 1
    print('PASS: every game_completed outside NOT_YET sends questions_correct (NOT_YET: %d games)' % len(NOT_YET))
    return 0


if __name__ == '__main__':
    sys.exit(main())
