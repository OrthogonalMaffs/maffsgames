#!/usr/bin/env python3
# ci-line: MaffsCards daily result (scripts/set-maffscards-daily.py: the date, result, rounds and line Jon's Creator sheet sends are validated before games/maffscards/daily.json is written; every planted bad input refused; the history of Jon's results kept, one entry a date, a corrected day replacing its entry; the committed file is all nulls or a valid result, with a valid history that agrees with it) | --selftest && --check
# ci-deps: scripts/set-maffscards-daily.py games/maffscards/daily.json
r"""Write Jon's result for today's MaffsCards deal (contract DAILY-DEAL, 25 Nov 2026).

.github/workflows/maffscards-daily.yml runs this with the four fields Jon typed into his Creator sheet
(docs/apps-script-creator.md) or into the workflow's own Run workflow form. It validates them and writes
games/maffscards/daily.json, which the workflow then commits to main; the page (games/maffscards/index.html) reads
the file and shows the result only on the file's own UK date.

    python scripts/set-maffscards-daily.py --date 2026-11-26 --result won --rounds 14 --line="..."
    python scripts/set-maffscards-daily.py --date 26/11/2026 --result won --rounds 14      # the same day, typed the UK way
    python scripts/set-maffscards-daily.py --selftest      # planted bad inputs refused, good inputs written
    python scripts/set-maffscards-daily.py --check         # the committed daily.json is all nulls or a valid result

REFUSED (nothing is written, exit 1):
  date     not YYYY-MM-DD or D/M/YYYY, not a real date, or neither today nor yesterday in the UK (Europe/London);
  result   not "won" or "lost" (any case);
  rounds   not a whole number, or outside 10 to 100 for a win, 10 to 200 for a loss.

THE LINE is optional and is never a reason to refuse: it is written as null (so the page shows a line from its own
pool) when it is empty, longer than 240 characters, holds "<" or ">", or holds contact details. Line breaks and runs
of spaces become one space first.

THE DATE may be typed as YYYY-MM-DD or, with slashes, day first as in the UK: 26/11/2026 or 6/1/2027 (contract
DAILY-POLISH, 26 Nov 2026: the Run workflow form's first real run was refused for 26/11/2026). A slash date is
turned into YYYY-MM-DD before every check, and the file always holds YYYY-MM-DD. Nothing else is read as a date: not
dashes day first, not a two-digit year, not the year first with slashes.

Contact details: the repository has no personal-details check to call (the list the lanes scan with is private and
is kept outside this public repository on purpose), so the line is checked here for what can be recognised without
one: an e-mail address, a web address, an @name, or a run of seven or more digits (a phone number).

THE HISTORY (contract DAILY-RECORD, Jon 30 Nov 2026): the file also holds "history", every result Jon has sent, one
entry a date in date order: {"date": "YYYY-MM-DD", "result": "won" or "lost", "rounds": n}, by the same rules as the
day's result. The page shows Jon's running record from it (deals played and won, his average rounds to win and, from
20 deals, the spread of his winning rounds and his longest winning streak). Before it, each day's result overwrote the
last, so the record lived only in git; the history up to 30 Nov 2026 was rebuilt from the committed versions of this
file (the last one for each date). A good run reads the file's history (missing, or not a list: an empty list; an
entry that breaks the rules is dropped, with a NOTE), takes out any entry for its own date (a corrected result for a
day replaces the first, as 29 Nov 2026's three submissions did), adds its own, sorts by date and writes it with the
day's fields. A refused run writes nothing, so the history is untouched. The line is never kept in the history.

The UK date is worked out here, with no time zone database: British Summer Time runs from 01:00 UTC on the last
Sunday of March to 01:00 UTC on the last Sunday of October.
"""
import argparse
import contextlib
import datetime as dt
import io
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'games', 'maffscards', 'daily.json')
LINE_MAX = 240
ROUNDS = {'won': (10, 100), 'lost': (10, 200)}
TODAY = ('date', 'result', 'rounds', 'line')
EMPTY = {'date': None, 'result': None, 'rounds': None, 'line': None, 'history': []}
CONTACT = [
    ('an e-mail address', re.compile(r'[^\s@]+@[^\s@]+\.[^\s@]+')),
    ('a web address', re.compile(r'(?i)\b(?:https?://|www\.)\S+|\b[\w-]+\.(?:co\.uk|org\.uk|ac\.uk|sch\.uk|com|org|net|io|uk)\b')),
    ('an @name', re.compile(r'(?<!\w)@\w{2,}')),
    ('a phone number', re.compile(r'(?:\d[\s().+-]{0,2}){7,}')),
]


