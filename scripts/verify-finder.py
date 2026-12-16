#!/usr/bin/env python3
# ci-line: Finder (the home page's one card per game, Most played in count order and its fallback, Daily, All games, the six lesson tiles, chips and Clear, every view hash, level links the games accept, 44 px controls and no sideways scroll at 320 px, the phone Menu and the total under the trust line; planted faults caught) | --selftest
# ci-deps: index.html schools/assets/site.css schools/assets/search.js schools/assets/answer-count.js scripts/check-levels.py scripts/check-meta.py .claude/rules/game-roster.md
"""The home page's finder (contract NEW-LOOK-A2, 10 Dec 2026, with Amendment 1).

    python scripts/verify-finder.py [--selftest]

Expectations are read from the markup and the roster in Python, never from the page's script. The counts file the page
reads is replaced by one made here, so the order of Most played does not depend on the day. No production requests.
"""
import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import bank_common as bc
import plant_common as pc
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'index.html'
VIEWS = ['most-played', 'daily', 'new', 'all']
DAILY = ['free-daily-pizza', 'equatle', '52dle', 'maffscards']
TILES = ['percentages', 'fractions', 'ratio', 'equations', 'probability', 'area']
LEVELS = ['ks3', 'gcse', 'alevel', 'further', 'core', 'l4']
CONTROLS = ('.site-nav a, .site-menu-btn, .filter-btn, .topic-btn, .tile, .view-tab, .clear-link, #searchInput, .cmp-toggle')


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace('-', '_'), ROOT / 'scripts' / (name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def slug_of(href):
    return href.split('?')[0].rstrip('/').split('/')[-1]


def markup_cards(src):
    cards = []
    for m in re.finditer(r'<a href="([^"]*)" class="game-card"[^>]*>.*?</a>', src, re.S):
        title = re.search(r'<div class="card-title">(.*?)</div>', m.group(0), re.S)
        levels = re.search(r'data-levels="([^"]*)"', m.group(0))
        cards.append({'href': m.group(1), 'slug': slug_of(m.group(1)), 'title': unescape(title.group(1)).strip() if title else '',
                      'levels': levels.group(1) if levels else ''})
    return cards


def title_key(card):
    return re.sub(r'[^a-z0-9 ]', '', card['title'].lower())


def static_faults(src, listed):
    cards, out = markup_cards(src), []
    for what in ('href', 'slug'):
        seen = [c[what] for c in cards]
        for v in sorted({v for v in seen if seen.count(v) > 1}):
            out.append('markup: %d cards for the %s %s (one card per game)' % (seen.count(v), 'link' if what == 'href' else 'game', v))
    if len(cards) != len(re.findall(r'class="game-card[ "]', src)):
        out.append('markup: a card this check cannot read')
    for slug in sorted(listed - {c['slug'] for c in cards}):
        out.append('markup: listed game %s has no card' % slug)
    return out + block_faults(src)


def block_faults(src):
    """NEW-LOOK-C3: the finder's controls and #gameGrid have no other feature panel between them, and the three
    strips come after the games, in their order."""
    out = []
    a, b = src.find('<div class="filter-bar" id="finder">'), src.find('id="gameGrid"')
    if a < 0 or b < 0 or a > b:
        return ['markup: the level bar or #gameGrid is missing, or out of order']
    between = src[a:b]
    for m in re.finditer(r'class="([^"]*)"', between):
        words = m.group(1).split()
        if {'par-strip', 'uses-strip', 'strip', 'esc-band', 'panel', 'features'} & set(words) or \
                ('fact-card' in words and 'topic-card' not in words):
            out.append('markup: a feature panel (%s) sits between the finder and the games' % m.group(1))
    after, last = src.find('id="noResults"'), -1
    for ident in ('usesStrip', 'parStrip', 'factCard'):
        at = src.find('id="%s"' % ident)
        if at < after or at < last:
            out.append('markup: #%s is not below the games, in the order When will I use this, Parent guides, Misunderstood Maths' % ident)
        last = max(last, at)
    return out


def counts_for(cards, age_days=0):
    """A counts file with ties (broken by title) and a busy game that has no card."""
    games = {c['slug']: 10 + (i * 37) % 23 for i, c in enumerate(cards)}
    games['not-on-the-page'] = 10 ** 6
    stamp = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=age_days)).strftime('%Y-%m-%dT%H:%M:%SZ')
    return {'as_of': stamp, 'since': '2026-09-01', 'total': sum(games.values()), 'games': games}


