#!/usr/bin/env python3
# ci-line: Level table (scripts/roster-levels.json "levels" is the one table of site levels; the runtime copies that cannot read it, firebase-leaderboard.js LEVEL_NAMES and the leaderboard hub's pill list, must name every table level the same way; two plants) | --selftest && --check
# ci-deps: scripts/roster-levels.json schools/assets/firebase-leaderboard.js leaderboards/index.html
"""The site's levels are kept in ONE table, scripts/roster-levels.json "levels" (MN-CORE, LEVELS-ONE-TABLE, 16 Dec 2026).

The Python copies read it. Two runtime copies cannot (they are browser JavaScript), so this check reads them as text and
fails when either has drifted from the table:

  schools/assets/firebase-leaderboard.js  LEVEL_NAMES: every table level (and the alias) is a key with the table's label.
                                          Its other keys (board keys such as q20) are ignored. LEVEL_LABELS (the frozen
                                          history, "as it stood when levelKey was added") is NOT read.
  leaderboards/index.html                 allLevels, the hub's level pills: every pill is a table level (or 'all'), and every
                                          table level with no pill is listed in PILLS_NOT_SHOWN with its reason, so a level
                                          cannot go missing by accident.

    python scripts/check-level-table.py --check
    python scripts/check-level-table.py --selftest      # a planted missing key and a planted wrong label are both caught
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLE = os.path.join(ROOT, 'scripts', 'roster-levels.json')
FIREBASE = os.path.join(ROOT, 'schools', 'assets', 'firebase-leaderboard.js')
HUB = os.path.join(ROOT, 'leaderboards', 'index.html')

# Table levels the hub has no pill for, and why. A level that is in the table but in neither allLevels nor here fails.
PILLS_NOT_SHOWN = {
    'alevel2': 'no pill today (A-Level Year 2 games also carry alevel); a pill is the hub\'s choice, not a drift',
    'level3': 'no pill today (Level 3 has its own boards on the games); a pill is the hub\'s choice, not a drift',
    'l4': "alias of level4: the pill is 'level4'",
    'reception': 'no pill until the first listed game of the strand (Jon\'s call at listing, MN-CORE)',
    'year1': 'no pill until the first listed game of the strand (Jon\'s call at listing, MN-CORE)',
    'year2': 'no pill until the first listed game of the strand (Jon\'s call at listing, MN-CORE)',
}


def read(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


def load_table():
    with open(TABLE, encoding='utf-8') as fh:
        return json.load(fh)['levels']


def level_names(js):
    """{key: label} from the LEVEL_NAMES object literal of firebase-leaderboard.js."""
    i = js.find('var LEVEL_NAMES = {')
    if i < 0:
        return None
    j = js.find('};', i)
    body = js[i:j]
    body = re.sub(r'//[^\n]*', '', body)
    return dict(re.findall(r"'([A-Za-z0-9_-]+)'\s*:\s*'([^']*)'", body))


def pills(html):
    m = re.search(r'var allLevels = \[([^\]]*)\]', html)
    return re.findall(r"'([^']+)'", m.group(1)) if m else None


def check(table, js, html):
    errs = []
    names = level_names(js)
    if names is None:
        errs.append('firebase-leaderboard.js: no LEVEL_NAMES object found')
    else:
        for key, row in table.items():
            if key not in names:
                errs.append("firebase-leaderboard.js LEVEL_NAMES has no %r (the table's %r)" % (key, row['label']))
            elif names[key] != row['label']:
                errs.append("firebase-leaderboard.js LEVEL_NAMES names %r %r, the table says %r" % (key, names[key], row['label']))
    shown = pills(html)
    if shown is None:
        errs.append('leaderboards/index.html: no allLevels list found')
    else:
        for p in shown:
            if p != 'all' and p not in table:
                errs.append("leaderboards/index.html allLevels has %r, which is not a table level" % p)
        for key in table:
            if key not in shown and key not in PILLS_NOT_SHOWN:
                errs.append("leaderboards/index.html allLevels has no pill for the table level %r, and PILLS_NOT_SHOWN does not say why" % key)
        for key in PILLS_NOT_SHOWN:
            if key not in table:
                errs.append('PILLS_NOT_SHOWN lists %r, which is not a table level' % key)
            elif key in shown:
                errs.append('PILLS_NOT_SHOWN lists %r but the hub shows a pill for it: take it off the list' % key)
    return errs


def selftest():
    table, js, html = load_table(), read(FIREBASE), read(HUB)
    ok = True
    base = check(table, js, html)
    if base:
        print('FAIL  self-test: the real files already fail:', base[0])
        return False
    # a planted missing key: 'further' removed from LEVEL_NAMES
    bad = js.replace("'further':'Further',", '', 1)
    f1 = check(table, bad, html)
    print('  planted missing key: %s' % ('caught: ' + f1[0] if f1 else 'NOT CAUGHT'))
    ok = ok and bool(f1) and "has no 'further'" in f1[0]
    # a planted wrong label: 'core' named differently
    bad = js.replace("'core':'Core Maths'", "'core':'Core'", 1)
    f2 = check(table, bad, html)
    print('  planted wrong label: %s' % ('caught: ' + f2[0] if f2 else 'NOT CAUGHT'))
    ok = ok and bool(f2) and "names 'core'" in f2[0]
    # a planted level in the table that no copy has
    t2 = dict(table)
    t2['zzz'] = {'label': 'Zzz', 'order': 99, 'palette': 'light'}
    f3 = check(t2, js, html)
    print('  planted table level in no copy: %s' % ('caught: ' + f3[0] if f3 else 'NOT CAUGHT'))
    ok = ok and bool(f3)
    print('PASS: planted faults caught' if ok else 'FAIL: a planted fault was not caught')
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return 0 if selftest() else 1
    errs = check(load_table(), read(FIREBASE), read(HUB))
    for e in errs:
        print('FAIL  ' + e)
    if errs:
        print('FAILED')
        return 1
    print('PASS: every table level is named the same way in firebase-leaderboard.js LEVEL_NAMES and the hub (%d levels, %d without a pill)'
          % (len(load_table()), len(PILLS_NOT_SHOWN)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
