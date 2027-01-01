#!/usr/bin/env python3
"""Does every calculator game dock its calculator beside the question on a laptop? (canon 4.4, contract CALC-DOCK-COLUMN)

    python scripts/check-calc-dock.py                     # CI: every calculator game at 1366x768 and 1440x900, and every
                                                          # one on the large-screen layer at 1920x955 and 2560x1310 too
    python scripts/check-calc-dock.py --only its-a-sine   # one game, or several separated by commas
    python scripts/check-calc-dock.py --selftest          # three planted faults on a copy of the repo must each fail

WHY. On a laptop the shared calculator (schools/assets/calculator.js, MaffsCalc) opens beside the question card, docked
in the room to its right, so the question and the keys are on screen together. Until 24 Nov 2026 it docked only when a
game happened to leave room: three games that widen their column (the ice cream game, It's a SINE!!, CAST Away) never
docked below about 1720px, and six games passed no dock element at all, so their calculator always opened underneath
(Jon, 24 Nov 2026: "why is the calculator below when we have so much real estate on the screen"). MaffsCalc now
narrows the game column just enough to dock (canon 4.4, "The column makes room"), and this check holds every
calculator game to it.

WHICH GAMES. Every roster game whose Calculator field is required, optional, scientific or by stage, read from
.claude/rules/game-roster.md by check-calculator.py's own reader (imported, never a typed list). A by stage game is
started on the first stage its page's stage map (check-calculator.py's STAGE_MAP) does not mark "not allowed".

THE TEST. In Chromium at 1366x768 and at 1440x900: load the page (check-site.py's open_guarded_page), begin play
(check-start-mount.py's START_STEPS for the games that need their own controls, otherwise a level control or Start,
then check-site.py's drive_to_start; all imported, not copied), wait for the visible Calculator toggle, read the
card's box, click the toggle, and require: the calculator is docked (`.maffs-calc.docked`); its panel is inside the
window, right of the card; and the card's box, so the game column, is the same as before opening.

ZOOMED PAGES (contract CALC-DOCK-ZOOM, Jon, 2 Dec 2026: "the calculator on stage 5 is WAY over on the right and needs a
scroll"). A page on the large-screen layer (canon 7.5.9) is zoomed on a big window, where a box and the window answer
in screen px and MaffsCalc writes lengths in the page's own px; until this contract it wrote the one as the other, and
the docked panel landed about zoom times too far right, off the window. Both laptop sizes are under the layer's 1500 px
threshold, so no zoomed page was ever tested. Every calculator game whose page is on scripts/check-large-screen.py's
MIGRATED (read from that script, never a typed list; a page on its OPT_OUT is never zoomed) is therefore also tested at
1920x955 and 2560x1310, the layer served: MaffsLargeScreen.zoom() must be over 1 there (or the test would prove
nothing), then the same requirements, and the page must not scroll sideways once the calculator is open. A window shorter
than the page's need (data/large-screen.json) is skipped for that page: the layer rightly serves it at zoom 1 there.

CI. A site-wide line of .github/workflows/check-site.yml, so it runs on every pull request whatever changed: a page
that joins MIGRATED is tested zoomed in the PR that adds it, with no dependency to declare.
"""
import argparse
import re
import asyncio
import importlib.util
import json
import os
import pathlib
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = pathlib.Path(HERE).parent
SIZES = [(1366, 768), (1440, 900)]
ZOOMED_SIZES = [(1920, 955), (2560, 1310)]     # the large-screen check's own windows: a MIGRATED page is zoomed at both
CALC_GAME_VALUES = {"required", "optional", "scientific", "by stage"}


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CC = _load("check_calculator", "check-calculator.py")
SM = _load("check_start_mount", "check-start-mount.py")
LS = _load("check_large_screen", "check-large-screen.py")


def on_layer(slug):
    """Is this game's page on the large-screen layer (the large-screen check's MIGRATED, less its OPT_OUT)?"""
    rel = "games/%s/index.html" % slug
    return rel in LS.MIGRATED and rel not in LS.OPT_OUT


def layer_zooms_at(slug, size, root=None):
    """Does the large-screen layer zoom this page in a window of `size` (W, H) px? One model of the layer's rule, not a
    second: check-large-screen.py's own expected_zoom (rules a-f), fed the page's own facts and its measured need
    (data/large-screen.json). A page whose need leaves under MIN_Z of room (core-maths-paper2b: need 895, 955/895 = 1.07)
    is rightly served at zoom 1, so the zoomed dock cannot be tested there (BIG-SCREENS ruling, 31 Dec 2026)."""
    root = root or BASE
    rel = "games/%s/index.html" % slug
    entry = LS.load_data(root).get(rel) or {}
    facts = LS.page_facts(root, rel)
    z, _ = LS.expected_zoom(size[0], size[1], facts, entry.get("need"), LS.pointer_status(rel, facts), rel in LS.OPT_OUT)
    return z > 1


