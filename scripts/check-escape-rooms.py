# ci-line: Escape rooms (every set of every live room re-checked by escape_set_checks.py: one solution, answer and misconception settable and different, answer not in its clue, off the end of the travel, broken sets planted; every lock against the audited bank and variants.json; tokens; VALID draws; maxDigits answers settable; difficulty stars from lock grades matched on every hub and front-page card and the star key, three faults planted) |
# ci-deps: escape-rooms/ index.html scripts/escape-minus-warn.json scripts/check-teacher-invite.py
"""Check the built escape rooms against the audited lock bank.

Run after any edit to escape-rooms/*/room.js. It catches:

  * a lock id that is not in the audited bank
  * variant 0 disagreeing with the bank's ANSWER or MISCONCEPTION — the first
    variant of every lock is the audited one and must stay that way
  * room.js drifting from variants.json, which is the verified source
  * a {{token}} in the prose that some variant cannot fill, which would put
    literal braces in front of a class
  * a room with fewer than two empty objects
  * a room with fewer than 20 VALID draws — see "Cross-lock collisions" below
  * difficulty (contract ESCAPE-DIFFICULTY, 10 Oct 2026; Jon's scheme of 9 Oct): a lock in a
    live room with no `grade: N` (1-9); a card on the hub or the front page whose data-stars
    or label disagrees with the rating derived from its room's hardest lock (★ Warm-up 1-3,
    ★★ Core 4-5, ★★★ Challenge 6-9); a live room with no card on the hub; bands in
    escape-rooms/assets/rating.js that differ from BANDS here; hub cards out of rating order
    (the hub says "Ordered easiest to hardest"). Two faults are planted on every run (Rugby
    Mud's hub card saying ★; a lock's grade removed) and must each be caught.
  * the front page (contract ESC-BAND-SLIM, 15 Nov 2026; it replaced FRONT-PAGE-ROOM-ORDER's "a card for every
    live room, in the hub's order"): the homepage band features exactly one room per star band (★, ★★, ★★★),
    each a live room with the right chip (above), in the hub's order (a subsequence of it). The band's
    data-room-count is the number of live rooms (the phone summary shows it), and the lede's "Fourteen" and the
    button's "fourteen" are that number as a word. Seven faults are planted on every run (a fourth card, two cards
    in one band, a band missing, cards out of hub order, data-room-count wrong, the lede's and the button's
    number words wrong) and must each be caught.
  * the star key (contract STAR-KEY, 10 Oct 2026): the one line on the hub and on the front
    page that says what the stars mean must name exactly the bands above, with the stars
    hidden from screen readers and read as "one star, Warm-up, grades 1 to 3" and so on, and
    must not say who a room suits. A key saying "Core, grades 4–6" is planted and must fail.
  * credits (contract ROOM-CREDIT v2, 19 Oct 2026): a room's optional `credit` in room.js is its credit
    sentence(s); the room page and teacher page draw it with the shared invitation (rating.js). The hub
    and front-page cards are static, so each card's note (print-note on the hub, esc-note on the front
    page, straight after the card) must read the credit + INVITE exactly; a note on a room with no credit
    and a credited room with no note both fail. Three faults are planted on every run and must be caught.
  * a true minus sign (contract TRUE-MINUS, 5 Nov 2026): every string a live room shows, rendered with every set
    through format_token() (the rule engine.js, teacher.js and the pack share), must have no ASCII hyphen-minus
    directly before a digit; a negative number prints with U+2212. Authored hyphens are listed in
    scripts/escape-minus-warn.json (shrink-only: a listed hit warns, a stale entry fails). Three faults are planted
    on every run (tokens printed with str(), an authored "-5", a stale entry) and must each be caught.
  * on a `maxDigits: N` keypad ("up to N digits, Set to submit", KEYPAD-VARIABLE),
    an answer or misconception the keypad cannot take: it must be a whole
    number of 1 to N digits with no leading zero, so a four-digit misconception
    needs maxDigits 4 or more. Fixed-length (`digits: N`) keypads are not
    checked here, as before.
  * every set of every live room's locks, re-checked (contract ESCAPE-SET-CHECKS,
    11 Oct 2026) by scripts/escape_set_checks.py, the same module the generator
    admits sets with: exactly one setting solves it, the answer and misconception
    are settable and differ, the clue does not print the answer, the answer is off
    the end of a dial's travel. A failure names the room, lock, set and check; a
    live lock with no entry in the module fails too. The run prints each live
    room's verified-set count and the total. Ten broken sets from
    scripts/fixtures/escape-broken-sets.json are planted through the same code on
    every run: each must fail, and its good original must pass.

Cross-lock collisions. Each lock's library is verified on its own, but a room
serves one variant per lock together, and those can collide. A draw is VALID
when, across its locks:
  a. no clue figure is printed in the clues of more than one lock
  b. no lock's answer is printed in another lock's clues
  c. no lock's answer equals another lock's misconception
  d. no two locks share an answer
  e. no herring figure equals any answer, common wrong answer or clue figure
A clue figure is any number the student reads in a clue: the resolved
{{key.token}} values and any numeral written into the clue string itself. A
clue belongs to the lock whose tokens it uses. Rules (a) and (b) ignore figures
of 2 or less — coefficients and numerators, not clues anyone could mistake for
another lock's; (c) and (d) apply at every size. engine.js pickVariants()
applies the same rules and serves only VALID draws, so the two must be changed
together.

The run reports every room's VALID count. Fewer than 20 fails, live or
withdrawn. An invalid variant-0 draw is a warning only — the engine never
serves it — and a withdrawn (noindex) room only ever warns about it.

Missing pictures are reported separately and do not fail the run. A room is
built and playable before its art exists: until then its room.js has no `art`
field, the engine requests no scene, fail or win picture (contract ART-PENDING,
10 Oct 2026), and this check lists it as "art pending". A room that names its art
but is missing a file is listed too, and check-site's tier 1 fails its page on
the 404. What is still to draw is tracked in docs/escape-room-image-prompts.md,
not by this exit code.
"""
import itertools, json, re, pathlib, sys

from escape_set_checks import COMPASS, NO_CHECK, check, covered, format_token, printed_figures
import plant_common as pc

sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # the stars, on a cp1252 Windows console

BASE = pathlib.Path(__file__).resolve().parent.parent
ROOMS = BASE / "escape-rooms"
ART = BASE / "docs" / "art"
BROKEN_SETS = BASE / "scripts" / "fixtures" / "escape-broken-sets.json"

problems = []
warnings = []
pending_art = []
collision_report = []
herring_plant = None


def nums(s):
    return [float(x.rstrip(".")) for x in re.findall(r"-?\d+\.?\d*", str(s))]


# ---- cross-lock collisions (kept in step with pickVariants() in engine.js) ----
MIN_VALID = 20
EXEMPT = 2          # rules (a) and (b) ignore figures this small


def clue_strings(js):
    """The object clue strings, as (text, key of the lock whose tokens it uses)."""
    body = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    objs = body.split("objects: [", 1)[1].split("\n  locks: [", 1)[0]
    lit = r"'(?:[^'\\]|\\.)*'"
    out = []
    for m in re.finditer(r"clue:\s*((?:" + lit + r"\s*\+?\s*)+)", objs):
        text = "".join(s[1:-1] for s in re.findall(lit, m.group(1))).replace("\\'", "'")
        owners = set(re.findall(r"\{\{([\w-]+)\.", text))
        out.append((text, next(iter(owners)) if len(owners) == 1 else None))
    return out


def herring_strings(js):
    """The authored flavour text of objects without clues."""
    body = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    objs = body.split("objects: [", 1)[1].split("\n  locks: [", 1)[0]
    lit = r"'(?:[^'\\]|\\.)*'"
    out = []
    for object_text in re.findall(r"\{\s*id:.*?(?=\n\s*\{\s*id:|\n\s*\],?)", objs, re.S):
        if not re.search(r"clue:\s*null", object_text):
            continue
        m = re.search(r"flavour:\s*((?:" + lit + r"\s*\+?\s*)+)", object_text)
        if m:
            out.append("".join(s[1:-1] for s in re.findall(lit, m.group(1))).replace("\\'", "'"))
    return out