class Refused(Exception):
    pass


def last_sunday(year, month):
    d = dt.date(year, month, 31)                    # March and October both have 31 days
    return d - dt.timedelta(days=(d.weekday() + 1) % 7)


def uk_date(now):
    """The calendar date in the UK at `now` (an aware datetime)."""
    now = now.astimezone(dt.timezone.utc)
    on = dt.datetime.combine(last_sunday(now.year, 3), dt.time(1), dt.timezone.utc)
    off = dt.datetime.combine(last_sunday(now.year, 10), dt.time(1), dt.timezone.utc)
    return (now + dt.timedelta(hours=1 if on <= now < off else 0)).date()


def clean_line(text):
    """(the line to write or None, why it was dropped or None)."""
    line = re.sub(r'\s+', ' ', text or '').strip()
    if not line:
        return None, None
    if '<' in line or '>' in line:
        return None, 'it holds "<" or ">"'
    if len(line) > LINE_MAX:
        return None, 'it is %d characters, more than %d' % (len(line), LINE_MAX)
    for what, rx in CONTACT:
        if rx.search(line):
            return None, 'it holds %s' % what
    return line, None


def validate(date, result, rounds, line, now):
    """The record to write and a note about the line. Raises Refused with the reason."""
    typed = date = (date or '').strip()
    uk = re.fullmatch(r'([0-9]{1,2})/([0-9]{1,2})/([0-9]{4})', date)
    if uk:                                          # day first: 26/11/2026 is 2026-11-26
        date = '%s-%02d-%02d' % (uk.group(3), int(uk.group(2)), int(uk.group(1)))
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date):
        raise Refused('date %r is not YYYY-MM-DD or D/M/YYYY' % typed)
    try:
        day = dt.date.fromisoformat(date)
    except ValueError:
        raise Refused('date %r is not a real date' % typed)
    today = uk_date(now)
    if day not in (today, today - dt.timedelta(days=1)):
        raise Refused('date %s is neither today (%s) nor yesterday in the UK' % (date, today.isoformat()))
    result = (result or '').strip().lower()
    if result not in ROUNDS:
        raise Refused('result %r is not "won" or "lost"' % result)
    rounds = (rounds or '').strip()
    if not re.fullmatch(r'\d{1,4}', rounds):
        raise Refused('rounds %r is not a whole number' % rounds)
    n = int(rounds)
    lo, hi = ROUNDS[result]
    if not lo <= n <= hi:
        raise Refused('rounds %d is outside %d to %d for a game Jon %s' % (n, lo, hi, result))
    text, why = clean_line(line)
    return {'date': date, 'result': result, 'rounds': n, 'line': text}, why


def real_date(value):
    try:
        return isinstance(value, str) and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', value)) and bool(dt.date.fromisoformat(value))
    except ValueError:
        return False


def entry_faults(e):
    """Why a history entry breaks the rules; [] if it keeps them (the same rules as the day's result)."""
    if not isinstance(e, dict) or sorted(e) != ['date', 'result', 'rounds']:
        return ['%r is not exactly a date, result and rounds' % (e,)]
    bad = []
    if not real_date(e['date']):
        bad.append('date %r is not a real YYYY-MM-DD date' % (e['date'],))
    if e['result'] not in ROUNDS:
        bad.append('result %r is not "won" or "lost"' % (e['result'],))
    elif type(e['rounds']) is not int or not ROUNDS[e['result']][0] <= e['rounds'] <= ROUNDS[e['result']][1]:
        bad.append('rounds %r is not a whole number in range for a game Jon %s' % (e['rounds'], e['result']))
    return bad


