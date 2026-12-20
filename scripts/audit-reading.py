#!/usr/bin/env python3
"""Reading audit (API-AUDITS 2, Jon, 17 Dec 2026): in the resit, Essentials and Year 6 games, which sentences a student
reads are above a Year 6 reading age, use a rare word, or bury the maths under a long setup? Report only: Jon approves
any wording, and nothing in a page or bank changes.

A request is one slice of one game's own wording: the sentences in its bank, and the sentences written into its page
(most of these games build their questions there, so the page's strings are the only place to read them; a line with a
${...} gap is read with the gap). Sonnet reads every slice; Opus re-reads only what Sonnet flags and keeps what stands.
A flag is a lead, not a verdict. It reuses audit-answers.py's key file, Batch API and prices. It declares no ci-line.

    python -X utf8 scripts/extract-banks.py                     # first
    python -X utf8 scripts/audit-reading.py --dry-run
    python -X utf8 scripts/audit-reading.py [--max-usd N] [--tag rd1]
"""
import argparse
import datetime
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('audit_answers', os.path.join(HERE, 'audit-answers.py'))
aa = importlib.util.module_from_spec(_spec)
sys.modules['audit_answers'] = aa
_spec.loader.exec_module(aa)

SLICE = 7000
LITERAL = re.compile(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"|`((?:[^`\\]|\\.)*)`")

SYSTEM = """You review the wording of a maths revision game for UK students who find reading hard: GCSE resit students, \
Essentials students and Year 6 pupils. You are given lines taken from one game: questions, hints, feedback and \
instructions. ${...} marks a gap the game fills with a number or a word. Ignore anything that is code, a label of one or \
two words, or legal and privacy text.

Flag only a line that would really get in such a student's way: a sentence clearly above a Year 6 reading age, a rare or \
formal word with a plain equivalent, or a long setup that hides what is being asked. Never flag a maths term the student \
is meant to learn (perimeter, numerator, ratio and so on), and never simplify the maths itself.

For each flagged line write exactly one line:
- "<the line as given>" | <why, in a few words> | <a shorter wording with the same maths>
If nothing needs flagging, write "NONE"."""

SECOND = SYSTEM + """

A first reader has flagged the lines below. Keep only those that stand, improving the suggested wording where you can; \
drop the rest. Use the same one-line format, or "NONE"."""


def games():
    """The resit and Essentials strands (data/games.json) and every game with a Year 6 level."""
    out = set()
    with open(os.path.join(aa.REPO, 'data', 'games.json'), encoding='utf-8') as f:
        for g in json.load(f)['games']:
            if re.search(r'"(resit|essentials)"', json.dumps(g)):
                out.add(g['slug'])
    for slug in os.listdir(os.path.join(aa.REPO, 'games')):
        page = os.path.join(aa.REPO, 'games', slug, 'index.html')
        if os.path.exists(page):
            with open(page, encoding='utf-8') as f:
                if re.search(r"""['"]year6['"]""", f.read()):
                    out.add(slug)
    return sorted(out)


def sentence(s):
    """The string as the student would read it, or None where it is not a sentence."""
    s = aa.plain(s.replace("\\'", "'").replace('\\"', '"').replace('\\n', ' '))
    s = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), s)
    s = re.sub(r'</?[A-Za-z!][^<>]*>?', ' ', s)   # page markup of any kind, a cut-off tag included
    s = re.sub(r'\s+', ' ', s).strip()
    words = re.findall(r"[A-Za-z][A-Za-z'’]+", re.sub(r'\$\{[^}]*\}', ' ', s))
    if len(words) < 5 or re.search(r'[<>]=|=>|\{\s*\w+\s*:|;\s*\w|querySelector|\bfunction\b|var\(--|https?:|^M\s?\d', s):
        return None
    return s


def lines_of(slug):
    found = []
    bank = os.path.join(aa.BANKS, slug + '.json')
    if os.path.exists(bank):
        with open(bank, encoding='utf-8') as f:
            for level in json.load(f).get('levels', {}).values():
                for group in level.get('groups', []):
                    found += list(aa.flat_strings(group['questions']))
    with open(os.path.join(aa.REPO, 'games', slug, 'index.html'), encoding='utf-8') as f:
        page = f.read()
    scripts = '\n'.join(re.findall(r'<script\b[^>]*>(.*?)</script>', page, re.S))
    scripts = re.sub(r'/\*.*?\*/', '', scripts, flags=re.S)
    scripts = re.sub(r'^\s*//.*$', '', scripts, flags=re.M)
    found += [a or b or c for a, b, c in LITERAL.findall(scripts)]
    body = re.sub(r'<(script|style|head)\b.*?</\1>|<!--.*?-->', '', page, flags=re.S)
    found += re.split(r'</(?:p|h\d|li|div|button|label)>', body)
    out, seen = [], set()
    for s in found:
        s = sentence(s)
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out


def slices(lines):
    part, size = [], 0
    for line in lines:
        if part and size + len(line) > SLICE:
            yield part
            part, size = [], 0
        part.append(line)
        size += len(line) + 1
    if part:
        yield part