def most_played(cards, counts):
    use = counts['recent']['games'] if counts.get('recent') and any(counts['recent']['games'].values()) else counts['games']
    return [c['slug'] for c in sorted(cards, key=lambda c: (-use.get(c['slug'], 0), title_key(c)))][:12]


def with_recent(counts, games):
    """The counts file as the redeployed Apps Script writes it: the same all-time figures plus the last 28 days."""
    return dict(counts, recent={'days': 28, 'from': '2026-11-17', 'to': '2026-12-14', 'games': games})


def open_page(browser, base, src, counts, tail='', size=(1280, 900)):
    ctx = browser.new_context(viewport={'width': size[0], 'height': size[1]}, is_mobile=size[0] <= 600, has_touch=size[0] <= 600)
    ctx.route(lambda url: not url.startswith(base), bc.serve_real_font)
    ctx.route(base + '/?cb=*', lambda r: r.fulfill(status=200, content_type='text/html; charset=utf-8', body=src))
    if counts is None:
        ctx.route('**/schools/assets/answer-counts.json', lambda r: r.fulfill(status=404, body=''))
    else:
        body = counts if isinstance(counts, str) else json.dumps(counts)
        ctx.route('**/schools/assets/answer-counts.json', lambda r: r.fulfill(status=200, content_type='application/json', body=body))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append('page error: %s' % e))
    page.goto(base + '/?cb=finder' + tail, wait_until='load', timeout=30000)
    page.wait_for_function('typeof mostPlayed !== "undefined" && mostPlayed !== null', timeout=10000)
    return ctx, page, errors


def shown(page):
    """The games on screen, in the order they are read."""
    return page.evaluate("() => [...document.querySelectorAll('a.game-card')].filter(c => c.getClientRects().length)"
                         ".map(c => c.getAttribute('href').split('?')[0].replace(/\\/+$/, '').split('/').pop())")


def current_tab(page):
    return page.evaluate("() => [...document.querySelectorAll('.view-tab[aria-current=\"true\"]')].map(t => t.dataset.view)")