def zooms_nowhere(root=None):
    """Calculator games on the layer that it zooms at neither zoomed window: named in the output, never silently skipped."""
    return sorted(g for g in calc_games(root or BASE) if on_layer(g)
                  and not any(layer_zooms_at(g, s, root) for s in ZOOMED_SIZES))


def calc_games(root, only=None):
    """{slug: stage key or None} for every roster game with a calculator (in `only`, if given), from the roster."""
    out = {}
    for slug, val in CC.roster(root).items():
        if val not in CALC_GAME_VALUES or (only and slug not in only):
            continue
        stage = None
        if val == "by stage":
            src = (root / "games" / slug / "index.html").read_text(encoding="utf-8")
            m = CC.STAGE_MAP.search(src)
            stages = json.loads(m.group(1)) if m else {}
            stage = next((k for k, v in stages.items() if v != "not allowed"), None)
        out[slug] = stage
    return out


# Staged games open on a worked example, stepped one tap at a time: its buttons are pressed until the question (and its
# calculator) shows. The words are the games' own (take-a-walk, squared-squirrel, its-on-sale, who-ate-all-the-pies).
# A stage button that only selects its stage (take-a-walk, squared-squirrel) is followed by the page's Start.
ADVANCE = ("Show the first step", "Show the next step", "Start the questions")
# A game whose question asks something else before its answer box and calculator show: the step that answers it.
REACH = {
    # Round 1 opens with "Tap the hypotenuse." (no score); the page's own maffs-lock-hint plays it the same way.
    "just-pythag-it-bruv": "window.JPIB && JPIB.ui && JPIB.ui.state() === 'tap' && JPIB.ui.tap('r')",
    # Stage 4 asks what was missed first; the calculator comes with the typed step (the page's own hook).
    "rtfq": "window.RTFQ && RTFQ.ui && RTFQ.ui.step() !== 'type' && RTFQ.ui.toTyping()",
}

# The page side. The card is the calculator's dock element (.maffs-calc-host); the toggle is the first one shown.
PROBE = """(() => {
  const vis = e => !!e && e.checkVisibility && e.checkVisibility();
  const t = [...document.querySelectorAll('.maffs-calc-toggle')].find(vis);
  const calc = t && t.closest('.maffs-calc');
  const host = document.querySelector('.maffs-calc-host');
  const R = e => { if (!e) return null; const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
  return { toggle: !!t, hosts: document.querySelectorAll('.maffs-calc-host').length, card: R(host),
    docked: !!(calc && calc.classList.contains('docked')), open: !!(t && t.getAttribute('aria-expanded') === 'true'),
    panel: R(calc && calc.querySelector('.maffs-calc-panel')), rail: R(calc && calc.querySelector('.maffs-calc-rail')), cw: document.documentElement.clientWidth, vh: innerHeight,
    sw: document.documentElement.scrollWidth, zoom: window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : null };
})()"""


async def _begin(cs, page, ev, rec, slug, stage, timeout_ms):
    """Press whatever begins play; True if it began (or the game's own controls were pressed)."""
    err0 = len(rec["errs"])
    steps = []
    if stage is not None:
        n = stage.rsplit("-", 1)[-1]
        btn = page.locator('button[data-mode="%s"]' % stage)
        if not await btn.count() and n.isdigit():
            btn = page.locator('button[data-stage="%s"]' % n)
        if await btn.count():
            await btn.first.click(timeout=timeout_ms)
            await page.wait_for_timeout(300)
            if await ev("window.__mfgHasStart()"):
                await ev("window.__mfgClickStart()")
            return True
    if slug in SM.START_STEPS:
        for step in SM.START_STEPS[slug]:
            if isinstance(step, tuple):
                await page.locator(step[0]).first.fill(step[1], timeout=timeout_ms)
            else:
                await page.locator(step).first.click(timeout=timeout_ms)
        return True
    if await ev("window.__mfgLevelControls().length"):
        steps = await ev("window.__mfgLevelPress(0)")
    else:
        steps = ["start"] if await ev("window.__mfgClickStart()") else []
    return (await ev("window.__mfgStats()"))["started"] or await cs.drive_to_start(page, ev, rec, steps, err0)