def kept_history(record, path):
    """(the history to write with record, notes): the file's history, any entry for record's date replaced by record's."""
    try:
        with open(path, encoding='utf-8') as f:
            old = json.load(f)
    except (OSError, ValueError):
        old = None
    old = old.get('history') if isinstance(old, dict) else None
    notes, history = [], []
    for e in old if isinstance(old, list) else []:
        why = entry_faults(e)
        if why:
            notes.append('a history entry was dropped: %s' % '; '.join(why))
        elif e['date'] != record['date']:
            history.append(e)
    history.append({'date': record['date'], 'result': record['result'], 'rounds': record['rounds']})
    history.sort(key=lambda e: e['date'])
    return history, notes


def write(record, path):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(json.dumps(record, ensure_ascii=False) + '\n')


def check_file(path):
    """Why the file is not all nulls or a valid result; [] if it is."""
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError) as e:
        return ['%s does not read as JSON: %s' % (os.path.basename(path), e)]
    if not isinstance(d, dict) or sorted(d) != sorted(EMPTY):
        return ['daily.json does not hold exactly date, result, rounds, line and history']
    bad = []
    h = d['history']
    if not isinstance(h, list):
        bad.append('history %r is not a list' % (h,))
        h = []
    for e in h:
        bad.extend('history: %s' % why for why in entry_faults(e))
    dates = [e['date'] for e in h if isinstance(e, dict) and isinstance(e.get('date'), str)]
    if len(set(dates)) != len(dates):
        bad.append('history holds a date more than once: %s' % sorted({x for x in dates if dates.count(x) > 1}))
    if dates != sorted(dates):
        bad.append('history is not in date order')
    if all(d[k] is None for k in TODAY):
        return bad
    if not real_date(d['date']):
        bad.append('date %r is not a real YYYY-MM-DD date' % (d['date'],))
    if d['result'] not in ROUNDS:
        bad.append('result %r is not "won" or "lost"' % (d['result'],))
    elif type(d['rounds']) is not int or not ROUNDS[d['result']][0] <= d['rounds'] <= ROUNDS[d['result']][1]:
        bad.append('rounds %r is not a whole number in range for a game Jon %s' % (d['rounds'], d['result']))
    if d['line'] is not None and (not isinstance(d['line'], str) or clean_line(d['line']) != (d['line'], None)):
        bad.append('line %r is not null or a plain line this script would write' % (d['line'],))
    mine = [e for e in h if isinstance(e, dict) and e.get('date') == d['date']]
    if mine != [{'date': d['date'], 'result': d['result'], 'rounds': d['rounds']}]:
        bad.append("history's entry for %s is %r, not the day's result (%s in %r rounds)" % (d['date'], mine or 'missing', d['result'], d['rounds']))
    return bad


