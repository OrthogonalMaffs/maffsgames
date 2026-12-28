#!/usr/bin/env python3
# ci-line: Escape-room difficulty stars (every live room's start screen and teacher page show its hub card's rating, with the text equivalent; "Suits a top set" on 3-star teacher pages only; no sideways scroll at 320 px on the rooms, teacher pages, hub and front page) |  && --selftest
# ci-deps: escape-rooms/ index.html scripts/check-teacher-invite.py
"""Browser test for the escape-room difficulty rating (contract ESCAPE-DIFFICULTY, 10 Oct 2026).

    python scripts/test-escape-rating.py

check-escape-rooms.py derives each room's rating from its locks' grades and fails a hub or front-page card
that disagrees. The start screen and the teacher page are drawn at run time by rating.js, so this test
plays them in Chromium and holds them to the hub card:

  start    every live room's start screen (#scrBrief) shows one .rating with the hub card's data-stars, the
           same visible label ("★★ Core · grades 4–5") and the text equivalent ("Difficulty: 2 of 3, Core,
           grades 4–5"); "Suits a top set" appears nowhere on it
  teacher  the room's teacher.html shows the same rating, and "Suits a top set" exactly when it is ★★★
  label    a labelled room (room.js `label`/`labelFor`, contract STARTER-LABEL: Big School Begins, held, so its
           room is play.html) shows its label chip and no stars on the start screen ("Starter", data-label,
           "Level: Starter", no data-stars, no ★), and its teacher page shows the label, "for <labelFor>" and
           the derived stars chip ("Starter, for Year 6 and new Year 7 · ★ Warm-up · grades 1–3")
  phone    at 320x568, no sideways scroll on each room's start screen, each teacher page, the hub and the
           front page (the longest label is "★★★ Challenge · grades 6–9"). On a teacher page the answer
           tables (table.tt) are hidden first: they are its known overflow, allowlisted in check-site
           (todo §1.37), and this test is about everything else, the rating included
  unlisted a room whose canon §11.1 State is Unlisted, whose index.html is noindex and which has no hub card is
           skipped (it is merged for Jon to play before it is listed, ruling on #1213, Project Claude, 22 Dec 2026);
           an Unlisted room with a hub card fails; the live rooms are still held to their hub card's rating.
           `--selftest` plants both.
"""
import asyncio
import importlib.util
import os
import pathlib
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = pathlib.Path(HERE).parent
_spec = importlib.util.spec_from_file_location("teacher_invite", os.path.join(HERE, "check-teacher-invite.py"))
ti = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ti)

RATING = """(sel) => [...document.querySelectorAll(sel + ' .rating')].map(r => ({
  stars: r.getAttribute('data-stars'),
  label: (r.querySelector('[aria-hidden="true"]') || {}).textContent,
  sr: (r.querySelector('.sr-only') || {}).textContent }))"""
TOPSET = "(sel) => (document.querySelector(sel) || document.body).textContent.includes('Suits a top set')"
WIDE = "() => document.documentElement.scrollWidth - document.documentElement.clientWidth"


def hub_cards():
    html = (ROOT / "escape-rooms" / "index.html").read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r'<a class="room-card" href="([a-z0-9-]+)/".*?</a>', html, re.S):
        c = re.search(r'data-stars="(\d)"><span aria-hidden="true">([^<]*)</span><span class="sr-only">([^<]*)</span>', m.group(0))
        if c:
            out[m.group(1)] = {"stars": c.group(1), "label": c.group(2).replace("&middot;", "·"), "sr": c.group(3)}
    return out


def labelled_rooms():
    """{slug: (label, labelFor, the page that holds its engine)} for every room.js with a label."""
    out = {}
    for d in sorted((ROOT / "escape-rooms").iterdir()):
        js = (d / "room.js").read_text(encoding="utf-8") if (d / "room.js").exists() else ""
        m = re.search(r"\n  label: '([^']+)',\n  labelFor: '([^']+)',", js.replace("\r\n", "\n"))
        if m:
            page = "play.html" if (d / "play.html").exists() else ""
            out[d.name] = (m.group(1), m.group(2), page)
    return out