def view_faults(browser, base, src, cards):
    out = []
    counts = counts_for(cards)
    want = {'most-played': most_played(cards, counts), 'daily': DAILY,
            'all': [c['slug'] for c in sorted(cards, key=title_key)]}

    def compare(page, view, where):
        got = shown(page)
        if len(got) != len(set(got)):
            out.append('%s: a game shows twice' % where)
        if view == 'new':
            if not page.locator('#cmpNew').is_visible() or not 0 < len(got) <= 12:
                out.append('%s: the New and updated view is not showing its cards (%d)' % (where, len(got)))
        elif got != want[view]:
            out.append('%s: shows %d games %s, expected %d %s' % (where, len(got), got[:12], len(want[view]), want[view][:12]))
        if current_tab(page) != [view]:
            out.append('%s: the tab marked current is %s' % (where, current_tab(page)))
        # DAILY-FERMI: the Daily Fermi card is the Daily view's sixth tile and shows nowhere else.
        card_on = page.locator('#dailyFermiCard').is_visible()
        if card_on != (view == 'daily'):
            out.append('%s: the Daily Fermi card is %s' % (where, 'showing' if card_on else 'missing'))
        if view == 'daily' and card_on:
            # DAILY-GRID: a tile in the Daily grid, the same size and look as the game cards beside it.
            g = page.evaluate("""() => {
              const t = document.getElementById('dailyFermiCard'), c = document.querySelector('a.game-card:not(.hidden)');
              const tr = t.getBoundingClientRect(), cr = c.getBoundingClientRect();
              return {inGrid: t.parentElement.id === 'gameGrid' && t === t.parentElement.lastElementChild, dw: Math.abs(tr.width - cr.width), cover: !!t.querySelector('.card-cover'),
                      title: (t.querySelector('.card-title') || {}).textContent, play: !!t.querySelector('.play-btn'),
                      border: getComputedStyle(t).borderTopWidth === getComputedStyle(c).borderTopWidth,
                      shadow: getComputedStyle(t).boxShadow === getComputedStyle(c).boxShadow,
                      inside: tr.left >= document.getElementById('gameGrid').getBoundingClientRect().left - 1 && tr.right <= document.getElementById('gameGrid').getBoundingClientRect().right + 1,
                      asGameCard: t.matches('a.game-card')};
            }""")
            if not g['inGrid'] or not g['cover'] or g['title'] != 'Daily Fermi' or not g['play'] or not g['border'] or not g['shadow'] or not g['inside']:
                out.append('%s: the Daily Fermi tile does not match the game cards: %s' % (where, g))
            if g['asGameCard']:
                out.append('%s: the Daily Fermi tile is a .game-card (search and counts would see it)' % where)
            if g['dw'] > 2:
                out.append('%s: the Daily Fermi tile is %.0f px off the width of a game card' % (where, g['dw']))

    # By load, by hash and by tab.
    for tail, view in [('', 'most-played'), ('#finder', 'most-played')] + [('#' + v, v) for v in VIEWS]:
        ctx, page, errors = open_page(browser, base, src, counts, tail)
        compare(page, view, 'opened at /%s' % tail)
        out += errors
        ctx.close()
    ctx, page, errors = open_page(browser, base, src, counts)
    for view in ('daily', 'new', 'all', 'most-played'):
        page.click('.view-tab[data-view="%s"]' % view)
        compare(page, view, 'tab %s' % view)
    for view in ('all', 'daily'):
        page.evaluate("h => { location.hash = h; }", view)
        page.wait_for_timeout(100)
        compare(page, view, 'hash changed to #%s' % view)
    page.click('.view-tab[data-view="most-played"]')
    page.click('.site-nav a[href="/#daily"]')
    page.wait_for_timeout(200)
    compare(page, 'daily', 'the header Daily link')
    out += errors
    ctx.close()

    # MOST-PLAYED-28D: the last 28 days rule when the file has them, in an order that differs from all time; with none, all time.
    flipped = {c['slug']: (len(cards) - i) * 3 for i, c in enumerate(cards)}
    for label, c in [('recent counts', with_recent(counts, flipped)), ('recent counts all zero', with_recent(counts, {}))]:
        want_now = most_played(cards, c)
        ctx, page, errors = open_page(browser, base, src, c)
        got = shown(page)
        if got != want_now:
            out.append('%s: Most played shows %s, expected %s' % (label, got[:12], want_now[:12]))
        if label == 'recent counts' and want_now == most_played(cards, counts):
            out.append('%s: the test data does not tell the 28 days from all time' % label)
        out += errors
        ctx.close()

    # Counts the page cannot trust: All games, quietly.
    for label, bad in [('8 days old', counts_for(cards, 8)), ('missing', None), ('unreadable', '{not json')]:
        ctx, page, errors = open_page(browser, base, src, bad)
        compare(page, 'all', 'counts %s' % label)
        out += errors
        ctx.close()
    return out


