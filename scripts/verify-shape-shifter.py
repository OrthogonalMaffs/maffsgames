#!/usr/bin/env python3
# ci-shards: Shape Shifter (every translation, reflection (in the axes, y = x, y = -x, x = k and y = k), rotation (90° each way and 180°, about (0,0) and other points) and enlargement image recomputed from its words; every rotation option classified; every vertex and every letter tapped on the real canvas in Chromium; each mode card's data-mode its own mode, a burst at random-mix starting Random Mix once, each card starting its mode once without a burst; fault-injection self-test: every planted fault caught) | | 5
"""Shape Shifter: translate, reflect, rotate and enlarge a shape on a -5..5 grid; five modes.

Banks, read from the page as served: TRANSLATION_QUESTIONS (32, built by the page since 15 Nov 2026: every move once,
twelve in one direction only; tap the image's vertices), REFLECTION_QUESTIONS (15 typed in the axes, then 20 built by
the page: five each in y = x, y = -x, x = k and y = k; tap the image's vertices), ROTATION_QUESTIONS (36, built by the
page since 15 Nov 2026: twelve each of 90° anticlockwise, 90° clockwise and 180°, half of each about (0,0) and half
about another whole-number point; four options A-D, tap a shape) and ENLARGEMENT_QUESTIONS (16, built by the page:
scale factors 2, 3 and 1/2, centres at the origin and in every quadrant; tap the image's vertices).
A session is 10 questions: one mode, or Random Mix (translation, reflection and rotation: at least 3 of each, one extra;
no enlargement).

Checks, independent of the game's code (the maths is integer-exact, so no Fraction is needed):
  Translation: the words ("Translate 3 right and 2 up", "Translate 4 left", "Translate 3 up") are parsed and the image
    is the shape moved by them; dx and dy stored in the item agree with the words; the shape is a triangle, a rectangle
    or a square as its type says; the shape and its image are on the grid (so every vertex can be tapped); the image is
    not the shape itself.
  Translation coverage (t3-004, fixed): at least 30 items, no two the same; at least a third in one direction only;
    right, left, up and down each used.
  Reflection: the mirror line in the words ("Reflect in the y-axis", "Reflect in the line x = 2") is the item's axis; the
    image is worked out here as the reflection in that line (a x + b y = c, a point moved twice its signed distance along
    the normal), not from the game's formulas; on the grid; not the shape itself as a set of vertices (shape-shifter-t3-003, fixed: the one item that was its own
    image now sits clear of the axis). The bank is the one Reflection and Random Mix both deal from (Sessions, below),
    so no mode can serve such an item.
  Reflection coverage: at least five items in each of y = x, y = -x, x = k and y = k, k of both signs in the last two,
    the shape on both sides of every one of the four lines.
  Enlargement: the words ("Enlarge by scale factor 1/2 about (1,1)") are parsed (scale factors 2, 3 and 1/2 only, never
    negative); the item's sfn, sfd, cx and cy agree; every image vertex is worked out here with Fractions, is a whole
    number on the grid, and no corner is the centre; at least 15 items, 5 with scale factor 1/2, 8 with a centre other
    than the origin, and a centre in every quadrant.
  Rotation: the words ("Rotate 90 degrees clockwise about (2,1)", any whole-number centre) are parsed and the true image
    is turned here, a quarter turn clockwise as (x, y) -> (y, -x) about the centre, anticlockwise as (x, y) -> (-y, x),
    a half turn as (x, y) -> (-x, -y). The item's key is that image, on the grid and not the shape itself. Four options,
    no two the same shape, exactly one the true image, none the shape itself, all on the grid. The three wrong options
    are one each of three named slips: the wrong direction (the opposite quarter turn about the same centre; for 180°,
    which has no wrong direction, a quarter turn about the same centre), a reflection in an axis, and the wrong centre
    (the same turn about (0,0) when the centre is another point, about (1,1) when it is (0,0)).
  Rotation coverage (t3-002 and t3-004, fixed): at least 36 items, no two the same; at least 12 each of 90° clockwise,
    90° anticlockwise and 180°; at least half about a centre other than (0,0), those centres in more than one quadrant.
  Letters: in every one of the 24 orders the four options can be lettered in, each letter lies inside its own shape and
    no two letters are under 0.8 of a grid unit apart (the distance check-resit-fixes.py holds its six random orders to).
  Sessions: startGame() in each of the four modes, dealt five times: 10 questions, all different, all from the right
    bank; Random Mix has at least 3 of each mode and each question comes from the bank of the mode it is labelled with.
  Marking, in Chromium (390x844), through the game's own canvas handlers (a click event at each grid point's pixel):
    translation and reflection: tapping the image's vertices in every order reads "Correct!" (and scores 1); every vertex
    replaced in turn by every one of the 121 grid points reads "Not quite" except the vertex itself; a vertex tapped
    twice, and each named whole-shape slip, read "Not quite" (translation: not moved, the opposite move, dx and dy
    swapped, only x moved, only y moved; reflection: not reflected, each of the other three mirror lines among the x-axis,
    y-axis, y = x and y = -x, through the origin; enlargement: not enlarged, about the origin instead of the centre, the
    scale factor inverted, the offset from the centre not added back). Rotation: every
    option's letter tapped over eight deals: the true image reads "Correct! (L)", any other reads "Not quite - correct
    answer was L" naming the true image's letter. A whole session played from this script's own answers scores 10/10 in
    each mode and 0/10 when every answer is wrong.
  Reason (SR-36): on every item, right and wrong, the line names the move's rule and works one vertex, rebuilt here
    from the words; a wrong rotation option also names its slip.
  Moving on (canon 7.6, SR-36), for a vertex mode and for rotation: a right answer waits on a Next that works at
    once; a wrong answer shows its feedback and MaffsNext's Next, stays put, and moves on once when
    Next is pressed. The rotation option tapped is chosen from the options as dealt AFTER the question is loaded, in the
    same call (the deal reshuffles them, and where each letter sits depends on the deal), and the tap must resolve to the
    option meant; the self-test's stale-tap unit proves a point read before a re-deal is caught (main run 43961875130).
No analytics or leaderboard request leaves the stub server (every other request is aborted).

Colour (t3-001, fixed in ESSENTIALS-FALSE-TEXT 4/4): after an answer the correct shape is stroked in the page's own
--green (an alias of the theme's --correct), at both drawing sites (the shape tapped and the rotation option), with a
contrast of at least 3:1 against the canvas background, the theme's --surface (WCAG 1.4.11), and the wrong-answer feedback names that colour, "correct shape shown in green".

Not asserted (open finding, left open): the shared board and no keyboard path (t3-005).

    python scripts/verify-shape-shifter.py [--no-selftest] [--against FILE] [--shard I/K] [--list-units]
    python scripts/verify-shape-shifter.py --loop-advance 50     # the moving-on check alone, 50 times, real Math.random

Work units (contract SHARD): "checks" (every check above, on one page), then one per planted fault ("plant: <fault>"),
each a full play on its planted page, and "plant: a stale rotation tap ..." (a driver plant, not a page edit: under a
seeded Math.random it finds a deal and re-deal where a wrong option's point read before the re-deal lands on the true
image, and the moving-on judgement must report it while the point read after the load passes). A full run skips the plants with --no-selftest or --against; a --shard run (CI)
runs its slice of every unit, the plants included, as the hand-made parts 2-5 did.
"""
import argparse
import itertools
import os
from fractions import Fraction
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import plant_common as pc  # noqa: E402

SLUG = 'shape-shifter'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
DEALS = 5
ROT_DEALS = 8
AUTO_ADVANCE_WAIT_MS = 1500   # longer than any old self-advance (1000 ms)
STALE_TAP = 'a stale rotation tap (a point read before the re-deal)'   # the self-test's driver plant (stale_tap_proof): the old moving-on bug
LETTER_GAP = 0.8   # grid units between two option letters, in every lettering order
MODES = ('translation', 'reflection', 'rotation', 'enlargement', 'mix')
# Expected failures: items that break a rule and whose finding stays open. The check fails on any other item that does,
# and fails if one of these stops failing (close the finding then).
EXPECTED = {}


def fs(shape):
    return frozenset((int(x), int(y)) for x, y in shape)


def on_grid(shape):
    return all(isinstance(v, int) and not isinstance(v, bool) and -5 <= v <= 5 for p in shape for v in p)


def area2(shape):
    n = len(shape)
    return sum(shape[i][0] * shape[(i + 1) % n][1] - shape[(i + 1) % n][0] * shape[i][1] for i in range(n))


def kind_ok(kind, shape):
    pts = [tuple(p) for p in shape]
    if len(set(pts)) != len(pts):
        return False
    if kind == 'triangle':
        return len(pts) == 3 and area2(pts) != 0
    if kind in ('rectangle', 'square') and len(pts) == 4:
        xs, ys = sorted({p[0] for p in pts}), sorted({p[1] for p in pts})
        if len(xs) != 2 or len(ys) != 2 or fs(pts) != fs([(x, y) for x in xs for y in ys]):
            return False
        return (xs[1] - xs[0] == ys[1] - ys[0]) if kind == 'square' else True
    return False


def translate(shape, dx, dy):
    return [(x + dx, y + dy) for x, y in shape]


