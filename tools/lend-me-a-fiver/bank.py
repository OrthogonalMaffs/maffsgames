#!/usr/bin/env python3
"""Lend Me a Fiver? question bank generator (contract LEND-ME-A-FIVER, 16 Dec 2026). Deterministic: no randomness.

Writes games/lend-me-a-fiver/bank.json. Every item is listed exhaustively, so each stage's bank is the complete set
(Reception 72, Year 1 131, Year 2 140). Every number and spoken line is computed here, nothing typed by hand.

An item (all fields always present):
  id, level, mode (the stage key), kind
  rows       1 or 2 rekenrek rows
  start      [top, bottom] the rekenrek as the question first shows it
  cover      [row, from, to] a cloth over those beads, or null
  flash      true: the beads are shown for 2 s, then cleared (subitising)
  say        the question as spoken; fb the feedback line spoken after the answer (right or wrong)
  mark       how step A (the rekenrek) is marked: null, or {"total": n, "topFull": bool} | {"top": a, "bottom": b}
             | {"parts": "even"|"odd"|"mixed", "total": w}
  track      null, or the highest numeral on the number track (5, 10 or 20) for step B
  answer     the value step B is marked by (a number, or "odd"/"even" for the two-button stage); null if no step B
  show       the arrangement the rekenrek moves to after the answer: [top, bottom]
  order      the sort key within a run (easiest first)
"""
import json, os, sys

STAGES = {
    "reception": ["r1", "r2", "r3", "r4", "r5", "r6"],
    "year1": ["y1s1", "y1s2", "y1s3", "y1s4", "y1s5", "y1s6"],
    "year2": ["y2s1", "y2s2", "y2s3", "y2s4", "y2s5"],
}
COUNTS = {"reception": 72, "year1": 131, "year2": 140}


def split(n):
    """n beads laid on two rows, the top row filled first."""
    return [min(n, 10), max(n - 10, 0)]


def item(level, mode, kind, ident, **kw):
    d = {"id": "%s-%s" % (mode, ident), "level": level, "mode": mode, "kind": kind, "rows": 1, "start": [0, 0],
         "cover": None, "flash": False, "say": "", "fb": "", "mark": None, "track": None, "answer": None,
         "show": [0, 0], "order": 0}
    d.update(kw)
    return d


