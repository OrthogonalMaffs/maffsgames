#!/usr/bin/env python3
# ci-line: Unlisted games tracked (every game in the roster's Unlisted section has a todo row; planted faults) | --selftest && --check
# ci-deps: docs/rules/game-roster.md docs/todo.md
"""LIST-TWO-DEC, 10 Dec 2026: an unlisted game is never left without a todo row.

It's on Sale! was rebuilt and fixed on 1 Dec 2026 and then sat unlisted for nine days,
because no row in docs/todo.md named it: the roster's Unlisted note was its only
reminder. Every slug in a table row of the roster's "## Unlisted" section must
therefore appear in docs/todo.md (as the slug itself, not inside a longer slug).
Listed and withdrawn games are not checked. No game files are read or changed.
"""
import argparse
from pathlib import Path
import re

import plant_common as pc

ROOT = Path(__file__).resolve().parent.parent
import bank_common as _bc  # noqa: E402  RULES-MOVE: the roster's one path is bank_common.ROSTER_REL
ROSTER = _bc.ROSTER_REL
TODO = 'docs/todo.md'
ROW = re.compile(r'^\|\s*\d+\s*\|[^|]*\|\s*`([a-z0-9-]+)`\s*\|')


def unlisted_slugs(roster):
    """The slugs of the table rows under '## Unlisted', in roster order."""
    section, slugs = None, []
    for line in roster.splitlines():
        if line.startswith('## '):
            section = line[3:]
        match = ROW.match(line)
        if match and section is not None and section.startswith('Unlisted'):
            slugs.append(match[1])
    return slugs


def mentioned(slug, todo):
    """The slug as a whole word of todo.md: 'bracket-factor' is not found inside 'bracket-factor-two'."""
    return re.search(r'(?<![a-z0-9-])' + re.escape(slug) + r'(?![a-z0-9-])', todo) is not None


def analyse(roster, todo):
    slugs = unlisted_slugs(roster)
    errors = [f'{slug}: unlisted in the roster, but no docs/todo.md row names it (add one saying what is owed before it is listed)'
              for slug in slugs if not mentioned(slug, todo)]
    if '## Unlisted' not in roster:
        errors.append('no "## Unlisted" section in the roster; roster parsing is blind')
    return errors, len(slugs)


def selftest():
    roster = ('## GCSE Games (1)\n| 1 | Listed | `listed-game` | GCSE | Algebra | Look signed off by Jon, 2026-11-02. | optional |\n'
              '## Unlisted (1)\n| 2 | Hidden | `hidden-game` | GCSE | Number | Unlisted. | untagged |\n')
    todo = '| HIDDEN | **`hidden-game`**: Jon plays it. | Jon |\n'
    untracked = pc.apply_plant(todo, '`hidden-game`', '`hidden-game-two`', name='unlisted slug with no todo mention')
    cases = [
        ('an unlisted game named in todo passes', roster, todo, None),
        ('an unlisted game with no todo mention fails', roster, untracked, 'hidden-game: unlisted'),
        ('a listed game with no todo mention is not checked', roster, todo, None),
    ]
    failed = 0
    for name, r, t, expected in cases:
        errors, _ = analyse(r, t)
        ok = (pc.is_caught([e for e in errors if expected in e]) if expected else not errors)
        print(f'{"PASS" if ok else "FAIL"}: {name}')
        failed += not ok
    print(f'Unlisted tracked selftest: {len(cases) - failed}/{len(cases)} passed')
    return bool(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--selftest', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    try:
        roster = (ROOT / ROSTER).read_text(encoding='utf-8')
        todo = (ROOT / TODO).read_text(encoding='utf-8')
    except OSError as exc:
        print(f'FAIL: cannot check unlisted games: {exc}')
        return 1
    errors, count = analyse(roster, todo)
    for error in errors:
        print(f'FAIL: {error}')
    print(f'Unlisted tracked: {count} unlisted games, {len(errors)} failures')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
