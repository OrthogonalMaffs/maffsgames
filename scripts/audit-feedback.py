#!/usr/bin/env python3
"""Feedback audit: does each item's worked working, named-slip line and Why text agree with the marked answer and with
each other? (API-AUDITS 1, Jon, 17 Dec 2026; run from 18 Dec 2026.) Report only: nothing in a bank or page changes.

WHAT IT DOES
------------
The answer audit (scripts/audit-answers.py) asks whether the KEY is right. This asks the other question: a right answer
beside a wrong explanation is the fault sought. For every question of every game in audit-answers.py's FIELD_MAP that has
feedback fields (the fields FIELD_MAP calls "strip": steps, working, hints, misconception, explanation, reason ...), it
sends Claude the question as the student reads it, the answer the game marks correct, and the feedback text the student is
shown, labelled by field, and asks whether:

  1. the working reaches the marked answer, and every line of it is right (arithmetic, algebra, units, rounding);
  2. each hint, named slip ("you divided instead of multiplying") and explanation is a true statement about this question,
     and about the option it is attached to where it names one;
  3. no two lines contradict each other, or the question, or the marked answer.

It ends on one fixed line: "FINAL: OK" or "FINAL: FAULT". Pass 1 is claude-sonnet-5-5 through one Message Batch; pass 2 is
claude-opus-5-5 on pass 1's FAULT and UNCLEAR only. Final status per item: OK, RESOLVED (pass 1 said FAULT, Opus says OK),
FAULT (Opus says FAULT too), UNCLEAR, ERROR. A FAULT IS A LEAD, NOT A VERDICT: Claude can be wrong about a line, and Project
Claude and Jon triage each one against the game before anything changes.

It reuses audit-answers.py's machinery unchanged (the key file and its mode check, the Batch API, the shared $60 cap through
--max-usd, the raw results in data/audit/, the usage-based cost); only the prompt, the verdict and the report differ. A game
whose working the banks cannot give (a generated question: read_method "unreadable") has no items and is not covered; its
verifier proves its working instead. A question whose game keeps no feedback field is listed as "not audited (shape)".

It never runs in CI: it declares no ci-line, and it needs Jon's own API key. The key is never printed, logged or committed.

    python -X utf8 scripts/audit-feedback.py --dry-run [--game SLUG ...]
    python -X utf8 scripts/audit-feedback.py [--game SLUG ...] [--max-usd N] [--tag fb1]
    python -X utf8 scripts/audit-feedback.py --selftest
Report: docs/audits/feedback-audit-<date>[-<tag>].md
"""
import argparse
import datetime
import importlib.util
import os
import re
import sys
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('audit_answers', os.path.join(HERE, 'audit-answers.py'))
aa = importlib.util.module_from_spec(_spec)
sys.modules['audit_answers'] = aa
_spec.loader.exec_module(aa)

SYSTEM = """You are independently checking the FEEDBACK in a maths revision game for UK students (KS3 to A-Level, \
Core Maths and Level 4). After a student answers, the game shows worked steps, hints, named slips (what a wrong \
option's error was) and an explanation of why. You are given the question, the answer the game marks as correct, and \
that feedback text, each line labelled by its field. Text between $...$ or written as LaTeX is KaTeX source that the \
student sees rendered.

Work the question yourself first, then read the feedback as a careful teacher would. Decide whether:
1. the working reaches the marked answer, and every line of it is right (arithmetic, algebra, units, rounding);
2. each hint, named slip and explanation is a true statement about this question, and about the option it names;
3. no two lines contradict each other, the question, or the marked answer.

Be specific and brief: say which field and which line, and why. A line that is merely terse, informal or incomplete is \
not a fault; a line that is false, misleading or contradicts the marked answer is. If the marked answer itself looks \
wrong, say so as a fault too.

End your reply with exactly one final line: "FINAL: OK" if the feedback is correct and consistent, or \
"FINAL: FAULT" if any line is wrong or inconsistent (the reason goes in the lines before it). Nothing may follow it."""


def feedback_text(q, entry):
    """The labelled feedback lines for one bank item: every field FIELD_MAP strips, as the student would be shown it."""
    out = []
    for f in entry['strip']:
        v = q.get(f)
        if v in (None, '', [], {}):
            continue
        lines = [aa.plain(s) for s in aa.flat_strings(v) if str(s).strip()]
        if lines:
            out.append('[%s]\n%s' % (f, '\n'.join(lines)))
    return '\n\n'.join(out)


_orig_make_item = aa.make_item


def make_item(slug, entry, level, index, q, all_levels):
    if slug == 'higher-power':   # the game compares two cards: no precision is asked of the student
        entry = dict(entry, text=['=The card shows this value; the student says which of two cards is higher.', 'display'])
    fb = feedback_text(q, dict(entry, strip=[f.split('.')[0] if '.' in f else f for f in entry['strip']]))
    if not fb:
        raise ValueError('no feedback field on this item')
    item = _orig_make_item(slug, entry, level, index, q, all_levels)
    item['feedback'] = fb
    return item


