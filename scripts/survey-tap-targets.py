#!/usr/bin/env python3
"""Tap-target survey (contract TAP-TARGET-SURVEY, Jon, 9 Dec 2026). REPORT ONLY, not wired into CI.

Canon 7.6.1 (:1191, :1311) asks for a 44px target: every control a student taps at least 44px tall and wide. This
measures every tappable control on the site's pages at phone sizes and records each one under 44px in either
direction, with the stylesheet rule that sets its size: a shared part in schools/assets/ (file, line and selector) or
page-owned (the page's file and the element's selector). Nothing in any page, asset, check or phone-fit file changes.

What it measures.
  Pages    every game in the roster's listed sections (.claude/rules/game-roster.md: not Unlisted, not Withdrawn), on its
           start screen and its first question screen; The 6 P's and one escape room (start and first question, the
           same way); and these pages as they load: the homepage (which is the games portal), the escape-rooms index,
           the Essentials page, /updates/, the privacy page, one when-will-i-use-this page, one parents page.
  Screens  reached exactly as scripts/measure-phone-fit.py reaches them: its own measure_one() runs unchanged, and the
           targets are measured at the two moments it measures (its __pfStart() and __pfAsking() calls), so a row here
           is the screen phone-fit judges. Its footer pre-check (check_footer_pages) is not run. Its readings (the last
           answer control and Next after a wrong answer, against the fold) are kept in the raw rows, for the footer's
           44px cost.
  Sizes    320x568, 375x667 and 390x844, in normal mode and in Aa mode (measure-phone-fit's AA_INIT).
  Target   a visible, enabled element that takes a tap: a[href], button, input (not hidden), select, textarea,
           summary, a label naming a control, any element with role button, link, tab, checkbox, radio, switch or
           option, or with tabindex >= 0. A read-only keypad or fraction box is an input, so it counts.
           Its size is getBoundingClientRect(). Under 44px in either direction is a hit. A link inside running text
           (its nearest block holds letters or digits outside any link or button) is "inline", counted apart (WCAG
           2.5.8's inline exception), never a hit.
  Source   for a hit, the CSS rule that wins (importance, specificity, order) for its failing direction, looked for in
           this order: height, min-height, max-height, line-height, padding, font-size (width: width, min-width,
           max-width, padding, font-size); if the element sets none of the box sizes, the nearest of its four
           ancestors that is the same size (within 2px) and sets it (the bar a link fills). The universal reset
           (a bare `*` selector) is not read as setting a size. A rule in a
           schools/assets/ file, or in a <style> injected by one, is a shared part; anything else is page-owned.

What it cannot see: a tap area enlarged by a pseudo-element or by padding outside the element's box (for example an
::after with negative inset) is invisible to getBoundingClientRect(), so such a target reads as its visible box; and
the cascade reading is an approximation (no :is()/:where() specificity, no cascade layers, no shadow DOM).

    python -X utf8 scripts/survey-tap-targets.py                  # measure everything, both modes, then the report
    python -X utf8 scripts/survey-tap-targets.py --modes normal --only index-laws,@home
    python -X utf8 scripts/survey-tap-targets.py --report-only    # rebuild the report from the raw rows
    python -X utf8 scripts/survey-tap-targets.py --selftest       # the pure parts, planted cases (no browser)

measure_page() measures one page at one size in one mode and returns its screens; the report is written apart from
it (write_report), so a later check can call measure_page() alone.
"""
import argparse
import asyncio
import datetime
import importlib.util
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

_spec = importlib.util.spec_from_file_location("measure_phone_fit", os.path.join(HERE, "measure-phone-fit.py"))
mpf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mpf)
cs = mpf.cs

ROOT = bc.ROOT
SIZES = mpf.SIZES
STAMP = "2026-12-09"
TARGET = 44
ASSETS = "schools/assets/"

# Pages that are not roster games. "driven": reached through measure_one() (start screen, then the first question),
# its URL rewritten from /games/<key>/ to the page's path. The others are measured as they load.
OTHER_PAGES = [
    ("@home", "index.html", False),
    ("@the-6-ps", "the-6-ps/index.html", True),
    ("@escape-rooms", "escape-rooms/index.html", False),
    ("@room-big-school-begins", "escape-rooms/big-school-begins/index.html", True),
    ("@essentials", "essentials/index.html", False),
    ("@updates", "updates/index.html", False),
    ("@privacy", "privacy/index.html", False),
    ("@wwiut-angles", "when-will-i-use-this/angles/index.html", False),
    ("@parents-fractions", "parents/fractions/index.html", False),
]


def listed_games():
    """Roster slugs in the listed sections, in roster order (Unlisted and Withdrawn left out)."""
    text = open(bc.ROSTER_PATH, encoding="utf-8").read()
    out, section = [], ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line
            continue
        m = re.match(r"^\| ?[0-9]+ \| [^|]+ \| `([a-z0-9-]+)` \|", line)
        if m and not section.startswith(("## Unlisted", "## Withdrawn")) and m.group(1) not in out:
            out.append(m.group(1))
    return [s for s in out if os.path.isfile(os.path.join(ROOT, "games", s, "index.html"))]


# ------------------------------------------------------------------ page side

