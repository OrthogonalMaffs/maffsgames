#!/usr/bin/env python3
# ci-line: Name inputs (every box a student names themselves in takes three-letter initials under MaffsInitials, never a typed name; three plants) | --selftest && --check
# ci-line: Name inputs, stored names (Equatle, 52-dle and Prime or Composite in Chromium: a 20-character name and past days' lists seeded, the page loaded; past days gone, the name shown as ---, its score kept, other keys untouched; a long name typed keeps three letters, a blocked one refused, saved initials pre-filled) | --pages
# ci-deps: games/ escape-rooms/ schools/assets/ index.html
# ci-deps: per-page
"""Is every box a student names themselves in a three-letter initials box under the shared rule?
(contract INITIALS-STANDARD, Jon, 27 Nov 2026: "make the 3 letters the standard accross the site please").

    python scripts/check-name-inputs.py --check       # the site (CI, every PR)
    python scripts/check-name-inputs.py --selftest    # synthetic cases and three plants on the real pages are caught
    python scripts/check-name-inputs.py --report      # also list every name box found and why it passes
    python scripts/check-name-inputs.py --pages       # Chromium: the three games' stored names cleared, boxes driven

The fault it stops: a page with its own free-text name box (Equatle, 52-dle and Prime or Composite each had one, up to
20 characters, kept on the device in a "today's list"). On a shared college computer the list shows the next student
everyone's names, and a typed name can be personal data the privacy page does not declare. Everywhere else the site
names people by three-letter initials under MaffsInitials (schools/assets/firebase-leaderboard.js:
normaliseInitials, letters A-Z upper-cased; isBlocked, the blocked list).

WHAT IS A NAME BOX. An <input> (in a page's HTML or in markup a script writes) whose type is text, search or absent,
and whose placeholder, aria-label, id or label (<label for=id>, or a <label> just before it with no other input
between) names a person's name: placeholder/aria-label/label text with the word name, names, nickname or initials;
an id containing name, initial or nick, or starting ini. A script that sets a placeholder or aria-label naming a name
(`.placeholder = '...'`, `setAttribute('aria-label', '...')`) counts too: it is held to rule 2.

THE RULES, for each name box:
  1. it is limited to three characters (maxlength="3");
  2. its file calls MaffsInitials' two functions, normaliseInitials( and isBlocked( (or MaffsProgress's validate(,
     schools/assets/progress.js, which calls both);
  3. every read of its value by id (getElementById('<id>').value, $('<id>').value, querySelector('#<id>').value,
     never an assignment to it) is the argument of normaliseInitials(, validate(, or a function in the same file whose
     body calls both normaliseInitials( and isBlocked(. A raw read written straight to storage fails here.

The pop-up's own three one-letter boxes (class mfg-ini-char, no name in placeholder, aria-label or id) are not name
boxes by this test: they are the shared rule itself.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import plant_common as pc  # noqa: E402

# The published site: every .html and .js outside these.
SKIP_DIRS = {'.git', '.github', 'docs', 'scripts', 'tools', 'node_modules', 'tests', 'test', 'firebase', '__pycache__'}

INPUT = re.compile(r'<input\b([^>]*)>', re.I | re.S)
ATTR = r'''\b%s\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>"']+))'''
LABEL_FOR = re.compile(r'''<label\b[^>]*\bfor\s*=\s*["']([^"']+)["'][^>]*>(.*?)</label>''', re.I | re.S)
LABEL_ANY = re.compile(r'<label\b[^>]*>(.*?)</label>', re.I | re.S)
NAME_WORD = re.compile(r'\b(names?|nickname|initials)\b', re.I)
NAME_ID = re.compile(r'(name|initial|nick|^ini)', re.I)
JS_LABEL_SET = re.compile(
    r'''(?:\.(?:placeholder|ariaLabel)\s*=\s*|setAttribute\(\s*['"](?:placeholder|aria-label)['"]\s*,\s*)'''
    r'''(['"`])([^'"`]*)\1''')
TEXT_TYPES = {'', 'text', 'search'}


def attr(tag, name):
    m = re.search(ATTR % re.escape(name), tag, re.I)
    if not m:
        return None
    return next(g for g in m.groups() if g is not None)


def strip_tags(s):
    return re.sub(r'<[^>]*>', ' ', s)


def body_of(src, fname):
    """The text of function fname's body in src (function f(...){...}, f = function(...){...} or f = (...) => {...}),
    found by brace matching; None if it is not defined here."""
    pats = [r'\bfunction\s+%s\s*\([^)]*\)\s*\{' % re.escape(fname),
            r'\b%s\s*=\s*function\s*\([^)]*\)\s*\{' % re.escape(fname),
            r'\b%s\s*=\s*\([^)]*\)\s*=>\s*\{' % re.escape(fname)]
    for p in pats:
        m = re.search(p, src)
        if not m:
            continue
        i, depth = m.end(), 1
        while i < len(src) and depth:
            depth += {'{': 1, '}': -1}.get(src[i], 0)
            i += 1
        return src[m.end():i]
    return None


def calls_rule(text):
    """Does this text call MaffsInitials' two functions, or MaffsProgress's validate (which calls both)?"""
    both = 'normaliseInitials(' in text and 'isBlocked(' in text
    progress = 'MaffsProgress' in text and re.search(r'\.validate\(', text) is not None
    return both or progress


def name_boxes(src):
    """[(id or None, tag, why)] for every name box in src."""
    out = []
    labels = {m.group(1): strip_tags(m.group(2)) for m in LABEL_FOR.finditer(src)}
    for m in INPUT.finditer(src):
        tag = m.group(1)
        typ = (attr(tag, 'type') or '').strip().lower()
        if typ not in TEXT_TYPES:
            continue
        iid = attr(tag, 'id')
        why = []
        for a in ('placeholder', 'aria-label'):
            v = attr(tag, a)
            if v and NAME_WORD.search(v):
                why.append('%s "%s"' % (a, v))
        if iid and NAME_ID.search(iid):
            why.append('id "%s"' % iid)
        if iid and iid in labels and NAME_WORD.search(labels[iid]):
            why.append('label "%s"' % labels[iid].strip())
        before = src[max(0, m.start() - 300):m.start()]
        lab = list(LABEL_ANY.finditer(before))
        if lab and not (iid and iid in labels) and '<input' not in before[lab[-1].end():].lower() and NAME_WORD.search(strip_tags(lab[-1].group(1))):
            why.append('label "%s"' % strip_tags(lab[-1].group(1)).strip())
        if why:
            out.append((iid, tag, '; '.join(why)))
    return out


def raw_reads(src, iid):
    """Each read of the box's value by id that is not passed through the shared rule: [(line number, line)]."""
    q = re.escape(iid)
    read = re.compile(r'''(?:getElementById\(\s*['"]%s['"]\s*\)|\$\(\s*['"]#?%s['"]\s*\)|querySelector\(\s*['"]#%s['"]\s*\))'''
                      r'''\.value\b(?!\s*=[^=])''' % (q, q, q))
    bad = []
    for m in read.finditer(src):
        ok = False
        call = re.search(r'([A-Za-z_$][\w$]*)\(\s*(?:document\.)?$', src[max(0, m.start() - 80):m.start()])
        if call:
            f = call.group(1)
            if f in ('normaliseInitials', 'validate'):
                ok = True
            else:
                b = body_of(src, f)
                ok = b is not None and 'normaliseInitials(' in b and 'isBlocked(' in b
        if not ok:
            ln = src.count('\n', 0, m.start()) + 1
            bad.append((ln, src.splitlines()[ln - 1].strip()[:140]))
    return bad