LINES = {'x': (0, 1, 0), 'y': (1, 0, 0), 'y=x': (1, -1, 0), 'y=-x': (1, 1, 0)}
OTHER_LINES = ('x', 'y', 'y=x', 'y=-x')


def mirror(axis):
    """The mirror line an axis name gives as (a, b, c): a x + b y = c. 'x' is the x-axis, 'y' the y-axis."""
    if axis in LINES:
        return LINES[axis]
    m = re.fullmatch(r'([xy])=(-?\d+)', axis)
    return (1, 0, int(m.group(2))) if m.group(1) == 'x' else (0, 1, int(m.group(2)))


def reflect(shape, axis):
    """The shape reflected in the line: each point moves twice its signed distance to the line, along the normal."""
    a, b, c = mirror(axis)
    out = []
    for x, y in shape:
        t2 = Fraction(2 * (a * x + b * y - c), a * a + b * b)
        px, py = x - t2 * a, y - t2 * b
        assert px.denominator == 1 and py.denominator == 1, ('a reflection image that is not a whole number', axis, x, y)
        out.append((int(px), int(py)))
    return out


def enlarge(shape, sf, cx, cy):
    """The shape enlarged by sf about (cx, cy); None if any image vertex is not a whole number."""
    out = []
    for x, y in shape:
        px, py = cx + (x - cx) * sf, cy + (y - cy) * sf
        if Fraction(px).denominator != 1 or Fraction(py).denominator != 1:
            return None
        out.append((int(px), int(py)))
    return out


def turn(shape, cx, cy, kind):
    out = []
    for x, y in shape:
        dx, dy = x - cx, y - cy
        if kind == 'cw':
            out.append((cx + dy, cy - dx))
        elif kind == 'ccw':
            out.append((cx - dy, cy + dx))
        else:
            out.append((cx - dx, cy - dy))
    return out


def parse_translation(desc):
    m = re.fullmatch(r'Translate (?:([1-9]\d*) (left|right)(?: and ([1-9]\d*) (up|down))?|([1-9]\d*) (up|down))', desc)
    if not m:
        return None
    if m.group(5):                                    # one direction only, up or down
        return 0, int(m.group(5)) * (1 if m.group(6) == 'up' else -1)
    dx = int(m.group(1)) * (1 if m.group(2) == 'right' else -1)
    dy = 0 if m.group(3) is None else int(m.group(3)) * (1 if m.group(4) == 'up' else -1)
    return dx, dy


def parse_reflection(desc):
    """The axis name the words give: 'x' and 'y' for the axes, else 'y=x', 'y=-x', 'x=k' or 'y=k' (k a whole number, not 0)."""
    m = re.fullmatch(r'Reflect in the (x|y)-axis', desc)
    if m:
        return m.group(1)
    m = re.fullmatch(r'Reflect in the line (y = x|y = -x|x = -?[1-9]\d*|y = -?[1-9]\d*)', desc)
    return m.group(1).replace(' ', '') if m else None


def parse_enlargement(desc):
    m = re.fullmatch(r'Enlarge by scale factor (2|3|1/2) about \((-?\d+),(-?\d+)\)', desc)
    if not m:
        return None
    return Fraction(m.group(1)), int(m.group(2)), int(m.group(3))


def why_line(mode, q):
    """SR-36: the reason every marked answer shows, built here from the item's words and first vertex."""
    v, pt = tuple(q['shape'][0]), lambda p: '(%d, %d)' % tuple(p)
    eg = lambda image: '%s goes to %s.' % (pt(v), pt(image))
    if mode == 'translation':
        dx, dy = parse_translation(q['desc'])
        parts = [('%d %s' % (abs(dx), 'right' if dx > 0 else 'left')) if dx else '',
                 ('%d %s' % (abs(dy), 'up' if dy > 0 else 'down')) if dy else '']
        return 'Every vertex moves %s: %s' % (' and '.join(x for x in parts if x), eg(translate([v], dx, dy)[0]))
    if mode == 'reflection':
        axis = parse_reflection(q['desc'])
        line = 'the %s-axis' % axis if axis in ('x', 'y') else 'the line ' + axis.replace('=', ' = ')
        return 'Every vertex lands the same distance the other side of %s: %s' % (line, eg(reflect([v], axis)[0]))
    if mode == 'enlargement':
        sf, cx, cy = parse_enlargement(q['desc'])
        times = '%d times as far' % sf if sf.denominator == 1 else 'half as far'
        return 'Every vertex ends up %s from (%d, %d): %s' % (times, cx, cy, eg(enlarge([v], sf, cx, cy)[0]))
    kind, cx, cy = parse_rotation(q['desc'])
    words = {'cw': '90° clockwise', 'ccw': '90° anticlockwise', 'half': '180°'}[kind]
    return 'Every vertex turns %s about (%d, %d), staying the same distance from it: %s' % (
        words, cx, cy, eg(turn([v], cx, cy, kind)[0]))


def answer_image(mode, q):
    """The image a student should tap, worked out here from the item's words."""
    if mode == 'translation':
        return translate(q['shape'], *parse_translation(q['desc']))
    if mode == 'reflection':
        return reflect(q['shape'], parse_reflection(q['desc']))
    sf, cx, cy = parse_enlargement(q['desc'])
    return enlarge(q['shape'], sf, cx, cy)


def wrong_images(mode, q):
    """[(name, shape)]: the named whole-shape slips for a vertex-tapping mode."""
    if mode == 'translation':
        return [('not moved', q['shape']),
                ('the opposite move', translate(q['shape'], -q['dx'], -q['dy'])),
                ('dx and dy swapped', translate(q['shape'], q['dy'], q['dx'])),
                ('only x moved', translate(q['shape'], q['dx'], 0)),
                ('only y moved', translate(q['shape'], 0, q['dy']))]
    if mode == 'reflection':
        own = parse_reflection(q['desc'])
        return ([('not reflected', q['shape'])]
                + [('reflected in %s instead' % ln, reflect(q['shape'], ln)) for ln in OTHER_LINES if ln != own]
                + [('through the origin', [(-x, -y) for x, y in q['shape']])])
    sf, cx, cy = parse_enlargement(q['desc'])
    out = [('not enlarged', q['shape']),
           ('enlarged about the origin instead of the centre', enlarge(q['shape'], sf, 0, 0)),
           ('the scale factor inverted', enlarge(q['shape'], 1 / sf, cx, cy)),
           ('the offset from the centre not added back', [(int((x - cx) * sf), int((y - cy) * sf)) for x, y in q['shape']])]
    return [(n, sh) for n, sh in out if sh is not None]


def parse_rotation(desc):
    m = re.fullmatch(r'Rotate (90° anticlockwise|90° clockwise|180°) about \((-?\d+),(-?\d+)\)', desc)
    if not m:
        return None
    kind = {'90° anticlockwise': 'ccw', '90° clockwise': 'cw', '180°': 'half'}[m.group(1)]
    return kind, int(m.group(2)), int(m.group(3))


def inside(px, py, poly):
    ins = False
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[i - 1]
        if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
            ins = not ins
    return ins


def expect_or_fail(fails, expected_hit, mode, shape, msg):
    key = (mode, tuple(tuple(p) for p in shape))
    if key in EXPECTED:
        expected_hit.add(key)
    else:
        fails.append(msg)


def check_reflection_coverage(fails, rq):
    """The 20 built reflections: at least five in each of y = x, y = -x, x = k and y = k, k of both signs in the last two,
    and the shape on both sides of each line."""
    by = {}
    for q in rq:
        axis = parse_reflection(q['desc'])
        if axis is None or axis in ('x', 'y'):
            continue
        kind = axis if axis in ('y=x', 'y=-x') else axis[0] + '=k'
        a, b, c = mirror(axis)
        sides = {(1 if a * x + b * y - c > 0 else -1) for x, y in q['shape'] if a * x + b * y - c != 0}
        e = by.setdefault(kind, {'n': 0, 'k': set(), 'sides': set()})
        e['n'] += 1
        e['sides'] |= sides
        if kind in ('x=k', 'y=k'):
            e['k'].add(c > 0)
    for kind in ('y=x', 'y=-x', 'x=k', 'y=k'):
        e = by.get(kind, {'n': 0, 'k': set(), 'sides': set()})
        if e['n'] < 5:
            fails.append('reflection coverage: %d items in %s, at least 5 needed' % (e['n'], kind))
        if kind in ('x=k', 'y=k') and e['k'] != {True, False}:
            fails.append('reflection coverage: %s has k of one sign only' % kind)
        if len(e['sides']) < 2:
            fails.append('reflection coverage: every shape in %s is on the same side of the line' % kind)