def filter_faults(browser, base, src, cards, decls):
    out = []
    ctx, page, errors = open_page(browser, base, src, counts_for(cards))
    tiles = page.evaluate("() => [...document.querySelectorAll('.tile')].map(t => t.dataset.q)")
    if tiles != TILES:
        out.append('tiles: %s, expected %s' % (tiles, TILES))
    page.click('.view-tab[data-view="daily"]')
    for word in tiles:
        page.click('.tile[data-q="%s"]' % word)
        got = shown(page)
        count = page.locator('#gameCount').text_content()
        if len(got) < 3:
            out.append('tile %s: %d games, at least 3 needed' % (word, len(got)))
        if len(got) != len(set(got)) or count != '%d game%s' % (len(got), '' if len(got) == 1 else 's'):
            out.append('tile %s: count reads %r for %d cards' % (word, count, len(got)))
        if page.input_value('#searchInput') != word or page.locator('#viewTabs').is_visible():
            out.append('tile %s: search box %r, tabs still showing %s' % (word, page.input_value('#searchInput'),
                                                                          page.locator('#viewTabs').is_visible()))
    page.click('#clearFilters')
    if shown(page) != DAILY or page.input_value('#searchInput'):
        out.append('Clear after a tile does not restore the last view (Daily)')

    # Chips: OR within a group, AND across the groups; each is a toggle that says so.
    for sel in ('[data-level="ks3"]', '[data-level="gcse"]', '[data-topic="number"]'):
        page.click(sel)
        if page.get_attribute(sel, 'aria-pressed') != 'true':
            out.append('chip %s: not aria-pressed after a tap' % sel)
    expected = sorted(page.evaluate("() => allCards.filter(c => /ks3|gcse/.test(c.dataset.levels) && "
                                    "c.dataset.topics.includes('number')).map(c => c._slug)"))
    if sorted(shown(page)) != expected or not expected:
        out.append('chips KS3 + GCSE + Number: %d shown, %d expected' % (len(shown(page)), len(expected)))
    page.click('#clearFilters')
    if page.locator('[aria-pressed="true"].filter-btn, [aria-pressed="true"].topic-btn').count() or shown(page) != DAILY:
        out.append('Clear does not release the chips and restore the view')

    # One level chip: every link on show opens at a level its game accepts, and the markup's link comes back after.
    plain = {c['slug']: c['href'] for c in cards}
    for level in LEVELS:
        page.click('[data-level="%s"]' % level)
        hrefs = page.evaluate("() => [...document.querySelectorAll('a.game-card:not(.hidden)')].map(c => c.getAttribute('href'))")
        if not hrefs:
            out.append('level %s: no games' % level)
        for href in hrefs:
            slug = slug_of(href)
            asked = parse_qs(urlsplit(href).query).get('level', [None])[0]
            if slug not in decls:
                continue
            if asked is None or asked not in decls[slug]:
                out.append('level %s: %s links %s, but the game accepts %s' % (level, slug, href, decls[slug]))
        page.click('[data-level="%s"]' % level)
    page.click('.view-tab[data-view="all"]')
    back = {slug_of(h): h for h in page.evaluate("() => [...document.querySelectorAll('a.game-card')].map(c => c.getAttribute('href'))")}
    if back != plain:
        out.append('links not restored once no level is pressed: %s' % [s for s in plain if back.get(s) != plain[s]][:5])
    out += errors
    ctx.close()
    return out


HEADER_SIZES = ((320, 568), (360, 780), (390, 844), (412, 915))
# The total stubbed to show (the page's loader shows it only from 10,000 answers, and the counts here are made up).
SHOW_TOTAL = ("() => { const t = document.querySelector('[data-maffs-answer-total]'); t.hidden = false; "
              "t.innerHTML = '<span class=\"ac-num\">1,234,567</span><span class=\"ac-label\">questions answered</span>'; }")
BOX = ("() => { const b = s => document.querySelector(s).getBoundingClientRect(); "
       "return {hdr: b('.site-header').height, tot: b('[data-maffs-answer-total]').top, inp: b('#searchInput').top, "
       "navShown: document.querySelector('.site-nav').getClientRects().length > 0, "
       "btnShown: document.querySelector('.site-menu-btn').getClientRects().length > 0, "
       "open: document.querySelector('.site-menu-btn').getAttribute('aria-expanded'), "
       "onBtn: document.activeElement === document.querySelector('.site-menu-btn')}; }")


