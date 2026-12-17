#!/usr/bin/env python3
# ci-line: Fraction input (a typed fraction is the shared stacked MaffsFractionInput, never a page's own boxes; planted faults) | --selftest && --check
# ci-deps: games/ the-6-ps/ schools/assets/fraction-input.js
# ci-deps: per-page
"""FRACTION-STACK (contract, 3 Nov 2026; canon 7.6.1): every fraction on screen is stacked, never 1/3, and a typed fraction answer
is the shared stacked input, MaffsFractionInput (schools/assets/fraction-input.js), never boxes a page builds for itself.

For every page under games/ and the-6-ps/ this check reads the page's own source (no browser) and fails a page that:
  - builds fraction boxes of its own: it has inputs, and either a label of its own naming a part of the fraction (a quoted string
    that STARTS "Top number", "Bottom number", "Top of the fraction", "Bottom of the fraction", "Numerator" or "Denominator", the
    way such boxes are labelled), or a separator element ("/", the fraction slash or a division sign) between two inputs; or
  - calls MaffsFractionInput without loading fraction-input.js.
The shared input's own labels live in fraction-input.js, so a page that uses it carries none of them. Prose is not read as a
label: a sentence that only mentions a numerator does not start with the word, and a stage name such as "Stage 1 · Same bottom
number" does not start with it either.

It warned first (canon 7.8.4) through a shrink-only list of the pages not yet moved, seeded 3 Nov 2026 with the-6-ps and
how-many-parts; the list emptied with HOW-MANY-PARTS-FRACTION (#1017, 9 Dec 2026) and was deleted with its warn code (contract
WARN-LISTS, 9 Dec 2026). Every page now fails outright.

  python scripts/check-fraction-input.py --check      the pages
  python scripts/check-fraction-input.py --selftest   planted faults: own side-by-side boxes fail; and the cases around them
"""
import argparse
from pathlib import Path
import re
import sys

import plant_common as pc

ROOT = Path(__file__).resolve().parent.parent
SCOPES = ('games', 'the-6-ps')

INPUT = re.compile(r"""<input\b|createElement\(\s*['"]input['"]\s*\)""", re.I)
# A label of the page's own for a part of a fraction: a quoted string that starts with the part's name.
LABEL = re.compile(r"""(['"])\s*((?:top|bottom)\s+(?:number|of\s+the\s+fraction)\b|numerator\b|denominator\b)[^'"\n]{0,60}\1""", re.I)
# JavaScript that builds markup in pieces ('...<input>' + '<span>/</span>...') is read joined.
JOIN = re.compile(r"""['"]\s*\+\s*['"]""")
SEP = re.compile(r"""<input\b[^>]*>(?:\s*</[a-z]+>)*\s*<(span|div|b|i|em|strong)\b[^>]*>\s*(?:/|&#47;|&#x2f;|&frasl;|⁄|÷|&divide;)\s*</\1>"""
                 r"""(?:\s*<[a-z]+\b[^>]*>)*\s*<input\b""", re.I)
LOADS = re.compile(r"""<script\b[^>]*\bsrc=["'][^"']*fraction-input\.js["']""", re.I)


def own_boxes(src):
    """What marks the page as building its own fraction boxes: (labels, separators). Both empty when it does not."""
    if not INPUT.search(src):
        return [], 0
    flat = JOIN.sub('', src)
    labels = sorted({m.group(0)[1:-1].strip() for m in LABEL.finditer(flat)})
    return labels, len(SEP.findall(flat))


def analyse(pages):
    """pages: {path: source}. Returns (errors, pages using the shared input)."""
    errors, shared = [], 0
    for path in sorted(pages):
        src = pages[path]
        labels, seps = own_boxes(src)
        uses = 'MaffsFractionInput' in src
        if uses:
            shared += 1
            if not LOADS.search(src):
                errors.append('%s: calls MaffsFractionInput but does not load fraction-input.js' % path)
        if labels or seps:
            what = '; '.join(filter(None, ['its own labels %s' % labels if labels else '',
                                           '%d separator(s) between two inputs' % seps if seps else '']))
            errors.append('%s: builds its own fraction boxes (%s): use MaffsFractionInput (schools/assets/fraction-input.js)'
                          % (path, what))
    return errors, shared


