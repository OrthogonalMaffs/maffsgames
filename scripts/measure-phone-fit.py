#!/usr/bin/env python3
"""Does each game fit a phone? A report with one gate (canon §7.6.1, the phone rule).

    python scripts/measure-phone-fit.py                 # every roster game -> docs/phone-fit-report.md
    python scripts/measure-phone-fit.py --aa            # the same in Aa (OpenDyslexic) mode
    python scripts/measure-phone-fit.py --laptop        # 1366x768 and 1280x720, normal mode (ruling R2)
    python scripts/measure-phone-fit.py --only new-shapes
    python scripts/measure-phone-fit.py --only new-shapes,split-it   # several games: a list, no spaces needed
    python scripts/measure-phone-fit.py --workers 6
    python scripts/measure-phone-fit.py --selftest      # the classification, planted cases (no browser)

THE GATE (canon 7.6.1; Jon's rulings of 26 Oct 2026): in normal mode at every size, and in Aa mode at 375x667 and
390x844, the LAST answer option must end above the fold, so a student never chooses from three of four options
without knowing it. In Aa mode at 320x568, the recorded exception (OpenDyslexic cannot fit a long GCSE prompt and
its feedback on that screen), the options must START above the fold, and an overflow beyond that is WARN.
--laptop (ruling R2): at 1366x768 and 1280x720, normal mode, the last answer option AND Next after a wrong answer
end above the fold. And (Jon, 12 Dec 2026) for a game with a start picture, a cover or its own art as
scripts/apply-start-art.py classifies it, the Start control is measured twice on the start screen, as served and with the
picture hidden: the entry "1280x720 start" fails only when Start ends above the fold without the picture and below it
with it. Below the fold either way is a tall start screen: reported (todo SLIM-START), never judged. Phones: the start
screen is reported only. In every mode the page must not scroll sideways, on the asking screen or after a wrong answer.
A canvas question (no option group, input or submit) is measured by the canvas's own box and the buttons beside it.
A container marked data-mfg-aside="<what>" (a leaderboard) holds no part of the answer: its controls are never counted
or pressed, and an option group found inside one FAILS (ASIDE_GUARD), whatever the lists say.
The lists in scripts/phone-fit-state.json, per mode ("normal", "aa", "laptop"), grow only when the measurement itself
improves, with Jon's ruling, never because of a new fault: "known-failures" (each game with the entries at which it
fails the gate: reported, never failed), "sideways" (each game with the sizes at which it scrolls sideways) and
"unmeasurable" (the games this driver cannot measure, so they never read as passing). A failure not on its list, a
listed entry that now passes or now measures, and an unmeasurable game not on its list each make the run exit 1. On a
phone, Next below the fold is FAIL: reported, not a gate, except in Aa at 375x667 and 390x844, where it is judged (the
entry "375x667 next", against the "aa" known-failures list; AA-PHONE-FOLD-ADOPT, Jon's ruling C, 22 Dec 2026). Run in CI by .github/workflows/phone-fit-full.yml.

For every game on the roster, at 320x568, 375x667 and 390x844, it loads the game
(bare URL, so its default level), gets to the first question and records:

  ASKING  are the answer controls above the fold?  The controls are the option
          group tier 3 finds by behaviour (a keypad is a group too), plus a typed
          input and its submit control where the game has them.
  WRONG   after a wrong answer, is Next above the fold?  It answers until the
          game itself reports `question_answered` with `correct: false`, then
          looks for `.maffs-next` or a continue-like control (tier 3's rule).

The fold is the viewport height minus the fixed site footer, measured from the
top of the page: what a student sees without scrolling. It also records whether
the page scrolls sideways.

UNMEASURABLE is not a failure. It means the driver could not reach that state
(a drag game, a canvas, a second phase it cannot complete, or a wrong answer it
could not produce), exactly as tier 3's UNSUPPORTED. "no Next" means a wrong
answer was produced and no Next control appeared: the game auto-advances or
waits on something else, which is canon §7.6's business, not this report's.
After the wrong answer the driver waits for Next (PHONE-FIT-WAIT-NEXT, 21 Nov
2026): up to NEXT_WAIT_MS after the layout settles, until a Next has held still
for 500 ms (measured there) or the question changes (no Next). Before, it looked
once, and a Next that came after the layout first went quiet read as no Next.

What it cannot see: the on-screen keyboard over a native text input (headless
Chromium has none), any level but the default, and any question but the first
few. A pass here is a floor, not a warranty. Aa (OpenDyslexic) mode is measured
only when asked: --aa sets the shared toggle's stored preference (localStorage
`mfg_accessible`) before the page loads, so the game starts in Aa mode exactly
as it would for a student who had turned it on.

It reuses tier 3's page-side driver and its network guard from check-site.py, so
nothing it does can write to the Events sheet or the leaderboard. Two options
exist only for a sandbox that cannot reach the CDNs directly; CI needs neither:
--katex-dir serves cdn.jsdelivr.net's KaTeX 0.16.9 from a local copy of the npm
package's dist/, and --proxy-from-env routes Chromium through $HTTPS_PROXY
(which re-signs TLS, so certificate errors are ignored when it is used).
--chromium names a browser binary when Playwright's own build is not installed.
"""
import argparse
import asyncio
import contextlib
import dataclasses
import datetime
import importlib.util
import io
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import local_browser  # noqa: E402

_spec = importlib.util.spec_from_file_location("check_site", os.path.join(HERE, "check-site.py"))
cs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cs)

_spec_sa = importlib.util.spec_from_file_location("apply_start_art", os.path.join(HERE, "apply-start-art.py"))
sa = importlib.util.module_from_spec(_spec_sa)
_spec_sa.loader.exec_module(sa)

try:
    from playwright.async_api import Error as _PlaywrightError
except ImportError:   # --selftest runs without Playwright; so does nothing that could raise one
    class _PlaywrightError(Exception):
        pass

# What a page may do to a driver that is no fault of the driver's: a navigation or evaluation that fails, a context that
# closes, a timeout (Playwright's TimeoutError is a subclass of its Error). measure_one() and its callers tolerate these
# and nothing else, so a programming error fails the run instead of becoming a note (MEASURE-ERRORS, 12 Dec 2026).
# Never widen it to make a run pass.
DRIVER_ERRORS = (_PlaywrightError, asyncio.TimeoutError)


def guarded_route(serve, faults):
    """A page.route() handler around `serve`. A request that is already gone (page closed, route handled) is no fault of
    ours. Anything else is a fault in `serve`: appended to `faults`, for the caller to raise after the run, because
    Playwright does not hand a handler's exception back to the code awaiting the page."""
    async def route(r):
        try:
            return await serve(r)
        except DRIVER_ERRORS:
            return None
        except BaseException as exc:
            if isinstance(exc, Exception):
                faults.append(exc)
            raise
    return route


@dataclasses.dataclass(frozen=True)
class MeasureOptions:
    """Everything measure_one() reads from its caller, in one place (MEASURE-ERRORS). aa and laptop have no defaults: a
    caller says which it measures, so a new field can never be silently missing from one of the callers."""
    aa: bool
    laptop: bool
    fonts: str = "real"
    katex_dir: str = None
    proxy_from_env: bool = False


ROOT = bc.ROOT
SIZES = [(320, 568), (375, 667), (390, 844)]
LAPTOP_SIZES = [(1366, 768), (1280, 720)]   # ruling R2 (Jon, 26 Oct 2026): judged with --laptop, normal mode
KATEX_PREFIX = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
DEFAULT_OUT = os.path.join(ROOT, "docs", "phone-fit-report.md")
FOOTER_PAGES = ("index.html", "games/prime-or-composite/index.html", "parents/fractions/index.html")
FOOTER_WIDTHS = (320, 375, 390, 810, 1280)
FOOTER_PHONE_LINKS = ("About", "Contact", "Privacy", "Feedback")


async def check_footer_pages(browser, base, overrides=None):
    """The canonical footer has one phone row and one wide row in real fonts."""
    failures = []
    for width in FOOTER_WIDTHS:
        ctx = await browser.new_context(viewport={"width": width, "height": 720})
        page = await ctx.new_page()

        async def serve(r):
            url = r.request.url
            path = url.split("?", 1)[0].removeprefix(base)
            if overrides and path in overrides:
                return await r.fulfill(body=overrides[path],
                                       content_type="text/css" if path.endswith(".css") else "text/html")
            if bc.is_font_cdn(url):
                got = bc.real_font_response(url)
                return await (r.fulfill(**got) if got else r.abort())
            if cs.block_reason(url):
                return await r.abort()
            return await r.continue_()

        route_faults = []
        await page.route("**/*", guarded_route(serve, route_faults))
        for rel in FOOTER_PAGES:
            await page.goto(base + "/" + rel + "?cb=%d" % time.time_ns(),
                            wait_until="domcontentloaded", timeout=20000)
            await page.evaluate(bc.settle_js())
            found = await page.evaluate("""() => {
                const f = document.querySelector('.site-footer');
                if (!f) return null;
                const links = [...f.querySelectorAll('a')]
                    .filter(a => getComputedStyle(a).display !== 'none' && a.getBoundingClientRect().width > 0)
                    .map(a => a.textContent.trim());
                const shown = [...f.querySelectorAll('a')]
                    .filter(a => getComputedStyle(a).display !== 'none' && a.getBoundingClientRect().width > 0);
                const left = shown.length ? shown[0].getBoundingClientRect().left : 0;
                const right = shown.length ? shown[shown.length - 1].getBoundingClientRect().right : 0;
                return {links, scroll:f.scrollWidth, client:f.clientWidth,
                    height:f.getBoundingClientRect().height,
                    centre:Math.abs(left - (innerWidth - right))};
            }""")
            want = FOOTER_PHONE_LINKS if width < 810 else tuple(
                ("About", "Leaderboards", "Spec Map", "Parent guides", "What's changed",
                 "Ugh, stats", "Printable packs", "Contact", "Privacy", "Feedback"))
            if (not found or tuple(found["links"]) != want or
                    found["scroll"] > found["client"] or found["height"] != 40 or
                    found["centre"] > 1):
                failures.append("%s at %dpx: %s" % (rel, width, found))
        if route_faults:   # Playwright does not hand a handler's exception back to goto() (BROAD-CATCH-FIX)
            raise route_faults[0]
        await ctx.close()
    for failure in failures:
        print("  FAIL footer " + failure)
    print("footer widths: %s (%d pages x %d widths)" %
          ("FAIL" if failures else "PASS", len(FOOTER_PAGES), len(FOOTER_WIDTHS)))
    return not failures

