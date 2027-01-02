#!/usr/bin/env python3
"""The findings register: every audit finding, one file per game, tracked to its fix.

    python scripts/audit-register.py            # validate, regenerate docs/audits/REGISTER.md
    python scripts/audit-register.py --check    # CI on every PR: validate the per-game files only
    python scripts/audit-register.py --selftest # planted faults must fail (CI runs it with --check)

Each game audited has docs/audits/findings/<slug>.yml (Jon, 6 Oct 2026: one file per game, so
parallel fix PRs never edit the same file). The schema is the tranche 3-6 audits' own:

    game: <slug>
    audited: {tranche, head, date, served: {<level>: "<per session>/<distinct>"}}
             (a list of these when the game was audited more than once)
    findings:
      - id: <slug>-t<n>-NNN (tranche n), <slug>-r-NNN (resit audit)
        severity: CRITICAL | HIGH | MEDIUM | LOW
        jc: true | false            (judgement call)
        class: <n> | "NEW:<name>"   (the audits' bug classes)
        level, where, summary, evidence: text
        status: open | fixed | ruled
        pr: <n> or [<n>, ...]       (required when fixed: the PR that fixed it)
        ruling: <text>              (required when ruled: the SR or ruling that closed it)

A fix PR closes an entry in the same PR: status fixed and pr set, in its own game's file only (canon
§0.4). No PR edits REGISTER.md (7 Oct 2026, so two PRs never conflict on it): the workflow's
"Regenerate REGISTER.md" job runs this script on every push to main, after the Gate, and commits the
file if it changed.

Fails on: a file that does not parse or breaks the schema; a duplicate id; a fixed entry with no
PR; a ruled entry with no ruling; a file whose slug has neither games/<slug>/ nor a room folder
escape-rooms/<slug>/ with a room.js (AUDIT-ROOMS, 17 Oct 2026: rooms have findings files too, and are
listed in their own "Escape rooms" section of REGISTER.md, never counted as games); and a roster
"Unlisted" game with no register file. The dashboard's audit-progress points 1, 2, 4 and 5 are computed (canon §0.2); 3 and 6
are stated in SHARED_CHECKS_GREEN and SWEEP_DONE below, changed by the PR that meets them.
"""
import argparse
import collections
import os
import re
import sys
import tempfile

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FINDINGS = os.path.join('docs', 'audits', 'findings')
REGISTER = os.path.join('docs', 'audits', 'REGISTER.md')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import bank_common as _bc  # noqa: E402  RULES-MOVE: the roster's one path
ROSTER = os.path.join(*_bc.ROSTER_REL.split('/'))
WORKFLOW = os.path.join('.github', 'workflows', 'check-site.yml')

SEVERITIES = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']
STATUSES = ['open', 'fixed', 'ruled']
FIELDS = ['id', 'severity', 'jc', 'class', 'level', 'where', 'summary', 'evidence', 'status']
OPTIONAL = {'pr', 'ruling'}

# Audit-progress point 3 (canon §0.2): shared checks green site-wide. Set each True in the PR that makes it so.
SHARED_CHECKS_GREEN = {
    'answer lock': False,    # open 14 Oct 2026 on characteristic-quest alone (SCREEN_NOT_YET in check-answer-lock.py); glorious-gantt is excluded from point 3 (GATE_EXCLUDED)
    'level resolver': True,    # MaffsLevel in every game; NOT_YET empty in scripts/check-levels.py (LEVEL-RESOLVER, 13 Oct 2026)
    'SR-14 fields': True,    # scripts/check-content-safety.py runs in CI site-wide with KNOWN empty: the 3 portal weekly facts were rewritten (FACTS-AND-NOTICE, 14 Oct 2026)
    'B11 parser': True,    # data/check-ledger.json holds no B11 entry for any game (B11-CLEAR, #331; LISTINGS-AND-GATE, 13 Oct 2026)
}
# Games left out of audit-progress points 1, 2, 3 and 5 by Jon's named ruling: slug -> reason. Deliberately by name, not a general
# "unlisted games don't count" rule (canon §0.2). A slug that leaves the roster's Unlisted section fails validation, so
# the exclusion ends when the game is relisted.
GATE_EXCLUDED = {'glorious-gantt': "Jon, 12 Oct 2026 (1, 2, 5) and 13 Oct 2026 (3): excluded while unlisted"}
# Audit-progress point 6: one sweep of the already-verified games for true wrong options and unstated conventions.
SWEEP_DONE = False

