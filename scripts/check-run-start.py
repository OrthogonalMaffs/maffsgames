#!/usr/bin/env python3
# ci-line: Run start (every function that begins a new run, by MaffsLock.newSession(), reaches a game_started or is judged in scripts/run-start-state.json as not starting one: a menu, an exit; Equatle's old Next Puzzle and Free play switch planted and caught) | --selftest && --check
# ci-deps: games/ .claude/rules/game-roster.md scripts/bank_common.py scripts/check-level-logged.py scripts/run-start-state.json
# ci-deps: per-page
"""Does every way of beginning a run say so?  (contract RUN-START, 23 Dec 2026.)

    python scripts/check-run-start.py --check       # the site (CI, every PR)
    python scripts/check-run-start.py --selftest    # planted faults are caught
    python scripts/check-run-start.py --list        # every judged function, with its reason

The fault it stops: a page sends game_started from one place (Equatle: the page load) while a run can also begin from
another (its free-play Next Puzzle, its Daily / Free play switch). A visit of 16 puzzles then logs 1 start and 16
completions, and the daily email reports Equatle at "1600%". Abandons after the first run are lost too. The same shape in
any game is the same fault, so the class is closed here, not in Equatle alone.

Rule. For every live game page (each numbered row of .claude/rules/game-roster.md, listed and unlisted), find the named
functions in its inline scripts. A function that calls MaffsLock.newSession() begins a new run (answer-lock.js: "A new run
(Start, Play again)"). It is fine when game_started is sent in its own body or by any function it calls, by name, directly
or further down (the page's own wrapper round mfg counts: any call whose first argument is the literal 'game_started').
Otherwise the function must be judged in scripts/run-start-state.json, with a reason a person wrote: most are not runs
(exitGame goes back to the menu and starts nothing; a Play Again that returns to the start screen starts when Start is
pressed). A function that is neither covered nor judged fails, so a new way of beginning a run has to say so or be
judged; a judged entry whose function is gone, or is now covered, fails too (a stale list hides a fault).

Not a run, by name: exitGame (stage-exit.js's data-leave handler, EXIT-CONTROL), which returns to the menu.

Out of scope, and said so: a newSession() outside any named function (inline handlers and top-level code are not
followed), a start that a shared asset sends for the page (none does: only analytics.js names game_started), and what the
shared layer then does with the event (a start with nothing played in between is renamed game_restarted there, which is
right). The runtime half is tier 3's second-run probe (check-site.py: after a run ends, press the end control, answer, and
the new run must have sent game_started) and verify-equatle.py's two units for the page that showed the fault.
"""
import argparse
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

STATE = os.path.join(HERE, 'run-start-state.json')


