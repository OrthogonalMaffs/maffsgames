#!/usr/bin/env python3
# ci-line: Warn lists (an empty warn list under scripts/ fails: it and its check's warn code go in the pull request that empties it; one shrink-only exemption, failed when stale; planted faults) | --selftest && --check
# ci-deps: scripts/*warn*.json
"""WARN-LISTS (Jon, 9 Dec 2026; canon 7.8.4): an empty warn list is removed.

A new check warns first through a shrink-only list of what does not pass yet (canon 7.8.4). Once the list is empty it can
never gain an entry, so the list and its check's warn code are dead: the pull request that removes the last entry deletes
both. This check reads every scripts/*warn*.json and fails one with no entries.

Entries are found by the file's own shape: a top-level list, or an object with exactly one of the keys "pages", "entries"
or "per-line" holding a list or an object, every other key a string (a note, such as ci-warn-list.json's "about"). Any
other shape, or a file that is not JSON, fails closed: this check cannot tell whether it is empty.

EXEMPT names the lists that may be empty for now, each with its reason. It is shrink-only against the pull request's own
base, as a warn list is (adding an exemption fails), and an exemption whose file is gone, or holds entries again, fails as
stale. Its one entry is the Gate's per-line list, whose removal is Gate-file work (todo row WARN-LIST-CI); once that row is
done EXEMPT is empty and, by this rule, goes with its code.

  python scripts/check-warn-lists.py --check      every warn list under scripts/
  python scripts/check-warn-lists.py --selftest   planted faults: an empty list, an empty "pages", an unknown shape, a stale
                                                  exemption, a new exemption; a list with entries and the exempt file pass
"""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess
import sys

import plant_common as pc

ROOT = Path(__file__).resolve().parent.parent
SELF = 'scripts/check-warn-lists.py'
PATTERN = 'scripts/*warn*.json'
ENTRY_KEYS = ('pages', 'entries', 'per-line')
EXEMPT = {
    'scripts/ci-warn-list.json': "the Gate's per-line list; removal is todo row WARN-LIST-CI",
}
RULE = 'an empty warn list is dead: delete it and its check\'s warn code in the pull request that empties it (canon §7.8.4)'


def entries(text):
    """The list's entries (a list or a dict), or raise ValueError naming why the shape is not known."""
    data = json.loads(text)
    if isinstance(data, list):
        return data
    if not isinstance(data, dict):
        raise ValueError('top level is %s, not a list or an object' % type(data).__name__)
    keys = [k for k in ENTRY_KEYS if k in data]
    if len(keys) != 1:
        raise ValueError('expected exactly one of %s, found %s' % (', '.join('"%s"' % k for k in ENTRY_KEYS), keys or 'none'))
    held = data[keys[0]]
    if not isinstance(held, (list, dict)):
        raise ValueError('"%s" holds %s, not a list or an object' % (keys[0], type(held).__name__))
    notes = [k for k in data if k != keys[0] and not isinstance(data[k], str)]
    if notes:
        raise ValueError('keys other than "%s" must be strings (notes): %s' % (keys[0], notes))
    return held


def analyse(files, exempt, base_exempt):
    """files: {path: text} for every scripts/*warn*.json. exempt: this script's EXEMPT; base_exempt: EXEMPT on the base.
    Returns (errors, lines describing each list)."""
    errors, seen = [], []
    for path in sorted(set(exempt) - set(base_exempt)):
        errors.append('%s: adding an exemption fails; EXEMPT is shrink-only (canon §7.8.4)' % path)
    for path in sorted(files):
        try:
            held = entries(files[path])
        except ValueError as exc:  # json.JSONDecodeError is a ValueError
            errors.append('%s: unknown warn-list shape, failed closed: %s' % (path, exc))
            continue
        seen.append('%s: %d entr%s%s' % (path, len(held), 'y' if len(held) == 1 else 'ies', ' (exempt)' if path in exempt else ''))
        if path in exempt:
            if held:
                errors.append('%s: holds entries again; remove its stale exemption' % path)
        elif not held:
            errors.append('%s: %s' % (path, RULE))
    for path in sorted(set(exempt) - set(files)):
        errors.append('%s: no such warn list; remove its stale exemption' % path)
    return errors, seen


def exempt_of(source):
    """EXEMPT's keys as a version of this script defines them (a literal dict, read without running the script)."""
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'EXEMPT' for t in node.targets):
            value = ast.literal_eval(node.value)
            if not isinstance(value, dict):
                raise ValueError('EXEMPT is not a dict')
            return set(value)
    raise ValueError('no EXEMPT in %s' % SELF)