def figures(text, key, var):
    """Every number a student reads in one clue, with this variant filled in."""
    return printed_figures(text, {key + "." + k: v for k, v in var.items()})


def keypad_settable(v, max_digits):
    """A maxDigits keypad takes a whole number of 1 to N digits, no leading zero."""
    return (isinstance(v, (int, float)) and not isinstance(v, bool) and v == int(v)
            and 0 <= v and len(str(int(v))) <= max_digits)


def flat(x):
    if x is None:
        return set()
    return {float(v) for v in (x if isinstance(x, list) else [x])}


def draw_is_valid(draw, clues, herrings=()):
    """draw: [(key, variant)] one per lock; printed herring figures cannot match any useful figure."""
    clue = [set() for _ in draw]
    all_clues = [set() for _ in draw]
    for text, owner in clues:
        for i, (key, var) in enumerate(draw):
            if key == owner:
                shown = figures(text, key, var)
                all_clues[i] |= shown
                clue[i] |= {f for f in shown if f > EXEMPT}
    ans = [flat(v["answer"]) for _, v in draw]
    miss = [flat(v.get("miss")).union(*(flat(m["value"]) for m in v.get("misses") or [])) for _, v in draw]
    values = {key + "." + token: value for key, var in draw for token, value in var.items()}
    herring_figs = set().union(*(printed_figures(text, values) for text in herrings)) if herrings else set()
    if herring_figs & set().union(*ans, *miss, *all_clues):
        return False
    for i in range(len(draw)):
        for j in range(len(draw)):
            if i == j:
                continue
            if i < j and (clue[i] & clue[j] or ans[i] & ans[j]):
                return False
            if ans[i] & clue[j] or ans[i] & miss[j]:
                return False
    return True


# ---- the audited bank ------------------------------------------------------
bank = {}
# Every batch file in docs/, found by pattern so a new batch needs no edit here.
# Sorted by batch number, so batch 10 follows batch 9 rather than batch 1.
BATCHES = sorted((BASE / "docs").glob("lock-bank-batch*.txt"),
                 key=lambda p: int(re.search(r"batch(\d+)", p.name).group(1)))
for f in BATCHES:
    txt = f.read_text(encoding="utf-8", errors="replace")
    for block in re.split(r"\n(?=ID:)", txt):
        m = re.match(r"ID:\s*(\S+)", block)
        if not m:
            continue
        e = {}
        for key in ("ANSWER", "MISCONCEPTION"):
            mm = re.search(key + r":\s*(.+)", block)
            if mm:
                e[key] = mm.group(1).strip()
        bank[m.group(1)] = e

verified = json.loads((ROOMS / "variants.json").read_text(encoding="utf-8"))

# ---- each room -------------------------------------------------------------
locks_seen = 0
for room_dir in sorted(p for p in ROOMS.iterdir() if p.is_dir() and p.name != "assets"):
    slug = room_dir.name
    js = (room_dir / "room.js").read_text(encoding="utf-8")

    # images: the room's own `art` is its top-level field; any other art: is a lock's
    room_art = re.search(r"^  art:\s*'([^']+)'", js, re.M)
    lock_art = [a for a in re.findall(r"art:\s*'([^']+)'", js) if not room_art or a != room_art.group(1)]
    if room_art:
        wanted = [room_art.group(1) + "-scene", room_art.group(1) + "-fail"] + lock_art
        # a room shows a victory picture only once it has a winAlt to describe it,
        # so the two arrive together or not at all
        if re.search(r"^  winAlt:", js, re.M):
            wanted.append(room_art.group(1) + "-win")
    else:
        pending_art.append(f"{slug}: art pending (no `art` field: no scene, fail or win picture is requested)")
        wanted = lock_art
    for name in wanted:
        if not (ART / (name + ".webp")).exists():
            pending_art.append(f"{slug}: {name}.webp not drawn yet")

    if len(re.findall(r"clue: null", js)) < 2:
        problems.append(f"{slug}: fewer than two empty objects")

    # locks, with their injected libraries
    lock_ids = re.findall(r"\n      id: '([^']+)'", js)
    keys = re.findall(r"\n      key: '([^']+)'", js)
    if len(lock_ids) != len(keys):
        problems.append(f"{slug}: every lock needs a `key` for its tokens")
        continue

    token_values = {}
    for lid, key in zip(lock_ids, keys):
        locks_seen += 1
        if lid not in bank:
            problems.append(f"{slug}: lock '{lid}' is not in the audited bank")
            continue
        if lid not in verified:
            problems.append(f"{slug}/{lid}: no verified library in variants.json")
            continue

        # the library in room.js must be exactly the verified one
        block = js.split("id: '" + lid + "'", 1)[1]
        start = block.index("variants: [")
        depth, end = 0, block.index("[", start)
        for pos in range(end, len(block)):
            if block[pos] == "[":
                depth += 1
            elif block[pos] == "]":
                depth -= 1
                if depth == 0:
                    end = pos
                    break
        try:
            in_file = json.loads(block[block.index("[", start):end + 1])
        except ValueError as exc:
            problems.append(f"{slug}/{lid}: variants are not valid JSON ({exc})")
            continue
        if in_file != verified[lid]:
            problems.append(f"{slug}/{lid}: room.js has drifted from variants.json "
                            f"— re-run scripts/gen-escape-variants.py")
            continue
        if not in_file:
            problems.append(f"{slug}/{lid}: empty variant library")
            continue

        ins_line = re.search(r"instrument:\s*\{[^\n]*\}", block)
        md = re.search(r"\bmaxDigits:\s*(\d+)", ins_line.group(0)) if ins_line else None
        if md:
            n = int(md.group(1))
            for i, var in enumerate(in_file):
                for what in ("answer", "miss"):
                    if what in var and var[what] is not None and not keypad_settable(var[what], n):
                        problems.append(f"{slug}/{lid}: variant {i} {what} {var[what]} cannot be "
                                        f"set on a keypad of up to {n} digits")

        # variant 0 is the audited lock and must match the bank
        b = bank[lid]
        if nums(in_file[0]["answer"]) != nums(b.get("ANSWER", "")):
            problems.append(f"{slug}/{lid}: variant 0 answer {in_file[0]['answer']} "
                            f"but the bank says {b.get('ANSWER')}")
        if "MISCONCEPTION" in b and in_file[0].get("miss") is not None:
            got = nums(in_file[0]["miss"])
            want = nums(b["MISCONCEPTION"])[:len(got)]
            if got != want:
                problems.append(f"{slug}/{lid}: variant 0 misconception {got} "
                                f"but the bank says {want}")

        for i, var in enumerate(in_file):
            for tok, val in var.items():
                token_values.setdefault(f"{key}.{tok}", set()).add(i)

    # every {{token}} the prose uses must be fillable by every variant.
    # Block comments are stripped first — the file header explains the syntax
    # using {{key.token}} as an example, which is not a real token.
    prose = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    used = set(re.findall(r"\{\{([\w.-]+)\}\}", prose))
    for tok in sorted(used):
        if tok not in token_values:
            problems.append(f"{slug}: {{{{{tok}}}}} is used but no variant supplies it")
            continue
        lid_key = tok.split(".")[0]
        count = len(verified[[k for k, v in zip(lock_ids, keys) if v == lid_key][0]])
        if len(token_values[tok]) != count:
            problems.append(f"{slug}: {{{{{tok}}}}} is missing from some variants")

    # cross-lock collisions: count the VALID draws the engine can serve
    if all(lid in verified for lid in lock_ids):
        withdrawn = "noindex" in (room_dir / "index.html").read_text(encoding="utf-8")
        clues = clue_strings(js)
        herrings = herring_strings(js)
        libs = [[(key, v) for v in verified[lid]] for lid, key in zip(lock_ids, keys)]
        total = valid = 0
        for draw in itertools.product(*libs):
            total += 1
            good = draw_is_valid(list(draw), clues, herrings)
            valid += good
            if good and herring_plant is None:
                answer = draw[0][1]["answer"]
                figure = answer[0] if isinstance(answer, list) else answer
                if draw_is_valid(list(draw), clues, herrings + [str(figure)]):
                    problems.append(f"planted herring figure {figure} equal to an answer was not caught")
                herring_plant = f"{slug}: {figure} equals an answer"
        v0 = draw_is_valid([lib[0] for lib in libs], clues, herrings)
        state = "withdrawn" if withdrawn else "live"
        collision_report.append(f"{slug:<20} {state:<9} VALID {valid:>4} of {total:<4}  "
                                f"variant 0 {'VALID' if v0 else 'INVALID'}")
        if valid < MIN_VALID:
            problems.append(f"{slug}: only {valid} VALID draws, fewer than {MIN_VALID}")
        if not v0:
            warnings.append(f"{slug}: variant-0 draw is not VALID (never served)")