# Runs after TIER3_INIT. Tier 3 records which event fired and its question index;
# this report also needs whether the answer was right, so mfg's accessor is
# replaced by one that records `correct` too. Same contract as tier 3's: whatever
# the page assigns to window.mfg is kept and still called.
CORRECT_INIT = r"""
(() => {
  // Timed changes still to come, for settle() (contract PHONE-FIT-DRIVER): a one-shot setTimeout of 200 ms to 5 s
  // (a section banner, a reveal, MaffsNext's floor) is pending until it fires or is cleared. A timer armed again by
  // its own callback with the same delay is a clock or an animation loop, not a change to wait for, and is ignored.
  const pendingTimers = new Map();
  let firingDelay = null;
  const oSet = window.setTimeout, oClear = window.clearTimeout;
  window.setTimeout = function (fn, delay) {
    const d = Number(delay) || 0;
    const chained = firingDelay !== null && firingDelay === d;
    const rest = Array.prototype.slice.call(arguments, 2);
    let id;
    const wrapped = function () {
      pendingTimers.delete(id);
      const prev = firingDelay; firingDelay = d;
      try { return typeof fn === 'function' ? fn.apply(this, rest) : (0, eval)(String(fn)); }
      finally { firingDelay = prev; }
    };
    id = oSet.call(window, wrapped, delay);
    if (d >= 200 && d <= 5000 && !chained) pendingTimers.set(id, Date.now() + d);
    return id;
  };
  window.clearTimeout = function (id) { pendingTimers.delete(id); return oClear.call(window, id); };
  window.__pfPending = function () {
    const now = Date.now(); let n = 0;
    pendingTimers.forEach(function (due, id) { if (due >= now - 50) n++; else pendingTimers.delete(id); });
    return n;
  };

  let real = null;
  try {
    Object.defineProperty(window, 'mfg', {
      configurable: true,
      get: function () {
        return function () {
          try {
            const d = arguments[1] || {};
            window.__mfgEvents.push({ e: arguments[0], i: d.question_index,
                                      c: (typeof d.correct === 'boolean') ? d.correct : null });
          } catch (err) {}
          if (typeof real === 'function') { try { return real.apply(this, arguments); } catch (err) {} }
        };
      },
      set: function (v) { real = v; }
    });
  } catch (err) {}

  window.__pfLastAnswer = function () {
    const ev = (window.__mfgEvents || []).filter(function (r) { return r.e === 'question_answered'; });
    return ev.length ? { n: ev.length, c: ev[ev.length - 1].c } : { n: 0, c: null };
  };

  function vis(el) {
    if (!el) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return false;
    const s = getComputedStyle(el);
    return s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0';
  }
  function bottom(el) { return Math.round(el.getBoundingClientRect().bottom + window.scrollY); }
  function top(el) { return Math.round(el.getBoundingClientRect().top + window.scrollY); }
  function fold() {
    const f = document.querySelector('.site-footer');
    const fixed = f && getComputedStyle(f).position === 'fixed' && vis(f);
    return window.innerHeight - (fixed ? Math.round(f.getBoundingClientRect().height) : 0);
  }
  const SUBMIT_RE = /^(check|submit|answer|enter|go|calculate|confirm|done|finish)\b/;
  const CONTINUE_RE = /^(got it|next|continue|carry on|onward|ok|okay)\b/;
  function txt(el) { return (el.textContent || '').trim().replace(/\s+/g, ' ').toLowerCase(); }
  function clickables() {
    return [...document.querySelectorAll('button, a, [role="button"], input[type="submit"], input[type="button"]')]
      .filter(function (el) { return vis(el) && !el.closest('.site-footer, header'); });
  }

  // A declared non-answer region (canon 7.6.1): a leaderboard's name box and "Submit Score" read as answer controls
  // by every rule below, so nothing inside [data-mfg-aside] counts.
  function aside(el) { return el.closest('[data-mfg-aside]'); }

  // The answer controls on the asking screen, by tier 3's own reading of the page.
  window.__pfAsking = function () {
    window.__mfgProbe();
    const regions = new Map();
    document.querySelectorAll('[data-mfg-aside]').forEach(function (r) { regions.set(r, new Set()); });
    const counted = function (el) {
      const r = aside(el);
      if (r) regions.get(r).add(el);
      return !r;
    };
    // The guard: tier 3's option group inside an aside means the marker hides the answer, or the probe has picked up
    // the leaderboard. Either way the row fails; it never passes by measuring what is left.
    const inAside = (window.__mfgGroup || []).some(aside);
    const els = (window.__mfgGroup || []).filter(vis).filter(counted);
    document.querySelectorAll('input, textarea, [contenteditable="true"]').forEach(function (el) {
      const t = (el.getAttribute('type') || 'text').toLowerCase();
      if (el.disabled || el.readOnly || !vis(el)) return;
      if (el.tagName === 'INPUT' && ['text', 'number', 'tel', ''].indexOf(t) === -1) return;
      if (counted(el)) els.push(el);
    });
    clickables().forEach(function (el) {
      if (els.indexOf(el) === -1 && SUBMIT_RE.test(txt(el)) && counted(el)) els.push(el);
    });
    // (PLOT-MIGRATE, 30 Dec 2026: a drawing made by the shared plotter, schools/assets/plot.js, is the same: the answer is a
    // press on it, so its box counts as the canvas's does.)
    // A canvas question (contract FOLD-COMPONENTS, Jon 26 Oct 2026): the answer is a tap on the canvas, so with no
    // option group, input or submit the canvas's own box is the answer area, with the controls next to it: every
    // visible button that starts at or below the canvas's top (Fire, Undo, Check), never a link or the header's.
    let canvas = false;
    if (!els.length) {
      const cv = [...document.querySelectorAll('canvas, .maffs-plot')].filter(function (el) { return vis(el) && !el.closest('.site-footer, header') && counted(el); });
      if (cv.length) {
        canvas = true;
        const t0 = Math.min.apply(null, cv.map(top));
        cv.forEach(function (el) { els.push(el); });
        clickables().forEach(function (el) {
          if (el.tagName !== 'A' && els.indexOf(el) === -1 && top(el) >= t0 && counted(el)) els.push(el);
        });
      }
    }
    return {
      n: els.length, canvas: canvas, inAside: inAside,
      asides: [...regions].map(function (e) { return { value: e[0].getAttribute('data-mfg-aside'), skipped: e[1].size }; }),
      bottom: els.length ? Math.max.apply(null, els.map(bottom)) : null,
      top: els.length ? Math.min.apply(null, els.map(top)) : null,
      fold: fold(),
      sw: document.documentElement.scrollWidth, vw: window.innerWidth
    };
  };

  // tier 3's __mfgClickSubmit skips the option group, because a submit inside a
  // group of answers is usually an answer. A keypad is the exception: its Enter
  // sits in the same grid as its digits (new-shapes, six-sevens-bruv). This one
  // looks everywhere, and is only used after a press has failed to be marked.
  window.__pfSubmit = function () {
    let hit = null;
    clickables().forEach(function (c) {
      if (!hit && !c.disabled && !aside(c) && SUBMIT_RE.test(txt(c))) hit = c;
    });
    if (!hit) return '';
    hit.click();
    return (hit.textContent || '').trim().slice(0, 20);
  };

  // The layout's signature, for settle(): every visible control's box and the page's size. Text is left out on
  // purpose: a ticking clock changes text every second without moving anything a student must reach.
  window.__pfSig = function () {
    const parts = [document.documentElement.scrollHeight, document.documentElement.scrollWidth];
    document.querySelectorAll('button, a, input, select, textarea, canvas, svg, [role="button"]').forEach(function (el) {
      if (!vis(el)) return;
      const r = el.getBoundingClientRect();
      parts.push(Math.round(r.left) + ',' + Math.round(r.top + window.scrollY) + ',' + Math.round(r.width) + ',' + Math.round(r.height));
    });
    return parts.join('|');
  };

  // The start screen: reported on phones (Jon's correction, 26 Oct 2026), judged on a laptop for a game with a start
  // picture (Jon, 12 Dec 2026): where the level picker (the option
  // group tier 3 finds on the start screen) and the Start control end against the fold.
  window.__pfStart = function () {
    window.__mfgProbe();
    const picker = (window.__mfgGroup || []).filter(vis);
    const start = (window.__mfgStartEls ? window.__mfgStartEls() : []).filter(vis);
    const f = fold();
    return {
      picker: picker.length ? { n: picker.length, top: Math.min.apply(null, picker.map(top)), bottom: Math.max.apply(null, picker.map(bottom)), fold: f } : null,
      start: start.length ? { top: top(start[0]), bottom: bottom(start[0]), fold: f, label: (start[0].textContent || '').trim().slice(0, 20) } : null,
      fold: f, sw: document.documentElement.scrollWidth, vw: window.innerWidth
    };
  };

  window.__pfNext = function () {
    let el = document.querySelector('.maffs-next');
    if (!vis(el)) {
      el = null;
      const grp = window.__mfgGroup || [];
      clickables().forEach(function (c) {
        if (el || grp.indexOf(c) !== -1) return;
        const t = txt(c);
        if (CONTINUE_RE.test(t) || t.indexOf('next question') !== -1) el = c;
      });
    }
    return {
      found: !!el, bottom: el ? bottom(el) : null, fold: fold(),
      label: el ? (el.textContent || '').trim().slice(0, 30) : '',
      sw: document.documentElement.scrollWidth, vw: window.innerWidth
    };
  };
})();
"""


QUIET_MS, CEILING_MS, STEP_MS = 500, 5000, 100


def settle_point(samples, quiet=QUIET_MS, ceiling=CEILING_MS):
    """samples: [(t_ms, layout signature, timed changes pending), ...] in time order from the navigation. The time at
    which the layout has been unchanged for `quiet` ms with no timed change still due, with True; or the ceiling,
    with False (measured anyway). None: keep sampling. A banner that sits still for two seconds is stable to the eye
    and to the layout, so the pending timer that will remove it is what keeps the wait going. Pure, so --selftest
    plants a two-second banner through it."""
    last_change, prev = 0, object()
    for t, sig, pending in samples:
        if sig != prev:
            last_change, prev = t, sig
        if t - last_change >= quiet and not pending:
            return t, True
        if t >= ceiling:
            return t, False
    return None


async def settle(page):
    """Wait until the layout has been still for 500 ms with no timed change due (ceiling 5 s), sampling every 100 ms."""
    samples, t0 = [], time.monotonic()
    while True:
        try:
            sig, pending = await asyncio.wait_for(page.evaluate(
                "[window.__pfSig ? window.__pfSig() : '', window.__pfPending ? window.__pfPending() : 0]"), timeout=5)
        except DRIVER_ERRORS:   # a page that is navigating or closing has no signature yet; anything else is a fault
            sig, pending = None, 0
        samples.append((int((time.monotonic() - t0) * 1000), sig, pending))
        got = settle_point(samples)
        if got:
            return got
        await page.wait_for_timeout(STEP_MS)


NEXT_WAIT_MS = 6000   # PHONE-FIT-WAIT-NEXT (21 Nov 2026): how long after settle() a wrong answer's Next may take to appear

# One sample after a wrong answer: Next as __pfNext() finds it, and the option group's keys. __mfgProbe() overwrites
# window.__mfgGroup, which __pfNext() reads to leave the options out, so the group is put back as it was.
NEXT_SAMPLE_JS = """() => {
  const next = window.__pfNext();
  const g = window.__mfgGroup;
  const p = window.__mfgProbe();
  window.__mfgGroup = g;
  return {next: next, n: p.n, keys: p.keys};
}"""


def next_point(samples, asked_keys=(), wait=NEXT_WAIT_MS, quiet=QUIET_MS):
    """samples: [(t_ms from the first look, {"next": __pfNext(), "n", "keys"}), ...] in time order, taken after a wrong
    answer once settle() has returned. -> (t, the __pfNext() reading to record, why) or None (keep sampling).

    why: "settled", a Next found and its bottom unchanged for `quiet` ms (measured there); "advanced", no Next yet and
    the question has changed (an enabled option group of two or more whose keys differ from asked_keys: the game moved
    on by itself), recorded as no Next, as before; "timeout", `wait` ms passed: the last reading, a Next found but still
    moving or none at all. A typed-answer question has no keys to compare, so an auto-advance there runs to the
    timeout and is still no Next. Pure, so --selftest plants a late Next and an auto-advance through it.
    Before this contract the driver recorded samples[0] alone: a Next that came after settle() read as no Next."""
    since = None
    asked = list(asked_keys or ())
    for t, s in samples:
        nxt = s["next"]
        if nxt.get("found"):
            if since is None or nxt["bottom"] != since[1]:
                since = (t, nxt["bottom"])
            if t - since[0] >= quiet:
                return t, nxt, "settled"
        else:
            since = None
            if asked and s.get("n", 0) >= 2 and list(s.get("keys") or ()) != asked:
                return t, nxt, "advanced"
        if t >= wait:
            return t, nxt, "timeout"
    return None


async def wait_next(page, asked_keys=()):
    """After a wrong answer and settle(): sample every 100 ms until next_point() decides (NEXT_WAIT_MS at most)."""
    samples, t0 = [], time.monotonic()
    while True:
        s = await asyncio.wait_for(page.evaluate(NEXT_SAMPLE_JS), timeout=10)
        samples.append((int((time.monotonic() - t0) * 1000), s))
        got = next_point(samples, asked_keys)
        if got:
            t, nxt, why = got
            return dict(nxt, waited=t, why=why)
        await page.wait_for_timeout(STEP_MS)


