#!/usr/bin/env python3
# ci-line: lock | WebKit smoke, the state file and the self-test plants (contract WEBKIT-SMOKE: a WebKit-only page error, a game that never starts, raw TeX, a new state entry) | --selftest
# ci-shards: lock | WebKit smoke (every game with a maffs-lock-hint to its first answer in WebKit, 1280x720 and 820x1180) | | 2
# ci-deps: games/ schools/assets/ scripts/webkit-state.json scripts/fonts/
"""Does every game start, reach its first question and mark an answer in WebKit, Safari's engine (contract WEBKIT-SMOKE,
Jon, 4 Dec 2026)?

Why: every other browser check runs Chromium, and at least 14.4% of real answers (GA4, question_answered, 20 Sep to
3 Dec 2026: 4,632 of 32,157) were given in Safari, most on iPads. A fault only WebKit shows (an API Safari lacks, a
layout, touch or focus difference) reached students unseen.

For every game whose page declares a maffs-lock-hint (canon 7.6.0), in WebKit, at 1280 x 720 (mouse) and 820 x 1180
(iPad portrait, touch), each in a fresh context: load the page with scripts/check-answer-lock.py's page setup
(open_page: its init scripts, its seeded Math.random and the repo's offline() routing, bank_common.offline_async, KaTeX
from the pinned copy), start it and reach the first question with its Driver (the declaration's own start, ready and
answer), answer once (attempt 0: the declaration's answer for i = 0, or the first option, or a typed value), and judge:
  - start      a question is on screen after Start;
  - KaTeX      on a page that loads KaTeX, no raw TeX is visible at the first question (a backslash command such as
               \\frac, \\( or \\[, $$, or ^{ / _{ in a visible text node outside .katex), within 5 s of it rendering;
  - mark       the answer records a question_answered (right or wrong: the check asks that marking works, not
               which way; scripts/check-answer-lock.py judges the marking itself, in Chromium);
  - errors     no page error, and no console error from the site's own files (a console error whose source is the
               stub server; third-party requests are aborted offline, and their errors are not the site's).
The escape rooms and the games without a maffs-lock-hint are not played: the driver needs the declaration (contract
WEBKIT-SMOKE's EXACT CHANGE names only those with one).

scripts/webkit-state.json's "not-yet" holds the games that failed when this check began, each with its failure: their
faults are reported, never failed. It may only shrink: every slug on it must be in NOT_YET_AT_START below, which is
frozen (never add to it), so a new game cannot be put on it. A game on it that passes is reported for taking off.
Every other game fails the run on any fault.

Which games a run plays: every game, except in a pull request's CI run, where only the games the PR can change are
played (a game is changed when a file in its own folder changes, or a file its page loads, followed through the shared
JS and CSS: scripts/ci-deps.py's page_deps). A change to CI itself, to this check or to what it loads plays every game,
and so does a run that cannot read the PR's diff. On a push to main and in every full run, every game.

    python scripts/check-webkit.py                       # every game, in WebKit
    python scripts/check-webkit.py --game equatle        # one game (repeatable)
    python scripts/check-webkit.py --changed-from REF    # the games a change since REF can affect (as a PR's CI run)
    python scripts/check-webkit.py --engine chromium     # the same play in Chromium (where WebKit is not installed)
    python scripts/check-webkit.py --selftest            # the state file's rules and the four plants (CI's line)
    python scripts/check-webkit.py --shard 2/4           # CI: part 2 of 4 of the games (scripts/ci_shards.py)
    python scripts/check-webkit.py --list-units          # the work units: one per game ("game: <slug>")
"""
import argparse
import asyncio
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

ENGINE = 'webkit'
SIZES = (
    # (label, context options, touch): the two commonest WebKit screens in real play (contract WEBKIT-SMOKE)
    ('1280x720', {'viewport': {'width': 1280, 'height': 720}}, False),
    ('820x1180', {'viewport': {'width': 820, 'height': 1180}, 'has_touch': True, 'is_mobile': True}, True),
)
WORKERS = 4
GAME_S = 150          # the longest one game's two plays may take before it is a driver error
KATEX_MS = 5000       # how long raw TeX may stay on screen after the first question is up
STATE = os.path.join(HERE, 'webkit-state.json')
STATE_KEY = 'not-yet'

