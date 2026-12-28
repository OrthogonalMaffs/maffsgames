#!/usr/bin/env python3
"""Play the answer paths of the games a batch edits (Project Claude, 20 Dec 2026, after #1182 left Growth and Decay stuck).

For each game: every roster level, and every stage or mode button on the start screen, is played for up to STEPS
answers, choosing a different option each time. It FAILS on a page error, or when after an answer there is no advance
control and the game does not move on (a student stuck). It also prints which answer types (choice, typed) were seen
right and wrong: an outcome NOT REACHED was not tested, so play it by hand and say so in the PR.

    python -X utf8 scripts/play-answer-paths.py --game SLUG [--game SLUG ...]
    python -X utf8 scripts/play-answer-paths.py --changed          # the games this branch changes against origin/main
    python -X utf8 scripts/play-answer-paths.py --selftest         # a plant that never shows Next, and one that throws

It drives each page with the answer-lock check's own driver and its maffs-lock-hint.
"""
import argparse
import asyncio
import importlib.util
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location('lock', os.path.join(HERE, 'check-answer-lock.py'))
lock = importlib.util.module_from_spec(_spec)
sys.modules['lock'] = lock
_spec.loader.exec_module(lock)
bc = lock.bc

STEPS = 30
# Stage and mode buttons of a start screen: each is a separate path through the game.
STAGES = '[data-stage], .mode-btn[data-mode], .stage-btn'
PLANT_GAME = 'growth-and-decay'
PLANTS = {
    'no Next after a wrong answer': '<script>window.addEventListener("DOMContentLoaded",function(){MaffsNext.wrong=function(){};});</script>',
    'the answer handler throws': '<script>window.addEventListener("DOMContentLoaded",function(){MaffsNext.wrong=function(){throw new Error("plant");};});</script>',
}


def page_source(slug):
    with open(os.path.join(ROOT, 'games', slug, 'index.html'), encoding='utf-8') as f:
        return f.read()


async def path(browser, base, slug, level, stage, plant, steps):
    """One variant: ([faults], {(type, right)}, answers)."""
    hint = lock.read_hint(page_source(slug))[0] or {}
    url = base + '/games/%s/%s' % (slug, ('?level=%s' % level) if level else '')
    html = page_source(slug).replace('</body>', plant + '</body>') if plant else None
    ctx, page, errs = await lock.open_page(browser, base, slug, url, html, viewport={'width': 1280, 'height': 900})
    broke = []
    page.on('pageerror', lambda e: broke.append(str(e)))
    faults, seen, n = [], set(), 0
    try:
        if stage is not None:
            offered = await page.evaluate('''([s, i]) => { const b = document.querySelectorAll(s)[i];
                if (!b || b.disabled || !b.offsetParent) return false; b.click(); return true; }''', [STAGES, stage])
            if not offered:
                return [], seen, 0          # this level does not offer this stage
        d = lock.Driver(page, slug, hint)
        if not await d.start():
            return ['did not start'], seen, 0
        while n < steps:
            typed = await page.evaluate('() => __mfgHasInput() && __mfgProbe().n < 2')
            f = await page.evaluate('() => __lockFreshCalls')
            s = await d.answer(n % 4)
            if s is None:
                break
            n += 1
            seen.add(('typed' if typed else 'choice', s.get('lastCorrect') is not False))
            # The retry pattern (canon 7.6): a "Try Again" button, not a Next, reopens the same question.
            await d.until("""f => !!document.querySelector('.dismiss-btn') || (__lockContinue() || {}).ready
                || __lockFreshCalls > f""", f, ms=4000)
            retry = page.locator('.dismiss-btn:visible')
            if await retry.count():
                await retry.first.click()
                await page.wait_for_timeout(100)
                continue
            if await d.to_next(f) is None:
                # A way on the lock check does not know by name ("Next scenario", "See results"): press it.
                on = page.locator('button:visible:enabled').filter(has_text=re.compile(r'^\s*(next|continue|see |finish|got it)', re.I))
                if await on.count():
                    await on.first.click()
                    await page.wait_for_timeout(150)
                    continue
                over = await page.evaluate("() => !!document.querySelector('.game-over.visible, #gameOver.visible, #results.active, "
                                           ".results.active, #endScreen.active, .end-screen.visible') || __mfgHasStart()")
                over = over or await page.locator('button:visible, a:visible').filter(has_text=re.compile('play again', re.I)).count()
                if not over:
                    shown = await page.evaluate("""() => [...document.querySelectorAll('button, a.btn, [role=button]')]
                        .filter(e => e.offsetParent && !e.disabled).map(e => e.textContent.trim().slice(0, 24)).filter(Boolean)
                        .slice(0, 6).join(' | ') + ' // ' + [...document.querySelectorAll('.screen, [id$=Screen]')]
                        .filter(e => e.offsetParent).map(e => e.id || e.className).slice(0, 4).join(',')""")
                    faults.append('stuck after answer %d (%s, %s): no advance control, and the game did not move on'
                                  % (n, 'typed' if typed else 'choice', 'right' if s.get('lastCorrect') else 'wrong'))
                    faults.append('on screen: ' + shown)
                break
            if broke:
                break
    except Exception as e:
        faults.append('driver: %s: %s' % (type(e).__name__, str(e).split('\n')[0][:160]))
    finally:
        await ctx.close()
    return faults + ['page error: ' + b[:160] for b in broke[:3]], seen, n