TAP_JS = r"""() => {
  const T = 44;
  const ROLES = new Set(['button', 'link', 'tab', 'checkbox', 'radio', 'switch', 'option']);
  const HPROPS = ['height', 'min-height', 'max-height', 'line-height', 'padding-top', 'padding-bottom', 'font-size'];
  const WPROPS = ['width', 'min-width', 'max-width', 'padding-left', 'padding-right', 'font-size'];
  const BOX = {height: ['height', 'min-height'], width: ['width', 'min-width']};

  function kindOf(el) {
    const tag = el.tagName;
    if (tag === 'A') return el.hasAttribute('href') ? 'a' : null;
    if (tag === 'BUTTON') return 'button';
    if (tag === 'INPUT') return (el.type || '').toLowerCase() === 'hidden' ? null : 'input';
    if (tag === 'SELECT' || tag === 'TEXTAREA' || tag === 'SUMMARY') return tag.toLowerCase();
    if (tag === 'LABEL') return el.control ? 'label' : null;
    const role = (el.getAttribute('role') || '').trim().toLowerCase();
    if (ROLES.has(role)) return 'role=' + role;
    const ti = el.getAttribute('tabindex');
    if (ti !== null && parseInt(ti, 10) >= 0) return 'tabindex';
    return null;
  }
  function enabled(el) {
    const c = el.tagName === 'LABEL' ? el.control : el;
    if (c && c.matches && c.matches(':disabled')) return false;
    return el.getAttribute('aria-disabled') !== 'true';
  }
  function shown(el) {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return false;
    if (el.checkVisibility && !el.checkVisibility({opacityProperty: true, visibilityProperty: true})) return false;
    return true;
  }
  function offscreen(el) {
    const r = el.getBoundingClientRect();
    const de = document.documentElement;
    return r.right <= 0 || r.bottom + window.scrollY <= 0 || r.left >= Math.max(de.scrollWidth, window.innerWidth);
  }
  function short(el) {
    let s = el.tagName.toLowerCase();
    if (el.id) return s + '#' + el.id;
    const cls = [...el.classList].filter(c => !/^(on|active|selected|is-|maffs-keypad-selected)/.test(c)).slice(0, 3);
    if (cls.length) s += '.' + cls.join('.');
    const role = el.getAttribute('role');
    if (role) s += '[role=' + role + ']';
    if (el.tagName === 'INPUT') s += '[type=' + (el.getAttribute('type') || 'text') + ']';
    return s;
  }
  function selector(el) {
    const own = short(el);
    if (el.id) return own;
    let p = el.parentElement, depth = 0;
    while (p && depth < 6) {
      if (p.id) return short(p) + ' ' + own;
      if (p.classList && p.classList.length && depth < 2) return short(p) + ' > ' + own;
      p = p.parentElement; depth++;
    }
    return own;
  }
  function bar(el) {
    for (let p = el; p && p.nodeType === 1; p = p.parentElement) {
      const pos = getComputedStyle(p).position;
      if (pos === 'fixed' || pos === 'sticky') return pos + ' ' + short(p);
    }
    return '';
  }
  function isLinky(el) {
    return el.tagName === 'A' || (el.getAttribute('role') || '') === 'link';
  }
  // A link in running text: displayed inline, and its nearest block holds letters or digits outside every link or
  // button in it (a row of links with dots between them is not running text).
  function inline(el) {
    if (!isLinky(el)) return false;
    const d = getComputedStyle(el).display;
    if (d !== 'inline' && d !== 'contents') return false;
    let b = el.parentElement;
    while (b && /^inline|^contents/.test(getComputedStyle(b).display)) b = b.parentElement;
    if (!b) return false;
    const w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = w.nextNode())) {
      const host = n.parentElement && n.parentElement.closest('a, button, [role="link"], [role="button"]');
      if (host && b.contains(host)) continue;
      if (/[\p{L}\p{N}]/u.test(n.textContent)) return true;
    }
    return false;
  }

  // Every style rule that applies now, in document order, with the sheet it came from.
  const RULES = [];
  function walk(list, sheet) {
    for (const r of list) {
      if (r.type === 1) RULES.push({r: r, sheet: sheet, order: RULES.length});
      else if (r.type === 4) { if (window.matchMedia(r.media.mediaText).matches) walk(r.cssRules, sheet); }
      else if (r.cssRules) walk(r.cssRules, sheet);
    }
  }
  for (const s of document.styleSheets) {
    let list;
    try { list = s.cssRules; } catch (e) { continue; }
    const owner = s.ownerNode;
    const sheet = s.href ? {href: new URL(s.href, location.href).pathname}
                         : {styleId: owner && owner.id ? owner.id : '', inPage: true};
    walk(list, sheet);
  }
  function parts(sel) {
    const out = []; let depth = 0, cur = '';
    for (const ch of sel) {
      if (ch === '(' || ch === '[') depth++;
      if (ch === ')' || ch === ']') depth--;
      if (ch === ',' && depth === 0) { out.push(cur.trim()); cur = ''; } else cur += ch;
    }
    if (cur.trim()) out.push(cur.trim());
    return out;
  }
  function spec(s) {
    const a = (s.match(/#[\w-]+/g) || []).length;
    const b = (s.match(/\.[\w-]+|\[[^\]]*\]|:(?!not\(|is\(|where\()[\w-]+(\([^)]*\))?/g) || []).length;
    const c = (s.replace(/\[[^\]]*\]|\([^)]*\)|[.#:][\w-]+/g, ' ').match(/(^|[\s>+~])[a-zA-Z][\w-]*/g) || []).length;
    return a * 10000 + b * 100 + c;
  }
  const matchCache = new Map();
  function matching(el) {
    if (matchCache.has(el)) return matchCache.get(el);
    const out = [];
    for (const x of RULES) {
      let best = -1;
      for (const p of parts(x.r.selectorText || '')) {
        // a pseudo-element styles another box; the universal reset (* { padding: 0 }) sets no target's size
        if (p.indexOf('::') !== -1 || p.trim() === '*') continue;
        try { if (el.matches(p)) best = Math.max(best, spec(p)); } catch (e) {}
      }
      if (best >= 0) out.push({x: x, spec: best});
    }
    matchCache.set(el, out);
    return out;
  }
  function winner(el, prop) {
    if (el.style && el.style.getPropertyValue(prop) && !el.style.getPropertyPriority(prop)) {
      // an important rule would still beat the attribute
      let imp = null;
      for (const m of matching(el)) if (m.x.r.style.getPropertyPriority(prop)) imp = m;
      if (!imp) return {attr: true, prop: prop, value: el.style.getPropertyValue(prop)};
    }
    let best = null;
    for (const m of matching(el)) {
      const v = m.x.r.style.getPropertyValue(prop);
      if (!v) continue;
      const key = [m.x.r.style.getPropertyPriority(prop) ? 1 : 0, m.spec, m.x.order];
      if (!best || key[0] > best.key[0] || (key[0] === best.key[0] && (key[1] > best.key[1] ||
          (key[1] === best.key[1] && key[2] > best.key[2])))) best = {m: m, key: key, v: v};
    }
    if (!best) return null;
    return {prop: prop, value: best.v, selector: best.m.x.r.selectorText, sheet: best.m.x.sheet};
  }
  function source(el, dim) {
    for (const prop of (dim === 'height' ? HPROPS : WPROPS)) {
      const w = winner(el, prop);
      if (w) {
        if (BOX[dim].indexOf(prop) === -1) {
          // the element sets no box size of its own in this direction: does a near ancestor of the same size?
          const aw = boxed(el, dim);
          if (aw) { aw.own = w; return aw; }
        }
        return w;
      }
    }
    return boxed(el, dim);
  }
  // The nearest of four ancestors whose box is the element's size (within 2px) in `dim` and which sets that size:
  // the bar a link fills. An ancestor of another size (the page's body, a card) does not set the target's size.
  function boxed(el, dim) {
    const own = el.getBoundingClientRect()[dim];
    let p = el.parentElement;
    for (let i = 0; p && i < 4; i++, p = p.parentElement) {
      if (Math.abs(p.getBoundingClientRect()[dim] - own) > 2) continue;
      for (const bp of BOX[dim]) {
        const aw = winner(p, bp);
        if (aw) { aw.via = short(p); return aw; }
      }
    }
    return null;
  }

  const f = document.querySelector('.site-footer');
  const footerFixed = !!(f && getComputedStyle(f).position === 'fixed' && shown(f));
  const footerH = footerFixed ? Math.round(f.getBoundingClientRect().height) : 0;
  const seen = new Set();
  const targets = [];
  let total = 0, offscreenN = 0;
  for (const el of document.querySelectorAll('a[href], button, input, select, textarea, summary, label, [role], [tabindex]')) {
    if (seen.has(el)) continue;
    seen.add(el);
    const kind = kindOf(el);
    if (!kind || !enabled(el) || !shown(el)) continue;
    if (offscreen(el)) { offscreenN++; continue; }
    total++;
    const r = el.getBoundingClientRect();
    const w = Math.round(r.width * 10) / 10, h = Math.round(r.height * 10) / 10;
    const small = w < T || h < T;
    const inl = inline(el);
    if (!small && !inl) continue;
    const text = ((el.getAttribute('aria-label') || el.innerText || el.value || el.getAttribute('title') || '') + '')
      .trim().replace(/\s+/g, ' ').slice(0, 40);
    const row = {sel: selector(el), kind: kind, text: text, w: w, h: h, top: Math.round(r.top + window.scrollY),
                 inline: inl, bar: bar(el)};
    if (small && !inl) {
      row.dim = h < T ? 'height' : 'width';
      row.src = source(el, row.dim);
      if (h < T && w < T) row.wsrc = source(el, 'width');
    }
    targets.push(row);
  }
  return {targets: targets, total: total, offscreen: offscreenN, innerHeight: window.innerHeight,
          innerWidth: window.innerWidth, footerFixed: footerFixed, footerH: footerH,
          fold: window.innerHeight - footerH};
}"""


