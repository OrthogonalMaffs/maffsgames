#!/usr/bin/env python3
"""Does any game page open right-answer feedback with "Yes", in any form?

    python scripts/check-right-opener.py               # CI: every games/*/index.html
    python scripts/check-right-opener.py --selftest    # CI: the snippets and plants below, each judged

A right answer's feedback opens with "Correct." (Jon, 3 Dec 2026; contract CORRECT-OPENER). Six games built from one
feedback pattern opened it with "Yes.", which contradicts every right answer that is "No": As You Can See's right
answer to "Is this reliable?" read "Yes. No, it is not reliable". The word was copied from page to page, so this
check reads every game page, not a list of them.

What it reads. A page's feedback is built in its own script, so the check cannot play it; it reads the source for text
that OPENS with "Yes" as a whole word, in any case ("Yes.", "Yes!", "Yes,", "yes " and "Yes" alone; not "Yesterday"):
  (a) the start of an element's text: `>Yes`, white space allowed between (so `<div class="fb-line">Yes! ` inside a
      script string, and the same in plain markup);
  (b) the start of a string: 'Yes. ', "Yes, " or `Yes` (the opener kept in a string of its own and joined on).
Where either is within NEAR characters of `fb-line` or `fb done` (the classes the feedback is built with) it is a
right-answer opener and fails, whatever follows the word (contract YES-OPENER-WIDEN, Jon 3 Dec 2026: "Yes!", "Yes," or
"Yes " contradicts a "No" answer as "Yes." does). Further away the check cannot tell a right answer's line from other
text. There "Yes." fails too and asks for one of two things: "Correct." if it is right-answer feedback, or an entry in
ALLOW with its reason if it is not. Every other form is left alone there: on main 9ba8d8c (3 Dec) it opens 143 strings
on 24 pages, answer options and table headings ("Yes — all on y = x + 1", "Yes, exactly 1", "Yes (n = 7)") and Some
Thingies' praise "Yes!" (a counting game: its answers are numbers, never yes or no).

Left alone: a "Yes" that does not open the text ("Correct. Yes, both are even."), a word that only starts with it
("Yesterday"), a "Yes" in any form but "Yes." away from the feedback classes, and a line that is only a // comment
(never shown).

ALLOW is short and shrink-only in spirit: an entry whose text is no longer on its page fails as stale.

Stdlib only; under a second. The self-test judges each snippet (caught, allowed, left alone), then plants "Yes." back
in every clean snippet and in each of the six pages' own lines, and each wider form ("Yes!", "Yes,", "yes ", "Yes"
alone) into a clean snippet and into It's on Sale!'s right-answer line, through scripts/plant_common.py.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import plant_common as pc  # noqa: E402

# (slug, text on the line, why it is not right-answer feedback)
ALLOW = [
    ('prime-or-composite', '<div class="number-hint" id="number-hint">Yes. That 6 7.',
     'a hint shown with the number 67 before it is answered, not feedback on an answer'),
    ('bigger-bit', "'Yes. You can cut the next cake.'",
     "one of Colin's six right-answer lines, Jon's own wording (BIGGER-BIT-FIXES item 5, 'word for word'; his lines are never reworded); "
     "this is the one right-answer line that opens with Yes, kept by Jon's wording until Project Claude rules (decisions.md, 29 Dec)"),
]

# Text that opens with "Yes" as a whole word, any case: after a tag's ">" (white space allowed), or at the start of a
# string. A quote with a backslash before it is inside another string (\"Yes.\"), so it does not open one. Group 2 is
# the full stop, when there is one ("Yes." is judged anywhere; the other forms only near the feedback classes).
OPENER = re.compile(r'''(?:>\s*|(?<!\\)['"`])(yes\b(\.)?)''', re.I)
FEEDBACK = re.compile(r'fb-line|fb done')
NEAR = 240


def check(src, slug, allow=ALLOW):
    """[(line number, message)] for the page `src` of games/<slug>/index.html."""
    out = []
    lines = src.split('\n')
    mine = [a for a in allow if a[0] == slug]
    used = set()
    for m in OPENER.finditer(src):
        at = m.start(1)
        n = src.count('\n', 0, at) + 1
        line = lines[n - 1]
        if line.lstrip().startswith('//'):
            continue
        hit = [i for i, a in enumerate(mine) if a[1] in line]
        if hit:
            used.update(hit)
            continue
        shown = ' '.join(line.split())
        shown = shown[:110] + ('...' if len(shown) > 110 else '')
        nxt = src[m.end(1):m.end(1) + 1]
        form = m.group(1) + (nxt if nxt in '!,?' and nxt else '')
        if FEEDBACK.search(src[max(0, at - NEAR):at + NEAR]):
            out.append((n, 'right-answer feedback opens with "%s"; it opens with "Correct.": %s' % (form, shown)))
        elif not m.group(2):
            continue                                      # "Yes" without a full stop, away from feedback: an option
        else:
            out.append((n, 'text opens with "Yes."; if it is feedback on a right answer it opens with "Correct.", if it '
                           'is not, add it to ALLOW in scripts/check-right-opener.py with the reason: %s' % shown))
    for i, a in enumerate(mine):
        if i not in used:
            out.append((0, 'stale ALLOW entry (its text is no longer on the page; remove it): %r' % a[1]))
    return out


def pages():
    return sorted(glob.glob(os.path.join(ROOT, 'games', '*', 'index.html')))


def slug_of(path):
    return os.path.basename(os.path.dirname(path))


# ---------------------------------------------------------------- self-test
# (what, slug, source, the number of faults expected[, (old, new): the plant for a snippet with no opener to change])
SNIPPETS = [
    ('caught: the six games\' pattern', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Yes. ' + renderLine(Q.why) + '</div>';\n", 1),
    ('caught: the opener alone in its element', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Yes.</div>' + workedHtml(Q.worked) + '</div>';\n", 1),
    ('caught: the opener in a string of its own', 'a',
     "var line = 'Yes. ' + renderLine(Q.why);\nfb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">' + line + '</div></div>';\n", 1),
    ('caught: double quotes, joined into fb done', 'a',
     'fb.innerHTML = "<div class=\'fb done\'>" + "Yes. " + why + "</div>";\n', 1),
    ('caught: plain markup, the text on its own line', 'a',
     '<div class="fb-line">\n  Yes. That is right.\n</div>\n', 1),
    ('caught: a string far from any feedback class (not on ALLOW)', 'a',
     "var OPENERS = { right: 'Yes. ', wrong: 'Not quite. ' };\n" + '// filler\n' * 40, 1),
    # the wider forms (contract YES-OPENER-WIDEN): each opener caught in feedback; the 5th item mends it
    ('caught: "Yes!" opens the feedback', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Yes! ' + renderLine(Q.why) + '</div>';\n", 1, ('Yes! ', 'Correct. ')),
    ('caught: "Yes," opens the feedback', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Yes, ' + renderLine(Q.why) + '</div>';\n", 1, ('Yes, ', 'Correct. ')),
    ('caught: "yes " in lower case, in a string of its own', 'a',
     "var line = 'yes ' + renderLine(Q.why);\nfb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">' + line + '</div></div>';\n", 1,
     ("'yes '", "'Correct. '")),
    ('caught: "Yes" alone in its element', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Yes</div>' + workedHtml(Q.worked) + '</div>';\n", 1, ('>Yes<', '>Correct.<')),
    ('left alone: "Yesterday" opening the feedback', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Yesterday it cost more. ' + renderLine(Q.why) + '</div>';\n", 0,
     ('>Yesterday', '>Yes! Yesterday')),
    ('left alone: a "yes" later in the feedback line', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Correct. The answer is yes, both are even.</div>';\n", 0),
    ('allowed: the hint on ALLOW', 'prime-or-composite',
     '    <div class="number-hint" id="number-hint">Yes. That 6 7. But here\'s the thing —</div>\n', 0),
    ('left alone: Correct., then the why', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Correct. ' + renderLine(Q.why) + '</div>';\n", 0),
    ('left alone: Correct. alone in its element', 'a',
     "fb.innerHTML = '<div class=\"fb done\"><div class=\"fb-line\">Correct.</div>' + workedHtml(Q.worked) + '</div>';\n", 0),
    ('left alone: a Yes inside the reason, not at the start', 'a',
     "fb.innerHTML = '<div class=\"fb-line\">Correct. Is it fair? Yes. Each side is as likely as any other.</div>';\n", 0),
    ('left alone: options and table headings that say Yes', 'a',
     "opts:['Yes — all on y = x + 1','No'], cols:[\"Yes\",\"No\"], d:['Yes','Yes, r is close to 1','Yes (n = 7)']\n", 0,
     ("opts:['Yes — all on", "opts:['Yes. All on")),
    ('left alone: a quoted Yes. inside a string', 'a',
     "why: 'The answer to \\\"Is it reliable?\\\" is not \\\"Yes.\\\" here.'\n", 0,
     ("why: 'The answer", "why: 'Yes. The answer")),
    ('left alone: a comment line', 'a',
     "      // \"Yes.\" was the old opener; see check-right-opener.py\n", 0,
     ('      // ', '      var was = ')),
]
# The six pages' own right-answer lines (contract CORRECT-OPENER): "Yes." put back in each must fail the real page.
REAL = [
    ('as-you-can-see', '<div class="fb-line">Correct. \' + renderLine(Q.why)'),
    ('bracket-factor', '<div class="fb-line">Correct. \' + renderLine(line)'),
    ('its-on-sale', '<div class="fb-line">Correct. \' + renderLine(Q.why)'),
    ('maffs-it-then-plot-it-bruv', '<div class="fb-line">Correct.</div>'),
    ('possibly-maybe', '<div class="fb-line">Correct. \' + (eo.tex'),
    ('who-ate-all-the-pies', '<div class="fb-line">Correct. \' + renderLine(Q.why'),
    ('y-so-steep', '<div class="fb-line">Correct.</div>'),
]


def selftest():
    ok = True

    def say(what, good, note):
        nonlocal ok
        ok = ok and good
        print('  self-test %-62s %s' % (what, note if good else '*** %s ***' % note))

    for what, slug, src, want in [s[:4] for s in SNIPPETS]:
        got = check(src, slug)
        say(what, len(got) == want,
            ('%d fault%s%s' % (len(got), '' if len(got) == 1 else 's', (': ' + got[0][1][:70]) if got else ''))
            if len(got) == want else 'expected %d, found %d: %s' % (want, len(got), [g[1][:60] for g in got]))
    # a plant per snippet
    for snippet in SNIPPETS:
        what, slug, src, want = snippet[:4]
        name = 'plant in "%s"' % what
        try:
            if what.startswith('allowed'):
                got = check(src, slug, allow=[])
                say(name + ': off ALLOW', pc.is_caught(got), 'caught' if got else 'MISSED')
                got = check(src.replace('Yes. That 6 7.', 'Sixty-seven.'), slug)
                say(name + ': its text gone', pc.is_caught([g for g in got if 'stale ALLOW' in g[1]]),
                    'caught as stale' if got else 'MISSED')
            elif want:                                            # a caught snippet: mended, it must pass
                old, new = snippet[4] if len(snippet) > 4 else ('Yes.', 'Correct.')
                got = check(pc.apply_plant(src, old, new, name=name), slug)
                say(name + ': mended', not got, 'passes' if not got else 'STILL FAILS: %s' % got[0][1][:60])
            elif 'Correct.' in src:
                planted = pc.apply_re_plant(src, r'(?<=[>\'"])Correct\.', 'Yes.', name=name)
                got = check(planted, slug)
                say(name + ': Yes. put back', pc.is_caught(got), 'caught' if got else 'MISSED')
            else:                                                 # no opener to change: its own plant puts a Yes. at a start
                got = check(pc.apply_plant(src, snippet[4][0], snippet[4][1], name=name), slug)
                say(name + ': a Yes. at the start', pc.is_caught(got), 'caught' if got else 'MISSED')
        except pc.StalePlant as e:
            ok = False
            print('  %s' % e)
    # the wider forms planted (contract YES-OPENER-WIDEN): into a clean snippet, and into It's on Sale!'s own line
    clean = [s[2] for s in SNIPPETS if s[0] == 'left alone: Correct., then the why'][0]
    alone = [s[2] for s in SNIPPETS if s[0] == 'left alone: Correct. alone in its element'][0]
    sale = open(os.path.join(ROOT, 'games', 'its-on-sale', 'index.html'), encoding='utf-8').read()
    for form, src, old, new in [('Yes!', clean, '>Correct. ', '>Yes! '), ('Yes,', clean, '>Correct. ', '>Yes, '),
                                ('yes ', clean, '>Correct. ', '>yes '), ('Yes alone', alone, '>Correct.<', '>Yes<'),
                                ('Yes! on games/its-on-sale', sale, '<div class="fb-line">Correct. ', '<div class="fb-line">Yes! '),
                                ('Yes, on games/its-on-sale', sale, '<div class="fb-line">Correct. ', '<div class="fb-line">Yes, '),
                                ('yes on games/its-on-sale', sale, '<div class="fb-line">Correct. ', '<div class="fb-line">yes ')]:
        name = 'plant: "%s" opens the feedback' % form
        try:
            got = check(pc.apply_plant(src, old, new, name=name), 'its-on-sale' if 'its-on-sale' in form else 'a')
            hit = [g for g in got if 'right-answer feedback opens with' in g[1]]
            say(name, pc.is_caught(hit), ('caught: ' + hit[0][1][:60]) if hit else 'MISSED')
        except pc.StalePlant as e:
            ok = False
            print('  %s' % e)
    # the real pages
    for slug, old in REAL:
        name = 'plant on games/%s: Yes. put back' % slug
        try:
            src = open(os.path.join(ROOT, 'games', slug, 'index.html'), encoding='utf-8').read()
            got = check(pc.apply_plant(src, old, old.replace('Correct.', 'Yes.'), name=name), slug)
            hit = [g for g in got if 'right-answer feedback opens with "Yes."' in g[1]]
            say(name, pc.is_caught(hit), ('caught at line %d' % hit[0][0]) if hit else 'MISSED')
        except pc.StalePlant as e:
            ok = False
            print('  %s' % e)
    print('PASS' if ok else 'FAILED')
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    if args.selftest:
        return selftest()
    faults = []
    paths = pages()
    for path in paths:
        slug = slug_of(path)
        rel = 'games/%s/index.html' % slug
        for n, msg in check(open(path, encoding='utf-8').read(), slug):
            faults.append('%s%s: %s' % (rel, ':%d' % n if n else '', msg))
    have = {slug_of(p) for p in paths}
    for a in ALLOW:
        if a[0] not in have:
            faults.append('stale ALLOW entry: there is no games/%s/index.html' % a[0])
    print('%d game pages read; %d allowed (%s)' % (len(paths), len(ALLOW), '; '.join('%s: %s' % (a[0], a[2]) for a in ALLOW)))
    for f in faults:
        print('FAIL  ' + f)
    print('FAILED' if faults else 'PASS')
    return 1 if faults else 0


if __name__ == '__main__':
    sys.exit(main())