# The games on the state file when this check began (contract WEBKIT-SMOKE). Frozen: never add to it.
NOT_YET_AT_START = frozenset('''
'''.split())

# A change to any of these plays every game: this check, the modules and data it loads, and the pinned KaTeX it serves.
OWN = ('scripts/check-webkit.py', 'scripts/check-answer-lock.py', 'scripts/check-site.py', 'scripts/bank_common.py',
       'scripts/ci_shards.py', 'scripts/plant_common.py', 'scripts/serve-stubbed.py', 'scripts/webkit-state.json')
OWN_PREFIXES = ('scripts/fonts/',)

RAW_TEX = r"""() => {
  const re = /\\[A-Za-z]{2,}|\\[()[\]]|\$\$|[\^_]\{/;
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    const el = n.parentElement;
    if (!el || el.closest('.katex, script, style, noscript, template, textarea, [aria-hidden="true"]')) continue;
    if (!el.getClientRects().length || getComputedStyle(el).visibility === 'hidden') continue;
    if (re.test(n.data)) { out.push(n.data.trim().replace(/\s+/g, ' ').slice(0, 60)); if (out.length >= 3) break; }
  }
  return out;
}"""

AL = None             # scripts/check-answer-lock.py, loaded once (its page setup and Driver)


def load_answer_lock():
    global AL
    if AL is None:
        spec = importlib.util.spec_from_file_location('check_answer_lock', os.path.join(HERE, 'check-answer-lock.py'))
        AL = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(AL)
        AL.CHECK_SITE = AL.load_check_site()
    return AL


def page_of(slug):
    return os.path.join(ROOT, 'games', slug, 'index.html')


def hinted_games():
    """[(slug, level key or None)]: every game whose page declares a maffs-lock-hint, roster order first (with the
    roster's first level), then any other in folder order."""
    levels, order = bc.roster_levels()
    slugs = sorted(d for d in os.listdir(os.path.join(ROOT, 'games')) if os.path.isfile(page_of(d)))
    hinted = {s for s in slugs if 'maffs-lock-hint' in open(page_of(s), encoding='utf-8').read()}
    out = [(s, (levels.get(s) or [None])[0]) for s in order if s in hinted]
    return out + [(s, None) for s in slugs if s in hinted and s not in dict(out)]


# ---------------------------------------------------------------- the state file
def read_state(text=None):
    """({slug: failure}, [fault]): the state file's "not-yet" games. Faults: it does not parse, holds a key other than
    "note" and "not-yet", a failure that is not text, or a slug not in NOT_YET_AT_START (the list only shrinks)."""
    if text is None:
        try:
            text = open(STATE, encoding='utf-8').read()
        except OSError as e:
            return {}, ['%s: cannot be read (%s)' % (os.path.relpath(STATE, ROOT), e)]
    try:
        raw = json.loads(text)
    except ValueError as e:
        return {}, ['scripts/webkit-state.json is not JSON: %s' % e]
    if not isinstance(raw, dict) or not isinstance(raw.get(STATE_KEY), dict):
        return {}, ['scripts/webkit-state.json: no "%s" object' % STATE_KEY]
    faults = ['scripts/webkit-state.json: unknown key %r (only "note" and "%s")' % (k, STATE_KEY)
              for k in raw if k not in ('note', STATE_KEY)]
    state = raw[STATE_KEY]
    faults += ['scripts/webkit-state.json: %s\'s failure is not text' % s for s, v in state.items() if not isinstance(v, str)]
    faults += ['scripts/webkit-state.json: %s is not in NOT_YET_AT_START (the list only shrinks: a game is never added; '
               'fix it instead)' % s for s in sorted(set(state) - NOT_YET_AT_START)]
    return state, faults