async def play(games, plant='', steps=STEPS, quiet=False):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    proc, base = bc.start_stub_server()
    levels, _ = bc.roster_levels()
    lock.CHECK_SITE = lock.load_check_site()
    results = {}
    gate = asyncio.Semaphore(4)
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch()

            async def one(slug):
                faults, seen, total, unplayed = [], set(), 0, []
                for level in (levels.get(slug) or [None]):
                    async with gate:
                        ctx, page, _ = await lock.open_page(browser, base, slug, base + '/games/%s/%s' % (
                            slug, ('?level=%s' % level) if level else ''), None, viewport={'width': 1280, 'height': 900})
                        stages = await page.evaluate('s => document.querySelectorAll(s).length', STAGES)
                        await ctx.close()
                    for stage in (range(min(stages, 6)) if stages else [None]):
                        async with gate:
                            try:
                                f, s, n = await asyncio.wait_for(path(browser, base, slug, level, stage, plant, steps), 180)
                            except asyncio.TimeoutError:
                                f, s, n = ['timed out'], set(), 0
                        where = '%s%s' % (level or 'any', '' if stage is None else ' stage %d' % (stage + 1))
                        if f == ['did not start']:      # the lock hint cannot drive this screen: say so, never pass it quietly
                            unplayed.append(where)
                            continue
                        faults += ['%s: %s' % (where, x) for x in f]
                        seen |= s
                        total += n
                results[slug] = (faults, seen, total)
                if not quiet:
                    kinds = sorted({t for t, _ in seen})
                    gaps = ['%s %s' % (t, 'right' if r else 'wrong') for t in kinds for r in (True, False) if (t, r) not in seen]
                    print('%-28s %s  %d answers; %s%s' % (slug, 'FAIL' if faults or not total else 'ok  ', total,
                          ', '.join(kinds) or 'nothing answered', ('; NOT REACHED: ' + ', '.join(gaps)) if gaps else ''), flush=True)
                    if unplayed:
                        print('    NOT PLAYED, play by hand or by the game\'s verifier: ' + ', '.join(unplayed), flush=True)
                    for x in faults[:8]:
                        print('    ' + x, flush=True)
            await asyncio.gather(*(one(g) for g in games))
            await browser.close()
    finally:
        proc.terminate()
    return results


def changed():
    out = subprocess.check_output(['git', 'diff', '--name-only', 'origin/main...HEAD'], cwd=ROOT, text=True)
    out += subprocess.check_output(['git', 'diff', '--name-only', 'HEAD'], cwd=ROOT, text=True)
    return sorted(set(re.findall(r'^games/([^/]+)/index\.html$', out, re.M)))


def selftest():
    fails = 0
    for name, plant in PLANTS.items():
        faults = asyncio.run(play([PLANT_GAME], plant, steps=8, quiet=True))[PLANT_GAME][0]
        print('  plant: %-32s %s' % (name, 'caught: ' + faults[0][:90] if faults else '*** MISSED ***'))
        fails += not faults
    print('selftest: ' + ('FAIL' if fails else 'PASS'))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description='Play the answer paths of edited games.')
    ap.add_argument('--game', action='append')
    ap.add_argument('--changed', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    games = a.game or (changed() if a.changed else [])
    if not games:
        print('no game named or changed')
        return 0 if a.changed else 2
    res = asyncio.run(play(games))
    bad = [g for g, (f, _, n) in res.items() if f or not n]
    print('%d games played, %d failed%s' % (len(res), len(bad), ': ' + ', '.join(sorted(bad)) if bad else ''))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