# Why a game could not be measured, in the driver's own words: whether it started and what it could press.
SEEN_JS = r"""() => {
  const st = window.__mfgStats ? window.__mfgStats() : {};
  const vis = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 2 && r.height > 2 && s.display !== 'none' && s.visibility !== 'hidden' && !el.closest('.site-footer, header'); };
  const seen = [...document.querySelectorAll('button, [role="button"], canvas, svg')].filter(vis)
    .map(el => el.tagName === 'CANVAS' ? 'a canvas' : el.tagName.toLowerCase() === 'svg' ? 'a drawing' :
         '"' + (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 24) + '"')
    .filter((x, i, a) => a.indexOf(x) === i).slice(0, 4);
  return (st.started ? 'started; ' : 'not started; ') + 'no option group, input or submit; it shows ' + (seen.join(', ') || 'nothing to press');
}"""


_spec_al = importlib.util.spec_from_file_location("check_answer_lock", os.path.join(HERE, "check-answer-lock.py"))
_al = None


def declared_start(slug):
    """The game's own 'start' from its maffs-lock-hint (canon 7.6.0), or ''. Read with check-answer-lock.py's parser."""
    global _al
    if _al is None:
        _al = importlib.util.module_from_spec(_spec_al)
        _spec_al.loader.exec_module(_al)
    with open(os.path.join(ROOT, "games", slug, "index.html"), encoding="utf-8") as fh:
        hint, faults = _al.read_hint(fh.read())
    return "" if faults else hint.get("start", "")


def roster_slugs():
    return [s for s in bc.roster_levels()[1]
            if os.path.isfile(os.path.join(ROOT, "games", s, "index.html"))]


async def measure_one(browser, base, slug, size, opts):
    w, h = size
    out = {"slug": slug, "w": w, "h": h, "ask": None, "wrong": None, "note": ""}
    ctx = await browser.new_context(viewport={"width": w, "height": h},
                                    ignore_https_errors=bool(opts.proxy_from_env))
    # Seeded as tier 1's phone pass is (cs.PHONE_SEED: Math.random from the page's own path), so every run measures the
    # same first question and two runs, such as --fonts real and --fonts fallback, compare cell by cell.
    await ctx.add_init_script(cs.PHONE_SEED)
    await ctx.add_init_script(cs.TIER3_INIT)
    await ctx.add_init_script(CORRECT_INIT)
    if opts.aa:
        await ctx.add_init_script(AA_INIT)
    page = await ctx.new_page()
    escaped = []
    page.on("requestfinished", lambda r: escaped.append(r.url) if cs.is_write_host(r.url) else None)

    route_faults = []

    async def serve(r):
        url = r.request.url
        # The fonts students see (FONT-FIT): KaTeX and Google Fonts from their pinned copies, never the network.
        # --fonts fallback is the old way, for comparison: Google Fonts blocked, KaTeX still real.
        if bc.is_font_cdn(url):
            if opts.fonts == "fallback" and not url.startswith(bc.KATEX_CDN):
                return await r.abort()
            got = bc.real_font_response(url)
            return await (r.fulfill(**got) if got else r.abort())
        if opts.katex_dir and url.startswith(KATEX_PREFIX):
            p = os.path.join(opts.katex_dir, url[len(KATEX_PREFIX):].split("?")[0])
            if os.path.isfile(p):
                return await r.fulfill(path=p)
        if cs.block_reason(url):
            return await r.abort()
        return await r.continue_()

    route = guarded_route(serve, route_faults)
    await page.route("**/*", route)

    async def ev(js, arg=None):
        return await asyncio.wait_for(page.evaluate(js, arg), timeout=10)

    try:
        cb = "?cb=%d%d" % (int(time.time() * 1000), random.randint(1000, 9999))
        await page.goto(base + "/games/%s/index.html%s" % (slug, cb),
                        wait_until="domcontentloaded", timeout=20000)
        try:
            await asyncio.wait_for(page.evaluate("document.fonts.ready.then(() => 1)"), timeout=8)
        except DRIVER_ERRORS:
            pass
        await settle(page)

        # The start screen, as it first shows, for the report (judged only on a laptop, with a start picture): measured before anything is pressed.
        if not (await ev("window.__mfgStats()"))["started"]:
            await ev("window.scrollTo(0, 0)")
            out["start"] = await ev("window.__pfStart()")
            # Laptop, a game with a start picture (Jon, 12 Dec 2026): the same measurement with the picture hidden, then
            # the style removed and the layout settled again before anything is pressed, so every later measurement is
            # the page as served. The gate is the difference (start_sizes).
            sel = picture_selector(slug) if opts.laptop else None
            if sel:
                await ev("""(sel) => { const st = document.createElement('style'); st.id = '__pfHidePic';
                    st.textContent = sel + '{display:none!important}'; document.head.appendChild(st); }""", sel)
                await settle(page)
                await ev("window.scrollTo(0, 0)")
                out["start_nopic"] = await ev("window.__pfStart()")
                await ev("(() => { const st = document.getElementById('__pfHidePic'); if (st) st.remove(); })()")
                await settle(page)

        # Getting to question 1, generically (contract PHONE-FIT-DRIVER): the first level or option, then Start,
        # waiting for the layout to settle after every press, so a timed banner (the Core Maths papers' two-second
        # section card) is over before anything is measured.
        picked = False
        for _ in range(5):
            if (await ev("window.__mfgStats()"))["started"]:
                break
            if not picked and (await ev("window.__mfgProbe()"))["n"] >= 2:
                await ev("window.__mfgClickOpt(0)")
                picked = True
            elif await ev("window.__mfgHasStart()"):
                await ev("window.__mfgClickStart()")
            elif (await ev("window.__mfgProbe()"))["n"] >= 2:
                await ev("window.__mfgClickOpt(0)")
            else:
                break
            await settle(page)
        if not (await ev("window.__mfgStats()"))["started"]:
            try:
                await ev("typeof window.startGame === 'function' && window.startGame()")
            except DRIVER_ERRORS:
                pass
        await settle(page)

        await ev("window.scrollTo(0, 0)")
        ask = await ev("window.__pfAsking()")
        async def still_on_start():
            # The question's controls sit where the level picker sat, AND the page's Start control (if it had one) is still
            # there. A picker that stays on screen through play (Estimation Golf's level bar) is not the start screen.
            st = out.get("start")
            if not (st and st.get("picker") and ask["n"] and ask.get("top") == st["picker"]["top"]):
                return False
            return not (st.get("start") and not await ev("window.__mfgHasStart()"))
        on_start = await still_on_start()
        hint = declared_start(slug)
        if (not ask["n"] or not (await ev("window.__mfgStats()"))["started"] or on_start) and hint:
            # The generic route reached no question; the page's own declared start (its maffs-lock-hint, canon 7.6.0).
            try:
                await asyncio.wait_for(page.evaluate("async () => { %s }" % hint), timeout=15)
            except DRIVER_ERRORS:
                pass
            await settle(page)
            await ev("window.scrollTo(0, 0)")
            ask = await ev("window.__pfAsking()")
            out["route"] = "declared start"
            on_start = await still_on_start()
        out["inAside"], out["asides"] = ask["inAside"], ask["asides"]
        if ask["inAside"]:
            # The guard fails this row (classify): nothing further is pressed, least of all a control in the region.
            out["ask"] = ask if ask["n"] else None
            return out
        if on_start:
            # Still the start screen: what would be measured is the level picker, not a question.
            out["note"] = ("the start screen does not lead to a question generically (its first option, then %s); "
                           "no declared start" % ("'%s'" % out["start"]["start"]["label"] if out["start"].get("start") else "no Start control"))
            return out
        if not ask["n"]:
            out["note"] = await ev(SEEN_JS)
            return out
        out["ask"] = ask

        # A wrong answer, produced generically: answer by whatever the question
        # offers, read the game's own verdict, and on a right answer move on and
        # try a different option. Never more than five questions.
        for attempt in range(5):
            before = (await ev("window.__pfLastAnswer()"))["n"]
            probe = await ev("window.__mfgProbe()")

            async def marked(ms=2500):
                waited = 0
                while waited < ms:
                    await page.wait_for_timeout(250)
                    waited += 250
                    if (await ev("window.__pfLastAnswer()"))["n"] > before:
                        return True
                return False

            # A question may take more than one press before the game marks it:
            # a keypad wants digits then Enter, angle-ace wants the angle and then
            # the reason. Up to three phases, each answered by whatever it offers.
            got = False
            for phase in range(3):
                p = await ev("window.__mfgProbe()")
                if p["n"] >= 2:
                    await ev("(i) => window.__mfgClickOpt(i)", (attempt + 1 + phase) % p["n"])
                    if await marked():
                        got = True
                        break
                if await ev("window.__pfSubmit()"):
                    if await marked():
                        got = True
                        break
                if await ev("window.__mfgHasInput()"):
                    await ev("(v) => window.__mfgTypeAnswer(v)", "1")
                    if await marked():
                        got = True
                        break
                if p["n"] < 2 and not await ev("window.__mfgHasInput()"):
                    break
            if not got:
                out["note"] = "could not get an answer marked"
                break
            last = await ev("window.__pfLastAnswer()")
            if last["c"] is None:
                out["note"] = "the game does not report correct/incorrect"
                break
            if last["c"] is False:
                await settle(page)
                await ev("window.scrollTo(0, 0)")
                # Wait for Next (PHONE-FIT-WAIT-NEXT): a Next that appears after the layout first goes quiet is
                # measured where it settles, never read as no Next.
                out["wrong"] = await wait_next(page, p["keys"] if p["n"] >= 2 else ())   # the phase that was marked
                break
            # Right by chance: carry on to the next question and try again.
            keys = probe["keys"]
            for _ in range(16):
                await page.wait_for_timeout(250)
                p2 = await ev("window.__mfgProbe()")
                if (await ev("window.__mfgStats()"))["completed"] or p2["atEnd"]:
                    break
                if (p2["n"] >= 2 and p2["keys"] != keys) or (not p2["n"] and await ev("window.__mfgHasInput()")):
                    break
                await ev("window.__mfgClickContinue()")
        else:
            out["note"] = "five answers, none wrong"
    except DRIVER_ERRORS as exc:
        out["note"] = "driver: " + str(exc).split("\n")[0][:90]
    finally:
        out["escaped"] = escaped
        await ctx.close()
    if route_faults:
        raise route_faults[0]
    return out


def size_key(r):
    return "%dx%d" % (r["w"], r["h"])


def has_picture(slug):
    """Does the game open on a start picture (a cover or its own art)? Decided by apply-start-art.py's own classification
    (START-LAPTOP, Jon, 12 Dec 2026), never a second list."""
    try:
        with open(sa.page(slug), encoding="utf-8") as fh:
            return sa.has_start_picture(slug, fh.read())
    except OSError:
        return False


def picture_selector(slug):
    """The CSS selector of the game's start picture, from apply-start-art.py (None: no picture)."""
    try:
        with open(sa.page(slug), encoding="utf-8") as fh:
            return sa.start_picture_selector(slug, fh.read())
    except OSError:
        return None


def _start_pair(r):
    """(served Start, Start with the picture hidden) for one row, or None when either was not measured: no picture, or no
    Start control found."""
    a = (r.get("start") or {}).get("start")
    b = (r.get("start_nopic") or {}).get("start")
    return (a, b) if a and b else None


def start_sizes(rows):
    """Jon's ruling (12 Dec 2026): "<size> start" fails only when the start PICTURE pushes Start below the fold, that is
    Start ends above the fold with the picture hidden and below it as served. A game whose Start control was not found,
    or that has no picture, is not judged."""
    out = []
    for r in rows:
        p = _start_pair(r)
        if p and p[0]["bottom"] > p[0]["fold"] and p[1]["bottom"] <= p[1]["fold"]:
            out.append(size_key(r) + " start")
    return out