# ---------------------------------------------------------------- which games a run plays
def pr_changed_paths():
    """The paths a pull request's CI run changes (the checkout is the PR's merge commit, so HEAD^1 is its base), or
    None outside a pull request's CI run or when the diff cannot be read (then every game plays)."""
    if os.environ.get('GITHUB_EVENT_NAME') != 'pull_request':
        return None
    git = lambda *a: subprocess.run(['git'] + list(a), cwd=ROOT, capture_output=True, text=True)
    if git('rev-parse', '--verify', '-q', 'HEAD^1').returncode:
        git('fetch', '--no-tags', '-q', '--deepen=1', 'origin')     # the checkout is one commit deep
    out = git('diff', '--name-only', 'HEAD^1', 'HEAD')
    return None if out.returncode else [p for p in out.stdout.splitlines() if p]


def changed_since(ref):
    out = subprocess.run(['git', 'diff', '--name-only', ref], cwd=ROOT, capture_output=True, text=True, check=True)
    return [p for p in out.stdout.splitlines() if p]


def ci_deps():
    spec = importlib.util.spec_from_file_location('ci_deps', os.path.join(HERE, 'ci-deps.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def affected(paths, slugs, deps=None):
    """(the slugs a change to `paths` can affect, why). None for paths: every slug (no diff to read). A path that is CI
    itself (ci-deps.py's classify "all"), this check or what it loads: every slug. Otherwise a slug whose folder holds a
    changed file, or whose page loads one (ci-deps.py's page_deps, followed through the shared JS and CSS)."""
    if paths is None:
        return list(slugs), 'every game (no pull request diff)'
    deps = deps or ci_deps()
    for p in paths:
        if deps.classify(p) == 'all' or p in OWN or p.startswith(OWN_PREFIXES):
            return list(slugs), 'every game (%s changes CI or this check)' % p
    out = []
    for s in slugs:
        own = 'games/%s/' % s
        if any(p.startswith(own) for p in paths):
            out.append(s)
            continue
        loaded = deps.page_deps('games/%s/index.html' % s)[0]
        if any(p in loaded for p in paths):
            out.append(s)
    return out, '%d game(s) the change can affect' % len(out)


# ---------------------------------------------------------------- the play
async def play_one(browser, base, slug, level, page_html=None):
    """[fault] for one game at both sizes, each fault prefixed with its size."""
    al = AL
    html = page_html if page_html is not None else open(page_of(slug), encoding='utf-8').read()
    hint, hint_faults = al.read_hint(html)
    if hint_faults:
        return hint_faults
    level = hint.get('level', level)
    url = base + '/games/%s/%s' % (slug, ('?level=%s' % level) if level else '')
    uses_katex = 'katex' in html.lower()
    faults = []
    for label, kw, touch in SIZES:
        console = []

        def listen(page, console=console):
            def on_console(msg):
                if msg.type == 'error' and (msg.location or {}).get('url', '').startswith(base):
                    console.append('%s (%s)' % (msg.text[:120], msg.location['url'][len(base):][:60]))
            page.on('console', on_console)
        out = []
        ctx = None
        try:
            ctx, page, errs = await al.open_page(browser, base, slug, url, page_html, before_goto=listen, **kw)
            d = al.Driver(page, slug, hint)
            if not await d.start():
                out.append('cannot start: no question on screen after Start')
            else:
                if uses_katex:
                    raw = await page.evaluate(RAW_TEX)
                    t_end = asyncio.get_event_loop().time() + KATEX_MS / 1000
                    while raw and asyncio.get_event_loop().time() < t_end:
                        await page.wait_for_timeout(100)
                        raw = await page.evaluate(RAW_TEX)
                    if raw:
                        out.append('raw TeX on screen at the first question: %s' % ' | '.join(repr(r) for r in raw))
                if await d.answer(0, touch=touch) is None:
                    out.append('the first answer did not mark (no question_answered)')
                await page.wait_for_timeout(300)
            out += ['page error: %s' % e for e in errs[:2]]
            out += ['console error: %s' % e for e in console[:2]]
        except Exception as e:      # a crash is a failure, never a pass
            out.append('driver error: %s' % str(e).splitlines()[0][:160])
        finally:
            if ctx:
                await ctx.close()
        faults += ['%s: %s' % (label, f) for f in out]
    return faults


async def play_games(games, engine, unit=None, pages=None):
    """{slug: [fault]} for the games, WORKERS at once in one browser of `engine`. pages: {slug: html} to serve in place
    of a game's page (the self-test's plants)."""
    from playwright.async_api import async_playwright
    import contextlib
    load_answer_lock()
    unit = unit or (lambda slug: contextlib.nullcontext())
    pages = pages or {}
    proc, base = bc.start_stub_server()
    results = {}
    try:
        async with async_playwright() as p:
            browser = await getattr(p, engine).launch()
            sem = asyncio.Semaphore(WORKERS)

            async def one(slug, level):
                async with sem:
                    with unit(slug):
                        try:
                            results[slug] = await asyncio.wait_for(
                                play_one(browser, base, slug, level, pages.get(slug)), GAME_S)
                        except Exception as e:
                            results[slug] = ['driver error: %s' % (str(e).splitlines() or [type(e).__name__])[0][:160]]
            await asyncio.gather(*(one(s, l) for s, l in games))
            await browser.close()
    finally:
        proc.terminate()
        proc.wait()
    return results


# ---------------------------------------------------------------- the self-test
PLANT_GAME = 'decimal-detective'      # a plain game: no KaTeX, the generic driver, a Start button
KATEX_GAME = 'index-laws'             # its first question is KaTeX
# An API Chromium has and WebKit lacks: navigator.userAgentData (User-Agent Client Hints; not in Safari). Called when the
# first question is answered, so the page throws in WebKit only.
WEBKIT_ONLY = ('<script>document.addEventListener("click", function () { '
               'window.__ua = navigator.userAgentData.brands.length; }, true);</script>\n</body>')
# Start does nothing: every click is stopped before it reaches the page (a Start button whose handler never runs).
NEVER_STARTS = ('<script>window.addEventListener("click", function (e) { e.stopImmediatePropagation(); '
                'e.preventDefault(); }, true);</script>\n</body>')
# KaTeX left out: every render call writes its TeX source as text, as a page whose KaTeX failed would show it.
NO_KATEX = ('<script>(function () { if (window.katex) { '
            'katex.render = function (s, el) { el.textContent = s; }; '
            'katex.renderToString = function (s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }; } '
            'window.renderMathInElement = function () {}; })();</script>\n</body>')


def plant(slug, new, name):
    html = open(page_of(slug), encoding='utf-8').read()
    return pc.apply_plant(html, '</body>', new, name=name)


def selftest(engine):
    """[error]: the state file's rules, then the three plays, each caught (a WebKit-only call passes in Chromium:
    with --engine chromium that plant must NOT be caught, which proves it is WebKit's alone)."""
    errs = []
    # 1. the state file
    state, faults = read_state()
    errs += faults
    _, f = read_state(json.dumps({STATE_KEY: dict(state, **{'equatle-new': 'planted'})}))
    if not any('not in NOT_YET_AT_START' in x for x in f):
        errs.append('PLANT a new entry added to the state file: not caught')
    else:
        print('  PLANT a new entry added to the state file: CAUGHT (%s)' % f[-1])
    _, f = read_state('{"not-yet": {}, "extra": 1}')
    if not f:
        errs.append('PLANT an unknown key in the state file: not caught')
    # 2. the plays
    games = dict(hinted_games())
    try:
        pages = {PLANT_GAME: plant(PLANT_GAME, WEBKIT_ONLY, 'a WebKit-only API call')}
        pages2 = {PLANT_GAME: plant(PLANT_GAME, NEVER_STARTS, 'a page that never starts')}
        pages3 = {KATEX_GAME: plant(KATEX_GAME, NO_KATEX, 'KaTeX left unrendered')}
    except pc.StalePlant as e:
        return errs + [str(e)]
    clean = asyncio.run(play_games([(PLANT_GAME, games.get(PLANT_GAME)), (KATEX_GAME, games.get(KATEX_GAME))], engine))
    for slug, f in sorted(clean.items()):
        if f:
            errs.append('the unplanted %s fails, so its plants prove nothing: %s' % (slug, f[0]))
    checks = (
        ('a WebKit-only API call (navigator.userAgentData)', pages, PLANT_GAME, 'page error', engine == 'webkit'),
        ('a game that never starts', pages2, PLANT_GAME, 'cannot start', True),
        ('raw TeX left unrendered', pages3, KATEX_GAME, 'raw TeX', True),
    )
    for name, pg, slug, want, expect in checks:
        got = asyncio.run(play_games([(slug, games.get(slug))], engine, pages=pg)).get(slug, [])
        hit = [g for g in got if want in g and 'driver error' not in g]
        both = {l for l, _, _ in SIZES if any(g.startswith(l + ':') for g in hit)}
        if expect and len(both) == len(SIZES):
            print('  PLANT %s: CAUGHT at both sizes (%s)' % (name, hit[0]))
        elif expect:
            errs.append('PLANT %s: not caught at every size (%s)' % (name, got[:2] or 'no fault'))
        elif hit:
            errs.append('PLANT %s: caught in %s, so it is not WebKit\'s alone (%s)' % (name, engine, hit[0]))
        else:
            print('  PLANT %s: not caught in %s, as it must not be: the call is WebKit\'s failure alone' % (name, engine))
    return errs


# ---------------------------------------------------------------- main
def main():
    global ENGINE
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', action='append', help='only this game (repeatable)')
    ap.add_argument('--changed-from', help='only the games a change since this commit can affect')
    ap.add_argument('--engine', default=ENGINE, choices=('webkit', 'chromium'),
                    help='the browser engine (default webkit; chromium where WebKit is not installed)')
    ap.add_argument('--selftest', action='store_true', help="the state file's rules and the four plants")
    bc.shard_args(ap)
    args = ap.parse_args()
    ENGINE = args.engine
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    if args.selftest:
        errs = selftest(ENGINE)
        for e in errs:
            print('  SELF-TEST FAILED: %s' % e)
        print('check-webkit self-test (%s): %s' % (ENGINE, 'FAILED' if errs else 'passed'))
        return 1 if errs else 0

    games = hinted_games()
    if args.game:
        unknown = sorted(set(args.game) - dict(games).keys())
        if unknown:
            print('not a game with a maffs-lock-hint: %s' % ', '.join(unknown))
            return 1
        games = [g for g in games if g[0] in args.game]
    shard = bc.Shard(__file__, args, concurrency=WORKERS)
    picked = set(u[len('game: '):] for u in shard.pick(['game: %s' % s for s, _ in games]))
    games = [g for g in games if g[0] in picked]
    paths = changed_since(args.changed_from) if args.changed_from else pr_changed_paths()
    slugs, why = affected(paths, [s for s, _ in games])
    games = [g for g in games if g[0] in slugs]
    state, faults = read_state()
    print('check-webkit (%s): %d game(s) in this run: %s' % (ENGINE, len(games), why))
    results = asyncio.run(play_games(games, ENGINE, unit=lambda s: shard.unit('game: %s' % s))) if games else {}

    failed, reported, passing_listed = [], [], []
    for slug, _ in games:
        f = results.get(slug, ['no result'])
        if slug in state:
            if f:
                reported.append(slug)
                print('  REPORTED (on scripts/webkit-state.json) %s: %s' % (slug, f[0]))
            else:
                passing_listed.append(slug)
                print('  NOTE %s passes in %s, and is on scripts/webkit-state.json: take it off (the list only '
                      'shrinks)' % (slug, ENGINE))
        elif f:
            failed.append(slug)
            print('  FAIL %s:' % slug)
            for x in f:
                print('      %s' % x)
        else:
            print('  ok   %s' % slug)
    for x in faults:
        print('  FAIL %s' % x)
    print('check-webkit (%s): %d played, %d failed, %d reported (on the state file), %d listed but passing%s'
          % (ENGINE, len(games), len(failed), len(reported), len(passing_listed),
             ('; FAILED: %s' % ', '.join(failed)) if failed else ''))
    return 1 if failed or faults else 0


if __name__ == '__main__':
    sys.exit(main())
