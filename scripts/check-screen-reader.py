#!/usr/bin/env python3
# ci-line: Screen reader and keyboard (every game page has a polite live region, a name on every button and input, keyboard-usable answer controls, KaTeX with MathML and the asset that names maths on controls; scripts/screen-reader-warn.json lists the pages still to fix and only shrinks; planted faults) | --selftest && --check
# ci-deps: games/ schools/assets/
# ci-deps: per-page
"""Can a screen-reader and keyboard user play every game?
(SCREEN-READER, Jon, 18 Dec 2026: visually impaired students use their own screen readers; the site must work with
them, not add its own voice. canon 7.6.3.)

    python scripts/check-screen-reader.py --check       # the site (CI, every PR)
    python scripts/check-screen-reader.py --selftest    # planted faults are caught
    python scripts/check-screen-reader.py --report      # every page on NOT_YET with the rules it fails

Four rules, read from each games/<slug>/index.html (markup and the script's template strings, comments ignored):

  (a) LIVE   the page has a polite live region (aria-live="polite" or role="status", in the markup or set by the
             script), so a screen reader hears the marking feedback. An assertive region, role="alert" or role="log"
             does not count: a name-error alert is not the marking feedback.
             A page that loads schools/assets/announce.js and calls MaffsSay(text) has one: the file makes a polite
             region when the page is ready (SR-ANNOUNCE, 28 Dec 2026). A page that loads it and never calls it has
             nothing to say, and a page that calls MaffsSay without loading it does nothing: both fail (a).
  (b) NAME   every <button> has a name (text, aria-label, aria-labelledby or title; an empty one whose id the script
             writes to is filled at run time and passes), and every <input>, <select> and <textarea> that is not
             hidden or a submit/button has aria-label, aria-labelledby, title, a <label for=> or a wrapping <label>.
             A placeholder is not a name. Chromium drops KaTeX from a control's name, so a page that loads KaTeX
             also loads schools/assets/math-names.js, which writes the name from the MathML (MATH-NAMES, 27 Dec 2026;
             its readings are verified by scripts/check-math-names.py). Every such page, because a static read cannot
             tell which of its controls will be given maths.
  (c) KEYS   no answer control is a bare <div>/<span>/<td>/<svg shape> that only has a click handler: an
             onclick= attribute on a non-interactive element, or an element made with document.createElement('div')
             and given a click listener, needs a tabindex (a role alone does not put an element in the Tab order). The page
             must still answer Enter and Space; this check sees only that the element can be reached.
  (d) MATHML KaTeX is left on its default output: no katex.render / renderToString option output:'html' in a game or
             a shared asset. This rule has no warn list.

What this proves and what it does not. It is a static read: it cannot see a control built by a function from a
string it does not contain, nor tell whether the live region is the one the marking text is written to, so a page
that passes still needs the occasional listening test. It stops the common faults and keeps them stopped.

The warn list (canon 7.8.4, warn first) is scripts/screen-reader-warn.json, {"pages": {"games/<slug>/index.html":
"<reason>"}}: the pages that fail rule (a), (b) or (c) when the check came in (24 Dec 2026). A listed page warns; an
unlisted page that fails fails. The list is shrink-only against the pull request's own base (adding an entry fails),
and an entry whose page now passes, or no longer exists, is stale and fails ("remove it from the warn list"). The PR
that removes the last entry deletes the list and this check's warn code (check-warn-lists.py).

EXEMPT names pages that are not games: a withdrawn holding page and a page that only forwards.
"""
import argparse
import glob
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).parent

WARN = 'scripts/screen-reader-warn.json'
EXEMPT = {
    'games/regression-rumble/index.html': 'withdrawn: a noindex holding page (canon 11.5)',
    'games/hc-factor/index.html': 'a noindex page that only forwards to bracket-factor',
}

COMMENT_H = re.compile(r'<!--.*?-->', re.S)
COMMENT_B = re.compile(r'/\*.*?\*/', re.S)
COMMENT_L = re.compile(r'(?m)^\s*//.*$')

LIVE = re.compile(
    r'''aria-live\s*=\s*["']?polite'''
    r'''|role\s*=\s*["']?status\b'''
    r'''|setAttribute\(\s*["']aria-live["']\s*,\s*["']polite["']'''
    r'''|setAttribute\(\s*["']role["']\s*,\s*["']status["']''')