def tall_sizes(rows):
    """The sizes at which Start ends below the fold with the picture hidden too: a tall start screen, reported, never
    judged (todo SLIM-START). Each is (size, served bottom, bottom without the picture, fold)."""
    out = []
    for r in rows:
        p = _start_pair(r)
        if p and p[0]["bottom"] > p[0]["fold"] and p[1]["bottom"] > p[1]["fold"]:
            out.append((size_key(r), p[0]["bottom"], p[1]["bottom"], p[1]["fold"]))
    return out


def gate_sizes(rows, mode="normal", picture=False):
    """The entries at which a game fails THE GATE (canon 7.6.1, Jon's rulings of 26 Oct 2026). Phones (modes "normal"
    and "aa"): the LAST answer control must end above the fold, in normal mode at every size and in Aa mode at 375x667
    and 390x844; in Aa at 320x568, the recorded exception, the controls must START above the fold; an entry is the
    size, "320x568". Laptops (mode "laptop", ruling R2): at 1366x768 and 1280x720 the last answer control AND Next after
    a wrong answer end above the fold; an entry is the size and the control, "1280x720 option" or "1280x720 next".
    In Aa on a phone (mode "aa", AA-PHONE-FOLD-ADOPT, Jon's ruling C, 22 Dec 2026) Next after a wrong answer must also end above
    the fold at 375x667 and 390x844: the entry "375x667 next". At 320x568 it stays reported (WARN_AA), not judged.
    On a laptop a game with a start picture is measured twice on its start screen, as served and with the picture hidden
    (Jon, 12 Dec 2026): the entry "1280x720 start" is a failure only when Start ends above the fold without the picture
    and below it with it. Below the fold either way is a tall start screen (tall_sizes): reported, never judged. A game
    with no picture, or no Start control found, is not judged on it.
    A size whose asking screen was not reached is not judged here (UNMEASURABLE is the game-level case)."""
    out = start_sizes(rows) if picture and mode == "laptop" else []
    for r in rows:
        a = r["ask"]
        if not a:
            continue
        if mode == "laptop":
            if a["bottom"] > a["fold"]:
                out.append(size_key(r) + " option")
            n = r["wrong"]
            if n and n.get("found") and n["bottom"] > n["fold"]:
                out.append(size_key(r) + " next")
            continue
        if mode == "aa" and r["w"] == 320:
            bad = a.get("top") is not None and a["top"] > a["fold"]
        else:
            bad = a["bottom"] > a["fold"]
        if bad:
            out.append(size_key(r))
        # Aa on a phone (AA-PHONE-FOLD-ADOPT, Jon's ruling C, 22 Dec 2026): Next after a wrong answer must end above the fold at
        # 375x667 and 390x844 too; an entry is the size and "next", as on a laptop. At 320x568 it stays reported, not judged.
        n = r["wrong"]
        if mode == "aa" and r["w"] in (375, 390) and n and n.get("found") and n["bottom"] > n["fold"]:
            out.append(size_key(r) + " next")
    return out


def sideways_sizes(rows):
    """The sizes at which the page scrolls sideways, on the asking screen or after a wrong answer (contract
    FOLD-COMPONENTS, Jon 26 Oct 2026: a gate in every mode, with its own list). The start screen is report-only (R4)."""
    return [size_key(r) for r in rows
            if any(m and m["sw"] > m["vw"] for m in (r["ask"], r["wrong"]))]


def classify(rows, mode="normal", known=(), unmeasurable_listed=False, sideways=(), exempt=None, picture=False):
    """One game's sizes in one mode -> (status, severity, detail).

    THE GATE (gate_sizes) and SIDEWAYS SCROLL (sideways_sizes), each against its own list in phone-fit-state.json. A
    failure not on the game's list is HARD_FAIL; a listed entry that now passes is STALE (take it off: the lists only
    shrink, canon 7.6.1); failures that are all listed are KNOWN_FAIL, reported, never failed. A game the driver cannot
    measure must be on the unmeasurable list (UNMEASURABLE), or it is UNMEASURABLE_NEW: it never reads as passing.
    HARD_FAIL, STALE and UNMEASURABLE_NEW make the run exit 1. On a phone, Next below the fold is FAIL: reported, not a
    gate (on a laptop it is the gate). In Aa at 320x568 an overflow that keeps the options starting above the fold is
    WARN (Aa at 320).

    exempt (the game's reason on the "scroll-exempt" list, canon 7.6.1's recorded exception for exam-length items,
    Jon 20 Nov 2026): the game may scroll at every size, so the fold is measured and reported (SCROLL_EXEMPT), never
    failed and never STALE. The laptop start rule (picture=True) still holds. Still required: no sideways scroll (against its sideways list, as for every game), and a
    Next control after a wrong answer wherever the driver produced one (no Next there is HARD_FAIL)."""
    known, sideways = set(known or ()), set(sideways or ())
    guard = [size_key(r) for r in rows if r.get("inAside")]
    if guard:
        return HARD_FAIL, 0, "%s: %s" % (ASIDE_GUARD, ", ".join(guard))
    aa = mode == "aa"
    asks = [r for r in rows if r["ask"]]
    wrongs = [r for r in rows if r["wrong"]]
    if not asks:
        why = rows[0]["note"] or "asking screen not reached"
        if known or sideways:
            return STALE, -10 ** 3, "unmeasurable, but on a known-failures list: take it off (the lists only shrink)"
        if unmeasurable_listed:
            return UNMEASURABLE, -10 ** 7, why
        return UNMEASURABLE_NEW, -10 ** 3, why + " (not on the unmeasurable list: it never reads as passing)"
    if unmeasurable_listed:
        return STALE, -10 ** 3, "measured, but on the unmeasurable list: take it off (the lists only shrink)"

    by = {size_key(r): r for r in rows}
    if exempt:
        side = sideways_sizes(rows)
        new_side = [k for k in side if k not in sideways]
        no_next = [size_key(r) for r in wrongs if not r["wrong"].get("found")]
        if new_side or no_next:
            parts = (["scrolls sideways, not on the sideways list: " + ", ".join(new_side)] if new_side else []) + (
                ["no Next after a wrong answer at " + ", ".join(no_next)] if no_next else [])
            return HARD_FAIL, 0, "scroll-exempt, but " + "; ".join(parts)
        stale_side = sorted(sideways - set(side))
        if stale_side:
            return STALE, -10 ** 3, ("on the sideways list at %s but does not scroll sideways there: take it off (the lists"
                                     " only shrink)" % ", ".join(stale_side))
        if picture and mode == "laptop":
            st_now = start_sizes(rows)
            new_st = [k for k in st_now if k not in known]
            if new_st:
                return HARD_FAIL, 0, "scroll-exempt, but the Start control ends below the fold, not on the known-failures list: " + ", ".join(new_st)
            if sorted(k for k in known if k.endswith(" start") and k not in st_now):
                return STALE, -10 ** 3, "on the known-failures list at a start entry that now fits: take it off (the lists only shrink)"
        below = []
        for r in asks:
            a = r["ask"]
            if mode == "aa" and r["w"] == 320:
                if a.get("top") is not None and a["top"] > a["fold"]:
                    below.append("%s (options start %d / %d)" % (size_key(r), a["top"], a["fold"]))
            elif a["bottom"] > a["fold"]:
                below.append("%s (last option %d / %d)" % (size_key(r), a["bottom"], a["fold"]))
        return SCROLL_EXEMPT, -10 ** 4, "%s; %s" % (exempt, ("below the fold, reported: " + ", ".join(below))
                                                    if below else "the sampled questions fit")
    canvas = " (a canvas: its box and the controls beside it)" if any(r["ask"].get("canvas") for r in asks) else ""

    def edge(k):
        size, _, what = k.partition(" ")
        r = by[size]
        if what == "start":
            s = r["start"]["start"]
            return "%s (Start %d / %d)" % (size, s["bottom"], s["fold"])
        if what == "next":
            return "%s (Next %d / %d)" % (size, r["wrong"]["bottom"], r["wrong"]["fold"])
        a = r["ask"]
        if aa and r["w"] == 320:
            return "%s (options start %d / %d)" % (size, a["top"], a["fold"])
        return "%s (last option %d / %d)" % (size, a["bottom"], a["fold"])

    def over(k):
        size, _, what = k.partition(" ")
        m = by[size]["start"]["start"] if what == "start" else by[size]["wrong"] if what == "next" else by[size]["ask"]
        return m["bottom"] - m["fold"]
    gate, side = gate_sizes(rows, mode, picture), sideways_sizes(rows)
    sev = max([over(k) for k in gate] + [0])
    new = [k for k in gate if k not in known]
    new_side = [k for k in side if k not in sideways]
    if new or new_side:
        parts = (["below the fold, not on the known-failures list: " + ", ".join(edge(k) for k in new)] if new else []) + (
            ["scrolls sideways, not on the sideways list: " + ", ".join(new_side)] if new_side else [])
        return HARD_FAIL, sev, "; ".join(parts) + canvas
    stale = sorted(known - set(gate))
    stale_side = sorted(sideways - set(side))
    if stale or stale_side:
        parts = (["on the known-failures list at %s but passes there" % ", ".join(stale)] if stale else []) + (
            ["on the sideways list at %s but does not scroll sideways there" % ", ".join(stale_side)] if stale_side else [])
        return STALE, -10 ** 3, "; ".join(parts) + ": take it off (the lists only shrink)"
    if gate or side:
        parts = (["known failure: " + ", ".join(edge(k) for k in gate)] if gate else []) + (
            ["known sideways scroll: " + ", ".join(side)] if side else [])
        return KNOWN_FAIL, sev, "; ".join(parts) + canvas

    scrolls = lambda r: aa and r["w"] == 320           # canon 7.6.1: Aa at 320 x 568 may scroll
    over_next = [r["wrong"]["bottom"] - r["wrong"]["fold"] for r in wrongs if r["wrong"]["found"] and not scrolls(r)]
    warn = [r for r in rows if scrolls(r) and ((r["ask"] and r["ask"]["bottom"] > r["ask"]["fold"]) or
            (r["wrong"] and r["wrong"]["found"] and r["wrong"]["bottom"] > r["wrong"]["fold"]))]
    worst = max(over_next + [-10 ** 6])
    if any(o > 0 for o in over_next):
        return "FAIL", max(worst, 0), "Next below fold" + canvas
    if warn:
        return WARN_AA, -10 ** 4, "Aa at 320x568 scrolls; the options start above the fold"
    if len(wrongs) < len(rows):
        return "PASS (asking only)", -10 ** 6, (next((r["note"] for r in rows if r["note"]), "") + canvas).strip()
    if not over_next:
        return "PASS (no Next)", -10 ** 5, "wrong answer shows no Next control" + canvas
    return "PASS", worst, canvas.strip()


def cell(m, key="bottom"):
    if not m:
        return "–"
    if m.get("found") is False:
        return "no Next"
    v = m[key] - m["fold"]
    return "%d / %d %s" % (m[key], m["fold"], "✗" if v > 0 else "✓")


HARD_FAIL = "HARD FAIL"
STALE = "STALE (take it off the list)"
UNMEASURABLE_NEW = "UNMEASURABLE (not listed)"
KNOWN_FAIL = "KNOWN FAIL"
UNMEASURABLE = "UNMEASURABLE"
WARN_AA = "WARN (Aa at 320)"
SCROLL_EXEMPT = "SCROLL-EXEMPT (report)"
GATE_FAILS = (HARD_FAIL, STALE, UNMEASURABLE_NEW)
ASIDE_GUARD = "answer control inside data-mfg-aside"

# The two lists that may only shrink (canon 7.6.1, Jon's ruling of 26 Oct 2026), per mode: "known-failures" maps a
# game to the sizes at which it fails the gate; "unmeasurable" lists the games the driver cannot measure.
STATE = os.path.join(HERE, "phone-fit-state.json")


