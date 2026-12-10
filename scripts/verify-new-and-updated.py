#!/usr/bin/env python3
# ci-line: New and updated (the view's dated cards, ordering, cap, one card per game, expiry, badges, filter sets and phone compact controls; the strips' New flags expire on the same rule; four plants caught) | --selftest
# ci-deps: index.html
"""NEW-AND-UPDATED, Jon, 3 Nov 2026. Browser observations checked against
the cards' metadata in the markup, read independently in Python. No production requests.
Since NEW-LOOK-A2 (10 Dec 2026) New and updated is one of the finder's views (/#new): it holds the games' own cards,
moved, not copies.
The only clock replacement is in the test's served copy of the page.
"""
import argparse
from datetime import date, timedelta
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

import bank_common as bc
import plant_common as pc
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'index.html'
TODAY = date(2026, 11, 3)
SIZES = [(320, 568), (375, 667), (390, 844)]
NOTE = ("The newest games first, and games that have had real work done: new questions, new levels or new help. "
        "Every game feeds the leaderboards and keeps a score history on your device.")


class Attrs(HTMLParser):
    def handle_starttag(self, tag, attrs):
        self.attrs = dict(attrs)


def level_cards(src):
    """The cards as the markup has them; the view the script builds cannot supply expectations."""
    src = src[src.index('<!-- FINDER CARDS -->'):]
    cards = []
    for match in re.finditer(r'<a\b[^>]*class="game-card"[^>]*>(.*?)</a>', src, re.S):
        parser = Attrs()
        parser.feed(match.group(0).split('>', 1)[0] + '>')
        attrs = parser.attrs
        title = re.search(r'<div class="card-title">(.*?)</div>', match.group(1), re.S)
        cards.append(dict(attrs, slug=attrs['href'].split('?')[0],
                          title=unescape(title.group(1)).strip(),
                          text=unescape(re.sub('<[^>]+>', ' ', match.group(1))).lower()))
    assert len(cards) > 100, 'card parser is blind'
    return cards


def expected(cards, today):
    live = {}
    for card in cards:
        if 'data-badge' not in card:
            continue
        stamp = date.fromisoformat(card['data-badge-date'])
        assert stamp.isoformat() == card['data-badge-date'], 'noncanonical badge date'
        if 0 <= (today - stamp).days < 56:  # a date after today is not live yet (LIST-TWO-DEC, Amendment 1)
            live.setdefault(card['slug'], card)
    return sorted(live.values(), key=lambda c: (-date.fromisoformat(c['data-badge-date']).toordinal(),
                  c['data-badge'] != 'new', c['title'].casefold()))


def source_check(src):
    section = src[src.index('<!-- NEW AND UPDATED SECTION -->'):src.index('<!-- FINDER CARDS -->')]
    return ['hand card left in section'] if re.search(r'class="game-card"', section) else []


def open_page(browser, base, src, today, size=(1280, 900)):
    clock = 'function mfgToday() { return new Date(); }'
    assert src.count(clock) == 1, 'clock stub target moved'
    src = src.replace(clock, "function mfgToday() { return new Date('%sT12:00:00'); }" % today.isoformat())
    ctx = browser.new_context(viewport=dict(width=size[0], height=size[1]),
                              is_mobile=size[0] <= 600, has_touch=size[0] <= 600)
    ctx.route(lambda url: not url.startswith(base), bc.serve_real_font)
    ctx.route(base + '/?cb=*', lambda route: route.fulfill(
        status=200, content_type='text/html; charset=utf-8', body=src))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.goto(base + '/?cb=new-and-updated-' + today.isoformat() + '#new', wait_until='load')
    page.evaluate('document.fonts.ready')
    return ctx, page, errors