BTN = re.compile(r'<button\b([^>]*)>(.*?)</button>', re.S | re.I)
NAME = re.compile(r'aria-label\s*=|aria-labelledby\s*=|\btitle\s*=', re.I)
FIELD = re.compile(r'<(input|select|textarea)\b([^>]*)>', re.I)
LABEL_FOR = re.compile(r'''<label\b[^>]*\bfor\s*=\s*["']?([\w$\-{}.]+)''', re.I)
NON_INTERACTIVE = re.compile(
    r'<(div|span|li|td|th|p|svg|g|rect|circle|path|polygon|img|canvas|section|article)\b([^>]*)>', re.I)
MADE = re.compile(
    r'''(?:const|let|var)\s+(\w+)\s*=\s*document\.createElement\(\s*['"](?:div|span|li|td|p|g|rect|circle|path)['"]\s*\)''')
KATEX_JS = re.compile(r'''<script\b[^>]*\bsrc\s*=\s*["'][^"']*/katex(?:\.min)?\.js["']''', re.I)
NAMES_JS = re.compile(r'''<script\b[^>]*\bsrc\s*=\s*["'][^"']*schools/assets/math-names\.js["']''', re.I)
ANNOUNCE_JS = re.compile(r'''<script\b[^>]*\bsrc\s*=\s*["'][^"']*schools/assets/announce\.js["']''', re.I)
SAY_CALL = re.compile(r'\bMaffsSay\s*\(')
HTML_OUT = re.compile(r'''output\s*:\s*['"]html['"]''')


def clean(src):
    return COMMENT_L.sub('', COMMENT_B.sub('', COMMENT_H.sub('', src)))


def line_of(src, pos):
    return src.count('\n', 0, pos) + 1


def faults(src):
    """{rule: [line, ...]} for rules a, b and c, read from one page's source."""
    s = clean(src)
    out = {'a': [], 'b': [], 'c': []}
    loads_announcer = bool(ANNOUNCE_JS.search(s))
    say = SAY_CALL.search(s)
    if not LIVE.search(s) and not (loads_announcer and say):    # loading the file alone gives a page nothing to say
        out['a'].append(1)
    if say and not loads_announcer:
        out['a'].append(line_of(s, say.start()))    # MaffsSay(...) with no schools/assets/announce.js: it does nothing
    for m in BTN.finditer(s):
        attrs, inner = m.group(1), m.group(2)
        if NAME.search(attrs) or re.sub(r'<[^>]*>', '', inner).strip() or '${' in inner:
            continue
        bid = re.search(r'''\bid\s*=\s*["']([\w\-]+)["']''', attrs)
        elsewhere = s[:m.start()] + s[m.end():]    # the button's own id="..." is not the script naming it
        if bid and re.search(r'''['"#]%s\b''' % re.escape(bid.group(1)), elsewhere):
            continue    # filled at run time: the script names this button's id
        out['b'].append(line_of(s, m.start()))
    katex = KATEX_JS.search(s)
    if katex and not NAMES_JS.search(s):
        out['b'].append(line_of(s, katex.start()))
    labelled = set(LABEL_FOR.findall(s))
    for m in FIELD.finditer(s):
        tag, attrs = m.group(1).lower(), m.group(2)
        kind = re.search(r'''type\s*=\s*["']?(\w+)''', attrs)
        kind = kind.group(1).lower() if kind else 'text'
        if tag == 'input' and kind in ('hidden', 'submit', 'button', 'reset', 'image'):
            continue
        fid = re.search(r'''\bid\s*=\s*["']?([\w$\-{}.]+)''', attrs)
        if NAME.search(attrs) or (fid and fid.group(1) in labelled):
            continue
        before = s[:m.start()]
        if before.rfind('<label') > before.rfind('</label'):
            continue    # inside a wrapping label
        out['b'].append(line_of(s, m.start()))
    for m in NON_INTERACTIVE.finditer(s):
        attrs = m.group(2)
        if re.search(r'\bonclick\s*=', attrs, re.I) and not re.search(r'tabindex\s*=', attrs, re.I):
            out['c'].append(line_of(s, m.start()))
    for m in MADE.finditer(s):
        v, window = m.group(1), s[m.end():m.end() + 900]
        clicked = re.search(r'''\b%s\.(?:onclick|onpointerdown|onmousedown)\s*=|\b%s\.addEventListener\(\s*['"](?:click|pointerdown|mousedown)''' % (v, v), window)
        reachable = re.search(r'''\b%s\.(?:tabIndex\s*=|setAttribute\(\s*['"]tabindex)''' % v, window)
        if clicked and not reachable:
            out['c'].append(line_of(s, m.start()))
    return out


