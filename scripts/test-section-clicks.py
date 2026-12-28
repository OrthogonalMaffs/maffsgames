#!/usr/bin/env python3
"""Portal section clicks: does every labelled element fire exactly one section_clicked?

WHAT IT PROVES
--------------
schools/assets/analytics.js has one delegated listener for portal feature sections
(data-mfg-section / data-mfg-item, added 1 Oct 2026). This test loads the real portal
with the REAL analytics.js -- not serve-stubbed.py's no-op -- and reads what would have
been posted to the Sheet, so it checks the payload as it would land in the columns:

  1. each labelled link fires one section_clicked, action open-link, with the right
     section, item and position, in game_slug / filter_type / filter_value;
  2. each toggle fires one toggle-open when it opens, and nothing when it closes;
  3. no click is held up: the listener never calls preventDefault;
  4. a game card (including one inside the labelled New and updated section) still
     fires game_card_clicked and never section_clicked;
  5. the Misunderstood Maths card still fires fact_expanded and never section_clicked;
  6. on every page with download links (contract DOWNLOAD-COUNTS, 20 Nov 2026: core-maths/counting-players/,
     printables/ and the two Ugh, stats pages with a CSV link), each download link (an <a> with a download
     attribute) fires one section_clicked with action download and its own item, and each ordinary labelled
     link on those pages still fires open-link. Every a[download] on those pages is tested.
  7. a download built in the browser (contract UGH-STATS-BUTTON-DOWNLOADS, 21 Nov 2026: the CSV buttons on
     ugh-stats/half-our-games/ and whos-playing/, data-mfg-download): with the page's data served locally, so the
     button is shown, one click fires exactly ONE section_clicked with action download and its section and item
     (not two: the helper's temporary <a download> is not counted; not zero), and the helper's blob download did
     run once. Every data-mfg-download element on those pages is tested.

NOTHING LEAVES THE MACHINE
--------------------------
mfg() only sends on maffsgames.co.uk, so the repo is served under that origin by a
Playwright route; the browser never contacts the real site. Every request to the
Apps Script endpoint is answered locally and recorded; every other host is aborted.

    python scripts/test-section-clicks.py
"""
import asyncio, json, mimetypes, os, re, sys
from urllib.parse import urlsplit, unquote
from playwright.async_api import async_playwright
import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = "https://maffsgames.co.uk"

def expected_from_page(rel="index.html"):
    """([(section, item, position, action)] for the links, [(section, item, position)] for the toggles), read from
    the page's own markup order (rel: the repo path of its file; action "download" for an <a> with a download
    attribute, else "open-link"): a labelled element's position is its place among its section's
    data-mfg-item elements, in page order (the rule analytics.js applies). Nothing here is a hand copy of the
    page, so reordering the cards moves the expectation with them (FRONT-PAGE-ROOM-ORDER broke the old table)."""
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        html = f.read()
    links, toggles, section, pos = [], [], None, 0
    for m in re.finditer(r"<(\w+)([^>]*data-mfg-(?:section|item)=[^>]*)>", html):
        tag, attrs = m.group(1), m.group(2)
        sec = re.search(r'data-mfg-section="([^"]+)"', attrs)
        item = re.search(r'data-mfg-item="([^"]+)"', attrs)
        if sec:
            section, pos = sec.group(1), 0
        if item:
            pos += 1
            if tag == "button" and "aria-expanded" in attrs:
                toggles.append((section, item.group(1), pos))
            else:
                is_download = (tag == "a" and re.search(r"(?:^|\s)download(?:[\s=]|$)", attrs)) or \
                    (tag != "a" and re.search(r"(?:^|\s)data-mfg-download(?:[\s=]|$)", attrs))
                links.append((section, item.group(1), pos, "download" if is_download else "open-link"))
    return links, toggles


