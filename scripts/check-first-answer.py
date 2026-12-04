#!/usr/bin/env python3
# ci-line: First answer (question_answered carries first_answer on the first answer of each run only: in Chromium on a question game, an escape room and Equatle, a real start, Play again, a renamed start and an answer with no run; GA4 and the Sheet agree, no other event carries it; pages that answer with no start listed; planted faults) | --selftest && --check
# ci-deps: schools/assets/analytics.js scripts/check-aa-flag.py games/index-laws/ games/equatle/ escape-rooms/big-school-begins/ escape-rooms/assets/
"""FIRST-ANSWER (Jon, 4 Dec 2026: "shouldn't we judge game start by someone interacting with the first question?"). A
run is "tried" once a question in it is answered. schools/assets/analytics.js marks the first question_answered of
each run with first_answer: true in mfg(), the one point every event passes, before both sends (GA4 and the Sheet).
A run begins at a real game_started: a start that mfg() renames (a level switch or a re-click with nothing answered,
"Browsing is not starting") is not one, and keeps the record. An answer with no run (none started, or after
game_completed) is not flagged. The daily report counts Tried from the Sheet's first_answer column.

--check, in two parts:

  1. Every page git tracks that loads analytics.js (no browser; check-aa-flag.py's own list): the pages that send
     question_answered and never game_started are listed. Information only: such a page's answers carry no flag, so
     it never counts as tried.
  2. In Chromium, with the real analytics.js served as https://maffsgames.co.uk (a Playwright route: nothing leaves the
     machine; the Sheet is read from the posts to the endpoint, GA4 from window.dataLayer), on a question game, an
     escape room and Equatle (whose board sends game_started as it renders), events are sent through the page's own
     mfg() under a slug no page uses, in this order:
       run 1: a start, three answers                           -> the first flagged, the other two not; completed
       run 2 (Play again): a start, two answers                -> the first flagged; completed
       run 3: a start, a level switch (renamed), two answers   -> exactly one flagged, the first; completed
       run 4: a start, an answer with no question_index (so a
              same-level start after it is still renamed), a
              restart (renamed), an answer                     -> the first flagged, the one after the restart not
       after run 4's completion: an answer with no run         -> not flagged
     The renames must happen (level_selected, game_restarted); GA4 and the Sheet must carry the same flags; no event
     but question_answered may carry first_answer.

    python -X utf8 scripts/check-first-answer.py --check
    python -X utf8 scripts/check-first-answer.py --selftest   planted faults: the flag on every answer, the flag reset
                                                              by a renamed start, the flag set on game_started
"""
import argparse
import importlib.util
import json
import mimetypes
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import plant_common as pc  # noqa: E402

_spec = importlib.util.spec_from_file_location('check_aa_flag', ROOT / 'scripts' / 'check-aa-flag.py')
aa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(aa)   # its pages(), GA4 reader, origin and endpoint host: one definition

ANALYTICS = aa.ANALYTICS
SAMPLE = ('games/index-laws/', 'escape-rooms/big-school-begins/', 'games/equatle/')
SLUG = 'fa-check'
QA = re.compile(r"""['"]question_answered['"]""")
# (event, params) in order; an answer's tag rides in `mode` so GA4's and the Sheet's copies can be matched
SCRIPT = [
    ('game_started', {'level': 'gcse', 'mode': 'run1'}),
    ('question_answered', {'level': 'gcse', 'question_index': 1, 'correct': True, 'mode': 'r1a1'}),
    ('question_answered', {'level': 'gcse', 'question_index': 2, 'correct': False, 'mode': 'r1a2'}),
    ('question_answered', {'level': 'gcse', 'question_index': 3, 'correct': True, 'mode': 'r1a3'}),
    ('game_completed', {'level': 'gcse', 'score': 2, 'mode': 'run1'}),
    ('game_started', {'level': 'gcse', 'mode': 'run2'}),
    ('question_answered', {'level': 'gcse', 'question_index': 1, 'correct': True, 'mode': 'r2a1'}),
    ('question_answered', {'level': 'gcse', 'question_index': 2, 'correct': True, 'mode': 'r2a2'}),
    ('game_completed', {'level': 'gcse', 'score': 2, 'mode': 'run2'}),
    ('game_started', {'level': 'gcse', 'mode': 'run3'}),
    ('game_started', {'level': 'foundation', 'mode': 'switch'}),
    ('question_answered', {'level': 'foundation', 'question_index': 1, 'correct': True, 'mode': 'r3a1'}),
    ('question_answered', {'level': 'foundation', 'question_index': 2, 'correct': False, 'mode': 'r3a2'}),
    ('game_completed', {'level': 'foundation', 'score': 1, 'mode': 'run3'}),
    ('game_started', {'level': 'gcse', 'mode': 'run4'}),
    ('question_answered', {'level': 'gcse', 'correct': True, 'mode': 'r4a1'}),
    ('game_started', {'level': 'gcse', 'mode': 'restart'}),
    ('question_answered', {'level': 'gcse', 'correct': True, 'mode': 'r4a2'}),
    ('game_completed', {'level': 'gcse', 'score': 2, 'mode': 'run4'}),
    ('question_answered', {'level': 'gcse', 'question_index': 1, 'correct': True, 'mode': 'norun'}),
]
WANT = {'r1a1': True, 'r1a2': None, 'r1a3': None, 'r2a1': True, 'r2a2': None, 'r3a1': True, 'r3a2': None,
        'r4a1': True, 'r4a2': None, 'norun': None}
RENAMED = {'switch': 'level_selected', 'restart': 'game_restarted'}


def no_start_pages():
    """Pages that send question_answered and never game_started (their answers can never be flagged)."""
    return sorted(p for p, (_, full) in aa.pages().items() if QA.search(full) and not aa.STARTS.search(full))