def check_enlargement_coverage(fails, eq):
    """At least 15 enlargements, 5 with scale factor 1/2, 8 with a centre other than the origin, a centre in each quadrant."""
    ds = [parse_enlargement(q['desc']) for q in eq]
    ds = [d for d in ds if d]
    if len(ds) < 15:
        fails.append('enlargement coverage: %d items, at least 15 needed' % len(ds))
    if sum(1 for sf, _, _ in ds if sf == Fraction(1, 2)) < 5:
        fails.append('enlargement coverage: fewer than 5 items with scale factor 1/2')
    if sum(1 for _, cx, cy in ds if (cx, cy) != (0, 0)) < 8:
        fails.append('enlargement coverage: fewer than 8 items with a centre other than the origin')
    quads = {(cx > 0, cy > 0) for _, cx, cy in ds if cx and cy}
    if len(quads) < 4:
        fails.append('enlargement coverage: centres in %d of the 4 quadrants' % len(quads))
    if {sf for sf, _, _ in ds} - {Fraction(2), Fraction(3), Fraction(1, 2)}:
        fails.append('enlargement coverage: a scale factor other than 2, 3 and 1/2')


def check_translation_coverage(fails, tq):
    """t3-004: at least 30 translations; at least a third in one direction only; right, left, up and down each used."""
    ds = [d for d in (parse_translation(q['desc']) for q in tq) if d]
    if len(ds) < 30:
        fails.append('translation coverage: %d items, at least 30 needed' % len(ds))
    one = sum(1 for dx, dy in ds if dx == 0 or dy == 0)
    if 3 * one < len(ds):
        fails.append('translation coverage: %d of %d items move in one direction only, at least a third needed' % (one, len(ds)))
    for name, used in (('right', any(dx > 0 for dx, _ in ds)), ('left', any(dx < 0 for dx, _ in ds)),
                       ('up', any(dy > 0 for _, dy in ds)), ('down', any(dy < 0 for _, dy in ds))):
        if not used:
            fails.append('translation coverage: no item moves %s' % name)


def check_rotation_coverage(fails, oq):
    """t3-002, t3-004: at least 36 rotations, 12 of each turn; at least half about a centre other than (0,0), those
    centres in more than one quadrant."""
    ds = [d for d in (parse_rotation(q['desc']) for q in oq) if d]
    if len(ds) < 36:
        fails.append('rotation coverage: %d items, at least 36 needed' % len(ds))
    for kind, name in (('cw', '90° clockwise'), ('ccw', '90° anticlockwise'), ('half', '180°')):
        n = sum(1 for k, _, _ in ds if k == kind)
        if n < 12:
            fails.append('rotation coverage: %d items turn %s, at least 12 needed' % (n, name))
    other = [(cx, cy) for _, cx, cy in ds if (cx, cy) != (0, 0)]
    if 2 * len(other) < len(ds):
        fails.append('rotation coverage: %d of %d items turn about a centre other than (0,0), at least half needed' % (len(other), len(ds)))
    quads = {(cx > 0, cy > 0) for cx, cy in other if cx and cy}
    if len(quads) < 2:
        fails.append('rotation coverage: the centres other than (0,0) lie in %d quadrant(s), more than one needed' % len(quads))


def classify_rotation_wrongs(q, kind, cx, cy):
    """The three wrong options against the three named slips. Returns None when they are one of each, else why not."""
    if kind == 'half':
        direction = [fs(turn(q['shape'], cx, cy, 'cw')), fs(turn(q['shape'], cx, cy, 'ccw'))]
        dname = 'a quarter turn about the same centre'
    else:
        direction = [fs(turn(q['shape'], cx, cy, 'ccw' if kind == 'cw' else 'cw'))]
        dname = 'the opposite turn about the same centre'
    wc = (1, 1) if (cx, cy) == (0, 0) else (0, 0)
    slips = [(dname, direction),
             ('a reflection in an axis', [fs(reflect(q['shape'], 'x')), fs(reflect(q['shape'], 'y'))]),
             ('the same turn about (%d,%d)' % wc, [fs(turn(q['shape'], wc[0], wc[1], kind))])]
    wrongs = [fs(w) for w in q['wrongs']]
    if len(wrongs) != 3:
        return '%d wrong options, not 3' % len(wrongs)
    for k, w in enumerate(wrongs, 1):
        if not any(w in imgs for _, imgs in slips):
            return 'distractor %d %r is not a named slip' % (k, sorted(w))
    for order in itertools.permutations(range(3)):
        if all(wrongs[k] in slips[order[k]][1] for k in range(3)):
            return None
    return 'the three distractors are not one each of: %s' % '; '.join(n for n, _ in slips)


def check_banks(fails, expected_hit, tq, rq, oq, eq):
    seen = set()
    for i, q in enumerate(tq, 1):
        where = 'translation %d (%s)' % (i, q['desc'])
        d = parse_translation(q['desc'])
        if d is None:
            fails.append('%s: the words cannot be read as a translation' % where)
            continue
        if (q['dx'], q['dy']) != d:
            fails.append('%s: translation key (%s, %s) but the words say %s' % (where, q['dx'], q['dy'], d))
        if not on_grid(q['shape']) or not kind_ok(q['type'], q['shape']):
            fails.append('%s: translation shape %r is not a %s on the grid' % (where, q['shape'], q['type']))
            continue
        img = translate(q['shape'], *d)
        if not on_grid(img):
            fails.append('%s: translation image %r is off the grid, so it cannot be tapped' % (where, img))
        if fs(img) == fs(q['shape']):
            expect_or_fail(fails, expected_hit, 'translation', q['shape'], '%s: translation image is the shape itself' % where)
        k = ('t', fs(q['shape']), d)
        if k in seen:
            fails.append('%s: translation item repeated' % where)
        seen.add(k)
    check_translation_coverage(fails, tq)
    for i, q in enumerate(rq, 1):
        where = 'reflection %d (%s)' % (i, q['desc'])
        axis = parse_reflection(q['desc'])
        if axis is None:
            fails.append('%s: the words cannot be read as a reflection' % where)
            continue
        if axis != q['axis']:
            fails.append('%s: reflection key is %r but the words say %r' % (where, q['axis'], axis))
        if not on_grid(q['shape']) or not kind_ok(q['type'], q['shape']):
            fails.append('%s: reflection shape %r is not a %s on the grid' % (where, q['shape'], q['type']))
            continue
        img = reflect(q['shape'], axis)
        if not on_grid(img):
            fails.append('%s: reflection image %r is off the grid' % (where, img))
        if fs(img) == fs(q['shape']):
            expect_or_fail(fails, expected_hit, 'reflection', q['shape'], '%s: reflection image is the shape itself' % where)
        k = ('r', fs(q['shape']), axis)
        if k in seen:
            fails.append('%s: reflection item repeated' % where)
        seen.add(k)
    check_reflection_coverage(fails, rq)
    for i, q in enumerate(eq, 1):
        where = 'enlargement %d (%s)' % (i, q['desc'])
        d = parse_enlargement(q['desc'])
        if d is None:
            fails.append('%s: the words cannot be read as an enlargement by 2, 3 or 1/2' % where)
            continue
        sf, cx, cy = d
        if (Fraction(q['sfn'], q['sfd']), q['cx'], q['cy']) != (sf, cx, cy):
            fails.append('%s: enlargement key %s/%s about (%s,%s) but the words say %s about (%s,%s)' % (
                where, q['sfn'], q['sfd'], q['cx'], q['cy'], sf, cx, cy))
        if not on_grid(q['shape']) or not kind_ok(q['type'], q['shape']):
            fails.append('%s: enlargement shape %r is not a %s on the grid' % (where, q['shape'], q['type']))
            continue
        img = enlarge(q['shape'], sf, cx, cy)
        if img is None:
            fails.append('%s: enlargement image is not made of whole numbers, so it cannot be tapped' % where)
            continue
        if not on_grid(img):
            fails.append('%s: enlargement image %r is off the grid' % (where, img))
        if fs(img) == fs(q['shape']):
            fails.append('%s: enlargement image is the shape itself' % where)
        if (cx, cy) in [tuple(p) for p in q['shape']]:
            fails.append('%s: a corner of the shape is the centre, so it does not move' % where)
        k = ('e', fs(q['shape']), d)
        if k in seen:
            fails.append('%s: enlargement item repeated' % where)
        seen.add(k)
    check_enlargement_coverage(fails, eq)
    for i, q in enumerate(oq, 1):
        where = 'rotation %d (%s)' % (i, q['desc'])
        d = parse_rotation(q['desc'])
        if d is None:
            fails.append('%s: the words cannot be read as a rotation' % where)
            continue
        kind, cx, cy = d
        if (q['cx'], q['cy']) != (cx, cy):
            fails.append('%s: rotation centre (%s,%s) but the words say (%s,%s)' % (where, q['cx'], q['cy'], cx, cy))
        if not on_grid(q['shape']) or not kind_ok(q['type'], q['shape']):
            fails.append('%s: rotation shape %r is not a %s on the grid' % (where, q['shape'], q['type']))
            continue
        true = fs(turn(q['shape'], cx, cy, kind))
        if fs(q['correct']) != true:
            fails.append('%s: rotation key %r but turning the shape gives %r' % (where, sorted(fs(q['correct'])), sorted(true)))
        if not on_grid(turn(q['shape'], cx, cy, kind)):
            fails.append('%s: rotation image %r is off the grid' % (where, sorted(true)))
        if true == fs(q['shape']):
            fails.append('%s: rotation image is the shape itself' % where)
        opts = [q['correct']] + list(q['wrongs'])
        if len(opts) != 4:
            fails.append('%s: rotation has %d options, not 4' % (where, len(opts)))
        if not all(on_grid(o) for o in opts):
            fails.append('%s: a rotation option is off the grid' % where)
        sets = [fs(o) for o in opts]
        if len(set(sets)) != len(sets):
            fails.append('%s: two rotation options are the same shape' % where)
        right = [k for k, s in enumerate(sets) if s == true]
        if right != [0]:
            fails.append('%s: rotation options equal the true image at %s, not just the key (option 0)' % (where, right))
        if fs(q['shape']) in sets:
            fails.append('%s: a rotation option is the shape itself' % where)
        why = classify_rotation_wrongs(q, kind, cx, cy)
        if why:
            fails.append('%s: rotation distractors: %s' % (where, why))
        k = ('o', fs(q['shape']), d)
        if k in seen:
            fails.append('%s: rotation item repeated' % where)
        seen.add(k)
    check_rotation_coverage(fails, oq)