async def _game(cs, browser, base, slug, stage, w, h, timeout_ms, zoomed=False):
    at = "%s %dx%d" % (slug, w, h)
    ctx = await browser.new_context(viewport={"width": w, "height": h})
    await ctx.add_init_script(cs.TIER3_INIT)
    await ctx.add_init_script(cs.LEVEL_INIT)
    try:
        page, rec = await cs.open_guarded_page(ctx, base, "games/%s/index.html" % slug, timeout_ms, fonts="real")

        async def ev(expr):
            return await asyncio.wait_for(page.evaluate(expr), timeout=timeout_ms / 1000.0)
        if not await _begin(cs, page, ev, rec, slug, stage, timeout_ms):
            return ["%s: could not begin play with check-site.py's drive_to_start" % at]
        m = None
        for _ in range(60):                          # up to 12 s for the question and its Calculator toggle
            await page.wait_for_timeout(200)
            m = await ev(PROBE)
            if m["toggle"] and m["card"] and m["card"][2] > m["card"][0]:
                break
            if slug in REACH:
                await ev(REACH[slug])
            for word in ADVANCE:
                b = page.get_by_role("button", name=word, exact=True)
                if await b.count() and await b.first.is_visible():
                    await page.wait_for_timeout(350)    # past MaffsLock's fresh window (300 ms)
                    await b.first.click(timeout=timeout_ms)
                    break
        if not m["toggle"]:
            return ["%s: no Calculator toggle shown once play began" % at]
        if not m["hosts"]:
            return ["%s: the calculator has no dock element (MaffsCalc.mount without {dock})" % at]
        await page.wait_for_timeout(700)             # past MaffsLock's fresh window and the column's first layout
        before = await ev(PROBE)
        if zoomed and not (before["zoom"] or 0) > 1:
            return ["%s: the large-screen layer has not zoomed the page (zoom %r), so the zoomed dock is untested" % (at, before["zoom"])]
        await page.locator(".maffs-calc-toggle >> visible=true").first.click(timeout=timeout_ms)
        await page.wait_for_timeout(300)
        # A card taller than the window is scrolled to its toggle by the click (smoothly on some pages): measure the sticky
        # panel only once the page has stopped moving, or it is read mid-scroll above the window's top edge.
        still, last = 0, None
        for _ in range(30):
            y = await ev("window.scrollY")
            still = still + 1 if y == last else 0
            last = y
            if still >= 3:
                break
            await page.wait_for_timeout(100)
        after = await ev(PROBE)
        out = []
        if not after["open"]:
            out.append("%s: the Calculator toggle did not open the panel" % at)
        elif not after["docked"]:
            out.append("%s: the calculator opened in the flow, not docked beside the card (card right %.0f, window %d)"
                       % (at, after["card"][2], after["cw"]))
        else:
            P, C = after["panel"], after["card"]
            if P[0] < C[2] or P[2] > after["cw"] or P[1] < 0 or P[1] >= after["vh"]:
                out.append("%s: the docked panel %r is not inside the window right of the card %r" % (at, P, C))
            # The rail the panel sticks in spans the card's own box, wherever the mount sits (a mount under the card has
            # the page for its containing block, and a rail the window's height long lets the panel run off on scroll).
            Rl = after["rail"]
            if Rl and (abs(Rl[1] - C[1]) > 1.5 or abs(Rl[3] - C[3]) > 1.5):
                out.append("%s: the docked rail %r does not span the card %r, so the panel leaves the window when the page scrolls"
                           % (at, Rl, C))
        if zoomed and after["sw"] > after["cw"] + 1:
            out.append("%s: the page scrolls sideways with the calculator open (%d px wide in a %d px window, zoom %s)"
                       % (at, after["sw"], after["cw"], after["zoom"]))
        if any(abs(a - b) > 0.5 for a, b in zip(before["card"][::2], after["card"][::2])):
            out.append("%s: opening the calculator moved or resized the card: %r -> %r" % (at, before["card"], after["card"]))
        return out
    except Exception as exc:
        return ["%s: %s" % (at, str(exc).splitlines()[0][:160])]
    finally:
        await ctx.close()


def check(root, only=None, workers=4, timeout_ms=20000):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    cs = SM._check_site()
    games = calc_games(root, only)
    if not games:
        return ["no calculator games found in the roster: the table changed shape, so this check is blind"], 0
    proc, base = SM._serve(root)

    async def run():
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            sem = asyncio.Semaphore(workers)

            async def one(slug, stage, w, h, zoomed=False):
                async with sem:
                    return await _game(cs, browser, base, slug, stage, w, h, timeout_ms, zoomed)
            jobs = [one(g, s, w, h) for g, s in sorted(games.items()) for w, h in SIZES]
            jobs += [one(g, s, w, h, True) for g, s in sorted(games.items()) if on_layer(g) for w, h in ZOOMED_SIZES
                     if layer_zooms_at(g, (w, h))]
            out = await asyncio.gather(*jobs)
            await browser.close()
            return [f for fs in out for f in fs], len(games)
    try:
        return asyncio.run(run())
    finally:
        proc.terminate()


