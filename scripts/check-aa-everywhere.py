#!/usr/bin/env python3
# ci-shards: Aa everywhere (every game in the roster, every escape room and its teacher page: exactly one Aa toggle; in Chromium switching it on sets the body text to OpenDyslexic and widens its letter spacing and line height; planted faults caught) | | 4
# ci-deps: schools/assets/analytics.js schools/assets/opendyslexic.css games/ escape-rooms/ .claude/rules/game-roster.md
# ci-deps: per-page
"""AA-EVERYWHERE (Jon, 15 Dec 2026, MEDEA): one Aa on every game and every escape room, and it does one thing.

Every game in .claude/rules/game-roster.md (a numbered row: listed and unlisted, not the withdrawn one), every escape
room (escape-rooms/<room>/index.html) and each room's teacher page (teacher.html) is opened in Chromium at 1280x800
(everything outside the local server refused). On each page:

  - exactly one Aa toggle: the elements analytics.js's AA_TOGGLE matches, counted, are one;
  - the text sample is the visible, not upper-cased element holding the most text of its own (20 characters at least): the prose;
  - pressing the toggle (a click on it) changes the computed font of <body> and of the sample to OpenDyslexic (first
    family), and was not OpenDyslexic before;
  - and widens the sample's letter spacing and its line height (computed, in px; `normal` is read as 0 and 1.2 x the font
    size), so spacing is page-wide and not only a font swap.
A page that fails says which of these it did not do.

    python -X utf8 scripts/check-aa-everywhere.py                 # every page, then the planted faults
    python -X utf8 scripts/check-aa-everywhere.py --shard 2/4     # CI: part 2 of 4 of the work units
    python -X utf8 scripts/check-aa-everywhere.py --page games/split-it    # one page (a path under the site root)
    python -X utf8 scripts/check-aa-everywhere.py --no-plants

The plants serve a real page changed in one way (a second Aa button; the toggle removed; the font rule gone; the spacing
rules gone) and require each to be reported.
"""
import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import bank_common as bc  # noqa: E402

ROSTER = ROOT / '.claude' / 'rules' / 'game-roster.md'
ANALYTICS = ROOT / 'schools' / 'assets' / 'analytics.js'
ROW = re.compile(r'^\|\s*(\d+)\s*\|[^|]*\|\s*`([^`]+)`\s*\|', re.M)
PLANT_PAGE = 'games/split-it'
FONT_PLANT_PAGE = PLANT_PAGE   # a cream page takes its Aa font from theme.css, so the plant overrides the tokens; no game's own rule to strip (NEW-LOOK-REST)

PROBE_JS = r"""([sel, mark]) => {
  const vis = (e) => { const r = e.getClientRects(); if (!r.length) return false; const s = getComputedStyle(e);
    return s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0 && r[0].width > 0 && r[0].height > 0; };
  const px = (v, fs) => v === 'normal' ? 0 : parseFloat(v) || 0;
  const read = (e) => { const s = getComputedStyle(e), fs = parseFloat(s.fontSize);
    return {family: s.fontFamily, ls: px(s.letterSpacing), lh: s.lineHeight === 'normal' ? 1.2 * fs : parseFloat(s.lineHeight), fs: fs}; };
  let el = document.querySelector('[data-aa-probe]');
  // the shared selector's matches, and any other button or link whose whole text is "Aa" (an older second toggle)
  const toggles = [...new Set([...document.querySelectorAll(sel), ...[...document.querySelectorAll('button,a,[role=button]')].filter(b => b.textContent.trim() === 'Aa')])];
  if (!el && mark) {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const own = new Map();
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const p = n.parentElement;
      if (!p || /^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(p.tagName)) continue;
      own.set(p, (own.get(p) || 0) + n.textContent.trim().length);
    }
    let best = 19;
    for (const [p, len] of own) { if (len > best && vis(p) && getComputedStyle(p).textTransform !== 'uppercase') { best = len; el = p; } }
    if (el) el.setAttribute('data-aa-probe', '1');
  }
  return {toggles: toggles.length, body: read(document.body), sample: el ? read(el) : null,
          sampleText: el ? el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : '') + ' ' + el.textContent.trim().slice(0, 24) : null};
}"""


