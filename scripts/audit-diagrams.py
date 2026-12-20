#!/usr/bin/env python3
"""Diagram label audit (API-AUDITS 4 and, for the drafts, API-AUDITS 2 item 4; Jon, 17 and 18 Dec 2026): does every
drawn diagram in a listed game have an accessible label, and does the label say what the picture shows? Report only:
drafts go in the report for review, never into a page.

The diagrams are mostly drawn by code, so each request is the game's own page (its question bank cut out) and the
shared drawing files it loads; the reader works from the drawing code. Sonnet reads every game that draws; Opus
re-reads each game with a finding. A finding is a lead, not a verdict. It reuses the answer audit's key file and Batch
API, and declares no ci-line.

    python -X utf8 scripts/audit-diagrams.py --dry-run
    python -X utf8 scripts/audit-diagrams.py [--max-usd N] [--tag dg1]
"""
import argparse
import datetime
import importlib.util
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

DRAWS = re.compile(r"<svg\b|<canvas\b|createElementNS|getContext\(")

SYSTEM = """You check the diagrams of a maths revision game for blind and partially sighted students who use a screen \
reader. You are given the game page's source, and any shared script it loads that draws.

Look only at diagrams that carry mathematical information a student needs (a shape, graph, chart, number line, \
network, Venn diagram and the like). Ignore icons, logos, decoration and anything correctly hidden from screen readers \
that carries nothing a student needs. For each such diagram decide whether a screen reader user gets it: an accessible \
name (aria-label, aria-labelledby, an SVG <title>, or text beside it saying the same), which says what the picture \
shows, updates with each question, and does not give the answer away.

Write one line per diagram with a problem:
- FINDING | <the diagram, and the function that draws it> | NO LABEL, VAGUE, WRONG, STALE, GIVES ANSWER or HIDDEN | \
<what in the code shows it> | <draft label in plain words, with ${...} for the question's numbers, never the answer>
If every such diagram is fine, or the page has none, write "NONE". Report only what the code shows."""


def source(slug):
    with open(os.path.join(aa.REPO, 'games', slug, 'index.html'), encoding='utf-8') as f:
        page = f.read()
    text = re.sub(r'<style\b.*?</style>', '', page, flags=re.S)
    # A long run of bank items (one object a line) says nothing about drawing: keep three of each run.
    out, run = [], 0
    for line in text.split('\n'):
        run = run + 1 if re.match(r"""\s*\{\s*["']?(id|q|question|ctx|text)["']?\s*:""", line) else 0
        if run <= 3:
            out.append(line)
    text = '\n'.join(out)
    for src in re.findall(r'<script src="(/schools/assets/[^"?]+\.js)', page):
        path = os.path.join(aa.REPO, src.lstrip('/'))
        with open(path, encoding='utf-8') as f:
            shared = f.read()
        if DRAWS.search(shared) and not re.search(r'analytics|leaderboard|burst|calculator|keypad', src):
            text += '\n\n===== shared script %s =====\n%s' % (src, shared)
    return text


def games():
    with open(os.path.join(aa.REPO, 'index.html'), encoding='utf-8') as f:
        listed = sorted(set(re.findall(r'games/([a-z0-9-]+)/', f.read())))
    return [s for s in listed
            if os.path.exists(os.path.join(aa.REPO, 'games', s, 'index.html')) and DRAWS.search(source(s))]


def findings(text):
    return [l.strip().lstrip('-* ') for l in text.splitlines() if re.match(r'[-* ]*FINDING\b', l.strip()) and l.count('|') >= 3]


def selftest():
    fails = []

    def check(name, ok):
        print('  %-60s %s' % (name, 'ok' if ok else 'FAILED'))
        if not ok:
            fails.append(name)
    check('a finding line is read', findings('- FINDING | a | NO LABEL | b | c\nNONE') == ['FINDING | a | NO LABEL | b | c'])
    check('a drawing page is recognised', bool(DRAWS.search("document.createElementNS(NS, 'svg')")))
    check('some listed games draw', len(games()) > 10)
    print('selftest: ' + ('FAIL' if fails else 'PASS'))
    return 1 if fails else 0


def main():
    p = argparse.ArgumentParser(description='Diagram label audit of the listed games.')
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--selftest', action='store_true')
    p.add_argument('--max-usd', type=float, default=15.0)
    p.add_argument('--tag', default='dg1')
    p.add_argument('--key-file', default=aa.DEFAULT_KEY_FILE)
    args = p.parse_args()
    if args.selftest:
        return selftest()
    texts = {s: 'Game: %s\n\n%s' % (s, source(s)) for s in games()}
    reqs = [reading.request(s, 1, SYSTEM, t) for s, t in texts.items()]
    chars = sum(len(t) + len(SYSTEM) for t in texts.values())
    estimate = (chars / aa.CHARS_PER_TOKEN * aa.BATCH_PRICE[aa.PASS1_MODEL][0]
                + len(reqs) * 3000 * aa.BATCH_PRICE[aa.PASS1_MODEL][1]) / 1e6
    print('%d games draw; %d characters; pass 1 estimate $%.2f' % (len(reqs), chars, estimate))
    if args.dry_run:
        print('dry run: nothing sent')
        return 0
    if estimate * 3 > args.max_usd:
        raise aa.AuditError('three times the pass 1 estimate exceeds --max-usd %.2f: refused' % args.max_usd)
    client = aa.make_client(args.key_file)
    run_dir = os.path.join(aa.AUDIT, datetime.datetime.now().strftime('%Y-%m-%d-%H%M%S'))
    os.makedirs(run_dir, exist_ok=True)
    state = {}
    first = aa.run_batch(client, reqs, 1, run_dir, state, None, 60)
    again = sorted(g for g, r in first.items() if findings(r['text']))
    second_reqs = [reading.request(g, 2, SYSTEM, texts[g] + '\n\nA FIRST READER FOUND THESE. Check each against the '
                                   'code and write only the lines that stand, in the same format:\n'
                                   + '\n'.join(findings(first[g]['text']))) for g in again]
    second = aa.run_batch(client, second_reqs, 2, run_dir, state, None, 60) if second_reqs else {}
    kept = {g: findings(r['text']) for g, r in second.items()}
    failed = sorted(g for res in (first, second) for g, r in res.items() if r['type'] != 'succeeded' or r['stop_reason'] != 'end_turn')
    cost1, cost2 = aa.cost_of(reading.usage(first), 1), aa.cost_of(reading.usage(second), 2)
    today = datetime.date.today().isoformat()
    path = os.path.join(aa.REPORTS, 'diagram-label-audit-%s-%s.md' % (today, args.tag))
    out = ['# Diagram label audit, %s (report only; nothing changed)' % today, '',
           'For each listed game that draws: diagrams a screen reader user does not get, with a draft label for review. '
           'Read from the drawing code, not from a rendered page. A finding is a lead, not a verdict.', '',
           '%d games read, %d with findings, %d findings.' % (len(reqs), sum(1 for v in kept.values() if v), sum(map(len, kept.values()))), '']
    for g in sorted(kept):
        if kept[g]:
            out += ['## %s' % g, ''] + ['- ' + l for l in kept[g]] + ['']
    out += ['Cost: pass 1 $%.2f, pass 2 $%.2f, total $%.2f. Requests cut off or failed: %s.'
            % (cost1, cost2, cost1 + cost2, ', '.join(failed) or 'none'), '']
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(out))
    print('report: %s  total $%.2f' % (os.path.relpath(path, aa.REPO), cost1 + cost2))
    print(out[5])
    return 0


if __name__ == '__main__':
    sys.exit(main())