def check_page(page, cards, today):
    fails = []
    want = expected(cards, today)
    got = page.locator('#cmpNew .game-card').evaluate_all(
        "(cs) => cs.map(c => ({href:c.getAttribute('href'), slug:c.getAttribute('href').split('?')[0], "
        "kind:c.dataset.badge, date:c.dataset.badgeDate, fresh:c.dataset.fresh, "
        "ribbon:c.querySelector('.fresh-badge')?.textContent, ids:c.querySelectorAll('[id]').length + (c.id ? 1 : 0)}))")
    if [c['slug'] for c in got] != [c['slug'] for c in want[:12]]:
        fails.append('order/cap/dedup: got %s expected %s' % ([c['slug'] for c in got], [c['slug'] for c in want[:12]]))
    for actual, original in zip(got, want[:12]):
        if (actual['href'], actual['kind'], actual['date'], actual['fresh'], actual['ribbon'], actual['ids']) != (
                original['href'], original['data-badge'], original['data-badge-date'], '1',
                'New' if original['data-badge'] == 'new' else 'Updated', 0):
            fails.append('copy lost href, metadata or ribbon, or duplicated id: %s' % actual)
    if page.locator('#cmpNew').is_visible() != bool(want):
        fails.append('whole section visibility differs from live badges')
    if today == TODAY:
        for slug in ('who-ate-all-the-pies', 'i-found-a-mark'):
            if 'games/' + slug + '/' not in [c['slug'] for c in got]:
                fails.append(slug + ' missing on 3 Nov')
    if page.locator('#cmpNew h2').text_content() != 'New and updated':
        fails.append('heading changed')
    if page.locator('#cmpNew .section-note').text_content() != NOTE:
        fails.append('note changed')
    if page.locator('#cmpNew .section-note a').get_attribute('href') != 'leaderboards/':
        fails.append('leaderboards link lost')
    if page.locator('#cmpNew').get_attribute('data-mfg-section') != 'new-and-updated':
        fails.append('section label changed')
    # Every live game, not only the twelve the view holds, is flagged and badged; no other card is.
    live_slugs = {c['slug'] for c in want}
    badged = page.evaluate("() => [...document.querySelectorAll('.game-card')].filter(c => c.dataset.fresh === '1' && "
                           "c.querySelector('.fresh-badge')).map(c => c.getAttribute('href').split('?')[0])")
    if sorted(badged) != sorted(live_slugs):
        fails.append('badged cards differ from the live games: %s' % sorted(set(badged) ^ live_slugs))
    # Independently derive each filtered set from the cards' markup. Compare what shows and the portal's count.
    for levels, topics, search in [
            ([], [], 'pies'), (['gcse'], [], ''), (['ks3'], ['number'], ''), ([], ['statistics'], ''),
            (['gcse', 'core'], ['statistics', 'number'], ''), (['l4'], [], 'normal'), ([], [], 'no-such-game-xyz')]:
        # Whether a card matches the search is asked of the page's own MaffsSearch.match (the one search rule,
        # schools/assets/search.js; contract SEARCH-KEYWORDS, Amendment 1), never restated here.
        dom = page.evaluate("""q => { setView('all');
            return [...document.querySelectorAll('.game-card')]
              .map(c => [c.getAttribute('href'), !q || window.MaffsSearch.match(c, q)]); }""", search)
        if [h for h, _ in dom] != [c['href'] for c in cards]:
            fails.append('the page\'s cards differ from the source cards (%d on the page, %d read)' % (len(dom), len(cards)))
            continue
        selected = {c['slug'] for c, (_, hit) in zip(cards, dom)
                    if (not levels or any(x in c.get('data-levels', '') for x in levels))
                    and (not topics or any(x in c.get('data-topics', '') for x in topics))
                    and hit}
        observed = page.evaluate("""s => {
            activeLevels=s.levels; activeTopics=s.topics;
            document.getElementById('searchInput').value=s.search;
            applyFilters(); compactSecondary();
            return {slugs:[...document.querySelectorAll('.game-card:not(.hidden)')]
                    .map(c=>c.getAttribute('href').split('?')[0]).sort(),
                    count:document.getElementById('gameCount').textContent};
        }""", dict(levels=levels, topics=topics, search=search))
        if observed['slugs'] != sorted(selected) or observed['count'] != (
                str(len(selected)) + (' game' if len(selected) == 1 else ' games')):
            fails.append('filter results wrong: %s: %s' % ((levels, topics, search), observed))
    return fails