# Marker of the "we're correcting this game" banner: required on games unlisted for faults, forbidden on listed ones.
NOTICE_MARKER = '<!-- maffs-correction-notice -->'

# Roster-Unlisted games that no audit unlisted, so they need no register file: slug -> why.
UNLISTED_NOT_BY_AUDIT = {'just-pythag-it-bruv': 'new, unlisted until Jon has played and approved it (todo START)',
                         'how-many-parts': 'new, unlisted until Jon has played and approved it (contract HOW-MANY-PARTS)',
                         'take-a-walk': 'new, unlisted until Jon has played and approved it (contract TAKE-A-WALK)',
                         'squared-squirrel': 'new, unlisted until Jon has played and approved it (contract FOOTBALL-PITCHES)',
                         'i-found-a-mark': 'new, unlisted until Jon has played and approved it (contract FOUND-A-MARK)',
                         'bracket-factor': 'new (contract HC-FACTOR); listed 20 Dec 2026 (Jon approved 20 Dec 2026, 19:34)',
                         'maffs-it-then-plot-it-bruv': 'new (contract MAFFS-IT-PLOT-IT); listed 27 Dec 2026 (Jon approved 27 Dec 2026, 19:13)',
                         'y-so-steep': 'new (contract Y-SO-STEEP); listed 6 Dec 2026 (Jon approved after playing it, 6 Dec 2026, 16:41)',
                         'whose-side-are-you-on': 'new, unlisted until Jon has played and approved it (contract WHOSE-SIDE)',
                         'who-ate-all-the-pies': 'new, unlisted until Jon has played and approved it (contract WHO-ATE-ALL-THE-PIES)',
                         'its-on-sale': 'new (contract ITS-ON-SALE); listed 10 Dec 2026 (Jon approved 10 Dec 2026, 14:02)',
                         'as-you-can-see': 'new (contract AS-YOU-CAN-SEE); listed 2 Dec 2026 (Jon approved 2 Dec 2026, 18:50)',
                         'possibly-maybe': 'new, unlisted until Jon has played and approved it (contract POSSIBLY-MAYBE)',
                         'cast-away': 'new, unlisted until Jon has played and approved it (contract CAST-AWAY-BUILD)',
                         'its-a-sine': 'new (contract SINE-NOT-SINE); listed 17 Nov 2026 (Jon approved 17 Nov 2026)',
                         'i-dropped-my-ice-cream': 'new, unlisted until Jon has played and approved it (contract I-DROPPED-MY-ICE-CREAM)',
                         'bigger-bit': 'new (contract BIGGER-BIT); listed 2 Jan 2027 (Jon approved 2 Jan 2027, 17:05)',
                         'rtfq': 'new (contract RTFQ); listed 31 Dec 2026 (Jon approved 30 Dec 2026, 21:38)',
                         'walked-on-the-bus': 'new, unlisted until Jon has played and approved it (contract WALKED-ON-THE-BUS)',
                         'its-all-greek-to-me': 'new, unlisted until Jon has played and approved it (contract ITS-ALL-GREEK)',
                         'lend-me-a-fiver': 'new, unlisted until Jon has played and approved it (contract LEND-ME-A-FIVER)',
                         'sums-in-disguise': 'new (contract SUMS-IN-DISGUISE); listed 24 Nov 2026 (Jon approved 24 Nov 2026)',
                         'some-thingies': 'new (contract SOME-THINGIES); listed 24 Nov 2026 (Jon approved 24 Nov 2026)',
                         'its-just-base-60-bruv': 'new (contract BASE-60); listed 26 Nov 2026 (Jon approved 26 Nov 2026)',
                         'd-by-dx-why': 'new (contract D-BY-DX-BUILD); listed 10 Dec 2026 (Jon approved 10 Dec 2026, 12:50)',
                         '3-gon-line-up': 'new (contract 3-GON-LINE-UP-BUILD); listed 10 Dec 2026 (Jon approved 10 Dec 2026, 14:26)',
                         'venn-diagrams-again': 'new (contract VENN-DIAGRAMS-AGAIN-BUILD); listed 2 Dec 2026 (Jon approved 2 Dec 2026, 19:42)',
                         'maffscards': 'new (contract MAFFSCARDS-GAME); listed 24 Nov 2026 (Jon approved 24 Nov 2026)'}