def load_state(mode):
    """(known failures, unmeasurable games, sideways list, scroll-exempt games -> reason) for one mode: "normal", "aa"
    or "laptop". The scroll-exempt list holds for every mode."""
    with open(STATE, encoding="utf-8") as fh:
        st = json.load(fh)
    return (st["known-failures"][mode], set(st["unmeasurable"][mode]), st["sideways"][mode],
            st.get("scroll-exempt", {}).get("games", {}))

# --aa: the stored preference every game's Aa toggle reads on load.
AA_INIT = "try { localStorage.setItem('mfg_accessible', 'true'); } catch (e) {}"


BELOW_REPORT = "BELOW FOLD (report)"


def write_report(results, path, elapsed, mode="normal", only=None, sizes=None, report=False):
    """report=True (--sizes, not the canon sizes): nothing is judged against the lists and nothing fails the run."""
    sizes = sizes or SIZES
    aa = mode == "aa"
    known, unmeasurable, sideways, exempt = ({}, set(), {}, {}) if report else load_state(mode)
    by = {}
    for r in results:
        by.setdefault(r["slug"], []).append(r)
    games = []
    # A list entry for a game no longer on the roster is stale too (a full run only).
    for slug in sorted((set(known) | unmeasurable | set(sideways) | set(exempt)) - set(by)) if not only else []:
        games.append((STALE, -10 ** 3, slug, [], "on a phone-fit list but not measured (not on the roster): take it off"))
    for slug, rows in by.items():
        rows.sort(key=lambda r: r["w"])
        st, sev, detail = classify(rows, mode, known.get(slug, ()), slug in unmeasurable, sideways.get(slug, ()),
                                   exempt.get(slug), picture=mode == "laptop" and has_picture(slug))
        if report:
            st = {HARD_FAIL: BELOW_REPORT, UNMEASURABLE_NEW: UNMEASURABLE}.get(st, st)
        games.append((st, sev, slug, rows, detail))
    order = {HARD_FAIL: -4, BELOW_REPORT: -4, STALE: -3, UNMEASURABLE_NEW: -2, KNOWN_FAIL: -1, "FAIL": 0, WARN_AA: 1, SCROLL_EXEMPT: 1, "PASS (no Next)": 2,
             "PASS (asking only)": 3, "PASS": 4, UNMEASURABLE: 5}
    games.sort(key=lambda g: (order[g[0]], -g[1], g[2]))

    counts = {}
    for g in games:
        counts[g[0]] = counts.get(g[0], 0) + 1
    lines = [
        "# Phone fit report",
        "",
        "Generated by `scripts/measure-phone-fit.py` on %s (%d games, %.0f min). **A report, with two gates** (canon §7.6.1,"
        " Jon's rulings of 26 Oct 2026): the last answer option ends above the fold (Aa at 320: the options start above it;"
        " on a laptop, Next after a wrong answer too), and the page never scrolls sideways. A failure"
        " not on its list in `scripts/phone-fit-state.json` (HARD FAIL), a listed entry that now passes"
        " (STALE) or an unmeasurable game not on its list makes the run exit 1; KNOWN FAIL is reported, never failed."
        % (datetime.date.today().isoformat(), len(games), elapsed / 60),
        "The standard is canon §7.6.1, the phone rule. Regenerate it with the same command; do not edit it by hand.",
        "",
    ] + (["**Aa (OpenDyslexic) mode on** (`--aa`).", ""] if aa else []) + (
        ["**Laptop and projector sizes** (`--laptop`, ruling R2): the last answer option and Next both end above the fold.", ""]
        if mode == "laptop" else []) + (
        ["**Report mode** (`--sizes`): measured at %s, judged against nothing; nothing here fails the run." %
         ", ".join("%d×%d" % sz for sz in sizes), ""] if report else []) + [
        "Each cell is `bottom edge / fold` in CSS pixels from the top of the page, ✓ above the fold, ✗ below it.",
        "The fold is the viewport height minus the fixed site footer (40px; a page without one keeps the full",
        "height). **Asking**: the lowest answer control",
        "(option group, keypad, typed input and its submit) on the first question. **Wrong**: the Next control after",
        "the first wrong answer the driver could produce. `no Next` means a wrong answer was produced and no Next",
        "control appeared (the game auto-advances or waits on something else). `–` means the driver could not reach",
        "that state: **UNMEASURABLE is not a failure**, it is the edge of what a generic driver can do (tier 3's rule).",
        "",
        "Each size loads the game afresh, so a game that shuffles is measured on a different first question at each",
        "size: one sample, not every question. Not measured: the on-screen keyboard over a native text input,",
        "any level but the default, Aa mode unless `--aa` is given. Worst first: FAIL rows are ordered by how far past the fold the worst edge is;",
        "a game that only scrolls sideways comes after them.",
        "",
        "| Status | Count |", "|---|---|",
    ]
    for k in sorted(counts, key=lambda k: order[k]):
        lines.append("| %s | %d |" % (k, counts[k]))
    szs = ["%d×%d" % sz for sz in sizes]
    lines += ["", "| Game | Status | " + " | ".join("Asking " + z for z in szs) + " | " + " | ".join("Wrong " + z for z in szs)
              + " | Sideways at %d | Notes |" % sizes[0][0], "|---|---|" + "---|" * (2 * len(szs)) + "---|---|"]
    for st, sev, slug, rows, detail in games:
        side = "–"
        for r in rows:
            if r["w"] != sizes[0][0]:
                continue
            ms = [m for m in (r["ask"], r["wrong"]) if m]
            if ms:
                side = "**yes**" if any(m["sw"] > m["vw"] for m in ms) else "no"
        cells = (["`%s`" % slug, st] + ([cell(r["ask"]) for r in rows] or ["–"] * len(szs))
                 + ([cell(r["wrong"]) for r in rows] or ["–"] * len(szs)) + [side, detail.replace("|", "/")])
        lines.append("| " + " | ".join(cells) + " |")

    # The start screen, measured and reported. On phones never judged (Jon's correction to PHONE-FIT-DRIVER, 26 Oct
    # 2026); on a laptop the Start control of a game with a start picture is judged where the picture pushes it below the fold
    # (Jon, 12 Dec 2026), in the status column above as the entry "<size> start"; tall start screens are listed below. A game that opens straight on its first question has no row.
    starts = [(g[2], g[3]) for g in games if any(r.get("start") for r in g[3])]
    lines += ["", "## Start screen (phones: report only; laptop: judged only where the picture pushes Start below the fold, Jon, 12 Dec 2026)", "",
              "Where the level picker (the option group on the start screen, if any) and the Start control end, as "
              "`bottom edge / fold`, before anything is pressed. `–`: none on that screen.", "",
              "| Game | " + " | ".join("Picker " + z for z in szs) + " | " + " | ".join("Start " + z for z in szs) + " |",
              "|---|" + "---|" * (2 * len(szs))]
    for slug, rows in sorted(starts):
        lines.append("| `%s` | " % slug + " | ".join(cell((r.get("start") or {}).get("picker")) for r in rows) + " | "
                     + " | ".join(cell((r.get("start") or {}).get("start")) for r in rows) + " |")
    if mode == "laptop":
        talls = [(g[2], t) for g in games for t in tall_sizes(g[3])]
        lines += ["", "## Tall start screens on a laptop (report only; todo SLIM-START)", "",
                  "Start ends below the fold with the start picture hidden as well as with it: the picture is not the cause, so "
                  "nothing is judged. %d entries. `served` is Start's bottom edge as the page loads, `no picture` with the picture "
                  "hidden, both against the fold." % len(talls), "",
                  "| Game | Size | Served | No picture | Fold |", "|---|---|---|---|---|"]
        for slug, (size, served, nopic, fold) in sorted(talls, key=lambda x: (-x[1][2], x[0])):
            lines.append("| `%s` | %s | %d | %d | %d |" % (slug, size, served, nopic, fold))
    # Declared non-answer regions (canon 7.6.1): what each one kept out of the measurement on the asking screen.
    asides = [(g[2], g[3]) for g in games if any(r.get("asides") for r in g[3])]
    lines += ["", "## Declared non-answer regions (`data-mfg-aside`)", "",
              "Each region's value and how many controls it skipped on the asking screen, per size. `0`: nothing in it "
              "was showing.", "", "| Game | Region | " + " | ".join(szs) + " |", "|---|---|" + "---|" * len(szs)]
    for slug, rows in sorted(asides):
        for value in sorted({a["value"] for r in rows for a in r.get("asides") or ()}):
            lines.append("| `%s` | %s | " % (slug, value) + " | ".join(
                str(sum(a["skipped"] for a in r["asides"] if a["value"] == value)) if r.get("asides") else "–" for r in rows) + " |")
    with open(path, "w", encoding="utf-8", newline='') as fh:
        fh.write("\n".join(lines) + "\n")
    return games


def options_from(args):
    """measure_one()'s options from the command line, in one place."""
    return MeasureOptions(aa=args.aa, laptop=args.laptop, fonts=args.fonts, katex_dir=args.katex_dir,
                          proxy_from_env=args.proxy_from_env)


async def run(args):
    from playwright.async_api import async_playwright
    opts = options_from(args)
    slugs = roster_slugs()
    if args.only:
        # A comma-separated list (PHONE-FIT-CHANGED-GAMES, 22 Nov 2026: the workflow measures the games a change touches).
        wanted = [w.strip() for w in args.only.split(",") if w.strip()]
        missing = sorted(set(wanted) - set(slugs))
        if missing or not wanted:
            sys.exit("no roster game named %s" % ", ".join(repr(m) for m in missing or [args.only]))
        slugs = [s for s in slugs if s in wanted]
    proc, base = bc.start_stub_server()
    t0 = time.time()
    try:
        async with async_playwright() as p:
            launch = {}
            if args.proxy_from_env:
                launch["proxy"] = {"server": os.environ["HTTPS_PROXY"], "bypass": "127.0.0.1,localhost"}
            if args.chromium:
                launch["executable_path"] = args.chromium
            browser = await p.chromium.launch(**launch)
            if not args.aa and not args.laptop and args.fonts == "real":
                if not await check_footer_pages(browser, base):
                    await browser.close()
                    sys.exit(1)
            sem = asyncio.Semaphore(args.workers)
            done = [0]
            jobs = [(s, sz) for s in slugs for sz in args.sizes]

            async def job(s, sz):
                async with sem:
                    r = await measure_one(browser, base, s, sz, opts)
                    done[0] += 1
                    if done[0] % 15 == 0 or args.only:
                        print("  %d/%d measured" % (done[0], len(jobs)), flush=True)
                    return r
            results = await asyncio.gather(*(job(s, sz) for s, sz in jobs))
            await browser.close()
    finally:
        proc.terminate()

    escaped = sorted({u for r in results for u in r.get("escaped", [])})
    if escaped:
        print("NETWORK GUARD BREACHED -- a write request completed:", escaped[:5])
        sys.exit(2)
    if args.json:
        with open(args.json, "w", encoding="utf-8", newline='') as fh:
            json.dump(results, fh)
    report = args.sizes not in (SIZES, LAPTOP_SIZES)
    mode = "laptop" if args.laptop else "aa" if args.aa else "normal"
    games = write_report(results, args.out, time.time() - t0, mode, args.only, args.sizes, report)
    for st, sev, slug, rows, detail in games:
        print("  %-20s %-28s %s" % (st, slug, detail))
    print("wrote", args.out)
    if report:
        print("report mode (--sizes): nothing judged")
        return
    print("known failures (reported, never failed): %d game(s); unmeasurable and listed: %d; scroll-exempt: %d" % (
        sum(1 for g in games if g[0] == KNOWN_FAIL), sum(1 for g in games if g[0] == UNMEASURABLE),
        sum(1 for g in games if g[0] == SCROLL_EXEMPT)))
    bad = [g for g in games if g[0] in GATE_FAILS]
    if bad:
        for st, sev, slug, rows, detail in bad:
            print("GATE %s: %s: %s" % (st, slug, detail))
        sys.exit(1)


