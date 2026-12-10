#!/usr/bin/env python3
# ci-line: Home page covers (every listed game's card on index.html opens with its cover from docs/art/covers/, the file present and the game in covers.json; PENDING games named and failed when stale; six planted faults caught) | --selftest && --check
# ci-deps: index.html docs/art/covers/ .claude/rules/game-roster.md scripts/check-meta.py
"""Write every game card's cover on the home page, and check them (contract NEW-LOOK-A, 10 Dec 2026).

    python scripts/apply-covers.py              # write
    python scripts/apply-covers.py --check      # report; exit 1 on any fault (CI)
    python scripts/apply-covers.py --selftest   # planted faults, each must be caught

THE RULE. For every <a ... class="game-card" ...> on index.html whose href is games/<slug>/..., the card's first child
is exactly

    <img class="card-cover" src="/docs/art/covers/<slug>-600.webp" width="600" height="315" alt="" loading="lazy" decoding="async">

alt is empty: the card's title names the game. The covers are docs/art/covers/<slug>-600.webp with covers.json, made
by the art lane and read-only here. A card that is not a game (The 6 P's links to /the-6-ps/) is not a cover card.

--check fails: a card whose cover is missing, wrong or duplicated (a second card-cover anywhere in the card); a card
whose cover file does not exist; a game in the roster's listed sections (check-meta.py's listed_slugs, imported) with
no covers.json entry. Writing is apply-meta.py's pattern: idempotent, a second run changes nothing; a card whose cover
file is missing gets no picture (the card's level-colour band shows instead, site.css) and the run exits 1.

PENDING (Jon, 10 Dec 2026, NEW-LOOK-A): listed games whose cover is not made yet. Their cards carry no picture and show
the level-colour band; --check names them and passes. An entry fails as stale once its cover file and its covers.json
entry exist (so the list only shrinks), or once the game is no longer listed. When the last entry goes, the PR that
removes it deletes PENDING and its code, as a warn list is deleted (canon 7.8.4).
"""
import argparse
import importlib.util
import json
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
PAGE = "index.html"
COVERS = "docs/art/covers"
COVERS_JSON = COVERS + "/covers.json"

PENDING = {
    "d-by-dx-why": "listed 10 Dec 2026 (LIST-TWO-DEC, #1029) before its cover was made; the art lane owes it",
    "its-on-sale": "listed 10 Dec 2026 (LIST-TWO-DEC, #1029) before its cover was made; the art lane owes it",
}

OPEN_A = re.compile(r"<a\b[^>]*>", re.I)
CLASS = re.compile(r'\bclass="([^"]*)"')
HREF = re.compile(r'\bhref="([^"]*)"')
GAME = re.compile(r"^games/([a-z0-9-]+)/")
COVER_ANY = re.compile(r'[ \t]*<img\b[^>]*\bclass="card-cover"[^>]*>[ \t]*\n?', re.I)
FIRST_TAG = re.compile(r"\s*(<[^>]+>)")


def expected_img(slug):
    return ('<img class="card-cover" src="/%s/%s-600.webp" width="600" height="315" alt="" loading="lazy" '
            'decoding="async">' % (COVERS, slug))


def cover_file(slug):
    return "%s/%s-600.webp" % (COVERS, slug)


def game_cards(html):
    """[(slug, start of the card's body, end of the body)] for every game card, in page order."""
    out = []
    for m in OPEN_A.finditer(html):
        c, h = CLASS.search(m.group(0)), HREF.search(m.group(0))
        if not (c and "game-card" in c.group(1).split() and h):
            continue
        g = GAME.match(h.group(1))
        if not g:
            continue
        end = html.find("</a>", m.end())
        if end < 0:
            raise ValueError("a game card for %s has no closing </a>" % g.group(1))
        out.append((g.group(1), m.end(), end))
    return out


def load_listed(root):
    spec = importlib.util.spec_from_file_location("check_meta", root / "scripts" / "check-meta.py")
    cm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cm)
    return cm.listed_slugs(root)


def load_covers(root):
    return {e["slug"] for e in json.loads((root / COVERS_JSON).read_text(encoding="utf-8"))}


def render(html, exists, pending):
    """The page with every game card's cover written. Returns (text, [slugs whose cover file is missing])."""
    missing, parts, last = [], [], 0
    for slug, a, b in game_cards(html):
        body = COVER_ANY.sub("", html[a:b])
        if slug not in pending:
            if exists(cover_file(slug)):
                nl = re.match(r"\n([ \t]*)", body)
                indent = nl.group(1) if nl else "    "
                body = "\n" + indent + expected_img(slug) + (body if nl else "\n" + indent + body.lstrip())
            elif slug not in missing:
                missing.append(slug)
        parts += [html[last:a], body]
        last = b
    parts.append(html[last:])
    return "".join(parts), missing


