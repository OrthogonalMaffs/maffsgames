#!/usr/bin/env python3
# ci-shards: Start pictures (every listed game opens with its own start art or its cover from docs/art/covers/, written once into its start container; the file present, one picture, the shared stylesheet linked; planted faults caught) | --ci | 2
# ci-deps: games/ docs/art/covers/ schools/assets/start-art.css docs/rules/game-roster.md scripts/check-meta.py
# ci-deps: per-page
"""Write every game's start-screen cover, and check them (contract START-PICTURES, 11 Dec 2026).

    python scripts/apply-start-art.py              # write
    python scripts/apply-start-art.py --check      # report; exit 1 on any fault (CI)
    python scripts/apply-start-art.py --selftest   # planted faults, each must be caught

THE RULE. Every game in the roster's listed sections opens with a picture: its own start art (an <img> that is
class="start-art" or src="assets/start.*", or a page named in OWN_ART) or, if it has none, exactly

    <img class="start-art" src="/docs/art/covers/<slug>-600.webp" srcset="<slug>-600.webp 600w, <slug>.webp 1200w" sizes="(max-width: 700px) 100vw, 600px"
         width="1200" height="630" alt="" decoding="async">

immediately BEFORE its start container's start-note mount (<div class="maffs-start-note" data-maffs-start-note></div>,
the container's last child, canon 7.5.4), so after its title, level picker and Start control, with /schools/assets/start-art.css
linked once in <head>. Jon, 12 Dec 2026: a cover above Start pushed Start below the fold on laptops and (with a phone's
smaller screen) on phones, so no picture that is worth showing could fit; a cover below Start never can. alt is empty: the
start screen's title names the game. The covers are docs/art/covers/<slug>-600.webp and <slug>.webp (1200), read-only here.

THE START CONTAINER is the one element with id menu, startScreen, menuScreen or start-screen (in that order) when
exactly one of the four exists and it is not hidden at load; otherwise the page has an entry in CONTAINERS (slug ->
selector, "#id" or ".class", the first match), added by hand after reading that page. A page with no start screen at all
(the board is live at load) is in PARKED with its reason: it gets no picture, and --check reports it.

A game whose picture would push its first control below the fold on a phone is in CAPS (slug -> "short", "none", "none-short" or
"hide"): the script writes data-start-art on its img and start-art.css caps or hides it (tiers in start-art.css).

--check fails: a listed game with neither its own art, a cover picture nor a PARKED entry; a cover picture whose file
does not exist; a page with its own art and a cover picture too; a second cover picture; a cover picture that is not
immediately before the container's mount (whitespace and comments between allowed; a page in LAID_OUT places its own), or a cover page with no mount or two; a cover page without the stylesheet link. The write is idempotent.
"""
import argparse
import importlib.util
import json
import pathlib
import re
import sys

import bank_common as bc

BASE = pathlib.Path(__file__).resolve().parent.parent
COVERS = "docs/art/covers"
COVERS_JSON = COVERS + "/covers.json"
CSS_HREF = "/schools/assets/start-art.css"
CSS_LINK = '<link rel="stylesheet" href="%s">' % CSS_HREF
STYLE_BLOCK = re.compile(r"<style\b[^>]*>(.*?)</style\s*>", re.I | re.S)
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)
CSS_RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")
START_ART_CLASS = re.compile(r"\.start-art(?![\w-])")
COVER_FIT = re.compile(r"(?:^|;)\s*object-fit\s*:\s*cover\s*(?:!\s*important\s*)?(?:;|$)", re.I)
# Pages that lay their cover out themselves, beside their opening text (slug -> why). The one cover, its file and the stylesheet
# are still required; only its place in the container is the page's own. A page joins only with a layout Jon has played.
LAID_OUT = {
    "rtfq": "the cover sits beside the intro and the answer paper (RTFQ-PAPER; Jon approved listing it so, 30 Dec 2026)",
    "bigger-bit": "the cover is Jon's start picture, laid out with the stage list and the intro (Jon played it so and approved listing it, 2 Jan 2027)",
}
IDS = ("menu", "startScreen", "menuScreen", "start-screen")