def check_source(rel, src):
    """(errors, notes) for one file's text."""
    errors, notes = [], []
    boxes = name_boxes(src)
    for iid, tag, why in boxes:
        where = '%s: name box %s (%s)' % (rel, '#' + iid if iid else '(no id)', why)
        if (attr(tag, 'maxlength') or '').strip() != '3':
            errors.append('%s is not limited to three characters (maxlength=%s); use initials under MaffsInitials'
                          % (where, attr(tag, 'maxlength')))
        if not calls_rule(src):
            errors.append('%s: the file does not check it with MaffsInitials.normaliseInitials and isBlocked' % where)
        if iid:
            for ln, line in raw_reads(src, iid):
                errors.append('%s:%d reads #%s raw, not through MaffsInitials (normaliseInitials and isBlocked): %s'
                              % (rel, ln, iid, line))
        notes.append(where)
    for m in JS_LABEL_SET.finditer(src):
        if NAME_WORD.search(m.group(2)) and not calls_rule(src):
            ln = src.count('\n', 0, m.start()) + 1
            errors.append('%s:%d sets a name box\'s label "%s" in script, and the file does not check it with '
                          'MaffsInitials.normaliseInitials and isBlocked' % (rel, ln, m.group(2)))
    return errors, notes


def files(root):
    for d, dirs, fs in os.walk(root):
        rel_d = os.path.relpath(d, root)
        dirs[:] = sorted(x for x in dirs if not (rel_d == '.' and x in SKIP_DIRS) and x not in ('.git', 'node_modules'))
        for f in sorted(fs):
            if f.endswith(('.html', '.js')):
                p = os.path.join(d, f)
                yield os.path.relpath(p, root).replace(os.sep, '/'), p


