#!/usr/bin/env python3
"""Does every dated entry on /updates/ sit under its own month?

    python scripts/check-updates-months.py               # CI: the real page
    python scripts/check-updates-months.py --selftest    # CI: the plants below, each caught
    python scripts/check-updates-months.py --page FILE   # testing

updates/index.html is a list of month sections, newest first: <section class="month" id="YYYY-MM"> with
<h2>Month YYYY</h2> and its own lists (New, Corrected, ...). Every PR that changes what a student or teacher sees
adds a dated line (AGENTS.md), "<li><strong>D Mon YYYY:</strong> ...". On 1 Dec 2026 the first two December lines
(#956, #957) were put at the top of November's list: there was no December section, and nothing compared an
entry's date with the section it was in (contract UPDATES-MONTHS, Jon, 1 Dec 2026; canon 12).

Fails if:
  (a) an entry whose text starts "D Mon YYYY:" is not inside the section whose id is that YYYY-MM. The message names
      the entry and, where the month has no section yet, says to create it at the top;
  (b) a section's id is not YYYY-MM, is used twice, or the sections are not newest first;
  (c) a section's <h2> does not name its id's month ("December 2026" for 2026-12);
  (d) within one list (<ul>), the dated entries are not newest first (equal dates are fine);
  (u) an entry links or names a game that has never been listed: one in the roster's Unlisted section that is not in
      LISTED_ONCE (Jon, 20 Dec 2026). Its line goes in with the PR that lists it; canon 12.
An entry with no leading date (October 2026 and earlier) is allowed anywhere. An entry that starts like a date
this check cannot read ("1 December 2026:", "1-3 Nov 2026:", "31 Nov 2026:") fails: it is never guessed.

Stdlib only; under a second. The self-test plants each fault on a small page of its own (FIXTURE), through
scripts/plant_common.py, so a plant can never go stale as the real page grows.
"""
import argparse
import datetime
import html.parser
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plant_common as pc  # noqa: E402

PAGE = os.path.join(os.path.dirname(HERE), 'updates', 'index.html')
SHORT = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')
LONG = ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
        'December')
import bank_common as _bc  # noqa: E402  RULES-MOVE: the roster's one path
ROSTER = os.path.join(os.path.dirname(HERE), *_bc.ROSTER_REL.split('/'))
# Unlisted games that were listed first: their older lines stay. A game unlisted after being listed is added here.
LISTED_ONCE = ('curling-friction', 'graph-sketcher', 'glorious-gantt')
# A renamed game's old address still announces it.
OLD_SLUGS = {'bracket-factor': ('hc-factor',)}
DATED = re.compile(r'(\d{1,2}) (%s) (\d{4}):' % '|'.join(SHORT))
# Starts like a date, whatever its form: a day (or a range of days), a word, a year.
DATE_LIKE = re.compile(r'\d{1,2}(?:st|nd|rd|th)?\s*(?:[-–—]\s*\d{1,2}\s*)?[A-Za-z]{3,9}\.?,? \d{4}\b')
SECTION_ID = re.compile(r'(\d{4})-(0[1-9]|1[0-2])')


def month_name(ym):
    return '%s %d' % (LONG[ym[1] - 1], ym[0])


def section_tag(ym):
    return '<section class="month" id="%04d-%02d"> with <h2>%s</h2>' % (ym[0], ym[1], month_name(ym))


def never_listed(roster=None):
    """{slug: name} of the Unlisted section's games that have never been listed."""
    if roster is None:
        roster = open(ROSTER, encoding='utf-8').read()
    out, inside = {}, False
    for line in roster.split('\n'):
        if line.startswith('## '):
            inside = line.startswith('## Unlisted')
        m = re.match(r'\| \d+ \| ([^|]+?) \| `([a-z0-9-]+)` \|', line)
        if m and inside and m.group(2) not in LISTED_ONCE:
            out[m.group(2)] = m.group(1)
    return out


def names_game(entry, slug, name):
    """Does the entry link the game (now or under an old slug), or say its name (with or without "The")?"""
    if any('/games/%s/' % s in h for h in entry['links'] for s in (slug,) + OLD_SLUGS.get(slug, ())):
        return True
    plain = re.sub(r'^The ', '', name.strip('*_ ')).rstrip('?!. ')
    return re.search(r'(?<!\w)%s(?!\w)' % re.escape(plain), entry['text']) is not None