class _Page:
    """measure_one()'s page, unchanged but for two things: /games/<key>/ is rewritten to `path` for a page that is
    not a game, and the targets are measured right after measure_one's own __pfStart() and __pfAsking() readings."""

    def __init__(self, page, sink, path):
        self._p, self._sink, self._path = page, sink, path

    def __getattr__(self, name):
        return getattr(self._p, name)

    async def goto(self, url, **kw):
        if self._path:
            m = re.match(r"^(.*?)/games/[^/]+/index\.html(\?.*)?$", url)
            if m:
                url = m.group(1) + "/" + self._path + (m.group(2) or "")
        return await self._p.goto(url, **kw)

    async def evaluate(self, js, *a):
        res = await self._p.evaluate(js, *a)
        if js == "window.__pfStart()":
            self._sink["start"] = await self._p.evaluate(TAP_JS)
        elif js == "window.__pfAsking()":
            self._sink["question"] = await self._p.evaluate(TAP_JS)
        return res


class _Ctx:
    def __init__(self, ctx, sink, path):
        self._c, self._sink, self._path = ctx, sink, path

    def __getattr__(self, name):
        return getattr(self._c, name)

    async def new_page(self):
        return _Page(await self._c.new_page(), self._sink, self._path)


class _Browser:
    def __init__(self, browser, sink, path):
        self._b, self._sink, self._path = browser, sink, path

    async def new_context(self, **kw):
        return _Ctx(await self._b.new_context(**kw), self._sink, self._path)


_declared_start = mpf.declared_start


def _declared(slug):
    return "" if slug.startswith("@") else _declared_start(slug)


mpf.declared_start = _declared   # this process only: a page that is not a game declares no start


def _phone_options(aa):
    # laptop=False: the survey reads the phone sizes' screens, never the laptop run's picture-hidden pass.
    return mpf.MeasureOptions(aa=aa, laptop=False, fonts="real", katex_dir=None, proxy_from_env=False)