# A verifier named for something other than its game, or one that covers only part of a game.
VERIFIER_GAME = {'verify-six-sevens.py': 'six-sevens-bruv'}
PARTIAL = {'verify-better-value-tax.py': 'better-value', 'verify-core-maths-paper1-tax.py': 'core-maths-paper1'}
NOT_A_GAME = {'verify-parent-guides.py'}

# Audience, for ordering open CRITICAL/HIGH: the roster's lowest level first (Year 6/KS3/GCSE/Core first).
def _level_rank():
    # (roster label, rank) from the one table of site levels (scripts/roster-levels.json: labels -> key, levels -> order,
    # youngest first; MN-CORE LEVELS-ONE-TABLE). The rank is the level's order.
    import json as _json
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roster-levels.json'), encoding='utf-8') as fh:
        t = _json.load(fh)
    return [(label, t['levels'][key]['order']) for label, key in t['labels'].items()]


LEVEL_RANK = _level_rank()


def read(root, rel):
    with open(os.path.join(root, rel), encoding='utf-8') as f:
        return f.read()


def roster(root):
    """{slug: {'name', 'levels', 'section'}} for every numbered row, and the Unlisted slugs."""
    games, unlisted, section = {}, [], None
    for ln in read(root, ROSTER).split('\n'):
        if ln.startswith('## '):
            section = ln[3:].split(' (')[0]
        m = re.match(r'^\| (\d+) \| ([^|]+) \| `([a-z0-9-]+)` \| ([^|]+) \|', ln)
        if m:
            games[m.group(3)] = {'name': m.group(2).strip(), 'levels': m.group(4).strip(), 'section': section}
            if section == 'Unlisted':
                unlisted.append(m.group(3))
    return games, unlisted


def audience(levels):
    low = levels.lower()
    ranks = [r for k, r in LEVEL_RANK if k in low]
    return min(ranks) if ranks else 9


def load(root):
    """[(path, data)] for every register file, and the parse errors."""
    out, errors = [], []
    d = os.path.join(root, FINDINGS)
    for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not name.endswith('.yml'):
            continue
        rel = os.path.join(FINDINGS, name)
        try:
            out.append((rel, yaml.safe_load(read(root, rel))))
        except yaml.YAMLError as e:
            errors.append('%s: does not parse: %s' % (rel, str(e).splitlines()[0]))
    return out, errors


def is_room(root, slug):
    """A room: escape-rooms/<slug>/ holding a room.js, and no game of that slug."""
    return (not os.path.isdir(os.path.join(root, 'games', slug))
            and os.path.isfile(os.path.join(root, 'escape-rooms', slug, 'room.js')))


def audits(data):
    a = data.get('audited')
    return a if isinstance(a, list) else [a]