def toggle_selector():
    m = re.search(r"var AA_TOGGLE = '([^']*)';", ANALYTICS.read_text(encoding='utf-8'))
    if not m:
        raise SystemExit('analytics.js defines no AA_TOGGLE')
    return m.group(1)


def games():
    return sorted(slug for num, slug in ROW.findall(ROSTER.read_text(encoding='utf-8'))
                  if (ROOT / 'games' / slug / 'index.html').exists())


def rooms():
    out = []
    for d in sorted((ROOT / 'escape-rooms').iterdir()):
        if d.is_dir() and d.name != 'assets' and 'http-equiv="refresh"' not in (d / 'index.html').read_text(encoding='utf-8'):   # a redirect (it-vengeance) is no room
            for f in ('index.html', 'teacher.html'):
                if (d / f).exists():
                    out.append('escape-rooms/%s/%s' % (d.name, '' if f == 'index.html' else f))
    return out


def pages():
    return ['games/%s/' % g for g in games()] + ['games/the-perfect-prank/'] + rooms()   # the first escape room lives under games/


def first_family(css):
    return css.split(',')[0].strip().strip('"\'')


def judge(off, on):
    """The faults of one page from its two readings (off, on): a list of plain sentences, empty when it is right."""
    out = []
    if off['toggles'] != 1:
        out.append('%d Aa toggles (exactly one wanted)' % off['toggles'])
        if off['toggles'] == 0:
            return out
    if on['toggles'] != 1 and off['toggles'] == 1:
        out.append('the Aa toggle count changed to %d after pressing it' % on['toggles'])
    if not off['sample']:
        out.append('no visible text of 20 or more characters to measure')
        return out
    for what, a, b in (('body', off['body'], on['body']), ('text %r' % off['sampleText'], off['sample'], on['sample'] or off['sample'])):
        if first_family(b['family']).lower() != 'opendyslexic':
            out.append('with Aa on the %s font is %s, not OpenDyslexic' % (what, first_family(b['family'])))
        elif first_family(a['family']).lower() == 'opendyslexic':
            out.append('the %s is OpenDyslexic with Aa off too' % what)
    s0, s1 = off['sample'], on['sample'] or off['sample']
    if not s1['ls'] > s0['ls']:
        out.append('letter spacing %.2fpx with Aa off, %.2fpx on: not wider (%s)' % (s0['ls'], s1['ls'], off['sampleText']))
    if not s1['lh'] > s0['lh'] + 0.01:
        out.append('line height %.1fpx with Aa off, %.1fpx on: not taller (%s)' % (s0['lh'], s1['lh'], off['sampleText']))
    return out


def measure(browser, base, path, sel, mutate=None, css=None):
    """(off, on) readings of one page; `mutate` rewrites the served HTML and `css` the shared opendyslexic.css (the plants)."""
    ctx = browser.new_context(viewport={'width': 1280, 'height': 800})
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
    ctx.route(bc.is_font_cdn, bc.serve_real_font)       # KaTeX and the text faces, from the pinned copies: pages that need KaTeX start
    if mutate:
        page_re = re.compile(r'/%s(\?[^/]*)?$' % re.escape(path))
        src = (ROOT / path / 'index.html').read_text(encoding='utf-8')
        ctx.route(lambda url: bool(page_re.search(url)),
                  lambda route: route.fulfill(status=200, content_type='text/html; charset=utf-8', body=mutate(src)))
    if css:
        ctx.route(lambda url: url.split('?')[0].endswith('/schools/assets/opendyslexic.css'),
                  lambda route: route.fulfill(status=200, content_type='text/css; charset=utf-8', body=css((ROOT / 'schools/assets/opendyslexic.css').read_text(encoding='utf-8'))))
    page = ctx.new_page()
    try:
        page.goto(base + '/' + path + ('?cb=aa' if path.endswith('/') else ''), wait_until='load', timeout=20000)
        page.wait_for_timeout(300)
        off = page.evaluate(PROBE_JS, [sel, True])
        if off['toggles'] >= 1:
            page.evaluate("(sel) => document.querySelector(sel).click()", sel)
            page.wait_for_timeout(200)
        on = page.evaluate(PROBE_JS, [sel, False])
        return off, on
    finally:
        ctx.close()