def header_faults(browser, base, src, cards):
    """HOME-PHONE-HEADER (12 Dec 2026): on a phone the five header links sit behind a Menu button (one short row while it
    is closed, five 44 px links once open, Escape closes it, the Daily link still works) and the questions-answered
    total is above the search box; on a laptop the header and the total's place are as they were."""
    out = []
    for size in HEADER_SIZES + ((1280, 900),):
        where = '%dx%d' % size
        phone = size[0] <= 600
        ctx, page, errors = open_page(browser, base, src, counts_for(cards), size=size)
        page.evaluate(SHOW_TOTAL)
        box = page.evaluate(BOX)
        if phone:
            if box['hdr'] > 64:
                out.append('%s: the header is %d px tall with the menu closed, want one row (at most 64)' % (where, box['hdr']))
            if box['navShown'] or not box['btnShown'] or box['open'] != 'false':
                out.append('%s: the closed menu shows the nav, or has no Menu button (nav %s, button %s, aria-expanded %s)'
                           % (where, box['navShown'], box['btnShown'], box['open']))
            if not box['tot'] < box['inp']:
                out.append('%s: the total (top %d) is not above the search box (top %d)' % (where, box['tot'], box['inp']))
            page.click('.site-menu-btn')
            links = page.evaluate("() => [...document.querySelectorAll('.site-nav a')].map(a => "
                                  "[a.getClientRects().length > 0, Math.round(a.getBoundingClientRect().height)])")
            if len(links) != 5 or not all(v and h >= 44 for v, h in links):
                out.append('%s: after a tap the five header links are not all shown at 44 px: %s' % (where, links))
            if page.evaluate(BOX)['open'] != 'true':
                out.append('%s: the Menu button does not say aria-expanded=true once open' % where)
            page.keyboard.press('Escape')
            after = page.evaluate(BOX)
            if after['navShown'] or after['open'] != 'false' or not after['onBtn']:
                out.append('%s: Escape does not close the menu and return focus to the button (%s)' % (where, after))
            if size == (360, 780):
                page.click('.view-tab[data-view="most-played"]')
                page.click('.site-menu-btn')
                page.click('.site-nav a[href="/#daily"]')
                page.wait_for_timeout(200)
                if current_tab(page) != ['daily'] or page.evaluate(BOX)['navShown']:
                    out.append('%s: the header Daily link does not select Daily and close the menu (tab %s)' % (where, current_tab(page)))
        else:
            if box['btnShown'] or not box['navShown'] or not box['tot'] > box['inp']:
                out.append('%s: the laptop header or hero changed (button %s, nav %s, total top %d vs search top %d)'
                           % (where, box['btnShown'], box['navShown'], box['tot'], box['inp']))
        out += errors
        ctx.close()
    return out