def request(cid, pass_no, system, text):
    model = aa.PASS1_MODEL if pass_no == 1 else aa.PASS2_MODEL
    return dict(custom_id=cid, params=dict(model=model, max_tokens=aa.MAX_TOKENS[pass_no], system=system,
                                           output_config={'effort': 'medium'},
                                           messages=[{'role': 'user', 'content': text}]))


def flags(text):
    """The flagged lines, however the reader bulleted them: a quoted line with its two bars."""
    out = []
    for l in text.splitlines():
        l = re.sub(r'^\s*(?:[-*]|\d+[.)])\s+', '', l).strip()
        if l.count('|') >= 2 and not l.endswith('n/a') and l[:1] not in ('|',):
            out.append('- ' + l)
    return out


def usage(results):
    return dict(input_tokens=sum(r['input_tokens'] for r in results.values()),
                output_tokens=sum(r['output_tokens'] for r in results.values()))


def selftest():
    fails = []

    def check(name, ok):
        print('  %-60s %s' % (name, 'ok' if ok else 'FAILED'))
        if not ok:
            fails.append(name)
    check('a sentence with a gap is kept', sentence('Work out the total cost of ${n} apples now') is not None)
    check('a short label is dropped', sentence('Play again') is None)
    check('code is dropped', sentence('const a = function () { return this value here }') is None)
    check('drawing markup is dropped', sentence('<g class="a"><circle r="4"/></g>') is None)
    check('tags are read as text', sentence('<b>Find</b> the area of this shape') == 'Find the area of this shape')
    check('flag lines are read, dashed or not', flags('x\n- "a" | b | c\n"d" | e | f\nNONE') == ['- "a" | b | c', '- "d" | e | f'])
    check('slices lose no line', sum(map(len, slices(['x' * 4000] * 5))) == 5)
    print('selftest: ' + ('FAIL' if fails else 'PASS'))
    return 1 if fails else 0


def main():
    p = argparse.ArgumentParser(description='Reading audit of the resit, Essentials and Year 6 games.')
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--selftest', action='store_true')
    p.add_argument('--game', action='append')
    p.add_argument('--max-usd', type=float, default=10.0)
    p.add_argument('--tag', default='rd1')
    p.add_argument('--key-file', default=aa.DEFAULT_KEY_FILE)
    args = p.parse_args()
    if args.selftest:
        return selftest()
    where, reqs = {}, []
    for slug in args.game or games():
        lines = lines_of(slug)
        parts = list(slices(lines))
        print('%-28s %5d lines %3d requests' % (slug, len(lines), len(parts)))
        for n, part in enumerate(parts):
            cid = '%s--%d' % (slug, n)
            where[cid] = slug
            reqs.append(request(cid, 1, SYSTEM, 'Game: %s\n\n%s' % (slug, '\n'.join(part))))
    chars = sum(len(r['params']['messages'][0]['content']) for r in reqs)
    estimate = (chars / aa.CHARS_PER_TOKEN * aa.BATCH_PRICE[aa.PASS1_MODEL][0]
                + len(reqs) * 3000 * aa.BATCH_PRICE[aa.PASS1_MODEL][1]) / 1e6
    print('pass 1: %d requests, estimated $%.2f; pass 2 re-reads only flagged lines' % (len(reqs), estimate))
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
    again = {}
    for cid, r in first.items():
        for line in flags(r['text']):
            again.setdefault(where[cid], []).append(line)
    second_reqs = [request('%s--%d' % (slug, n), 2, SECOND, 'Game: %s\n\n%s' % (slug, '\n'.join(part)))
                   for slug, lines in sorted(again.items()) for n, part in enumerate(slices(lines))]
    second = aa.run_batch(client, second_reqs, 2, run_dir, state, None, 60) if second_reqs else {}
    kept = {}
    for cid, r in second.items():
        kept.setdefault(cid.rsplit('--', 1)[0], []).extend(flags(r['text']))
    failed = sorted(c for res in (first, second) for c, r in res.items() if r['type'] != 'succeeded' or r['stop_reason'] != 'end_turn')
    cost1, cost2 = aa.cost_of(usage(first), 1), aa.cost_of(usage(second), 2)
    today = datetime.date.today().isoformat()
    path = os.path.join(aa.REPORTS, 'reading-audit-%s-%s.md' % (today, args.tag))
    out = ['# Reading audit, %s (report only; nothing changed)' % today, '',
           'Lines a resit, Essentials or Year 6 student may stumble on, each as: the line | why | a shorter wording. '
           'Jon approves any wording. A flag is a lead, not a verdict.', '',
           '| Game | Flagged by Sonnet | Kept by Opus |', '|---|---|---|']
    out += ['| %s | %d | %d |' % (g, len(again.get(g, [])), len(kept.get(g, []))) for g in sorted(set(where.values()))]
    for g in sorted(kept):
        if kept[g]:
            out += ['', '## %s' % g, ''] + kept[g]
    out += ['', 'Cost: pass 1 $%.2f, pass 2 $%.2f, total $%.2f. Requests cut off or failed: %s.'
            % (cost1, cost2, cost1 + cost2, ', '.join(failed) or 'none'), '']
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(out))
    print('report: %s  total $%.2f  kept %d' % (os.path.relpath(path, aa.REPO), cost1 + cost2, sum(map(len, kept.values()))))
    return 0


if __name__ == '__main__':
    sys.exit(main())