def selftest():
    utc = dt.timezone.utc
    ok = True

    def expect(what, cond):
        nonlocal ok
        print('  self-test %-58s %s' % (what, 'ok' if cond else '*** FAILED ***'))
        ok = ok and cond

    # the UK date across both clock changes (2027: BST from 28 March to 31 October)
    for stamp, want in (((2026, 11, 25, 23, 59), '2026-11-25'), ((2026, 11, 26, 0, 0), '2026-11-26'),
                        ((2027, 3, 28, 0, 59), '2027-03-28'), ((2027, 3, 28, 23, 30), '2027-03-29'),
                        ((2027, 6, 1, 22, 59), '2027-06-01'), ((2027, 6, 1, 23, 0), '2027-06-02'),
                        ((2027, 10, 30, 23, 30), '2027-10-31'), ((2027, 10, 31, 23, 30), '2027-10-31'),
                        ((2026, 3, 29, 23, 30), '2026-03-30'), ((2026, 10, 25, 23, 30), '2026-10-25')):
        got = uk_date(dt.datetime(*stamp, tzinfo=utc)).isoformat()
        expect('UK date at %04d-%02d-%02d %02d:%02d UTC is %s' % (stamp + (want,)), got == want)
    expect('last Sundays of March and October 2027', (last_sunday(2027, 3), last_sunday(2027, 10)) == (dt.date(2027, 3, 28), dt.date(2027, 10, 31)))

    now = dt.datetime(2026, 11, 26, 7, 30, tzinfo=utc)
    good = [
        (('2026-11-26', 'won', '14', ''), {'date': '2026-11-26', 'result': 'won', 'rounds': 14, 'line': None}),
        (('2026-11-25', 'lost', '31', ''), {'date': '2026-11-25', 'result': 'lost', 'rounds': 31, 'line': None}),
        ((' 2026-11-26 ', ' WON ', ' 10 ', None), {'date': '2026-11-26', 'result': 'won', 'rounds': 10, 'line': None}),
        (('2026-11-26', 'Won', '100', '  Beat that,\n Marvin.  '), {'date': '2026-11-26', 'result': 'won', 'rounds': 100, 'line': 'Beat that, Marvin.'}),
        (('2026-11-26', 'lost', '200', 'x' * 240), {'date': '2026-11-26', 'result': 'lost', 'rounds': 200, 'line': 'x' * 240}),
        (('2026-11-26', 'won', '12', "Jon took {N} rounds. Marvin isn't speaking to him."),
         {'date': '2026-11-26', 'result': 'won', 'rounds': 12, 'line': "Jon took {N} rounds. Marvin isn't speaking to him."}),
        (('2026-11-26', 'won', '12', 'Marvin recited the first 1,000 digits of pi. All 96 factors of nothing.'),
         {'date': '2026-11-26', 'result': 'won', 'rounds': 12, 'line': 'Marvin recited the first 1,000 digits of pi. All 96 factors of nothing.'}),
        # typed the UK way, day first with slashes (DAILY-POLISH): written as YYYY-MM-DD
        (('26/11/2026', 'won', '14', ''), {'date': '2026-11-26', 'result': 'won', 'rounds': 14, 'line': None}),
        (('25/11/2026', 'lost', '31', ''), {'date': '2026-11-25', 'result': 'lost', 'rounds': 31, 'line': None}),
        ((' 26/11/2026 ', 'won', '14', ''), {'date': '2026-11-26', 'result': 'won', 'rounds': 14, 'line': None}),
    ]
    for args, want in good:
        try:
            got = validate(*args, now=now)[0]
        except Refused as e:
            got = 'refused: %s' % e
        expect('good input %r' % (args[:3],), got == want)
    bad = [
        ('a date two days old', ('2026-11-24', 'won', '14', '')), ("tomorrow's date", ('2026-11-27', 'won', '14', '')),
        ('a date written day first', ('26-11-2026', 'won', '14', '')), ('a date that does not exist', ('2026-11-31', 'won', '14', '')),
        ('no date', ('', 'won', '14', '')), ('a date with more after it', ('2026-11-26x', 'won', '14', '')),
        ('a result that is neither', ('2026-11-26', 'draw', '14', '')), ('no result', ('2026-11-26', '', '14', '')),
        ('rounds not a number', ('2026-11-26', 'won', 'ten', '')), ('rounds with a decimal', ('2026-11-26', 'won', '14.5', '')),
        ('negative rounds', ('2026-11-26', 'won', '-14', '')), ('no rounds', ('2026-11-26', 'won', '', '')),
        ('a win in 9 rounds', ('2026-11-26', 'won', '9', '')), ('a win in 101 rounds', ('2026-11-26', 'won', '101', '')),
        ('a loss in 9 rounds', ('2026-11-26', 'lost', '9', '')), ('a loss in 201 rounds', ('2026-11-26', 'lost', '201', '')),
        ('slashes, the year first', ('2026/26/11', 'won', '14', '')), ('slashes, the month first (no month 26)', ('11/26/2026', 'won', '14', '')),
        ('slashes, a date that does not exist', ('31/11/2026', 'won', '14', '')), ('slashes, a two-digit year', ('26/11/26', 'won', '14', '')),
        ('slashes, a date two days old', ('24/11/2026', 'won', '14', '')), ("slashes, tomorrow's date", ('27/11/2026', 'won', '14', '')),
        ('slashes, more after the date', ('26/11/2026x', 'won', '14', '')), ('slashes and a dash', ('26/11-2026', 'won', '14', '')),
        ('slashes, a three-digit day', ('026/11/2026', 'won', '14', '')), ('slashes, no day', ('/11/2026', 'won', '14', '')),
    ]
    for what, args in bad:
        try:
            validate(*args, now=now)
            refused = False
        except Refused:
            refused = True
        expect('refused: %s' % what, refused)
    # just after UK midnight in summer, yesterday is still accepted and the day before is not
    summer = dt.datetime(2027, 6, 1, 23, 5, tzinfo=utc)       # 00:05 on 2 June in the UK
    for date, want in (('2027-06-02', True), ('2027-06-01', True), ('2027-05-31', False), ('2027-06-03', False)):
        try:
            validate(date, 'won', '14', '', now=summer)
            got = True
        except Refused:
            got = False
        expect('at 23:05 UTC on 1 June 2027, %s is %s' % (date, 'accepted' if want else 'refused'), got == want)
    # single digits, day first: 6/1/2027 is 6 January 2027, never 1 June
    january = dt.datetime(2027, 1, 6, 12, 0, tzinfo=utc)
    for date, want in (('6/1/2027', '2027-01-06'), ('06/01/2027', '2027-01-06'), ('5/1/2027', '2027-01-05'), ('1/6/2027', None), ('4/1/2027', None)):
        try:
            got = validate(date, 'won', '14', '', now=january)[0]['date']
        except Refused:
            got = None
        expect('on 6 January 2027, %s is %s' % (date, 'written as %s' % want if want else 'refused'), got == want)
    lines = [
        ('a tag', 'Marvin <b>lost</b>.'), ('a lone "<"', '9 < 10, Marvin.'), ('a lone ">"', '10 > 9, Marvin.'),
        ('241 characters', 'x' * 241), ('an e-mail address', 'Tell marvin@example.com he lost.'),
        ('a web address', 'See https://example.com/marvin'), ('a bare web address', 'See example.co.uk for more.'),
        ('an @name', 'Follow @marvin for excuses.'), ('a phone number', 'Call Marvin on 07700 900123.'),
    ]
    for what, text in lines:
        try:
            rec, why = validate('2026-11-26', 'won', '14', text, now=now)
        except Refused:
            rec, why = {'line': 'refused'}, None
        expect('line dropped, the result still written: %s' % what, rec['line'] is None and bool(why) and rec.get('rounds') == 14)
    for text in ('', '   ', '\n'):
        expect('an empty line (%r) is null with no complaint' % text, clean_line(text) == (None, None))

    # the file: written, read back, and judged by --check; a refusal leaves the file as it was
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, 'daily.json')
        write(EMPTY, path)
        expect('the all-null file passes --check', check_file(path) == [])
        before = open(path, encoding='utf-8').read()
        quiet = io.StringIO()                       # the two runs' own lines are not part of the self-test's report
        with contextlib.redirect_stdout(quiet):
            status = main(['--date', '2026-11-24', '--result', 'won', '--rounds', '14', '--out', path, '--now', '2026-11-26T07:30:00+00:00'])
        expect('a refused run exits 1 and leaves the file untouched', status == 1 and open(path, encoding='utf-8').read() == before)
        with contextlib.redirect_stdout(quiet):
            status = main(['--date', '2026-11-26', '--result', 'won', '--rounds', '14', '--line=Beat {N}, Marvin says.', '--out', path,
                           '--now', '2026-11-26T07:30:00+00:00'])
        got = json.load(open(path, encoding='utf-8'))
        expect('a good run exits 0 and writes the result', status == 0 and got == {'date': '2026-11-26', 'result': 'won', 'rounds': 14, 'line': 'Beat {N}, Marvin says.',
                                                                               'history': [{'date': '2026-11-26', 'result': 'won', 'rounds': 14}]})
        expect('the written file passes --check', check_file(path) == [])
        with contextlib.redirect_stdout(quiet):
            status = main(['--date', '25/11/2026', '--result', 'lost', '--rounds', '31', '--out', path, '--now', '2026-11-26T07:30:00+00:00'])
        got = json.load(open(path, encoding='utf-8'))
        expect('a run with --date 25/11/2026 writes "date": "2026-11-25"', status == 0 and {k: got[k] for k in TODAY} == {'date': '2026-11-25', 'result': 'lost', 'rounds': 31, 'line': None})
        expect('...and adds 25 Nov before 26 Nov in the history', got['history'] == [{'date': '2026-11-25', 'result': 'lost', 'rounds': 31},
                                                                                     {'date': '2026-11-26', 'result': 'won', 'rounds': 14}])
        expect('that file passes --check', check_file(path) == [])
        raw = open(path, 'rb').read()
        expect('the written file is one line ending in a line feed', raw.endswith(b'\n') and raw.count(b'\n') == 1 and b'\r' not in raw)
        h26 = ', "history": [{"date": "2026-11-26", "result": "won", "rounds": 14}]}'
        for what, body in (('not JSON', '{'), ('a missing key', '{"date": null, "result": null, "rounds": null, "history": []}'),
                           ('no history (the old shape)', '{"date": "2026-11-26", "result": "won", "rounds": 14, "line": null}'),
                           ('a result with no date', '{"date": null, "result": "won", "rounds": 14, "line": null, "history": []}'),
                           ('rounds as text', '{"date": "2026-11-26", "result": "won", "rounds": "14", "line": null' + h26),
                           ('a win in 9 rounds', '{"date": "2026-11-26", "result": "won", "rounds": 9, "line": null' + h26),
                           ('a line with a tag', '{"date": "2026-11-26", "result": "won", "rounds": 14, "line": "<b>x</b>"' + h26),
                           ('a 241-character line', '{"date": "2026-11-26", "result": "won", "rounds": 14, "line": "%s"' % ('x' * 241) + h26)):
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(body)
            expect('--check refuses a file with %s' % what, bool(check_file(path)))

        # DAILY-RECORD: the history. Each case starts from a file written here, then runs the script as the workflow does.
        def put(obj):
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(json.dumps(obj) + '\n')

        def run(date, result, rounds, at='2026-11-29T09:00:00+00:00'):
            with contextlib.redirect_stdout(io.StringIO()):
                return main(['--date', date, '--result', result, '--rounds', rounds, '--out', path, '--now', at])

        def read():
            return json.load(open(path, encoding='utf-8'))
        e = lambda d, r, n: {'date': d, 'result': r, 'rounds': n}      # noqa: E731
        start = {'date': '2026-11-27', 'result': 'won', 'rounds': 15, 'line': None, 'history': [e('2026-11-26', 'lost', 19), e('2026-11-27', 'won', 15)]}
        put(start)
        expect('a history of two results passes --check', check_file(path) == [])
        status = run('2026-11-29', 'won', '12')
        expect('a new date is added, in date order', status == 0 and read()['history'] == [e('2026-11-26', 'lost', 19), e('2026-11-27', 'won', 15), e('2026-11-29', 'won', 12)])
        status = run('2026-11-29', 'won', '10')
        got = read()
        expect('a second result for the same date replaces the first', status == 0 and got['history'] == [e('2026-11-26', 'lost', 19), e('2026-11-27', 'won', 15), e('2026-11-29', 'won', 10)]
               and {k: got[k] for k in TODAY} == {'date': '2026-11-29', 'result': 'won', 'rounds': 10, 'line': None})
        status = run('2026-11-28', 'lost', '40')
        expect("yesterday's result is put before today's", status == 0 and [x['date'] for x in read()['history']] == ['2026-11-26', '2026-11-27', '2026-11-28', '2026-11-29'])
        expect('that file passes --check', check_file(path) == [])
        before = open(path, encoding='utf-8').read()
        for args in (('2026-11-26', 'won', '14'), ('2026-11-29', 'won', '9'), ('2026-11-29', 'draw', '14')):
            status = run(*args)
            expect('a refused run (%s, %s, %s) leaves the history untouched' % args, status == 1 and open(path, encoding='utf-8').read() == before)
        put({'date': '2026-11-27', 'result': 'won', 'rounds': 15, 'line': None})
        status = run('2026-11-29', 'won', '10')
        expect('a file without history (the old shape) gains a one-entry history', status == 0 and read()['history'] == [e('2026-11-29', 'won', 10)])
        put({'date': None, 'result': None, 'rounds': None, 'line': None, 'history': 'lots'})
        status = run('2026-11-29', 'won', '10')
        expect('a history that is not a list is read as empty', status == 0 and read()['history'] == [e('2026-11-29', 'won', 10)])
        put(dict(start, history=[e('2026-11-26', 'lost', 19), e('2026-11-27', 'won', 9), 'junk']))
        with contextlib.redirect_stdout(io.StringIO()) as said:
            status = main(['--date', '2026-11-29', '--result', 'won', '--rounds', '10', '--out', path, '--now', '2026-11-29T09:00:00+00:00'])
        expect('an entry that breaks the rules is dropped, with a NOTE', status == 0 and read()['history'] == [e('2026-11-26', 'lost', 19), e('2026-11-29', 'won', 10)]
               and said.getvalue().count('NOTE  a history entry was dropped') == 2)
        put(dict(EMPTY, history=[e('2026-11-26', 'lost', 19)]))
        expect('nulls for today with a history pass --check', check_file(path) == [])
        hist = start['history']
        for what, obj in (('a date twice in the history', dict(start, history=hist[:1] + hist)),
                          ('a history out of date order', dict(start, history=hist[::-1])),
                          ('a history entry with a bad result', dict(start, history=[e('2026-11-26', 'drew', 19), hist[1]])),
                          ('a history entry with rounds out of range', dict(start, history=[e('2026-11-26', 'lost', 201), hist[1]])),
                          ('a history win in 9 rounds', dict(start, history=[e('2026-11-26', 'won', 9), hist[1]])),
                          ('a history entry with a line', dict(start, history=[dict(hist[0], line='x'), hist[1]])),
                          ('a history entry with a date that does not exist', dict(start, history=[e('2026-11-31', 'lost', 19), hist[1]])),
                          ('a history that is not a list', dict(start, history={'2026-11-27': 15})),
                          ("a today that disagrees with its history entry", dict(start, rounds=16)),
                          ("a today with no history entry", dict(start, history=hist[:1]))):
            put(obj)
            expect('--check refuses %s' % what, bool(check_file(path)))
    print('self-test: %s' % ('PASS' if ok else 'FAILED'))
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--date', default='')
    ap.add_argument('--result', default='')
    ap.add_argument('--rounds', default='')
    ap.add_argument('--line', default='')
    ap.add_argument('--out', default=OUT, help='the file to write (default: games/maffscards/daily.json)')
    ap.add_argument('--now', help='an ISO date and time to use as now (tests only)')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--check', action='store_true', help='judge the committed daily.json; write nothing')
    args = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError, io.UnsupportedOperation):
        pass
    if args.selftest:
        return selftest()
    if args.check:
        bad = check_file(args.out)
        for b in bad:
            print('FAIL  ' + b)
        print('FAILED' if bad else 'OK: games/maffscards/daily.json is all nulls or a valid result, with a valid history')
        return 1 if bad else 0
    now = dt.datetime.fromisoformat(args.now) if args.now else dt.datetime.now(dt.timezone.utc)
    try:
        record, why = validate(args.date, args.result, args.rounds, args.line, now)
    except Refused as e:
        print('FAIL  refused, nothing written: %s' % e)
        return 1
    record['history'], notes = kept_history(record, args.out)
    write(record, args.out)
    for note in notes:
        print('NOTE  ' + note)
    print('history: %d results, %d won' % (len(record['history']), sum(e['result'] == 'won' for e in record['history'])))
    print('written: Jon %s on %s in %d rounds; %s' % (record['result'], record['date'], record['rounds'],
          'with his line (%d characters)' % len(record['line']) if record['line'] else 'no line, so the page uses its own'))
    if why:
        print('NOTE  the line was not used (the page shows one of its own): %s' % why)
    return 0


if __name__ == '__main__':
    sys.exit(main())