def plants():
    """(name, page, page rewrite, shared-css rewrite) on one real game page: each must produce a fault."""
    page_rule = r"body\.accessible\{[^}]*\}"
    def no_font(h):
        # the Aa font rule gone: Aa no longer switches the font tokens to OpenDyslexic (they are theme.css's, on every cream page)
        h = re.sub(r"font-family:'OpenDyslexic',sans-serif ?!important;", '', h)   # a page's own copy of the rule, where it keeps one
        out = h.replace('</head>', '<style>body.accessible{--font-text:Arial,sans-serif !important;--font-num:Arial,sans-serif !important}</style></head>', 1)
        if out == h:
            raise SystemExit('plant anchor missing: </head>')
        return out

    def no_spacing_page(h):
        out = re.sub(r'letter-spacing:\.12em;word-spacing:\.16em', '', h, count=1)
        if out == h:
            raise SystemExit('plant anchor missing: the page spacing rule')
        return out

    def no_spacing_css(c):
        out = re.sub(r'body\.accessible,body\.accessible-mode\{[^}]*\}', '', c, count=1)
        out = re.sub(r'body\.accessible :where\([^{]*\{line-height:var\(--aa-lh\)\}', '', out, count=1)
        if out == c:
            raise SystemExit('plant anchor missing: the shared spacing rules')
        return out
    return [
        ('a second Aa button', PLANT_PAGE, lambda h: h.replace('<body>', '<body><button class="a11y-toggle" type="button">Aa</button>', 1), None),
        ('the toggle removed', PLANT_PAGE, lambda h: re.sub(r'<button[^>]*id="a11yToggle"[^>]*>.*?</button>', '', h, count=1, flags=re.S), None),
        ('the font rule gone', FONT_PLANT_PAGE, no_font, None),
        ('the spacing rules gone (page and shared)', PLANT_PAGE, no_spacing_page, no_spacing_css),
    ]


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--page', nargs='*', help='check these pages only (e.g. games/split-it/)')
    ap.add_argument('--no-plants', action='store_true')
    bc.shard_args(ap)
    a = ap.parse_args()
    sel = toggle_selector()
    allp = a.page if a.page else pages()
    plant_list = [] if (a.no_plants or a.page) else plants()
    units = ['page: ' + p for p in allp] + ['plant: ' + n for n, _, _, _ in plant_list]
    shard = bc.Shard(__file__, a)
    mine = shard.pick(units)
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    bad = []
    n = 0
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for p in allp:
                if 'page: ' + p not in mine:
                    continue
                with shard.unit('page: ' + p):
                    n += 1
                    try:
                        off, on = measure(browser, base, p, sel)
                        faults = judge(off, on)
                    except Exception as e:  # a page that will not load is a fault, named
                        faults = ['could not be measured: %s' % str(e)[:120]]
                    for f in faults:
                        bad.append('%s: %s' % (p, f))
            for name, ppage, mut, css in plant_list:
                if 'plant: ' + name not in mine:
                    continue
                with shard.unit('plant: ' + name):
                    off, on = measure(browser, base, ppage + '/', sel, mut, css)
                    faults = judge(off, on)
                    print('  plant %-26s %s' % (name, ('caught: ' + faults[0]) if faults else '*** MISSED ***'))
                    if not faults:
                        bad.append('plant not caught: ' + name)
            browser.close()
    finally:
        proc.terminate()
        proc.wait()
    print('Aa everywhere: %d page(s) measured' % n)
    for b in bad:
        print('  FAIL  ' + b)
    print('PASS' if not bad else 'FAIL')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