# Pages with download links: (URL path, repo file). check-download-labels.py fails any unlabelled one.
DOWNLOAD_PAGES = [
    ("/core-maths/counting-players/", "core-maths/counting-players/index.html"),
    ("/printables/", "printables/index.html"),
    ("/ugh-stats/flu-and-answers/", "ugh-stats/flu-and-answers/index.html"),
    ("/ugh-stats/one-class/", "ugh-stats/one-class/index.html"),
    # Download buttons (data-mfg-download): the CSV is built in the browser once the page's data has loaded.
    ("/ugh-stats/half-our-games/", "ugh-stats/half-our-games/index.html"),
    ("/ugh-stats/whos-playing/", "ugh-stats/whos-playing/index.html"),
]


EXPECTED_LINKS, EXPECTED_TOGGLES = expected_from_page()

# Records whether anything before this point cancelled the click, then stops the
# navigation itself, so one page load serves every click. Bubble phase on window:
# it runs after every listener the page has.
INIT = """
window.__prevented = [];
window.__blobs = 0;
window.addEventListener('click', function(e) {
  window.__prevented.push(e.defaultPrevented);
  var a = e.target.closest && e.target.closest('a[href]');
  if (a && a.hasAttribute('download') && /^blob:/.test(a.href)) window.__blobs++;   // a download built in the page
  if (a) e.preventDefault();
});
"""


