#!/usr/bin/env python3
"""Spec claim audit (API-AUDITS 3, Jon, 17 Dec 2026): for each listed game, do its questions test the specification
points the spec map claims for it (over-claims), and does it clearly test a point that the map does not link to it
(omissions)? Report only: nothing in the spec map, a page or a bank changes.

The claims are spec-map/index.html's rows (one reference each, linking games at a level). The evidence is every
question in the game's bank, cut to its first 220 characters, and, for the games that build questions in the page, the
page's own sentences. Sonnet judges every game; Opus re-reads each game with a row not fully covered or an omission.
A finding is a lead, not a verdict. It reuses the reading audit's text reader and the answer audit's key file and Batch
API, and declares no ci-line.

    python -X utf8 scripts/extract-banks.py          # first
    python -X utf8 scripts/audit-spec.py --dry-run
    python -X utf8 scripts/audit-spec.py [--max-usd N] [--tag sp1]
"""
import argparse
import datetime
import html
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, filename))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


reading = _load('audit_reading', 'audit-reading.py')
aa = reading.aa

EVIDENCE = 90000   # characters of questions a request carries

SYSTEM = """You check the claims a UK maths revision site makes about which specification points each of its games \
covers. You are given one game: the rows of the site's specification map that link to it (the CLAIMS), then what the \
game asks (its questions, or the sentences its page builds them from), then every other row of the map.

For each claim write one line:
CLAIM <section> <ref> | COVERED, PARTIAL or NONE | <for PARTIAL or NONE: what the row names that no question tests>
COVERED: questions test the heart of the row. PARTIAL: a named part of the row is never tested. NONE: nothing does.

Then, for a row that does not link to the game although its questions clearly and substantially test it, write:
OMITTED <section> <ref> | <the evidence, briefly>
Only clear omissions at a level the game serves; write none if unsure. The questions may be only a sample where the \
page generates them: then say NONE only when the game's whole design cannot produce such a question."""


def rows():
    with open(os.path.join(aa.REPO, 'spec-map', 'index.html'), encoding='utf-8') as f:
        page = f.read()
    out = []
    for section, body in re.findall(r'<div class="spec-section" data-spec="(\w+)">(.*?)(?=<div class="spec-section"|</main>|\Z)', page, re.S):
        for ref, topic, cell in re.findall(r'<td class="ref">(.*?)</td>\s*<td class="topic">(.*?)</td>\s*<td class="games">(.*?)</td>', body, re.S):
            links = re.findall(r'href="\.\./games/([a-z0-9-]+)/(?:\?([^"]*))?"', cell)
            out.append(dict(section=section, ref=aa.plain(ref), topic=aa.plain(topic),
                            games=[(slug, html.unescape(q or '')) for slug, q in links]))
    return out


def listed():
    with open(os.path.join(aa.REPO, 'index.html'), encoding='utf-8') as f:
        return set(re.findall(r'games/([a-z0-9-]+)/', f.read()))


def evidence(slug):
    """(text, how): the bank's questions where it has them, and the page's sentences."""
    out, seen = [], set()
    bank = os.path.join(aa.BANKS, slug + '.json')
    if os.path.exists(bank):
        with open(bank, encoding='utf-8') as f:
            for level, block in json.load(f).get('levels', {}).items():
                for group in block.get('groups', []):
                    for q in group['questions']:
                        text = aa.plain(' | '.join(aa.flat_strings(q)))[:220]
                        if text not in seen:
                            seen.add(text)
                            out.append('[%s] %s' % (level, text))
    how = 'bank' if out else 'page sentences only'
    if len(out) < 30:
        out += reading.lines_of(slug)
    total = sum(map(len, out))
    if total > EVIDENCE:   # an even sample across the bank, so every topic is still met
        step = total // EVIDENCE + 1
        out, how = out[::step], how + ', every %d' % step
    return '\n'.join(out), how


def message(slug, all_rows):
    claims, others = [], []
    for r in all_rows:
        queries = [q for s, q in r['games'] if s == slug]
        line = '%s %s: %s' % (r['section'], r['ref'], r['topic'])
        if queries:
            claims.append(line + ''.join(' (linked with ?%s)' % q for q in queries if q))
        else:
            others.append(line)
    text, how = evidence(slug)
    return ('Game: %s\n\nCLAIMS\n%s\n\nWHAT THE GAME ASKS (%s)\n%s\n\nOTHER ROWS OF THE MAP\n%s'
            % (slug, '\n'.join(claims), how, text, '\n'.join(others))), len(claims), how


def findings(text):
    return [l.strip().lstrip('-* ') for l in text.splitlines()
            if not re.match(r'[-* ]*OMITTED\s+none\b', l.strip(), re.I)
            and (re.match(r'[-* ]*OMITTED\b', l.strip()) or re.match(r'[-* ]*CLAIM\b.*\|\s*\**(PARTIAL|NONE)\b', l.strip()))]