# ------------------------------------------------------------------------------------------------ self-test
# Two games: one that docks only because its column makes room (its 1000px column), and one 720px game.
WIDE, NARROW = "i-dropped-my-ice-cream", "scale-factor-scaling"
OUTSIDE = "core-maths-paper2c"      # its calculator is a scratch pad under the card, outside it (the rail has the page for its containing block)
TO_PAGE = "function toPage(px) { return window.MaffsLargeScreen ? window.MaffsLargeScreen.toPage(px) : px; }"


def layer_game():
    """A calculator game on the large-screen layer, for the zoomed plant: the first by name that the layer zooms in
    both zoomed windows, from the lists themselves."""
    return next((g for g in sorted(calc_games(BASE)) if on_layer(g)
                 and all(layer_zooms_at(g, s) for s in ZOOMED_SIZES)), None)


def selftest():
    def scratch():
        d = pathlib.Path(tempfile.mkdtemp(prefix="calc-dock-"))
        shutil.copytree(BASE / "schools", d / "schools")
        (d / "scripts").mkdir()
        shutil.copy(BASE / "scripts" / "serve-stubbed.py", d / "scripts" / "serve-stubbed.py")
        (d / ".claude" / "rules").mkdir(parents=True)
        shutil.copy(BASE / CC.ROSTER, d / CC.ROSTER)
        for slug in (WIDE, NARROW):
            (d / "games" / slug).mkdir(parents=True)
            shutil.copy(BASE / "games" / slug / "index.html", d / "games" / slug / "index.html")
        if ZOOMED:
            shutil.copytree(BASE / "games" / ZOOMED, d / "games" / ZOOMED)
        if not (d / "games" / OUTSIDE).exists():
            shutil.copytree(BASE / "games" / OUTSIDE, d / "games" / OUTSIDE)
        return d

    def edit(path, old, new):
        s = path.read_bytes().decode("utf-8")
        assert s.count(old) == 1, "planted fault: %r is not in %s exactly once" % (old, path.name)
        path.write_bytes(s.replace(old, new).encode("utf-8"))

    def border_all(d):
        # Give each game's docked card a thick border, by the selector its own MaffsCalc.mount names as the dock (CALC-RAIL-BORDER).
        for slug in (ZOOMED, WIDE, NARROW):
            pg = d / "games" / slug / "index.html"
            html = pg.read_bytes().decode("utf-8")
            m = re.search(r"dock:\s*(?:document\.getElementById|\$)\('([^']+)'\)", html)
            m2 = re.search(r"dock:\s*document\.querySelector\('([^']+)'\)", html)
            sel = ("#" + m.group(1)) if m else (m2.group(1) if m2 else None)
            assert sel, "no dock selector in %s" % slug
            edit(pg, "</head>", "<style>%s{border:6px solid #000!important}</style></head>" % sel)

    ZOOMED = layer_game()
    if not ZOOMED:
        print("selftest: FAILED: no calculator game is on the large-screen layer, so the zoomed dock has no plant")
        return 1
    cases = [
        ("clean copy passes", None, None),
        # contract CALC-DOCK-ZOOM: screen px written as page px again, so the zoomed panel lands off the window
        ("MaffsCalc's screen-px conversion removed (%s)" % ZOOMED,
         lambda d: edit(d / "schools" / "assets" / "calculator.js", TO_PAGE, "function toPage(px) { return px; }"),
         # The plant breaks every scratch game that is on the layer (it is the zoomed panel that goes wrong), so as the
         # layer reaches the other three (BIG-SCREENS, 30 Dec 2026: i-dropped-my-ice-cream first) they fail too: the
         # plant is caught when all its failures are layer games, whichever those are today.
         tuple(g + " " for g in (ZOOMED, WIDE, NARROW, OUTSIDE) if g == ZOOMED or on_layer(g))),
        ("a dock element removed (%s)" % NARROW,
         lambda d: edit(d / "games" / NARROW / "index.html", "{dock:document.getElementById('qcard')}", "{}"),
         NARROW + " "),
        ("the rail no longer spans a card its mount sits outside (%s)" % OUTSIDE,
         lambda d: edit(d / "schools" / "assets" / "calculator.js", "if (!host.contains(rail)) {", "if (false) {"),
         (OUTSIDE + " ", ZOOMED + " ", NARROW + " ")),   # their calculators sit outside the card too
        # CALC-RAIL-BORDER (1 Jan 2027): a look may give the card a thick border (its-on-sale's 3 px, squared-squirrel's, take-a-walk's).
        # The rail must span the card's outer edge, border included, so the check stays exact (1.5 px) and nothing is patched per page.
        ("a 6 px card border: the rails still span their cards (%s, %s, %s)" % (ZOOMED, WIDE, NARROW),
         lambda d: border_all(d),
         None),
        ("a 6 px card border, the rail's border allowance removed (%s, %s, %s)" % (ZOOMED, WIDE, NARROW),
         lambda d: (border_all(d), edit(d / "schools" / "assets" / "calculator.js", "if (bt || bb) {", "if (false) {")),
         (ZOOMED + " ", WIDE + " ", NARROW + " ")),
        ("DOCK.colMin raised above %s's column" % WIDE,
         lambda d: edit(d / "schools" / "assets" / "calculator.js", "colMin: 640 }", "colMin: 5000 }"),
         # NARROW sits on the shared 1100 px column since GAME-WIDTH PR 5, which also needs the room made at 1366;
         # so does ZOOMED (its-on-sale) since GAME-WIDTH PR 8, and OUTSIDE (core-maths-paper2c) since GAME-WIDTH PR 13
         (WIDE + " ", ZOOMED + " ", NARROW + " ", OUTSIDE + " ")),
    ]
    bad = []
    for name, plant, want in cases:
        d = scratch()
        try:
            if plant:
                plant(d)
            got, _ = check(d, only={WIDE, NARROW, ZOOMED, OUTSIDE}, workers=2)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        ok = (not got) if want is None else bool(got) and all(f.startswith(want) for f in got)
        print("  %s  %-48s %s" % ("PASS" if ok else "FAIL", name, got[0] if got else "(no failures)"))
        if not ok:
            for f in got[1:]:
                print("        also: " + f[:200])
        if not ok:
            bad.append(name)
    # The model plant: a page whose need sits between height/MIN_Z and height. The old test (need < height) said "zooms";
    # the layer does not (it holds a zoom under MIN_Z), so the check must say "does not", and must still say "zooms"
    # for a page with room. Run on the layer's own rule with a page that has no breakpoints or pointer use.
    facts = {"thresholds": [], "pointer": False, "problems": []}
    H = ZOOMED_SIZES[0][1]
    between = int(H / LS.MIN_Z) + 5          # under H, over H / MIN_Z
    roomy = int(H / 2)
    got = [LS.expected_zoom(ZOOMED_SIZES[0][0], H, facts, n, "none")[0] > 1 for n in (between, roomy)]
    ok = between < H and got == [False, True]
    print("  %s  %-48s need %d at %d px high: zooms %s; need %d: zooms %s" % ("PASS" if ok else "FAIL",
          "a need between height/MIN_Z and height", between, H, got[0], roomy, got[1]))
    if not ok:
        bad.append("the layer's zoom model")
    print("selftest: %s (%d cases)" % ("FAILED: " + ", ".join(bad) if bad else "PASS", len(cases) + 1))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--only", help="game slugs, comma separated")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    only = set(args.only.split(",")) if args.only else None
    fails, n = check(BASE, only=only, workers=args.workers)
    for f in fails:
        print("FAIL  " + f)
    if fails:
        print("\n%d problem(s) in %d calculator games at %s (and, on the large-screen layer, %s)."
              % (len(fails), n, ", ".join("%dx%d" % s for s in SIZES), ", ".join("%dx%d" % s for s in ZOOMED_SIZES)))
        return 1
    games = calc_games(BASE, only)
    layer = sorted(g for g in games if on_layer(g))
    print("OK  %d calculator games dock beside their card at %s; opening never moves the card."
          % (n, ", ".join("%dx%d" % s for s in SIZES)))
    nowhere = zooms_nowhere()
    if nowhere:
        print("NOTE  %s: on the layer, but it zooms them at neither %s (need too near the window's height), so their zoomed dock is not tested."
              % (", ".join(nowhere), " nor ".join("%dx%d" % s for s in ZOOMED_SIZES)))
    print("OK  %d of them on the large-screen layer (%s) also dock zoomed at %s, with no sideways scroll; %d not yet on the layer."
          % (len(layer), ", ".join(layer) or "none", ", ".join("%dx%d" % s for s in ZOOMED_SIZES), len(games) - len(layer)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