def scan(root):
    errors, notes = [], []
    for rel, p in files(root):
        with open(p, encoding='utf-8', errors='replace') as fh:
            e, n = check_source(rel, fh.read())
        errors += e
        notes += n
    return errors, notes


def read(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as fh:
        return fh.read()


def selftest():
    ok = True

    def case(name, rel, src, expect_err):
        nonlocal ok
        errs, _ = check_source(rel, src)
        got = bool(errs)
        print('  %-66s %s' % (name, 'ok' if got == expect_err else 'WRONG (%s)' % (errs or 'nothing found')))
        ok = ok and got == expect_err

    rule = ("<script>function chk(r){var MI=window.MaffsInitials;var i=MI.normaliseInitials(r);"
            "if(MI.isBlocked(i))return '';return i;}</script>")
    good = '<input id="lbname" type="text" maxlength="3" placeholder="Your initials">' + rule + \
           "<script>var n=chk(document.getElementById('lbname').value);</script>"
    case('an initials box under the rule passes', 'g.html', good, False)
    case('a name box with maxlength 20 fails', 'g.html', good.replace('maxlength="3"', 'maxlength="20"'), True)
    case('a name box with no maxlength fails', 'g.html', good.replace(' maxlength="3"', ''), True)
    case('a box named only by its <label for> fails at maxlength 20', 'g.html',
         '<label for="who">Your name</label><input id="who" maxlength="20">' + rule, True)
    case('a box named only by a preceding <label> fails at maxlength 20', 'g.html',
         '<label>Your name for the list</label>\n<input id="x1" maxlength="20">' + rule, True)
    case('a raw read written to storage fails', 'g.html',
         good + "<script>localStorage.setItem('k',document.getElementById('lbname').value);</script>", True)
    case('an assignment to the value is not a read', 'g.html',
         good + "<script>document.getElementById('lbname').value='';</script>", False)
    case('a script-set placeholder naming a name, no rule, fails', 'g.js',
         "var i=document.createElement('input');i.placeholder='Your name';", True)
    case('an answer box is not a name box', 'g.html',
         '<input id="answerInput" type="text" placeholder="?" aria-label="Your answer">', False)
    case('a number input is not a name box', 'g.html', '<input id="nameNum" type="number">', False)
    case('MaffsProgress.validate counts as the rule', 'g.html',
         '<input id="iniInput" maxlength="3">'
         "<script>var P=window.MaffsProgress;var v=P.validate($('iniInput').value);"
         "var n=window.MaffsInitials.normaliseInitials('x');</script>", False)

    print('  plants on the real pages:')
    plants = [
        ('PLANT: a maxlength 20 name box restored (equatle)', 'games/equatle/index.html',
         'maxlength="3" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="Your initials"',
         'maxlength="20" placeholder="Your name…"'),
        ('PLANT: an initials box that skips isBlocked (prime-or-composite)', 'games/prime-or-composite/index.html',
         "  if(MI.isBlocked(ini)) return {ok:false,msg:'Those initials are not allowed.'};\n", ''),
        ('PLANT: a name key written without MaffsInitials (52dle)', 'games/52dle/index.html',
         "    var v = iniCheck($('nameIn').value);\n",
         "    var v = { ok: true, ini: $('nameIn').value.trim() };\n"),
    ]
    for name, rel, old, new in plants:
        src = read(rel)
        e0, _ = check_source(rel, src)
        if e0:
            print('  %-66s WRONG (the unplanted page already fails: %s)' % (name, e0))
            ok = False
            continue
        try:
            planted = pc.apply_plant(src, old, new, name=name)
        except pc.StalePlant as exc:
            print('  %-66s %s' % (name, exc))
            ok = False
            continue
        errs, _ = check_source(rel, planted)
        caught = pc.is_caught(errs)
        print('  %-66s %s' % (name, 'caught: ' + errs[0][:110] if caught else 'NOT CAUGHT'))
        ok = ok and caught
    return ok


# --pages: the stored-name clean-up and the boxes, in Chromium. Today's keys are worked out here, in the browser's own
# clock, by this script's code, never the page's: Equatle and Prime or Composite key by the device's local date with a
# 0-based month (eq_lb_2026_10_28), 52-dle by the UK date per level (52dle_list_ks3_2026-11-28).
TODAY_JS = """() => {
  const d = new Date(), local = d.getFullYear() + '_' + d.getMonth() + '_' + d.getDate();
  const o = {};
  new Intl.DateTimeFormat('en-GB', {timeZone: 'Europe/London', year: 'numeric', month: '2-digit', day: '2-digit'})
    .formatToParts(d).forEach(p => { o[p.type] = p.value; });
  return {local, uk: o.year + '-' + o.month + '-' + o.day};
}"""
LONG = 'Alexandra Whitworth X'          # 21 characters typed into the old 20-character box: 20 kept
BYSTANDERS = {'eq_stats': '{"played":3}', 'poc_stats': '{"x":1}', '52dle_daily_ks3': '{"n":5}',
              'mfg_progress_v1::six-sevens-bruv::ABC': '{"v":1}', 'mfg_accessible': 'false',
              'eqx_lb_2020_0_1': '[]'}


def page_cases(today):
    loc, uk = today['local'], today['uk']
    return [
        {'slug': 'equatle', 'field': 'n', 'score': 'g', 'box': 'lbname',
         'today': ['eq_lb_' + loc], 'past': ['eq_lb_2026_9_1', 'eq_lb_2025_11_31'],
         'others': ['poc_lb_' + loc, '52dle_list_ks3_' + uk],
         'ready': 'typeof submitLB === "function" && typeof G !== "undefined" && !!G',
         'submit': "() => { G.status = 'won'; G.t1 = G.t0 || Date.now(); submitLB(); }",
         'message': "() => document.getElementById('toast').textContent"},
        {'slug': 'prime-or-composite', 'field': 'name', 'score': 'sc', 'box': 'name-input',
         'today': ['poc_lb_' + loc], 'past': ['poc_lb_2026_9_1', 'poc_lb_2025_11_31'],
         'others': ['eq_lb_' + loc, '52dle_list_gcse_' + uk],
         'ready': 'typeof submitToLB === "function"',
         'submit': "() => { score = 0; correct = 0; questions = questions || [1]; submitToLB(); }",
         'message': "() => document.getElementById('name-err').textContent"},
        {'slug': '52dle', 'field': 'name', 'score': 'score', 'box': 'nameIn',
         'today': ['52dle_list_ks3_' + uk, '52dle_list_gcse_' + uk],
         'past': ['52dle_list_ks3_2026-10-01', '52dle_list_gcse_2025-12-31'],
         'others': ['eq_lb_' + loc, 'poc_lb_' + loc],
         'ready': 'typeof window.D52 === "object"',
         'submit': "() => document.getElementById('saveBtn').click()",
         'message': "() => document.getElementById('nameErr').textContent"},
    ]


def seeded(c):
    """The storage a page loads onto: today's list with a long name, initials, the anonymous default and an earlier
    ---; past days' lists; the other two games' lists; keys that are not lists at all."""
    f, sc = c['field'], c['score']
    entry = lambda name, score: {f: name, sc: score}
    store = dict(BYSTANDERS)
    for k in c['today']:
        store[k] = [entry(LONG[:20], 91), entry('ABC', 50), entry('Anonymous', 40), entry('---', 30), entry('ASS', 20)]
    for k in c['past'] + c['others']:
        store[k] = [entry(LONG[:20], 77)]
    return {k: v if isinstance(v, str) else __import__('json').dumps(v) for k, v in store.items()}


def pages(fails):
    import json
    from playwright.sync_api import sync_playwright
    import bank_common as bc
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for c0 in range(3):
                ctx = browser.new_context(viewport={'width': 390, 'height': 844})
                ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
                ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
                page = ctx.new_page()
                errors = []
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.goto(base + '/privacy/', wait_until='load', timeout=20000)
                c = page_cases(page.evaluate(TODAY_JS))[c0]
                tag = c['slug']
                store = seeded(c)
                page.evaluate("s => { localStorage.clear(); for (const k in s) localStorage.setItem(k, s[k]); }", store)
                page.goto(base + '/games/%s/?cb=names' % tag, wait_until='load', timeout=20000)
                page.wait_for_function(c['ready'], timeout=15000)
                after = page.evaluate("() => { const o = {}; for (let i = 0; i < localStorage.length; i++) {"
                                      " const k = localStorage.key(i); o[k] = localStorage.getItem(k); } return o; }")
                for k in c['past']:
                    if k in after:
                        fails.append('%s: past day\'s list %s was not removed' % (tag, k))
                for k in c['others'] + list(BYSTANDERS):
                    if after.get(k) != store[k]:
                        fails.append('%s: touched a key that is not its own today\'s list: %s' % (tag, k))
                want = [('---', 91), ('ABC', 50), ('Anonymous', 40), ('---', 30), ('---', 20)]
                for k in c['today']:
                    try:
                        got = [(e[c['field']], e[c['score']]) for e in json.loads(after.get(k) or 'null')]
                    except (TypeError, ValueError, KeyError) as exc:
                        fails.append('%s: today\'s list %s unreadable after load (%s)' % (tag, k, exc))
                        continue
                    if got != want:
                        fails.append('%s: today\'s list %s after load is %r, want %r' % (tag, k, got, want))
                shown = page.evaluate("() => document.body.innerText")
                if LONG[:20] in shown:
                    fails.append('%s: the stored 20-character name is still on screen' % tag)
                # The box: three characters, letters only, initials under the shared rule.
                box = '#' + c['box']
                attrs = page.evaluate("b => { const e = document.querySelector(b); return [e.maxLength,"
                                      " e.getAttribute('autocapitalize'), e.placeholder]; }", box)
                if attrs != [3, 'characters', 'Your initials']:
                    fails.append('%s: the box is %r, want maxlength 3, autocapitalize characters, "Your initials"'
                                 % (tag, attrs))
                if tag == '52dle':
                    # Play today's number so the list is the real one: the daily, the right guess, Next.
                    page.evaluate("() => { D52.ui.start('daily'); D52.ui.answer(true); }")
                    page.wait_for_function("() => D52.ui.state() !== 'asking'", timeout=5000)
                    page.evaluate("() => D52.ui.next()")
                    page.wait_for_function("() => !document.getElementById('dailyList').hidden", timeout=5000)
                    after_play = page.evaluate("() => document.getElementById('nameIn').value")
                    if after_play != '':
                        fails.append('52dle: the box is not empty before the first save (%r)' % after_play)
                if tag == 'prime-or-composite':
                    page.evaluate("() => document.getElementById('modal').classList.remove('hidden')")
                page.fill(box, 'ass')
                if page.input_value(box) != 'ASS':
                    fails.append('%s: typed "ass" shows %r, want ASS' % (tag, page.input_value(box)))
                page.evaluate(c['submit'])
                msg = page.evaluate(c['message'])
                if msg != 'Those initials are not allowed.':
                    fails.append('%s: a blocked combination gave %r, not the pop-up\'s message' % (tag, msg))
                page.fill(box, '')
                page.type(box, LONG)
                if page.input_value(box) != 'ALE':
                    fails.append('%s: typed %r shows %r, want ALE' % (tag, LONG, page.input_value(box)))
                page.evaluate(c['submit'])
                saved = page.evaluate("() => localStorage.getItem('mfg_initials')")
                if saved != 'ALE':
                    fails.append('%s: mfg_initials after a save is %r, want ALE' % (tag, saved))
                lists = page.evaluate("ks => ks.map(k => localStorage.getItem(k))", c['today'])
                if not any(l and '"ALE"' in l for l in lists):
                    fails.append('%s: ALE is not in today\'s list after a save (%r)' % (tag, lists))
                if any(l and LONG[:4] in l for l in lists):
                    fails.append('%s: a name reached today\'s list (%r)' % (tag, lists))
                # Saved initials pre-fill the box on the next load.
                page.goto(base + '/games/%s/?cb=names2' % tag, wait_until='load', timeout=20000)
                page.wait_for_function(c['ready'], timeout=15000)
                if page.input_value(box) != 'ALE':
                    fails.append('%s: saved initials ALE are not pre-filled (%r)' % (tag, page.input_value(box)))
                for e in errors:
                    fails.append('%s: page error: %s' % (tag, e))
                print('  %-20s %s' % (tag, 'checked'))
                ctx.close()
            browser.close()
    finally:
        proc.terminate()
        proc.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--report', action='store_true')
    ap.add_argument('--pages', action='store_true')
    a = ap.parse_args()
    if a.pages:
        fails = []
        print('pages (Chromium):')
        pages(fails)
        for f in fails:
            print('FAIL: ' + f)
        if fails:
            return 1
        print('PASS: stored names cleared and every box takes initials only, on all three pages')
        return 0
    if not (a.check or a.selftest or a.report):
        a.check = True
    status = 0
    if a.selftest:
        print('self-test:')
        if not selftest():
            print('FAIL: a planted fault was not caught')
            return 1
        print('PASS: planted faults caught')
    if a.check or a.report:
        errors, notes = scan(ROOT)
        if a.report:
            for n in notes:
                print('  name box: ' + n)
        for e in errors:
            print('FAIL: ' + e)
        if errors:
            status = 1
        else:
            print('PASS: %d name box(es) on the site, every one three-letter initials under MaffsInitials' % len(notes))
    return status


if __name__ == '__main__':
    sys.exit(main())