if herring_plant is None:
    problems.append("STALE PLANT: no VALID draw for a herring-answer collision")

# ---- difficulty stars (ESCAPE-DIFFICULTY) ------------------------------------
BANDS = [(3, 1, "Warm-up", "1–3"), (5, 2, "Core", "4–5"), (9, 3, "Challenge", "6–9")]   # (top grade, stars, name, grades)
CARD = {"hub": (r'<a class="room-card" href="([a-z0-9-]+)/"', "chip"),
        "front page": (r'<a class="esc-card" href="escape-rooms/([a-z0-9-]+)/"', "esc-chip")}


def lock_grades(js):
    """[(lock id, grade or None)] in the order the locks appear."""
    out = []
    for m in re.finditer(r"\n      id: '([^']+)',", js):
        g = re.match(r"\n      key: '[^']+',\n      grade: (\d+),", js[m.end():].replace("\r\n", "\n"))
        out.append((m.group(1), int(g.group(1)) if g else None))
    return out


def room_label(js):
    """A room's optional student-facing label (contract STARTER-LABEL), or None."""
    m = re.search(r"\n  label: '([^']+)',", js.replace("\r\n", "\n"))
    return m.group(1) if m else None


def room_credit(js):
    """A room's optional credit sentence(s) (contract ROOM-CREDIT v2), or None."""
    m = re.search(r'\n  credit: "([^"\\]+)",', js.replace("\r\n", "\n"))
    return m.group(1) if m else None


# The one invitation that follows every credit (rating.js INVITE draws it on the room and teacher pages).
INVITE = 'Want something built? <a href="/feedback/">Let us know.</a>'
NOTE = {"hub": r'\s*<p class="print-note">(.*?)</p>', "front page": r'\s*<span class="esc-note">(.*?)</span>'}