def validate(files, games, unlisted, root):
    errors, seen = [], {}
    for rel, data in files:
        slug = os.path.basename(rel)[:-4]
        if not isinstance(data, dict):
            errors.append('%s: not a mapping' % rel)
            continue
        if data.get('game') != slug:
            errors.append('%s: game is %r, the file is named for %r' % (rel, data.get('game'), slug))
        if not os.path.isdir(os.path.join(root, 'games', slug)) and not is_room(root, slug):
            errors.append('%s: there is neither games/%s/ nor escape-rooms/%s/ (a room folder with a room.js)' % (rel, slug, slug))
        extra = set(data) - {'game', 'audited', 'findings'}
        if extra:
            errors.append('%s: unknown top-level keys %s' % (rel, sorted(extra)))
        for a in audits(data):
            if not isinstance(a, dict) or set(a) != {'tranche', 'head', 'date', 'served'}:
                errors.append('%s: audited entry %r needs exactly tranche, head, date, served' % (rel, a))
            elif not isinstance(a['served'], dict):
                errors.append('%s: audited served must map level to size' % rel)
        fs = data.get('findings')
        if not isinstance(fs, list):
            errors.append('%s: findings must be a list' % rel)
            continue
        for f in fs:
            fid = f.get('id', '?') if isinstance(f, dict) else '?'
            where = '%s %s' % (rel, fid)
            if not isinstance(f, dict):
                errors.append('%s: a finding is not a mapping' % rel)
                continue
            missing = [k for k in FIELDS if k not in f]
            if missing:
                errors.append('%s: missing %s' % (where, ', '.join(missing)))
            unknown = set(f) - set(FIELDS) - OPTIONAL
            if unknown:
                errors.append('%s: unknown fields %s' % (where, sorted(unknown)))
            if not str(fid).startswith(slug + '-'):
                errors.append('%s: id does not start with %s-' % (where, slug))
            if fid in seen:
                errors.append('%s: id also used in %s' % (where, seen[fid]))
            seen[fid] = rel
            if f.get('severity') not in SEVERITIES:
                errors.append('%s: severity %r' % (where, f.get('severity')))
            if not isinstance(f.get('jc'), bool):
                errors.append('%s: jc must be true or false' % where)
            if f.get('status') not in STATUSES:
                errors.append('%s: status %r (open, fixed or ruled)' % (where, f.get('status')))
            pr = f.get('pr')
            prs = pr if isinstance(pr, list) else [pr] if pr is not None else []
            if f.get('status') == 'fixed' and not prs:
                errors.append('%s: fixed, but names no PR' % where)
            if any(not isinstance(p, int) or p < 1 for p in prs):
                errors.append('%s: pr must be a PR number or a list of them, got %r' % (where, pr))
            if f.get('status') == 'ruled' and not f.get('ruling'):
                errors.append('%s: ruled, but names no ruling' % where)
    for slug, why in GATE_EXCLUDED.items():
        if slug not in unlisted:
            errors.append('%s is in GATE_EXCLUDED (%s) but is no longer in the roster\'s Unlisted section: '
                          'the exclusion ends when the game is relisted; remove it from GATE_EXCLUDED' % (slug, why))
    # The correction notice (FACTS-AND-NOTICE, 14 Oct 2026): every game unlisted for faults carries the marker on
    # its page, and no other game does, so the notice goes when the game is relisted.
    for slug in games:
        page = os.path.join(root, 'games', slug, 'index.html')
        if not os.path.isfile(page):
            continue
        carries = NOTICE_MARKER in read(root, os.path.join('games', slug, 'index.html'))
        if slug in unlisted and slug not in UNLISTED_NOT_BY_AUDIT and not carries:
            errors.append('%s is unlisted for faults but its page lacks %s: add the correction notice' % (slug, NOTICE_MARKER))
        if slug not in unlisted and carries:
            errors.append('%s is listed but its page carries %s: remove the correction notice' % (slug, NOTICE_MARKER))
    have = {os.path.basename(rel)[:-4] for rel, _ in files}
    for slug in unlisted:
        if slug not in have and slug not in UNLISTED_NOT_BY_AUDIT:
            errors.append('%s is in the roster\'s Unlisted section but has no register file (%s/%s.yml)'
                          % (slug, FINDINGS.replace(os.sep, '/'), slug))
    return errors


def verifiers(root):
    """{slug: script} for games with a whole-game verifier that CI runs; and the partial ones."""
    # What CI runs: the workflow's site-wide lines and every script's ci-line header (contract V), as
    # scripts/ci-groups.py in this tree reads them.
    import importlib.util
    spec = importlib.util.spec_from_file_location('ci_groups', os.path.join(root, 'scripts', 'ci-groups.py'))
    cg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cg)
    run = set(re.findall(r'python3? scripts/([A-Za-z0-9_.-]+\.py)', cg.ci_text()))
    full, partial = {}, {}
    for name in sorted(os.listdir(os.path.join(root, 'scripts'))):
        if not re.match(r'^verify-.+\.py$', name) or name not in run or name in NOT_A_GAME:
            continue
        if name in PARTIAL:
            partial.setdefault(PARTIAL[name], name)
        else:
            full[VERIFIER_GAME.get(name, name[len('verify-'):-3])] = name
    return full, partial


def distinct(size):
    """The distinct items a served-size string names ("10/1347" -> 1347, "45" -> 45), or None."""
    s = str(size)
    m = re.search(r'/\s*(\d[\d,]*)', s) or re.search(r'(\d[\d,]*)', s)
    return int(m.group(1).replace(',', '')) if m else None