# ---- in the page ----------------------------------------------------------------------------------------------------
CLICK_JS = r"""
const clickG = (gx, gy) => {
  const r = canvas.getBoundingClientRect(), p = gridToPixel(gx, gy);
  canvas.dispatchEvent(new MouseEvent('click', {clientX: r.left + p[0], clientY: r.top + p[1], bubbles: true, cancelable: true}));
};
const fbText = () => document.getElementById('feedbackBar').textContent;
const whyText_ = () => document.getElementById('whyLine').textContent;
const show = (m, item) => { selectedMode = m; mode = m; questions = [item]; qIndex = 0; mixModes = []; loadQuestion(); };
"""
VERTEX_JS = CLICK_JS + r"""
return (args) => {
  const [m, item, expected, seqs] = args;
  const out = {orders: [], sweep: [], seqs: []};
  startGame(m);
  const run = (seq) => {
    show(m, item); const before = totalCorrect;
    for (const [gx, gy] of seq) clickG(gx, gy);
    return {fb: fbText(), why: whyText_(), d: totalCorrect - before, locked: MaffsLock.isLocked(gameEl)};
  };
  const n = expected.length;
  const perms = (a) => a.length < 2 ? [a] : a.flatMap((x, i) => perms(a.slice(0, i).concat(a.slice(i + 1))).map(p => [x].concat(p)));
  for (const p of perms(expected)) out.orders.push(run(p));
  for (let k = 0; k < n; k++) for (let gx = -5; gx <= 5; gx++) for (let gy = -5; gy <= 5; gy++) {
    const seq = expected.filter((_, j) => j !== k).concat([[gx, gy]]);
    const r = run(seq); r.k = k; r.gx = gx; r.gy = gy; out.sweep.push(r);
  }
  for (const s of seqs) { const r = run(s); r.seq = s; out.seqs.push(r); }
  MaffsLock.clearTimers();
  return out;
};
"""
WORDING_JS = CLICK_JS + r"""
return (args) => {
  const [m, item, expected, order] = args;
  startGame(m);
  show(m, item);
  const text = document.getElementById('instructionBar').textContent;
  // log every stroked path in the student's colour, with its points in the order they were joined
  const paths = []; let cur = null;
  const texts = [];
  const o = {beginPath: ctx.beginPath, moveTo: ctx.moveTo, lineTo: ctx.lineTo, stroke: ctx.stroke, fillText: ctx.fillText};
  ctx.fillText = function (t) { texts.push(String(t)); return o.fillText.apply(this, arguments); };
  ctx.beginPath = function () { cur = []; return o.beginPath.apply(this, arguments); };
  ctx.moveTo = function (x, y) { if (cur) cur.push([x, y]); return o.moveTo.apply(this, arguments); };
  ctx.lineTo = function (x, y) { if (cur) cur.push([x, y]); return o.lineTo.apply(this, arguments); };
  ctx.stroke = function () { if (cur && cur.length > 2 && this.strokeStyle === '#6366f1') paths.push(cur.slice());
                             return o.stroke.apply(this, arguments); };
  for (const k of order) clickG(expected[k][0], expected[k][1]);
  const fb = fbText();
  Object.assign(ctx, o);
  MaffsLock.clearTimers();
  return {text, fb, texts, last: paths.length ? paths[paths.length - 1] : null,
          want: expected.map(p => gridToPixel(p[0], p[1]))};
};
"""
ROTATION_JS = CLICK_JS + r"""
return (args) => {
  const [item, deals] = args;
  const out = [];
  startGame('rotation');
  for (let d = 0; d < deals; d++) {
    show('rotation', item);
    const opts = rotationOptions.map(o => ({label: o.label, shape: o.shape.map(p => p.slice()), at: o.at.slice()}));
    const res = [];
    for (let i = 0; i < opts.length; i++) {
      show('rotation', item);
      // the same deal again is not possible (the options are shuffled on every show), so find option i by shape
      const target = JSON.stringify(opts[i].shape);
      const j = rotationOptions.findIndex(o => JSON.stringify(o.shape) === target);
      const before = totalCorrect;
      clickG(rotationOptions[j].at[0], rotationOptions[j].at[1]);
      res.push({shape: opts[i].shape, label: rotationOptions[j].label, fb: fbText(), why: whyText_(), d: totalCorrect - before,
                labels: rotationOptions.map(o => o.label), shapes: rotationOptions.map(o => o.shape),
                selected: selectedOption, ats: rotationOptions.map(o => o.at.slice())});
    }
    out.push({opts: opts, res: res});
  }
  MaffsLock.clearTimers();
  return out;
};
"""
SESSION_JS = r"""() => {
  const banks = {translation: TRANSLATION_QUESTIONS, reflection: REFLECTION_QUESTIONS, rotation: ROTATION_QUESTIONS, enlargement: ENLARGEMENT_QUESTIONS};
  const out = {};
  for (const m of %s) { out[m] = [];
    for (let k = 0; k < %d; k++) {
      startGame(m);
      out[m].push({len: questions.length, selected: selectedMode, mixModes: mixModes.slice(),
        idx: questions.map((q, i) => { const mm = m === 'mix' ? mixModes[i] : m; return mm + ':' + banks[mm].indexOf(q); })});
    } }
  MaffsLock.clearTimers();
  return out; }""" % (list(MODES), DEALS)
LETTERS_JS = r"""() => {
  const out = [];
  startGame('rotation');
  const perms = (a) => a.length < 2 ? [a] : a.flatMap((x, i) => perms(a.slice(0, i).concat(a.slice(i + 1))).map(p => [x].concat(p)));
  ROTATION_QUESTIONS.forEach((item, n) => {
    questions = [item]; qIndex = 0; selectedMode = 'rotation'; mode = 'rotation'; loadQuestion();
    const dealt = rotationOptions.slice();
    for (const p of perms(dealt.map((_, i) => i))) {      // every order the options can be lettered in
      rotationOptions = p.map((i, k) => ({shape: dealt[i].shape, correct: dealt[i].correct, label: 'ABCD'[k]}));
      placeLabels();
      out.push({item: n + 1, desc: item.desc, shapes: rotationOptions.map(o => o.shape.map(q => q.slice())),
                ats: rotationOptions.map(o => o.at.slice())});
    }
  });
  MaffsLock.clearTimers();
  return out; }"""
# Canon 7.6 in the page: answer the question on screen with `taps` (grid points), then report what follows.
ADVANCE_JS = r"""([m, item, taps]) => {
  selectedMode = m; mode = m; questions = [item, item]; qIndex = 0; mixModes = []; loadQuestion();
  const r = canvas.getBoundingClientRect();
  for (const [gx, gy] of taps) { const p = gridToPixel(gx, gy);
    canvas.dispatchEvent(new MouseEvent('click', {clientX: r.left + p[0], clientY: r.top + p[1], bubbles: true, cancelable: true})); }
  return {fb: document.getElementById('feedbackBar').textContent, q: qIndex,
          next: document.querySelectorAll('#gameScreen .maffs-next').length}; }"""
# The rotation half of the moving-on check. loadQuestion() deals the options with Math.random, and where each option's
# letter sits (placeLabels) depends on that deal; the options overlap, and optionAt() takes the shape whose letter is
# nearest. So the point tapped is read in the same call, AFTER the load: the chosen option's own letter, which resolves
# to that option (distance 0). A point read before a reload can resolve to another option (main run 43961875130, 16 Nov
# 2026: the "wrong" tap read "Correct! (B)"). `stale` taps a given point instead: the self-test's stale-tap proof only.
ROT_ADVANCE_JS = r"""([item, trueKeys, right, stale]) => {
  selectedMode = 'rotation'; mode = 'rotation'; questions = [item, item]; qIndex = 0; mixModes = []; loadQuestion();
  const key = s => s.map(p => p[0] + ',' + p[1]).sort().join(';');
  const T = trueKeys.slice().sort().join(';');
  let idx, at;
  if (stale) { at = stale; idx = optionAt(at[0], at[1]); }
  else {
    idx = rotationOptions.findIndex(o => (key(o.shape) === T) === right);
    if (idx < 0) return {missing: true};
    at = rotationOptions[idx].at;
  }
  const hit = optionAt(at[0], at[1]);
  const shape = idx >= 0 ? rotationOptions[idx].shape : null;
  const r = canvas.getBoundingClientRect(), p = gridToPixel(at[0], at[1]);
  canvas.dispatchEvent(new MouseEvent('click', {clientX: r.left + p[0], clientY: r.top + p[1], bubbles: true, cancelable: true}));
  return {fb: document.getElementById('feedbackBar').textContent, q: qIndex, idx: idx, hit: hit, shape: shape, at: at,
          next: document.querySelectorAll('#gameScreen .maffs-next').length}; }"""
