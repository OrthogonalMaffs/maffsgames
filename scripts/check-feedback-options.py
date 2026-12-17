"""Check that the feedback page can still build its game menu.

feedback/index.html builds its "Which game or escape room?" menu at page load
from the live portal and escape-rooms hub, so the list itself cannot drift. What
can break is the markup it reads. Run after any change to index.html,
escape-rooms/index.html or the feedback page. It fails if:

  * the portal has no a.game-card with an href and a .card-title inside it,
    or any game card has lost its .card-title (that game would vanish from the
    menu without anyone noticing)
  * the escape-rooms hub has no a.room-card with an href and an <h3> inside it,
    or any room card has lost its <h3>
  * the feedback page's script no longer references those selectors
  * the feedback page's type-to-find box (FEEDBACK-FIND) stops using the shared search rule: it must load
    /schools/assets/search.js and call MaffsSearch.filter(), and must not carry a synonym list or matching of its own

Paths can be overridden for testing against a temporary copy:
    python scripts/check-feedback-options.py --portal tmp/index.html
"""
import argparse, pathlib, sys
from html.parser import HTMLParser

BASE = pathlib.Path(__file__).resolve().parent.parent


class Cards(HTMLParser):
    """Collect <a> elements carrying card_class, noting whether each contains
    an element matching the title test."""

    def __init__(self, card_class, is_title):
        super().__init__()
        self.card_class, self.is_title = card_class, is_title
        self.cards, self.current = [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and self.card_class in (a.get("class") or "").split():
            self.current = {"href": a.get("href"), "title": False}
            self.cards.append(self.current)
        elif self.current is not None and self.is_title(tag, a):
            self.current["title"] = True

    def handle_endtag(self, tag):
        if tag == "a":
            self.current = None


def cards(path, card_class, is_title):
    p = Cards(card_class, is_title)
    p.feed(path.read_text(encoding="utf-8"))
    return p.cards


FIND_NEEDLES = ['/schools/assets/search.js', 'MaffsSearch.filter(', 'id="gameFind"']


def find_problems(page, where):
    """The type-to-find box reads the portal's search rule (schools/assets/search.js) and has no second copy of it."""
    out = [f"{where}: the type-to-find box no longer has {n!r}" for n in FIND_NEEDLES if n not in page]
    for own in ("SYNONYMS", "levenshtein", "function distance"):
        if own in page:
            out.append(f"{where}: carries its own copy of the search rule ({own!r}); use MaffsSearch")
    return out


def selftest(page):
    plants = [
        ("search.js not loaded", page.replace('<script src="/schools/assets/search.js"></script>', ''), "/schools/assets/search.js"),
        ("filter not called", page.replace('MaffsSearch.filter(', 'myFilter('), "MaffsSearch.filter("),
        ("a second synonym list", page.replace('async function buildGameMenu', 'const SYNONYMS = [];\nasync function buildGameMenu'), "own copy"),
    ]
    bad = []
    if find_problems(page, "page"):
        bad.append("the unplanted page already fails")
    for name, planted, expect in plants:
        got = find_problems(planted, "page")
        if planted == page or not any(expect in g for g in got):
            bad.append(f"plant {name!r} not caught ({got})")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--portal", default=BASE / "index.html", type=pathlib.Path)
    ap.add_argument("--hub", default=BASE / "escape-rooms" / "index.html", type=pathlib.Path)
    ap.add_argument("--feedback", default=BASE / "feedback" / "index.html", type=pathlib.Path)
    args = ap.parse_args()

    if args.selftest:
        bad = selftest(args.feedback.read_text(encoding="utf-8"))
        print("selftest: " + ("FAIL " + "; ".join(bad) if bad else "PASS (3 plants caught)"))
        sys.exit(1 if bad else 0)

    problems = []

    games = cards(args.portal, "game-card",
                  lambda t, a: "card-title" in (a.get("class") or "").split())
    good_games = [c for c in games if c["href"] and c["title"]]
    if not good_games:
        problems.append(f"{args.portal}: no a.game-card with an href and a .card-title")
    for c in games:
        if c not in good_games:
            problems.append(f"{args.portal}: game card {c['href']!r} has no href or no .card-title")
    slugs = {c["href"].split("?")[0] for c in good_games}

    rooms = cards(args.hub, "room-card", lambda t, a: t == "h3")
    good_rooms = [c for c in rooms if c["href"] and c["title"]]
    if not good_rooms:
        problems.append(f"{args.hub}: no a.room-card with an href and an <h3>")
    for c in rooms:
        if c not in good_rooms:
            problems.append(f"{args.hub}: room card {c['href']!r} has no href or no <h3>")

    page = args.feedback.read_text(encoding="utf-8")
    for needle in ["'.game-card'", "'.card-title'", "'.room-card'", "'h3'"]:
        if needle not in page:
            problems.append(f"{args.feedback}: script no longer references {needle}")

    problems += find_problems(page, str(args.feedback))

    print(f"portal: {len(games)} game cards, {len(slugs)} unique games; "
          f"hub: {len(good_rooms)} escape rooms")
    if problems:
        print("\nFAIL")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print("feedback menu selectors OK")


if __name__ == "__main__":
    main()