def render(all_files, games, unlisted, root):
    files = [(r, d) for r, d in all_files if not is_room(root, os.path.basename(r)[:-4])]
    room_files = [(r, d) for r, d in all_files if is_room(root, os.path.basename(r)[:-4])]
    every = [(data['game'], f) for _, data in files for f in data['findings']]
    by_game = {data['game']: data for _, data in files}
    open_ch = [(g, f) for g, f in every if f['status'] == 'open' and f['severity'] in ('CRITICAL', 'HIGH')]
    full, partial = verifiers(root)
    live = sorted(games)
    gate_open_ch = [(g, f) for g, f in open_ch if g not in GATE_EXCLUDED]
    gate_unlisted = [s for s in unlisted if s not in GATE_EXCLUDED]
    L = []
    L.append('# Findings register')
    L.append('')
    L.append('Generated by `scripts/audit-register.py` from `docs/audits/findings/<slug>.yml`; do not edit by hand. '
             'CI regenerates and commits it on main after every merge; no PR edits it. A fix PR closes its '
             "entries in its own game's file in the same PR (status `fixed`, `pr` set; canon §0.4).")
    L.append('')
    L.append('Sources: `docs/audit-resit-correctness-2026-10-04.md` (ids `-r-`), `docs/audits/audit-tranche1-2026-10-06.md` '
             'and `audit-tranche2-2026-10-06.md` (`-t1-`, `-t2-`; converted from the reports: every CRITICAL and HIGH, and '
             'every MEDIUM the report itemises with its severity), `docs/audits/tranche-3..6-2026-10-06.md` (`-t3-`..`-t6-`; '
             'each tranche file `findings/tranche-<n>.yml` from its audit branch, split one file per game, data unchanged).')
    L.append('')

    # ---- audit progress (the former exit bar; no longer a gate, canon §0.2)
    gate_live = [s for s in live if s not in GATE_EXCLUDED]
    no_verifier = [s for s in gate_live if s not in full]
    lv_under = []
    for g, data in sorted(by_game.items()):
        if g not in games:
            continue
        a = audits(data)[-1]
        for lvl, size in a['served'].items():
            n = distinct(size)
            if n is not None and n < 40:
                lv_under.append('%s %s (%s)' % (g, lvl, size))
    L.append('## Audit progress (canon §0.2)')
    L.append('')
    L.append('Progress measures, not a gate: the build freeze they once gated was lifted on 15 Oct 2026.')
    L.append('')
    L.append('| # | Point | Status |')
    L.append('|---|---|---|')
    L.append('| 1 | Every live game has a verifier in CI | %s: %d of %d live games have none (computed from `games/` and the verifiers CI runs) |'
             % ('met' if not no_verifier else 'NOT MET', len(no_verifier), len(gate_live)))
    L.append('| 2 | Every CRITICAL and HIGH in the register fixed | %s: %d open (%d CRITICAL, %d HIGH) |'
             % ('met' if not gate_open_ch else 'NOT MET', len(gate_open_ch),
                sum(1 for _, f in gate_open_ch if f['severity'] == 'CRITICAL'), sum(1 for _, f in gate_open_ch if f['severity'] == 'HIGH')))
    red = [k for k, v in SHARED_CHECKS_GREEN.items() if not v]
    L.append('| 3 | Shared checks green site-wide | %s (stated): %s |'
             % ('met' if not red else 'NOT MET', 'all green' if not red else 'not yet: ' + ', '.join(red)))
    L.append('| 4 | Every level serves 40+ (tracked, not part of the gate: canon §0.2, Jon 12 Oct 2026) | %s, not gating: %d audited levels serve under 40 (games no audit has covered are not measured) |'
             % ('met' if not lv_under else 'not met', len(lv_under)))
    L.append('| 5 | Every unlisted game relisted or archived | %s: %d in the roster\'s Unlisted section |'
             % ('met' if not gate_unlisted else 'NOT MET', len(gate_unlisted)))
    L.append('| 6 | One sweep of the verified games for true wrong options and unstated conventions | %s (stated) |'
             % ('met' if SWEEP_DONE else 'NOT MET'))
    L.append('')

    # ---- counts
    L.append('## Counts')
    L.append('')
    L.append('%d findings in %d games.' % (len(every), len(by_game)))
    L.append('')
    L.append('| Severity | open | fixed | ruled | total |')
    L.append('|---|---|---|---|---|')
    for s in SEVERITIES:
        c = collections.Counter(f['status'] for _, f in every if f['severity'] == s)
        L.append('| %s | %d | %d | %d | %d |' % (s, c['open'], c['fixed'], c['ruled'], sum(c.values())))
    c = collections.Counter(f['status'] for _, f in every)
    L.append('| **All** | %d | %d | %d | %d |' % (c['open'], c['fixed'], c['ruled'], len(every)))
    L.append('')
    L.append('### By class')
    L.append('')
    L.append('| Class | open | total |')
    L.append('|---|---|---|')
    cls = collections.Counter(str(f['class']) for _, f in every)
    cls_open = collections.Counter(str(f['class']) for _, f in every if f['status'] == 'open')
    for k, n in sorted(cls.items(), key=lambda kv: (-kv[1], kv[0])):
        L.append('| %s | %d | %d |' % (k.replace('|', '/'), cls_open[k], n))
    L.append('')
    L.append('### By game')
    L.append('')
    L.append('| Game | Listed | Verifier | C | H | M | L | open | fixed | ruled |')
    L.append('|---|---|---|---|---|---|---|---|---|---|')
    for g in sorted(by_game):
        fs = by_game[g]['findings']
        sc = collections.Counter(f['severity'] for f in fs)
        st = collections.Counter(f['status'] for f in fs)
        L.append('| `%s` | %s | %s | %d | %d | %d | %d | %d | %d | %d |' % (
            g, 'unlisted' if g in unlisted else 'yes', full.get(g, 'partial: ' + partial[g] if g in partial else 'none'),
            sc['CRITICAL'], sc['HIGH'], sc['MEDIUM'], sc['LOW'], st['open'], st['fixed'], st['ruled']))
    L.append('')

    # ---- open CRITICAL/HIGH by audience
    L.append('## Open CRITICAL and HIGH, by game (Year 6, KS3, GCSE and Core first)')
    L.append('')
    per = collections.defaultdict(list)
    for g, f in open_ch:
        per[g].append(f)
    order = sorted(per, key=lambda g: (audience(games.get(g, {}).get('levels', '')), g))
    for g in order:
        info = games.get(g, {})
        L.append('### `%s` (%s%s)' % (g, info.get('levels', '?'), '; unlisted' if g in unlisted else ''))
        L.append('')
        for f in sorted(per[g], key=lambda f: (SEVERITIES.index(f['severity']), f['id'])):
            L.append('- **%s** %s%s, `%s`: %s' % (f['severity'], f['id'], ' (JC)' if f['jc'] else '',
                                                    str(f['where']).replace('`', "'"), one_line(f['summary'])))
        L.append('')
    if not order:
        L.append('None.')
        L.append('')

    # ---- unaudited
    L.append('## Live games no audit has covered')
    L.append('')
    un = [s for s in live if s not in by_game]
    L.append('%d of %d live games: %s' % (len(un), len(live), ', '.join('`%s`' % s for s in un) if un else 'none'))
    L.append('')
    L.append('## Audit progress detail')
    L.append('')
    L.append('**1. No verifier in CI (%d):** %s' % (len(no_verifier), ', '.join('`%s`%s' % (s, ' (partial: %s)' % partial[s] if s in partial else '') for s in no_verifier)))
    L.append('')
    L.append('**4. Audited levels serving under 40 (%d):** %s' % (len(lv_under), ', '.join(lv_under) or 'none'))
    L.append('')
    L.append('**5. Unlisted (%d):** %s' % (len(gate_unlisted), ', '.join('`%s`' % s for s in gate_unlisted) or 'none'))
    L.append('')
    L.append('**Excluded from points 1, 2, 3 and 5 (%d):** %s' % (len(GATE_EXCLUDED), '; '.join('`%s`: %s' % kv for kv in GATE_EXCLUDED.items()) or 'none'))
    L.append('')

    # ---- escape rooms (AUDIT-ROOMS): their own section; none of the games' counts above include them
    L.append('## Escape rooms')
    L.append('')
    L.append('Rooms have findings files like games (canon §0.3, SR-30) but are not games: nothing above counts them.')
    L.append('')
    L.append('| Room | Audited | C | H | M | L | open | fixed | ruled |')
    L.append('|---|---|---|---|---|---|---|---|---|')
    for _, data in sorted(room_files, key=lambda rd: rd[1]['game']):
        fs = data['findings']
        sc = collections.Counter(f['severity'] for f in fs)
        st = collections.Counter(f['status'] for f in fs)
        a = audits(data)[-1]
        L.append('| `%s` | %s | %d | %d | %d | %d | %d | %d | %d |' % (
            data['game'], str(a['tranche']).replace('|', '/'), sc['CRITICAL'], sc['HIGH'], sc['MEDIUM'], sc['LOW'],
            st['open'], st['fixed'], st['ruled']))
    L.append('')
    open_rooms = [(data['game'], f) for _, data in room_files for f in data['findings'] if f['status'] == 'open']
    L.append('%d rooms, %d open findings.' % (len(room_files), len(open_rooms)))
    L.append('')
    return '\n'.join(L)


