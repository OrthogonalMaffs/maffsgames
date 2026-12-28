#!/usr/bin/env python3
"""Measure each MIGRATED page's height need and write data/large-screen.json (contract LARGE-SCREEN-LAYER, 26 Nov
2026). The file is this script's output and is never edited by hand; scripts/apply-large-screen.py copies each need
into the page's tag and scripts/check-large-screen.py holds the three in step.

    python -X utf8 scripts/measure-large-screen.py                     # every MIGRATED page
    python -X utf8 scripts/measure-large-screen.py --only base-60      # pages whose path holds this text (the rest kept)
    python -X utf8 scripts/measure-large-screen.py --workers 4

THE NEED is the height, in CSS px, a window must have for the page's answer controls on every question, and Next
after every answer, to end above the fold: the lowest bottom edge found, plus the pinned site footer where there is
one. Rule d of the layer (schools/assets/large-screen.js) keeps window height / zoom at or above it.

TWO NEEDS (contract LARGE-SCREEN-AA-REFRESH, 2 Dec 2026). Aa makes a page's text and spacing larger, so every page is
measured twice over the same grid, seeds, levels, starts and variants: in the normal reading mode ("need"), and in Aa
("need_aa"), entered the way a student enters it: once the page has loaded, its own Aa toggle (#a11yToggle; ROUTES'
"aa" in check-large-screen.py for a page whose toggle has another id) is pressed once and <body> is confirmed to
carry class "accessible" before anything is played, and again at every reading (a reading in the wrong mode fails
the run) (a page that keeps its toggle off the start screen, as
like-terms-collector and negative-number-line do, has it pressed as soon as the game has started, before the first
question is read: the first moment a student can). The layer uses need_aa while <body> has that class. A page whose
toggle cannot be pressed, or does not set the class, is not measured (the run fails and nothing is written).

HOW IT IS MEASURED. With the layer's script not served (so nothing is zoomed), in Chromium with the real fonts, each
page is played to its results screen by scripts/check-large-screen.py's walk (the game's own lock-hint, wrong answers
every time), once for each of SEEDS (each seed plays different questions), each level the roster lists (?level=)
and each stage or mode the route names ("starts"), at each window in a small grid:

  width   1280, the effective width the layer never goes below (rule b, the laptop floor), the narrowest layout
          a zoomed page is ever drawn at; the first px of each of the page's own width regimes above 1280; and each
          effective width (window width / zoom) at which scripts/check-large-screen.py judges the page, read from the
          check (judged_widths: its ZOOM_SIZES and FLAT_SIZES, at the zoom its own rule gives from the page's current
          need and need_aa). The narrowest layout is not always the tallest: a page whose script sizes its layout
          from the window, as calculator.js sizes a docked card from the room beside the column, can be taller wider.
          core-maths-paper1 on the 1100px column has a docked card 716px wide at 1280 and 797px at 1400, its diagram
          (div#qStem) scales with it, and it needs 1154px at 1400 against 1122px at 1280: a measure that played only
          1280 and the CSS regime floors missed it (check-large-screen failed at 2560x1310, 24 Dec 2026).
  height  the first px of each of the page's own height regimes from FLOOR to TOP: 720 itself (rule b's floor: a
          zoomed page is never drawn shorter), then T for every
          min-height:T (or height < T) and T + 1 for every max-height:T (or height > T) in between. Rule c keeps a
          zoomed page in the height regime of its real window, so each regime is measured where it is tightest: at
          its lowest height. (Content centred in a taller window ends lower on the page without needing more room;
          measuring at the regime's floor keeps that out of the number.)

The need is the largest reading over the grid, which also plays each of the page's ROUTES "variants" (another mode
with its own route, as Higher Power's Pairs, or another look opened by its URL fragment, as #kids), each with its
stages, wherever the variant is offered. What it cannot see: a question no seed served, a stage, mode or look that
neither the page's lock-hint nor ROUTES names, and a width the check does not judge the page at. The check plays one more session per page, on a seed this never uses.
"""
import argparse
import asyncio
import importlib.util
import json
import math
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts"))
import local_browser  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_large_screen", BASE / "scripts" / "check-large-screen.py")
cl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cl)

SEEDS = [1, 2, 3]


