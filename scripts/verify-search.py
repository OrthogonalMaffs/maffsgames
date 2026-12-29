#!/usr/bin/env python3
# ci-line: Search (schools/assets/search.js, the one matcher on the portal and /essentials/, played in Chromium: topic queries find the game whatever it is called, every word on the card text plus its data-keywords, short words whole, other names, typos shown under Did you mean only when nothing matches exactly, a nonsense query empty with its message, the typed words shown as text, both pages call MaffsSearch.filter; planted faults caught) |
# ci-deps: schools/assets/search.js schools/assets/card-filter.js index.html essentials/index.html data/games.json
"""Does a teacher who types a topic into a MaffsGames search box find the games that teach it? Contract SEARCH-KEYWORDS
(Jon, 4 Nov 2026).

Both pages that search cards, the portal (index.html applyFilters) and /essentials/ (MaffsCardFilter, card-filter.js),
decide a match with ONE rule, MaffsSearch.filter (schools/assets/search.js; its header states the rule): the exact
pass, MaffsSearch.match, over the card's text plus its data-keywords (written from data/games.json by
scripts/apply-meta.py, held by scripts/check-meta.py), and a typo-forgiving pass only when the exact one finds nothing.

This loads the real pages from the stub server in Chromium (analytics stubbed) and checks:
  - the matcher on its own, on hand-made cards (the expected answers are written here, not computed by search.js);
  - each page's filter calls MaffsSearch.filter: replaced by one that never matches, the page shows nothing;
  - NEW-LOOK-A3 (10 Dec 2026): MUST_FIND (typos, short words, other names) and MUST_NOT; "Did you mean" for a typo and
    not for an exact match, with result_count and n still counting exact matches only; typed markup shown as text;
  - every query in QUERIES shows its game on the portal and, where the game has a card there, on /essentials/;
    the contract's nine, then ten of this check's own, one per topic area;
  - which of those the card's visible text alone would not find (keywords are doing the work), and that "best buy"
    is one of them, so the dropped-keywords plant tests something ("nth term" until NEW-LOOK-A3 made "sequence"
    another name for it);
  - "zzqx": no card, the count "0 games" and the no-results message with its wording, on both pages.
Planted faults, each must fail a check: the matcher ignoring data-keywords; the matcher back to the portal's old rule
(the whole query as one substring); better-value's cards without data-keywords on both pages; the fuzzy pass running
when exact matches exist; the short-word rule removed; SYNONYMS emptied; the typed words inserted as HTML.

    python scripts/verify-search.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEARCH_JS = os.path.join(ROOT, 'schools', 'assets', 'search.js')
PORTAL = os.path.join(ROOT, 'index.html')
ESSENTIALS = os.path.join(ROOT, 'essentials', 'index.html')
CARD_FILTER_JS = os.path.join(ROOT, 'schools', 'assets', 'card-filter.js')
STUB_ANALYTICS = "window.__ev = []; window.mfg = function (n, p) { window.__ev.push([n, p]); };"

# (query, the game it must find). The contract's nine, then ten of this check's own, one per topic area.
QUERIES = [
    ('circle', 'take-a-walk'), ('circles', 'take-a-walk'), ('area circle', 'take-a-walk'),
    ('nth term', 'sequence-solver'), ('times tables', 'six-sevens-bruv'), ('ratio', 'split-it'),
    ('income tax', 'tax-theft'), ('prime', 'prime-or-composite'), ('circle theorems', 'circle-theorem-spotter'),
] + [
    ('bodmas', 'equatle'),                                  # number
    ('simultaneous equations', 'simultaneous-solver'),      # algebra
    ('density', 'squared-squirrel'),                        # ratio, proportion and rates of change
    ('loci', 'constructions-lab'),                          # geometry
    ('tree diagram', 'probability-paradox'),                # probability
    ('box plot', 'chart-interrogator'),                     # statistics
    ('best buy', 'better-value'),                           # financial maths
    ('coefficient of friction', 'force-resolver'),          # mechanics (curling-friction unlisted 4 Dec 2026)
    ('chain rule', 'differentiation-duel'),                 # calculus
    ('argand diagram', 'complex-converter'),                # further maths
] + [
    # SEARCH-DEMAND: the words the search log showed finding nothing, each now on a game whose bank covers it.
    ('67', 'six-sevens-bruv'), ('open brackets', 'bracket-factor'), ('radicals', 'surd-simplifier'), ('slope', 'gradient-hunter'),
    ('slope', 'y-so-steep'), ('common ratio', 'sequence-solver'), ('ks2', 'new-shapes'), ('ks2', 'decimal-detective'),
]
# SEARCH-DEMAND: the escape rooms the portal's search finds (games.json "rooms", written into #roomResults by apply-meta.py).
ROOM_QUERIES = [('kiln disaster', 'kiln-disaster'), ('arc', 'car-trap'), ('hcf', 'comic-caper'), ('multiples', 'kiln-disaster'),
                ('circumference', 'hamster-heist'), ('reverse percentages', 'prom-budget')]
ROOM_HITS = """() => { const box = document.getElementById('roomResults');
  return { box: !!box && box.getClientRects().length > 0,
           rooms: [...document.querySelectorAll('.room-hit')].filter(a => a.getClientRects().length > 0)
                  .map(a => a.getAttribute('href').replace(/^escape-rooms\\//, '').replace(/\\/$/, '')) }; }"""
# SEARCH-DEMAND: a typed search whose games a pressed chip hides: the one-click offer. (the chip pressed, the words)
OFFER = {'portal': ("toggleLevel('alevel')", 'ks2'),
         'essentials': ("document.querySelector('.cf-chip[data-cf-group=topic][data-cf-key=algebra]').click()", 'times tables')}
OFFER_STATE = """([cardSel, inputSel, chipsSel]) => {
  const btn = document.querySelector('[data-without-filters]');
  const shown = btn && btn.getClientRects().length > 0;
  return { shown: !!shown, text: shown ? btn.textContent : '', h: shown ? btn.getBoundingClientRect().height : 0,
           visible: [...document.querySelectorAll(cardSel)].filter(c => c.getClientRects().length > 0).length,
           words: document.querySelector(inputSel).value, pressed: document.querySelectorAll(chipsSel).length };
}"""
OFFER_PRESSED = {'portal': '.filter-btn.active, .topic-btn.active', 'essentials': '.cf-chip.cf-on:not([data-cf-key=all])'}
# NEW-LOOK-A3's own list. Required on the portal; on /essentials/ wherever the game has a card.
MUST_FIND = [
    ('pythagerus', 'just-pythag-it-bruv'), ('probabilty', 'given-that'), ('percentige', 'percentage-flip'),
    ('persentage', 'percentage-flip'), ('simultanious', 'simultaneous-solver'), ('trigonomitry', 'its-a-sine'),
    ('differenciation', 'd-by-dx-why'), ('histagram', 'chart-interrogator'), ('quadradic', 'quadratic-factoriser'),
    ('averige', 'distinctly-average'), ('circel', 'circle-theorem-spotter'), ('angels', 'angle-ace'),
    ('sequance', 'sequence-solver'), ('indicies', 'index-laws'), ('standerd form', 'standard-form-blitz'),
    ('factorize', 'quadratic-factoriser'), ('fracions', 'fraction-equivalence'), ('ratoi', 'split-it'),
    ('pythag', 'just-pythag-it-bruv'), ('sin', 'its-a-sine'), ('tan', 'cast-away'), ('hcf', 'venn-diagrams-again'),
    ('sohcahtoa', 'its-a-sine'), ('percent', 'its-on-sale'), ('%', 'its-on-sale'),
]
MUST_FIND += [('gradient', 'y-so-steep')]
# NEW-LOOK-A3b: other names match whole words only, and two groups that mixed meanings were fixed. "derivative", not
# "diff", for Scale Factor Scaling: typed words still match inside words, and its card says "difference". Not
# ('average', 'squared-squirrel'): its card says "means", and another name may take a plural "s".
MUST_NOT = [('tan', 'standard-form-blitz'), ('sin', 'boolean-blitz'),
            ('average', 'how-many-parts'), ('derivative', 'scale-factor-scaling'),
            ('index', 'maffscards'), ('gradient', 'angle-ace'), ('tan', 'circle-theorem-spotter')]
# (query, listed first, listed after): checked on a page that shows both.
BEFORE = [('pythagerus', 'just-pythag-it-bruv', 'i-found-a-mark')]
TITLE_QUERY = 'fraction'   # where a card shown has it in its title, the first card listed does
EXACT_QUERY, TYPO_QUERY = 'pythag', 'pythagerus'
MARKUP = '<b>zzqx</b>'
NONSENSE = 'zzqx'
NO_RESULTS = {'portal': 'No games match "%s". Try one of the topic tiles, or fewer words.',
              'essentials': 'No games match "%s". Try fewer words.'}
DID_YOU_MEAN = 'Nothing matched "%s" exactly. Did you mean one of these?'
MUST_NEED_KEYWORDS = 'best buy'

PAGES = {
    'portal': {'url': '/', 'input': '#searchInput', 'cards': 'a.game-card', 'count': '#gameCount',
               'message': '#noResultsMain', 'meant': '#didYouMean',
               'empty': "(() => { const e = document.getElementById('noResults'); return e.classList.contains('visible') && e.getClientRects().length > 0; })()"},
    'essentials': {'url': '/essentials/', 'input': '.cf-search', 'cards': 'a.card', 'count': '.cf-count',
                   'message': '.cf-empty-msg:not(.cf-fuzzy)', 'meant': '.cf-fuzzy',
                   'empty': "(() => { const e = document.querySelector('.cf-empty'); return !e.hidden && e.getClientRects().length > 0; })()"},
}

SLUG_OF = r"""(c) => { const h = c.getAttribute('href') || ''; const m = h.match(/games\/([a-z0-9-]+)/) || h.match(/^\/?([a-z0-9-]+)\//); return m ? m[1] : h; }"""

STATE = """([sel, countSel, emptyExpr]) => {
  const slugOf = %s;
  const vis = [...document.querySelectorAll(sel)].filter(c => c.getClientRects().length > 0).map(slugOf);
  return { shown: [...new Set(vis)], count: (document.querySelector(countSel) || {}).textContent || '', empty: eval(emptyExpr) };
}""" % SLUG_OF

# Hand-made cards and what MaffsSearch.match must say. [text, data-keywords or null, query, expected]
UNIT = [
    ['Take a Walk Perimeter and area', 'area | circle', 'area circle', True],      # every word, across text and keywords
    ['Take a Walk', 'perimeter | circle', 'circles', True],                       # longer than 3 letters, trailing s
    ['Prime or Composite', None, 'primes', True],
    ['ga', None, 'gas', False],                                                     # 3 letters: the s stays
    ['abc', 'circle', 'circle zzqx', False],                                        # every word, not any
    ['abc', None, '', True], ['abc', None, '   ', True],                            # empty query: everything
    ['Nth  Term', None, '  NTH   term ', True],                                     # case and whitespace
    # keywords alone. Not "Sequence Solver": since NEW-LOOK-A3 "sequence" is another name for "nth term".
    ['Pattern Solver', 'nth term | sequences', 'nth term', True],
    ['Pattern Solver', None, 'nth term', False],
    ['circle', None, 'circel', False],                                              # match() is the exact pass
    ['using', None, 'sin', False], ['The sine rule', None, 'sin', True],            # short words are whole words
    ['sins', None, 'sin', True], ['standard', None, 'tan', False],
    ['Pythagoras', None, 'PYTHÁGORAS!', True],                                      # accents and punctuation
    ['Factorise it', None, 'factorize', True], ['factorization', None, 'factorisation', True],
    ['abc', 'percentage', '%', True], ['salt and pepper', None, 'salt & pepper', True],
    ['abc', 'trigonometry', 'sohcahtoa', True],                                     # other names
    ['scientific notation', None, 'standard form', True],
    ['highest common factor', None, 'hcf', True], ['common factor, the highest', None, 'hcf', False],
    ['Six Sevens, Bruv', 'times tables | multiplication', 'times table', True],
]
UNIT_JS = """(cases) => cases.map(([text, kw, q, want]) => {
  const a = document.createElement('a'); a.textContent = text; if (kw !== null) a.setAttribute('data-keywords', kw);
  return [text, kw, q, want, window.MaffsSearch.match(a, q)];
})"""

# For each query: does the target card match on its visible text alone, with data-keywords removed?
NEEDS_JS = """([sel, q, slug]) => {
  const slugOf = %s;
  const c = [...document.querySelectorAll(sel)].find(x => slugOf(x) === slug);
  if (!c) return null;
  const bare = c.cloneNode(true); bare.removeAttribute('data-keywords');
  return { withKw: window.MaffsSearch.match(c, q), bare: window.MaffsSearch.match(bare, q) };
}""" % SLUG_OF


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


# What the page says: the Did you mean line, the no-results message, and any element typed markup turned into.
SAYS = """([meantSel, msgSel]) => {
  const meant = document.querySelector(meantSel), msg = document.querySelector(msgSel);
  return { meant: meant && meant.getClientRects().length ? meant.textContent : '',
           message: msg && msg.getClientRects().length ? msg.textContent : '',
           injected: [meant, msg].filter(e => e && e.querySelector('b')).length };
}"""


def open_page(br, base, which, sources):
    ctx = br.new_context(viewport={'width': 1280, 'height': 900})
    ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
    ctx.route(lambda url: url.split('?')[0].endswith('/schools/assets/analytics.js'), lambda route: route.fulfill(
        status=200, content_type='application/javascript', body=STUB_ANALYTICS))

    def serve(match, ctype, body):
        ctx.route(match, lambda route: route.fulfill(status=200, content_type=ctype + '; charset=utf-8', body=body))
    if 'search.js' in sources:
        serve(lambda url: url.split('?')[0].endswith('/schools/assets/search.js'), 'application/javascript', sources['search.js'])
    if 'card-filter.js' in sources:
        serve(lambda url: url.split('?')[0].endswith('/schools/assets/card-filter.js'), 'application/javascript',
              sources['card-filter.js'])
    if which in sources:
        path = PAGES[which]['url']
        serve(lambda url: url.split('?')[0] in (base + path, base + path + 'index.html'), 'text/html', sources[which])
    page = ctx.new_page()
    page.goto(base + PAGES[which]['url'], wait_until='load', timeout=30000)
    page.wait_for_selector(PAGES[which]['input'], timeout=10000)
    return ctx, page


def search(page, which, q):
    cfg = PAGES[which]
    page.fill(cfg['input'], q)
    return page.evaluate(STATE, [cfg['cards'], cfg['count'], cfg['empty']])


def check_page(br, base, which, sources, out, report=None):
    """Every check on one page; failures appended to out, prefixed with the page."""
    cfg = PAGES[which]
    ctx, page = open_page(br, base, which, sources)
    try:
        if not page.evaluate("typeof window.MaffsSearch === 'object' && typeof window.MaffsSearch.match === 'function'"
                             " && typeof window.MaffsSearch.filter === 'function'"):
            out.append('%s: window.MaffsSearch.match and .filter are not loaded' % which)
            return
        slugs = "([sel]) => [...document.querySelectorAll(sel)].map(%s)" % SLUG_OF
        as_loaded = page.evaluate(slugs, [cfg['cards']])
        on_page = set(as_loaded)
        if which == 'portal':
            for text, kw, q, want, got in page.evaluate(UNIT_JS, UNIT):
                if got != want:
                    out.append('matcher: %r on a card %r (keywords %r) gave %s, should be %s' % (q, text, kw, got, want))
        needs = []
        for q, slug in QUERIES:
            if slug not in on_page:
                if which == 'portal':
                    out.append('portal: no card for %s (query %r)' % (slug, q))
                continue
            st = search(page, which, q)
            if slug not in st['shown']:
                out.append('%s: %r does not show %s (shows %d games: %s)' % (which, q, slug, len(st['shown']), ', '.join(st['shown'][:8])))
            n = page.evaluate(NEEDS_JS, [cfg['cards'], q, slug])
            if n and n['withKw'] and not n['bare']:
                needs.append(q)
        if which == 'portal' and MUST_NEED_KEYWORDS not in needs:
            out.append('portal: %r is found without keywords, so the dropped-keywords plant tests nothing' % MUST_NEED_KEYWORDS)
        for q, slug in MUST_FIND:
            if slug not in on_page:
                if which == 'portal':
                    out.append('portal: no card for %s (query %r)' % (slug, q))
                continue
            st = search(page, which, q)
            if slug not in st['shown']:
                out.append('%s: %r does not show %s (shows %d games: %s)' % (which, q, slug, len(st['shown']), ', '.join(st['shown'][:8])))
        for q, slug in MUST_NOT:
            if slug in search(page, which, q)['shown']:
                out.append('%s: %r shows %s, and should not' % (which, q, slug))
        for q, earlier, later in BEFORE:
            shown = search(page, which, q)['shown']
            if earlier in shown and later in shown:
                if shown.index(earlier) > shown.index(later):
                    out.append('%s: %r lists %s before %s' % (which, q, later, earlier))
            elif which == 'portal':
                out.append('portal: %r should show both %s and %s, shows %s' % (q, earlier, later, ', '.join(shown[:8])))
        search(page, which, TITLE_QUERY)
        titles = page.evaluate("([sel]) => [...document.querySelectorAll(sel)].filter(c => c.getClientRects().length)"
                               ".map(c => c.querySelector('.card-title, .card-name').textContent)", [cfg['cards']])
        titled = any(TITLE_QUERY in t.lower() for t in titles)
        if (which == 'portal' and not titled) or (titled and TITLE_QUERY not in titles[0].lower()):
            out.append('%s: %r should list a title match first, lists %s' % (which, TITLE_QUERY, titles[:3]))
        # Clearing the search puts the page's own order back.
        if which == 'portal':
            # A typed search is reported once as 'search'; emptying it is reported once as 'reset' (PORTAL-RESET-TRIGGER).
            page.evaluate('window.__ev.length = 0')
            search(page, which, 'ratio')
            page.wait_for_timeout(1300)
            search(page, which, '')
            page.wait_for_timeout(1300)
            trig = page.evaluate("window.__ev.filter(e => e[0] === 'filter_applied').map(e => e[1].trigger)")
            if trig != ['search', 'reset']:
                out.append("portal: typing a search then emptying it should report 'search' then 'reset', got %s" % trig)
        search(page, which, '')
        if which == 'essentials' and page.evaluate(slugs, [cfg['cards']]) != as_loaded:
            out.append('%s: clearing the search does not restore the order of the cards' % which)
        says = lambda: page.evaluate(SAYS, [cfg['meant'], cfg['message']])
        flag = lambda q: page.evaluate("([sel, q]) => window.MaffsSearch.filter(document.querySelectorAll(sel), q).fuzzy",
                                       [cfg['cards'], q])
        st = search(page, which, EXACT_QUERY)
        if which == 'portal' or st['shown']:
            if flag(EXACT_QUERY) is not False or says()['meant']:
                out.append('%s: %r has exact matches but is treated as fuzzy (%r)' % (which, EXACT_QUERY, says()['meant']))
        page.evaluate('window.__ev.length = 0')
        st = search(page, which, TYPO_QUERY)
        if which == 'portal' or st['shown']:
            if flag(TYPO_QUERY) is not True or says()['meant'] != DID_YOU_MEAN % TYPO_QUERY:
                out.append('%s: %r should be fuzzy with its Did you mean line, got %r' % (which, TYPO_QUERY, says()['meant']))
            # Analytics counts exact matches only, so a search that found only close ones stays visible as 0.
            page.wait_for_timeout(1300)
            sent = page.evaluate("window.__ev.filter(e => e[0] === 'filter_applied').map(e => e[1])")
            if not sent or sent[-1].get('result_count') != 0 or not sent[-1].get('filter_value', '').endswith(';n=0'):
                out.append('%s: after %r the event should carry result_count 0 and n=0, got %s' % (which, TYPO_QUERY, sent[-1:]))
        for q in (NONSENSE, MARKUP):
            st = search(page, which, q)
            said = says()
            if st['shown'] or not st['count'].startswith('0 ') or not st['empty'] or said['meant']:
                out.append('%s: %r shows %d cards, count %r, no-results message %s' % (which, q, len(st['shown']), st['count'], st['empty']))
            if said['message'] != NO_RESULTS[which] % q or said['injected']:
                out.append('%s: %r message reads %r (%d elements made from the typed words)' % (which, q, said['message'], said['injected']))
        # SEARCH-DEMAND (2): the portal's search finds the escape rooms, and only for the words that match them.
        if which == 'portal':
            for q, slug in ROOM_QUERIES:
                search(page, which, q)
                r = page.evaluate(ROOM_HITS)
                if not r['box'] or slug not in r['rooms']:
                    out.append('portal: %r should list the escape room %s (box shown %s, rooms %s)' % (q, slug, r['box'], r['rooms']))
            search(page, which, NONSENSE)
            r = page.evaluate(ROOM_HITS)
            if r['box'] or r['rooms']:
                out.append('portal: %r should list no escape room, lists %s' % (NONSENSE, r['rooms']))
            search(page, which, '')
            r = page.evaluate(ROOM_HITS)
            if r['box']:
                out.append('portal: with nothing typed the escape-room results should be hidden')
        # SEARCH-DEMAND (1): the words alone match games and a pressed chip hides every one: one click clears the chips only.
        press, words = OFFER[which]
        search(page, which, '')
        page.evaluate(press)
        st = search(page, which, words)
        want = page.evaluate("([sel, q]) => window.MaffsSearch.filter(document.querySelectorAll(sel), q).cards.length", [cfg['cards'], words])
        o = page.evaluate(OFFER_STATE, [cfg['cards'], cfg['input'], OFFER_PRESSED[which]])
        text = 'Clear the filters to see %d game%s for "%s"' % (want, '' if want == 1 else 's', words)
        if st['shown'] or want < 1 or not o['pressed']:
            out.append('%s: the offer test is set up wrong (%d cards shown with the chip pressed, %d match the words alone, %d chips pressed)' % (which, len(st['shown']), want, o['pressed']))
        elif not o['shown'] or o['text'] != text:
            out.append('%s: %r with a chip hiding every match should offer %r, offers %r' % (which, words, text, o['text']))
        elif o['h'] < 43.9:
            out.append('%s: the offer button is %.1f px tall (44 wanted)' % (which, o['h']))
        else:
            page.click('[data-without-filters]')
            page.wait_for_timeout(200)
            a = page.evaluate(OFFER_STATE, [cfg['cards'], cfg['input'], OFFER_PRESSED[which]])
            if a['pressed'] or a['words'] != words or a['visible'] != want or a['shown']:
                out.append('%s: the offer should clear the chips and keep the words and show %d games, got %d chips pressed, words %r, %d games, offer still shown %s'
                           % (which, want, a['pressed'], a['words'], a['visible'], a['shown']))
        # Words that match nothing get no offer, chip or not.
        search(page, which, '')
        page.evaluate(press)
        search(page, which, NONSENSE)
        if page.evaluate(OFFER_STATE, [cfg['cards'], cfg['input'], OFFER_PRESSED[which]])['shown']:
            out.append('%s: %r matches nothing, so no offer to clear the filters' % (which, NONSENSE))
        search(page, which, '')
        # The page's filter must call the shared rule: replace it, filter again, nothing may show.
        search(page, which, '')
        page.evaluate("window.MaffsSearch.filter = function () { return { cards: [], fuzzy: false }; }")
        st = search(page, which, 'ratio')
        if st['shown']:
            out.append("%s: with MaffsSearch.filter never matching, 'ratio' still shows %d cards: the page matches on its own" % (which, len(st['shown'])))
        if report is not None:
            report[which] = (len([q for q, s in QUERIES if s in on_page]), needs)
    finally:
        ctx.close()


def plants():
    js, portal, ess, cf = read(SEARCH_JS), read(PORTAL), read(ESSENTIALS), read(CARD_FILTER_JS)
    drop = lambda src: pc.apply_re_plant(src, r'(<a\b[^>]*better-value/[^>]*?)\s+data-keywords="[^"]*"', r'\1',
                                         'better-value card without data-keywords', count=0)
    return [
        ("a cleared search is reported as 'search' again", lambda: {'portal': pc.apply_plant(
            portal, "reportFilter(cleared ? 'reset' : 'search');", "reportFilter('search');", 'reset trigger removed')}),
        ('the matcher ignores data-keywords', lambda: {'search.js': pc.apply_plant(
            js, "var kw = (card.getAttribute && card.getAttribute('data-keywords')) || '';", "var kw = '';",
            'matcher ignores data-keywords')}),
        ("the matcher back to the portal's old rule (the whole query as one substring)", lambda: {'search.js': pc.apply_plant(
            js, "return units.every(function (u) { return exactUnit(hay, u); });",
            "return hay.text.indexOf(tokens(query).join(' ')) !== -1;",
            'whole-query substring')}),
        ("better-value's cards without data-keywords", lambda: {'portal': drop(portal), 'essentials': drop(ess)}),
        ('the fuzzy pass runs even when exact matches exist', lambda: {'search.js': pc.apply_plant(
            js, "if (exact.length || !units.length) return", "if (!units.length) return", 'fuzzy always')}),
        ('the short-word rule removed (back to substring)', lambda: {'search.js': pc.apply_plant(
            js, "if (word.length <= 3) {", "if (false) {", 'short words as substrings')}),
        ('other names matched as substrings again', lambda: {'search.js': pc.apply_re_plant(
            js, r'return \[name\[0\], name\[0\] \+ \'s\'.*?;\n', 'return found(hay, name[0]);\n', 'foundName as substring')}),
        ('the title-first order removed', lambda: {'search.js': pc.apply_plant(
            js, "return first.concat(rest);", "return cards;", 'title-first removed')}),
        ('SYNONYMS emptied', lambda: {'search.js': pc.apply_re_plant(
            js, r'var SYNONYMS = \[[\s\S]*?\n  \];', 'var SYNONYMS = [];', 'SYNONYMS emptied')}),
        ('the query inserted as HTML', lambda: {
            'portal': pc.apply_plant(portal, "document.getElementById('noResultsMain').textContent = alone",
                                     "document.getElementById('noResultsMain').innerHTML = alone", 'portal innerHTML'),
            'card-filter.js': pc.apply_plant(cf, "els.msg.textContent = q &&", "els.msg.innerHTML = q &&", 'card-filter innerHTML')}),
        ('the offer never shown', lambda: {'search.js': pc.apply_plant(
            js, "if (!count || !query) { host.hidden = true; return; }", "{ host.hidden = true; return; }", 'offer never shown')}),
        ('the offer clears the typed words too', lambda: {'portal': pc.apply_plant(
            portal, "onClear: function() { activeLevels = []; activeTopics = []; paintChips();",
            "onClear: function() { activeLevels = []; activeTopics = []; document.getElementById('searchInput').value = ''; paintChips();",
            'offer clears the words')}),
        ("card-filter's offer leaves the chips pressed", lambda: {'card-filter.js': pc.apply_plant(
            cf, "cfg.groups.forEach(function (g) { state[g.param] = 'all'; });\n          apply();\n          report('clear');",
            "apply();\n          report('clear');", 'offer leaves chips')}),
        ('the escape rooms left out of the portal', lambda: {'portal': pc.apply_plant(
            portal, '<section class="room-results" id="roomResults" hidden>', '<section class="room-results" id="roomResultsGone" hidden>',
            'room results section renamed')}),
        ('every escape room listed whatever is typed', lambda: {'portal': pc.apply_plant(
            portal, "var hit = !!search && !chipsOn && MaffsSearch.match(a, search);", "var hit = !!search && !chipsOn;",
            'rooms not matched')}),
    ]


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    out, report, missed = [], {}, []
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            for which in PAGES:
                check_page(br, base, which, {}, out, report)
            for which, (n, needs) in report.items():
                print('search: %s: %d queries, %d found only through keywords (%s)' % (which, n, len(needs), ', '.join(needs)))
            for name, make in plants():
                try:
                    sources = make()
                except pc.StalePlant as e:
                    out.append('plant %s: %s' % (name, e))
                    continue
                got = []
                for which in PAGES:
                    check_page(br, base, which, sources, got)
                caught = pc.is_caught(got)
                print('  plant %-75s %s' % (name, ('CAUGHT: ' + got[0][:90]) if caught else 'MISSED'))
                if not caught:
                    missed.append(name)
            br.close()
    finally:
        proc.terminate()
    for f in out[:60]:
        print('FAIL  ' + f)
    for m in missed:
        print('FAIL  planted fault not caught: ' + m)
    if out or missed:
        print('search: FAILED')
        return 1
    print('search: OK (%d queries on the portal, the matcher, the nonsense query, both pages through MaffsSearch.filter, %d plants caught)'
          % (len(QUERIES) + len(MUST_FIND), len(plants())))
    return 0


if __name__ == '__main__':
    sys.exit(main())