SEED_JS = r"""(seed) => { if (!window.__rnd) window.__rnd = Math.random;
  if (seed === null) { Math.random = window.__rnd; return; }
  let s = seed >>> 0; Math.random = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }; }"""

def play_session(page, m, wrong):
    """Play one whole session of mode m from this script's own answers; return the final score text."""
    page.evaluate('(m) => { startGame(m); }', m)
    for qi in range(10):
        st = page.evaluate('() => ({mode: mode, q: JSON.parse(JSON.stringify(currentQ))})')
        md, q = st['mode'], st['q']
        if md == 'translation':
            d = parse_translation(q['desc'])
            ans = translate(q['shape'], *d)
            taps = [list(p) for p in ans]
            if wrong:
                taps = [list(p) for p in q['shape']]
        elif md == 'reflection':
            own = parse_reflection(q['desc'])
            ans = reflect(q['shape'], own)
            taps = [list(p) for p in ans]
            if wrong:
                taps = [list(p) for p in ans]
                for ln in OTHER_LINES:
                    cand = reflect(q['shape'], ln)
                    if ln != own and fs(cand) != fs(ans) and on_grid(cand):
                        taps = [list(p) for p in cand]
                        break
                else:
                    taps = [[-p[0], -p[1]] for p in ans]
        elif md == 'enlargement':
            ans = answer_image('enlargement', q)
            taps = [list(p) for p in ans]
            if wrong:
                taps = [list(p) for p in q['shape']]
        else:
            kind, cx, cy = parse_rotation(q['desc'])
            true = fs(turn(q['shape'], cx, cy, kind))
            ats = page.evaluate('() => rotationOptions.map(o => ({shape: o.shape, at: o.at}))')
            idx = [i for i, o in enumerate(ats) if fs(o['shape']) == true]
            if not idx:        # no option is the true image (a wrong key): tap the first, and the session's score reports it
                idx = [0]
            pick = [i for i in range(len(ats)) if i not in idx][0] if wrong else idx[0]
            taps = [ats[pick]['at']]
        page.evaluate('''(taps) => { const r = canvas.getBoundingClientRect();
          for (const [gx, gy] of taps) { const p = gridToPixel(gx, gy);
            canvas.dispatchEvent(new MouseEvent('click', {clientX: r.left + p[0], clientY: r.top + p[1], bubbles: true, cancelable: true})); } }''', taps)
        page.evaluate('() => nextQuestion()')
    return page.evaluate('() => document.getElementById("finalScore").textContent')


def vertex_checks(fails, page, mode, bank):
    for i, q in enumerate(bank, 1):
        exp = answer_image(mode, q)
        names = wrong_images(mode, q)
        exp = [list(p) for p in exp]
        dup = [exp[0]] * len(exp)
        seqs = [dup] + [[list(p) for p in s] for _, s in names if on_grid(s) and fs(s) != fs(exp)]
        label = [('a vertex tapped twice')] + [n for n, s in names if on_grid(s) and fs(s) != fs(exp)]
        res = page.evaluate(VERTEX_JS_FN, [mode, q, exp, seqs])
        where = '%s %d (%s)' % (mode, i, q['desc'])
        for r in res['orders']:
            if r['fb'] != 'Correct!' or r['d'] != 1:
                fails.append('%s: marking: the image tapped in some order reads %r (score %d)' % (where, r['fb'], r['d']))
                break
        bad = 'Not quite — correct shape shown in green'
        said = why_line(mode, q)
        for r in res['orders'][:1] + res['sweep'][:1] + res['seqs'][:1]:
            if r['why'] != said:
                fails.append('%s: reason: reads %r, expected %r' % (where, r['why'], said))
                break
        for r in res['sweep']:
            hit = [r['gx'], r['gy']] == exp[r['k']]
            want, d = ('Correct!', 1) if hit else (bad, 0)
            if r['fb'] != want or r['d'] != d or not r['locked']:
                fails.append('%s: marking: vertex %d tapped at (%d, %d) reads %r (score %d), expected %r' % (
                    where, r['k'], r['gx'], r['gy'], r['fb'], r['d'], want))
                break
        for lab, r in zip(label, res['seqs']):
            if r['fb'] != bad or r['d'] != 0:
                fails.append('%s: marking: %s reads %r (score %d), expected %r' % (where, lab, r['fb'], r['d'], bad))


def is_cyclic_order(got, want):
    """got visits the points of want in want's cyclic order, either way round (a simple outline, not a bow-tie)."""
    pts = [tuple(round(c, 3) for c in p) for p in got]
    if pts and pts[0] == pts[-1]:
        pts = pts[:-1]
    w = [tuple(round(c, 3) for c in p) for p in want]
    if sorted(pts) != sorted(w):
        return False
    n = len(w)
    for seq in (w, w[::-1]):
        for s in range(n):
            if [seq[(s + k) % n] for k in range(n)] == pts:
                return True
    return False


def wording_checks(fails, page, mode, bank):
    """R2/R3 (SWEEP-1 shape-shifter-s1-001, -002): the instruction gives the count (and, in reflections, the vertex on
    the mirror line), and a correct answer is drawn as the shape's own outline whatever order it was tapped in."""
    for i, q in enumerate(bank, 1):
        exp = [list(p) for p in answer_image(mode, q)]
        n = len(exp)
        where = '%s %d (%s)' % (mode, i, q['desc'])
        order = [0, 2, 1, 3] if n >= 4 else list(range(n))[::-1]
        r = page.evaluate(WORDING_JS_FN, [mode, q, exp, order])
        if 'tap all %d vertices' % n not in r['text']:
            fails.append('%s: wording: the instruction %r does not give the count (tap all %d vertices)' % (where, r['text'], n))
        if mode == 'reflection' and 'A vertex on the mirror line stays where it is' not in r['text']:
            fails.append('%s: wording: the instruction %r does not say a vertex on the mirror line stays put' % (where, r['text']))
        if mode == 'reflection' and parse_reflection(q['desc']) not in ('x', 'y'):
            name = q['desc'].replace('Reflect in the line ', '')
            if name not in r['texts']:
                fails.append('%s: wording: the mirror line %r is not named on the grid (text drawn: %s)' % (where, name, r['texts'][:12]))
        if r['fb'] != 'Correct!':
            fails.append('%s: wording: the image tapped in order %s reads %r' % (where, order, r['fb']))
        elif not r['last'] or not is_cyclic_order(r['last'], r['want']):
            fails.append('%s: wording: a correct answer tapped in order %s is joined as %r, not the shape\'s own outline'
                         % (where, order, r['last']))


def rotation_checks(fails, page, bank):
    for i, q in enumerate(bank, 1):
        kind, cx, cy = parse_rotation(q['desc'])
        true = fs(turn(q['shape'], cx, cy, kind))
        where = 'rotation %d (%s)' % (i, q['desc'])
        deals = page.evaluate(ROTATION_JS_FN, [q, ROT_DEALS])
        for dl in deals:
            for r in dl['res']:
                shp = fs(r['shape'])
                clicked_right = shp == true
                keyl = [lab for lab, s in zip(r['labels'], r['shapes']) if fs(s) == true]
                said = why_line('rotation', q)
                if not clicked_right:   # the named slip, told apart by which wrong image was tapped
                    origin = cx == 0 and cy == 0
                    if shp == fs(turn(q['shape'], 0 if not origin else 1, 0 if not origin else 1, kind)):
                        slip = 'That turned about a different centre.'
                    elif shp in (fs(reflect(q['shape'], 'x')), fs(reflect(q['shape'], 'y'))) and shp != true:
                        slip = 'That is a reflection, not a turn.'
                    else:
                        slip = 'That is a quarter turn, not a half turn.' if kind == 'half' else 'That turned the other way.'
                    said = slip + ' ' + said
                if r['why'] != said:
                    fails.append('%s: reason: letter %s reads %r, expected %r' % (where, r['label'], r['why'], said))
                    break
                want = 'Correct! (%s)' % r['label'] if clicked_right else 'Not quite — correct answer was %s' % (keyl[0] if keyl else '?')
                if r['fb'] != want or r['d'] != (1 if clicked_right else 0):
                    fails.append('%s: marking: tapping letter %s (%s) reads %r (score %d), expected %r' % (
                        where, r['label'], 'the true image' if clicked_right else 'a distractor', r['fb'], r['d'], want))
                    break


def letter_checks(fails, page):
    """Every item, every one of the 24 orders its four options can be lettered in. Returns the closest pair's distance."""
    closest = None
    for d in page.evaluate(LETTERS_JS):
        where = 'letters: rotation %d (%s)' % (d['item'], d['desc'])
        for k, (sh, at) in enumerate(zip(d['shapes'], d['ats'])):
            if not inside(at[0], at[1], sh):
                fails.append('%s: the letter of option %d is not inside its shape (%r at %r)' % (where, k, sh, at))
                return closest
        for a, b in itertools.combinations(d['ats'], 2):
            gap = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
            closest = gap if closest is None else min(closest, gap)
            if gap < LETTER_GAP:
                fails.append('%s: two letters are %.2f grid units apart (%r and %r), under %.1f' % (where, gap, a, b, LETTER_GAP))
                return closest
    return closest


