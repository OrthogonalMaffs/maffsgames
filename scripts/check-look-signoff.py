#!/usr/bin/env python3
# ci-line: Look sign-off (listed games require Jon's approval; planted faults) | --selftest && --check
# ci-deps: .claude/rules/game-roster.md
"""LOOK-STAGE, Jon, 2 Nov 2026: visual approval is recorded in the roster.

A listed game without "Look signed off by Jon, ..." in its Description fails. Its
shrink-only warn list (seeded with who-ate-all-the-pies) emptied when Pies was signed
off and was deleted with its warn code (contract WARN-LISTS, 9 Dec 2026). No game
files are read or changed.
"""
import argparse
import datetime
from pathlib import Path
import re

import plant_common as pc

ROOT = Path(__file__).resolve().parent.parent
ROSTER = '.claude/rules/game-roster.md'
ROW = re.compile(r'^\|\s*\d+\s*\|[^|]*\|\s*`([a-z0-9-]+)`\s*\|')
SIGNOFF = re.compile(r'(?<!\S)Look signed off by Jon, (pre-2 Nov, grandfathered|\d{4}-\d{2}-\d{2})\.(?: |$)')


def analyse(roster):
    errors = []
    section = None
    listed, seen = set(), set()
    for line in roster.splitlines():
        if line.startswith('## '):
            section = line[3:]
        match = ROW.match(line)
        if not match:
            continue
        slug = match[1]
        if slug in seen:
            errors.append(f'{slug}: duplicate roster row')
        seen.add(slug)
        if section is None:
            errors.append(f'{slug}: game row outside a roster section')
            continue
        if section.startswith(('Unlisted', 'Withdrawn')):
            continue
        listed.add(slug)
        # Approval belongs to this game's description, never another row or cell.
        cells = line.split('|')
        approval = SIGNOFF.search(cells[6].strip()) if len(cells) == 9 else None
        if approval and approval[1] != 'pre-2 Nov, grandfathered':
            try:
                datetime.date.fromisoformat(approval[1])
            except ValueError:
                approval = None
        if not approval:
            errors.append(f'{slug}: listed without look sign-off by Jon')
    if not listed:
        errors.append('no listed game rows found; roster parsing is blind')
    return errors, len(listed)


def selftest():
    good = '## GCSE Games (1)\n| 1 | Test | `test-game` | GCSE | Algebra | Look signed off by Jon, 2026-11-02. | optional |\n'
    missing = pc.apply_plant(good, 'Look signed off by Jon, 2026-11-02.', 'Pending.', name='missing approval')
    cases = [
        ('signed-off game passes', good, None),
        ('listed game without sign-off fails', missing, 'listed without'),
        ('unlisted game needs no sign-off', good + missing.replace('## GCSE Games (1)', '## Unlisted (1)').replace('`test-game`', '`unlisted-game`'),
         None),
    ]
    failed = 0
    for name, source, expected in cases:
        errors, _ = analyse(source)
        ok = (pc.is_caught([e for e in errors if expected in e]) if expected else not errors)
        print(f'{"PASS" if ok else "FAIL"}: {name}')
        failed += not ok
    print(f'Look sign-off selftest: {len(cases) - failed}/{len(cases)} passed')
    return bool(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--selftest', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    try:
        errors, count = analyse((ROOT / ROSTER).read_text(encoding='utf-8'))
    except OSError as exc:
        print(f'FAIL: cannot check look sign-offs: {exc}')
        return 1
    for error in errors:
        print(f'FAIL: {error}')
    print(f'Look sign-off: {count} listed games, {len(errors)} failures')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