def one_line(s):
    s = re.sub(r'\s+', ' ', str(s)).strip()
    return s if len(s) <= 220 else s[:217] + '...'


def run(root):
    """(errors, the rendered REGISTER.md or None). Validation reads the per-game files, the roster and
    games/; REGISTER.md itself is never read."""
    games, unlisted = roster(root)
    files, errors = load(root)
    errors += validate(files, games, unlisted, root)
    if errors:
        return errors, None
    return errors, render(files, games, unlisted, root)


ROOM_STUB = '''game: {slug}
audited:
  tranche: none
  head: abc1234
  date: 2026-10-17
  served: {{}}
findings: []
'''


def selftest(root):
    """A fixed entry with no PR, and an entry that breaks the schema, must each fail; the real tree must pass."""
    import shutil
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        for rel in (FINDINGS, os.path.dirname(ROSTER), os.path.dirname(WORKFLOW), 'scripts', 'games'):
            shutil.copytree(os.path.join(root, rel), os.path.join(tmp, rel), dirs_exist_ok=True)
        shutil.copytree(os.path.join(root, 'escape-rooms'), os.path.join(tmp, 'escape-rooms'),
                        ignore=lambda d, names: [n for n in names if os.path.isfile(os.path.join(d, n)) and n != 'room.js'
                                                 or n in ('assets', 'variants.json')], dirs_exist_ok=True)
        base, _ = run(tmp)
        if base:
            print('self-test: the tree fails before any fault is planted: %s' % base[0])
            return False
        # 1. a fixed entry with no PR. Plants 1 and 2 write into a findings file's first and last entries, so the file is
        # chosen by content, never by name: the first, in name order, whose findings list is not empty (contract
        # 3-GON-LINE-UP-BUILD, Amendment 2, 28 Nov 2026: a new game's file is `findings: []`, and 3-gon-line-up.yml sorts first).
        name = next((n for n in sorted(os.listdir(os.path.join(tmp, FINDINGS))) if n.endswith('.yml')
                     and (yaml.safe_load(open(os.path.join(tmp, FINDINGS, n), encoding='utf-8').read()) or {}).get('findings')), None)
        if name is None:
            print('self-test: no findings file has a finding, so plants 1 and 2 have nowhere to go')
            return False
        p = os.path.join(tmp, FINDINGS, name)
        src = open(p, encoding='utf-8').read()
        data = yaml.safe_load(src)
        data['findings'][0]['status'] = 'fixed'
        data['findings'][0].pop('pr', None)
        open(p, 'w', encoding='utf-8', newline='').write(yaml.safe_dump(data, allow_unicode=True, sort_keys=False))
        errs, _ = run(tmp)
        caught = any('names no PR' in e for e in errs)
        print('  self-test %-34s %s' % ('a fixed entry with no PR', 'caught' if caught else '*** MISSED ***'))
        ok = ok and caught
        open(p, 'w', encoding='utf-8', newline='').write(src)
        # 2. a schema fault: a severity the schema does not have, and a finding missing a field
        data = yaml.safe_load(src)
        data['findings'][0]['severity'] = 'SEVERE'
        data['findings'][-1].pop('evidence', None)
        open(p, 'w', encoding='utf-8', newline='').write(yaml.safe_dump(data, allow_unicode=True, sort_keys=False))
        errs, _ = run(tmp)
        caught = any("severity 'SEVERE'" in e for e in errs) and any('missing evidence' in e for e in errs)
        print('  self-test %-34s %s' % ('a schema fault (severity, field)', 'caught' if caught else '*** MISSED ***'))
        ok = ok and caught
        open(p, 'w', encoding='utf-8', newline='').write(src)
        # 3. an excluded game that has been relisted
        rp = os.path.join(tmp, ROSTER)
        rsrc = open(rp, encoding='utf-8', newline='').read()
        if not GATE_EXCLUDED or '## Unlisted' not in rsrc:
            print('self-test: plant 3 needs a GATE_EXCLUDED game and the roster\'s "## Unlisted" section; %s' % (
                'GATE_EXCLUDED is empty' if not GATE_EXCLUDED else 'the roster has no "## Unlisted" heading'))
            return False
        open(rp, 'w', encoding='utf-8', newline='').write(rsrc.replace('## Unlisted', '## Resit Fluency Strand', 1))
        errs, _ = run(tmp)
        caught = any('GATE_EXCLUDED' in e for e in errs)
        print('  self-test %-34s %s' % ('a relisted excluded game', 'caught' if caught else '*** MISSED ***'))
        ok = ok and caught
        open(rp, 'w', encoding='utf-8', newline='').write(rsrc)
        # 4. the correction notice: missing from an unlisted game, and carried by a listed one. The unlisted game is chosen by
        # content, never by name: the first, in name order, whose page carries the notice (Amendment 2).
        r_games, r_unlisted = roster(tmp)
        noticed = [g for g in sorted(r_unlisted) if os.path.isfile(os.path.join(tmp, 'games', g, 'index.html'))
                   and NOTICE_MARKER in open(os.path.join(tmp, 'games', g, 'index.html'), encoding='utf-8').read()]
        if not noticed:
            print('self-test: no unlisted game\'s page carries %s, so plant 4 has nowhere to go' % NOTICE_MARKER)
            return False
        gp = os.path.join(tmp, 'games', noticed[0], 'index.html')
        gsrc = open(gp, encoding='utf-8', newline='').read()
        open(gp, 'w', encoding='utf-8', newline='').write(gsrc.replace(NOTICE_MARKER, ''))
        errs, _ = run(tmp)
        caught = any('lacks' in e and NOTICE_MARKER in e for e in errs)
        print('  self-test %-34s %s' % ('an unlisted game with no notice', 'caught' if caught else '*** MISSED ***'))
        ok = ok and caught
        open(gp, 'w', encoding='utf-8', newline='').write(gsrc)
        other = next((g for g in sorted(r_games) if g not in r_unlisted and os.path.isfile(os.path.join(tmp, 'games', g, 'index.html'))), None)
        if other is None:
            print('self-test: no listed game has a page, so plant 4\'s second half has nowhere to go')
            return False
        op = os.path.join(tmp, 'games', other, 'index.html')
        osrc = open(op, encoding='utf-8', newline='').read()
        open(op, 'w', encoding='utf-8', newline='').write(osrc.replace('</body>', NOTICE_MARKER + '</body>', 1))
        errs, _ = run(tmp)
        caught = any('is listed but its page carries' in e for e in errs)
        print('  self-test %-34s %s' % ('a listed game carrying the notice', 'caught' if caught else '*** MISSED ***'))
        ok = ok and caught
        open(op, 'w', encoding='utf-8', newline='').write(osrc)
        # 5. rooms (AUDIT-ROOMS): a findings file for a room folder with a room.js is accepted; one with neither folder fails
        rs = ROOM_STUB.format(slug='selftest-room')
        os.makedirs(os.path.join(tmp, 'escape-rooms', 'selftest-room'))
        open(os.path.join(tmp, 'escape-rooms', 'selftest-room', 'room.js'), 'w', newline='').write('')
        rf = os.path.join(tmp, FINDINGS, 'selftest-room.yml')
        open(rf, 'w', encoding='utf-8', newline='').write(rs)
        errs, text = run(tmp)
        caught = not errs and '`selftest-room`' in text.split('## Escape rooms')[-1] and '`selftest-room`' not in text.split('## Escape rooms')[0]
        print('  self-test %-34s %s' % ('a room findings file is accepted', 'accepted' if caught else '*** MISSED ***'))
        ok = ok and caught
        bf = os.path.join(tmp, FINDINGS, 'no-such-room.yml')
        open(bf, 'w', encoding='utf-8', newline='').write(ROOM_STUB.format(slug='no-such-room'))
        errs, _ = run(tmp)
        caught = any('neither games/no-such-room/ nor escape-rooms/no-such-room/' in e for e in errs)
        print('  self-test %-34s %s' % ('a findings file with neither folder', 'caught' if caught else '*** MISSED ***'))
        ok = ok and caught
        os.remove(bf)
        os.remove(rf)
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true',
                    help='validate only; never reads or writes REGISTER.md (CI, every PR)')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    errors, text = run(ROOT)
    if text is not None and not args.check:
        with open(os.path.join(ROOT, REGISTER), 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print('wrote %s' % REGISTER)
    ok = not errors
    if args.selftest and ok:
        ok = selftest(ROOT)
    for e in errors:
        print('FAIL  ' + e)
    print('OK' if ok else 'FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