def bank():
    out = []
    # ---- Reception
    for n in range(1, 11):
        out.append(item("reception", "r1", "show", "n%d" % n, say="Show me %d." % n, fb="That's %d." % n,
                        mark={"total": n, "topFull": False}, show=[n, 0], order=n))
    for w in range(2, 6):
        for h in range(1, w + 1):
            out.append(item("reception", "r2", "hidden", "w%dh%d" % (w, h), start=[w, 0], cover=[0, w - h + 1, w],
                            say="Here are %d. How many are hiding?" % w, fb="That's %d." % h,
                            track=5, answer=h, show=[w, 0], order=w * 10 + h))
    for n in range(1, 6):
        out.append(item("reception", "r3", "subitise", "n%d" % n, start=[n, 0], flash=True, say="How many?",
                        fb="That's %d." % n, track=5, answer=n, show=[n, 0], order=n * 10))
    for n in range(2, 6):
        for a in range(1, n):
            b = n - a
            out.append(item("reception", "r3", "subitise", "n%da%db%d" % (n, a, b), rows=2, start=[a, b], flash=True,
                            say="How many?", fb="That's %d." % n, track=5, answer=n, show=[a, b], order=n * 10 + 1 + a))
    for n in range(1, 10):
        out.append(item("reception", "r4", "more", "more%d" % n, say="Show me one more than %d." % n,
                        fb="That's %d." % (n + 1), mark={"total": n + 1, "topFull": False}, show=[n + 1, 0], order=n))
    for n in range(2, 11):
        out.append(item("reception", "r4", "less", "less%d" % n, say="Show me one less than %d." % n,
                        fb="That's %d." % (n - 1), mark={"total": n - 1, "topFull": False}, show=[n - 1, 0], order=10 + n))
    for a in range(1, 6):
        out.append(item("reception", "r5", "double", "a%d" % a, rows=2, start=[a, a], say="How many altogether?",
                        fb="%d and %d make %d." % (a, a, 2 * a), track=10, answer=2 * a, show=[a, a], order=a))
    for n in range(1, 11):
        out.append(item("reception", "r6", "oddeven", "n%d" % n, rows=2, start=[(n + 1) // 2, n // 2],
                        say="Is %d odd or even?" % n,
                        fb=("%d is even: every bead has a partner." if n % 2 == 0 else "%d is odd: one bead is on its own.") % n,
                        answer="even" if n % 2 == 0 else "odd", show=[(n + 1) // 2, n // 2], order=n))
    # ---- Year 1
    for n in list(range(6, 10)) + list(range(11, 20)):
        k = n - 5 if n < 10 else n - 10
        fb = "%d is five and %d more." % (n, k) if n < 10 else "%d is ten and %d more." % (n, k)
        out.append(item("year1", "y1s1", "show", "n%d" % n, rows=1 if n < 10 else 2, say="Show me %d." % n, fb=fb,
                        mark={"total": n, "topFull": n > 10}, show=split(n), order=n))
    for p in range(0, 11):
        out.append(item("year1", "y1s2", "maketen", "p%d" % p, start=[p, 0], say="%d and what make 10?" % p,
                        fb="%d and %d make 10." % (p, 10 - p), mark={"total": 10, "topFull": False}, track=10,
                        answer=10 - p, show=[10, 0], order=10 - p))
    for w in range(6, 11):
        for h in range(1, w + 1):
            out.append(item("year1", "y1s3", "hidden", "w%dh%d" % (w, h), start=[w, 0], cover=[0, w - h + 1, w],
                            say="Here are %d. How many are hiding?" % w, fb="That's %d." % h, track=10, answer=h,
                            show=[w, 0], order=w * 100 + h))
    for n in range(1, 21):
        out.append(item("year1", "y1s4", "oddeven", "n%d" % n, rows=2, start=[(n + 1) // 2, n // 2],
                        say="Is %d odd or even?" % n,
                        fb=("%d is even: every bead has a partner." if n % 2 == 0 else "%d is odd: one bead is on its own.") % n,
                        answer="even" if n % 2 == 0 else "odd", show=[(n + 1) // 2, n // 2], order=n))
    for n in range(1, 19):
        out.append(item("year1", "y1s5", "more2", "more%d" % n, rows=2, say="Show me two more than %d." % n,
                        fb="That's %d." % (n + 2), mark={"total": n + 2, "topFull": False}, show=split(n + 2), order=n))
    for n in range(3, 21):
        out.append(item("year1", "y1s5", "less2", "less%d" % n, rows=2, say="Show me two less than %d." % n,
                        fb="That's %d." % (n - 2), mark={"total": n - 2, "topFull": False}, show=split(n - 2), order=100 + n))
    for w in (4, 6, 8, 10):
        out.append(item("year1", "y1s6", "parts", "even%d" % w, rows=2, say="Make %d with two even parts." % w,
                        fb="That's %d." % w, mark={"parts": "even", "total": w},
                        show=[2, w - 2] if w > 4 else [2, 2], order=w))
        out.append(item("year1", "y1s6", "parts", "odd%d" % w, rows=2, say="Make %d with two odd parts." % w,
                        fb="That's %d." % w, mark={"parts": "odd", "total": w}, show=[1, w - 1], order=w + 1))
    for w in (5, 7, 9):
        out.append(item("year1", "y1s6", "parts", "mixed%d" % w, rows=2,
                        say="Make %d with an odd part and an even part." % w, fb="That's %d." % w,
                        mark={"parts": "mixed", "total": w}, show=[1, w - 1], order=w + 2))
    # ---- Year 2
    for p in range(0, 11):
        out.append(item("year2", "y2s1", "bond", "p%d" % p, start=[p, 0], say="%d and what make 10?" % p,
                        fb="%d and %d make 10." % (p, 10 - p), track=10, answer=10 - p, show=[10, 0], order=p))
    for p in range(0, 21):
        out.append(item("year2", "y2s2", "bond", "p%d" % p, rows=2, start=split(p), say="%d and what make 20?" % p,
                        fb="%d and %d make 20." % (p, 20 - p), track=20, answer=20 - p, show=[10, 10], order=p))
    pairs = [(a, b) for a in range(2, 10) for b in range(2, 10) if a + b >= 11]
    for a, b in pairs:
        c, k = a + b, 10 - a
        out.append(item("year2", "y2s3", "bridge", "a%db%d" % (a, b), rows=2, start=[a, 0], say="%d add %d." % (a, b),
                        fb="%d and %d: %d and %d make ten, and %d more make %d." % (a, b, a, k, b - k, c),
                        mark={"top": 10, "bottom": c - 10}, track=20, answer=c, show=split(c), order=c * 10 + a))
    for a, b in pairs:
        c, k, r = a + b, 10 - a, a + b - 10
        out.append(item("year2", "y2s4", "takeaway", "c%db%d" % (c, b), rows=2, start=split(c),
                        say="%d take away %d." % (c, b),
                        fb="%d take away %d: take %d to get to ten, then %d more, leaves %d." % (c, b, r, b - r, a),
                        mark={"top": a, "bottom": 0}, track=20, answer=a, show=[a, 0], order=c * 10 + b))
    for a, b in pairs:
        c = a + b
        out.append(item("year2", "y2s5", "missing", "a%dc%d" % (a, c), rows=2, start=[a, 0],
                        say="%d and what make %d?" % (a, c), fb="%d and %d make %d." % (a, b, c), track=20, answer=b,
                        show=split(c), order=c * 10 + a))
    return out


def main():
    items = bank()
    ids = [i["id"] for i in items]
    assert len(ids) == len(set(ids)), "duplicate ids"
    for lv, want in COUNTS.items():
        got = sum(1 for i in items if i["level"] == lv)
        assert got == want, "%s has %d items, want %d" % (lv, got, want)
    doc = {"slug": "lend-me-a-fiver", "stages": STAGES, "items": items}
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "games", "lend-me-a-fiver", "bank.json")
    text = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True) + "\n"
    if "--print" in sys.argv:
        sys.stdout.write(text)
        return 0
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s: %s" % (os.path.normpath(path), ", ".join("%s %d" % (k, sum(1 for i in items if i["level"] == k)) for k in COUNTS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