def user_text(item):
    lines = ['Level: %s' % ', '.join(item['levels']), '', 'QUESTION', item['text']]
    if item['options'] is not None:
        lines += ['', 'Options:'] + ['%s) %s' % (aa.LETTERS[i], aa.plain(o)) for i, o in enumerate(item['options'])]
    marked = item['key_display']
    if item['options'] is not None and len(item['accept'] or []) > 1:   # every answer the game accepts, not only the first
        marked = 'any one of: ' + '; '.join('%s) %s' % (aa.LETTERS[i], aa.plain(item['options'][i])) for i in item['accept'])
    lines += ['', 'MARKED CORRECT BY THE GAME: %s' % marked, '', 'FEEDBACK SHOWN TO THE STUDENT', item['feedback']]
    return '\n'.join(lines)


def classify(item, text):
    a = aa.final_answer(text)
    if a is None:
        return 'UNCLEAR', ''
    u = a.upper().strip()
    if u == 'OK':
        return 'AGREE', 'OK'
    if u.startswith('FAULT'):
        return 'DISAGREE', 'FAULT'
    return 'UNCLEAR', a


def no_leak_check(item, req):
    """The answer audit's leak check refuses a request carrying a stripped field; here sending the feedback and the key
    is the point, so it does not apply. The key file is still never read into a request."""
    return None


def final_label(row):
    return {'AGREE': 'OK', 'RESOLVED': 'RESOLVED', 'DISAGREE': 'FAULT', 'UNCLEAR': 'UNCLEAR', 'ERROR': 'ERROR'}[aa.final_status(row)]


def write_report(rows, figure, shape, games, field_map, usage1, usage2, reports, run_dir):
    os.makedirs(reports, exist_ok=True)
    date = datetime.date.today().isoformat()
    stem = 'feedback-audit-%s%s' % (date, '-' + aa.REPORT_TAG if aa.REPORT_TAG else '')
    path = os.path.join(reports, stem + '.md')
    k = 1
    while os.path.exists(path):
        k += 1
        path = os.path.join(reports, '%s-run%d.md' % (stem, k))
    S = ('OK', 'RESOLVED', 'FAULT', 'UNCLEAR', 'ERROR')
    per = {}
    for r in rows.values():
        per.setdefault(r['item']['slug'], {s: 0 for s in S})[final_label(r)] += 1
    L = ['# Feedback audit (%s)' % date, '',
         'Made by `scripts/audit-feedback.py` (contract API-AUDITS 1). Pass 1 %s, pass 2 %s on pass 1\'s FAULT and UNCLEAR. '
         '**A FAULT is a lead for review, not a verdict.** Raw results: `%s`. Nothing in any bank or page changes.'
         % (aa.PASS1_MODEL, aa.PASS2_MODEL, os.path.relpath(run_dir, aa.REPO)), '',
         '| Game | Sent | OK | Resolved | Fault | Unclear | Error | Not audited (no feedback or figure) |',
         '|---|---|---|---|---|---|---|---|']
    for slug in games:
        if slug not in per and not any(f['slug'] == slug for f in figure + shape):
            continue
        c = per.get(slug, {s: 0 for s in S})
        na = sum(1 for f in figure + shape if f['slug'] == slug)
        L.append('| %s | %d | %d | %d | %d | %d | %d | %d |' % (slug, sum(c.values()), c['OK'], c['RESOLVED'], c['FAULT'],
                                                              c['UNCLEAR'], c['ERROR'], na))
    L += ['', '## Faults and unclear replies', '']
    bad = [r for r in rows.values() if final_label(r) in ('FAULT', 'UNCLEAR', 'ERROR')]
    if not bad:
        L.append('None.')
    for r in sorted(bad, key=lambda r: (r['item']['slug'], r['item']['level'], r['item']['index'])):
        it = r['item']
        L += ['### %s: %s, level %s, index %d (%s)' % (it['slug'], final_label(r), it['level'], it['index'], 'bank array index'),
              '', '**Question as sent:**', '', '```', it['text'], '```', '',
              '**Marked correct:** %s' % it['key_display'], '', '**Feedback shown:**', '', '```', it['feedback'], '```', '',
              '**Sonnet:** %s' % (r['a1'] or r['p1']), '', r['t1'].strip(), '']
        if r['p2']:
            L += ['**Opus:** %s' % (r['a2'] or r['p2']), '', r['t2'].strip(), '']
    L += ['## Not audited', '']
    na = figure + shape
    if na:
        for slug in games:
            n = [f for f in na if f['slug'] == slug]
            if n:
                L.append('- %s: %d (%s)' % (slug, len(n), 'a drawn question, or no feedback field on the item'))
    else:
        L.append('None.')
    c1, c2 = aa.cost_of(usage1, 1), aa.cost_of(usage2, 2)
    L += ['', '## Tokens and cost (from the API\'s usage figures, batch prices)', '',
          '| Pass | Model | Input tokens | Output tokens | Cost |', '|---|---|---|---|---|',
          '| 1 | %s | %d | %d | $%.2f |' % (aa.PASS1_MODEL, usage1['input_tokens'], usage1['output_tokens'], c1),
          '| 2 | %s | %d | %d | $%.2f |' % (aa.PASS2_MODEL, usage2['input_tokens'], usage2['output_tokens'], c2), '',
          'Total: $%.2f.' % (c1 + c2), '']
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L))
    return path


