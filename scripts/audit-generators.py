#!/usr/bin/env python3
"""Generator audit (API-AUDITS 2 item 1, Jon, 18 Dec 2026): the answer and feedback audits for the games that make
their questions in the page, on the screens scripts/capture-generators.py recorded. Report only.

One request a sample: the screen before answering, and after a deliberately wrong answer (which shows the game's
answer and working). Sonnet checks every sample; Opus re-checks what Sonnet faults. A finding is a lead, not a verdict.
It reuses the answer audit's key file and Batch API and declares no ci-line.

    python -X utf8 scripts/capture-generators.py             # first
    python -X utf8 scripts/audit-generators.py --dry-run
    python -X utf8 scripts/audit-generators.py [--max-usd N] [--tag gn1]
"""
import argparse
import base64
import datetime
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
SAMPLES = os.path.join(aa.AUDIT, 'generators')

SYSTEM = """You check one question from a UK maths revision game. You get the text of the screen before the student \
answers, and the screen after the test student gave a deliberately wrong answer, which shows the game's own answer and \
working. The text was scraped from the page: layout, counters, button labels and keypad keys may appear in odd places, \
and a drawing is given only as its description, so never fault a screen for layout or for something a drawing may show.

Solve the question yourself. Fault it only if: the game's answer is wrong; a line of its working or feedback is false \
or contradicts the answer; an option or answer it rejects is also right; or the question cannot be answered as worded. \
If the screens do not show enough to judge, say OK.

Show brief working, then end with exactly one line: "FINAL: OK" or "FINAL: FAULT"."""


def samples():
    out = []
    for name in sorted(n for n in os.listdir(SAMPLES) if n.endswith('.json')):
        with open(os.path.join(SAMPLES, name), encoding='utf-8') as f:
            d = json.load(f)
        seen = set()
        for n, s in enumerate(d['samples']):
            key = re.sub(r'(?m)^(QUESTION|SCORE|TIME|\d+/\d+|\d+:\d+)$', '', s['question'])
            key += s.get('shot', '')   # two drawn questions may share their words
            if key not in seen:
                seen.add(key)
                out.append((d['slug'], n, s))
    return out


def marked(text):
    """Say which item a right or wrong mark belongs to: samples taken before the wording changed put a bare
    "[shown as right]" above it, which a reader took for the item above (Trig Worms, 20 Dec 2026)."""
    return re.sub(r'\[shown as (right|wrong)\]', r'[the item on the next line is highlighted as \1]', text)


def content(item):
    """The message for one sample: its words, with the picture of the question before them when there is one."""
    text, png = item
    text = marked(text)
    if not png:
        return text
    with open(os.path.join(SAMPLES, png), 'rb') as f:
        data = base64.b64encode(f.read()).decode('ascii')
    return [{'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/png', 'data': data}},
            {'type': 'text', 'text': 'The picture is the screen before the answer. Also fault it if the drawing '
             'disagrees with the question or the answer (a length, angle, label or shape that is wrong or unreadable).'
             '\n\n' + text}]


def verdict(text):
    a = aa.final_answer(text)
    return (a or '').upper().strip()


def selftest():
    fails = []

    def check(name, ok):
        print('  %-60s %s' % (name, 'ok' if ok else 'FAILED'))
        if not ok:
            fails.append(name)
    check('FINAL: FAULT is read', verdict('x\nFINAL: FAULT') == 'FAULT')
    check('no final line is not OK', verdict('looks fine') != 'OK')
    check('an old mark is reworded to name the next item', 'next line is highlighted as right' in marked('[shown as right]'))
    print('selftest: ' + ('FAIL' if fails else 'PASS'))
    return 1 if fails else 0


def main():
    p = argparse.ArgumentParser(description='Audit the sampled generator games.')
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--selftest', action='store_true')
    p.add_argument('--max-usd', type=float, default=10.0)
    p.add_argument('--tag', default='gn1')
    p.add_argument('--samples', help='folder of samples (default data/audit/generators)')
    p.add_argument('--drawing', action='store_true', help='report as the drawing audit')
    p.add_argument('--key-file', default=aa.DEFAULT_KEY_FILE)
    args = p.parse_args()
    global SAMPLES
    SAMPLES = os.path.abspath(args.samples) if args.samples else SAMPLES
    if args.selftest:
        return selftest()
    items = {}
    for slug, n, s in samples():
        words = 'BEFORE (level %s)\n%s\n\nAFTER A WRONG ANSWER\n%s' % (s['level'] or 'any', s['question'], s['after'])
        items['%s--%d' % (slug, n)] = (slug, (words, s.get('shot', '')))
    reqs = [reading.request(c, 1, SYSTEM, content(t)) for c, (_, t) in items.items()]
    chars = sum(len(t[0]) + len(SYSTEM) + (1600 * aa.CHARS_PER_TOKEN if t[1] else 0) for _, t in items.values())
    estimate = (chars / aa.CHARS_PER_TOKEN * aa.BATCH_PRICE[aa.PASS1_MODEL][0]
                + len(reqs) * 500 * aa.BATCH_PRICE[aa.PASS1_MODEL][1]) / 1e6
    print('%d samples from %d games; pass 1 estimate $%.2f' % (len(reqs), len({s for s, _ in items.values()}), estimate))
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
    again = sorted(c for c, r in first.items() if verdict(r['text']) != 'OK')
    second = aa.run_batch(client, [reading.request(c, 2, SYSTEM, content(items[c][1])) for c in again], 2, run_dir, state, None, 60) if again else {}
    kept = {c: r['text'] for c, r in second.items() if verdict(r['text']) != 'OK'}
    cost1, cost2 = aa.cost_of(reading.usage(first), 1), aa.cost_of(reading.usage(second), 2)
    today = datetime.date.today().isoformat()
    path = os.path.join(aa.REPORTS, '%s-audit-%s-%s.md' % ('drawing' if args.drawing else 'generator', today, args.tag))
    per = {}
    for c, (slug, _) in items.items():
        row = per.setdefault(slug, [0, 0])
        row[0] += 1
        row[1] += c in kept
    notes = []
    for slug in sorted(per) + sorted(f[:-5] for f in os.listdir(SAMPLES) if f.endswith('.json') and f[:-5] not in per):
        with open(os.path.join(SAMPLES, slug + '.json'), encoding='utf-8') as f:
            d = json.load(f)
        if d['notes']:
            notes.append('- %s: %s' % (slug, '; '.join(d['notes'])))
    out = ['# %s audit, %s (report only; nothing changed)' % ('Drawing' if args.drawing else 'Generator', today), '',
           ('Drawn questions, sent as a picture and words,' if args.drawing else 'The games that make their questions in the page,')
           + ' sampled by playing them (scripts/capture-generators.py: '
           'the answer-lock driver, seeded, up to 25 questions a level, repeats dropped). A finding is a lead, not a verdict.', '',
           '| Game | Samples | Faults |', '|---|---|---|'] + ['| %s | %d | %d |' % (g, a, b) for g, (a, b) in sorted(per.items())]
    out += ['', '## Sampling gaps', ''] + (notes or ['None.']) + ['', '## Faults', '']
    for c in sorted(kept):
        out += ['### %s %s' % (c, items[c][1][1]), '', '```', marked(items[c][1][0]), '```', '', kept[c].strip(), '']
    out += ['Cost: pass 1 $%.2f, pass 2 $%.2f, total $%.2f.' % (cost1, cost2, cost1 + cost2), '']
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(out))
    print('report: %s  total $%.2f  faults %d of %d' % (os.path.relpath(path, aa.REPO), cost1 + cost2, len(kept), len(reqs)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