async def _load_only(browser, base, path, size, aa):
    """A page that is not a game, measured as it loads: measure_one's context, init scripts, network guard and
    settle(), nothing pressed."""
    w, h = size
    ctx = await browser.new_context(viewport={"width": w, "height": h})
    await ctx.add_init_script(cs.PHONE_SEED)
    await ctx.add_init_script(cs.TIER3_INIT)
    await ctx.add_init_script(mpf.CORRECT_INIT)
    if aa:
        await ctx.add_init_script(mpf.AA_INIT)
    page = await ctx.new_page()
    escaped = []
    page.on("requestfinished", lambda r: escaped.append(r.url) if cs.is_write_host(r.url) else None)

    route_faults = []

    async def serve(r):
        url = r.request.url
        if bc.is_font_cdn(url):
            got = bc.real_font_response(url)
            return await (r.fulfill(**got) if got else r.abort())
        if cs.block_reason(url):
            return await r.abort()
        return await r.continue_()
    await page.route("**/*", mpf.guarded_route(serve, route_faults))
    out = {"note": "", "escaped": escaped}
    try:
        await page.goto(base + "/" + path + "?cb=%d" % time.time_ns(), wait_until="domcontentloaded", timeout=20000)
        try:
            await asyncio.wait_for(page.evaluate("document.fonts.ready.then(() => 1)"), timeout=8)
        except mpf.DRIVER_ERRORS:
            pass
        await mpf.settle(page)
        await page.evaluate("window.scrollTo(0, 0)")
        out["page"] = await page.evaluate(TAP_JS)
    except mpf.DRIVER_ERRORS as exc:
        out["note"] = "driver: " + str(exc).split("\n")[0][:90]
    finally:
        await ctx.close()
    if route_faults:
        raise route_faults[0]
    return out


def _fold_reading(m):
    if not m:
        return None
    return {k: m.get(k) for k in ("bottom", "top", "fold", "found") if k in m}


async def measure_page(browser, base, key, size, aa):
    """One page at one size in one mode -> a list of screen rows. key: a roster slug, or an OTHER_PAGES key."""
    w, h = size
    other = {k: (p, d) for k, p, d in OTHER_PAGES}
    path, driven = other.get(key, ("games/%s/index.html" % key, True))
    base_row = {"page": key, "path": path, "size": "%dx%d" % (w, h), "mode": "aa" if aa else "normal"}
    if not driven:
        got = await _load_only(browser, base, path, size, aa)
        row = dict(base_row, screen="page", reached="page" in got, note=got["note"])
        if "page" in got:
            row.update(got["page"])
        return [row], got["escaped"]
    sink = {}
    out = await mpf.measure_one(_Browser(browser, sink, path if key in other else None),
                                base, key, size, _phone_options(aa))
    rows = []
    start = dict(base_row, screen="start", reached="start" in sink, note="" if "start" in sink else
                 "no start screen (the page had started when it settled)")
    if "start" in sink:
        start.update(sink["start"])
    rows.append(start)
    q = dict(base_row, screen="question", reached=bool(out.get("ask")) and "question" in sink, note=out.get("note", ""),
             ask=_fold_reading(out.get("ask")), next=_fold_reading(out.get("wrong")))
    if q["reached"]:
        q.update(sink["question"])
    rows.append(q)
    return rows, out.get("escaped", [])


async def run(args):
    from playwright.async_api import async_playwright
    keys = listed_games() + [k for k, _, _ in OTHER_PAGES]
    if args.only:
        wanted = [x.strip() for x in args.only.split(",") if x.strip()]
        missing = sorted(set(wanted) - set(keys))
        if missing:
            sys.exit("not a listed game or surveyed page: %s" % ", ".join(missing))
        keys = [k for k in keys if k in wanted]
    commit = {k: subprocess.run(["git", "-C", ROOT] + cmd, capture_output=True, text=True).stdout.strip()
              for k, cmd in (("head", ["rev-parse", "HEAD"]), ("main", ["merge-base", "HEAD", "origin/main"]))}
    os.makedirs(args.out_dir, exist_ok=True)
    proc, base = bc.start_stub_server()
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(**({"executable_path": args.chromium} if args.chromium else {}))
            for mode in args.modes:
                t0 = time.time()
                sem = asyncio.Semaphore(args.workers)
                jobs = [(k, sz) for k in keys for sz in SIZES]
                done = [0]

                async def job(k, sz):
                    async with sem:
                        try:
                            got = await measure_page(browser, base, k, sz, mode == "aa")
                        except mpf.DRIVER_ERRORS as exc:
                            got = ([{"page": k, "size": "%dx%d" % sz, "mode": mode, "screen": "page", "reached": False,
                                     "note": "survey: " + str(exc).split("\n")[0][:90]}], [])
                        done[0] += 1
                        if done[0] % 20 == 0 or done[0] == len(jobs):
                            print("  %s: %d/%d measured" % (mode, done[0], len(jobs)), flush=True)
                        return got
                results = await asyncio.gather(*(job(k, sz) for k, sz in jobs))
                escaped = sorted({u for _, e in results for u in e})
                if escaped:
                    print("NETWORK GUARD BREACHED -- a write request completed:", escaped[:5])
                    sys.exit(2)
                rows = [r for rs, _ in results for r in rs]
                write_rows(os.path.join(args.out_dir, "%s.json" % mode), rows, mode, commit, time.time() - t0)
            await browser.close()
    finally:
        proc.terminate()


def write_rows(path, rows, mode, commit, elapsed):
    """One screen per line, so a diff shows which screens changed."""
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write('{"survey": "tap targets", "mode": %s, "commit": %s, "main": %s, "measured": %s, "seconds": %d,\n'
                 ' "screens": [\n' % (json.dumps(mode), json.dumps(commit["head"]), json.dumps(commit["main"]),
                                      json.dumps(datetime.date.today().isoformat()), elapsed))
        fh.write(",\n".join("  " + json.dumps(r, ensure_ascii=False, sort_keys=True) for r in rows))
        fh.write("\n]}\n")
    print("wrote %s (%d screens)" % (os.path.relpath(path, ROOT), len(rows)))


# ------------------------------------------------------------------ report (pure from here down)

_text_cache = {}


def _text(rel):
    if rel not in _text_cache:
        try:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
                _text_cache[rel] = fh.read().splitlines()
        except OSError:
            _text_cache[rel] = []
    return _text_cache[rel]


def asset_files():
    d = os.path.join(ROOT, ASSETS)
    return sorted(ASSETS + n for n in os.listdir(d) if n.endswith((".js", ".css")))


def owner_file(style_id, files=None):
    """The schools/assets file that injects <style id=style_id>, or None (a page's own <style>)."""
    if not style_id:
        return None
    pat = re.compile(r"""['"]%s['"]""" % re.escape(style_id))
    for rel in files if files is not None else asset_files():
        if any(pat.search(line) for line in _text(rel)):
            return rel
    return None