def pages_of(root):
    return {os.path.relpath(p, root).replace(os.sep, '/'): p
            for p in sorted(glob.glob(os.path.join(root, 'games', '*', 'index.html')))}


def scan(root, listed, base):
    """-> (errors, warnings, failing {path: {rule: [lines]}}). listed: the warn list as it stands; base: on the PR's base."""
    errors, warnings, failing = [], [], {}
    warn = set(listed)
    if len(warn) != len(listed):
        errors.append('duplicate warn-list entries')
    pages = pages_of(root)
    for path in sorted(warn - set(base)):
        errors.append('%s: adding to the warn list fails; it is shrink-only' % path)
    for path in sorted(warn - set(pages)):
        errors.append('%s: no such page; remove its stale warn-list entry' % path)
    for path, full in pages.items():
        if path in EXEMPT:
            if path in warn:
                errors.append('%s is exempt (%s): remove it from the warn list' % (path, EXEMPT[path]))
            continue
        with open(full, encoding='utf-8', errors='replace') as fh:
            f = faults(fh.read())
        bad = {k: v for k, v in f.items() if v}
        if bad:
            failing[path] = bad
            what = ', '.join('(a) no live region' if k == 'a' else '(%s) line %d' % (k, v[0]) for k, v in sorted(bad.items()))
            msg = '%s: %s' % (path, what)
            if path in warn:
                warnings.append(msg + ' [warn-listed]')
            else:
                errors.append(msg + ' (not on the warn list: fix it)')
        elif path in warn:
            errors.append('%s now passes every rule; remove its stale warn-list entry' % path)
    for d in ('games', 'schools/assets'):
        for p in sorted(glob.glob(os.path.join(root, d, '**', '*.*'), recursive=True)):
            if not p.endswith(('.html', '.js')):
                continue
            with open(p, encoding='utf-8', errors='replace') as fh:
                s = clean(fh.read())
            m = HTML_OUT.search(s)
            if m:
                errors.append('%s:%d sets KaTeX output:"html", which drops the MathML a screen reader reads (rule d)'
                              % (os.path.relpath(p, root).replace(os.sep, '/'), line_of(s, m.start())))
    return errors, warnings, failing


def read_warn(text):
    data = json.loads(text)
    if not isinstance(data, dict) or not isinstance(data.get('pages'), dict) or any(not isinstance(k, str) for k in data['pages']):
        raise ValueError('%s must be {"pages": {"<path>": "<reason>", ...}}' % WARN)
    return list(data['pages'])


def base_warn(listed, root=ROOT, env=None):
    """The warn list on the pull request's own base (fail closed); outside a pull request, on the merge base with main.
    Before the list existed on the base: the list as it stands (the seed, in the pull request that adds it)."""
    env = os.environ if env is None else env
    if env.get('GITHUB_EVENT_NAME') == 'pull_request':
        event = json.loads(Path(env['GITHUB_EVENT_PATH']).read_text(encoding='utf-8'))
        base = event['pull_request']['base']['sha']
    else:
        base = subprocess.run(['git', 'merge-base', 'origin/main', 'HEAD'], cwd=root,
                              capture_output=True, text=True, check=True).stdout.strip()
    if subprocess.run(['git', 'cat-file', '-e', '%s^{commit}' % base], cwd=root, capture_output=True).returncode:
        subprocess.run(['git', 'fetch', '--no-tags', '--depth=1', 'origin', base], cwd=root,
                       capture_output=True, text=True, check=True)
    if not subprocess.run(['git', 'ls-tree', '--name-only', base, '--', WARN], cwd=root,
                          capture_output=True, text=True, check=True).stdout.strip():
        return list(listed)
    return read_warn(subprocess.run(['git', 'show', '%s:%s' % (base, WARN)], cwd=root, capture_output=True, text=True,
                                    encoding='utf-8', check=True).stdout)