def check_credits(room_js, live, pages, rating_js):
    """Problems with the room credits: every card's note, if any, against its room's credit + INVITE."""
    out = []
    if "var INVITE = '%s';" % INVITE not in rating_js:
        out.append(f"escape-rooms/assets/rating.js INVITE differs from this checker's {INVITE!r}")
    for page, html in pages.items():
        pat, _ = CARD[page]
        for m in re.finditer(pat + r".*?</a>", html, re.S):
            slug = m.group(1)
            if slug not in live:
                continue
            note = re.match(NOTE[page], html[m.end():], re.S)
            got = " ".join(note.group(1).split()) if note else None
            cr = room_credit(room_js[slug])
            want = (cr.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") + " " + INVITE) if cr else None
            if want and got is None:
                out.append(f"{page}: {slug} has a credit but its card has no note (want {want!r})")
            elif got and want is None:
                out.append(f"{page}: {slug}'s card carries a note, but the room has no credit ({got!r})")
            elif got != want:
                out.append(f"{page}: {slug}'s card note reads {got!r}, its room's credit + invitation is {want!r}")
    return out


def order_rank(label, stars):
    """Where a room sorts in the easiest-first order (contract STARTER-FIRST): a Starter room before every
    starred room (rank 0), an unlabelled room by its stars. Any other label has no rank until Jon rules (None)."""
    if label is None:
        return stars
    return 0 if label == "Starter" else None


def room_rating(grades):
    top = max(grades)
    return next((stars, name, gr) for t, stars, name, gr in BANDS if top <= t)


def check_ratings(room_js, live, pages, rating_js):
    """Problems with the difficulty stars. room_js {slug: text}; live {slug}; pages {name: html}."""
    out, want, seqs, rank = [], {}, {}, {}
    for slug in sorted(live):
        gs = lock_grades(room_js[slug])
        missing = [lid for lid, g in gs if g is None or not 1 <= g <= 9]
        if missing:
            out.append(f"{slug}: lock(s) with no grade 1-9: {', '.join(missing)}")
            continue
        want[slug] = room_rating([g for _, g in gs])
        rank[slug] = order_rank(room_label(room_js[slug]), want[slug][0])
        if rank[slug] is None:
            out.append(f"{slug}: the label {room_label(room_js[slug])!r} has no place in the easiest-first order; "
                       "it needs a ruling from Jon (contract STARTER-FIRST)")
            rank[slug] = want[slug][0]
    for page, html in pages.items():
        pat, chip = CARD[page]
        seen = []
        for m in re.finditer(pat + r".*?</a>", html, re.S):
            slug = m.group(1)
            seen.append(slug)
            if slug not in want:
                continue
            # A labelled room's card shows its label chip and never data-stars (STARTER-LABEL); the order below
            # still uses the derived rating.
            lab = room_label(room_js[slug])
            if lab:
                want_chip = ('<span class="%s" data-label="%s"><span aria-hidden="true">%s</span>'
                             '<span class="sr-only">Level: %s</span></span>' % (chip, lab.lower(), lab, lab))
                if 'data-stars' in m.group(0):
                    out.append(f"{page}: {slug}'s card carries data-stars, but the room has the label {lab!r}")
                elif want_chip not in m.group(0):
                    out.append(f"{page}: {slug}'s card has no label chip (want {want_chip})")
                continue
            if re.search(r'<span class="%s" data-label=' % chip, m.group(0)):
                out.append(f"{page}: {slug}'s card shows a label chip, but the room has no label")
                continue
            c = re.search(r'<span class="%s" data-stars="(\d)"><span aria-hidden="true">([^<]*)</span>'
                          r'<span class="sr-only">([^<]*)</span></span>' % chip, m.group(0))
            stars, name, gr = want[slug]
            label = "%s %s &middot; grades %s" % ("★" * stars, name, gr)
            sr = "Difficulty: %d of 3, %s, grades %s" % (stars, name, gr)
            if not c:
                out.append(f"{page}: {slug}'s card has no difficulty chip (want {label})")
            elif (int(c.group(1)), c.group(2), c.group(3)) != (stars, label, sr):
                out.append(f"{page}: {slug}'s card says {c.group(2)} (data-stars {c.group(1)}), "
                           f"its locks make it {label}")
        # The hub lists every live room; the front page features one per star band (ESC-BAND-SLIM, below).
        if page == "hub":
            for slug in sorted(set(want) - set(seen)):
                out.append(f"{page}: no card for live room {slug}")
        # Every page that lists rooms lists them easiest first (FRONT-PAGE-ROOM-ORDER, 12 Oct 2026; the hub
        # says "Ordered easiest to hardest").
        seqs[page] = [s for s in seen if s in want]
        # A Starter room sorts before every starred room (STARTER-FIRST); an unlabelled room by its stars.
        order = [rank[s] for s in seqs[page]]
        if order != sorted(order):
            out.append(f"{page}: cards are not in rating order (easiest first, Starter before every star): "
                       + ", ".join(f"{s} {'Starter' if rank[s] == 0 else '*' * rank[s]}" for s in seqs[page]))
    # The front page (ESC-BAND-SLIM, 15 Nov 2026): exactly one featured room per star band, Starter rooms in none.
    if FRONT in seqs:
        seq = seqs[FRONT]
        if len(seq) != len(BANDS):
            out.append(f"{FRONT}: {len(seq)} cards, want exactly {len(BANDS)}, one per star band: {', '.join(seq)}")
        for slug in seq:
            if rank[slug] == 0:
                out.append(f"{FRONT}: {slug} is a Starter room, in no star band; the band features one room per star band")
        for _, stars, name, _ in BANDS:
            inb = [s for s in seq if rank[s] == stars]
            if not inb:
                out.append(f"{FRONT}: no card in the {'★' * stars} {name} band")
            elif len(inb) > 1:
                out.append(f"{FRONT}: {len(inb)} cards in the {'★' * stars} {name} band ({', '.join(inb)}), want one")
    # The hub is the one source for the order: the front page's rooms appear in the hub's order (a subsequence of it).
    if "hub" in seqs:
        for page, seq in seqs.items():
            it = iter(seqs["hub"])
            if page != "hub" and not all(s in it for s in seq):
                out.append(f"{page}: room order differs from the hub's (the hub is the source for the order)."
                           f" hub: {', '.join(seqs['hub'])}; {page}: {', '.join(seq)}")
    js_bands = [(int(t), int(st), n, g) for st, n, g, t in re.findall(
        r"\{ stars: (\d), name: '([^']+)', grades: '([^']+)', top: (\d) \}", rating_js)]
    if js_bands != BANDS:
        out.append(f"escape-rooms/assets/rating.js bands {js_bands} differ from this checker's {BANDS}")
    return out


FRONT = "front page"
NUMBER_WORDS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                "seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def number_word(n):
    """0-99 in words, lower case: 14 -> 'fourteen', 21 -> 'twenty-one'."""
    if n < 20:
        return NUMBER_WORDS[n]
    return TENS[n // 10] + ("-" + NUMBER_WORDS[n % 10] if n % 10 else "")


def check_room_count(live, html):
    """Problems with the front page's room count (ESC-BAND-SLIM): the band shows three rooms, so the number of rooms
    is stated once, as data-room-count, and the lede and the button say it in words; all three must match the live rooms."""
    out, n = [], len(live)
    m = re.search(r'<div class="esc-band[^"]*"[^>]*\bdata-room-count="([^"]*)"', html)
    if not m:
        out.append(f"{FRONT}: the escape-rooms band has no data-room-count (want {n})")
    elif m.group(1) != str(n):
        out.append(f"{FRONT}: data-room-count is {m.group(1)!r}, but {n} rooms are live")
    for where, pat, want in (("the lede", r'<p class="esc-lede"[^>]*>\s*([A-Za-z-]+) narrative rooms', number_word(n).capitalize()),
                             ("the button", r'data-mfg-item="open-all">Open all ([A-Za-z-]+) rooms', number_word(n))):
        w = re.search(pat, html)
        if not w:
            out.append(f"{FRONT}: {where} does not say how many rooms (want {want!r})")
        elif w.group(1) != want:
            out.append(f"{FRONT}: {where} says {w.group(1)!r} rooms, but {n} are live (want {want!r})")
    return out


WORDS = {1: "one star", 2: "two stars", 3: "three stars"}


def check_star_key(pages):
    """Problems with the star key (contract STAR-KEY, 10 Oct 2026): the line on the hub and the front page
    that says what the stars mean must name exactly BANDS (already matched to rating.js above), each with
    its stars hidden from screen readers and a readable equivalent ("one star, Warm-up, grades 1 to 3"),
    and must say nothing about who a room suits."""
    out = []
    for page, html in pages.items():
        keys = re.findall(r"<p [^>]*data-star-key[^>]*>(.*?)</p>", html, re.S)
        if len(keys) != 1:
            out.append(f"{page}: {len(keys)} star-key lines (want exactly one)")
            continue
        seen = re.findall(r'<span aria-hidden="true">(★+) ([^,<]+), grades ([^<]+)</span>'
                          r'<span class="sr-only">([^<]*)</span>', keys[0])
        got = [(len(st), n, g) for st, n, g, _ in seen]
        want = [(st, n, g) for _, st, n, g in BANDS]
        if got != want:
            out.append(f"{page}: the star key says {got}, the bands are {want}")
        for (st, n, g), (_, _, _, sr) in zip(got, seen):
            a, _, b = g.partition("–")
            if sr.rstrip(";") != f"{WORDS.get(st, '?')}, {n}, grades {a} to {b}":
                out.append(f"{page}: the star key's screen-reader text for {n} reads {sr!r}")
        if re.search(r"top set|resit|suits", keys[0], re.I):
            out.append(f"{page}: the star key says who a room suits (teacher pages only)")
    return out


room_js = {d.name: (d / "room.js").read_text(encoding="utf-8")
           for d in ROOMS.iterdir() if d.is_dir() and (d / "room.js").exists()}
live = {s for s in room_js if "noindex" not in (ROOMS / s / "index.html").read_text(encoding="utf-8")}
pages = {"hub": (ROOMS / "index.html").read_text(encoding="utf-8"),
         "front page": (BASE / "index.html").read_text(encoding="utf-8")}
rating_js = (ROOMS / "assets" / "rating.js").read_text(encoding="utf-8")
problems += check_ratings(room_js, live, pages, rating_js)
problems += check_star_key(pages)
problems += check_credits(room_js, live, pages, rating_js)
problems += check_room_count(live, pages[FRONT])
star_report = {s: room_rating([g for _, g in lock_grades(room_js[s])]) for s in sorted(live)
               if all(g for _, g in lock_grades(room_js[s]))}

# Planted faults: each must be caught, or the rule has stopped working.
HUB_CARD = r'<a class="room-card" href="%s/".*?</a>'


def swap_cards(html, a, b, pat=r'<a class="esc-card" href="escape-rooms/%s/".*?</a>'):
    """The page with the whole cards (with any wrapper's note left in place) of rooms a and b swapped."""
    ma, mb = re.search(pat % a, html, re.S), re.search(pat % b, html, re.S)
    (x, y) = sorted([ma, mb], key=lambda m: m.start())
    return (html[:x.start()] + y.group(0) + html[x.end():y.start()] + x.group(0) + html[y.end():])


def plant_target():
    """A live room the rating plants can be built from: no label, a lock with a `grade: N` line, a hub card whose stars are not
    already one (so the one-star plant changes something). Any live room will do; None if there is none."""
    for slug in sorted(live):
        if room_label(room_js[slug]) is not None or not re.search(r"\n      grade: \d+,", room_js[slug]):
            continue
        m = re.search(HUB_CARD % slug, pages["hub"], re.S)
        if m and 'data-stars="1"' not in m.group(0) and re.search(r'data-stars="\d"><span aria-hidden="true">[^<]*</span><span class="sr-only">[^<]*</span>', m.group(0)):
            return slug
    return None


PT = plant_target()
if PT is None:
    # Not a skip: plants that never ran must not read as a pass (contract STALE-PLANTS, plant_common.py).
    problems.append("STALE PLANT: the rating plants have no live room to be built from (need one with no label, a graded lock and a "
                    "hub card that is not already one star); live rooms: " + (", ".join(sorted(live)) or "none"))
    plant_line = "planted faults: NOT RUN (no live room to build them from)"
else:
    try:
        hub_card = re.search(HUB_CARD % PT, pages["hub"], re.S).group(0)
        one_star = pc.apply_re_plant(hub_card, r'data-stars="\d"><span aria-hidden="true">[^<]*</span><span class="sr-only">[^<]*</span>',
                                     'data-stars="1"><span aria-hidden="true">★ Warm-up &middot; grades 1–3</span>'
                                     '<span class="sr-only">Difficulty: 1 of 3, Warm-up, grades 1–3</span>', name=f"{PT}'s hub card says ★")
        plants = {
            f"{PT}'s hub card says ★": (room_js, dict(pages, hub=pc.apply_plant(pages["hub"], hub_card, one_star, name=f"{PT}'s hub card says ★")),
                                        f"{PT}'s card says"),
            "a lock's grade removed": (dict(room_js, **{PT: pc.apply_re_plant(room_js[PT], r"\n      grade: \d+,", "", name="a lock's grade removed")}),
                                       pages, "with no grade"),
        }
        star_key = re.search(r"<p [^>]*data-star-key[^>]*>.*?</p>", pages["hub"], re.S)
        if star_key is None:
            raise pc.StalePlant("the hub's star key saying grades 4–6", "the hub has no data-star-key line")
        key_name = "the hub's star key saying grades 4–6"
        key_mismatch = check_star_key(dict(pages, hub=pc.apply_plant(pages["hub"], star_key.group(0), pc.apply_plant(
            star_key.group(0), "Core, grades 4–5</span>", "Core, grades 4–6</span>", name=key_name), name=key_name)))
        if not any("the star key says" in g for g in key_mismatch):
            problems.append(f"planted fault NOT caught: the hub's star key saying grades 4–6 "
                            f"(the star-key check found {key_mismatch or 'nothing'})")
        # STARTER-LABEL: a label chip on an unlabelled room's card, and a star chip on a labelled room's card.
        label_chip = ('<span class="chip" data-label="starter"><span aria-hidden="true">Starter</span>'
                      '<span class="sr-only">Level: Starter</span></span>')
        star_chip = re.search(r'<span class="chip" data-stars="\d">.*?</span></span>', hub_card, re.S).group(0)
        name = f"a label chip on {PT}'s card, which has no label"
        plants[name] = (room_js, dict(pages, hub=pc.apply_plant(pages["hub"], hub_card, pc.apply_plant(hub_card, star_chip, label_chip, name=name), name=name)),
                        "shows a label chip, but the room has no label")
        name = "a star chip on the card of a labelled room"
        plants[name] = (dict(room_js, **{PT: pc.apply_plant(room_js[PT], "\n  level:", "\n  label: 'Starter',\n  level:", name=name)}),
                        pages, "carries data-stars")
        # STARTER-FIRST: a Starter room's card after a starred room's card, and a label with no rank.
        starters = [s for s in live if room_label(room_js[s]) == "Starter"]
        starter_line = ""
        if starters:
            st = starters[0]
            first_star = next(s for s in re.findall(CARD["hub"][0], pages["hub"]) if s in live and s != st
                              and room_label(room_js[s]) is None)
            plants["a Starter card placed after a starred card on the hub"] = (
                room_js, dict(pages, hub=swap_cards(pages["hub"], st, first_star, HUB_CARD)),
                "hub: cards are not in rating order")
        else:
            starter_line = " (the Starter-order plant needs a Starter room, and none is live)"
        name = "a label other than Starter, which has no rank"
        plants[name] = (dict(room_js, **{PT: pc.apply_plant(room_js[PT], "\n  level:", "\n  label: 'Beginner',\n  level:", name=name)}),
                        pages, "needs a ruling")
        for what, (rj, pg, expect) in plants.items():
            got = check_ratings(rj, live, pg, rating_js)
            if not any(expect in g for g in got):
                problems.append(f"planted fault NOT caught: {what} (the rating check found {got or 'nothing'})")
        plant_line = (f"planted faults caught (built from {PT}): " + "; ".join(plants)
                      + "; the hub's star key saying grades 4–6" + starter_line)
    except pc.StalePlant as exc:
        problems.append(str(exc))
        plant_line = "planted faults: STALE PLANT (see above)"


# Credit faults (ROOM-CREDIT v2): each must be caught, or the credit rule has stopped working.
credited = sorted(s for s in live if room_credit(room_js[s]))
credit_plants = {}


def hub_note_of(slug):
    card = re.search(HUB_CARD % slug, pages["hub"], re.S)
    note = card and re.match(NOTE["hub"], pages["hub"][card.end():], re.S)
    return note.group(0) if note else None


noted = [s for s in credited if hub_note_of(s)]
if noted and "rugby-mud" in live and not room_credit(room_js["rugby-mud"]):
    c0 = noted[0]
    hub_note = hub_note_of(c0)
    credit_plants[f"{c0}'s hub note reworded"] = (
        room_js, dict(pages, hub=pages["hub"].replace(hub_note, hub_note.replace("Want something built?", "Want one?"), 1)),
        f"hub: {c0}'s card note reads")
    credit_plants[f"{c0}'s credit removed from its room.js"] = (
        dict(room_js, **{c0: re.sub(r'\n  credit: "[^"]*",', "", room_js[c0], count=1)}), pages,
        f"{c0}'s card carries a note, but the room has no credit")
    credit_plants["a credit given to Rugby Mud, whose cards have no note"] = (
        dict(room_js, **{"rugby-mud": room_js["rugby-mud"].replace("\n  level:", '\n  credit: "Planted.",\n  level:', 1)}),
        pages, "rugby-mud has a credit but its card has no note")
for what, (rj, pg, expect) in credit_plants.items():
    got = check_credits(rj, live, pg, rating_js)
    if not any(expect in g for g in got):
        problems.append(f"planted fault NOT caught: {what} (the credit check found {got or 'nothing'})")
if len(credit_plants) != 3:
    problems.append(f"credit plants: expected 3, built {len(credit_plants)} (need a credited room and an uncredited rugby-mud)")
credit_line = ("credits: " + ", ".join(f"{s} {room_credit(room_js[s])!r}" for s in credited)
               + "; faults caught: " + "; ".join(credit_plants))

# Front-page faults (ESC-BAND-SLIM): each must be caught, or the front-page rule has stopped working.
FRONT_CARD = r'  <a class="esc-card" href="escape-rooms/%s/".*?</a>\n'
hub_seq = [s for s in re.findall(CARD["hub"][0], pages["hub"]) if s in live]
front_seq = [s for s in re.findall(CARD[FRONT][0], pages[FRONT]) if s in live]
order_plants = {}
try:
    fp = pages[FRONT]
    if len(front_seq) < 2:
        raise pc.StalePlant("the front-page plants", f"the front page features {len(front_seq)} live room(s); they need two or more")
    first, mid, last = front_seq[0], front_seq[len(front_seq) // 2], front_seq[-1]
    card = {s: re.search(FRONT_CARD % s, fp, re.S).group(0) for s in (first, mid, last)}
    stars = {s: room_rating([g for _, g in lock_grades(room_js[s])])[0] for s in live if all(g for _, g in lock_grades(room_js[s]))}
    # A second room in the middle card's band: a live, unlabelled hub room not on the front page.
    twin = next((s for s in hub_seq if s not in front_seq and room_label(room_js[s]) is None and stars.get(s) == stars[mid]), None)
    if twin is None:
        raise pc.StalePlant("a second card in one band", f"no other live room shares {mid}'s band")
    twin_card = card[mid].replace(f'escape-rooms/{mid}/', f'escape-rooms/{twin}/').replace(
        f'data-mfg-item="{mid}"', f'data-mfg-item="{twin}"')
    n = len(live)
    rc = f'data-room-count="{n}"'
    order_plants["a fourth card"] = (
        pc.apply_plant(fp, card[mid], card[mid] + twin_card, name="a fourth card"), "cards, want exactly")
    order_plants["two cards in one band"] = (
        pc.apply_plant(fp, card[last], twin_card, name="two cards in one band"), "cards in the")
    order_plants["a band missing"] = (
        pc.apply_plant(fp, card[last], "", name="a band missing"), "no card in the")
    order_plants["cards out of hub order"] = (
        swap_cards(fp, first, last), "room order differs from the hub's")
    order_plants["data-room-count wrong"] = (
        pc.apply_plant(fp, rc, f'data-room-count="{n + 1}"', name="data-room-count wrong"), "data-room-count is")
    order_plants["the lede's number word wrong"] = (
        pc.apply_re_plant(fp, r'(<p class="esc-lede"[^>]*>\s*)[A-Za-z-]+( narrative rooms)',
                          r"\g<1>%s\g<2>" % number_word(n + 1).capitalize(), name="the lede's number word wrong"), "the lede says")
    order_plants["the button's number word wrong"] = (
        pc.apply_re_plant(fp, r'(data-mfg-item="open-all">Open all )[A-Za-z-]+( rooms)',
                          r"\g<1>%s\g<2>" % number_word(n - 1), name="the button's number word wrong"), "the button says")
    for what, (pg, expect) in order_plants.items():
        got = (check_ratings(room_js, live, dict(pages, **{FRONT: pg}), rating_js) + check_room_count(live, pg))
        if not any(expect in g for g in got):
            problems.append(f"planted fault NOT caught: {what} (the front-page checks found {got or 'nothing'})")
except pc.StalePlant as exc:
    problems.append(str(exc))
if len(order_plants) != 7:
    problems.append(f"front-page plants: expected 7, built {len(order_plants)}")
order_line = (f"front page: {', '.join(front_seq)} (one per star band, in hub order), data-room-count {len(live)}; "
              "faults caught: " + "; ".join(order_plants))


# ---- a true minus sign (TRUE-MINUS, Jon, 5 Nov 2026) --------------------------
# Every string a room shows (clues, briefs, hints, solves, feedback, the stakes and win, which the teacher page and the
# pack print too) is rendered with every set of every lock it uses, through format_token(), the rule the room engine,
# the teacher page and the pack share. An ASCII hyphen-minus directly before a digit then fails: a negative number
# prints with U+2212. Authored prose that means a hyphen ("Form R-1") is listed in MINUS_WARN (a shrink-only warn
# list, canon §7.8.4): a listed hit warns, an unlisted one fails, and an entry that no longer matches fails as stale.
MINUS_WARN = BASE / "scripts" / "escape-minus-warn.json"
HYPHEN_DIGIT = re.compile(r"-(?=\d)")


def room_strings(js):
    """Every string literal in a room.js outside its variant libraries and comments, as (field, text); a chain of
    literals joined by + is one string. field is the key the chain is the value of, or None (an array element)."""
    out, i, n = [], 0, len(js)
    depth = 0               # inside `variants: [`, the bracket depth; 0 outside
    chain, chain_field, joinable, field = None, None, False, None
    unesc = re.compile(r"\\(u[0-9a-fA-F]{4}|x[0-9a-fA-F]{2}|.)", re.S)
    simple = {"n": "\n", "t": "\t", "r": "\r", "b": "\b", "f": "\f", "v": "\v", "0": "\0"}

    def decode(body):
        def one(m):
            e = m.group(1)
            if e[0] in "ux" and len(e) > 1:
                return chr(int(e[1:], 16))
            return simple.get(e, e)
        return unesc.sub(one, body)

    def close():
        nonlocal chain
        if chain is not None and not depth:
            out.append((chain_field, chain))
        chain = None

    while i < n:
        c = js[i]
        if js.startswith("/*", i):
            end = js.find("*/", i + 2)
            i = n if end < 0 else end + 2
            continue
        if js.startswith("//", i):
            i = js.find("\n", i)
            i = n if i < 0 else i
            continue
        if c in "'\"`":
            j = i + 1
            while js[j] != c:
                j += 2 if js[j] == "\\" else 1
            text = decode(js[i + 1:j])
            if chain is not None and joinable:
                chain += text
            else:
                close()
                chain, chain_field = text, field
            joinable, field, i = False, None, j + 1
            continue
        if c == "+" and chain is not None:
            joinable = True
        elif not c.isspace():
            close()
            joinable = False
            m = re.match(r"(\w+)\s*:", js[i:i + 64])
            if m:
                field = m.group(1)
                if field == "variants" and re.match(r"variants\s*:\s*\[", js[i:]):
                    depth = 1
                    i = js.index("[", i) + 1
                    field = None
                    continue
                i += len(m.group(0))
                continue
            if depth:
                depth += (c == "[") - (c == "]")
            field = None if c in ",[]{}()" else field
        i += 1
    close()
    return out


SKIP_FIELDS = {"id", "key", "slug", "art", "level", "kind", "format"}   # identifiers, never shown as prose


def minus_hits(js, libs, fmt=format_token):
    """Each (field, rendered text, hit index) where a rendered string has an ASCII hyphen-minus before a digit.
    libs maps a lock key to its variant library; a string is rendered with every combination of the sets of the
    locks whose tokens it uses."""
    hits = []
    for field, text in room_strings(js):
        if field in SKIP_FIELDS:
            continue
        keys = sorted({k for k in re.findall(r"\{\{([\w-]+)\.", text) if k in libs})
        renders = set()
        for combo in itertools.product(*[libs[k] for k in keys]):
            sets = dict(zip(keys, combo))
            renders.add(re.sub(r"\{\{([\w-]+)\.([\w-]+)\}\}",
                               lambda m: fmt(sets[m.group(1)][m.group(2)])
                               if m.group(1) in sets and m.group(2) in sets[m.group(1)] else m.group(0), text))
        for out_text in sorted(renders):
            hits += [(field, out_text, m.start()) for m in HYPHEN_DIGIT.finditer(out_text)]
    return hits


def room_libs(js):
    ids = re.findall(r"\n      id: '([^']+)'", js)
    keys = re.findall(r"\n      key: '([^']+)'", js)
    return {k: verified.get(lid) or [{}] for lid, k in zip(ids, keys)}


def check_minus(rooms, warn_entries, fmt=format_token):
    """(problems, warnings, listed entries that matched) for the true-minus rule over rooms {slug: room.js}."""
    probs, warns, used = [], [], set()
    for slug in sorted(rooms):
        for field, text, at in minus_hits(rooms[slug], room_libs(rooms[slug]), fmt):
            listed = [e for e, w in enumerate(warn_entries) if w["room"] == slug and any(
                p <= at < p + len(w["text"]) for p in [m.start() for m in re.finditer(re.escape(w["text"]), text)])]
            where = f"{slug} {field or 'list item'}: {text[max(0, at - 24):at + 8]!r}"
            if listed:
                used.update(listed)
                warns.append(f"{where}: an ASCII hyphen before a digit, listed in {MINUS_WARN.name} ({warn_entries[listed[0]]['why']})")
            else:
                probs.append(f"{where}: an ASCII hyphen-minus before a digit; a negative number prints with U+2212 "
                             f"(format_token / formatToken)")
    for e, w in enumerate(warn_entries):
        if e not in used and w["room"] in rooms:
            probs.append(f"stale entry in {MINUS_WARN.name}: {w['room']} {w['text']!r} no longer matches; remove it")
    return probs, warns, used


minus_warn = json.loads(MINUS_WARN.read_text(encoding="utf-8"))["entries"]
live_js = {s: room_js[s] for s in live}
got, minus_warnings, _ = check_minus(live_js, minus_warn)
problems += got
warnings += minus_warnings
minus_strings = sum(len(room_strings(live_js[s])) for s in live_js)

# Planted: each must be caught, or the rule has stopped working.
minus_plants = {}
neg_rooms = sorted(s for s in live_js if any(isinstance(v, (int, float)) and v < 0
                                             for lib in room_libs(live_js[s]).values() for var in lib for v in var.values()))
if neg_rooms:
    minus_plants[f"{neg_rooms[0]}'s tokens printed with str() (a hyphen)"] = (
        {neg_rooms[0]: live_js[neg_rooms[0]]}, lambda v: str(v), "an ASCII hyphen-minus before a digit")
else:
    problems.append("STALE PLANT: the true-minus token plant needs a live room with a negative token, and none has one")
pr = sorted(live_js)[0]
try:
    minus_plants[f"an authored \"from -5\" in {pr}'s title"] = (
        {pr: pc.apply_re_plant(live_js[pr], r"\n  title: '", "\n  title: 'from -5 ", name="an authored -5")},
        format_token, "an ASCII hyphen-minus before a digit")
except pc.StalePlant as exc:
    problems.append(str(exc))
for what, (rooms, fmt, expect) in minus_plants.items():
    got, _, _ = check_minus(rooms, minus_warn, fmt)
    if not any(expect in g for g in got):
        problems.append(f"planted fault NOT caught: {what} (the true-minus check found {got or 'nothing'})")
stale = [{"room": pr, "text": "no such text -9", "why": "planted"}]
got, _, _ = check_minus({pr: live_js[pr]}, stale)
if not any("stale entry" in g for g in got):
    problems.append(f"planted fault NOT caught: a stale {MINUS_WARN.name} entry (the true-minus check found {got or 'nothing'})")
minus_plants["a stale warn-list entry"] = None
minus_line = (f"true minus: {minus_strings} strings in {len(live_js)} live rooms, every set rendered; "
              f"{len(minus_warnings)} listed in {MINUS_WARN.name}; faults caught: " + "; ".join(minus_plants))


# ---- every set, re-checked (ESCAPE-SET-CHECKS) -------------------------------
def check_sets(slug, lock_ids, library):
    """(problems, sets that passed) for one room: every set of every lock through escape_set_checks.check()."""
    out, passed = [], 0
    for lid in lock_ids:
        if not covered(lid):
            out.append(f"{slug}/{lid}: {NO_CHECK} (no entry in scripts/escape_set_checks.py), so its sets are unchecked")
            continue
        for i, var in enumerate(library.get(lid, [])):
            reason = check(lid, var)
            if reason:
                out.append(f"{slug}/{lid}: set {i} fails the check \"{reason}\"")
            else:
                passed += 1
    return out, passed


set_counts = {}
for slug in sorted(live):
    got, set_counts[slug] = check_sets(slug, re.findall(r"\n      id: '([^']+)'", room_js[slug]), verified)
    problems += got

# Planted: each broken set must fail with its check, through the same function, and its good original pass.
broken_cases = json.loads(BROKEN_SETS.read_text(encoding="utf-8"))["cases"]
for case in broken_cases:
    lid = case["lock"]
    got, _ = check_sets("fixture", [lid], {lid: [case["broken"]]})
    if not any(case["expect"] in g for g in got):
        problems.append(f"planted fault NOT caught: {case['why']} ({lid}; expected \"{case['expect']}\", "
                        f"the set check found {got or 'nothing'})")
    if case["good"] is not None:
        got, _ = check_sets("fixture", [lid], {lid: [case["good"]]})
        if got:
            problems.append(f"planted fault's good original fails: {lid} ({got})")

# ---- the compass lock's misconceptions (COMPASS-ROSE, 3 Dec 2026) -----------------------------------------------
# Big School Begins' compass lock has two named mistakes: the anticlockwise turn (`miss`, 360 - answer) and the bearing
# of the next stop (`misses`, engine.js: north 0 or 360, then 45 a point clockwise), the bearing listed only where it
# is neither the answer nor the anticlockwise miss, each with Daisy's line (Jon, 3 Dec 2026 17:51). Static: every set.
# In Chromium (run as a script, not when build_pack.py imports this file): a bearing setting shows Daisy's bearing
# line in every set that lists one, the anticlockwise one its own line and another wrong setting the plain wrong
# line, each costing the room's penalty and sending question_answered exactly as before; and a single-miss room's
# dial or slider lock marks, shows and sends as it always has. Planted: the bearing miss off by 45; the line
# missing; the engine reading `misses` before `miss` and giving every lock one (a single-miss room changed).
COMPASS_ROOM, COMPASS_LOCK = "big-school-begins", "library-compass-turn"
BEARING_TITLE = "Daisy points at the card, then at the rose."
BEARING_SAYS = ("&ldquo;That&rsquo;s where we&rsquo;re going, not how far we turn. Count the points from where "
                "you&rsquo;re facing.&rdquo;")


def compass_faults(library):
    """Every compass set's answer, anticlockwise miss and bearing misses, and the bearing line on each."""
    out = []
    for i, v in enumerate(library):
        where = f"set {i} ({v.get('from')} to {v.get('to')})"
        steps = (COMPASS.index(v["to"]) - COMPASS.index(v["from"])) % 8
        if v.get("answer") != 45 * steps:
            out.append(f"{where}: answer {v.get('answer')}, but the clockwise turn is {45 * steps}")
        if v.get("miss") != 360 - 45 * steps:
            out.append(f"{where}: anticlockwise miss {v.get('miss')}, want {360 - 45 * steps}")
        b = 45 * COMPASS.index(v["to"])
        want = [x for x in ([0, 360] if b == 0 else [b]) if x not in (45 * steps, 360 - 45 * steps)]
        got = [m.get("value") for m in v.get("misses") or []]
        if got != want:
            out.append(f"{where}: bearing misses {got}, want {want}")
        for m in v.get("misses") or []:
            if m.get("title") != BEARING_TITLE or m.get("says") != BEARING_SAYS:
                out.append(f"{where}: misconception {m.get('value')} does not carry Daisy's bearing line")
    return out


compass_lib = verified.get(COMPASS_LOCK, [])
if len(compass_lib) != 8:
    problems.append(f"{COMPASS_ROOM}/{COMPASS_LOCK}: {len(compass_lib)} sets, want the eight")
problems += [f"{COMPASS_ROOM}/{COMPASS_LOCK}: {f}" for f in compass_faults(compass_lib)]
compass_with = [v for v in compass_lib if v.get("misses")]
compass_plants = {}
if compass_with:
    first = compass_lib.index(compass_with[0])
    off = json.loads(json.dumps(compass_lib))
    off[first]["misses"][0]["value"] += 45
    compass_plants["the bearing miss off by 45"] = compass_faults(off)
    lineless = json.loads(json.dumps(compass_lib))
    del lineless[first]["misses"][0]["says"]
    compass_plants["the line missing"] = compass_faults(lineless)
for name, got in compass_plants.items():
    if not got:
        problems.append(f"planted fault NOT caught: compass lock, {name}")
compass_line = (f"compass lock: {len(compass_lib)} sets, {len(compass_with)} with the bearing misconception "
                f"({', '.join(v['from'] + ' to ' + v['to'] + ' ' + '/'.join(str(m['value']) for m in v['misses']) for v in compass_with)}); "
                f"faults caught: {', '.join(n for n, g in compass_plants.items() if g)}")

# In Chromium: what a student sees and what is sent.
PIN = """(([lock, keep]) => {
  let r;
  Object.defineProperty(window, 'ROOM', { configurable: true, get: () => r, set: (v) => {
    const l = v.locks.find(x => x.id === lock);
    l.variants = [l.variants[keep]];
    r = v;
  }});
})(%s)"""
ATTEMPT = """async (val) => {
  const n = document.getElementById('num');
  n.value = String(val); n.dispatchEvent(new Event('input'));
  window.__sent = [];
  document.getElementById('setBtn').click();
  const fb = document.getElementById('fb'), b = fb ? fb.querySelector('b') : null;
  return { kind: fb ? fb.className : '', head: b ? b.textContent : '', text: fb ? fb.textContent : '',
           flash: (document.getElementById('penaltyFlash') || {}).textContent || '', sent: window.__sent };
}"""
TEXT = "(html) => { const d = document.createElement('div'); d.innerHTML = html; return d.textContent; }"


def single_miss_lock():
    """(room, lock id, set index, answer, miss, another wrong setting) for the first live room other than this one
    with a dial or slider lock whose first set has a miss and a missTitle with no tokens, and no `misses`."""
    for slug in sorted(live):
        if slug == COMPASS_ROOM:
            continue
        js = room_js[slug]
        for lid in re.findall(r"\n      id: '([^']+)'", js):
            block = js.split("id: '" + lid + "'", 1)[1]
            ins = re.search(r"instrument:\s*\{([^\n]*)\}", block)
            title = re.search(r"missTitle:\s*'((?:[^'\\]|\\.)*)'", block)
            lib = verified.get(lid) or []
            if not ins or not title or "{{" in title.group(1) or not lib or "misses" in block.split("hints:", 1)[0]:
                continue
            kind = re.search(r"kind:\s*'(\w+)'", ins.group(1))
            if not kind or kind.group(1) not in ("dial", "slider"):
                continue
            try:
                lo, hi, step = (float(re.search(k + r":\s*([\d.]+)", ins.group(1)).group(1)) for k in ("min", "max", "step"))
            except AttributeError:
                continue
            v = lib[0]
            if not isinstance(v.get("miss"), (int, float)) or v.get("misses"):
                continue
            grid = [round(lo + k * step, 6) for k in range(int(round((hi - lo) / step)) + 1)]
            other = next((g for g in grid if abs(g - v["answer"]) > 1e-9 and abs(g - v["miss"]) > 1e-9), None)
            return slug, lid, 0, v["answer"], v["miss"], other
    return None


def compass_browser(engine_js=None):
    """(faults, what was played): the bearing line in every set that has one, and a single-miss room unchanged."""
    import importlib.util
    from playwright.sync_api import sync_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    spec = importlib.util.spec_from_file_location("teacher_invite", BASE / "scripts" / "check-teacher-invite.py")
    ti = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ti)
    faults, played = [], 0
    plays = [(COMPASS_ROOM, COMPASS_LOCK, i, v) for i, v in enumerate(compass_lib) if v.get("misses")]
    single = single_miss_lock()
    if single is None:
        return ["no single-miss dial or slider lock found to hold unchanged"], 0
    proc, base = ti._serve(BASE)
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for slug, lid, keep, v in plays + [(single[0], single[1], single[2], None)]:
                ctx = browser.new_context(viewport={"width": 1280, "height": 900})
                ctx.route(lambda u: not u.startswith(base), lambda r: r.abort())
                if engine_js is not None:
                    ctx.route(re.compile(r"/escape-rooms/assets/engine\.js(\?.*)?$"), lambda r: r.fulfill(
                        status=200, content_type="application/javascript; charset=utf-8", body=engine_js))
                ctx.add_init_script(PIN % json.dumps([lid, keep]))
                page = ctx.new_page()
                page.goto(base + "/escape-rooms/%s/" % slug, wait_until="load", timeout=20000)
                page.evaluate("() => { window.__sent = []; window.mfg = (n, p) => window.__sent.push([n, JSON.parse(JSON.stringify(p))]); }")
                page.click("#startBtn")
                room = page.evaluate("() => ({ slug: ROOM.slug, level: ROOM.level, penalty: ROOM.penalty || 45 })")
                idx = page.evaluate("(id) => ROOM.locks.findIndex(l => l.id === id)", lid)
                lock = page.evaluate("(i) => ({ t: ROOM.locks[i].missTitle || '', s: ROOM.locks[i].missSays || '' })", idx)
                page.click('[data-lock="%d"]' % idx)
                page.wait_for_timeout(100)
                miss_head = page.evaluate(TEXT, lock["t"])
                if v is not None:
                    tries = [(m["value"], "bearing") for m in v["misses"]] + [(v["miss"], "anticlockwise")]
                    other = next(g for g in range(0, 361, 45) if g not in [v["answer"], v["miss"]] + [m["value"] for m in v["misses"]])
                    tries.append((other, "wrong"))
                    bearing = (page.evaluate(TEXT, BEARING_TITLE), page.evaluate(TEXT, BEARING_SAYS))
                else:
                    tries = [(single[4], "miss"), (single[5], "wrong")]
                where = "%s/%s set %d" % (slug, lid, keep)
                for val, what in tries:
                    got = page.evaluate(ATTEMPT, val)
                    played += 1
                    tag = "%s: %s %s" % (where, what, val)
                    if what == "bearing" and not ("near" in got["kind"] and got["head"] == bearing[0] and bearing[1] in got["text"]):
                        faults.append("%s did not show Daisy's bearing line (%s: %s)" % (tag, got["kind"], got["text"][:70]))
                    if what in ("anticlockwise", "miss") and not ("near" in got["kind"] and got["head"] == miss_head):
                        faults.append("%s did not show the lock's own misconception line (%s: %s)" % (tag, got["kind"], got["text"][:70]))
                    if what == "wrong" and "bad" not in got["kind"]:
                        faults.append("%s was not marked plainly wrong (%s)" % (tag, got["kind"]))
                    if got["flash"] != "−%d seconds" % room["penalty"]:
                        faults.append("%s cost %r, not the room's penalty" % (tag, got["flash"]))
                    sent = {"game_slug": room["slug"], "level": room["level"], "correct": False,
                            "question_index": idx + 1, "question_id": lid, "detail": lid}
                    want = [["question_answered", {k: x for k, x in sent.items() if x is not None}]]
                    if got["sent"] != want:
                        faults.append("%s sent %s, want %s" % (tag, json.dumps(got["sent"]), json.dumps(want)))
                ctx.close()
            browser.close()
    finally:
        proc.terminate()
    return faults, played


def plant_misses_first(src):
    """The engine change applied to every lock: `misses` read before `miss`, and a lock without the list given one
    built from its `miss` with no line of its own, so a single-miss room shows the generic line."""
    old = "    var list = v.misses !== undefined ? v.misses : l.misses;\n"
    assert src.count(old) == 1, "plant: the misses line was not found"
    src = src.replace(old, old + "    if (!Array.isArray(list)) list = [{ value: v.miss !== undefined ? v.miss : l.miss }];\n", 1)
    old = "    if (isMisconception(l, value)) {\n"
    assert src.count(old) == 1, "plant: the marking line was not found"
    return src.replace(old, "    if ((other = otherMiss(l, value))) {\n      feedback('near', fill(other.title || "
                       "'That is the mistake the room is waiting for.'), fill(other.says), !!l.missArt);\n    } else "
                       "if (isMisconception(l, value)) {\n", 1)


if __name__ == "__main__":
    got, n = compass_browser()
    problems += ["compass lock in Chromium: " + f for f in got]
    planted, _ = compass_browser(plant_misses_first((ROOMS / "assets" / "engine.js").read_text(encoding="utf-8")))
    if not any(COMPASS_ROOM not in f for f in planted):
        problems.append("planted fault NOT caught: the engine change altering a single-miss room (found: %s)"
                        % ("; ".join(planted[:2]) or "nothing"))
    else:
        compass_line += ", a single-miss room changed by the engine"
    compass_line += f"; in Chromium {n} settings played, each as it should be" if not got else ""

print(f"locks checked: {locks_seen}")
print(f"variants checked: {sum(len(v) for v in verified.values())}")
print("difficulty (hardest lock's grade):")
for slug, (stars, name, gr) in star_report.items():
    print(f"  {slug:<20} {'★' * stars:<3} {name} (grades {gr})")
print(plant_line)
print(order_line)
print(credit_line)
print(minus_line)
print(compass_line)
print("verified sets per live room (every set re-checked by scripts/escape_set_checks.py):")
for slug, n in set_counts.items():
    print(f"  {slug:<20} {n:>4}")
print(f"  {'total':<20} {sum(set_counts.values()):>4}  in {len(set_counts)} live rooms")
for slug in sorted(set(room_js) - live):
    print(f"  {slug:<20}  not checked (withdrawn)")
print(f"broken sets planted: {len(broken_cases)}, from {BROKEN_SETS.relative_to(BASE).as_posix()}; each must fail")
print("cross-lock collisions (VALID draws per room):")
for line in collision_report:
    print("  " + line)
print("herring-answer collision plant: " + (herring_plant or "NOT RUN"))
if warnings:
    print(f"warnings: {len(warnings)}")
    for w in warnings:
        print("  -", w)
if pending_art:
    print(f"pending art: {len(pending_art)} (tracked in docs/escape-room-image-prompts.md)")
    for a in pending_art:
        print("  -", a)
if problems:
    print("PROBLEMS:")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("every room agrees with the audited bank and with variants.json; "
      "all tokens resolve" + ("" if pending_art else "; all art present"))