def judged_widths(rel, facts):
    """The effective widths (window width / zoom) at which check-large-screen.py judges this page: each of its windows
    (ZOOM_SIZES and FLAT_SIZES), at the zoom its own reading of the rule gives from the page's current need and need_aa.
    Everything is read from the check by import, never a copied list."""
    entry = cl.load_data(BASE).get(rel) or {}
    opted = bool(cl.OFF.search(cl.read(BASE / rel)))
    pointer = cl.pointer_status(rel, facts)
    out = set()
    for W, H in list(cl.ZOOM_SIZES) + list(cl.FLAT_SIZES):
        for need in (entry.get("need"), entry.get("need_aa")):
            z, _ = cl.expected_zoom(W, H, facts, need, pointer, opted)
            out.add(int(W / z))
    return {w for w in out if w >= WIDTH}
LEVELS = cl.mpf().bc.roster_levels()[0]         # {slug: [level key, ...]}: every level the roster lists is played (?level=)
WIDTH, FLOOR, TOP, WIDE = cl.EFF_W, cl.EFF_H, 1400, 2560
ABOUT = ("Written by scripts/measure-large-screen.py; never edit by hand. need: the height in CSS px each page's answer "
         "controls and Next need (schools/assets/large-screen.js, rule d); need_aa: the same, measured with Aa on.")


def regime_floors(facts, dim, lo, hi):
    """The first px of each of the page's own regimes of this dimension in (lo, hi], with lo itself."""
    out = {lo}
    for d, kind, t in facts["thresholds"]:
        if d != dim:
            continue
        b = math.ceil(t) if kind in ("ge", "lt") else math.floor(t) + 1
        if lo < b <= hi:
            out.add(b)
    return sorted(out)


async def measure(browser, base, rel, sem):
    facts = cl.page_facts(BASE, rel)
    widths, heights = sorted(set(regime_floors(facts, "width", WIDTH, WIDE)) | judged_widths(rel, facts)), regime_floors(facts, "height", FLOOR, TOP)
    bests = {False: {"need": 0}, True: {"need": 0}}                      # by mode: normal, Aa
    tallies = {aa: {"question": 0, "answered": 0, "wrong": 0, "sessions": 0} for aa in (False, True)}
    notes = []
    route = cl.route_for(BASE, rel)
    how = "ROUTES in check-large-screen.py" if cl.ROUTES.get(rel, {}).get("answer") else ("the page's lock-hint" if route.get("answer") else "the generic driver")
    levels = LEVELS.get(rel.split("/")[-2]) or [None]
    variants = [None] + list(cl.variants_of(rel))
    plays = [(v, start) for v in variants for start in (cl.route_for(BASE, rel, v).get("starts") or [None])]
    starts = [start for v, start in plays if v is None]
    grid = [(w, h, seed, level, v, start, aa) for aa in (False, True) for w in widths for h in heights for seed in SEEDS
            for level in levels for v, start in plays if cl.variant_fits(rel, v, (w, h))]

    async def one(w, h, seed, level, variant, start, aa):
                best, counts = bests[aa], tallies[aa]
                async with sem:
                    try:
                        ctx, page = await cl.open_page(browser, base, rel, (w, h), seed, layer=False, level=level, variant=variant, aa=aa)
                    except RuntimeError as e:                    # Aa could not be entered by the page's own toggle
                        notes.append("%dx%d seed %d level %s variant %s start %s: %s" % (w, h, seed, level, variant, start, e))
                        return
                    try:
                        async def on(kind, r, info):
                            if kind not in ("question", "answered") or r["bottom"] is None:
                                return
                            if bool(r.get("aa")) != aa:          # every reading is taken in the mode it is counted under
                                wrong_mode.append("%s %s" % (kind, info.get("q")))
                                return
                            counts[kind] += 1
                            if kind == "answered" and info.get("correct") is False:
                                counts["wrong"] += 1
                            need = r["bottom"] + r["inset"]
                            if need > best["need"]:
                                best.update(need=need, what="the answer controls" if kind == "question" else "Next after an answer",
                                            question=info.get("q"), seed=seed, window=[w, h], level=level, start=start, variant=variant)
                        wrong_mode = []
                        note = await cl.walk(page, BASE, rel, on, start=start, variant=variant)
                        if wrong_mode and not note:
                            note = "%d screens were not in %s (<body>'s class \"accessible\"): %s" % (
                                len(wrong_mode), "Aa" if aa else "normal mode", ", ".join(wrong_mode[:4]))
                    finally:
                        await ctx.close()
                counts["sessions"] += 1
                if note:
                    notes.append("%dx%d seed %d level %s variant %s start %s%s: %s" % (w, h, seed, level, variant, start, " (Aa)" if aa else "", note))
    await asyncio.gather(*(one(*g) for g in grid))

    def block(aa):
        best, counts = bests[aa], tallies[aa]
        return {"sessions": counts["sessions"],
                "questions": counts["question"], "answers": counts["answered"], "wrong_answers": counts["wrong"],
                "tallest": {k: best[k] for k in ("what", "question", "seed", "window", "level", "variant", "start") if k in best}}
    measured = {"how": how, "widths": widths, "heights": heights, "seeds": SEEDS, "levels": levels, "starts": starts, "variants": variants[1:]}
    measured.update(block(False))
    measured["aa"] = dict(block(True), how="the page's own Aa toggle (%s) pressed once, after load or as soon as the page shows it" % cl.aa_toggle(rel))
    entry = {
        "need": int(math.ceil(bests[False]["need"] - 1e-6)),
        "need_aa": int(math.ceil(bests[True]["need"] - 1e-6)),
        "thresholds": facts["thresholds"],
        "measured": measured,
    }
    return rel, entry, notes