def install():
    aa.SYSTEM = SYSTEM
    aa.user_text = user_text
    aa.classify = classify
    aa.leak_check = no_leak_check
    aa.make_item = make_item
    aa.write_report = write_report


def selftest():
    install()
    fails = []

    def check(name, ok):
        print('  %-72s %s' % (name, 'ok' if ok else 'FAILED'))
        if not ok:
            fails.append(name)
    check('FINAL: OK is AGREE', classify({}, 'fine\nFINAL: OK')[0] == 'AGREE')
    check('FINAL: FAULT is DISAGREE', classify({}, 'step 2 is wrong\nFINAL: FAULT')[0] == 'DISAGREE')
    check('no FINAL line is UNCLEAR, never agreement', classify({}, 'looks fine to me')[0] == 'UNCLEAR')
    check('another FINAL word is UNCLEAR', classify({}, 'FINAL: MAYBE')[0] == 'UNCLEAR')
    entry = dict(text=['q'], kind='mc_plus', options='d', key='c', strip=['steps', 'why'], figure=[])
    q = dict(q='2 + 3 = ?', c='5', d=['4', '6', '23'], steps=['2 + 3 = 6'], why='Add the numbers.')
    item = make_item('plant', entry, 'ks3', 0, q, ['ks3'])
    txt = user_text(item)
    check('the request carries the question, the key and every labelled feedback line',
          '2 + 3 = ?' in txt and 'MARKED CORRECT BY THE GAME: 5' in txt and '[steps]' in txt and '2 + 3 = 6' in txt and '[why]' in txt)
    try:
        make_item('plant', entry, 'ks3', 1, dict(q='x', c='1', d=['2']), ['ks3'])
        check('an item with no feedback is not sent', False)
    except ValueError:
        check('an item with no feedback is not sent', True)
    two = make_item('plant', dict(text=['q'], kind='mc_index', options='o', key='c', accept='a', strip=['why'], figure=[]), 'ks3', 2,
                    dict(q='Which?', o=['yes, x', 'no', 'yes, y'], c=0, a=[2], why='1/10 < 1/2, despite 10 > 2'), ['ks3'])
    check('every accepted answer is sent', 'any one of: A) yes, x; C) yes, y' in user_text(two))
    check('plain text with < and > is not stripped as a tag', '1/10 < 1/2, despite 10 > 2' in user_text(two))
    check('a real tag is still stripped', aa.plain('<strong>a</strong><br/>b') == 'a\nb')
    src = open(os.path.abspath(__file__), encoding='utf-8').read()
    import io, tokenize
    names = {t.string for t in tokenize.generate_tokens(io.StringIO(src).readline) if t.type == tokenize.NAME}
    check('this script never reads the environment', not names & {'environ', 'getenv', 'putenv'})
    print('selftest: %s' % ('FAILED: ' + '; '.join(fails) if fails else 'PASS'))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--game', action='append', help='limit the run to this game (repeatable)')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--max-usd', type=float, default=50.0)
    ap.add_argument('--key-file', default=aa.DEFAULT_KEY_FILE)
    ap.add_argument('--batch-id')
    ap.add_argument('--pass2-batch-id')
    ap.add_argument('--assume-out1', type=int, default=700, help='assumed output tokens a pass 1 reply (estimate only)')
    ap.add_argument('--assume-out2', type=int, default=2500, help='assumed output tokens a pass 2 reply (estimate only)')
    ap.add_argument('--tag', default='', help='put this in the report file name: feedback-audit-<date>-<tag>.md')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    if a.selftest:
        return selftest()
    install()
    aa.REPORT_TAG = re.sub(r'[^A-Za-z0-9]', '', a.tag)
    if not a.game:
        a.game = sorted(g for g, e in aa.FIELD_MAP.items() if e.get('strip'))
    try:
        aa.audit(a)
    except aa.AuditError as e:
        print('REFUSED: %s' % e)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