def true_keys(o, true):
    return ['%s,%s' % (x, y) for x, y in sorted(true)]


def judge_wrong(fails, name, st):
    """A wrong answer must read "Not quite ..." (shared by the check and the self-test's stale-tap proof)."""
    if not st['fb'].startswith('Not quite'):
        fails.append('moving on: %s: the wrong answer reads %r' % (name, st['fb']))
        return False
    return True


def stale_tap_proof(page, oq):
    """Self-test unit: a stale rotation tap (a wrong option's point read before a re-deal) is caught, and the point read
    after the load is not fooled. Math.random is seeded so that it is deterministic: the search finds a question and a
    pair of deals where the stale wrong point resolves to the true image, then judges the stale tap (must be reported)
    and the fresh tap under the same deal (must pass). Returns (ok, note)."""
    page.evaluate('() => { startGame("rotation"); MaffsLock.clearTimers(); }')
    for qi, o in enumerate(oq):
        kind, cx, cy = parse_rotation(o['desc'])
        true = fs(turn(o['shape'], cx, cy, kind))
        keys = true_keys(o, true)
        for s1 in range(1, 40):
            page.evaluate(SEED_JS, s1)
            page.evaluate('(item) => { selectedMode = "rotation"; mode = "rotation"; questions = [item, item]; qIndex = 0; mixModes = []; loadQuestion(); }', o)
            ats = page.evaluate('() => rotationOptions.map(o => ({shape: o.shape, at: o.at}))')
            wrong = [a['at'] for a in ats if fs(a['shape']) != true]
            for s2 in range(s1 + 1, s1 + 40):
                for at in wrong:
                    page.evaluate(SEED_JS, s2)
                    st = page.evaluate(ROT_ADVANCE_JS, [o, keys, False, at])
                    page.evaluate('() => MaffsLock.clearTimers()')
                    if not st['fb'].startswith('Correct'):
                        continue
                    caught = []
                    judge_wrong(caught, 'rotation', st)
                    page.evaluate(SEED_JS, s2)
                    fresh = page.evaluate(ROT_ADVANCE_JS, [o, keys, False, None])
                    page.evaluate('() => MaffsLock.clearTimers()')
                    passed = []
                    if fs(fresh['shape']) == true or fresh['hit'] != fresh['idx']:
                        passed.append('fresh tap chose the wrong option')
                    judge_wrong(passed, 'rotation', fresh)
                    page.evaluate(SEED_JS, None)
                    note = 'rotation %d, deals %d then %d: stale point %r read %r' % (qi + 1, s1, s2, at, st['fb'])
                    if caught and not passed:
                        return True, 'caught: %s; the point read after the load read %r' % (caught[0][:90], fresh['fb'][:40])
                    return False, '%s; check %s, fresh %s' % (note, caught or 'silent', passed or 'passed')
    page.evaluate(SEED_JS, None)
    return False, 'no deal found where a stale wrong point lands on the true image'


def advance_checks(fails, page, tq, oq):
    """SR-36 and canon 7.6: every answer waits on MaffsNext; after a right one Next works at once; a vertex mode and rotation."""
    page.evaluate('() => { startGame("translation"); }')
    t = tq[0]
    image = [list(p) for p in translate(t['shape'], *parse_translation(t['desc']))]
    o = oq[0]
    kind, cx, cy = parse_rotation(o['desc'])
    true = fs(turn(o['shape'], cx, cy, kind))

    keys = true_keys(o, true)

    def tap(name, right):
        """Load the question and tap a right or a wrong answer; for rotation the option is chosen after the load."""
        if name == 'translation':
            return page.evaluate(ADVANCE_JS, ['translation', t, image if right else [list(p) for p in t['shape']]])
        st = page.evaluate(ROT_ADVANCE_JS, [o, keys, right, None])
        if st.get('missing'):
            return st
        if (fs(st['shape']) == true) != right or st['hit'] != st['idx']:
            st['fb'] = 'TAP MISSED: meant the %s option (index %d) at %r, which resolves to option %d' % (
                'true' if right else 'wrong', st['idx'], st['at'], st['hit'])
        return st

    for name, m, item in (('translation', 'translation', t), ('rotation', 'rotation', o)):
        st = tap(name, True)
        if st.get('missing'):
            fails.append('moving on: %s: no option is the true image (or none is wrong), so the rule cannot be played' % name)
            continue
        if not st['fb'].startswith('Correct!'):
            fails.append('moving on: %s: the right answer reads %r' % (name, st['fb']))
        if st['next'] != 1:
            fails.append('moving on: %s: %d MaffsNext controls after a right answer, expected 1 (SR-36)' % (name, st['next']))
            continue
        page.wait_for_timeout(AUTO_ADVANCE_WAIT_MS)
        if page.evaluate('qIndex') != 0:
            fails.append('moving on: %s: a right answer moved on by itself: its reason must wait for Next (SR-36)' % name)
            continue
        if page.is_disabled('#btnRow .maffs-next'):
            fails.append('moving on: %s: Next is held after a right answer: it must work at once' % name)
            continue
        page.click('#btnRow .maffs-next')
        if page.evaluate('qIndex') != 1:
            fails.append('moving on: %s: Next did not move on after a right answer' % name)
        st = tap(name, False)
        if st.get('missing'):
            fails.append('moving on: %s: no option is the true image (or none is wrong), so the rule cannot be played' % name)
            continue
        judge_wrong(fails, name, st)
        if st['next'] != 1:
            fails.append('moving on: %s: %d MaffsNext controls after a wrong answer, expected 1 (canon 7.6)' % (name, st['next']))
            continue
        page.wait_for_timeout(AUTO_ADVANCE_WAIT_MS)
        if page.evaluate('qIndex') != 0:
            fails.append('moving on: %s: a wrong answer moved on by itself: it must wait for Next (canon 7.6)' % name)
            continue
        page.click('#btnRow .maffs-next')
        after = page.evaluate('() => ({q: qIndex, next: document.querySelectorAll("#gameScreen .maffs-next").length})')
        if after['q'] != 1 or after['next']:
            fails.append('moving on: %s: Next left question %d and %d control(s)' % (name, after['q'] + 1, after['next']))
    page.evaluate('() => MaffsLock.clearTimers()')


def session_checks(fails, page, nbank):
    res = page.evaluate(SESSION_JS)
    for m, deals in res.items():
        for d in deals:
            if d['len'] != 10 or d['selected'] != m:
                fails.append('session %s: %d questions (mode %s), expected 10' % (m, d['len'], d['selected']))
            idx = d['idx']
            if len(set(idx)) != len(idx) or any(s.endswith(':-1') for s in idx):
                fails.append('session %s: questions repeat or are not from the bank: %r' % (m, idx))
            if m == 'mix':
                counts = {k: sum(1 for s in idx if s.startswith(k + ':')) for k in ('translation', 'reflection', 'rotation')}
                if min(counts.values()) < 3 or sum(counts.values()) != 10:
                    fails.append('session mix: modes %r, expected at least 3 of each in 10' % counts)
            else:
                if any(not s.startswith(m + ':') for s in idx):
                    fails.append('session %s: a question from another bank: %r' % (m, idx))


def luminance(hexc):
    c = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def theme_colour(name):
    """A hex colour of the shared theme (schools/assets/theme.css's light tokens): the page's colours are tokens since
    NEW-LOOK-REST, read by the canvas through getComputedStyle."""
    css = open(os.path.join(os.path.dirname(HERE), 'schools', 'assets', 'theme.css'), encoding='utf-8').read()
    m = re.search(r'--%s:\s*(#[0-9a-fA-F]{6})' % name, css)
    return m.group(1) if m else None


def colour_checks(fails, html):
    """t3-001: the correct shape after an answer is drawn in the page's --green (an alias of the theme's --correct) at
    both sites, at least 3:1 against the canvas (the theme's --surface, WCAG 1.4.11), and the feedback names the colour
    it is drawn in."""
    green = re.search(r'--green:\s*var\(--correct\)', html)
    canvas = re.search(r'canvas\{[^}]*background:\s*var\(--surface\)', html)
    read = re.search(r"green:\s*TK\('correct'\)", html)
    sites = {'the shape tapped': re.search(r"const target = expectedVertices;\s*drawShape\(target,\s*K\.(\w+)", html),
             'the rotation option': re.search(r"opt\.correct\)\s*\{\s*drawShape\(opt\.shape,\s*K\.(\w+)", html)}
    named = re.search(r"correct shape shown in (\w+)'", html)
    ink, ground = theme_colour('correct'), theme_colour('surface')
    if not (green and canvas and read and named and ink and ground and all(sites.values())):
        fails.append('colour: cannot read --green, the canvas background, both correct-shape drawing sites and the feedback')
        return
    for where, m in sites.items():
        col = m.group(1)
        if col != 'green':
            fails.append('colour: the correct shape (%s) is drawn in K.%s, not the page\'s --green' % (where, col))
    if contrast(ink, ground) < 3:
        fails.append('colour: the correct shape (%s) is under 3:1 against the canvas %s' % (ink, ground))
    if named.group(1) != 'green':
        fails.append('colour: the feedback says the correct shape is shown in %s, but it is drawn in --green' % named.group(1))


