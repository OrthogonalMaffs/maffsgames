#!/usr/bin/env python3
"""Sample the games that make their questions in the page (API-AUDITS 2 item 1, GENERATOR-AUDIT): play each with the
answer-lock check's own driver, and keep what the student sees before answering and after a wrong answer.

The page's Math.random is seeded by the driver, so a run is repeatable. Samples go to data/audit/generators/
<slug>.json (gitignored); scripts/audit-generators.py reads them. No API, and it declares no ci-line.

    python -X utf8 scripts/capture-generators.py [--game SLUG ...] [--per-level 30]
"""
import argparse
import asyncio
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location('lock', os.path.join(HERE, 'check-answer-lock.py'))
lock = importlib.util.module_from_spec(_spec)
sys.modules['lock'] = lock
_spec.loader.exec_module(lock)
bc = lock.bc
OUT = os.path.join(ROOT, 'data', 'audit', 'generators')

# What the screen says: innerText, with KaTeX as its source, a drawing's label, and the game's own right/wrong marks.
SCREEN = r"""() => {
  const added = [], hidden = [];
  const note = (el, text) => { const s = document.createElement('span'); s.textContent = text; el.before(s); added.push(s); };
  document.querySelectorAll('.katex').forEach(k => {
    const a = k.querySelector('annotation'); if (!a) return;
    note(k, ' $' + a.textContent + '$ '); hidden.push([k, k.style.display]); k.style.display = 'none'; });
  document.querySelectorAll('svg[aria-label],canvas[aria-label]').forEach(d => note(d, ' [picture: ' + d.getAttribute('aria-label') + '] '));
  document.querySelectorAll('.correct,.is-correct,.right').forEach(el => note(el, ' [the item on the next line is highlighted as right] '));
  document.querySelectorAll('.wrong,.incorrect,.is-wrong').forEach(el => note(el, ' [the item on the next line is highlighted as wrong] '));
  const text = (document.querySelector('.screen.active, main, #game') || document.body).innerText;
  added.forEach(s => s.remove()); hidden.forEach(([k, d]) => k.style.display = d);
  return text.replace(/\n{2,}/g, '\n').trim().slice(0, 2500);
}"""


def generator_games():
    out = []
    for f in sorted(os.listdir(os.path.join(ROOT, 'data', 'banks'))):
        with open(os.path.join(ROOT, 'data', 'banks', f), encoding='utf-8') as fh:
            if json.load(fh).get('read_method') == 'unreadable':
                out.append(f[:-5])
    return out


async def shot(page, path):
    """A picture of the question as the student sees it (API-AUDITS 2 item 2, DRAWING-AUDIT)."""
    box = page.locator('.screen.active, main, #game').first
    try:
        await box.screenshot(path=path, animations='disabled', timeout=5000)
    except Exception:
        await page.screenshot(path=path)


async def sample(browser, base, slug, level, per_level, shots=False):
    with open(os.path.join(ROOT, 'games', slug, 'index.html'), encoding='utf-8') as f:
        hint = lock.read_hint(f.read())[0] or {}
    url = base + '/games/%s/%s' % (slug, ('?level=%s' % level) if level else '')
    ctx, page, _ = await lock.open_page(browser, base, slug, url, None, viewport={'width': 1280, 'height': 900})
    out, why = [], ''
    try:
        d = lock.Driver(page, slug, hint)
        if not await d.start():
            return out, 'did not start'
        for n in range(per_level * 2):
            before = await page.evaluate(SCREEN)
            png = ''
            if shots:
                png = '%s-%s-%d.png' % (slug, level or 'any', n)
                await page.wait_for_timeout(200)
                await shot(page, os.path.join(OUT, png))
            f = await page.evaluate('() => __lockFreshCalls')
            s = await d.answer(1)
            if s is None:
                why = 'no mark at question %d' % (n + 1)
                break
            await page.wait_for_timeout(150)
            out.append(dict(level=level or '', question=before, after=await page.evaluate(SCREEN),
                            wrong=s.get('lastCorrect') is False, shot=png))
            if len(out) >= per_level or await d.to_next(f) is None:
                break
    except Exception as e:   # one game's driver fault never stops the rest; it is reported
        why = '%s: %s' % (type(e).__name__, str(e)[:200])
    finally:
        await ctx.close()
    return out, why


async def run(games, per_level, shots):
    from playwright.async_api import async_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    os.makedirs(OUT, exist_ok=True)
    proc, base = bc.start_stub_server()
    levels, _ = bc.roster_levels()
    lock.CHECK_SITE = lock.load_check_site()
    queue = asyncio.Semaphore(4)

    async def one(browser, slug):
        async with queue:
            got, notes = [], []
            for level in (levels.get(slug) or [None])[:4]:
                try:
                    part, why = await asyncio.wait_for(sample(browser, base, slug, level, per_level, shots), 240)
                except asyncio.TimeoutError:
                    part, why = [], 'timed out'
                got += part
                if why:
                    notes.append('%s: %s' % (level, why))
            with open(os.path.join(OUT, slug + '.json'), 'w', encoding='utf-8', newline='') as f:
                json.dump(dict(slug=slug, samples=got, notes=notes), f, ensure_ascii=False, indent=1)
            print('%-28s %3d samples  %s' % (slug, len(got), '; '.join(notes)[:110]), flush=True)
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            await asyncio.gather(*(one(browser, s) for s in games))
            await browser.close()
    finally:
        proc.terminate()


def main():
    ap = argparse.ArgumentParser(description='Sample the generator games.')
    ap.add_argument('--game', action='append')
    ap.add_argument('--per-level', type=int, default=30)
    ap.add_argument('--shots', action='store_true', help='also save a picture of each question')
    ap.add_argument('--out', help='folder for the samples (default data/audit/generators)')
    a = ap.parse_args()
    global OUT
    OUT = os.path.abspath(a.out) if a.out else OUT
    asyncio.run(run(a.game or generator_games(), a.per_level, a.shots))
    return 0


if __name__ == '__main__':
    sys.exit(main())