def phone_faults(browser, base, src, cards):
    out = []
    for size in ((320, 568), (360, 780), (1280, 900)):
        ctx, page, errors = open_page(browser, base, src, counts_for(cards), size=size)
        if size[0] <= 600:
            page.click('.site-menu-btn')        # the header links are behind the Menu button on a phone
        for state in ('most-played', 'new', 'results'):
            if state == 'results':
                page.click('.tile[data-q="ratio"]')
            else:
                page.click('.view-tab[data-view="%s"]' % state)
            page.wait_for_timeout(100)
            where = '%dx%d, %s' % (*size, state)
            wide = page.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
            if wide > 0:
                out.append('%s: the page scrolls sideways by %d px' % (where, wide))
            nav = page.evaluate("() => { const n = document.querySelector('.site-nav'); return n.scrollWidth - n.clientWidth; }")
            if nav > 1:
                out.append('%s: the header nav scrolls sideways by %d px' % (where, nav))
            small = page.evaluate("s => [...document.querySelectorAll(s)].filter(e => e.getClientRects().length && "
                                  "e.getBoundingClientRect().height < 43.5).map(e => (e.textContent.trim() || e.id) + ' ' + "
                                  "Math.round(e.getBoundingClientRect().height))", CONTROLS)
            if small:
                out.append('%s: controls under 44 px: %s' % (where, small[:6]))
        out += errors
        ctx.close()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    src = PAGE.read_text(encoding='utf-8')
    cards = markup_cards(src)
    assert len(cards) > 100, 'card parser is blind'
    listed = set(load('check-meta').listed_slugs(ROOT))
    levels = load('check-levels')
    decls = {}
    for c in cards:
        page = ROOT / 'games' / c['slug'] / 'index.html'
        d = levels.parse_decl(page.read_text(encoding='utf-8')) if page.is_file() else None
        if d and d['levels']:
            decls[c['slug']] = d['levels']
    assert len(decls) > 90, 'level declaration parser is blind'

    fails = static_faults(src, listed)
    print('markup: %d cards, one per game: %s' % (len(cards), 'FAIL' if fails else 'PASS'))
    server, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for name, found in [('views and hashes', lambda: view_faults(browser, base, src, cards)),
                                ('tiles, chips, Clear and level links', lambda: filter_faults(browser, base, src, cards, decls)),
                                ('sizes', lambda: phone_faults(browser, base, src, cards)),
                                ('the phone Menu and the total', lambda: header_faults(browser, base, src, cards))]:
                got = found()
                fails += got
                print('%s: %s' % (name, 'FAIL' if got else 'PASS'))
            if a.selftest:
                first = re.search(r'<a href="[^"]*" class="game-card".*?</a>', src, re.S).group(0)
                dup = src.replace(first, first + '\n\n  ' + first, 1)
                caught = any('one card per game' in f for f in static_faults(dup, listed))
                print('plant a duplicated card: %s' % ('CAUGHT' if caught else 'MISSED'))
                if not caught:
                    fails.append('plant a duplicated card: not caught')
                for name, old, new in [('a strip between the finder and the games', '<div class="finder-body" id="finderBody">',
                                        '<div class="finder-body" id="finderBody"><div class="par-strip" id="x"></div>')]:
                    caught = any('feature panel' in f for f in static_faults(pc.apply_plant(src, old, new, name=name), listed))
                    print('plant %s: %s' % (name, 'CAUGHT' if caught else 'MISSED'))
                    if not caught:
                        fails.append('plant %s: not caught' % name)
                plants = [
                    ('Most played lowest first', 'return b.n - a.n ||', 'return a.n - b.n ||',
                     lambda s: view_faults(browser, base, s, cards)),
                    ('Most played ignores the last 28 days', "if (src && src.recent && typeof src.recent === 'object')", "if (false)",
                     lambda s: view_faults(browser, base, s, cards)),
                    ('a fifth daily game', "'52dle', 'maffscards'];", "'52dle', 'maffscards', 'split-it'];",
                     lambda s: view_faults(browser, base, s, cards)),
                    ('a tile that finds nothing', 'data-q="area"', 'data-q="zzqx"',
                     lambda s: filter_faults(browser, base, s, cards, decls)),
                    ('a nav that stays open on a phone', '.js .site-header .site-nav{display:none;}',
                     '.js .site-header .site-nav{display:flex;}', lambda s: header_faults(browser, base, s, cards)),
                    ('the total left under the search box on a phone', '.answer-total-link{order:2;}',
                     '.answer-total-link{order:4;}', lambda s: header_faults(browser, base, s, cards)),
                    ('the Daily Fermi tile drawn without the cards\' border', '.daily-tile{position:relative;display:flex;flex-direction:column;overflow:hidden;background:var(--white);border:2px solid var(--ink)',
                     '.daily-tile{position:relative;display:flex;flex-direction:column;overflow:hidden;background:var(--white);border:0',
                     lambda s: view_faults(browser, base, s, cards)),
                    ('the Daily Fermi tile left outside the grid', "if (inDaily) main.appendChild(dfCard);", "",
                     lambda s: view_faults(browser, base, s, cards)),
                    ('Level 4 sent as l4', "? 'level4' : level;", "? 'l4' : level;",
                     lambda s: filter_faults(browser, base, s, cards, decls)),
                ]
                for name, old, new, run in plants:
                    planted = pc.apply_plant(src, old, new, name=name)
                    try:
                        got = run(planted)
                    except Exception as e:                           # a plant that breaks the run is not "caught"
                        got = []
                        print('  %s raised %s' % (name, str(e)[:120]))
                    print('plant %s: %s' % (name, ('CAUGHT: ' + got[0][:100]) if got else 'MISSED'))
                    if not got:
                        fails.append('plant %s: not caught' % name)
            browser.close()
    finally:
        server.terminate()
        server.wait()
    for f in fails[:40]:
        print('FAIL:', f)
    print('finder: %s' % ('FAILED (%d)' % len(fails) if fails else 'OK'))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