def selftest():
    fails = []

    def check(name, ok):
        print('  %-60s %s' % (name, 'ok' if ok else 'FAILED'))
        if not ok:
            fails.append(name)
    all_rows = rows()
    check('the spec map has its rows', len(all_rows) > 100 and all(r['ref'] and r['topic'] for r in all_rows))
    check('rows link games', any(r['games'] for r in all_rows))
    check('a partial claim and an omission are findings',
          findings('OMITTED none\nCLAIM gcse N4 | COVERED |\nCLAIM gcse N2 | PARTIAL | x\nOMITTED gcse A1 | y') ==
          ['CLAIM gcse N2 | PARTIAL | x', 'OMITTED gcse A1 | y'])
    print('selftest: ' + ('FAIL' if fails else 'PASS'))
    return 1 if fails else 0


def main():
    p = argparse.ArgumentParser(description='Spec claim audit of the listed games.')
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--selftest', action='store_true')
    p.add_argument('--max-usd', type=float, default=15.0)
    p.add_argument('--tag', default='sp1')
    p.add_argument('--key-file', default=aa.DEFAULT_KEY_FILE)
    args = p.parse_args()
    if args.selftest:
        return selftest()
    all_rows = rows()
    claimed = {s for r in all_rows for s, _ in r['games']}
    games = sorted(claimed & listed())
    reqs, info, texts = [], {}, {}
    for slug in games:
        texts[slug], n, how = message(slug, all_rows)
        info[slug] = (n, how)
        reqs.append(reading.request(slug, 1, SYSTEM, texts[slug]))
    chars = sum(len(t) + len(SYSTEM) for t in texts.values())
    estimate = (chars / aa.CHARS_PER_TOKEN * aa.BATCH_PRICE[aa.PASS1_MODEL][0]
                + len(reqs) * 2500 * aa.BATCH_PRICE[aa.PASS1_MODEL][1]) / 1e6
    print('%d games (%d claimed but not listed: left out), %d claims' % (len(games), len(claimed - listed()), sum(n for n, _ in info.values())))
    print('from page sentences only: %d' % sum(1 for _, h in info.values() if h.startswith('page')))
    print('pass 1 estimate $%.2f; pass 2 at most about twice that again per game re-read' % estimate)
    if args.dry_run:
        print('dry run: nothing sent')
        return 0
    if estimate * 4 > args.max_usd:
        raise aa.AuditError('four times the pass 1 estimate exceeds --max-usd %.2f: refused' % args.max_usd)
    client = aa.make_client(args.key_file)
    run_dir = os.path.join(aa.AUDIT, datetime.datetime.now().strftime('%Y-%m-%d-%H%M%S'))
    os.makedirs(run_dir, exist_ok=True)
    state = {}
    first = aa.run_batch(client, reqs, 1, run_dir, state, None, 60)
    again = sorted(g for g, r in first.items() if findings(r['text']))
    second_reqs = [reading.request(g, 2, SYSTEM, texts[g] + '\n\nA FIRST READER FOUND THESE. Check each against the '
                                   'questions and write only the lines that stand, in the same format:\n'
                                   + '\n'.join(findings(first[g]['text']))) for g in again]
    second = aa.run_batch(client, second_reqs, 2, run_dir, state, None, 60) if second_reqs else {}
    kept = {g: findings(r['text']) for g, r in second.items()}
    failed = sorted(g for res in (first, second) for g, r in res.items() if r['type'] != 'succeeded' or r['stop_reason'] != 'end_turn')
    cost1, cost2 = aa.cost_of(reading.usage(first), 1), aa.cost_of(reading.usage(second), 2)
    today = datetime.date.today().isoformat()
    path = os.path.join(aa.REPORTS, 'spec-claim-audit-%s-%s.md' % (today, args.tag))
    count = lambda word: sum(1 for v in kept.values() for l in v if re.search(word, l))
    out = ['# Spec claim audit, %s (report only; nothing changed)' % today, '',
           'For each listed game: claimed rows of /spec-map/ that its questions do not fully test, and rows it clearly '
           'tests but is not linked from. A finding is a lead, not a verdict.', '',
           '%d games. Claims with nothing testing them: %d. Partly tested: %d. Omissions: %d.'
           % (len(games), count(r'\|\s*\**NONE\b'), count(r'\|\s*\**PARTIAL\b'), count(r'^OMITTED')), '']
    for g in games:
        if kept.get(g):
            out += ['## %s (%d claims; evidence: %s)' % (g, info[g][0], info[g][1]), ''] + ['- ' + l for l in kept[g]] + ['']
    out += ['Cost: pass 1 $%.2f, pass 2 $%.2f, total $%.2f. Requests cut off or failed: %s.'
            % (cost1, cost2, cost1 + cost2, ', '.join(failed) or 'none'), '']
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(out))
    print('report: %s  total $%.2f' % (os.path.relpath(path, aa.REPO), cost1 + cost2))
    print(out[5])
    return 0


if __name__ == '__main__':
    sys.exit(main())