def rule_line(lines, selector, prop, value):
    """1-based line of `prop: value` in the rule `selector` (a one-line rule in a JS string, or a CSS block), or the
    selector's own line, or 0. Whitespace inside the selector and around ':' is ignored."""
    norm = lambda s: re.sub(r"\s+", "", s)
    first = norm(selector.split(",")[0])
    want = norm(prop + ":" + value).lower()
    sel_at = 0
    for i, line in enumerate(lines):
        n = norm(line)
        hit = first and (n.startswith(first + "{") or n.startswith("'" + first + "{") or n.startswith('"' + first + "{")
                         or (first + "{") in n or n.startswith(first + ",") or n == first or n.endswith("," + first + "{")
                         or ("," + first + "{") in n or n.endswith("," + first + ","))
        if not hit:
            continue
        if want in n.lower():
            return i + 1
        sel_at = sel_at or i + 1
        for j in range(i + 1, min(i + 60, len(lines))):
            nj = norm(lines[j]).lower()
            if want in nj:
                return j + 1
            if "}" in nj:
                break
    return sel_at


def place(src, page_path, files=None):
    """A source reading from the page -> (owner, file, line, selector, 'prop: value'). owner is 'shared' or 'page'."""
    if not src:
        return ("page", page_path, 0, "no size rule: the height of its text or the browser's default", "")
    if src.get("attr"):
        return ("page", page_path, 0, "style attribute", "%s: %s" % (src["prop"], src["value"]))
    sheet = src.get("sheet") or {}
    if sheet.get("href"):
        rel = sheet["href"].lstrip("/")
    else:
        rel = owner_file(sheet.get("styleId"), files) or page_path
    line = rule_line(_text(rel), src["selector"], src["prop"], src["value"])
    owner = "shared" if rel.startswith(ASSETS) else "page"
    sel = src["selector"] + (" (on %s)" % src["via"] if src.get("via") else "")
    return (owner, rel, line, sel, "%s: %s" % (src["prop"], src["value"]))


def fold_cost(screens, extra):
    """Rows measured with today's footer -> {(mode, size): [now_ok_then_below_option, ..., next]} if the fixed footer
    grew by `extra` px. The gate's own reading (measure-phone-fit gate_sizes): the last answer control ends above
    the fold (in Aa at 320x568, the first one starts above it); Next is read the same way (bottom)."""
    out = {}
    for r in screens:
        if r.get("screen") != "question" or not r.get("reached") or not r.get("footerFixed"):
            continue
        k = (r["mode"], r["size"])
        got = out.setdefault(k, {"option": [], "next": [], "measured": 0})
        got["measured"] += 1
        a = r.get("ask")
        if a and a.get("bottom") is not None:
            edge = a["top"] if (r["mode"] == "aa" and r["size"].startswith("320x")) else a["bottom"]
            if edge is not None and edge <= a["fold"] < edge + extra:
                got["option"].append(r["page"])
        n = r.get("next")
        if n and n.get("found") and n.get("bottom") is not None and n["bottom"] <= n["fold"] < n["bottom"] + extra:
            got["next"].append(r["page"])
    return out


def _span(vals):
    lo, hi = min(vals), max(vals)
    return "%g" % lo if lo == hi else "%g–%g" % (lo, hi)


def _sizes_cell(ts):
    """Rendered sizes, width range x height range, rounded to whole px."""
    if not ts:
        return "–"
    return "%sx%s" % (_span([round(t["w"]) for t in ts]), _span([round(t["h"]) for t in ts]))


SITE_SKIP = ("docs", "scripts", "node_modules", ".git", ".github", ".claude", "firebase", "data", "tools")


def carriers(rel):
    """How many of the site's HTML pages load this asset (its file name in a src or href): a static count."""
    name = os.path.basename(rel)
    pat = re.compile(r"""(src|href)=["'][^"']*%s""" % re.escape(name))
    n = 0
    for dirpath, dirs, fnames in os.walk(ROOT):
        if os.path.relpath(dirpath, ROOT).split(os.sep)[0] in SITE_SKIP:
            dirs[:] = []
            continue
        for f in fnames:
            if f.endswith(".html"):
                with open(os.path.join(dirpath, f), encoding="utf-8", errors="replace") as fh:
                    if pat.search(fh.read()):
                        n += 1
    return n