def selftest():
    """Planted rows through classify(): each must land on its status."""
    def row(w, top, bottom, nxt, sw=None):
        h = {320: 568, 375: 667, 390: 844}[w]
        fold = h - 40
        sw = w if sw is None else sw
        return {"w": w, "h": h, "note": "", "ask": {"top": top, "bottom": bottom, "fold": fold, "sw": sw, "vw": w},
                "wrong": {"found": True, "bottom": nxt, "fold": fold, "sw": sw, "vw": w}}
    none = lambda w: {"w": w, "h": {320: 568, 375: 667, 390: 844}[w], "note": "no answer controls found",
                      "ask": None, "wrong": None}
    fits = [row(320, 300, 400, 500), row(375, 300, 400, 500), row(390, 300, 400, 500)]
    gone = [none(320), none(375), none(390)]
    cases = [
        # (name, rows, mode, known entries, on the unmeasurable list, wanted status)
        ("everything above the fold", fits, "normal", (), False, "PASS"),
        ("options start below the fold at 375", [fits[0], row(375, 640, 700, 800), fits[2]], "normal", (), False, HARD_FAIL),
        ("options start below the fold in Aa at 320", [row(320, 540, 600, 700), fits[1], fits[2]], "aa", (), False, HARD_FAIL),
        ("normal 320: the last option below, the first above", [row(320, 500, 600, 400), fits[1], fits[2]], "normal", (), False, HARD_FAIL),
        ("normal 390: the last option below, the first above", [fits[0], fits[1], row(390, 700, 820, 500)], "normal", (), False, HARD_FAIL),
        ("Aa 375: the last option below, the first above", [fits[0], row(375, 600, 700, 500), fits[2]], "aa", (), False, HARD_FAIL),
        ("Aa 320: the last option below, the first above", [row(320, 500, 600, 700), fits[1], fits[2]], "aa", (), False, WARN_AA),
        ("Aa 320: Next below, options start above", [row(320, 300, 520, 700), fits[1], fits[2]], "aa", (), False, WARN_AA),
        ("normal 320: last option below, listed", [row(320, 500, 600, 400), fits[1], fits[2]], "normal", ("320x568",), False, KNOWN_FAIL),
        ("normal: listed at 320, fails at 320 and 375", [row(320, 500, 600, 400), row(375, 600, 700, 400), fits[2]], "normal",
         ("320x568",), False, HARD_FAIL),
        ("normal: listed at 320 and 375, fails at 320 only", [row(320, 500, 600, 400), fits[1], fits[2]], "normal",
         ("320x568", "375x667"), False, STALE),
        ("listed at 320 but passes", fits, "normal", ("320x568",), False, STALE),
        ("unmeasurable, listed", gone, "normal", (), True, UNMEASURABLE),
        ("unmeasurable, not listed", gone, "aa", (), False, UNMEASURABLE_NEW),
        ("on the unmeasurable list but measured", fits, "normal", (), True, STALE),
        ("normal 320: Next below the fold (reported)", [row(320, 300, 400, 700), fits[1], fits[2]], "normal", (), False, "FAIL"),
        ("Aa 375: Next below the fold, not listed", [fits[0], row(375, 300, 400, 700), fits[2]], "aa", (), False, HARD_FAIL),
        ("Aa 390: Next below the fold, not listed", [fits[0], fits[1], row(390, 300, 400, 900)], "aa", (), False, HARD_FAIL),
        ("Aa 375: Next below the fold, listed", [fits[0], row(375, 300, 400, 700), fits[2]], "aa", ("375x667 next",), False, KNOWN_FAIL),
        ("Aa 375: listed Next entry that now fits", fits, "aa", ("375x667 next",), False, STALE),
        ("Aa 375: listed Next at 375 only, 390 fails too", [fits[0], row(375, 300, 400, 700), row(390, 300, 400, 900)], "aa",
         ("375x667 next",), False, HARD_FAIL),
        ("normal 375: Next below the fold (reported, not judged)", [fits[0], row(375, 300, 400, 700), fits[2]], "normal", (), False, "FAIL"),
        ("Aa 320 scrolling sideways, not listed", [row(320, 300, 400, 500, sw=360), fits[1], fits[2]], "aa", (), False, HARD_FAIL),
    ]
    # The start screen is measured for the report, never judged (Jon's correction, 26 Oct 2026).
    def with_start(rows, picker_bottom):
        out = []
        for r in rows:
            r = dict(r); f = r["ask"]["fold"]
            r["start"] = {"picker": {"n": 3, "top": 200, "bottom": picker_bottom, "fold": f},
                          "start": {"top": picker_bottom + 10, "bottom": picker_bottom + 54, "fold": f, "label": "Start"}}
            out.append(r)
        return out
    cases += [
        ("start screen fits, question below the fold at 320", with_start([row(320, 500, 600, 400), fits[1], fits[2]], 300),
         "normal", (), False, HARD_FAIL),
        ("start screen below the fold, question fits (report only)", with_start(fits, 900), "normal", (), False, "PASS"),
    ]
    # Sideways scroll, a gate with its own list (contract FOLD-COMPONENTS, Jon 26 Oct 2026). Planted: (name, rows, mode,
    # known entries, unmeasurable listed, wanted status, sideways list).
    side = [row(320, 300, 400, 500, sw=410), fits[1], fits[2]]
    side_cases = [
        ("normal 320 scrolls sideways, not listed", side, "normal", (), False, HARD_FAIL, ()),
        ("normal 320 scrolls sideways, listed", side, "normal", (), False, KNOWN_FAIL, ("320x568",)),
        ("listed as sideways at 320 but does not scroll", fits, "normal", (), False, STALE, ("320x568",)),
        ("sideways listed, a new size scrolls too", [side[0], row(375, 300, 400, 500, sw=420), fits[2]], "normal", (), False,
         HARD_FAIL, ("320x568",)),
    ]
    # The laptop rule, R2: the last option AND Next above the fold at 1366x768 and 1280x720.
    def lap(w, bottom, nxt, found=True):
        h = {1366: 768, 1280: 720}[w]
        return {"w": w, "h": h, "note": "", "ask": {"top": 300, "bottom": bottom, "fold": h - 40, "sw": w, "vw": w},
                "wrong": {"found": found, "bottom": nxt, "fold": h - 40, "sw": w, "vw": w}}
    lfit = [lap(1366, 500, 600), lap(1280, 500, 600)]
    lap_cases = [
        ("laptop: everything above the fold", lfit, "laptop", (), False, "PASS", ()),
        ("laptop 1280: the last option below the fold", [lfit[0], lap(1280, 700, 600)], "laptop", (), False, HARD_FAIL, ()),
        ("laptop 1366: Next below the fold (the gate here)", [lap(1366, 500, 760), lfit[1]], "laptop", (), False, HARD_FAIL, ()),
        ("laptop 1366: Next below, listed", [lap(1366, 500, 760), lfit[1]], "laptop", ("1366x768 next",), False, KNOWN_FAIL, ()),
        ("laptop: Next listed at 1366 but fits", lfit, "laptop", ("1366x768 next",), False, STALE, ()),
        ("laptop: no Next control is not judged", [lap(1366, 500, 0, found=False), lap(1280, 500, 0, found=False)], "laptop", (),
         False, "PASS (no Next)", ()),
    ]
    # The laptop start rule (START-LAPTOP, Jon, 12 Dec 2026): a game with a start picture has its Start control above the
    # fold. Planted: (name, rows, known entries, has a picture, wanted status).
    def ls(rows, pairs):
        """pairs: per row (served Start bottom, Start bottom with the picture hidden); None = Start control not found."""
        out = []
        for r, pr in zip(rows, pairs):
            r = dict(r); f = r["ask"]["fold"]
            mk = lambda b: {"picker": None, "start": {"top": b - 44, "bottom": b, "fold": f, "label": "Start"}}
            r["start"], r["start_nopic"] = (None, None) if pr is None else (mk(pr[0]), mk(pr[1]))
            out.append(r)
        return out
    fine, push, tall = (500, 480), (700, 500), (900, 800)
    start_cases = [
        ("laptop start: the picture pushes Start below", ls(lfit, [fine, push]), (), True, HARD_FAIL),
        ("laptop start: the same, listed", ls(lfit, [fine, push]), ("1280x720 start",), True, KNOWN_FAIL),
        ("laptop start: listed but fits (STALE)", ls(lfit, [fine, fine]), ("1280x720 start",), True, STALE),
        ("laptop start: below with and without (tall, not judged)", ls(lfit, [tall, tall]), (), True, "PASS"),
        ("laptop start: no picture (not judged)", ls(lfit, [None, None]), (), False, "PASS"),
        ("laptop start: no Start control found (not judged)", ls(lfit, [None, None]), (), True, "PASS"),
        ("laptop start: above the fold with the picture", ls(lfit, [fine, fine]), (), True, "PASS"),
    ]
    tall_ok = tall_sizes(ls(lfit, [tall, push])) == [("1366x768", 900, 800, 728)]
    # A canvas question measured by its box (classification; the page side is planted in Chromium below).
    def cv(r):
        r = dict(r); r["ask"] = dict(r["ask"], canvas=True); return r
    canvas_cases = [
        ("canvas: its box and controls above the fold", [cv(r) for r in fits], "normal", (), False, "PASS", ()),
        ("canvas: its Fire button below the fold at 320", [cv(row(320, 200, 560, 400)), cv(fits[1]), cv(fits[2])], "normal", (),
         False, HARD_FAIL, ()),
        ("canvas: measured now, still on the unmeasurable list", [cv(r) for r in fits], "normal", (), True, STALE, ()),
    ]
    # Scroll-exempt (canon 7.6.1, Jon 20 Nov 2026, the Core Maths papers): an overflow passes as a report; sideways
    # scroll and a missing Next still fail; never STALE for the fold.
    EX = "exam-length items"
    nonext = [dict(r, wrong=dict(r["wrong"], found=False)) for r in fits]
    exempt_cases = [
        ("scroll-exempt: overflows at every size", [row(320, 600, 900, 1000), row(375, 700, 900, 1000), row(390, 850, 900, 1000)],
         "normal", (), False, SCROLL_EXEMPT, (), EX),
        ("scroll-exempt: Aa 320 options start below", [row(320, 600, 900, 1000), fits[1], fits[2]], "aa", (), False,
         SCROLL_EXEMPT, (), EX),
        ("scroll-exempt: laptop overflow and Next below", [lap(1366, 900, 1000), lap(1280, 900, 1000)], "laptop", (), False,
         SCROLL_EXEMPT, (), EX),
        ("scroll-exempt: fits (never STALE)", fits, "normal", (), False, SCROLL_EXEMPT, (), EX),
        ("scroll-exempt but scrolls sideways", [row(320, 600, 900, 1000, sw=410), fits[1], fits[2]], "normal", (), False,
         HARD_FAIL, (), EX),
        ("scroll-exempt, sideways listed", [row(320, 600, 900, 1000, sw=410), fits[1], fits[2]], "normal", (), False,
         SCROLL_EXEMPT, ("320x568",), EX),
        ("scroll-exempt but no Next after a wrong answer", nonext, "normal", (), False, HARD_FAIL, (), EX),
        ("plant: the same overflow, not exempt", [row(320, 600, 900, 1000), fits[1], fits[2]], "normal", (), False,
         HARD_FAIL, (), None),
    ]
    ok = True
    for name, rows, mode, known, unl, want, sw, ex in exempt_cases:
        got = classify(rows, mode, known, unl, sw, ex)[0]
        print("  %s  %-52s %s" % ("ok  " if got == want else "FAIL", name, got))
        ok = ok and got == want
    for name, rows, mode, known, unl, want, sw in side_cases + lap_cases + canvas_cases:
        got = classify(rows, mode, known, unl, sw)[0]
        print("  %s  %-52s %s" % ("ok  " if got == want else "FAIL", name, got))
        ok = ok and got == want
    print("  %s  %-52s" % ("ok  " if tall_ok else "FAIL", "tall start screens are listed, a pushed one is not"))
    ok = ok and tall_ok
    for name, rows, known, pic, want in start_cases:
        got = classify(rows, "laptop", known, False, (), None, picture=pic)[0]
        print("  %s  %-52s %s" % ("ok  " if got == want else "FAIL", name, got))
        ok = ok and got == want
    # A scroll-exempt game with a picture is still held to the start rule.
    got = classify(ls(lfit, [fine, push]), "laptop", (), False, (), "exam-length items", picture=True)[0]
    print("  %s  %-52s %s" % ("ok  " if got == HARD_FAIL else "FAIL", "scroll-exempt: laptop picture pushes Start", got))
    ok = ok and got == HARD_FAIL
    for name, rows, aa, known, unl, want in cases:
        got = classify(rows, aa, known, unl)[0]
        print("  %s  %-52s %s" % ("ok  " if got == want else "FAIL", name, got))
        ok = ok and got == want

    # A two-second banner (the Core Maths papers' section card): still for two seconds, with the timer that removes it
    # pending. settle() must measure the question after it, never the banner; the planted wait that watches the
    # layout alone measures the banner and is caught.
    banner = [(t, "banner" if t < 2000 else "question", 1 if t < 2000 else 0) for t in range(0, 4000, 100)]
    got = settle_point(banner)
    sig_at = next(sig for t, sig, _ in reversed(banner) if t <= got[0]) if got else None
    good = bool(got) and got[1] and got[0] >= 2500 and sig_at == "question"
    print("  %s  %-52s %s" % ("ok  " if good else "FAIL", "a 2 s banner: measured after it, on the question", got))
    planted = settle_point([(t, sig, 0) for t, sig, _ in banner])
    caught = bool(planted) and planted[0] < 2000
    print("  %s  %-52s %s" % ("ok  " if caught else "FAIL", "plant: a wait on the layout alone measures the banner",
                              "caught (it settles at %d ms, on the banner)" % planted[0] if caught else planted))
    clock = [(t, "q|%d" % (t // 1000), 0) for t in range(0, 6000, 100)]   # a ticking clock changes text, not layout
    still = settle_point([(t, "q", 0) for t, _, _ in clock])
    print("  %s  %-52s %s" % ("ok  " if still == (500, True) else "FAIL", "a still question settles after 500 ms", still))
    ceiling = settle_point([(t, "move%d" % t, 0) for t in range(0, 6000, 100)])
    print("  %s  %-52s %s" % ("ok  " if ceiling == (5000, False) else "FAIL", "a layout that never settles: the 5 s ceiling", ceiling))
    ok = ok and good and caught and still == (500, True) and ceiling == (5000, False)
    ok = next_plants(lap) and ok
    with open(STATE, encoding="utf-8") as fh:
        st = json.load(fh)
    phone = {"%dx%d" % s for s in SIZES}
    laptop = {"%dx%d" % s for s in LAPTOP_SIZES}
    aa_next = {"%dx%d next" % s for s in SIZES if s[0] in (375, 390)}   # Next after a wrong answer, judged in Aa at the two phone sizes (AA-PHONE-FOLD-ADOPT)
    allowed = {"normal": phone, "aa": phone | aa_next, "laptop": {k + " " + c for k in laptop for c in ("option", "next", "start")}}
    for mode in ("normal", "aa", "laptop"):
        for slug, sizes in st["known-failures"][mode].items():
            if not sizes or set(sizes) - allowed[mode]:
                print("  FAIL  phone-fit-state.json: known-failures %s/%s has no entries or an unknown one" % (mode, slug))
                ok = False
        for slug, sizes in st["sideways"][mode].items():
            if not sizes or set(sizes) - (laptop if mode == "laptop" else phone):
                print("  FAIL  phone-fit-state.json: sideways %s/%s has no sizes or an unknown one" % (mode, slug))
                ok = False
    ok = driver_error_plants() and ok
    ok = broad_catch_plants() and ok
    ok = canvas_plant() and ok
    ok = aside_plant() and ok
    print("selftest: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def next_plants(lap):
    """PHONE-FIT-WAIT-NEXT (21 Nov 2026). Through next_point() and classify(): a Next that appears 1.5 s after settle(),
    below the fold at 1280x720, read once as the driver used to (samples[0]) is no Next, a pass; waited for, it is
    measured where it settles and is a HARD FAIL. A game that auto-advances with no Next is still no Next, and is decided
    when the question changes, not at the timeout. Then the same two in Chromium, through wait_next() on planted pages."""
    ok = True
    keys = ["v:1", "v:2", "v:3"]
    miss = {"found": False, "bottom": None, "fold": 680, "sw": 1280, "vw": 1280}
    late_next = dict(miss, found=True, bottom=853, label="Next")
    late = [(t, {"next": late_next if t >= 1500 else miss, "n": 0, "keys": []}) for t in range(0, 7000, 100)]

    def rows(nxt):
        return [lap(1366, 500, None, found=False), {"w": 1280, "h": 720, "note": "", "ask": {"top": 300, "bottom": 500, "fold": 680,
                                                                             "sw": 1280, "vw": 1280}, "wrong": nxt}]
    old = classify(rows(late[0][1]["next"]), "laptop")[0]
    got = next_point(late, keys)
    new = classify(rows(got[1]), "laptop")[0] if got else None
    checks = [
        ("plant: a late Next, read once (the old driver)", old == "PASS (no Next)", old),
        ("a late Next, waited for: measured settled", bool(got) and got[2] == "settled" and got[1]["bottom"] == 853
         and 2000 <= got[0] < NEXT_WAIT_MS, got and got[:1] + got[2:]),
        ("a late Next below the fold at 1280x720: HARD FAIL", new == HARD_FAIL, new),
    ]
    adv = [(t, {"next": miss, "n": 3 if t >= 800 else 0, "keys": ["v:7", "v:8", "v:9"] if t >= 800 else []})
           for t in range(0, 7000, 100)]
    got = next_point(adv, keys)
    checks.append(("an auto-advance, no Next: no Next, decided early",
                   bool(got) and got[2] == "advanced" and not got[1]["found"] and got[0] < 1000, got and got[:1] + got[2:]))
    moving = [(t, {"next": dict(late_next, bottom=600 + t // 100), "n": 0, "keys": []}) for t in range(0, 7000, 100)]
    got = next_point(moving, keys)
    checks.append(("a Next that never stops moving: the timeout",
                   bool(got) and got[2] == "timeout" and got[0] == NEXT_WAIT_MS, got and got[:1] + got[2:]))
    for name, good, seen in checks:
        print("  %s  %-52s %s" % ("ok  " if good else "FAIL", name, seen))
        ok = ok and good
    return chromium_next_plants() and ok


def chromium_next_plants():
    """The page side: wait_next() on two planted pages at 1280x720, after settle() as the driver runs it. (a) a wrong
    answer whose Next is added 1.5 s later, 900 px down: one __pfNext() after settle() finds nothing, wait_next() finds
    it below the fold; (b) a wrong answer that swaps in the next question's options after 0.8 s: no Next, "advanced"."""
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("  FAIL  next plant: Playwright is not installed")
        return False
    opts = "".join("<button data-val='%d' onclick='1'>%d</button>" % (n, n) for n in (1, 2, 3))
    late = ("<div id='q'>%s</div><script>setTimeout(function () { var b = document.createElement('button');"
            " b.className = 'maffs-next'; b.textContent = 'Next'; b.style.marginTop = '900px'; b.style.display = 'block';"
            " document.body.appendChild(b); }, 1500);</script>" % opts)
    adv = ("<div id='q'>%s</div><script>setTimeout(function () { document.getElementById('q').innerHTML ="
           " [7, 8, 9].map(function (n) { return \"<button data-val='\" + n + \"' onclick='1'>\" + n + '</button>'; })"
           ".join(''); }, 800);</script>" % opts)

    async def go():
        out = {}
        async with async_playwright() as p:
            b = await p.chromium.launch()
            for key, body in (("late", late), ("adv", adv)):
                pg = await b.new_page(viewport={"width": 1280, "height": 720})
                await pg.set_content("<!doctype html><html><head><meta name='viewport' content='width=device-width'>"
                                     "</head><body style='margin:0'>" + body + "</body></html>")
                await pg.evaluate(cs.TIER3_INIT)
                await pg.evaluate(CORRECT_INIT)
                asked = (await pg.evaluate("window.__mfgProbe()"))["keys"]
                await settle(pg)
                once = await pg.evaluate("window.__pfNext()")
                out[key] = (once, await wait_next(pg, asked))
                await pg.close()
            await b.close()
        return out
    got = asyncio.run(go())
    once, waited = got["late"]
    aonce, awaited = got["adv"]
    checks = [
        ("next plant: a late Next, one look after settle()", not once["found"], "found=%s" % once["found"]),
        ("next plant: a late Next, waited for, below the fold", waited["found"] and waited["why"] == "settled"
         and waited["bottom"] > waited["fold"], "%s %s / %s after %s ms" % (waited["why"], waited["bottom"],
                                                                            waited["fold"], waited["waited"])),
        ("next plant: an auto-advance, no Next", not aonce["found"] and not awaited["found"] and awaited["why"] == "advanced",
         "%s after %s ms" % (awaited["why"], awaited["waited"])),
    ]
    ok = True
    for name, good, seen in checks:
        print("  %s  %-52s %s" % ("ok  " if good else "FAIL", name, seen))
        ok = ok and good
    return ok


class FakeRoute:
    """A route measure_one()'s handler can be called with, on a planted browser (driver_error_plants)."""
    def __init__(self, url, fault):
        self.request = type("Req", (), {"url": url})()
        self._fault = fault

    async def abort(self):
        raise self._fault

    async def fulfill(self, **kw):
        raise self._fault

    async def continue_(self):
        raise self._fault


class FakePage:
    """What measure_one() calls on a page, with no browser. `fault` is raised by the first reading it makes after the
    page has settled (window.__mfgStats()); `route_fault` by the route handler's own calls."""
    def __init__(self, fault, route_fault=None):
        self._fault, self._route_fault, self._handler = fault, route_fault, None

    def on(self, *a):
        pass

    async def route(self, pattern, handler):
        self._handler = handler

    async def goto(self, url, **kw):
        if self._route_fault:
            try:
                # Playwright does not give a handler's exception back to the code awaiting goto().
                await self._handler(FakeRoute(bc.KATEX_CDN + "katex.min.css", self._route_fault))
            except BaseException:
                pass

    async def evaluate(self, js, arg=None):
        if "__mfgStats" in js and self._fault:
            raise self._fault
        return ["", 0] if "__pfSig" in js else 1

    async def wait_for_timeout(self, ms):
        pass


class FakeBrowser:
    def __init__(self, page):
        self.page = page

    async def new_context(self, **kw):
        page = self.page

        class Ctx:
            async def add_init_script(self, js):
                pass

            async def new_page(self):
                return page

            async def close(self):
                pass
        return Ctx()


def driver_error_plants():
    """MEASURE-ERRORS (12 Dec 2026), offline: measure_one() tolerates a driver error as a note and nothing else. A fake
    page whose reading raises AttributeError (a programming error) makes it raise; one raising Playwright's Error is a
    'driver:' note, as before; a route handler's own programming error is raised after the run, its driver error is
    not. MeasureOptions refuses to be built without aa and laptop."""
    ok = True
    opts = MeasureOptions(aa=False, laptop=False)

    def run_one(page):
        try:
            return asyncio.run(measure_one(FakeBrowser(page), "http://x", "plant", (390, 844), opts)), None
        except BaseException as exc:
            return None, exc

    def check(name, good):
        nonlocal ok
        print("  %s  %s" % ("ok  " if good else "FAIL", name))
        ok = ok and good

    out, exc = run_one(FakePage(AttributeError("opts.nothing")))
    check("driver plant: a programming error (AttributeError) in the driver raises", isinstance(exc, AttributeError))
    out, exc = run_one(FakePage(KeyError("started")))
    check("driver plant: a KeyError in the driver raises", isinstance(exc, KeyError))
    out, exc = run_one(FakePage(DRIVER_ERRORS[0]("Execution context was destroyed\nat ...")))
    check("driver plant: a Playwright error is the note 'driver: ...', no raise",
          exc is None and out["note"] == "driver: Execution context was destroyed")
    out, exc = run_one(FakePage(asyncio.TimeoutError()))
    check("driver plant: a timeout is a note, no raise", exc is None and out["note"].startswith("driver:"))
    out, exc = run_one(FakePage(DRIVER_ERRORS[0]("x"), route_fault=AttributeError("route")))
    check("driver plant: a programming error in the route handler raises after the run", isinstance(exc, AttributeError))
    out, exc = run_one(FakePage(DRIVER_ERRORS[0]("x"), route_fault=DRIVER_ERRORS[0]("Target closed")))
    check("driver plant: a driver error in the route handler is tolerated", exc is None and out["note"].startswith("driver:"))
    for name, kw in (("aa", {"laptop": False}), ("laptop", {"aa": False}), ("both", {})):
        try:
            MeasureOptions(**kw)
            built = True
        except TypeError:
            built = False
        check("driver plant: MeasureOptions refuses to be built without %s" % name if name != "both" else
              "driver plant: MeasureOptions refuses to be built without aa and laptop", not built)
    try:
        MeasureOptions(aa=True, laptop=False).aa = False
        check("driver plant: MeasureOptions is frozen", False)
    except dataclasses.FrozenInstanceError:
        check("driver plant: MeasureOptions is frozen", True)
    return ok


class FooterPage:
    """A page for check_footer_pages(): goto() calls the registered route handler with `route`, as Playwright does, and
    drops what the handler raises (Playwright does not give it back to the code awaiting goto)."""
    def __init__(self, route):
        self._route, self._handler = route, None

    async def route(self, pattern, handler):
        self._handler = handler

    async def goto(self, url, **kw):
        try:
            await self._handler(self._route)
        except BaseException:
            pass

    async def evaluate(self, js, arg=None):
        return None


class FooterRoute:
    """A route whose request cannot be read (a programming error) or whose continue_() fails (a driver error)."""
    def __init__(self, request_fault=None, continue_fault=None):
        self._request_fault, self._continue_fault = request_fault, continue_fault

    @property
    def request(self):
        if self._request_fault:
            raise self._request_fault

        class Req:
            url = "http://x/index.html"
        return Req()

    async def continue_(self):
        raise self._continue_fault


def broad_catch_plants():
    """BROAD-CATCH-FIX (12 Dec 2026), offline: settle() tolerates a driver error and nothing else; the footer check's
    route handler is guarded, so a programming error in it is raised after the run, a driver error is not."""
    ok = True

    def check(name, good):
        nonlocal ok
        print("  %s  %s" % ("ok  " if good else "FAIL", name))
        ok = ok and good

    class SettlePage:
        def __init__(self, fault):
            self.fault, self.calls = fault, 0

        async def evaluate(self, js, arg=None):
            self.calls += 1
            if self.fault and self.calls <= 2:
                raise self.fault
            return ["", 0]

        async def wait_for_timeout(self, ms):
            pass

    def run(coro):
        try:
            with contextlib.redirect_stdout(io.StringIO()):   # the footer check prints its own verdict on the planted page
                return asyncio.run(coro), None
        except BaseException as exc:
            return None, exc

    _, exc = run(settle(SettlePage(AttributeError("window.nothing"))))
    check("settle plant: a programming error (AttributeError) raises", isinstance(exc, AttributeError))
    got, exc = run(settle(SettlePage(DRIVER_ERRORS[0]("Execution context was destroyed"))))
    check("settle plant: a Playwright error is tolerated, the wait carries on", exc is None and got is not None)
    got, exc = run(settle(SettlePage(asyncio.TimeoutError())))
    check("settle plant: a timeout is tolerated", exc is None and got is not None)

    class FooterBrowser:
        def __init__(self, route):
            self.route = route

        async def new_context(self, **kw):
            page = FooterPage(self.route)

            class Ctx:
                async def new_page(self):
                    return page

                async def close(self):
                    pass
            return Ctx()

    _, exc = run(check_footer_pages(FooterBrowser(FooterRoute(request_fault=AttributeError("route"))), "http://x"))
    check("footer plant: a programming error in the route handler raises after the run", isinstance(exc, AttributeError))
    _, exc = run(check_footer_pages(FooterBrowser(FooterRoute(continue_fault=DRIVER_ERRORS[0]("Target closed"))), "http://x"))
    check("footer plant: a driver error in the route handler is tolerated", exc is None)
    return ok


def canvas_plant():
    """The page side of the canvas measurement, in Chromium on planted pages: a canvas question whose Fire button ends
    below the fold is measured by the canvas and the button and fails; one that fits passes; a page with an option
    group never falls back to the canvas. No per-game code: the same __pfAsking every game runs."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("  FAIL  canvas plant: Playwright is not installed")
        return False
    page_html = ("<!doctype html><html><head><meta name='viewport' content='width=device-width'></head>"
                 "<body style='margin:0'><header style='height:60px'><a href='#'>Back</a></header>"
                 "<canvas width='300' height='%d' style='display:block;width:300px;height:%dpx'></canvas>"
                 "<button onclick='1'>Fire</button>%s</body></html>")
    plants = [
        ("canvas plant: Fire below the fold, measured and over", page_html % (520, 520, ""), lambda a: a["canvas"] and a["bottom"] > a["fold"]),
        ("canvas plant: canvas and Fire fit", page_html % (300, 300, ""), lambda a: a["canvas"] and a["bottom"] <= a["fold"]),
        ("canvas plant: an option group wins over the canvas", page_html % (300, 300,
         "<div><button onclick='1'>12</button><button onclick='1'>15</button><button onclick='1'>18</button></div>"),
         lambda a: not a["canvas"]),
        ("canvas plant: the shared plotter's drawing counts as a canvas", (page_html % (300, 300, "")).replace(
            "<canvas width='300' height='300' style='display:block;width:300px;height:300px'></canvas>",
            "<div class='maffs-plot' style='display:block;width:300px;height:300px'></div>"),
         lambda a: a["canvas"] and a["bottom"] <= a["fold"]),
    ]
    ok = True
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, html, want in plants:
            pg = b.new_page(viewport={"width": 320, "height": 568})
            pg.set_content(html)
            pg.evaluate(cs.TIER3_INIT)
            pg.evaluate(CORRECT_INIT)
            a = pg.evaluate("window.__pfAsking()")
            good = bool(a["n"]) and want(a)
            print("  %s  %-52s %s" % ("ok  " if good else "FAIL", name, "canvas=%s bottom %s / %s" % (a["canvas"], a["bottom"], a["fold"])))
            ok = ok and good
            pg.close()
        b.close()
    return ok


def aside_plant():
    """The page side of data-mfg-aside, in Chromium on planted pages, then through classify() at the three phone sizes:
    (a) a leaderboard's name box and "Submit Score" below the fold in a marked region, the answer controls above it:
    passes, measured by the answer controls, and __pfSubmit never presses its button; (b) the same without the marker:
    fails as today; (c) the option group inside a marked region: fails with the guard's message, even when listed."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("  FAIL  aside plant: Playwright is not installed")
        return False
    board = ("<div %s style='margin-top:1200px'><input type='text' value=''>"
             "<button id='lb' onclick='window.__lbPressed=1'>Submit Score</button></div>")
    options = "<div %s>" + "".join("<button onclick='1'>%d</button>" % n for n in (12, 15, 18)) + "</div>"
    pages = {
        "a": options % "" + board % "data-mfg-aside='leaderboard'",
        "b": options % "" + board % "",
        "c": options % "data-mfg-aside='leaderboard'",
    }
    rows = {}
    pressed = None
    with sync_playwright() as p:
        b = p.chromium.launch()
        for key, body in pages.items():
            rows[key] = []
            for w, h in SIZES:
                pg = b.new_page(viewport={"width": w, "height": h})
                pg.set_content("<!doctype html><html><head><meta name='viewport' content='width=device-width'></head>"
                               "<body style='margin:0'>%s</body></html>" % body)
                pg.evaluate(cs.TIER3_INIT)
                pg.evaluate(CORRECT_INIT)
                a = pg.evaluate("window.__pfAsking()")
                rows[key].append({"w": w, "h": h, "note": "", "ask": a if a["n"] else None, "wrong": None,
                                  "inAside": a["inAside"], "asides": a["asides"]})
                if key == "a":
                    label = pg.evaluate("window.__pfSubmit()")
                    pressed = pressed or label or pg.evaluate("window.__lbPressed || ''")
                pg.close()
        b.close()
    results = {k: classify(r, "normal") for k, r in rows.items()}
    a_ask = rows["a"][0]["ask"]
    checks = [
        ("aside plant: a marked leaderboard below the fold passes",
         results["a"][0] == "PASS (asking only)" and a_ask["n"] == 3 and a_ask["bottom"] <= a_ask["fold"], results["a"][0]),
        ("aside plant: its two controls counted as skipped",
         rows["a"][0]["asides"] == [{"value": "leaderboard", "skipped": 2}], rows["a"][0]["asides"]),
        ("aside plant: __pfSubmit never presses its Submit Score", not pressed, repr(pressed)),
        ("aside plant: the same page unmarked fails as today", results["b"][0] == HARD_FAIL, results["b"][0]),
        ("aside plant: the option group inside an aside fails",
         results["c"][0] == HARD_FAIL and ASIDE_GUARD in results["c"][2], results["c"][2]),
        ("aside plant: the guard outranks a known-failures entry",
         classify(rows["c"], "normal", ("320x568", "375x667", "390x844"))[0] == HARD_FAIL, "listed"),
    ]
    ok = True
    for name, good, seen in checks:
        print("  %s  %-52s %s" % ("ok  " if good else "FAIL", name, seen))
        ok = ok and good
    return ok


def parse_sizes(text):
    sizes = []
    for part in text.split(","):
        w, h = part.lower().strip().split("x")
        sizes.append((int(w), int(h)))
    return sizes


def main():
    if "--selftest" in sys.argv[1:]:
        sys.exit(selftest())
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--only", help="one game slug, or several separated by commas")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--katex-dir", help="serve KaTeX 0.16.9 from this local dist/ (sandbox only)")
    ap.add_argument("--fonts", choices=("real", "fallback"), default="real",
                    help="real (default): KaTeX and Google Fonts served from scripts/fonts/, the faces students see; "
                         "fallback: Google Fonts blocked, the old measure in the runner's fallback font")
    ap.add_argument("--proxy-from-env", action="store_true",
                    help="route Chromium through $HTTPS_PROXY (sandbox only)")
    ap.add_argument("--aa", action="store_true",
                    help="measure with Aa (OpenDyslexic) mode on; use with --out, the default report is normal mode")
    ap.add_argument("--chromium", help="launch this Chromium binary instead of Playwright's own")
    ap.add_argument("--laptop", action="store_true",
                    help="judge the laptop and projector sizes, 1366x768 and 1280x720, normal mode (ruling R2)")
    ap.add_argument("--sizes", type=parse_sizes, default=SIZES,
                    help="WxH,WxH,... (report mode: measured, judged against nothing, never exits 1), e.g. 1366x768,1280x720")
    ap.add_argument("--json", help="also write every raw measurement to this file")
    args = ap.parse_args()
    print(local_browser.line(), flush=True)
    if args.laptop:
        if args.aa:
            sys.exit("--laptop judges normal mode only (ruling R2); drop --aa")
        args.sizes = LAPTOP_SIZES
    asyncio.run(run(args))


if __name__ == "__main__":
    main()