def check(html, exists, covers, listed, pending):
    """Every fault, as text; [] when the page holds the rule."""
    errors, cards = [], game_cards(html)
    on_page = {s for s, _, _ in cards}
    for n, (slug, a, b) in enumerate(cards, 1):
        body = html[a:b]
        where = "%s: card %d (games/%s/)" % (PAGE, n, slug)
        count = len(re.findall(r'\bclass="card-cover"', body))
        first = FIRST_TAG.match(body)
        first = first.group(1) if first else ""
        if slug in pending:
            if count:
                errors.append("%s is PENDING but carries a cover" % where)
            continue
        if count > 1:
            errors.append("%s: %d covers (duplicated)" % (where, count))
        if count == 0:
            errors.append("%s: no cover (run scripts/apply-covers.py)" % where)
        elif first != expected_img(slug):
            errors.append("%s: the first child is %r, want %r" % (where, first[:120], expected_img(slug)))
        if not exists(cover_file(slug)):
            errors.append("%s: %s does not exist" % (where, cover_file(slug)))
    for slug in sorted(listed - covers - set(pending)):
        errors.append("%s: listed game %s has no covers.json entry" % (COVERS_JSON, slug))
    for slug, why in sorted(pending.items()):
        if slug not in listed:
            errors.append("PENDING %s is stale: not a listed game (remove it)" % slug)
        elif exists(cover_file(slug)) and slug in covers:
            errors.append("PENDING %s is stale: its cover and covers.json entry exist (remove it and run the writer)" % slug)
        elif slug not in on_page:
            errors.append("PENDING %s has no game card on %s" % (slug, PAGE))
    return errors


def file_exists(root):
    return lambda rel: (root / rel).is_file()


def selftest():
    """Plants on the real page as the writer leaves it; each must be caught, and the clean page must pass."""
    html = (BASE / PAGE).read_text(encoding="utf-8")
    exists, covers, listed = file_exists(BASE), load_covers(BASE), load_listed(BASE)
    clean, missing = render(html, exists, PENDING)
    fails = []
    if missing:
        fails.append("the real tree has listed games with no cover file outside PENDING: %s" % ", ".join(missing))
    if render(clean, exists, PENDING)[0] != clean:
        fails.append("the writer is not idempotent: a second run changes the page")
    base_errors = check(clean, exists, covers, listed, PENDING)
    if base_errors:
        fails.append("the written page does not pass: %s" % base_errors[0])
    cards = game_cards(clean)
    slug, a, b = next(c for c in cards if c[0] not in PENDING)
    img = expected_img(slug)
    other = next(s for s in sorted(listed) if s in covers and s not in PENDING)
    plants = [
        ("a card without its img", clean[:a] + clean[a:b].replace(img, "", 1) + clean[b:], exists, covers, "no cover"),
        ("an img pointing at a missing file",
         clean[:a] + clean[a:b].replace(img, img.replace(slug + "-600.webp", "no-such-cover-600.webp"), 1) + clean[b:],
         exists, covers, "the first child is"),
        ("an img whose file is gone", clean, lambda rel: rel != cover_file(slug) and exists(rel), covers, "does not exist"),
        ("a listed game absent from covers.json", clean, exists, covers - {other}, "has no covers.json entry"),
        ("a duplicated cover", clean[:a] + clean[a:b].replace(img, img + "\n    " + img, 1) + clean[b:], exists, covers,
         "(duplicated)"),
    ]
    for label, page, ex, cv, want in plants:
        got = check(page, ex, cv, listed, PENDING)
        if any(want in e for e in got):
            print("  caught  %s" % label)
        else:
            fails.append("plant not caught: %s (got %s)" % (label, got[:2]))
    stale = dict(PENDING, **{other: "planted"})
    if any(("PENDING %s is stale" % other) in e for e in check(clean, exists, covers, listed, stale)):
        print("  caught  a stale PENDING entry")
    else:
        fails.append("plant not caught: a stale PENDING entry")
    for f in fails:
        print("FAIL: " + f)
    print("selftest: %s" % ("FAILED" if fails else "ok (%d cards on the page)" % len(cards)))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    p = BASE / PAGE
    html = p.read_text(encoding="utf-8")
    exists = file_exists(BASE)
    if a.check:
        errors = check(html, exists, load_covers(BASE), load_listed(BASE), PENDING)
        for e in errors:
            print("FAIL: " + e)
        for slug, why in sorted(PENDING.items()):
            print("pending  %s: %s (its cards show the level-colour band)" % (slug, why))
        cards = game_cards(html)
        print("%s: %d game cards, %d with covers" % ("FAILED" if errors else "OK", len(cards),
                                                     sum(1 for s, x, y in cards if 'class="card-cover"' in html[x:y])))
        return 1 if errors else 0
    new, missing = render(html, exists, PENDING)
    if new != html:
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(new)
    n = sum(1 for s, x, y in game_cards(new) if 'class="card-cover"' in new[x:y])
    print("%s %s: %d game cards carry their cover" % ("wrote" if new != html else "unchanged", PAGE, n))
    for slug in missing:
        print("MISSING: %s has no %s and is not PENDING: its cards show the level-colour band" % (slug, cover_file(slug)))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