async def main():
    posts = []
    fails = []
    downloads = 0

    async def route(r):
        url = r.request.url
        if url.startswith(ORIGIN):
            path = unquote(urlsplit(url).path)
            if path.endswith("/"):
                path += "index.html"
            f = os.path.join(ROOT, path.lstrip("/").replace("/", os.sep))
            if os.path.isfile(f):
                ctype = mimetypes.guess_type(f)[0] or "application/octet-stream"
                body = open(f, "rb").read()
                if path == "/index.html":
                    # Keep the generated badge section populated even after its
                    # current dates expire. Only the test's routed copy changes.
                    body = body.replace(b"function mfgToday() { return new Date(); }",
                                        b"function mfgToday() { return new Date('2026-11-03T12:00:00'); }")
                await r.fulfill(status=200, body=body, content_type=ctype)
            else:
                await r.fulfill(status=404, body=b"")
        elif urlsplit(url).netloc == "script.google.com":
            if r.request.method == "POST":
                posts.append(json.loads(r.request.post_data or "{}"))
            await r.fulfill(status=200, body=b'{"ok":true}', content_type="application/json")
        else:
            await r.abort()

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900})
        await ctx.route("**/*", route)
        await ctx.add_init_script(INIT)
        page = await ctx.new_page()
        await page.goto(ORIGIN + "/?cb=section-clicks", wait_until="load")
        await page.wait_for_timeout(500)

        async def click(selector):
            n = len(posts)
            await page.evaluate("s => document.querySelector(s).click()", selector)
            await page.wait_for_timeout(250)
            return posts[n:]

        def check(label, got, want_event, want=None):
            names = [g.get("event") for g in got]
            if names.count(want_event) != 1 or ("section_clicked" in names and want_event != "section_clicked"):
                fails.append("%s: expected one %s, got %s" % (label, want_event, names))
                return
            if want:
                ev = [g for g in got if g["event"] == want_event][0]
                for k, v in want.items():
                    if ev.get(k) != v:
                        fails.append("%s: %s = %r, expected %r" % (label, k, ev.get(k), v))
            print("  ok  %-40s %s" % (label, want_event))

        def fields(sec, item, pos, action):
            return {"section": sec, "item": item, "position": pos, "action": action,
                    "game_slug": item, "filter_type": sec,
                    "filter_value": "v1|pos=%d;action=%s" % (pos, action)}

        print("labelled links")
        for sec, item, pos, action in EXPECTED_LINKS:
            sel = '[data-mfg-section="%s"] [data-mfg-item="%s"]' % (sec, item)
            check("%s / %s" % (sec, item), await click(sel), "section_clicked",
                  fields(sec, item, pos, action))

        print("toggles: opening fires, closing does not")
        for sec, item, pos in EXPECTED_TOGGLES:
            sel = '[data-mfg-section="%s"] [data-mfg-item="%s"]' % (sec, item)
            check("%s / %s (open)" % (sec, item), await click(sel), "section_clicked",
                  fields(sec, item, pos, "toggle-open"))
            got = await click(sel)
            if got:
                fails.append("%s / %s (close): expected nothing, got %s" % (sec, item, [g.get("event") for g in got]))
            else:
                print("  ok  %-40s nothing" % ("%s / %s (close)" % (sec, item)))

        print("unchanged events")
        check("game card (in the finder grid)", await click('#gameGrid a.game-card:not(.hidden)'),
              "game_card_clicked")
        await click('.view-tab[data-view="new"]')   # the view takes the games' own cards when it is chosen
        check("game card (inside new-and-updated)", await click('[data-mfg-section="new-and-updated"] a.game-card'),
              "game_card_clicked", {"section": "New and updated"})
        check("Misunderstood Maths: Read more", await click('#factToggle'), "fact_expanded")

        labelled = await page.evaluate("document.querySelectorAll('[data-mfg-item]').length")
        tested = len(EXPECTED_LINKS) + len(EXPECTED_TOGGLES)
        if labelled != tested:
            fails.append("%d labelled elements on the portal, %d tested" % (labelled, tested))
        if any(await page.evaluate("window.__prevented")):
            fails.append("a click was cancelled before the test's own handler: navigation would be held up")

        print("download links (and the ordinary links beside them)")
        downloads = 0
        for url, rel in DOWNLOAD_PAGES:
            links, toggles = expected_from_page(rel)
            await page.goto(ORIGIN + url + "?cb=section-clicks", wait_until="load")
            await page.wait_for_timeout(500)
            n_buttons = 0
            for sec, item, pos, action in links:
                sel = '[data-mfg-section="%s"] [data-mfg-item="%s"]' % (sec, item)
                is_button = await page.evaluate("s => { const e = document.querySelector(s); return !!e && e.tagName !== 'A' "
                                                "&& e.hasAttribute('data-mfg-download'); }", sel)
                if is_button:
                    n_buttons += 1
                    try:   # shown only once the page's data has loaded (served locally by the route)
                        await page.wait_for_selector(sel, state="visible", timeout=10000)
                    except Exception:
                        fails.append("%s%s: the download button never appeared (its data did not load)" % (url, item))
                        continue
                    blobs = await page.evaluate("window.__blobs")
                got = await click(sel)
                check("%s%s (%s%s)" % (url, item, action, ", button" if is_button else ""), got, "section_clicked",
                      fields(sec, item, pos, action))
                if is_button:
                    made = await page.evaluate("window.__blobs") - blobs
                    if made != 1:
                        fails.append("%s%s: the button made %d blob download(s), expected 1 (its handler did not run?)"
                                     % (url, item, made))
            n_dl = sum(1 for l in links if l[3] == "download")
            downloads += n_dl
            on_page = await page.evaluate("document.querySelectorAll('a[download], [data-mfg-download]').length")
            if n_dl == 0 or on_page != n_dl:
                fails.append("%s: %d a[download] or data-mfg-download on the page, %d tested" % (url, on_page, n_dl))
            want_button = url in ("/ugh-stats/half-our-games/", "/ugh-stats/whos-playing/")
            if (n_buttons == 1) != want_button or n_buttons > 1:
                fails.append("%s: %d download button(s) tested, expected %d" % (url, n_buttons, 1 if want_button else 0))
            labelled_here = await page.evaluate("document.querySelectorAll('[data-mfg-item]').length")
            if labelled_here != len(links) + len(toggles) or toggles:
                fails.append("%s: %d labelled elements, %d links tested (toggles here: %d)"
                             % (url, labelled_here, len(links), len(toggles)))
            if url == "/printables/" and not any(l[3] == "open-link" for l in links):
                fails.append("/printables/: no ordinary labelled link left to prove open-link")
            if any(await page.evaluate("window.__prevented")):
                fails.append("%s: a click was cancelled before the test's own handler" % url)
        await browser.close()

    print()
    if fails:
        print("FAIL")
        for f in fails:
            print("  -", f)
        sys.exit(1)
    print("OK - %d labelled elements, each one section_clicked; game cards and facts unchanged; "
          "%d downloads (links and buttons), each one section_clicked action download" % (labelled, downloads))


if __name__ == "__main__":
    asyncio.run(main())
