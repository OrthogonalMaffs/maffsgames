#!/usr/bin/env python3
"""Distractor audit (API-AUDITS 2 item 3, Jon, 18 Dec 2026): for every multiple-choice item, is any option the game
marks wrong also correct, or correct on a reasonable reading? The answer audit checks the marked answer only.
Report only: nothing in a bank or page changes.

It reuses audit-answers.py's field map, key file, Batch API and cost cap. Every question with options is sent with the
options the game accepts named; pass 1 is Sonnet, pass 2 Opus on what Sonnet flags. A finding is a lead, not a verdict:
check how the page marks before believing it (a page may accept more than its bank says). It declares no ci-line.

    python -X utf8 scripts/audit-distractors.py --dry-run [--game SLUG ...]
    python -X utf8 scripts/audit-distractors.py [--game SLUG ...] [--max-usd N] [--tag ds1]
    python -X utf8 scripts/audit-distractors.py --selftest
"""
import datetime
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('audit_answers', os.path.join(HERE, 'audit-answers.py'))
aa = importlib.util.module_from_spec(_spec)
sys.modules['audit_answers'] = aa
_spec.loader.exec_module(aa)

SYSTEM = """You are checking the wrong options of a multiple-choice question in a UK maths revision game. You are \
given the question, its options and the option or options the game accepts. Text between $...$ or written as LaTeX is \
KaTeX source that the student sees rendered.

Would a student who picks one of the OTHER options be unfairly marked wrong? That is so when that option is also \
correct, is equal to an accepted one, or is a correct answer on a reasonable reading of the question as worded. An \
option that is merely tempting, or right only by ignoring something the question says, is a good wrong option. Do not \
report the accepted option itself, even if you think it is mistaken (another check covers that).

Show brief working. End with exactly one final line: "FINAL: NONE", or the letters of the unfairly rejected options, \
e.g. "FINAL: B" or "FINAL: B, D". Nothing may follow it."""

_user_text, _load = aa.user_text, aa.load_items


def user_text(item):
    return _user_text(item) + '\n\nTHE GAME ACCEPTS: %s' % ', '.join(aa.LETTERS[i] for i in item['accept'])


def classify(item, text):
    a = aa.final_answer(text)
    if a is None:
        return 'UNCLEAR', ''
    if a.strip().upper() == 'NONE':
        return 'AGREE', 'NONE'
    picks = [p.strip().upper().strip('()') for p in a.replace(' and ', ',').split(',')]
    if not all(len(p) == 1 and p in aa.LETTERS[:len(item['options'])] for p in picks):
        return 'UNCLEAR', a
    others = [p for p in picks if aa.LETTERS.index(p) not in item['accept']]
    if not others:
        return 'AGREE', 'NONE'
    return 'DISAGREE', ', '.join('%s) %s' % (p, aa.plain(item['options'][aa.LETTERS.index(p)])) for p in others)


def load_items(games, field_map=None, banks=aa.BANKS):
    items, figure, shape, skipped = _load(games, field_map, banks)
    return [i for i in items if i['options'] is not None and len(i['options']) > len(i['accept'])], figure, shape, skipped


def write_report(rows, figure, shape, games, field_map, usage1, usage2, reports, run_dir):
    date = datetime.date.today().isoformat()
    path = os.path.join(reports, 'distractor-audit-%s%s.md' % (date, '-' + aa.REPORT_TAG if aa.REPORT_TAG else ''))
    per = {}
    for r in rows.values():
        c = per.setdefault(r['item']['slug'], {})
        s = aa.final_status(r)
        c[s] = c.get(s, 0) + 1
    out = ['# Distractor audit, %s (report only; nothing changed)' % date, '',
           'Options the game marks wrong that may be right. Pass 1 %s, pass 2 %s. A DISAGREE is a lead, not a verdict: '
           'check how the page marks before changing anything.' % (aa.PASS1_MODEL, aa.PASS2_MODEL), '',
           '| Game | Sent | Fair | Flagged | Unclear | Error |', '|---|---|---|---|---|---|']
    out += ['| %s | %d | %d | %d | %d | %d |' % (g, sum(c.values()), c.get('AGREE', 0) + c.get('RESOLVED', 0), c.get('DISAGREE', 0),
                                                c.get('UNCLEAR', 0), c.get('ERROR', 0)) for g, c in sorted(per.items())]
    out += ['', '## Flagged', '']
    for r in sorted(rows.values(), key=lambda r: (r['item']['slug'], r['item']['level'], r['item']['index'])):
        if aa.final_status(r) not in ('DISAGREE', 'UNCLEAR'):
            continue
        it = r['item']
        out += ['### %s, level %s, index %d: %s' % (it['slug'], it['level'], it['index'], r['a2'] or r['a1']), '',
                '```', user_text(it), '```', '', (r['t2'] or r['t1']).strip(), '']
    c1, c2 = aa.cost_of(usage1, 1), aa.cost_of(usage2, 2)
    out += ['Cost: pass 1 $%.2f, pass 2 $%.2f, total $%.2f.' % (c1, c2, c1 + c2), '']
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    return path


def install():
    aa.SYSTEM, aa.user_text, aa.classify, aa.load_items, aa.write_report = SYSTEM, user_text, classify, load_items, write_report
    aa.leak_check = lambda item, req: None   # the accepted option is named on purpose


def selftest():
    fails = []

    def check(name, ok):
        print('  %-60s %s' % (name, 'ok' if ok else 'FAILED'))
        if not ok:
            fails.append(name)
    item = dict(options=['2', '3', '4'], accept=[1], levels=['ks3'], text='1 + 2 = ?')
    check('NONE is fair', classify(item, 'FINAL: NONE')[0] == 'AGREE')
    check('a rejected option named is flagged', classify(item, 'FINAL: C')[0] == 'DISAGREE')
    check('naming only the accepted option is fair', classify(item, 'FINAL: B')[0] == 'AGREE')
    check('no final line is unclear', classify(item, 'all fine')[0] == 'UNCLEAR')
    check('the request names what the game accepts', user_text(dict(item, kind='mc_list')).endswith('THE GAME ACCEPTS: B'))
    print('selftest: ' + ('FAIL' if fails else 'PASS'))
    return 1 if fails else 0


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    install()
    aa.main()