# Pages whose start container is not one of IDS (or is not the first screen shown): slug -> "#id" or ".class".
# Mapped by hand after reading each page (11 Dec 2026).
CONTAINERS = {
    "chart-interrogator": "#selector",     # the type/level chooser, shown at load
    "tax-theft": "#diffScreen",            # the salary-band chooser, shown at load
    "trig-wars": ".briefing",              # the Mission Briefing dialog, open on a first visit
}
# Pages with no start screen: the board is live at load, so there is nowhere to put a start picture without new markup.
PARKED = {
    "equatle": "the daily board is live at load; no start screen",
    "factor-theorem": "opens on the Learn tab, no start screen",
    "how-many-parts": "its verifier forbids an image file in the page (verify-how-many-parts.py); an owner decision, not this script's",
}
# Pages with start art that this script's own-art test cannot see (an <img> without class start-art or assets/start.*).
OWN_ART = {
    "i-found-a-mark": "the living-room scene (assets/scene.webp) on its menu",
    "who-ate-all-the-pies": "Jon's pie stall (assets/stall.webp) on its start screen, held by verify-who-ate-all-the-pies.py",
    "maffscards": "Jon's start art, drawn in the page (#mcArt), held by verify-maffscards.py",
    "some-thingies": "the thingies' crowd, drawn in the page, held by verify-some-thingies.py",
}
# The CSS selector that matches each OWN_ART page's start art (read from its page, 12 Dec 2026, contract START-LAPTOP-2): the laptop
# gate in measure-phone-fit.py hides it to see whether the picture is what pushes Start below the fold. A page with an
# <img class="start-art"> or src="assets/start.*" needs none; --check fails an OWN_ART slug without an entry, or an entry
# that matches nothing on its page.
OWN_ART_SELECTOR = {
    "i-found-a-mark": ".sofa-img",
    "who-ate-all-the-pies": ".stall-art",
    "maffscards": "#mcArt",
    "some-thingies": "#crowdStart",
}
# Pages whose picture is capped or hidden (tiers in start-art.css: short, none, none-short, hide): slug -> tier. EMPTY since 12 Dec 2026
# (contract START-LAPTOP-3, Jon's ruling 09:09): the cover now sits below Start, just before the start-note mount, so it can
# no longer push Start or a picker below the fold. Measured 12 Dec 2026 with every tier cleared and the covers in their new
# place (draft run, local Chromium 158; normal mode with fallback fonts, Aa with the real ones): at 320x568, 375x667, 390x844 and
# 360x780, every game whose Start or picker was below the fold had it there with no picture at all (a tall start screen, not
# the picture's doing), and no start screen scrolled sideways except the games already on the sideways lists. All 54 earlier
# entries (50 "none", 4 "short") were therefore removed. A tier comes back only with a measured problem in this comment.
CAPS = {}

OWN_IMG = re.compile(r'<img\b[^>]*?(?:\bclass="[^"]*\bstart-art\b[^"]*"|\bsrc="assets/start\.[a-z]+")[^>]*>', re.I)
COVER_IMG = re.compile(r'[ \t]*<img\b[^>]*\bsrc="/' + re.escape(COVERS) + r'/[^"]*"[^>]*\bclass="start-art"[^>]*>[ \t]*\n?|'
                       r'[ \t]*<img\b[^>]*\bclass="start-art"[^>]*\bsrc="/' + re.escape(COVERS) + r'/[^"]*"[^>]*>[ \t]*\n?', re.I)
CSS_ANY = re.compile(r'[ \t]*<link\b[^>]*start-art\.css[^>]*>[ \t]*\n?', re.I)
MASK = re.compile(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", re.I | re.S)


MOUNT_RE = re.compile(r'<div\b[^>]*\bdata-maffs-start-note\b[^>]*>', re.I)


def cover_file(slug, w=600):
    """The 600-wide cover is <slug>-600.webp; the 1200-wide one is <slug>.webp."""
    return "%s/%s-600.webp" % (COVERS, slug) if w == 600 else "%s/%s.webp" % (COVERS, slug)


def expected_img(slug):
    s = ('<img class="start-art" src="/%s" srcset="/%s 600w, /%s 1200w" sizes="(max-width: 700px) 100vw, 600px" '
         'width="1200" height="630" alt="" decoding="async"') % (cover_file(slug), cover_file(slug), cover_file(slug, 1200))
    if slug in CAPS:
        s += ' data-start-art="%s"' % CAPS[slug]
    return s + ">"


def masked(html):
    """html with script, style and comment bodies blanked (same length), so markup inside them is never matched."""
    return MASK.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), html)


def hidden_at_load(tag):
    cls = (re.search(r'\bclass="([^"]*)"', tag) or [None, ""])[1].split()
    if re.search(r"\bhidden\b", tag) and "hidden" not in cls:
        return True
    if re.search(r'style="[^"]*display:\s*none', tag):
        return True
    return "hidden" in cls