def base_exempt(root=ROOT, env=None):
    """EXEMPT on the pull request's own base (fail closed); outside a pull request, on the merge base with main. Before
    this script existed on the base: its first EXEMPT, the one entry the contract allows."""
    env = os.environ if env is None else env
    if env.get('GITHUB_EVENT_NAME') == 'pull_request':
        event = json.loads(Path(env['GITHUB_EVENT_PATH']).read_text(encoding='utf-8'))
        base = event['pull_request']['base']['sha']
    else:
        base = subprocess.run(['git', 'merge-base', 'origin/main', 'HEAD'], cwd=root,
                              capture_output=True, text=True, check=True).stdout.strip()
    if subprocess.run(['git', 'cat-file', '-e', '%s^{commit}' % base], cwd=root, capture_output=True).returncode:
        subprocess.run(['git', 'fetch', '--no-tags', '--depth=1', 'origin', base], cwd=root,
                       capture_output=True, text=True, check=True)
    if not subprocess.run(['git', 'ls-tree', '--name-only', base, '--', SELF], cwd=root,
                          capture_output=True, text=True, check=True).stdout.strip():
        return {'scripts/ci-warn-list.json'}
    return exempt_of(subprocess.run(['git', 'show', '%s:%s' % (base, SELF)], cwd=root, capture_output=True, text=True,
                                    encoding='utf-8', check=True).stdout)


def warn_lists(root=ROOT):
    return {p.relative_to(root).as_posix(): p.read_text(encoding='utf-8') for p in sorted(root.glob(PATTERN))}


# ---------------------------------------------------------------- self-test
LISTED = '["games/listed-game/index.html"]\n'
PAGES = '{\n  "pages": {\n    "games/listed-game/index.html": "its reason"\n  }\n}\n'
CI = '{\n  "about": "the Gate\'s per-line list",\n  "seeded-from": "a run",\n  "per-line": []\n}\n'
A, B, X = 'scripts/a-warn.json', 'scripts/b-warn.json', 'scripts/ci-warn-list.json'


def drop(files, path, name):
    """files without path: a plant that must remove a file that is there."""
    if path not in files:
        raise pc.StalePlant(name, '%s is not in the fixture' % path)
    return {k: v for k, v in files.items() if k != path}


def selftest():
    source = (ROOT / SELF).read_text(encoding='utf-8')
    real = exempt_of(source)
    good = {A: LISTED, B: PAGES, X: CI}
    added = exempt_of(pc.apply_plant(source, "EXEMPT = {\n", "EXEMPT = {\n    'scripts/new-warn.json': 'a reason',\n",
                                     name='a new exemption'))
    cases = [  # (name, files, exempt, base exempt, expected error text or None)
        ('a list with entries, and a "pages" object with entries, pass; the exempt file empty passes', good, real, real, None),
        ('PLANT: an empty top-level list fails', {**good, A: pc.apply_plant(LISTED, '"games/listed-game/index.html"', '',
                                                                           name='an empty top-level list')},
         real, real, 'an empty warn list is dead'),
        ('PLANT: an empty "pages" object fails', {**good, B: pc.apply_re_plant(PAGES, r'\{\n    "games[^}]*\}', '{}',
                                                                             name='an empty "pages"')},
         real, real, 'an empty warn list is dead'),
        ('PLANT: an unknown shape fails closed', {**good, B: pc.apply_plant(PAGES, '"pages"', '"items"', name='an unknown key')},
         real, real, 'unknown warn-list shape'),
        ('PLANT: a list that is not JSON fails closed', {**good, A: pc.apply_plant(LISTED, ']', '', name='broken JSON')},
         real, real, 'unknown warn-list shape'),
        ('PLANT: a stale exemption (its file gone) fails', drop(good, X, 'the exempt file deleted'),
         real, real, 'no such warn list'),
        ('PLANT: a stale exemption (its file holds entries again) fails',
         {**good, X: pc.apply_plant(CI, '"per-line": []', '"per-line": ["a line"]', name='an entry back')},
         real, real, 'holds entries again'),
        ('PLANT: a new exemption fails against the base', good, added, real, 'shrink-only'),
    ]
    failed = 0
    for name, files, exempt, base, expected in cases:
        errors, _ = analyse(files, exempt, base)
        ok = pc.is_caught([e for e in errors if expected in e]) if expected else not errors
        print('%s: %s%s' % ('PASS' if ok else 'FAIL', name, '' if ok else ' (errors %s)' % (errors,)))
        failed += not ok
    ok = real == set(EXEMPT) == {X}
    print('%s: EXEMPT read from the source is the one entry the contract allows' % ('PASS' if ok else 'FAIL'))
    failed += not ok
    print('Warn lists selftest: %d/%d passed' % (len(cases) + 1 - failed, len(cases) + 1))
    return bool(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--selftest', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    if args.selftest:
        return selftest()
    try:
        files = warn_lists()
        errors, seen = analyse(files, EXEMPT, base_exempt())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        print('FAIL: cannot check the warn lists: %s' % exc)
        return 1
    for line in seen:
        print(line)
    for e in errors:
        print('FAIL: %s' % e)
    print('Warn lists: %d read, %d exempt, %d failures' % (len(files), len(EXEMPT), len(errors)))
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