class Page(html.parser.HTMLParser):
    """sections: [{id, line, h2}]; entries: [{line, text, section (index or None), list (number)}]."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sections, self.entries = [], []
        self.section = None          # index into sections while inside one
        self.depth = 0               # <section> nesting inside the month section
        self.lists = 0
        self.in_h2 = False
        self.entry = None

    def close_entry(self):
        if self.entry is not None:
            self.entry['text'] = ' '.join(''.join(self.entry.pop('parts')).split())
            self.entries.append(self.entry)
            self.entry = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and self.entry is not None:
            self.entry['links'].append(a.get('href') or '')
        if tag == 'section':
            if self.section is None and 'month' in (a.get('class') or '').split():
                self.sections.append({'id': a.get('id') or '', 'line': self.getpos()[0], 'h2': None})
                self.section, self.depth = len(self.sections) - 1, 0
            elif self.section is not None:
                self.depth += 1
        elif tag == 'h2' and self.section is not None and self.sections[self.section]['h2'] is None:
            self.in_h2 = True
            self.sections[self.section]['h2'] = ''
        elif tag in ('ul', 'ol'):
            self.lists += 1
        elif tag == 'li':
            self.close_entry()
            self.entry = {'line': self.getpos()[0], 'parts': [], 'links': [], 'section': self.section, 'list': self.lists}

    def handle_endtag(self, tag):
        if tag == 'section' and self.section is not None:
            if self.depth:
                self.depth -= 1
            else:
                self.close_entry()
                self.section = None
        elif tag == 'h2':
            self.in_h2 = False
        elif tag in ('li', 'ul', 'ol'):
            self.close_entry()

    def handle_data(self, data):
        if self.in_h2:
            self.sections[self.section]['h2'] += data
        if self.entry is not None:
            self.entry['parts'].append(data)


def check(src, name='updates/index.html', unlisted=None):
    """Every fault on the page, as [(kind, message)]; kind is 'a', 'b', 'c', 'd', 'u' or 'date'."""
    unlisted = never_listed() if unlisted is None else unlisted
    page = Page()
    page.feed(src)
    page.close()
    page.close_entry()
    out = []
    ids = []                                              # each section's (year, month), or None
    for s in page.sections:
        m = SECTION_ID.fullmatch(s['id'])
        ym = (int(m.group(1)), int(m.group(2))) if m else None
        where = '%s:%d: section id="%s"' % (name, s['line'], s['id'])
        if ym is None:
            out.append(('b', '%s: a month section\'s id is YYYY-MM' % where))
        elif ym in ids:
            out.append(('b', '%s: this id is used twice; each month has one section' % where))
        else:
            last = [i for i in ids if i is not None]
            if last and ym > last[-1]:
                out.append(('b', '%s: the sections are newest first, and this one is newer than id="%04d-%02d" above it'
                            % ((where,) + last[-1])))
            h2 = ' '.join((s['h2'] or '').split())
            if h2 != month_name(ym):
                out.append(('c', '%s: its <h2> reads "%s"; it must name the id\'s month, "%s"' % (where, h2, month_name(ym))))
        ids.append(ym)
    have = {i for i in ids if i is not None}
    newest = {}                                           # list number -> the last dated entry seen in it
    for e in page.entries:
        text = e['text']
        where = '%s:%d: "%s"' % (name, e['line'], text[:70] + ('...' if len(text) > 70 else ''))
        for slug, game in sorted(unlisted.items()):
            if names_game(e, slug, game):
                out.append(('u', '%s names %s, which has never been listed: its line goes in with the PR that lists it'
                            % (where, slug)))
        m = DATED.match(text)
        date = None
        if m:
            try:
                date = datetime.date(int(m.group(3)), SHORT.index(m.group(2)) + 1, int(m.group(1)))
            except ValueError:
                pass
        if date is None:
            if m or DATE_LIKE.match(text):
                out.append(('date', '%s: the date cannot be read; an entry\'s date is written "D Mon YYYY:", '
                            'e.g. "1 Dec 2026:"' % where))
            continue
        ym = (date.year, date.month)
        inside = ids[e['section']] if e['section'] is not None else None
        if inside != ym:
            now = ('sits under %s (id="%04d-%02d")' % ((month_name(inside),) + inside) if inside
                   else 'is not inside a month section')
            fix = ('move it to the section with id="%04d-%02d"' % ym if ym in have
                   else 'that month has no section yet: create %s at the top, above the newest month, and put it there'
                   % section_tag(ym))
            out.append(('a', '%s is dated %s but %s; %s' % (where, month_name(ym), now, fix)))
        before = newest.get(e['list'])
        if before and date > before[0]:
            out.append(('d', '%s is newer than the entry above it in the same list (%s); a list is newest first'
                        % (where, before[1])))
        newest[e['list']] = (date, m.group(0)[:-1])
    return out


FIXTURE = '''<main>
<section class="month" id="2026-12">
<h2>December 2026</h2>

<h3>New</h3>
<ul>
  <li><strong>2 Dec 2026:</strong> <strong><a href="/games/a/">A</a>:</strong> second.</li>
  <li><strong>1 Dec 2026:</strong> <strong><a href="/games/a/">A</a>:</strong> first.</li>
</ul>
</section>

<section class="month" id="2026-11">
<h2>November 2026</h2>

<p>Words about the month.</p>

<h3>New</h3>
<ul>
  <li><strong>30 Nov 2026:</strong> <strong><a href="/games/b/">B</a>:</strong> last of the month.</li>
  <li><strong>30 Nov 2026:</strong> the same day again.</li>
  <li><strong>3 Nov 2026:</strong> early in the month.</li>
</ul>

<h3>Corrected</h3>
<ul>
  <li><strong>25 Nov 2026:</strong> a correction, newer than the list above ends on.</li>
</ul>
</section>

<section class="month" id="2026-10">
<h2>October 2026</h2>

<h3>New</h3>
<ul>
  <li><strong><a href="/the-6-ps/">Our 100th</a>.</strong> No date, as October wrote them.</li>
  <li><strong>30 Oct 2026:</strong> one dated entry among them.</li>
  <li>100 games now, and no date on this one either.</li>
</ul>
</section>
</main>
'''
DEC = FIXTURE[FIXTURE.index('<section class="month" id="2026-12">'):FIXTURE.index('<section class="month" id="2026-11">')]
NOV = FIXTURE[FIXTURE.index('<section class="month" id="2026-11">'):FIXTURE.index('<section class="month" id="2026-10">')]
DEC_LINE = '  <li><strong>1 Dec 2026:</strong> <strong><a href="/games/a/">A</a>:</strong> first.</li>\n'
NOV_TOP = '  <li><strong>30 Nov 2026:</strong> <strong><a href="/games/b/">B</a>:</strong> last of the month.</li>\n'
OCT_HEAD = '<section class="month" id="2026-10">\n<h2>October 2026</h2>\n'
# (what, the kind of fault it must be caught as, words its message must hold, [(old, new), ...])
PLANTS = [
    ('a 1 Dec entry under November', 'a', 'move it to the section with id="2026-12"',
     [(DEC_LINE, ''), (NOV_TOP, DEC_LINE + NOV_TOP)]),
    ('a missing December section', 'a', 'create <section class="month" id="2026-12"> with <h2>December 2026</h2> at the top',
     [(DEC, ''), (NOV_TOP, DEC_LINE + NOV_TOP)]),
    ('two sections out of order', 'b', 'newest first', [(DEC + NOV, NOV + DEC)]),
    ('an h2 that disagrees with its id', 'c', '"November 2026"', [('<h2>November 2026</h2>', '<h2>October 2026</h2>')]),
    ('a list out of date order', 'd', 'newer than the entry above it',
     [('  <li><strong>3 Nov 2026:</strong> early in the month.</li>\n', ''),
      (NOV_TOP, '  <li><strong>3 Nov 2026:</strong> early in the month.</li>\n' + NOV_TOP)]),
    ('one id used twice', 'b', 'used twice', [(OCT_HEAD, OCT_HEAD.replace('2026-10', '2026-11').replace('October', 'November'))]),
    ('a date written another way', 'date', 'cannot be read', [('<strong>30 Oct 2026:</strong>', '<strong>30 October 2026:</strong>')]),
]


def selftest():
    ok = True
    hidden = {'z-game': 'The Z Game'}
    clean = check(FIXTURE, 'fixture', hidden)
    if clean:
        ok = False
        print('  self-test the clean page                       *** FAILS: %s ***' % clean[0][1])
    for what, kind, words, edits in PLANTS:
        try:
            src = FIXTURE
            for old, new in edits:
                src = pc.apply_plant(src, old, new, name=what)
            hits = [msg for k, msg in check(src, 'fixture', hidden) if k == kind and words in msg]
        except pc.StalePlant as e:
            ok = False
            print('  STALE PLANT: %s' % e)
            continue
        ok = ok and pc.is_caught(hits)
        print('  self-test %-36s %s' % (what, ('caught: ' + hits[0][:150]) if hits else '*** MISSED ***'))
    for what, line in (('a link to a never-listed game', '<li><a href="/games/z-game/">new voices</a>.</li>'),
                       ('a never-listed game named', '<li><strong>3 Nov 2026:</strong> Z Game now speaks.</li>')):
        src = pc.apply_plant(FIXTURE, '  <li>100 games now,', '  %s\n  <li>100 games now,' % line, name=what)
        hits = [msg for k, msg in check(src, 'fixture', hidden) if k == 'u']
        ok = ok and pc.is_caught(hits)
        print('  self-test %-36s %s' % (what, ('caught: ' + hits[0][:150]) if hits else '*** MISSED ***'))
    real = never_listed()
    found = 'lend-me-a-fiver' in real and not set(real) & set(LISTED_ONCE)
    ok = ok and found
    print('  self-test %-36s %s' % ('the roster is read', ', '.join(sorted(real)) if found else '*** MISSED ***'))
    print('PASS' if ok else 'FAILED')
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--page', help='check this file instead of updates/index.html')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    if args.selftest:
        return selftest()
    path = args.page or PAGE
    src = open(path, encoding='utf-8').read()
    name = os.path.relpath(path, os.path.dirname(HERE)).replace(os.sep, '/')
    page = Page()
    page.feed(src)
    page.close_entry()
    faults = check(src, name)
    dated = sum(1 for e in page.entries if DATED.match(e['text']))
    print('%s: %d month sections (%s), %d dated entries, %d undated'
          % (name, len(page.sections), ', '.join(s['id'] for s in page.sections), dated, len(page.entries) - dated))
    if not page.sections:
        faults.append(('b', '%s: no <section class="month"> found' % name))
    for _, msg in faults:
        print('FAIL  ' + msg)
    print('FAILED' if faults else 'PASS')
    return 1 if faults else 0


if __name__ == '__main__':
    sys.exit(main())