def selftest():
    import tempfile
    ok = True
    LIVE_OK = '<div id="fb" aria-live="polite"></div>'
    PAGE = 'games/g/index.html'

    def case(name, text, listed, expect_err, base=None, extra=None):
        nonlocal ok
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, PAGE)
            os.makedirs(os.path.dirname(p))
            with open(p, 'w', encoding='utf-8', newline='') as fh:
                fh.write(text)
            if extra:
                q = os.path.join(d, 'schools', 'assets', 'x.js')
                os.makedirs(os.path.dirname(q))
                with open(q, 'w', encoding='utf-8', newline='') as fh:
                    fh.write(extra)
            errs, _, _ = scan(d, listed, listed if base is None else base)
        print('  %-58s %s' % (name, 'ok' if bool(errs) == expect_err else 'WRONG (%s)' % errs))
        ok = ok and bool(errs) == expect_err

    case('PLANT (a): no live region', '<button>Go</button>', [], True)
    case('PLANT (b): a button with no name', LIVE_OK + '<button class="x"></button>', [], True)
    case('PLANT (b): an input with only a placeholder', LIVE_OK + '<input type="text" placeholder="Answer">', [], True)
    case('PLANT (c): a div with only onclick', LIVE_OK + '<div class="opt" onclick="pick(1)">A</div>', [], True)
    case('PLANT (c): a created tile with only a click listener',
         LIVE_OK + "<script>const t=document.createElement('div');t.addEventListener('click',go);</script>", [], True)
    case('PLANT (d): KaTeX output html', LIVE_OK, [], True, extra="katex.render(s,el,{output:'html'});")
    case('a clean page passes',
         LIVE_OK + '<button>Go</button><input id="a" aria-label="Answer"><div role="button" tabindex="0" onclick="x()">B</div>',
         [], False)
    case('a label for an input names it', LIVE_OK + '<label for="a">Answer</label><input id="a">', [], False)
    case('an empty button the script fills passes',
         LIVE_OK + '<button id="nextBtn"></button><script>document.getElementById("nextBtn").textContent="Next";</script>',
         [], False)
    case('PLANT (a): only an assertive alert is not marking feedback', '<div role="alert" aria-live="assertive"></div>', [], True)
    case('PLANT (b): an empty button with an id the script never names', LIVE_OK + '<button id="zz"></button>', [], True)
    case('PLANT (c): an onclick div with a role and no tabindex', LIVE_OK + '<div role="button" onclick="x()">B</div>', [], True)
    case('PLANT (c): a created div given a role and a click, no tabIndex',
         LIVE_OK + "<script>const t=document.createElement('div');t.setAttribute('role','button');t.addEventListener('click',go);</script>",
         [], True)
    KATEX = '<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>'
    case('PLANT (b): KaTeX without the maths-names asset', LIVE_OK + KATEX, [], True)
    case('KaTeX with the maths-names asset passes',
         LIVE_OK + KATEX + '<script defer src="/schools/assets/math-names.js"></script>', [], False)
    ANN = '<script src="/schools/assets/announce.js"></script>'
    case('PLANT (a): loads announce.js, never calls MaffsSay, no other region', ANN + '<button>Go</button>', [], True)
    case('a page that loads announce.js and calls it has its live region', ANN + '<script>MaffsSay("Correct")</script>', [], False)
    case('PLANT (a): MaffsSay called without loading announce.js', LIVE_OK + '<script>MaffsSay("Correct")</script>', [], True)
    case('MaffsSay called with announce.js loaded passes', ANN + '<script>MaffsSay("Correct")</script>', [], False)
    case('a status region counts', '<div role="status"></div>', [], False)
    case('a comment is ignored', LIVE_OK + '<!-- <div onclick="x()"></div> -->', [], False)
    case('a listed page that fails warns, not fails', '<button></button>', [PAGE], False)
    case('PLANT: adding to the warn list fails (shrink-only)', '<button></button>', [PAGE], True, base=[])
    case('a listed page that now passes fails (stale)', LIVE_OK + '<button>Go</button>', [PAGE], True)
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--report', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        good = selftest()
        print('PASS: planted faults caught' if good else 'FAIL: a planted fault was not caught')
        return 0 if good else 1
    listed = read_warn((ROOT / WARN).read_text(encoding='utf-8')) if (ROOT / WARN).exists() else []
    if a.report:
        _, _, failing = scan(ROOT, listed, listed)
        for path, bad in sorted(failing.items()):
            print('%s: %s' % (path, ', '.join('(%s) x%d' % (k, len(v)) for k, v in sorted(bad.items()))))
        return 0
    errors, warnings, _ = scan(ROOT, listed, base_warn(listed))
    for w in warnings[:1]:
        print('WARN: %s (and %d more)' % (w, len(warnings) - 1))
    for e in errors:
        print('FAIL: ' + e)
    if errors:
        return 1
    print('PASS: every game page outside the warn list meets the screen-reader rules (warn list: %d pages)' % len(listed))
    return 0


if __name__ == '__main__':
    sys.exit(main())
