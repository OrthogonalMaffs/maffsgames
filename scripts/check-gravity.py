#!/usr/bin/env python3
"""Does every question that uses the acceleration due to gravity follow SR-37?

    python scripts/check-gravity.py               # CI: the site
    python scripts/check-gravity.py --selftest    # CI: the units and plants below, each caught
    python scripts/check-gravity.py --report      # also list every value found, with its classification

SR-37 (canon 0.3; Jon, 3 Dec 2026; contract GRAVITY-RULE): a question that uses g states its value; A-Level questions
take g = 9.8 m/s² (as the A-Level papers instruct), every other level takes g = 9.81 m/s², and g = 10 is never used.
Before it, four games chose differently (Force Resolver and Curling Friction stated g = 10 twenty times each) and
nothing stopped the next game choosing 10.

Over games/*/index.html, schools/assets/*.js and escape-rooms/*/room.js it fails:
  (a) TEN: a g of 10 stated anywhere: "g = 10", "g=10", "(g = 10)", "g: 10", "g ≈ 10", "g as 10", "g (10 m/s²)"; and
      10 m/s² (or "a = 10", "a: -10") given beside a falling, dropped, thrown or projected body (within WINDOW
      characters). A line of code that only looks like one goes on ALLOW with its reason;
  (b) LEVEL, in the four mechanics games whose banks are kept by level (BANKS): any g stated in a level's bank
      ("g = 9.8"; in SUVAT Selector also "a = −9.8" and "a:-9.8") that is not that level's value. Whether each key
      follows from the stated value is each game's own verifier's job (scripts/verify-<slug>.py solves every item
      with the g it states); a g stated in one of these pages outside its banks is unclassified;
  (c) UNCLASSIFIED: everywhere else, a bare 9.8 or 9.81 that CLASSIFIED does not name. Each entry is a file, a
      phrase that stands within WINDOW characters of the number, what it is ("gravity:<level>": a question that uses
      g, checked against SR-37 for that level; "other": not a question's g) and the reason. A new game that writes
      9.8 or 9.81 is therefore classified in the PR that adds it;
  (d) STALE: a CLASSIFIED or ALLOW entry that matches nothing (the list only ever describes the site as it is).

Stdlib only; under a second. The self-test runs units on small texts and plants on the real pages through
scripts/plant_common.py (a stale plant fails).
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import plant_common as pc  # noqa: E402

SR37 = {'alevel': '9.8'}          # every other level: 9.81
OTHER_LEVELS = '9.81'
WINDOW = 160
GLOBS = ('games/*/index.html', 'schools/assets/*.js', 'escape-rooms/*/room.js')


def g_for(level):
    return SR37.get(level, OTHER_LEVELS)


# The four games that keep a bank per level: (level, where its bank starts, where it ends)
OBJ = [('alevel', r'\nalevel:\[', r'\n\],?\n'), ('level4', r'\nlevel4:\[', r'\n\],?\n')]
BANKS = {
    'games/force-resolver/index.html': OBJ,
    'games/curling-friction/index.html': OBJ,
    'games/moments-master/index.html': OBJ,
    'games/suvat/index.html': [('level4', r'const QUESTIONS_LEVEL4 = \[', r'\n\];'),
                               ('alevel', r'const QUESTIONS_ALEVEL = \[', r'\n\];')],
}

NUM = r'(\d+(?:\.\d+)?)'
G_STATED = re.compile(r'\bg\s*(?:=|≈|\\approx|:)\s*' + NUM)
# SUVAT Selector states the vertical acceleration: "a = −9.8" in a scenario, a:-9.8 in its known values
A_STATED = re.compile(r'\ba\s*[=:]\s*[−-]?\s*(9\.8\d*)(?![\d])')
BARE = re.compile(r'(?<![\d.])(9\.81?)(?![\d])')

TEN = re.compile(r'\bg\s*(?:=|≈|\\approx|:|\(|as|is|of)\s*\(?\s*10(?!\d|\.\d)')
TEN_UNIT = re.compile(r'(?<![\d.])10\s*(?:m/s²|m/s\^2|m\s?s⁻²|ms⁻²|m s\^\{?-2\}?|N/kg)|\ba\s*[=:]\s*[−-]?\s*10(?!\d|\.\d)')
FALLING = re.compile(r'\b(falls?|falling|fell|dropped|drops|thrown|throws|projected|free[- ]?fall|gravity|gravitational)\b',
                     re.I)

# Every 9.8 or 9.81 outside the four games' banks: (file, a phrase within WINDOW characters of it, kind, reason)
CLASSIFIED = [
    ('games/its-all-greek-to-me/index.html', 'Take g = 9.81', 'gravity:level4',
     'the pressure questions: one content for L3, L4 and A-Level, 9.81 as the contract gives it, stated in the question'),
    ('games/its-all-greek-to-me/index.html', '\\\\times 9.81', 'gravity:level4',
     'the same g in the substitution lines of those questions and the worked example'),
    ('games/suvat/index.html', 'Gravity alone', 'gravity:alevel',
     'the "Does SUVAT apply?" practice round (A-Level only): free fall, stated as 9.8'),
    ('games/estimation-golf/index.html', 'An object falls from rest', 'gravity:level4',
     'the Level 4 bank\'s falling object, v = gt'),
    ('games/estimation-golf/index.html', 'v = u + at = 0 + 9.81', 'gravity:level4',
     'the reason shown after that item\'s swing, the same g'),
    ('games/estimation-golf/index.html', '9.8% of 250', 'other', 'a percentage in an estimate, not g'),
    ('games/estimation-golf/index.html', '9.8 cm and height', 'other', 'a triangle\'s base, its question, not g'),
    ('games/fermi-lab/index.html', 'Q = P/(\\u03c1g\\u03b7h)', 'gravity:level4',
     'the Level 4 bank\'s hydroelectric dam: its answer note'),
    ('games/higher-power/index.html', 'Pi squared is approximately 9.87', 'other',
     'a fact line on the pi-squared card, naming g as a constant; no question uses it'),
    ('games/higher-power/index.html', 'razor_02', 'other',
     'a constants card (g, about 9.81) compared with pi squared in a pair every level can meet: a constant\'s value, '
     'not a question that takes g; the comparison is the same at 9.8. Reported to Jon in GRAVITY-RULE\'s PR'),
    ('games/integration-duel/index.html', "{rule:'Kinematics', q:'\\\\int 9.", 'gravity:level4',
     'the Level 4 bank\'s constant acceleration under the rule "Kinematics": g, integrated to a velocity (the item, '
     'its answer, its three wrong options and its explanation)'),
    ('games/core-maths-paper2a/index.html', 'Margin = 1.96', 'other', 'a margin of error, 1.96 x 5'),
    ('games/estimation-engine/index.html', '"nums": ["287", "9.8"]', 'other', '9.8 gallons of fuel, twice in one item'),
    ('games/some-thingies/index.html', 'path class="', 'other', 'SVG path coordinates'),
    ('games/who-ate-all-the-pies/index.html', 'contract PIES-LOOK', 'other', 'a colour contrast ratio, 9.81:1'),
]

# Code that reads like "g = 10" and is not a statement of gravity: (file, phrase within WINDOW characters, reason)
ALLOW = []


def files():
    out = []
    for g in GLOBS:
        out += sorted(glob.glob(os.path.join(ROOT, g)))
    return [os.path.relpath(p, ROOT).replace(os.sep, '/') for p in out]


def line_of(src, pos):
    return src.count('\n', 0, pos) + 1


def near(src, start, end):
    return src[max(0, start - WINDOW):end + WINDOW]


def blocks(name, src, fails):
    """[(level, start, end)] for a game in BANKS; a bank that cannot be found fails (never skipped)."""
    out = []
    for level, a, b in BANKS[name]:
        m = re.search(a, src)
        e = re.search(b, src[m.end():]) if m else None
        if not m or not e:
            fails.append(('BANKS', '%s: the %s bank was not found (BANKS in scripts/check-gravity.py names where it '
                                   'starts and ends)' % (name, level)))
            continue
        out.append((level, m.end(), m.end() + e.start()))
    return out


def check(sources, classified=None, allow=None, report=None):
    """sources: {relative path: text}. Returns [(kind, message)]."""
    classified = CLASSIFIED if classified is None else classified
    allow = ALLOW if allow is None else allow
    fails = []
    used_c, used_a = set(), set()

    def allowed(name, src, m):
        for n, (f, phrase, _why) in enumerate(allow):
            if f == name and phrase in near(src, m.start(), m.end()):
                used_a.add(n)
                return True
        return False

    for name in sorted(sources):
        src = sources[name]
        # (a) a g of 10
        for m in TEN.finditer(src):
            if not allowed(name, src, m):
                fails.append(('TEN', '%s:%d: g of 10 (%r). SR-37: A-Level takes g = 9.8, every other level 9.81, never '
                                     '10' % (name, line_of(src, m.start()), src[max(0, m.start() - 30):m.end() + 12])))
        for m in TEN_UNIT.finditer(src):
            ctx = near(src, m.start(), m.end())
            if FALLING.search(ctx) and not allowed(name, src, m):
                fails.append(('TEN', '%s:%d: %r beside a falling, thrown or projected body: gravity taken as 10. SR-37: '
                                     'A-Level takes g = 9.8, every other level 9.81, never 10'
                              % (name, line_of(src, m.start()), m.group(0))))
        bl = blocks(name, src, fails) if name in BANKS else []
        inside = lambda pos: next((lv for lv, a, b in bl if a <= pos < b), None)   # noqa: E731
        # (b) the four games: a stated g that is not its level's
        if name in BANKS:
            stated = [(m, m.group(1)) for m in G_STATED.finditer(src)]
            if name == 'games/suvat/index.html':
                stated += [(m, m.group(1)) for m in A_STATED.finditer(src)]
            for m, val in stated:
                lv = inside(m.start())
                if report is not None:
                    report.append('%s:%d: %s states %s' % (name, line_of(src, m.start()), lv or 'outside the banks', val))
                if lv is not None and val != g_for(lv):
                    fails.append(('LEVEL', '%s:%d: a %s item states g as %s; SR-37 gives %s at this level (A-Level 9.8, '
                                           'every other level 9.81, never 10)'
                                  % (name, line_of(src, m.start()), lv, val, g_for(lv))))
        # (c) every other 9.8 or 9.81 is classified
        for m in BARE.finditer(src):
            if inside(m.start()) is not None:
                continue          # a bank's own figures: its verifier recomputes each from the g the item states
            hit = next((n for n, (f, phrase, kind, _w) in enumerate(classified)
                        if f == name and phrase in near(src, m.start(), m.end())), None)
            if hit is None:
                fails.append(('UNCLASSIFIED', '%s:%d: %s (%r) is not classified. If a question uses it as g, SR-37 '
                                              'applies (A-Level 9.8, every other level 9.81): add it to CLASSIFIED in '
                                              'scripts/check-gravity.py as "gravity:<level>"; if it is not g, as '
                                              '"other" with the reason'
                              % (name, line_of(src, m.start()), m.group(1),
                                 src[max(0, m.start() - 40):m.end() + 20].replace('\n', ' '))))
                continue
            used_c.add(hit)
            kind = classified[hit][2]
            if report is not None:
                report.append('%s:%d: %s, %s (%s)' % (name, line_of(src, m.start()), m.group(1), kind, classified[hit][3]))
            if kind.startswith('gravity:') and m.group(1) != g_for(kind.split(':', 1)[1]):
                fails.append(('LEVEL', '%s:%d: a %s question takes g as %s; SR-37 gives %s at this level'
                              % (name, line_of(src, m.start()), kind.split(':', 1)[1], m.group(1),
                                 g_for(kind.split(':', 1)[1]))))
    # (d) the lists describe the site as it is
    for n, (f, phrase, kind, _w) in enumerate(classified):
        if f in sources and n not in used_c:
            fails.append(('STALE', 'CLASSIFIED: %s, %r matches no 9.8 or 9.81 now: remove the entry' % (f, phrase)))
        if kind != 'other' and not re.fullmatch(r'gravity:[a-z0-9]+', kind):
            fails.append(('STALE', 'CLASSIFIED: %s, %r: kind %r is neither "other" nor "gravity:<level>"' % (f, phrase, kind)))
    for n, (f, phrase, _w) in enumerate(allow):
        if f in sources and n not in used_a:
            fails.append(('STALE', 'ALLOW: %s, %r matches no "g of 10" now: remove the entry' % (f, phrase)))
    return fails


def load():
    return {name: open(os.path.join(ROOT, name), encoding='utf-8').read() for name in files()}


# ------------------------------------------------------------------ self-test
UNIT = 'games/unit-test/index.html'
# (what, text, the kind that must be reported, or None for a text that must pass)
UNITS = [
    ('g = 10', "{ctx:'A 5 kg lamp hangs from a cable. g = 10.'}", 'TEN'),
    ('g=10', '"A stone is dropped and falls for 3 seconds (g=10). Find the distance."', 'TEN'),
    ('(g = 10)', "'Find the weight of a 4 kg mass (g = 10).'", 'TEN'),
    ('g: 10', "{mass: 4, g: 10, answer: 40}", 'TEN'),
    ('g ≈ 10', "'Take g ≈ 10 m/s².'", 'TEN'),
    ('Take g as 10', "'Take g as 10 m/s².'", 'TEN'),
    ('thrown, decelerates at 10 m/s²', '"A ball is thrown upward at 15 m/s and decelerates at 10 m/s²."', 'TEN'),
    ('dropped, a: 10', '{scenario:"A stone is dropped from rest.", known:{u:0,a:10,t:3}}', 'TEN'),
    ('projected, a = −10', '"A ball is projected at 20 m/s (vertical: a = −10)."', 'TEN'),
    ('a car at 10 m/s² (no falling body)', '"A car moves from 10 m/s to 30 m/s over 40 m. a=10 m/s²"', None),
    ('g = 100, g = 10.5 and log = 10', "'g = 100' 'g = 10.5' 'log = 10' 'avg: 10'", None),
    ('g = 10 at the end of a sentence', "'A box is pushed across a rough floor. g = 10. Find the friction.'", 'TEN'),
    ('an unclassified 9.81', "'A crate of mass 4 kg; take 9.81 for the field strength.'", 'UNCLASSIFIED'),
    ('an unclassified g = 9.8', "'A stone falls from rest. g = 9.8.'", 'UNCLASSIFIED'),
    ('19.8, 9.87 and 9.812 (not 9.8 or 9.81)', "'19.8' '9.87' '9.812' '0.9.8'", None),
]


def selftest():
    ok = True

    def show(what, hits, want):
        nonlocal ok
        if want is None:
            good = not hits
            print('  self-test %-46s %s' % (what, 'allowed' if good else '*** FAILS: %s ***' % hits[0][1][:110]))
        else:
            good = pc.is_caught([h for h in hits if h[0] == want])
            print('  self-test %-46s %s' % (what, ('caught: ' + [h for h in hits if h[0] == want][0][1][:110])
                                            if good else '*** MISSED ***'))
        ok = ok and good

    for what, text, want in UNITS:
        show(what, check({UNIT: text}, classified=[], allow=[]), want)
    # a non-gravity 9.81 is allowed when classified, with its reason; the same list goes stale when the text goes
    cls = [(UNIT, 'contrast', 'other', 'a contrast ratio')]
    show('a classified non-gravity 9.81', check({UNIT: "/* contrast 9.81:1 on white */"}, classified=cls, allow=[]), None)
    show('a classified entry that matches nothing', check({UNIT: "/* nothing */"}, classified=cls, allow=[]), 'STALE')
    show('a classified gravity:level4 at 9.81',
         check({UNIT: "'falls from rest (g = 9.81)'"}, classified=[(UNIT, 'falls from rest', 'gravity:level4', 'x')], allow=[]), None)
    show('a classified gravity:alevel at 9.81',
         check({UNIT: "'falls from rest (g = 9.81)'"}, classified=[(UNIT, 'falls from rest', 'gravity:alevel', 'x')], allow=[]), 'LEVEL')
    show('code allowed as not gravity', check({UNIT: "var colour = {r: 4, g: 10, b: 2};"}, classified=[],
                                              allow=[(UNIT, 'var colour', 'an rgb triple')]), None)
    # plants on the real pages (stale plants fail)
    real = load()
    clean = check(real)
    if clean:
        ok = False
        print('  self-test the site as it is                    *** FAILS: %s ***' % clean[0][1][:120])
    plants = [
        ('Force Resolver: an A-Level item at 9.81', 'games/force-resolver/index.html',
         'A 5 kg lamp hangs from a ceiling by a single cable. g = 9.8.', 'A 5 kg lamp hangs from a ceiling by a single cable. g = 9.81.', 'LEVEL'),
        ('Force Resolver: a Level 4 item at 9.8', 'games/force-resolver/index.html',
         'A body of mass 80 kg on a slope of 15°. g = 9.81.', 'A body of mass 80 kg on a slope of 15°. g = 9.8.', 'LEVEL'),
        ('Curling Friction: a Level 4 item at 9.8', 'games/curling-friction/index.html',
         'The friction force is 12.5 N. g = 9.81.', 'The friction force is 12.5 N. g = 9.8.', 'LEVEL'),
        ('Moments Master: the A-Level seesaw at 9.81', 'games/moments-master/index.html',
         'on the other side. g = 9.8.', 'on the other side. g = 9.81.', 'LEVEL'),
        ('SUVAT Selector: a Level 4 item at 9.8', 'games/suvat/index.html',
         'falls for 3 seconds. Take g = 9.81 m/s².', 'falls for 3 seconds. Take g = 9.8 m/s².', 'LEVEL'),
        ('SUVAT Selector: an A-Level known a of 9.81', 'games/suvat/index.html',
         'known:{u:0,a:-9.8,s:-45}', 'known:{u:0,a:-9.81,s:-45}', 'LEVEL'),
        ('SUVAT Selector: g=10 put back', 'games/suvat/index.html',
         'falls for 3 seconds. Take g = 9.81 m/s².', 'falls for 3 seconds (g=10).', 'TEN'),
        ('Curling Friction: g = 10 put back', 'games/curling-friction/index.html',
         'A stone at 6 m/s. μ = 0.04. g = 9.8.', 'A stone at 6 m/s. μ = 0.04. g = 10.', 'TEN'),
        ('Estimation Golf: the Level 4 item at 9.8', 'games/estimation-golf/index.html',
         'after 3 seconds (g = 9.81 m/s²)', 'after 3 seconds (g = 9.8 m/s²)', 'LEVEL'),
        ('Integration Duel: the Level 4 item at 9.8', 'games/integration-duel/index.html',
         "q:'\\\\int 9.81\\\\,dt', correct:'9.81t + c'", "q:'\\\\int 9.8\\\\,dt', correct:'9.8t + c'", 'LEVEL'),
        ('a shared asset stating g = 10', 'schools/assets/level.js', None, "\n// a stone falls: take g = 10\n", 'TEN'),
    ]
    for what, name, old, new, want in plants:
        try:
            if name not in real:
                raise pc.StalePlant(what, '%s is not on the site' % name)
            src = real[name] + new if old is None else pc.apply_plant(real[name], old, new, name=what)
        except pc.StalePlant as e:
            ok = False
            print('  %s' % e)
            continue
        hits = [h for h in check(dict(real, **{name: src})) if h[1].startswith(name)]
        show(what, hits, want)
    print('PASS' if ok else 'FAILED')
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--report', action='store_true', help='also list every value found, with its classification')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    if args.selftest:
        return selftest()
    report = [] if args.report else None
    sources = load()
    fails = check(sources, report=report)
    for line in report or []:
        print('  ' + line)
    for kind, msg in fails:
        print('FAIL  [%s] %s' % (kind, msg))
    print('check-gravity: %d files; SR-37 (A-Level g = 9.8, every other level 9.81, never 10): %s'
          % (len(sources), 'FAILED (%d)' % len(fails) if fails else 'PASS'))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