async def run(rooms, cards):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    proc, base = ti._serve(ROOT)
    faults = []
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            sem = asyncio.Semaphore(3)

            async def page_at(w, h):
                ctx = await browser.new_context(viewport={"width": w, "height": h})
                await ctx.route(lambda u: not u.startswith(base), lambda r: r.abort())
                return ctx, await ctx.new_page()

            async def room(slug):
                want = cards.get(slug)
                async with sem:
                    ctx, page = await page_at(1280, 900)
                    try:
                        await page.goto(base + "/escape-rooms/%s/" % slug, wait_until="load", timeout=20000)
                        start = await page.evaluate(RATING, "#scrBrief")
                        start_top = await page.evaluate(TOPSET, "#app")
                        await page.goto(base + "/escape-rooms/%s/teacher.html" % slug, wait_until="load", timeout=20000)
                        await page.wait_for_timeout(200)
                        teach = await page.evaluate(RATING, "body")
                        teach_top = await page.evaluate(TOPSET, "body")
                    finally:
                        await ctx.close()
                if not want:
                    faults.append("%s: no rating on its hub card" % slug)
                    return
                for where, got in (("start screen", start), ("teacher page", teach)):
                    if len(got) != 1:
                        faults.append("%s: the %s shows %d ratings, want 1" % (slug, where, len(got)))
                    elif got[0] != want:
                        faults.append("%s: the %s shows %s, the hub card %s" % (slug, where, got[0], want))
                if start_top:
                    faults.append("%s: the start screen says \"Suits a top set\" (teacher pages only)" % slug)
                if teach_top != (want["stars"] == "3"):
                    faults.append("%s: the teacher page %s \"Suits a top set\" at %s star(s)"
                                  % (slug, "says" if teach_top else "does not say", want["stars"]))

            async def labelled(slug, label, label_for, page_name):
                async with sem:
                    ctx, page = await page_at(1280, 900)
                    try:
                        await page.goto(base + "/escape-rooms/%s/%s" % (slug, page_name), wait_until="load", timeout=20000)
                        start = await page.evaluate(RATING, "#scrBrief")
                        start_text = await page.evaluate("() => document.querySelector('#scrBrief').textContent")
                        await page.goto(base + "/escape-rooms/%s/teacher.html" % slug, wait_until="load", timeout=20000)
                        await page.wait_for_timeout(200)
                        teach = await page.evaluate(RATING, "body")
                        sub = await page.evaluate("() => { const c = document.querySelector('h1 .sub').cloneNode(true); "
                                               "c.querySelectorAll('.sr-only').forEach(n => n.remove()); return c.textContent; }")
                    finally:
                        await ctx.close()
                want = {"stars": None, "label": label, "sr": "Level: " + label}
                if len(start) != 1 or start[0] != want:
                    faults.append("%s: the start screen's rating is %s, want the label chip %s" % (slug, start, want))
                if "★" in start_text:
                    faults.append("%s: the start screen shows a star" % slug)
                if not any(t.get("stars") == "1" and t["label"] == "★ Warm-up · grades 1–3" for t in teach) \
                        or not any(t.get("stars") is None and t["label"] == label for t in teach):
                    faults.append("%s: the teacher page does not show both the label and the stars chip: %s" % (slug, teach))
                expect = "Teacher page · %s, for %s · ★ Warm-up · grades 1–3" % (label, label_for)
                if expect not in sub.replace("\xa0", " "):
                    faults.append("%s: the teacher page's sub line is %r, want it to contain %r" % (slug, sub, expect))

            async def narrow(path):
                async with sem:
                    ctx, page = await page_at(320, 568)
                    try:
                        await page.goto(base + path, wait_until="load", timeout=20000)
                        await page.wait_for_timeout(200)
                        if path.endswith("teacher.html"):
                            # The answer tables are the teacher pages' known 320 px overflow, allowlisted in
                            # check-site (scripts/checker-allowlist.json, todo §1.37). Hide them, so this
                            # measures everything else on the page, the rating included.
                            await page.add_style_tag(content="table.tt{display:none!important}")
                            await page.wait_for_timeout(100)
                        over = await page.evaluate(WIDE)
                    finally:
                        await ctx.close()
                if over > 0:
                    faults.append("%s: scrolls sideways by %d px at 320x568" % (path, over))

            paths = ["/", "/escape-rooms/"] + ["/escape-rooms/%s/%s" % (r, t) for r in rooms for t in ("", "teacher.html")]
            # A labelled room has no stars on its hub card; labelled() above checks it. It still gets the 320 px pass.
            await asyncio.gather(*([room(r) for r in rooms if r not in labelled_rooms()] + [narrow(x) for x in paths]
                                   + [labelled(s, *v) for s, v in labelled_rooms().items()]))
            await browser.close()
    finally:
        proc.terminate()
    return faults