# The strips' New flags (WWIUT-STAND-OUT, 22 Nov 2026): every .par-flag with data-badge-date expires on the game
# badges' rule, read here from the markup, never from the page's script. Each flag is checked on the last day it shows
# and the first day it is gone.
FLAG = re.compile(r'<span class="par-flag" id="([A-Za-z]+)" data-badge-date="(\d{4}-\d{2}-\d{2})"')


def strip_flags(src):
    flags = {i: date.fromisoformat(d) for i, d in FLAG.findall(src)}
    assert {'parFlag', 'usesFlag'} <= set(flags), 'strip flag parser is blind: %s' % flags
    return flags


def check_flags(browser, base, src, flags):
    fails = []
    days = sorted({d.fromordinal(d.toordinal() + n) for d in flags.values() for n in (-1, 55, 56)})  # the day before its date: not shown yet
    for today in days:
        ctx, page, errors = open_page(browser, base, src, today)
        fails.extend(errors)
        for fid, stamp in flags.items():
            want = 0 <= (today - stamp).days < 56
            shown = page.evaluate("i => getComputedStyle(document.getElementById(i)).display !== 'none'", fid)
            if shown != want:
                fails.append('strip flag #%s (%s) on %s: %s, expected %s' % (
                    fid, stamp, today, 'shown' if shown else 'hidden', 'shown' if want else 'hidden'))
        ctx.close()
    return fails


# A card dated the day after the test's today: neither in "New and updated" nor badged (LIST-TWO-DEC, Amendment 1).
FUTURE_CARD = ('href="games/y-so-steep/" class="game-card" data-badge="new" data-badge-date="2026-12-06"',
               'href="games/y-so-steep/" class="game-card" data-badge="new" data-badge-date="%s"' % (TODAY + timedelta(days=1)).isoformat())


def check_future(page, slug='games/y-so-steep/'):
    shown = page.locator('#cmpNew .game-card[href^="%s"]' % slug).count()
    badged = page.locator('.game-card[href^="%s"] .fresh-badge' % slug).count()
    fresh = page.locator('.game-card[href^="%s"][data-fresh="1"]' % slug).count()
    return ['a card dated after today is live (%d in New and updated, %d badged, %d fresh)' % (shown, badged, fresh)] \
        if shown or badged or fresh else []


def check_phone(page):
    fails = []
    group = page.locator('#cmpNew')
    cards = page.locator('#cmpNew .game-card')
    n = cards.count()
    # A reader who asked for this view sees its cards; its button folds them away and brings them back.
    if 'cmp-on' not in group.get_attribute('class') or 'cmp-open' not in group.get_attribute('class'):
        fails.append('phone view does not arrive open in its compact form')
    if page.locator('#cmpNew [data-cmp-count]').text_content() != str(n) or not n:
        fails.append('phone summary count is stale')
    if not cards.first.is_visible():
        fails.append('phone cards hidden on arrival')
    toggle = page.locator('#cmpNew .cmp-toggle')
    toggle.click()
    if toggle.get_attribute('aria-expanded') != 'false' or cards.first.is_visible():
        fails.append('phone toggle does not close cards')
    toggle.click()
    if toggle.get_attribute('aria-expanded') != 'true' or not cards.first.is_visible():
        fails.append('phone toggle does not open cards')
    if page.evaluate('document.documentElement.scrollWidth > innerWidth'):
        fails.append('phone sideways overflow')
    # Use the actual control: a pressed chip puts the view away and shows the results.
    page.locator('.filter-btn.gcse').click()
    if group.is_visible() or cards.count() or not page.locator('#gameGrid .game-card:not(.hidden)').count():
        fails.append('phone chip does not replace the view with results')
    return fails