def write_report(screens, path, commit, unmeasured_note=""):
    files = asset_files()
    hits, inline = [], []
    for r in screens:
        for t in r.get("targets") or ():
            (inline if t.get("inline") else hits).append((r, t))
    shared, page_owned = {}, {}
    for r, t in hits:
        owner, rel, line, sel, decl = place(t.get("src"), r.get("path", ""), files)
        t["_place"] = (owner, rel, line, sel, decl)
        if owner == "shared":
            g = shared.setdefault((rel, line, sel, decl), {"els": {}, "pages": set(), "bars": set(), "dims": {}})
            g["els"][t["sel"]] = g["els"].get(t["sel"], 0) + 1
            g["pages"].add(r["page"])
            g["bars"].add(t["bar"].split(" ")[0] if t.get("bar") else "no")
            g["dims"].setdefault((r["mode"], r["size"]), []).append(t)
        else:
            page_owned.setdefault(r["page"], []).append((r, t))
    order = [("normal", "%dx%d" % s) for s in SIZES] + [("aa", "%dx%d" % s) for s in SIZES]
    pages = sorted({r["page"] for r in screens})
    games = [p for p in pages if not p.startswith("@")]
    L = []
    L.append("# Tap-target survey, %s" % STAMP)
    L.append("")
    L.append("Contract TAP-TARGET-SURVEY (Jon, 9 Dec 2026: \"survey pls\"). Facts only: no recommendation on the fix. "
             "Made by `scripts/survey-tap-targets.py` (not in CI); raw rows in `docs/audits/tap-target-survey-%s/` "
             "(`normal.json`, `aa.json`, one screen per line)." % STAMP)
    L.append("")
    L.append("## Method")
    L.append("")
    L.append("- **Main measured:** `%s` (the branch at `%s`; any commits between them change no page or asset)."
             % (commit["main"], commit["head"][:8]))
    L.append("- **Pages:** %d listed games (the roster's listed sections), each on its start screen and its first question "
             "screen, reached by `measure-phone-fit.py`'s own `measure_one()` (unchanged; the targets are read at the two "
             "moments it reads the page); The 6 P's and one escape room (Big School Begins, its first lock) the same way; "
             "and, as they load: the homepage (which is the games portal on main: `index.html`), the escape-rooms index, "
             "the Essentials page, /updates/, the privacy page, one when-will-i-use-this page (angles) and one parents page "
             "(fractions). Its footer pre-check is not run." % len(games))
    L.append("- **Sizes and modes:** 320x568, 375x667 and 390x844, each in normal mode and in Aa mode "
             "(`measure-phone-fit.py`'s AA_INIT: the stored preference set before the page loads).")
    L.append("- **A tap target:** a visible, enabled element that takes a tap: `a[href]`, `button`, `input` (not hidden), "
             "`select`, `textarea`, `summary`, a `label` naming a control, any element with role button, link, tab, checkbox, "
             "radio, switch or option, or with tabindex >= 0. Read-only keypad and fraction boxes are inputs, so they count. "
             "Size: `getBoundingClientRect()`. Under 44px in either direction is a hit. A link displayed inline whose "
             "nearest block holds letters or digits outside every link and button is **inline** (WCAG 2.5.8's exception), "
             "counted apart, never a hit. Off-screen elements (skip links parked outside the page) are not counted.")
    L.append("- **Source:** for each hit, the rule that wins (importance, then specificity, then order) for its failing "
             "direction: height, min-height, max-height, line-height, vertical padding, font-size (width: width, min-width, "
             "max-width, horizontal padding, font-size); where the element sets no box size of its own, the nearest of its "
             "four ancestors that is the same size (within 2px) and sets it (\"on ...\" in the tables: the bar a link fills). "
             "\"No size rule\" means the box is the height of its text. A rule in a `schools/assets/` file, or in a `<style>` one of "
             "them injects, is a shared part; anything else is page-owned. Line numbers are on main `%s`." % commit["main"][:8])
    L.append("- **What it cannot see:** a tap area enlarged by a pseudo-element or by padding outside the element's box "
             "(an `::after` with negative inset, say) is invisible to `getBoundingClientRect()`, so such a target reads "
             "as its visible box. The cascade reading is an approximation (no `:is()`/`:where()` specificity, no cascade "
             "layers, no shadow DOM). Only the first question of each game's default level is seen, as in phone-fit.")
    unreached = sorted({(r["page"], r["screen"], r.get("note", "")) for r in screens if not r.get("reached")
                        and not (r["screen"] == "start" and r.get("note", "").startswith("no start screen"))})
    nostart = sorted({r["page"] for r in screens if r["screen"] == "start" and not r.get("reached")})
    L.append("- **Unmeasured screens:** %d page(s) had a screen not reached at some size or mode (listed at the end). "
             "%d page(s) show no start screen (they had started by the time the layout settled), so only their question "
             "screen is measured." % (len({u[0] for u in unreached}), len(nostart)))
    L.append("")
    L.append("## Shared parts (schools/assets/)")
    L.append("")
    L.append("One row per rule. Sizes are the rendered width x height (px) at each size: normal mode, then Aa. "
             "\"Pages (measured)\" counts the distinct pages surveyed where the element is under 44px; \"Pages loading the "
             "file\" counts every HTML page on the site whose source loads that asset (a static count: where the part can "
             "appear, not where it was seen). "
             "\"+ for 44px\" is the extra height to 44px (44 minus the smallest height seen) per size, normal / Aa, with the "
             "extra width where a width is under 44px too. The inferred column is read from each part's CSS, not measured.")
    L.append("")
    head = "| Part (file:line, rule) | Element | " + " | ".join("%s %s" % (s, "Aa" if m == "aa" else "normal")
                                                                  for m, s in order) + " | Pages (measured) | Pages loading the file | Fixed/sticky bar | + for 44px (320 / 375 / 390) | Larger tap area, same box? (inferred) |"
    L.append(head)
    L.append("|" + "---|" * (head.count("|") - 1))
    srt = sorted(shared.items(), key=lambda kv: (-len(kv[1]["pages"]), kv[0][0], kv[0][1]))
    for (rel, line, sel, decl), g in srt:
        cells = []
        for m, s in order:
            ts = g["dims"].get((m, s), [])
            cells.append(_sizes_cell(ts))
        extra = []
        for s in SIZES:
            sk = "%dx%d" % s
            per = []
            for m in ("normal", "aa"):
                ts = g["dims"].get((m, sk), [])
                if not ts:
                    per.append("–")
                    continue
                dh = max(0, round(TARGET - min(t["h"] for t in ts)))
                dw = max(0, round(TARGET - min(t["w"] for t in ts)))
                per.append(("+%g" % dh) + (" (and %g wider)" % dw if dw else ""))
            extra.append(" / ".join(per))
        els = ", ".join("`%s`" % e for e, _ in sorted(g["els"].items(), key=lambda kv: -kv[1])[:3])
        L.append("| `%s:%d` `%s` (%s) | %s | %s | %d | %d | %s | %s | %s |" % (
            rel, line, sel.replace("|", "\\|"), decl, els, " | ".join(cells), len(g["pages"]), carriers(rel),
            "/".join(sorted(g["bars"])), "; ".join(extra), INFERRED.get(rel, "not judged")))
    L.append("")
    # the footer and the fold
    fc = fold_cost(screens, TARGET - 40)
    L.append("### The footer at 44px and the fold")
    L.append("")
    L.append("Every phone-fit measurement takes the fold as `innerHeight - 40` (the fixed footer's height). At 44px it "
             "would be `innerHeight - 44`. Counted from the rows measured here (question screens reached, with the fixed "
             "footer): the pages whose last answer control (in Aa at 320x568, the first, the gate's own reading) or Next after "
             "a wrong answer ends above today's fold and would end below the new one. Pages already below the fold are "
             "not counted.")
    L.append("")
    L.append("| Mode | Size | Question screens measured | Last answer control newly below | Next newly below |")
    L.append("|---|---|---|---|---|")
    for m, s in order:
        g = fc.get((m, s), {"option": [], "next": [], "measured": 0})
        L.append("| %s | %s | %d | %d%s | %d%s |" % (
            "Aa" if m == "aa" else "normal", s, g["measured"], len(g["option"]),
            (": " + ", ".join(sorted(g["option"]))) if g["option"] else "", len(g["next"]),
            (": " + ", ".join(sorted(g["next"]))) if g["next"] else ""))
    L.append("")
    # page-owned
    L.append("## Page-owned hits")
    L.append("")
    L.append("Per page: distinct targets under 44px (one per selector and label, over every screen, size and mode), and "
             "the smallest, worst first (by its smaller side).")
    L.append("")
    rows = []
    for pg, items in page_owned.items():
        distinct = {}
        for r, t in items:
            k = (t["sel"], t["text"])
            cur = distinct.get(k)
            if cur is None or min(t["w"], t["h"]) < min(cur[1]["w"], cur[1]["h"]):
                distinct[k] = (r, t)
        worst_r, worst = min(distinct.values(), key=lambda rt: (min(rt[1]["w"], rt[1]["h"]), rt[1]["w"] * rt[1]["h"]))
        rows.append((min(worst["w"], worst["h"]), pg, len(distinct), worst_r, worst))
    rows.sort(key=lambda x: (x[0], x[1]))
    L.append("Pages with any: **%d** of %d." % (len(rows), len(pages)))
    L.append("")
    L.append("| Page | Hits | Smallest target | Its size (w x h) | Where | Set by |")
    L.append("|---|---|---|---|---|---|")
    for _, pg, n, r, t in rows:
        owner, rel, line, sel, decl = t["_place"]
        L.append("| %s | %d | `%s`%s | %gx%g | %s %s, %s | `%s%s` %s |" % (
            pg, n, t["sel"].replace("|", "\\|"), (" \"%s\"" % t["text"].replace("|", "/")) if t["text"] else "",
            t["w"], t["h"], r["size"], "Aa" if r["mode"] == "aa" else "normal", r["screen"],
            rel, (":%d" % line) if line else "", ("(%s) " % sel.replace("|", "\\|")) + decl if sel else decl))
    L.append("")
    # inline
    L.append("## Inline links (not judged)")
    L.append("")
    L.append("Distinct inline links per page (over every screen, size and mode).")
    L.append("")
    per = {}
    for r, t in inline:
        per.setdefault(r["page"], set()).add((t["sel"], t["text"]))
    L.append("| Page | Inline links |")
    L.append("|---|---|")
    for pg in sorted(per, key=lambda p: (-len(per[p]), p)):
        L.append("| %s | %d |" % (pg, len(per[pg])))
    L.append("")
    L.append("## Unmeasured screens")
    L.append("")
    if unreached:
        L.append("| Page | Screen | Sizes and modes | Why (the driver's words) |")
        L.append("|---|---|---|---|")
        by = {}
        for r in screens:
            if not r.get("reached") and not (r["screen"] == "start" and r.get("note", "").startswith("no start screen")):
                by.setdefault((r["page"], r["screen"]), []).append(r)
        for (pg, sc), rs in sorted(by.items()):
            L.append("| %s | %s | %s | %s |" % (pg, sc, ", ".join("%s %s" % (x["size"], x["mode"]) for x in rs),
                                                  "; ".join(sorted({x.get("note", "") or "–" for x in rs})).replace("|", "/")))
    else:
        L.append("None.")
    L.append("")
    if unmeasured_note:
        L.append(unmeasured_note)
        L.append("")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write("\n".join(L))
    print("wrote", os.path.relpath(path, ROOT))