def pages(root=ROOT):
    out = {}
    for scope in SCOPES:
        for p in sorted((root / scope).rglob('*.html')):
            out[p.relative_to(root).as_posix()] = p.read_text(encoding='utf-8', errors='replace')
    return out


# ---------------------------------------------------------------- self-test
SHARED = ('<script src="../../schools/assets/fraction-input.js"></script>\n<div id="answer"></div>\n<script>\n'
          "  var a = document.getElementById('answer');\n"
          "  a.innerHTML = '<div class=\"ans-row\"><span id=\"fracHost\"></span>' + CHECK + '</div>';\n"
          "  var fi = MaffsFractionInput.mount(document.getElementById('fracHost'), { label: 'Your answer as a fraction' });\n"
          "  var stage = 'Stage 1 · Same bottom number', tip = 'The numerator is the top number.', why = 'Cancel the top and the bottom number.';\n"
          '</script>\n<p>The bottom number, the denominator, says how many parts.</p><input type="text" aria-label="Your answer">\n')
OWN = ("  a.innerHTML = '<div class=\"ans-row\"><span id=\"fracHost\"></span>' + CHECK + '</div>';\n"
       "  var fi = MaffsFractionInput.mount(document.getElementById('fracHost'), { label: 'Your answer as a fraction' });\n")
SIDE = ("  a.innerHTML = '<div class=\"ans-row\"><span class=\"nb\"><input type=\"text\" aria-label=\"Top number\"></span>' +\n"
        "    '<span class=\"slash\" aria-hidden=\"true\">/</span><span class=\"nb\"><input type=\"text\" aria-label=\"Bottom number\"></span>' + CHECK + '</div>';\n")
SLASH_ONLY = ("  a.innerHTML = '<div class=\"ans-row\"><span class=\"nb\"><input type=\"text\" aria-label=\"First\"></span>' +\n"
              "    '<span class=\"slash\">/</span><span class=\"nb\"><input type=\"text\" aria-label=\"Second\"></span>' + CHECK + '</div>';\n")
HELPER = ("  function box(k, label) { var el = document.createElement('input'); el.setAttribute('aria-label', label); return el; }\n"
          "  var top = box('num', 'Top of the fraction (numerator)'), bot = box('den', 'Bottom of the fraction (denominator)');\n")


def selftest():
    side = pc.apply_plant(SHARED, OWN, SIDE, name='own side-by-side boxes')
    slash_only = pc.apply_plant(SHARED, OWN, SLASH_ONLY, name='a separator between two inputs, unlabelled')
    helper = pc.apply_plant(SHARED, OWN, HELPER, name="own boxes built by a helper (The 6 P's shape)")
    unloaded = pc.apply_plant(SHARED, '<script src="../../schools/assets/fraction-input.js"></script>\n', '', name='script not loaded')
    G = 'games/test-game/index.html'
    cases = [  # (name, pages, expected error text or None)
        ('the shared input passes (prose and stage names that mention a part are not labels)', {G: SHARED}, None),
        ('PLANT: a page with its own side-by-side boxes fails', {G: side}, 'builds its own fraction boxes'),
        ('a separator between two unlabelled inputs fails', {G: slash_only}, 'separator'),
        ("boxes built by a helper with the parts' labels fail", {G: helper}, 'its own labels'),
        ('MaffsFractionInput without its script fails', {G: unloaded}, 'does not load'),
    ]
    failed = 0
    for name, pg, expected in cases:
        errors, _ = analyse(pg)
        ok = pc.is_caught([e for e in errors if expected in e]) if expected else not errors
        print('%s: %s%s' % ('PASS' if ok else 'FAIL', name, '' if ok else ' (errors %s)' % (errors,)))
        failed += not ok
    print('Fraction input selftest: %d/%d passed' % (len(cases) - failed, len(cases)))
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
    try:
        pg = pages()
        errors, shared = analyse(pg)
    except OSError as exc:
        print('FAIL: cannot check the fraction inputs: %s' % exc)
        return 1
    for e in errors:
        print('FAIL: %s' % e)
    print('Fraction input: %d pages read, %d use MaffsFractionInput, %d failures' % (len(pg), shared, len(errors)))
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