async def run(pages, workers):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    bc = cl.mpf().bc
    proc, base = bc.start_stub_server()
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            sem = asyncio.Semaphore(workers)
            got = await asyncio.gather(*(measure(browser, base, rel, sem) for rel in pages))
            await browser.close()
    finally:
        proc.terminate()
    return got


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="pages whose path holds this text; the other entries are kept as they are")
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()
    print(local_browser.line(), flush=True)
    pages = [p for p in cl.MIGRATED if not args.only or args.only in p]
    if not pages:
        print("no MIGRATED page matches %r" % args.only)
        return 1
    old = cl.load_data(BASE)
    got = asyncio.run(run(pages, args.workers))
    bad = False
    for rel, entry, notes in got:
        m = entry["measured"]
        print("%s: need %d px (%s, question %s, seed %s, at %s, level %s, variant %s, start %s); %d sessions, %d questions, %d answers (%d wrong); heights %s"
              % (rel, entry["need"], m["tallest"].get("what"), m["tallest"].get("question"), m["tallest"].get("seed"),
                 "x".join(map(str, m["tallest"].get("window", []))), m["tallest"].get("level"), m["tallest"].get("variant"), m["tallest"].get("start"), m["sessions"], m["questions"], m["answers"], m["wrong_answers"], m["heights"]))
        for n in notes:
            print("  NOT MEASURED TO THE END: " + n)
            bad = True
        a = m["aa"]
        print("  in Aa: need_aa %d px (%s, question %s, seed %s, at %s, level %s, variant %s, start %s); %d sessions, %d questions, %d answers (%d wrong)"
              % (entry["need_aa"], a["tallest"].get("what"), a["tallest"].get("question"), a["tallest"].get("seed"),
                 "x".join(map(str, a["tallest"].get("window", []))), a["tallest"].get("level"), a["tallest"].get("variant"), a["tallest"].get("start"),
                 a["sessions"], a["questions"], a["answers"], a["wrong_answers"]))
        if entry["need"] <= 0 or entry["need_aa"] <= 0:
            print("  NOTHING MEASURED")
            bad = True
    if bad:
        print("measure-large-screen: FAILED, %s not written" % cl.DATA)
        return 1
    pages_out = {rel: old[rel] for rel in cl.MIGRATED if rel in old}
    pages_out.update({rel: entry for rel, entry, _ in got})
    out = {"about": ABOUT, "pages": {rel: pages_out[rel] for rel in cl.MIGRATED if rel in pages_out}}
    with open(BASE / cl.DATA, "w", encoding="utf-8", newline="") as f:
        f.write(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print("measure-large-screen: wrote %s (%d pages)" % (cl.DATA, len(out["pages"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