def find_container(slug, html):
    """(index just after the container's opening tag, how) or (None, why). how is 'id' or 'map'."""
    m = masked(html)
    if slug in CONTAINERS:
        sel = CONTAINERS[slug]
        pat = r'<\w+\b[^>]*\bid="%s"[^>]*>' % re.escape(sel[1:]) if sel[0] == "#" else \
            r'<\w+\b[^>]*\bclass="(?:[^"]*\s)?%s(?:\s[^"]*)?"[^>]*>' % re.escape(sel[1:])
        hits = list(re.finditer(pat, m))
        if not hits:
            return None, "mapped container %s not found" % sel
        return hits[0].end(), "map"
    found = []
    for i in IDS:
        found += list(re.finditer(r'<\w+\b[^>]*\bid="%s"[^>]*>' % re.escape(i), m))
    if len(found) != 1:
        return None, "%d containers among ids %s (map it by hand)" % (len(found), "/".join(IDS))
    tag = found[0].group(0)
    if hidden_at_load(tag):
        return None, "container %r is hidden at load (map it by hand)" % tag[:80]
    return found[0].end(), "id"


def own_art(slug, html):
    return slug in OWN_ART or bool(OWN_IMG.search(COVER_IMG.sub('', masked(html))))


def cover_count(html):
    return len(COVER_IMG.findall(masked(html)))


def has_start_picture(slug, html):
    """True when the page opens with a start picture, a cover or its own art, and is not parked. The one classification
    the laptop start gate in measure-phone-fit.py reads (START-LAPTOP, Jon, 12 Dec 2026): never a second list."""
    return slug not in PARKED and (own_art(slug, html) or cover_count(html) > 0)


IMG_SELECTOR = 'img.start-art, img[src*="assets/start."]'


def selector_matches(selector, html):
    """Does the page's markup (scripts, styles and comments masked) hold an element this simple selector matches?
    Supports what OWN_ART_SELECTOR and IMG_SELECTOR use: #id, .class, img.class, img[src*="..."], comma lists."""
    m = masked(html)
    for sel in (x.strip() for x in selector.split(",")):
        if sel[0] == "#":
            pat = r'<\w+\b[^>]*\bid="%s"' % re.escape(sel[1:])
        elif sel[0] == ".":
            pat = r'<\w+\b[^>]*\bclass="(?:[^"]*\s)?%s(?:\s[^"]*)?"' % re.escape(sel[1:])
        elif sel.startswith("img."):
            pat = r'<img\b[^>]*\bclass="(?:[^"]*\s)?%s(?:\s[^"]*)?"' % re.escape(sel[4:])
        else:
            mm = re.fullmatch(r'img\[src\*="([^"]+)"\]', sel)
            pat = r'<img\b[^>]*\bsrc="[^"]*%s' % re.escape(mm.group(1))
        if re.search(pat, m):
            return True
    return False


def start_picture_selector(slug, html, own_selectors=None):
    """The CSS selector matching the page's start picture, or None when it has none (or is parked). Covers and own-art
    images are img.start-art or img[src*="assets/start."]; an OWN_ART page's art is its OWN_ART_SELECTOR entry."""
    own_selectors = OWN_ART_SELECTOR if own_selectors is None else own_selectors
    if not has_start_picture(slug, html):
        return None
    return own_selectors.get(slug, IMG_SELECTOR) if slug in OWN_ART else IMG_SELECTOR


def selector_errors(slug, html, own_selectors=None):
    """Faults in how a page's start picture is matched (for --check): an OWN_ART slug with no OWN_ART_SELECTOR entry, or
    a selector that matches nothing on the page."""
    own_selectors = OWN_ART_SELECTOR if own_selectors is None else own_selectors
    if slug in PARKED or not has_start_picture(slug, html):
        return []
    if slug in OWN_ART and slug not in own_selectors:
        return ["%s: in OWN_ART with no OWN_ART_SELECTOR entry" % slug]
    sel = start_picture_selector(slug, html, own_selectors)
    if sel and not selector_matches(sel, html):
        return ["%s: its start-picture selector %r matches nothing on the page" % (slug, sel)]
    return []