# The mode cards' data-mode attributes (contract SHAPE-SHIFTER-DATA-MODE, Jon, 25 Oct 2026): burst.js opens a burst at a
# mode by pressing the start screen's [data-mode="<name>"] once. Each card's attribute names its own onclick mode, in
# the cards' order, Random Mix as random-mix (Enlargement, added 26 Oct 2026, sits before it).
CARD_MODES = [('translation', 'translation'), ('reflection', 'reflection'), ('rotation', 'rotation'),
              ('enlargement', 'enlargement'), ('random-mix', 'mix')]
CARD = re.compile(r'<button type="button" class="mode-card(?: [^"]*)?"([^>]*)>')   # a card, not the mode-cards row round them
# game_started recorded once per call however many wrappers stand round mfg (burst.js wraps it): the outermost call only.
MFG_RECORDER = """(() => { let real = null, depth = 0; window.__starts = [];
  Object.defineProperty(window, 'mfg', { configurable: true,
    get() { const cur = real; return function (n, p) {
      if (!depth && n === 'game_started') window.__starts.push(p && p.mode);
      depth++; try { if (typeof cur === 'function') return cur.apply(this, arguments); } catch (e) {} finally { depth--; } }; },
    set(v) { real = v; } }); })();"""


def mode_card_checks(fails, html, browser, base):
    got = []
    for attrs in CARD.findall(html):
        dm = re.search(r'data-mode="([^"]*)"', attrs)
        oc = re.search(r"onclick=\"startGame\('([^']*)'\)\"", attrs)
        got.append((dm.group(1) if dm else None, oc.group(1) if oc else None))
    if got != CARD_MODES:
        fails.append('mode cards: the cards are %s (data-mode, onclick mode); expected %s, in that order' % (got, CARD_MODES))
    page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)

    def fresh(query):
        ctx = browser.new_context(viewport={'width': 390, 'height': 844})
        ctx.add_init_script(MFG_RECORDER)
        ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
        ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
            status=200, content_type='text/html; charset=utf-8', body=html))
        page = ctx.new_page()
        page.goto(base + '/games/%s/%s' % (SLUG, query), wait_until='load', timeout=20000)
        page.wait_for_function('typeof startGame === "function"', timeout=15000)
        return ctx, page

    state = """() => ({ selected: selectedMode, game: document.getElementById('gameScreen').classList.contains('active'),
        menu: document.getElementById('startScreen').classList.contains('active'), starts: window.__starts,
        burst: !!(window.MaffsBurst && MaffsBurst.active()) })"""
    # A burst at random-mix: burst.js presses the Random Mix card once, and the game starts Random Mix.
    ctx, page = fresh('?burst=5&from=six-ps&topic=transformations&mode=random-mix&cb=verify')
    try:
        page.wait_for_timeout(1500)
        st = page.evaluate(state)
        if not (st['burst'] and st['selected'] == 'mix' and st['game'] and not st['menu'] and st['starts'] == ['mix']):
            fails.append('mode cards: a burst at mode=random-mix did not start Random Mix once (the game\'s state: %r)' % st)
    finally:
        ctx.close()
    # Played normally: no card is pressed for the student, and each card, clicked, starts its own mode once.
    for dm, mode in CARD_MODES:
        ctx, page = fresh('?cb=verify')
        try:
            page.wait_for_timeout(300)
            st = page.evaluate(state)
            if st['burst'] or st['starts'] or not st['menu']:
                fails.append('mode cards: without a burst the menu did not wait for the student (%r)' % st)
            page.click('.mode-card[data-mode="%s"]' % dm, timeout=5000)
            page.wait_for_timeout(200)
            st = page.evaluate(state)
            if not (st['selected'] == mode and st['game'] and st['starts'] == [mode]):
                fails.append('mode cards: clicking the %s card did not start %s once (the game\'s state: %r)' % (dm, mode, st))
        except Exception as e:
            fails.append('mode cards: the %s card could not be clicked: %s' % (dm, str(e).splitlines()[0]))
        finally:
            ctx.close()


def play(fails, html, expected_hit, cards=True, only=None, loops=0):
    from playwright.sync_api import sync_playwright
    colour_checks(fails, html)
    proc, base = bc.start_stub_server()
    stats = {}
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)   # MaffsNext's 3 s floor: Next is pressed at once
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
            ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof ENLARGEMENT_QUESTIONS !== "undefined" && typeof startGame === "function"', timeout=15000)
            tq = page.evaluate('() => JSON.parse(JSON.stringify(TRANSLATION_QUESTIONS))')
            rq = page.evaluate('() => JSON.parse(JSON.stringify(REFLECTION_QUESTIONS))')
            oq = page.evaluate('() => JSON.parse(JSON.stringify(ROTATION_QUESTIONS))')
            eq = page.evaluate('() => JSON.parse(JSON.stringify(ENLARGEMENT_QUESTIONS))')
            if only == 'stale':
                ok, note = stale_tap_proof(page, oq)
                stats = {'stale': (ok, note)}
                browser.close()
                return stats
            if only == 'loop':
                wrong_hits = 0
                for k in range(loops):
                    rep = []
                    page.evaluate('() => MaffsLock.clearTimers()')
                    advance_checks(rep, page, tq, oq)
                    wrong_hits += any('moving on' in f for f in rep)
                    fails.extend(rep)
                stats = {'loops': loops, 'failed_loops': wrong_hits}
                browser.close()
                return stats
            check_banks(fails, expected_hit, tq, rq, oq, eq)
            session_checks(fails, page, (len(tq), len(rq), len(oq)))
            closest = letter_checks(fails, page)
            advance_checks(fails, page, tq, oq)
            page.evaluate('() => { startGame("translation"); }')
            vertex_checks(fails, page, 'translation', tq)
            vertex_checks(fails, page, 'reflection', rq)
            vertex_checks(fails, page, 'enlargement', eq)
            wording_checks(fails, page, 'translation', tq)
            wording_checks(fails, page, 'reflection', rq)
            wording_checks(fails, page, 'enlargement', eq)
            rotation_checks(fails, page, oq)
            for m in MODES:
                good = play_session(page, m, False)
                if good != '10/10':
                    fails.append('session %s played from the script\'s own answers scores %r, expected 10/10' % (m, good))
                bad = play_session(page, m, True)
                if bad != '0/10':
                    fails.append('session %s played with every answer wrong scores %r, expected 0/10' % (m, bad))
            if errors:
                fails.append('page errors: %s' % '; '.join(errors[:3]))
            if cards:   # the bank plants need none of it; only the main run and the mode-card plants pay for it
                mode_card_checks(fails, html, browser, base)
            browser.close()
            stats = {'translation': len(tq), 'reflection': len(rq), 'rotation': len(oq), 'enlargement': len(eq), 'closest': closest}
    finally:
        proc.terminate()
        proc.wait()
    return stats