def _load_strip_comments():
    spec = importlib.util.spec_from_file_location('check_level_logged', os.path.join(HERE, 'check-level-logged.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.strip_comments


strip_comments = _load_strip_comments()

DEF = re.compile(r'''
    (?:\bfunction\s+(?P<a>[A-Za-z_$][\w$]*)\s*\()                                   # function name(
  | (?:\b(?:const|let|var)\s+(?P<b>[A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?
        (?:function\b[^(]*\(|\([^()]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>))                # const name = function( / (x) => / x =>
  | (?:(?<![\w$.])(?P<c>[A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?function\b[^(]*\()     # name = function(
''', re.X)
# stage-exit.js's data-leave handler (EXIT-CONTROL): it ends the run and returns to the menu, so it starts none. Named, not
# judged one by one, because every EXIT-CONTROL batch adds another.
LEAVES = {'exitGame'}
START = re.compile(r'''\(\s*(['"])game_started\1''')
CALL = re.compile(r'(?<![\w$.])([A-Za-z_$][\w$]*)\s*\(')
NEWSESSION = re.compile(r'MaffsLock\s*\.\s*newSession\s*\(')


def _end_of_body(code, i):
    """Index just past the {...} whose { is the first at or after i (strings skipped); -1 when there is none."""
    k = code.find('{', i)
    if k < 0:
        return -1, -1
    depth, q, j = 0, None, k
    while j < len(code):
        c = code[j]
        if q:
            if c == '\\':
                j += 1
            elif c == q:
                q = None
        elif c in '\'"`':
            q = c
        elif c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return k, j + 1
        j += 1
    return k, -1


def functions(code):
    """{name: [(start, end), ...]}: every named function in the code, with the span of its body."""
    out = {}
    for m in DEF.finditer(code):
        name = m.group('a') or m.group('b') or m.group('c')
        j = m.end()
        if m.group('a') or m.group(0).rstrip().endswith('('):
            depth = 1                       # skip the parameter list the match stopped inside
            while j < len(code) and depth:
                depth += (code[j] == '(') - (code[j] == ')')
                j += 1
        k, e = _end_of_body(code, j)
        if k < 0 or e < 0 or code[j:k].strip() not in ('', '=>'):
            continue                        # an expression-bodied arrow, or no body to read
        out.setdefault(name, []).append((k, e))
    return out


def analyse(src):
    """(candidates, starts): the named functions that call newSession and never reach game_started, and the number of
    game_started calls the page makes."""
    code = strip_comments(bc.extract_inline_scripts(src))
    fns = functions(code)
    body = {n: ' '.join(code[a:b] for a, b in spans) for n, spans in fns.items()}
    own = {n for n, t in body.items() if START.search(t)}
    calls = {n: {c for c in CALL.findall(t) if c in fns and c != n} for n, t in body.items()}

    def reaches(n, seen):
        if n in own:
            return True
        seen.add(n)
        return any(reaches(c, seen) for c in calls[n] if c not in seen)

    begin = sorted(n for n, t in body.items() if NEWSESSION.search(t) and n not in LEAVES)
    return [n for n in begin if not reaches(n, set())], len(START.findall(code))


def load_state():
    with open(STATE, encoding='utf-8') as fh:
        return json.load(fh).get('judged', {})


def scan(pages, judged):
    """(errors, n pages read, n functions judged and still needed)."""
    errors, used, n = [], set(), 0
    for slug, p in pages:
        with open(p, encoding='utf-8', errors='replace') as fh:
            src = fh.read()
        n += 1
        cand, _ = analyse(src)
        mine = judged.get(slug, {})
        for fn in cand:
            if fn in mine:
                used.add((slug, fn))
            else:
                errors.append('%s: %s() calls MaffsLock.newSession() (a new run) and no game_started is sent by it or by anything it '
                              'calls: send the start there (as one function the page already uses, so the first run and every '
                              'later one say it the same way), or judge it in scripts/run-start-state.json with the reason it '
                              'starts no run' % (slug, fn))
    seen = {slug for slug, _ in pages}
    for slug, fns in judged.items():
        for fn in fns:
            if slug in seen and (slug, fn) not in used:
                errors.append('%s: %s() is judged in scripts/run-start-state.json but is no longer a function that begins a run '
                              'with no game_started (gone, renamed, or now sends one): remove the entry' % (slug, fn))
    return errors, n, len(used)


def roster_pages(root):
    _, order = bc.roster_levels()
    return [(s, os.path.join(root, 'games', s, 'index.html')) for s in order
            if os.path.exists(os.path.join(root, 'games', s, 'index.html'))]


def selftest():
    import tempfile
    ok = True

    def case(name, src, judged, expect_err):
        nonlocal ok
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'index.html')
            with open(p, 'w', encoding='utf-8', newline='') as fh:
                fh.write('<!doctype html><html><body><script>\n%s\n</script></body></html>' % src)
            errs, n, _ = scan([('g', p)], judged)
        good = n == 1 and bool(errs) == expect_err
        print('  %-70s %s' % (name, 'ok' if good else 'WRONG (%s)' % errs))
        ok = ok and good

    first = "function initGame(){ mfg('game_started',{game_slug:'g',level:'all'}); }\n"
    old_next = first + "function nextFree(){ MaffsLock.newSession(); G=fresh(); buildGrid(); }\n"
    new_next = first + "function logRunStart(){ mfg('game_started',{game_slug:'g',level:'all'}); }\n" \
        "function nextFree(){ MaffsLock.newSession(); G=fresh(); buildGrid(); logRunStart(); }\n"
    case("PLANT: Next Puzzle begins a run (newSession) and sends no game_started", old_next, {}, True)
    case("PLANT: the start only in the function that opens the page, not the one it calls", old_next
         + "function setFree(){ MaffsLock.newSession(); initGame2(); }\nfunction initGame2(){ buildGrid(); }\n", {'g': {'nextFree': 'x'}}, True)
    case("PLANT: arrow-function run start with no game_started",
         first + "const again = () => { MaffsLock.newSession(); deal(); };\nfunction deal(){}\n", {}, True)
    case("CONTROL: the same function sending the start through a helper passes", new_next, {}, False)
    case("CONTROL: the start sent two calls down passes",
         "function a(){ MaffsLock.newSession(); b(); }\nfunction b(){ c(); }\nfunction c(){ mfg('game_started',{}); }\n", {}, False)
    case("CONTROL: a start sent through the page's own wrapper (ev) passes",
         "function a(){ MaffsLock.newSession(); ev('game_started',{}); }\n", {}, False)
    case("CONTROL: exitGame (the EXIT-CONTROL leave handler) is not a run", old_next.replace('nextFree', 'exitGame'), {}, False)
    case("CONTROL: a judged function passes", old_next.replace('nextFree', 'playAgain'), {'g': {'playAgain': 'back to the start screen'}}, False)
    case("PLANT: a judged entry whose function is gone fails", first, {'g': {'playAgain': 'back to the start screen'}}, True)
    case("PLANT: a judged entry that now sends the start fails (stale)", new_next, {'g': {'nextFree': 'x'}}, True)
    case("CONTROL: braces and quotes in strings do not end a body early",
         "function a(){ var s = '}{ \"'; MaffsLock.newSession(); mfg('game_started',{}); }\n", {}, False)
    case("CONTROL: a commented-out start does not count",
         "function a(){ MaffsLock.newSession(); /* mfg('game_started',{}); */ }\n", {}, True)
    print('RUN-START check self-test: %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--list', action='store_true')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    if args.selftest:
        return selftest()
    judged = load_state()
    pages = roster_pages(ROOT)
    if args.list:
        for slug, fns in sorted(judged.items()):
            for fn, why in sorted(fns.items()):
                print('%-28s %-20s %s' % (slug, fn, why))
        return 0
    errors, n, used = scan(pages, judged)
    for e in errors:
        print('FAIL ' + e)
    if errors:
        return 1
    print('PASS: %d roster pages read; every function that begins a run (MaffsLock.newSession) sends game_started or is judged '
          'not to start one (%d judged, scripts/run-start-state.json)' % (n, used))
    return 0


if __name__ == '__main__':
    sys.exit(main())