def browse(served):
    """{page: {'sheet': [...], 'ga4': [...], 'errors': [...]}} with {repo path: text} served in place of the files."""
    import bank_common as bc
    from playwright.sync_api import sync_playwright
    out = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for page_path in SAMPLE:
            posts, errs = [], []
            ctx = browser.new_context(viewport={'width': 1280, 'height': 720})

            def route(r):   # closes over this page's posts (Playwright passes the request as a second argument)
                url = r.request.url
                if url.startswith(bc.KATEX_CDN):
                    resp = bc.real_font_response(url)
                    return r.fulfill(**resp) if resp else r.abort()
                if url.startswith(aa.ORIGIN):
                    path = unquote(urlsplit(url).path).lstrip('/')
                    if path.endswith('/') or path == '':
                        path += 'index.html'
                    if path in served:
                        return r.fulfill(status=200, body=served[path].encode('utf-8'),
                                         content_type=mimetypes.guess_type(path)[0] or 'text/plain')
                    f = ROOT / path
                    if f.is_file():
                        return r.fulfill(status=200, body=f.read_bytes(),
                                         content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
                    return r.fulfill(status=404, body=b'')
                if urlsplit(url).netloc == aa.ENDPOINT_HOST:
                    if r.request.method == 'POST':
                        try:
                            posts.append(json.loads(r.request.post_data or '{}'))
                        except ValueError:
                            pass
                    return r.fulfill(status=200, body=b'{"ok":true}', content_type='application/json')
                return r.abort()

            ctx.route('**/*', route)
            page = ctx.new_page()
            page.on('pageerror', lambda e, errs=errs: errs.append(str(e)))
            page.goto(aa.ORIGIN + '/' + page_path + '?cb=fa', wait_until='load')
            page.wait_for_function('typeof window.mfg === "function"', timeout=15000)
            page.wait_for_timeout(300)
            page.evaluate("([slug, script]) => script.forEach(([e, p]) => window.mfg(e, Object.assign({ game_slug: slug }, p)))",
                          [SLUG, SCRIPT])
            page.wait_for_timeout(400)
            out[page_path] = {'sheet': list(posts), 'ga4': page.evaluate(aa.GA4), 'errors': errs}
            ctx.close()
        browser.close()
    return out


def judge(res):
    fails = []
    for page_path, r in res.items():
        if r['errors']:
            fails.append('%s: page errors: %s' % (page_path, '; '.join(r['errors'][:3])))
        seen = {}
        for where in ('sheet', 'ga4'):
            evs = r[where]
            for e in evs:
                if e.get('event') != 'question_answered' and 'first_answer' in e:
                    fails.append('%s (%s): %s carries first_answer' % (page_path, where, e.get('event')))
            mine = [e for e in evs if e.get('game_slug') == SLUG]
            for tag, name in RENAMED.items():
                got = [e.get('event') for e in mine if e.get('mode') == tag]
                if got != [name]:
                    fails.append('%s (%s): the %s start was sent as %s, not %s' % (page_path, where, tag, got or 'nothing', name))
            answers = {e.get('mode'): e.get('first_answer') for e in mine if e.get('event') == 'question_answered'}
            seen[where] = answers
            for tag, want in WANT.items():
                if tag not in answers:
                    fails.append('%s (%s): no question_answered %s' % (page_path, where, tag))
                elif answers[tag] is not want and not (want is None and answers[tag] is None):
                    fails.append('%s (%s): answer %s carries first_answer = %r, want %s'
                                 % (page_path, where, tag, answers[tag], 'true' if want else 'none'))
        if seen.get('sheet') != seen.get('ga4'):
            fails.append('%s: GA4 and the Sheet disagree: %s against %s' % (page_path, seen.get('ga4'), seen.get('sheet')))
    return fails


# ---------------------------------------------------------------- self-test
PLANTS = [
    ('the flag on every answer',
     "    if (eventName === 'question_answered' && window._mfgActive && !window._mfgFirstAnswered) {",
     "    if (eventName === 'question_answered') {"),
    ('the flag reset by a renamed start',
     "      eventName = (params.level || '') !== (window._mfgLevel || '')",
     "      window._mfgFirstAnswered = false;\n      eventName = (params.level || '') !== (window._mfgLevel || '')"),
    ('the flag set on game_started',
     "    // Which question: before both sends,",
     "    if (eventName === 'game_started') params = Object.assign({}, params, { first_answer: true });\n"
     "    // Which question: before both sends,"),
]


def selftest():
    src = (ROOT / ANALYTICS).read_text(encoding='utf-8')
    failed, total = 0, 0

    def report(name, ok, detail=''):
        nonlocal failed, total
        total += 1
        failed += not ok
        print('%s: %s%s' % ('PASS' if ok else 'FAIL', name, '' if ok else ' (%s)' % detail))

    fails = judge(browse({}))
    report('the real analytics.js passes', not fails, '; '.join(fails[:3]))
    for name, old, new in PLANTS:
        planted = pc.apply_plant(src, old, new, name=name)
        fails = judge(browse({ANALYTICS: planted}))
        report('PLANT: %s is caught' % name, pc.is_caught(fails), fails[:2])
    print('First answer selftest: %d/%d passed' % (total - failed, total))
    return bool(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--selftest', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    if args.selftest:
        return selftest()
    none = no_start_pages()
    fails = judge(browse({}))
    for f in fails:
        print('FAIL: %s' % f)
    print('First answer: Chromium on %s, %d failures; %d pages send question_answered with no game_started (never '
          'flagged, never tried): %s' % (', '.join(SAMPLE), len(fails), len(none), ', '.join(none) or 'none'))
    return bool(fails)


if __name__ == '__main__':
    raise SystemExit(main())