def strip_cover(html):
    """html without any cover picture (and without the stylesheet link). Matches on the masked text, cuts the real one."""
    m = masked(html)
    spans = [x.span() for x in COVER_IMG.finditer(m)] + [x.span() for x in CSS_ANY.finditer(m)]
    for a, b in sorted(spans, reverse=True):
        html = html[:a] + html[b:]
    return html


def render(slug, html, exists):
    """The page with its cover written. Returns (text, problem or None). A page with own art or parked is left as it is."""
    if slug in PARKED:
        return strip_cover(html), None   # a parked page carries no cover picture
    if own_art(slug, html):
        return strip_cover(html), None   # own art: no cover picture
    if slug in LAID_OUT and cover_count(html) == 1 and CSS_HREF in html:
        return html, None                # the page places its one cover itself
    if not exists(cover_file(slug)) or not exists(cover_file(slug, 1200)):
        return html, "%s has no cover file" % cover_file(slug)
    base = strip_cover(html)
    at, how = find_container(slug, base)
    if at is None:
        return html, how
    mounts = list(MOUNT_RE.finditer(masked(base)))
    if len(mounts) != 1:
        return html, "%s has %d start-note mounts (the cover goes before the one mount)" % (slug, len(mounts))
    m0 = mounts[0].start()
    if m0 < at:
        return html, "%s: the start-note mount is not inside its start container" % slug
    # Immediately before the mount, on its own line when the mount has one (Jon, 12 Dec 2026).
    ls = base.rfind("\n", 0, m0) + 1
    indent = base[ls:m0] if not base[ls:m0].strip() else None
    pic = expected_img(slug)
    base = base[:m0] + (pic + "\n" + indent if indent is not None else pic) + base[m0:]
    mb = masked(base)
    # Before the large-screen layer's tag when the page has one (check-large-screen: no stylesheet may follow it), else
    # at the end of <head>.
    # (masked() blanks whole script elements, so the tag is searched for in the page itself.)
    tag = re.search(r'<script\b[^>]*large-screen\.js[^>]*>', base)
    head = tag.start() if tag and tag.start() < mb.find("</head>") else mb.find("</head>")
    if head < 0:
        return html, "no </head>"
    cut = base.rfind("\n", 0, head) + 1
    return base[:cut] + CSS_LINK + "\n" + base[cut:], None


def crop_errors(source, css):
    """Report cropping declarations, including inside media rules."""
    for selector, declarations in CSS_RULE.findall(CSS_COMMENT.sub("", css)):
        if START_ART_CLASS.search(selector) and COVER_FIT.search(declarations):
            return ["%s: .start-art uses object-fit: cover" % source]
    return []


def check_page(slug, html, exists):
    """Every fault on one page, as text."""
    errs, own, n = [], own_art(slug, html), cover_count(html)
    for css in STYLE_BLOCK.findall(html):
        errs += crop_errors(slug, css)
    if slug in PARKED:
        if n:
            errs.append("%s: parked page carries a cover picture" % slug)
        return errs
    if own and n:
        errs.append("%s: has its own start art and a cover picture too" % slug)
    if n > 1:
        errs.append("%s: %d cover pictures (duplicated)" % (slug, n))
    if not own and n == 0:
        errs.append("%s: no start picture, own or cover (run scripts/apply-start-art.py)" % slug)
    if n:
        for m in COVER_IMG.finditer(masked(html)):
            src = re.search(r'src="/([^"]*)"', m.group(0)).group(1)
            if not exists(src):
                errs.append("%s: %s does not exist" % (slug, src))
        if CSS_HREF not in html:
            errs.append("%s: cover picture without the %s link" % (slug, CSS_HREF))
        if own is False and n == 1:
            want, why = render(slug, html, lambda rel: True)
            if why:
                errs.append("%s: %s" % (slug, why))
            elif want != html:
                errs.append("%s: the cover picture is not immediately before its start-note mount (or the link is misplaced)" % slug)
    return errs


def load_listed(root):
    spec = importlib.util.spec_from_file_location("check_meta", root / "scripts" / "check-meta.py")
    cm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cm)
    return sorted(cm.listed_slugs(root))


def load_covers(root):
    return {e["slug"] for e in json.loads((root / COVERS_JSON).read_text(encoding="utf-8"))}


def page(slug):
    return BASE / "games" / slug / "index.html"


def file_exists(root):
    return lambda rel: (root / rel).is_file()