# Whether a larger tap area without a larger visible box looks possible: read from each part's own CSS and layout,
# never measured (the report marks the column "inferred").
INFERRED = {
    ASSETS + "site-footer.css":
        "Inferred: not upward without covering the page's bottom 4px above the bar (the bar is fixed to the screen's "
        "bottom edge and its links already fill its 40px); sideways, the links could take more padding only where the "
        "phone row (About, Contact, Privacy, Feedback) still fits.",
    ASSETS + "fraction-input.js":
        "Inferred: not upward or downward: a fraction's top and bottom boxes sit .1rem apart (under 700px tall) with the "
        "2px bar between, so a larger area would overlap the other box; the boxes are already 44px or more wide.",
    ASSETS + "page-bar.css":
        "Inferred: possibly: the button is 30px tall inside the 48px bar (page-bar.css:27), so a tap area up to the "
        "bar's height fits without the bar growing.",
    ASSETS + "teacher-invite.js":
        "Inferred: possibly: it is a text link whose height is its line (font: inherit); vertical padding on the link "
        "would enlarge the area, overlapping the lines around it where it wraps.",
    ASSETS + "launch-sash.css":
        "Inferred: not without the strip growing or the area overlapping the hero above or the ticker below (the strip "
        "is full width, in the page's flow).",
    ASSETS + "stage-exit.css":
        "Inferred: possibly: the button is already 44px tall (its -12px margins keep the HUD's height) and 2px short "
        "in width; horizontal padding would add 2px to the HUD row.",
}


def load_rows(out_dir):
    screens, commit = [], ""
    for mode in ("normal", "aa"):
        p = os.path.join(out_dir, "%s.json" % mode)
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as fh:
                d = json.load(fh)
            commit = commit or {"head": d.get("commit", ""), "main": d.get("main", "")}
            screens += d["screens"]
    return screens, commit or {"head": "", "main": ""}