def run(selftest):
    src = PAGE.read_text(encoding='utf-8')
    cards = level_cards(src)
    assert len(expected(cards, TODAY)) > 12, 'cap test needs more than 12 live games'
    fails = source_check(src)
    server, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            # Include the oldest badge's exact expiry boundary and a date after
            # every current badge expires.
            for today in (TODAY, date(2026, 11, 13), date(2030, 1, 1)):
                ctx, page, errors = open_page(browser, base, src, today)
                found = check_page(page, cards, today) + errors
                fails.extend(found)
                print('%s: %s (%d live games)' % (today, 'FAIL' if found else 'PASS', len(expected(cards, today))))
                ctx.close()
            flags = strip_flags(src)
            found = check_flags(browser, base, src, flags)
            fails.extend(found)
            print('strip flags %s: %s' % (', '.join('#%s %s' % kv for kv in sorted(flags.items())), 'FAIL' if found else 'PASS'))
            future = pc.apply_plant(src, *FUTURE_CARD, name='a card dated after today')
            ctx, page, errors = open_page(browser, base, future, TODAY)
            found = check_future(page) + errors
            fails.extend(found)
            print('a card dated %s, the day after %s: %s' % ((TODAY + timedelta(days=1)).isoformat(), TODAY, 'FAIL' if found else 'PASS'))
            ctx.close()
            for size in SIZES:
                ctx, page, errors = open_page(browser, base, src, TODAY, size)
                found = check_phone(page) + errors
                fails.extend(found)
                print('phone %dx%d: %s' % (*size, 'FAIL' if found else 'PASS'))
                ctx.close()
            if selftest:
                plants = [
                    ('order reversed', 'b.dataset.badgeDate.localeCompare(a.dataset.badgeDate)',
                     'a.dataset.badgeDate.localeCompare(b.dataset.badgeDate)'),
                    ('cap removed', 'liveCards.slice(0, NEW_CAP)', 'liveCards'),
                    ('hand card left', '<div class="games-grid" data-cmp-hide></div>',
                     '<div class="games-grid" data-cmp-hide><a class="game-card" href="games/stale/">Stale</a></div>'),
                ]
                for name, old, new in plants:
                    planted = pc.apply_plant(src, old, new, name=name)
                    ctx, page, errors = open_page(browser, base, planted, TODAY)
                    found = source_check(planted) + check_page(page, cards, TODAY)
                    caught = pc.is_caught(found, errors or None)
                    print('plant %s: %s' % (name, 'CAUGHT' if caught else 'MISSED/ERROR'))
                    if not caught:
                        fails.append('plant %s: %s' % (name, errors or 'not caught'))
                    ctx.close()
                planted = pc.apply_plant(future, 'return ageDays >= 0 && ageDays < BADGE_DAYS;', 'return ageDays < BADGE_DAYS;',
                                         name='a date after today counted as live')
                ctx, page, errors = open_page(browser, base, planted, TODAY)
                caught = pc.is_caught(check_future(page), errors or None)
                print('plant a date after today counted as live: %s' % ('CAUGHT' if caught else 'MISSED/ERROR'))
                if not caught:
                    fails.append('plant a date after today counted as live: %s' % (errors or 'not caught'))
                ctx.close()
                planted = pc.apply_plant(src, "document.querySelectorAll('.par-flag[data-badge-date]')",
                                         "document.querySelectorAll('#parFlag[data-badge-date]')",
                                         name='the expiry ignores the new flag')
                found = check_flags(browser, base, planted, flags)
                caught = any(f.startswith('strip flag #usesFlag') for f in found)
                print('plant the expiry ignores the new flag: %s' % ('CAUGHT' if caught else 'MISSED/ERROR'))
                if not caught:
                    fails.append('plant the expiry ignores the new flag: not caught (%s)' % found[:2])
            browser.close()
    finally:
        server.terminate()
        server.wait()
    for fail in fails:
        print('FAIL:', fail)
    print('New and updated: %s (%d failures)' % ('FAIL' if fails else 'PASS', len(fails)))
    return bool(fails)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--selftest', action='store_true')
    sys.exit(run(parser.parse_args().selftest))