def selftest():
    """Plants on real pages as the writer leaves them; each must be caught, and the clean pages must pass."""
    exists, listed = file_exists(BASE), load_listed(BASE)
    fails = []
    ours = [s for s in listed if s not in PARKED and s not in LAID_OUT and not own_art(s, page(s).read_text(encoding="utf-8"))]
    owns = [s for s in listed if own_art(s, page(s).read_text(encoding="utf-8"))]
    if not ours or not owns:
        print("FAIL: need a cover page and an own-art page in the tree")
        return 1
    slug, other = ours[0], owns[0]
    raw = strip_cover(page(slug).read_text(encoding="utf-8"))
    clean, why = render(slug, raw, exists)
    if why:
        fails.append("the writer cannot write %s: %s" % (slug, why))
        clean = raw
    if render(slug, clean, exists)[0] != clean:
        fails.append("the writer is not idempotent on %s" % slug)
    if check_page(slug, clean, exists):
        fails.append("the written page does not pass: %s" % check_page(slug, clean, exists)[0])
    pic = expected_img(slug)
    # A cover at the old position (first child) and one placed after the mount, built from the clean page.
    stripped = strip_cover(clean)
    at0 = find_container(slug, stripped)[0]
    first = stripped[:at0] + "\n" + pic + stripped[at0:]
    mt = MOUNT_RE.search(masked(stripped))
    mend = stripped.find("</div>", mt.end()) + len("</div>")
    after = stripped[:mend] + "\n" + pic + stripped[mend:]
    link = CSS_LINK + "\n"
    first, after = [h if CSS_HREF in h else h.replace("</head>", link + "</head>", 1) for h in (first, after)]
    own_html = page(other).read_text(encoding="utf-8")
    plants = [
        ("a page with no picture", raw, exists, slug, "no start picture"),
        ("a picture whose file is gone", clean, lambda rel: rel != cover_file(slug) and exists(rel), slug, "does not exist"),
        ("own art and a cover picture too", own_html.replace("<body>", "<body>\n" + expected_img(other), 1)
         if "<body>" in own_html else own_html + expected_img(other), exists, other, "own start art and a cover picture"),
        ("a duplicated picture", clean.replace(pic, pic + "\n" + pic, 1), exists, slug, "(duplicated)"),
        ("a picture with something between it and the mount", clean.replace(pic, pic + "<p>x</p>", 1), exists, slug, "not immediately before"),
        ("a cover still first in its container", first, exists, slug, "not immediately before"),
        ("a cover after the mount", after, exists, slug, "not immediately before"),
        ("a cover page with no mount", clean.replace("data-maffs-start-note", "data-x", 1), exists, slug, "mount"),
        ("a picture without the stylesheet link", clean.replace(CSS_LINK, "", 1), exists, slug, "without the"),
        ("a cropped start picture in a game",
         clean.replace("</head>", "<style>@media (max-width: 600px) { .start-art { object-fit: cover } }</style></head>", 1),
         exists, slug, ".start-art uses object-fit: cover"),
    ]
    for label, html, ex, who, want in plants:
        got = check_page(who, html, ex)
        if any(want in e for e in got):
            print("  caught  %s" % label)
        else:
            fails.append("plant not caught: %s (got %s)" % (label, got[:2]))
    shared_css = (BASE / CSS_HREF.lstrip("/")).read_text(encoding="utf-8")
    fails += crop_errors(CSS_HREF, shared_css)
    if crop_errors(CSS_HREF, shared_css + "\n.start-art { object-fit: cover !important; }"):
        print("  caught  a cropped start picture in the shared stylesheet")
    else:
        fails.append("plant not caught: a cropped start picture in the shared stylesheet")
    # A laid-out page is excused its cover's place, nothing else: taking the cover away or doubling it is still caught.
    for s in LAID_OUT:
        h = page(s).read_text(encoding="utf-8")
        if check_page(s, h, exists):
            fails.append("a laid-out page does not pass: %s" % check_page(s, h, exists)[0])
        for label, html, want in (("a laid-out page with its cover removed", strip_cover(h), "not immediately before"),
                                  ("a laid-out page with two covers", h.replace("</body>", expected_img(s) + "</body>", 1), "(duplicated)")):
            got = check_page(s, html, exists)
            if any(want in e or "no start picture" in e for e in got):
                print("  caught  %s" % label)
            else:
                fails.append("plant not caught: %s (got %s)" % (label, got[:2]))
    # The start-picture selector (START-LAPTOP-2): every real page matches its own, and the two faults are caught.
    for s in listed:
        h = page(s).read_text(encoding="utf-8")
        if selector_errors(s, h):
            fails.append("a real page fails its selector check: %s" % selector_errors(s, h)[0])
    own_slug = next(x for x in OWN_ART if x in listed)
    own_page = page(own_slug).read_text(encoding="utf-8")
    sel_plants = [
        ("an OWN_ART slug with no selector entry", selector_errors(own_slug, own_page, {}), "no OWN_ART_SELECTOR entry"),
        ("a selector that matches nothing", selector_errors(own_slug, own_page, {own_slug: "#no-such-art"}), "matches nothing"),
    ]
    for label, got, want in sel_plants:
        if any(want in e for e in got):
            print("  caught  %s" % label)
        else:
            fails.append("plant not caught: %s (got %s)" % (label, got[:2]))
    for f in fails:
        print("FAIL: " + f)
    print("selftest: %s" % ("FAILED" if fails else "ok (%d cover pages, %d own art, %d parked)" % (len(ours), len(owns), len(PARKED))))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--ci", action="store_true", help="CI: the self-test, each page's check and the list checks as work units (--shard i/k)")
    bc.shard_args(ap)
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    exists, listed = file_exists(BASE), load_listed(BASE)
    covers = load_covers(BASE)
    if a.ci:
        shard = bc.Shard(__file__, a)
        mine = shard.pick(["selftest", "lists"] + ["page: " + s for s in listed])
        errors, bad = [], 0
        if "selftest" in mine:
            with shard.unit("selftest"):
                bad = selftest()
        if "lists" in mine:
            with shard.unit("lists"):
                errors += crop_errors(CSS_HREF, (BASE / CSS_HREF.lstrip("/")).read_text(encoding="utf-8"))
                errors += [("%s: listed with no covers.json entry" % s) for s in listed if s not in covers and s not in PARKED]
                errors += ["%s: in OWN_ART_SELECTOR but not in OWN_ART" % s for s in OWN_ART_SELECTOR if s not in OWN_ART]
                errors += ["%s: in PARKED but not listed" % s for s in PARKED if s not in listed]
        for s in listed:
            if "page: " + s in mine:
                with shard.unit("page: " + s):
                    errors += check_page(s, page(s).read_text(encoding="utf-8"), exists)
                    errors += selector_errors(s, page(s).read_text(encoding="utf-8"))
        for e in errors:
            print("FAIL: " + e)
        print("%s: %d of %d units (%d listed games, %d parked)" % ("FAILED" if errors or bad else "OK", len(mine), len(listed) + 2, len(listed), len(PARKED)))
        return 1 if errors or bad else 0
    if a.check:
        errors = [("%s: listed with no covers.json entry" % s) for s in listed if s not in covers and s not in PARKED]
        errors += crop_errors(CSS_HREF, (BASE / CSS_HREF.lstrip("/")).read_text(encoding="utf-8"))
        for s in listed:
            errors += check_page(s, page(s).read_text(encoding="utf-8"), exists)
            errors += selector_errors(s, page(s).read_text(encoding="utf-8"))
        for path in sorted((BASE / "games").glob("*/index.html")):
            if path.parent.name not in listed:
                for css in STYLE_BLOCK.findall(path.read_text(encoding="utf-8")):
                    errors += crop_errors(path.relative_to(BASE).as_posix(), css)
        errors += ["%s: in OWN_ART_SELECTOR but not in OWN_ART" % s for s in OWN_ART_SELECTOR if s not in OWN_ART]
        errors += ["%s: in PARKED but not listed" % s for s in PARKED if s not in listed]
        for e in errors:
            print("FAIL: " + e)
        print("%s: %d listed games, %d parked (%s)" % ("FAILED" if errors else "OK", len(listed), len(PARKED), ", ".join(PARKED)))
        return 1 if errors else 0
    written = own = problems = 0
    for s in listed:
        p = page(s)
        html = p.read_text(encoding="utf-8")
        if s in PARKED:
            new = render(s, html, exists)[0]
            if new != html:
                p.write_text(new, encoding="utf-8", newline="")
                written += 1
            continue
        if own_art(s, html):
            own += 1
            new = render(s, html, exists)[0]
            if new != html:
                p.write_text(new, encoding="utf-8", newline="")
                written += 1
            continue
        new, why = render(s, html, exists)
        if why:
            problems += 1
            print("PROBLEM: %s: %s" % (s, why))
            continue
        if new != html:
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(new)
            written += 1
    print("wrote %d pages; %d keep their own art; %d parked; %d problems" % (written, own, len(PARKED), problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