def selftest():
    fails = []

    def check(name, ok):
        print("  %s %s" % ("PASS" if ok else "FAIL", name))
        if not ok:
            fails.append(name)

    css = [".page-bar .a11y-btn {", "  flex: none;", "  height: 30px;", "}", ".x{height:44px}"]
    check("rule_line finds the property line in a CSS block", rule_line(css, ".page-bar .a11y-btn", "height", "30px") == 3)
    js = ["  '.mfi-in{width:4.2rem;height:44px}',", "  '@media (max-height:700px){.mfi-in{height:40px;width:3.8rem}}',"]
    check("rule_line finds the media rule's line in a JS string", rule_line(js, ".mfi-in", "height", "40px") == 2)
    check("rule_line falls back to the selector's line", rule_line(css, ".page-bar .a11y-btn", "height", "31px") == 1)
    check("rule_line: 0 when the selector is absent", rule_line(css, ".nope", "height", "30px") == 0)
    rows = [
        {"screen": "question", "reached": True, "footerFixed": True, "mode": "normal", "size": "375x667", "page": "a",
         "ask": {"bottom": 625, "top": 500, "fold": 627}, "next": {"found": True, "bottom": 600, "fold": 627}},
        {"screen": "question", "reached": True, "footerFixed": True, "mode": "normal", "size": "375x667", "page": "b",
         "ask": {"bottom": 700, "top": 500, "fold": 627}, "next": {"found": True, "bottom": 624, "fold": 627}},
        {"screen": "question", "reached": True, "footerFixed": True, "mode": "aa", "size": "320x568", "page": "c",
         "ask": {"bottom": 700, "top": 526, "fold": 528}, "next": None},
        {"screen": "question", "reached": True, "footerFixed": True, "mode": "aa", "size": "320x568", "page": "d",
         "ask": {"bottom": 700, "top": 520, "fold": 528}, "next": None},
    ]
    fc = fold_cost(rows, 4)
    check("fold_cost: an option 2px above the fold is newly below", fc[("normal", "375x667")]["option"] == ["a"])
    check("fold_cost: an option already below is not counted", "b" not in fc[("normal", "375x667")]["option"])
    check("fold_cost: Next 3px above the fold is newly below", fc[("normal", "375x667")]["next"] == ["b"])
    check("fold_cost: Aa 320 reads the first control (top)", fc[("aa", "320x568")]["option"] == ["c"])
    check("listed_games leaves the Unlisted section out", "glorious-gantt" not in listed_games() and len(listed_games()) > 50)
    check("place: an assets sheet is shared", place({"prop": "height", "value": "30px", "selector": ".page-bar .a11y-btn",
                                                     "sheet": {"href": "/schools/assets/page-bar.css"}}, "x.html")[0] == "shared")
    check("place: a page's own <style> is page-owned", place({"prop": "height", "value": "30px", "selector": ".q",
                                                             "sheet": {"styleId": "", "inPage": True}}, "games/x/index.html")[:2]
          == ("page", "games/x/index.html"))
    check("owner_file: fraction-input.js injects mfi-css", owner_file("mfi-css") == ASSETS + "fraction-input.js")
    # MEASURE-ERRORS (12 Dec 2026): a programming error on the driven path or the load-only path fails the run; only a
    # driver error is a note. A fake browser, no Chromium.
    class LoadPage(mpf.FakePage):
        def __init__(self, fault, route_fault=None):
            super().__init__(None, route_fault)
            self._load_fault = fault

        async def evaluate(self, js, arg=None):
            if js == TAP_JS and self._load_fault:
                raise self._load_fault
            return await super().evaluate(js, arg)

    def run_page(key, page):
        try:
            return asyncio.run(measure_page(mpf.FakeBrowser(page), "http://x", key, (390, 844), False)), None
        except BaseException as exc:
            return None, exc
    rows, exc = run_page("sequence-solver", mpf.FakePage(AttributeError("opts.nothing")))
    check("a programming error in the driven path fails the run", isinstance(exc, AttributeError))
    rows, exc = run_page("sequence-solver", mpf.FakePage(mpf.DRIVER_ERRORS[0]("Target closed")))
    check("a Playwright error in the driven path is the question row's note",
          exc is None and rows[0][1]["note"] == "driver: Target closed")
    rows, exc = run_page("@home", LoadPage(AttributeError("TAP_JS")))
    check("a programming error on the load-only path fails the run", isinstance(exc, AttributeError))
    rows, exc = run_page("@home", LoadPage(mpf.DRIVER_ERRORS[0]("Target closed")))
    check("a Playwright error on the load-only path is the row's note",
          exc is None and rows[0][0]["note"] == "driver: Target closed")
    rows, exc = run_page("@home", LoadPage(None, route_fault=AttributeError("route")))
    check("a programming error in the load-only route handler fails the run", isinstance(exc, AttributeError))
    check("measure_one is handed MeasureOptions, never a namespace",
          _phone_options(True) == mpf.MeasureOptions(aa=True, laptop=False))
    print("selftest: %s" % ("FAIL (%d)" % len(fails) if fails else "PASS"))
    return 1 if fails else 0


def main():
    if "--selftest" in sys.argv[1:]:
        sys.exit(selftest())
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--only", help="listed game slugs and @page keys, comma-separated")
    ap.add_argument("--modes", default="normal,aa")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "docs", "audits", "tap-target-survey-%s" % STAMP))
    ap.add_argument("--md", default=os.path.join(ROOT, "docs", "audits", "tap-target-survey-%s.md" % STAMP))
    ap.add_argument("--report-only", action="store_true", help="rebuild the report from the raw rows")
    ap.add_argument("--chromium", help="launch this Chromium binary instead of Playwright's own")
    args = ap.parse_args()
    args.modes = [m.strip() for m in args.modes.split(",") if m.strip() in ("normal", "aa")]
    if not args.report_only:
        asyncio.run(run(args))
    screens, commit = load_rows(args.out_dir)
    write_report(screens, args.md, commit)


if __name__ == "__main__":
    main()