PLANTS = [
    ('a translation keyed with dx and dy swapped', 'translation key',
     [("dx: dx, dy: dy, type: c.type });", "dx: dy, dy: dx, type: c.type });")]),
    ('the translation pool cut to 15', 'translation coverage',
     [("  for (const [dx, dy] of moves) {", "  for (const [dx, dy] of moves.slice(0, 15)) {")]),
    # The key filter (a slip equal to the key is dropped) is proven here: with the old direction rule alone no 180° item
    # can be built (rotation coverage fails); with the filter gone too, each is built with its key offered twice. The
    # filter's own plant ("a second correct rotation option") went on 15 Nov 2026: alone it changes no item of this pool.
    ('a 180° item whose wrong-direction option equals the key', 'rotation options',
     [("wrongs.push(rotateShape(shape, cx, cy, correctAngle === 180 ? quarter : -correctAngle));",
       "wrongs.push(rotateShape(shape, cx, cy, -correctAngle));"),
      ("shapeFits(w) && !shapesEqual(w, correct) &&", "shapeFits(w) && true &&")]),
    ('a centre ignored when rotating (the key turned about (0,0))', 'rotation key',
     [("        correct: correct,\n        wrongs: validWrongs,",
       "        correct: rotateShape(b.shape, 0, 0, angle),\n        wrongs: validWrongs,")]),
    ('the rotation pool cut to 15', 'rotation coverage',
     [("  for (const [angle, cx, cy] of specs) {", "  for (const [angle, cx, cy] of specs.slice(0, 15)) {")]),
    ('the wrong-centre option about (1,1) whatever the centre', 'rotation distractors',
     [("wrongs.push(rotateShape(shape, origin ? 1 : 0, origin ? 1 : 0, correctAngle));",
       "wrongs.push(rotateShape(shape, 1, 1, correctAngle));")]),
    ('a right answer moves on by itself (SR-36)', 'moving on',
     [("MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, floorMs: correct ? 0 : undefined });",
       "if (correct) MaffsLock.timer(nextQuestion, 1000); else MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion });")]),
    ('a wrong answer moves on by itself (canon 7.6)', 'moving on',
     [("MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, floorMs: correct ? 0 : undefined });",
       "if (correct) MaffsNext.wrong({ mount: nextMount, onAdvance: nextQuestion, floorMs: 0 }); else MaffsLock.timer(nextQuestion, 1000);")]),
    ('the worked vertex wrong in the reason (translation)', 'reason',
     [("eg([v[0] + q.dx, v[1] + q.dy]);", "eg([v[0] + q.dx, v[1] - q.dy]);")]),
    ('a wrong reflection axis (x-axis item keyed y)', 'reflection key',
     [("{ shape:[[2,-1],[4,-1],[3,2]], axis:'x', desc:'Reflect in the x-axis', type:'triangle' }",
       "{ shape:[[2,-1],[4,-1],[3,2]], axis:'y', desc:'Reflect in the x-axis', type:'triangle' }")]),
    ('the rotation turn reversed (the old r-001 fault)', 'rotation key',
     [("const rx = Math.round(dx * Math.cos(rad) - dy * Math.sin(rad) + cx);",
       "const rx = Math.round(dx * Math.cos(rad) + dy * Math.sin(rad) + cx);"),
      ("const ry = Math.round(dx * Math.sin(rad) + dy * Math.cos(rad) + cy);",
       "const ry = Math.round(-dx * Math.sin(rad) + dy * Math.cos(rad) + cy);")]),
    ('a wrong letter in the rotation feedback', 'marking: tapping letter',
     [("const correctLabel = rotationOptions.find(o => o.correct).label;",
       "const correctLabel = rotationOptions.find(o => !o.correct).label;")]),
    ('a wrong vertex marked right (y ignored)', 'marking: vertex',
     [("placedVertices[i][0] === expectedVertices[j][0] && placedVertices[i][1] === expectedVertices[j][1]",
       "placedVertices[i][0] === expectedVertices[j][0]")]),
    ('a correct answer joined in tap order (bow-tie)', 'wording',
     [("const joined = (MaffsLock.isLocked(gameEl) && lastVertexAnswerCorrect) ? expectedVertices : placedVertices;",
       "const joined = placedVertices;")]),
    ('the vertex count missing from the instruction', 'wording',
     [("— tap all ${expectedVertices.length} vertices of the new shape`;", "— tap each vertex position`;")]),
    ('the y-axis reflection computed as the x-axis', 'marking',
     [("if (axis === 'y') return shape.map(([x,y]) => [-x, y]);", "if (axis === 'y') return shape.map(([x,y]) => [x, -y]);")]),
    ('the correct shape drawn in navy again (t3-001)', 'colour',
     [("drawShape(target, K.green, K.greenFill, 2);", "drawShape(target, K.teal, K.tealFill, 2);")]),
    ('the feedback naming navy again (t3-001)', 'colour',
     [("correct shape shown in green';", "correct shape shown in navy';")]),
    ('the y = x reflection without the swap (no item can then be built)', 'reflection coverage',
     [("if (axis === 'y=x') return shape.map(([x,y]) => [y, x]);", "if (axis === 'y=x') return shape.map(([x,y]) => [x, y]);")]),
    ('the x = k reflection without the doubling (k - x for 2k - x)', 'marking',
     [("[2 * Number(line[2]) - x, y]", "[Number(line[2]) - x, y]")]),
    ('an enlargement about the origin, not the centre', 'marking',
     [("[cx + (x - cx) * sfn / sfd, cy + (y - cy) * sfn / sfd]", "[x * sfn / sfd, y * sfn / sfd]")]),
    ('an enlargement image off the grid is no longer dropped', 'off the grid',
     [("      const image = enlargeShape(c.shape, cx, cy, sfn, sfd);\n      if (!shapeOnGrid(image) || sameShape(image, c.shape)) continue;",
       "      const image = enlargeShape(c.shape, cx, cy, sfn, sfd);\n      if (sameShape(image, c.shape)) continue;")]),
    ('the Random Mix card without its data-mode (a burst lands on the menu)', 'mode cards',
     [('<button type="button" class="mode-card mix" data-mode="random-mix" onclick="startGame(\'mix\')">',
       '<button type="button" class="mode-card mix" onclick="startGame(\'mix\')">')]),
    ('a card whose data-mode names another mode', 'mode cards',
     [('<button type="button" class="mode-card" data-mode="rotation" onclick="startGame(\'rotation\')">',
       '<button type="button" class="mode-card" data-mode="reflection" onclick="startGame(\'rotation\')">')]),
    ('a reflection item that is its own image (the old t3-003 square)', 'reflection image is the shape itself',
     [("{ shape:[[-4,1],[-2,1],[-2,3],[-4,3]], axis:'x', desc:'Reflect in the x-axis', type:'rectangle' },",
       "{ shape:[[-4,-1],[-2,-1],[-2,1],[-4,1]], axis:'x', desc:'Reflect in the x-axis', type:'rectangle' },")]),
]
VERTEX_JS_FN = '(function(){' + VERTEX_JS + '})()'
ROTATION_JS_FN = '(function(){' + ROTATION_JS + '})()'
WORDING_JS_FN = '(function(){' + WORDING_JS + '})()'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    ap.add_argument('--loop-advance', type=int, metavar='N',
                    help='run only the moving-on check N times on one page (with the real Math.random) and report')
    bc.shard_args(ap)
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    # The units: the checks on one page, then each plant. CI's parts ran every plant whatever the flags (the old parts 2-5
    # ignored --no-selftest and --against), so a --shard run keeps them; a full run drops them as before.
    if args.loop_advance:
        fails = []
        st = play(fails, open(args.against or GAME, encoding='utf-8').read(), set(), only='loop', loops=args.loop_advance)
        print('%s: the moving-on check (translation and rotation, right then wrong) run %d times on one page: %d run(s) failed'
              % (SLUG, st['loops'], st['failed_loops']))
        for f in fails[:20]:
            print('FAIL  ' + f[:400])
        print('FAILED' if fails else 'PASS')
        return 1 if fails else 0
    units = ['checks']
    if args.shard is not None or not (args.no_selftest or args.against):
        units += ['plant: ' + what for what, _, _ in PLANTS] + ['plant: ' + STALE_TAP]
    shard = bc.Shard(__file__, args)
    mine = shard.pick(units)
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    hit = set()
    if 'checks' in mine:
        with shard.unit('checks'):
            st = play(fails, html, hit)
            for k in EXPECTED:
                if k not in hit:
                    fails.append('expected failure %s (%s) no longer occurs: close the finding and remove it from EXPECTED' % (EXPECTED[k], k[0]))
            print('%s: %d translation, %d reflection, %d rotation and %d enlargement items recomputed from their words; every vertex of '
                  'every translation, reflection and enlargement answer tapped at all 121 grid points, every rotation letter tapped over '
                  '%d deals, %d sessions dealt per mode, in Chromium' % (
                      SLUG, st.get('translation', 0), st.get('reflection', 0), st.get('rotation', 0), st.get('enlargement', 0),
                      ROT_DEALS, DEALS))
            for k, v in sorted(EXPECTED.items()):
                print('  expected failure left open: %s (%s item with shape %s)' % (v, k[0], list(k[1])))
            print('  correct shape after an answer drawn in --green at both sites, %.2f:1 against the canvas; the feedback names it (t3-001)'
                  % contrast(theme_colour('correct'), theme_colour('surface')))
            if st.get('closest') is not None:
                print('  option letters: every item in all 24 lettering orders, the closest two %.2f grid units apart (at least %.1f)'
                      % (st['closest'], LETTER_GAP))
            print('  not asserted (open): board and keyboard (t3-005)')
    ok = selftest(html, [p for p in PLANTS if 'plant: ' + p[0] in mine], shard)
    if 'plant: ' + STALE_TAP in mine:
        with shard.unit('plant: ' + STALE_TAP):
            good, note = play([], html, set(), only='stale')['stale']
            print('  self-test %-58s %s' % (STALE_TAP, note[:160] if good else '*** MISSED *** ' + note[:160]))
            ok = ok and good
    for f in fails[:40]:
        print('FAIL  ' + f[:400])
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


# The plants are units of their own (contract SHARD), so ci-groups.py deals them into CI parts by their times (25 Oct 2026:
# one line of all fourteen took 205 s on main, over ci-groups' per-line limit; 26 Oct: eighteen plants, each now playing 81
# vertex items, took 226 s in each of two halves).
def selftest(html, plants, shard):
    """Each plant's fault, made in a copy of the page, must be caught by a finding carrying its tag."""
    ok = True
    for what, tag, edits in plants:
        with shard.unit('plant: ' + what):
            try:                                       # a plant that does not apply fails the run (plant_common, canon 7.9)
                planted = html
                for o, n in edits:
                    planted = pc.apply_plant(planted, o, n, name=what)
            except pc.StalePlant as e:
                print('  self-test %-58s %s' % (what, e))
                ok = False
                continue
            rep = []
            play(rep, planted, set(), cards=tag == 'mode cards')
            found = [f for f in rep if tag in f]
            ok = ok and bool(found)
            print('  self-test %-58s %s' % (what, ('caught: ' + found[0][:100]) if found else '*** MISSED ***'))
    return ok


if __name__ == '__main__':
    sys.exit(main())