NOINDEX = re.compile(r"""<meta\b[^>]*\bname=["']robots["'][^>]*\bcontent=["'][^"']*\bnoindex\b""", re.I)


def unlisted_split(rooms, cards, canon_text, page_html):
    """(rooms still held to a hub card, skipped slugs, faults). A room is skipped only when canon §11.1 says Unlisted,
    its page is noindex and it has no hub card; Unlisted with a hub card is a fault."""
    ci = importlib.util.spec_from_file_location("canon_rooms", os.path.join(HERE, "check-canon-rooms.py"))
    cr = importlib.util.module_from_spec(ci)
    ci.loader.exec_module(cr)
    unlisted = {s for s, st in (cr.canon_rows(canon_text) or []) if st == "unlisted"}
    keep, skipped, faults = [], [], []
    for r in rooms:
        if r not in unlisted:
            keep.append(r)
        elif r in cards:
            faults.append("%s: Unlisted in canon but has a hub card" % r)
            keep.append(r)
        elif not NOINDEX.search(page_html(r) or ""):
            faults.append("%s: Unlisted in canon but its page is not noindex" % r)
            keep.append(r)
        else:
            skipped.append(r)
    return keep, skipped, faults


def real_page(slug):
    f = ROOT / "escape-rooms" / slug / "index.html"
    return f.read_text(encoding="utf-8") if f.exists() else None


def selftest():
    canon = (ROOT / "docs" / "canon.md").read_text(encoding="utf-8")
    row = "| Planted | `planted-room` | GCSE | — | **Unlisted** (merged 01/01/2026) |\n"
    i = canon.index("## 11.1 ")
    i = canon.index("\n|", i) + 1
    canon = canon[:i] + row + canon[i:]
    noidx = '<meta name="robots" content="noindex, nofollow">'
    card = {"stars": "1", "label": "x", "sr": "y"}
    bad = []
    k, s, f = unlisted_split(["planted-room", "other"], {"other": card}, canon, lambda slug: noidx)
    if s != ["planted-room"] or k != ["other"] or f:
        bad.append("an Unlisted noindex room with no card was not skipped: %s %s %s" % (k, s, f))
    k, s, f = unlisted_split(["planted-room"], {"planted-room": card}, canon, lambda slug: noidx)
    if s or not any("has a hub card" in x for x in f):
        bad.append("an Unlisted room with a hub card was not a fault: %s %s %s" % (k, s, f))
    k, s, f = unlisted_split(["planted-room"], {}, canon, lambda slug: "<html></html>")
    if s or not any("not noindex" in x for x in f):
        bad.append("an Unlisted room without noindex was not a fault: %s %s %s" % (k, s, f))
    k, s, f = unlisted_split(["other"], {}, canon, lambda slug: noidx)
    if s or f or k != ["other"]:
        bad.append("a live room with no card was skipped or passed: %s %s %s" % (k, s, f))
    for b in bad:
        print("FAIL  selftest: " + b)
    print("selftest: %s (4 plants)" % ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--selftest" in sys.argv:
        return selftest()
    rooms = ti.live_rooms(ROOT)
    cards = hub_cards()
    rooms, skipped, unlisted_faults = unlisted_split(
        rooms, cards, (ROOT / "docs" / "canon.md").read_text(encoding="utf-8"), real_page)
    faults = unlisted_faults + asyncio.run(run(rooms, cards))
    print("Escape-room difficulty (ESCAPE-DIFFICULTY): %d live room(s): %s" % (
        len(rooms), ", ".join("%s %s" % (r, "★" * int(cards[r]["stars"])) for r in rooms if r in cards)))
    print("unlisted, skipped: " + (", ".join(skipped) or "none"))
    print("labelled rooms (STARTER-LABEL): " + (", ".join(labelled_rooms()) or "none"))
    for f in faults:
        print("  FAIL  " + f)
    print("PASS" if not faults else "FAIL")
    return 0 if not faults else 1


if __name__ == "__main__":
    sys.exit(main())
