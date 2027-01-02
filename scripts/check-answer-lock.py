#!/usr/bin/env python3
# ci-line: lock | Answer lock, static rules and self-test checks (canon 7.6.0: the static rules, NOT_YET and the cloud list once; nothing played) | --selftest --static && --static
# ci-shards: lock | Answer lock in play (canon 7.6.0: migrated games and the self-test's plants played in Chromium) | | 11
# ci-deps: schools/assets/answer-lock.js schools/assets/next-control.js scripts/check-site.py
"""Does every game mark through MaffsLock (canon §7.6.0), so that no repeat marks twice or finishes twice?

Every roster game that records question_answered is either MIGRATED (its own guards replaced by
schools/assets/answer-lock.js) or on NOT_YET. NOT_YET is reported, never failed, and may only shrink:
it must be a subset of NOT_YET_AT_START (the games when contract F1 began), so a new game cannot be put on
it. A game on NOT_YET that already loads answer-lock.js (the cloud lane adopts the lock in its own PRs) is
played and judged like a migrated one: its failures fail, and when it passes the home lane moves it to
MIGRATED. The one exception: while the game is on the cloud lane's remaining list (the "cloud-remaining"
value in scripts/answer-lock-state.json), its failures are reported, not failed. That state ends when the cloud lane
takes the game off its list (contract LH, 7 Oct 2026). A missing list fails the check. The exemption holds only
for a game in the roster's Unlisted section: a listed game on the list is claimed for the cloud lane's work
(the home lane's batches skip it), but this check judges it exactly as if unclaimed (contract CLAIM, Jon, 8 Oct
2026; canon 7.8.2).

How the check produces a wrong answer is the game's own declaration, never this script's (contract LH): a
`<!-- maffs-lock-hint ... -->` comment in the game's page, holding JSON (canon §7.6.0; answer-lock.js's
header). Every migrated game has one; `{}` when the generic driver plays it unaided. Its keys are HINT_KEYS
below; a JS value may be a list of strings, joined with nothing between them.

A migrated game must, statically:
  - load answer-lock.js once (in either order with next-control.js: neither reads the other at load) and
    call MaffsLock.lock(, MaffsLock.fresh( or MaffsLock.screen(, and MaffsLock.finishOnce(;
  - declare a maffs-lock-hint that parses, with known keys only;
  - keep no local answered flag: no `answered = true` (or locked, answerLocked, choiceLocked, busy,
    canAnswer, isAnswering, acceptingInput ...) assignment of a boolean;
  - make no raw setTimeout: every timer goes through MaffsLock.timer. A line that must keep one (focus,
    an animation frame that marks nothing) says why in a `// lock-ok: <reason>` comment on that line.
and, in Chromium (game timers run at TIME_SCALE so a run takes seconds; MaffsLock's 300 ms window runs on
the real clock), at its first roster level:
  1. answer wrong (up to 8 questions to find one), then click every option of that question and press
     Enter and Space on each, all inside MaffsNext's floor: the score,
     the question_answered count and its correct count, game_completed and submitScore are unchanged;
  2. double-click Next (MaffsNext, or the game's own continue control): one advance, and its second click
     marks nothing on the next question;
  3. at 390px on a touch screen, answer wrong and double-tap Next: nothing marked by the second tap. First, the
     pause (contract WRONG-PAUSE-NEXT, 19 Nov 2026, and Jon's ruling on its stop; canon 7.6): within PAUSE_S (3 s,
     real clock) of the wrong mark a control the student presses to go on is on screen, and the question does not
     change by itself in that time (the auto-advance timers #838 found were 800-1000 ms; MaffsNext has not advanced by
     itself since NEXT-NO-FALLBACK, 27 Nov 2026). The control: MaffsNext's; the shared retry pattern's .dismiss-btn (_addDismiss: "Try Again",
     added after 2000 ms; the question stays until it is pressed); or the game's own, where OWN_NEXT names it;

The pause check's four lists (WRONG-PAUSE-NEXT; each entry carries its reason):
  OWN_NEXT                 the game waits on a continue control of its own, not MaffsNext's: judged as passing when
                           that control is on screen and the question holds.
  WRONG_PAUSE_UNCHECKED    the run cannot drive the game to a wrong answer it can judge (a staged flow, or a game
                           that logs right answers only): played, reported, never failed. Only shrinks
                           (WRONG_PAUSE_UNCHECKED_AT_START).
  WRONG_PAUSE_EXEMPT       a wrong answer rightly does not wait on Next (the run ends; the turn passes): reported,
                           never failed. Changes need Jon.
  WRONG_PAUSE_KNOWN_FAIL   the game fails the pause and is waiting for its own fix: reported, never failed. Only
                           shrinks (WRONG_PAUSE_KNOWN_FAIL_AT_START); a listed game that passes is noted for taking off.
  4. tap through to the end quickly (each answer followed at once by its continue control, then the end
     screen tapped for a while, the way formula-plug-in's reveal screen ran showResults twice): exactly one
     game_completed and at most one submitScore.
A game the driver cannot play (no option group, no input) is reported UNPLAYABLE and fails: its declaration
needs an "answer" (and whatever else it takes to reach a question).

Deterministic (contract DET, 8 Oct 2026): every page's Math.random is seeded (--seed, printed), and the driver
never waits a fixed time on the path to a wrong answer. It waits on the game's state: no fresh window open
(MaffsLock.isFresh), the next question rendered. A tap the page sees land in a fresh window is made again once
the window closes. A two-option game declares the answer that differs from its key (canon 7.6.0).

    python scripts/check-answer-lock.py                    # every migrated game
    python scripts/check-answer-lock.py --game formula-plug-in [--against FILE]
    python scripts/check-answer-lock.py --not-yet          # play the NOT_YET games too (a report, never fails)
    python scripts/check-answer-lock.py --selftest         # a planted failing game off the cloud list is caught (every play)
    python scripts/check-answer-lock.py --selftest --static  # CI's static line: the self-test without its plays
    python scripts/check-answer-lock.py --seed 7           # another draw (default 1)
    python scripts/check-answer-lock.py --shard 2/7        # CI: part 2 of 7 of the games and self-test plays: the static
                                                           # rules, NOT_YET and the cloud list are the static line's
    python scripts/check-answer-lock.py --list-units       # the work units: one per judged game ("game: <slug>"), then
                                                           # one per self-test play ("selftest: <plant>")

Work units (contract SHARD, 27 Oct 2026; scripts/ci_shards.py): each judged game is one unit, "game: <slug>", in roster
order, then one per self-test play, "selftest: <plant>" (SELFTEST_PLAYS; contract ANSWER-LOCK-SELFTEST-SPLIT, 21 Nov
2026: the plays had been one 296 s line), and CI runs the slice --shard i/k (scripts/ci-groups.py chooses k from the units' times; the "# ci-shards" header
holds k until a main run has timed them). Games play WORKERS at once, so each unit is timed around its own play and
recorded at its wall time / WORKERS; a part's self-test plays run after its games, one at a time, each recorded at its
wall time.
"""
import argparse
import asyncio
import contextlib
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import ci_shards  # noqa: E402  (the work-unit ids' rules, for layout_errors)

TIME_SCALE = 0.25
WORKERS = 4
SEED = 1           # the run's seed (--seed): every page's Math.random is seeded with it, and it is printed
WAIT_MS = 15000    # the longest any wait on the game's state runs (real clock) before the driver gives up on it
LOAD_MS = 20000    # the longest a page may take to reach 'load'
# How a page's requests off the stub server are answered: aborted, except KaTeX, which comes from the pinned copy in
# scripts/fonts/ (bank_common.offline_async), so no page load waits on a third party (contract ANSWER-LOCK-FLAKE, 15 Nov
# 2026; main run 43590939932 failed here on a KaTeX response that never came). The self-test replaces it: a dead
# network under it, and the old route planted.
NETWORK = bc.offline_async

# The cloud lane's remaining list: the one "cloud-remaining" value, a list of slugs, in scripts/answer-lock-state.json
# (contract ANSWER-LOCK-STATE, 19 Oct 2026: state, not prose, so a handover edit no longer selects this check). While a
# game is on it, a failure here is reported, not failed; the cloud lane takes a game off in the PR that finishes it.
CLOUD_STATE = os.path.join(ROOT, 'scripts', 'answer-lock-state.json')
CLOUD_KEY = 'cloud-remaining'


def cloud_remaining(text=None):
    """The slugs on the cloud lane's remaining list; ValueError unless the state file holds exactly one
    "cloud-remaining" value, and nothing else, and that value is a list of slugs."""
    import json
    if text is None:
        text = open(CLOUD_STATE, encoding='utf-8').read()
    where = 'scripts/answer-lock-state.json'

    def pairs(items):
        keys = [k for k, _ in items]
        if len(keys) != len(set(keys)):
            raise ValueError('%s repeats a key (exactly one "%s" value)' % (where, CLOUD_KEY))
        return dict(items)
    try:
        state = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        raise ValueError('%s is not JSON: %s' % (where, e))
    if not isinstance(state, dict) or list(state) != [CLOUD_KEY]:
        raise ValueError('%s must hold exactly one key, "%s"' % (where, CLOUD_KEY))
    slugs = state[CLOUD_KEY]
    if not isinstance(slugs, list) or not all(isinstance(s, str) and re.fullmatch(r'[a-z0-9-]+', s) for s in slugs):
        raise ValueError('%s: "%s" must be a list of game slugs' % (where, CLOUD_KEY))
    return set(slugs)

def unlisted_games(text=None):
    """The slugs in the roster's Unlisted section (docs/rules/game-roster.md; audit-register.py reads it the
    same way). Only these may be exempted by the cloud lane's list (contract CLAIM)."""
    if text is None:
        text = open(bc.ROSTER_PATH, encoding='utf-8').read()
    out, section = set(), None
    for ln in text.split('\n'):
        if ln.startswith('## '):
            section = ln[3:].split(' (')[0]
        m = re.match(r'^\| (\d+) \| [^|]+ \| `([a-z0-9-]+)` \|', ln)
        if m and section == 'Unlisted':
            out.add(m.group(2))
    return out


def exempt(claimed, unlisted):
    """The games whose failures are reported, not failed: on the cloud lane's list AND unlisted. A listed game on
    the list is a process lock only (Jon, 8 Oct 2026): judged as if it were not there."""
    return set(claimed) & set(unlisted)

# Every roster game that recorded question_answered when contract F1 began (7 Oct 2026). Frozen: never add
# to it. NOT_YET must stay a subset, so a new game is migrated from the start.
NOT_YET_AT_START = frozenset('''
52dle angle-ace bearing-blitz better-value binomial-blaster boolean-blitz chart-interrogator
characteristic-quest circle-theorem-spotter complex-converter component-crusher coordinate-geometry-dash
core-maths-paper1 core-maths-paper2a core-maths-paper2b core-maths-paper2c correlation-or-coincidence
curling-friction decimal-detective differentiation-duel dimension-checker distinctly-average
eigenvalue-extractor eigenvector-engine equatle equation-builder estimation-engine estimation-golf
expectation-station expected-damage factor-race factor-theorem fermi-lab force-resolver formula-forge
formula-plug-in formula-unlocked four-quadrant-explorer fraction-equivalence free-daily-pizza given-that
glorious-gantt gradient-hunter graph-sketcher graph-transformer growth-and-decay higher-power index-laws
integration-duel just-pythag-it-bruv like-terms-collector linear-equation-solver log-laws maths-court
matrix-crunch modular-battle moments-master negative-number-line new-shapes normal-navigator
partial-fractions-duel percentage-flip prime-factorisation prime-or-composite prisoners-dilemma
probability-paradox probability-pioneer proof-builder proportion-blaster quadratic-factoriser
scale-factor-scaling screening-room sequence-solver seven-bridges shape-shifter simultaneous-solver six-sevens-bruv
split-it spot-the-error spot-the-muppet standard-form-blitz stat-attack surd-simplifier suvat tax-theft
terrible-advice test-the-claim think-of-a-number trig-identity-duel trig-wars trig-worms truth-buster
truth-will-set-you-free unit-converter word-problem-decoder wrong-on-the-internet
'''.split())

# Migrated games. The home lane adds each: in the PR that migrates it, or, for a game the cloud lane migrated,
# once it passes here. NOT_YET is the rest: reported, never failed, and it may only shrink.
MIGRATED = set('''
formula-plug-in new-shapes four-quadrant-explorer like-terms-collector shape-shifter negative-number-line
think-of-a-number decimal-detective
prime-or-composite probability-pioneer factor-race prime-factorisation
percentage-flip fraction-equivalence equatle estimation-golf
suvat factor-theorem
dimension-checker curling-friction trig-worms component-crusher
differentiation-duel integration-duel spot-the-error expectation-station
eigenvector-engine proof-builder linear-equation-solver moments-master force-resolver
truth-will-set-you-free trig-identity-duel binomial-blaster partial-fractions-duel
trig-wars truth-buster
angle-ace free-daily-pizza split-it six-sevens-bruv 52dle distinctly-average seven-bridges word-problem-decoder
gradient-hunter spot-the-muppet terrible-advice
sequence-solver bearing-blitz expected-damage maths-court equation-builder fermi-lab better-value chart-interrogator
probability-paradox circle-theorem-spotter core-maths-paper1 core-maths-paper2a correlation-or-coincidence
estimation-engine given-that index-laws modular-battle
standard-form-blitz proportion-blaster formula-unlocked graph-transformer
simultaneous-solver tax-theft stat-attack quadratic-factoriser screening-room
just-pythag-it-bruv wrong-on-the-internet higher-power prisoners-dilemma surd-simplifier coordinate-geometry-dash
formula-forge scale-factor-scaling
core-maths-paper2b core-maths-paper2c growth-and-decay normal-navigator log-laws test-the-claim
characteristic-quest complex-converter
eigenvalue-extractor matrix-crunch boolean-blitz
eigenvalue-extractor matrix-crunch boolean-blitz
walked-on-the-bus its-all-greek-to-me rtfq bigger-bit unit-converter graph-sketcher how-many-parts take-a-walk squared-squirrel i-found-a-mark bracket-factor y-so-steep maffs-it-then-plot-it-bruv whose-side-are-you-on who-ate-all-the-pies its-on-sale as-you-can-see possibly-maybe cast-away its-a-sine i-dropped-my-ice-cream lend-me-a-fiver sums-in-disguise maffscards some-thingies its-just-base-60-bruv d-by-dx-why 3-gon-line-up venn-diagrams-again
'''.split())
NOT_YET = set(NOT_YET_AT_START) - MIGRATED

# A game's declaration (its maffs-lock-hint), keys: 'level' (the level key to load), 'start' (JS that reaches the
# first question), 'ready' (JS: true when a question is on screen), 'answer' (JS that submits an answer; gets `i`,
# the attempt; it may return a promise), 'surface' (a selector for an answer surface that is not an option group,
# such as a canvas: the repeat phase really clicks its centre and corners too), 'start_sel' (the control that
# starts a run, when it is not a Start button: double-clicked for real), 'keys' (the game's own answer keys:
# pressed on the page in the repeat phase, inside MaffsNext's floor), 'each' (JS run before each step of the
# tap-through: a wait the game measures on the real clock, which TIME_SCALE cannot shorten), 'mark_any' (the game
# logs only right answers, as a built answer does: the repeat phase follows any mark), 'repeat' (JS that presses
# every answer control of the marked question, where they are not an option group).
HINT_KEYS = {'level': str, 'start': str, 'ready': str, 'answer': str, 'surface': str, 'start_sel': str,
             'keys': list, 'each': str, 'mark_any': bool, 'repeat': str}
HINT_RE = re.compile(r'<!--\s*maffs-lock-hint\b[^\n]*\n(.*?)-->', re.S)


def read_hint(html):
    """(the game's declaration as a dict, [fault]). A JS value given as a list of strings is joined."""
    import json
    found = HINT_RE.findall(html)
    if len(found) != 1:
        return {}, ['declares maffs-lock-hint %d times (once; {} when the generic driver plays it)' % len(found)]
    try:
        raw = json.loads(found[0])
    except ValueError as e:
        return {}, ['its maffs-lock-hint is not JSON: %s' % e]
    if not isinstance(raw, dict):
        return {}, ['its maffs-lock-hint is not a JSON object']
    hint, faults = {}, []
    for k, v in raw.items():
        want = HINT_KEYS.get(k)
        if want is str and isinstance(v, list) and all(isinstance(x, str) for x in v):
            v = ''.join(v)
        if want is None:
            faults.append('its maffs-lock-hint has an unknown key %r (known: %s)' % (k, ', '.join(sorted(HINT_KEYS))))
        elif not isinstance(v, want):
            faults.append('its maffs-lock-hint %r is not a %s' % (k, want.__name__))
        else:
            hint[k] = v
    return hint, faults

INCLUDE = re.compile(r'<script\b[^>]*\bsrc="[^"]*schools/assets/answer-lock\.js"', re.I)
FLAG = re.compile(r'\b(answered|isAnswered|hasAnswered|answerLocked|choiceLocked|inputLocked|optionsLocked|'
                  r'locked|isLocked|busy|isBusy|canAnswer|canClick|acceptingInput|accepting|isAnswering|'
                  r'answering|processing|waitingForNext|awaitingNext)\s*=\s*(true|false)\b')
RAW_TIMER = re.compile(r'(?<![\w.])(?:window\.)?setTimeout\s*\(')


def load_check_site():
    spec = importlib.util.spec_from_file_location('check_site', os.path.join(HERE, 'check-site.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def roster_games():
    """[(slug, first level key)] for every roster game that records question_answered."""
    levels, order = bc.roster_levels()
    out = []
    for slug in order:
        p = os.path.join(ROOT, 'games', slug, 'index.html')
        if os.path.exists(p) and 'question_answered' in open(p, encoding='utf-8').read():
            out.append((slug, (levels.get(slug) or [None])[0]))
    return out


def scripts_of(html):
    """The page's inline game script text, with line numbers of the page."""
    out = []
    for m in re.finditer(r'<script\b(?![^>]*\bsrc=)[^>]*>(.*?)</script>', html, re.S | re.I):
        start = html.count('\n', 0, m.start(1)) + 1
        out.append((start, m.group(1)))
    return out


def static_faults(slug, html):
    faults = []
    inc = INCLUDE.findall(html)
    if len(inc) != 1:
        faults.append('loads answer-lock.js %d times (once)' % len(inc))
    faults += read_hint(html)[1]
    for call in ('MaffsLock.lock(', 'MaffsLock.finishOnce('):
        if call not in html:
            faults.append('never calls %s' % call[:-1])
    if 'MaffsLock.fresh(' not in html and 'MaffsLock.screen(' not in html:
        faults.append('never calls MaffsLock.fresh or MaffsLock.screen')
    for start, text in scripts_of(html):
        for k, line in enumerate(text.split('\n')):
            code = line.split('//')[0] if 'lock-ok:' not in line else ''
            m = FLAG.search(code)
            if m:
                faults.append(':%d keeps a local flag (%s = %s): ask MaffsLock.isLocked'
                              % (start + k, m.group(1), m.group(2)))
            if RAW_TIMER.search(code):
                faults.append(':%d raw setTimeout: use MaffsLock.timer, or say why on the line (// lock-ok: ...)'
                              % (start + k))
    return faults


INIT = r"""
(() => {
  // Game timers at TIME_SCALE; Date.now (and so MaffsLock's 300 ms window) on the real clock.
  const S = %(scale)s, st = window.setTimeout, si = window.setInterval;
  window.setTimeout = function (fn, ms, ...a) { return st.call(window, fn, (Number(ms) || 0) * S, ...a); };
  window.setInterval = function (fn, ms, ...a) { return si.call(window, fn, Math.max(1, (Number(ms) || 0) * S), ...a); };

  // A seeded Math.random (contract DET): one seed draws the same questions in the same order every run, so the
  // wrong answer the driver finds, and the whole event log, repeat exactly. check-site.py's PHONE_SEED
  // (mulberry32 on the FNV-1a hash of the page's path), with the run's seed mixed in.
  (function () {
    let h = (0x811c9dc5 ^ %(seed)d) >>> 0;
    const p = location.pathname;
    for (let i = 0; i < p.length; i++) { h ^= p.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
    let s = h;
    Math.random = function () {
      s = (s + 0x6D2B79F5) >>> 0;
      let t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  })();

  // Every fresh() and screen() the game makes, counted (they call through unchanged): a new count after a mark is
  // the next question (or screen) rendered. And whether a tap landed in a fresh window: this listener is added
  // before answer-lock.js's guard, so it sees each event first, and it only reads (MaffsLock.isFresh).
  window.__lockFreshCalls = 0;
  let ml;
  Object.defineProperty(window, 'MaffsLock', { configurable: true,
    get() { return ml; },
    set(v) {
      if (v && typeof v === 'object') ['fresh', 'screen'].forEach(function (k) {
        const f = v[k];
        if (typeof f === 'function') v[k] = function () { window.__lockFreshCalls++; return f.apply(this, arguments); };
      });
      ml = v;
    } });
  window.__lockSettled = function () {
    return !(ml && typeof ml.isFresh === 'function' && ml.isFresh());
  };
  window.__lockTap = { fresh: false };
  ['pointerdown', 'mousedown', 'touchstart', 'click', 'keydown', 'input'].forEach(function (type) {
    window.addEventListener(type, function (e) {
      if (!ml || typeof ml.isFresh !== 'function') return;
      let t = e.target;
      if (!t || t.nodeType !== 1) t = document.body;
      const bare = type === 'keydown' && (t === document.body || t === document.documentElement);
      if (bare ? ml.isFresh() : ml.isFresh(t)) window.__lockTap.fresh = true;
    }, true);
  });

  // Every analytics event, in full (f: the fresh() count when it was sent).
  window.__lockEvents = [];
  let real = null;
  Object.defineProperty(window, 'mfg', { configurable: true,
    get() { return function (e, p) {
      try { window.__lockEvents.push({ e: e, correct: p && p.correct, i: p && p.question_index, f: window.__lockFreshCalls }); } catch (x) {}
      if (typeof real === 'function') { try { return real.apply(this, arguments); } catch (x) {} }
    }; },
    set(v) { real = v; } });

  // submitScore is counted and never sent (and never opens the initials overlay).
  window.__lockSubmits = 0;
  let lb;
  Object.defineProperty(window, 'MaffsLeaderboard', { configurable: true,
    get() { return lb; },
    set(v) {
      if (v && typeof v === 'object' && typeof v.submitScore === 'function') {
        v.submitScore = function () { window.__lockSubmits++; return Promise.resolve(null); };
      }
      lb = v;
    } });

  window.__lockSnap = function () {
    const ev = window.__lockEvents;
    const scores = [...document.querySelectorAll('[id*="score" i], [class*="score" i]')]
      .filter(e => e.offsetParent !== null && e.children.length === 0)
      // A countdown in the score bar (modular-battle's #timer is a .score-val) ticks on its own: not a score.
      .filter(e => !/time|clock/i.test(e.id + ' ' + (typeof e.className === 'string' ? e.className : '')))
      .map(e => e.textContent.trim()).join('|');
    return {
      answered: ev.filter(r => r.e === 'question_answered').length,
      correct: ev.filter(r => r.e === 'question_answered' && r.correct === true).length,
      lastCorrect: (ev.filter(r => r.e === 'question_answered').slice(-1)[0] || {}).correct,
      lastFresh: (ev.filter(r => r.e === 'question_answered').slice(-1)[0] || { f: -1 }).f,
      completed: ev.filter(r => r.e === 'game_completed').length,
      submits: window.__lockSubmits,
      scores: scores
    };
  };

  function visible(el) {
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return false;
    const cs = getComputedStyle(el);
    return cs.display !== 'none' && cs.visibility !== 'hidden';
  }
  window.__lockRect = function (el) {
    if (!el) return null;
    el.scrollIntoView({ block: 'center', inline: 'center' });
    const r = el.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  };
  // The option group the probe found, as rectangles (for real clicks).
  window.__lockGroupRects = function () {
    return (window.__mfgGroup || []).map(e => window.__lockRect(e));
  };
  const CONTINUE_RE = /^(got it|next|continue|carry on|onward|ok|okay|keep going|see (your )?(results|scorecard)|show results|finish)\b/;
  // The continue control on screen, found without moving the page: { el, ready, kind }, or null.
  window.__lockFindContinue = function () {
    const mn = document.querySelector('.maffs-next');
    if (mn && visible(mn)) return { el: mn, ready: !mn.disabled, kind: 'maffs-next' };
    const grp = window.__mfgGroup || [];
    const els = [...document.querySelectorAll('button, [role="button"], a')].filter(e =>
      // A group of interstitial controls ("Keep going" / "Finish here") is not an answer group.
      visible(e) && !e.disabled && (grp.indexOf(e) === -1 ||
        /^(continue|keep going)\b/.test((e.textContent || '').trim().toLowerCase())));
    const hit = els.find(e => { const t = (e.textContent || '').trim().toLowerCase();
      return CONTINUE_RE.test(t) || t.indexOf('next question') !== -1; });
    return hit ? { el: hit, ready: true, kind: (hit.textContent || '').trim().slice(0, 30) } : null;
  };
  // WRONG-PAUSE-NEXT: the control a wrong answer waits on, found without moving the page: MaffsNext's, the shared
  // retry pattern's .dismiss-btn (_addDismiss), or another continue control (the game's own). Its kind, or null.
  window.__lockPauseControl = function () {
    const mn = document.querySelector('.maffs-next');
    if (mn && visible(mn)) return 'maffs-next';
    if ([...document.querySelectorAll('.dismiss-btn')].some(visible)) return 'dismiss-btn';
    const c = window.__lockFindContinue();
    return c ? c.kind : null;
  };
  window.__lockContinue = function () {
    const c = window.__lockFindContinue();
    window.__lockContEl = c ? c.el : null;
    return c ? { rect: window.__lockRect(c.el), ready: c.ready, kind: c.kind } : null;
  };
  // A keypad: its submit key is one of the group (formula-plug-in's numpad Enter). Its index, or -1.
  const SUBMIT_RE = /^(check|submit|answer|enter|go|calculate|confirm|done|finish)\b/;
  window.__lockGroupSubmit = function () {
    return (window.__mfgGroup || []).findIndex(e => SUBMIT_RE.test((e.textContent || '').trim().toLowerCase()));
  };
  // A point on the page that is not a control: where a student taps to get past a reveal or end screen
  // without pressing Play again.
  const CONTROL = 'button, a, input, select, textarea, [role="button"], footer, header';
  window.__lockBlankPoint = function () {
    // A "tap anywhere" screen first: the largest visible element with a pointer cursor that is not a control
    // (formula-plug-in's reveal screen); a point inside it that is not a control.
    let best = null, area = 0;
    document.querySelectorAll('body *').forEach(function (el) {
      if (el.closest(CONTROL) || !visible(el) || getComputedStyle(el).cursor !== 'pointer') return;
      const r = el.getBoundingClientRect(), a = r.width * r.height;
      if (a > area && a > 10000) { best = el; area = a; }
    });
    const cands = [];
    if (best) {
      best.scrollIntoView({ block: 'center' });
      const r = best.getBoundingClientRect();
      [[0.5, 0.5], [0.5, 0.2], [0.5, 0.8], [0.1, 0.5], [0.9, 0.5]].forEach(f =>
        cands.push([r.left + r.width * f[0], r.top + r.height * f[1], best]));
    }
    const W = innerWidth, H = innerHeight;
    [[0.5, 0.5], [0.5, 0.3], [0.5, 0.7], [0.1, 0.5], [0.9, 0.5]].forEach(f => cands.push([W * f[0], H * f[1], null]));
    for (const [x, y, within] of cands) {
      const el = document.elementFromPoint(x, y);
      if (el && !el.closest(CONTROL + ', [onclick]') && (!within || within.contains(el))) return { x, y };
    }
    return null;
  };
  // The visible controls' text: it changes when a press moves the game to another screen.
  window.__lockScreenSig = function () {
    return [...document.querySelectorAll('button, a, [role="button"], input')].filter(visible)
      .map(e => (e.textContent || e.value || '').trim()).join('|');
  };
  // The start control (check-site's startEls rule) and the play-again control, for a real double-click.
  window.__lockStartRect = function () {
    const words = ['start', 'start game', 'play', 'begin', "let's go", 'go'];
    const el = [...document.querySelectorAll('button, a, [role="button"]')].find(function (e) {
      if (!visible(e)) return false;
      const t = (e.textContent || '').trim().toLowerCase().replace(/\s+/g, ' ');
      if (/^(play again|restart|try again|again|new game|start again|back to start)/.test(t)) return false;
      const marker = (e.id + ' ' + String(e.className || '')).toLowerCase();
      return /\bstart|start-?btn|btn-?start/.test(marker) || words.indexOf(t) !== -1 || /^start\b/.test(t) || /^play\b/.test(t);
    });
    return el ? window.__lockRect(el) : null;
  };
  window.__lockAgainRect = function () {
    const el = [...document.querySelectorAll('button, a, [role="button"]')].find(e => visible(e) &&
      /^(play again|restart|try again|new game|start again)/.test((e.textContent || '').trim().toLowerCase()));
    return el ? window.__lockRect(el) : null;
  };
  // What a second click at (x, y) would land on (contract PLAY-AGAIN-SCREEN): the clickable control now under the
  // pointer, and whether a MaffsLock fresh window covers it (the screen change went through MaffsLock.screen()).
  window.__lockUnder = function (x, y) {
    const el = document.elementFromPoint(x, y);
    const c = el && el.closest('a[href], button, [role="button"], input, select, [onclick], [tabindex]');
    if (!c || !visible(c)) return { clickable: false };
    return { clickable: true, covered: !!(window.MaffsLock && MaffsLock.isFresh(c)),
             desc: c.tagName.toLowerCase() + ' "' + (c.textContent || c.value || '').trim().replace(/\s+/g, ' ').slice(0, 30) + '"' };
  };
  // The screen a click revealed must be fresh, whatever the layout: every visible clickable control that was not
  // visible before the click must sit in an open fresh window. __lockMarkShown() records what is shown now.
  const CLICKABLE = 'a[href], button, [role="button"], input, select, [onclick]';
  window.__lockMarkShown = function () {
    window.__lockShown = new Set([...document.querySelectorAll(CLICKABLE)].filter(visible));
  };
  window.__lockNewUncovered = function () {
    return [...document.querySelectorAll(CLICKABLE)].filter(e => visible(e) && !window.__lockShown.has(e) &&
      !(window.MaffsLock && MaffsLock.isFresh(e)))
      .map(c => c.tagName.toLowerCase() + ' "' + (c.textContent || c.value || '').trim().replace(/\s+/g, ' ').slice(0, 30) + '"');
  };
  // Something to do: an enabled option of the probed group, a ready continue control, or the end.
  window.__lockActionable = function () {
    const p = window.__mfgProbe();
    const free = (window.__mfgGroup || []).some(e => !e.disabled && e.getAttribute('aria-disabled') !== 'true');
    const c = window.__lockContinue();
    return free || !!(c && c.ready) || p.atEnd || p.n < 2;
  };
  // Synthetic Enter and Space on every option of the answered question (listeners on the option itself).
  window.__lockKeyOptions = function () {
    (window.__mfgGroup || []).forEach(function (el) {
      ['Enter', ' '].forEach(function (k) {
        ['keydown', 'keyup'].forEach(function (t) {
          el.dispatchEvent(new KeyboardEvent(t, { key: k, code: k === ' ' ? 'Space' : 'Enter', bubbles: true, cancelable: true }));
        });
      });
      try { el.focus(); } catch (x) {}
    });
  };
})();
"""


def same(a, b):
    return all(a[k] == b[k] for k in ('answered', 'correct', 'completed', 'submits', 'scores'))


class Driver:
    """Plays one page. Every wait on the path to a wrong answer is on the game's state, never a fixed delay
    (contract DET): a tap is made only when no fresh window is open (MaffsLock.isFresh), the next question is
    taken as up only when it has rendered (a new fresh() call, or an enabled option group) and its window is
    over, and a tap that still lands in a window (the game opened one between the check and the tap) is seen
    by the page's own listener and made again once the window closes."""

    def __init__(self, page, slug, hint):
        self.page, self.slug, self.hint = page, slug, hint
        # Answerable: the declaration's 'ready' if it has one, else an option group or an input on screen; and
        # no fresh window open. Up, after a mark made at fresh() count f: answerable, and either a fresh() call
        # since the mark or an enabled option group (MaffsLock's lock disabled the answered one).
        opts = '(__mfgHasInput() || __mfgProbe().n >= 2)'
        ready = '(%s)' % hint['ready'] if hint.get('ready') else opts
        self.answerable = '() => __lockSettled() && !!%s' % ready
        # Nothing to answer now (a right answer's pause, a reveal screen): no option group and no input. Only
        # where the declaration has no 'ready': a declared 'ready' may describe the first question alone, and
        # its 'answer' then handles the other screens itself (truth-will-set-you-free).
        self.idle = None if hint.get('ready') else '() => !%s' % opts
        self.up = '(f) => __lockSettled() && !!%s && (__lockFreshCalls > f || %s)' % (ready, opts)

    async def ev(self, js, arg=None):
        return await self.page.evaluate(js, arg) if arg is not None else await self.page.evaluate(js)

    async def until(self, js, arg=None, ms=None):
        """Poll a condition on the page (real clock) until it holds: True, or False if it never did in ms."""
        t_end = asyncio.get_event_loop().time() + (ms or WAIT_MS) / 1000
        while True:
            if await self.ev(js, arg):
                return True
            if asyncio.get_event_loop().time() >= t_end:
                return False
            await self.page.wait_for_timeout(25)

    async def snap(self):
        return await self.ev('() => __lockSnap()')

    async def probe(self):
        return await self.ev('() => __mfgProbe()')

    async def start(self, dbl=False):
        """Reach the first question; with dbl, the start control is double-clicked for real."""
        if (dbl or self.hint.get('start_sel')) and not self.hint.get('start'):
            if self.hint.get('start_sel'):
                r = await self.ev('(sel) => __lockRect(document.querySelector(sel))', self.hint['start_sel'])
            else:
                r = await self.ev('() => __lockStartRect()')
            if r and dbl:
                await self.page.mouse.dblclick(r['x'], r['y'])
            elif r:
                await self.page.mouse.click(r['x'], r['y'])
        if self.hint.get('start'):
            await self.ev(self.hint['start'])
        # A visible start control is pressed before anything is read as an option group: a start screen's
        # level or session-length buttons are not answers (check-site.py's tier 3 learnt this on angle-ace).
        # After each press the driver waits for the screen to change, not for a fixed time.
        t_end = asyncio.get_event_loop().time() + 2 * WAIT_MS / 1000
        while asyncio.get_event_loop().time() < t_end:
            if await self.ev('() => __mfgHasStart()'):
                sig = await self.ev('() => __lockScreenSig()')
                await self.ev('() => __mfgClickStart()')
                await self.until('(s) => __lockScreenSig() !== s', sig)
                continue
            if await self.ev(self.answerable):
                return True
            await self.page.wait_for_timeout(25)
        return False

    async def wait_answered(self, before, ms=5000):
        """The snapshot once a question_answered beyond `before` is recorded, or None within ms (real clock), or
        None at once when the tap landed in a fresh window (it can never mark: answer() makes it again)."""
        t_end = asyncio.get_event_loop().time() + ms / 1000
        while True:
            s = await self.snap()
            if s['answered'] > before:
                return s
            if asyncio.get_event_loop().time() >= t_end or await self.swallowed():
                return None
            await self.page.wait_for_timeout(25)

    async def settle(self):
        """Wait until no fresh window is open (a tap now reaches the game), and clear the tap record."""
        await self.until('() => __lockSettled()')
        await self.ev('() => { __lockTap.fresh = false; }')

    async def swallowed(self):
        """Did a tap (or a declared answer's click) since settle() land in a fresh window?"""
        return await self.ev('() => __lockTap.fresh')

    async def answer(self, i, touch=False, ms=5000):
        """Submit one answer (option i, or a typed wrong value); the snapshot after it, or None if no mark came
        within ms. The tap-through passes its old 1.5 s: it often answers in a pause where nothing can mark."""
        before = (await self.snap())['answered']
        for _ in range(3):          # again only when the page saw the tap land in a fresh window
            await self.settle()
            if self.idle and await self.ev(self.idle):
                return None
            s = await self.answer_once(i, touch, before, ms)
            if s or not await self.swallowed():
                return s
            SWALLOWED.add(self.slug)
        return None

    async def answer_once(self, i, touch, before, ms):
        if self.hint.get('answer'):
            await self.ev('(i) => { %s }' % self.hint['answer'], i)
            return await self.wait_answered(before, ms)
        p = await self.probe()
        if await self.ev('() => __mfgHasInput()') and p['n'] < 2:
            await self.ev("() => __mfgTypeAnswer('987654')")
            return await self.wait_answered(before, ms)
        if p['n'] < 2:
            return None
        rects = await self.ev('() => __lockGroupRects()')
        sub_i = await self.ev('() => __lockGroupSubmit()')
        keys = [k for k in range(len(rects)) if k != sub_i]
        await self.tap(rects[keys[i % len(keys)]], touch)
        s = await self.wait_answered(before, 600)
        if s or await self.swallowed():
            return s
        if sub_i >= 0:
            await self.tap((await self.ev('() => __lockGroupRects()'))[sub_i], touch)
        else:
            await self.ev('() => __mfgClickSubmit()')
        return await self.wait_answered(before, ms)

    async def tap(self, r, touch):
        if touch:
            await self.page.touchscreen.tap(r['x'], r['y'])
        else:
            await self.page.mouse.click(r['x'], r['y'])

    async def to_next(self, f, touch=False):
        """After a mark made at fresh() count f: press the continue control once, or let the game move on by
        itself; return when the next question is up (the control's kind, 'auto', or None if it never came)."""
        t_end = asyncio.get_event_loop().time() + WAIT_MS / 1000
        while asyncio.get_event_loop().time() < t_end:
            c = await self.ev('() => __lockContinue()')
            if c and c['ready']:
                await self.tap(c['rect'], touch)
                return c['kind'] if await self.until(self.up, f) else None
            if await self.ev(self.up, f):
                return 'auto'
            await self.page.wait_for_timeout(25)
        return None

    async def wrong_pause(self, s):
        """WRONG-PAUSE-NEXT (canon 7.6): [fault] for the wrong mark s, watched for PAUSE_S with nothing pressed: the
        next question must not come up, and a Next control must be on screen by the end (MaffsNext's, or the game's
        own if OWN_NEXT names it)."""
        loop = asyncio.get_event_loop()
        t_end = loop.time() + PAUSE_S
        seen = None
        while True:
            # The question changed: the game rendered something new through MaffsLock (every migrated game draws its
            # next question with fresh() or screen()) and no pause control is on screen (a feedback screen opened
            # through screen() with its Next is still the pause). Not self.up: some games leave the answered group enabled.
            if await self.ev('(f) => __lockFreshCalls > f && !__lockPauseControl()', s['lastFresh']):
                return ['wrong answer: the next question came up within %gs with Next not pressed (canon 7.6: a wrong '
                        'answer waits on Next; WRONG-PAUSE-NEXT)' % PAUSE_S]
            seen = await self.ev('() => __lockPauseControl()') or seen
            if loop.time() >= t_end:
                break
            await self.page.wait_for_timeout(25)
        if not seen:
            return ['wrong answer: no Next control within %gs (canon 7.6: MaffsNext.wrong; WRONG-PAUSE-NEXT)' % PAUSE_S]
        if seen not in ('maffs-next', 'dismiss-btn') and self.slug not in OWN_NEXT:
            return ['wrong answer: its own continue control ("%s"), not MaffsNext: use MaffsNext.wrong, or name it in '
                    'OWN_NEXT with its reason (WRONG-PAUSE-NEXT)' % seen]
        return []

    async def answer_wrong(self, touch=False):
        for k in range(8):
            s = await self.answer(k + 1, touch)
            if s is None:
                return None
            if s['lastCorrect'] is False or self.hint.get('mark_any'):
                return s
            await self.to_next(s['lastFresh'], touch)
        return None


async def open_page(browser, base, slug, url, page_html=None, before_goto=None, **kw):
    """(context, page, [page error]): one game's page in a new context of `browser` (any engine), loaded at `url` with
    this check's init scripts (tier 3's probes, then INIT) and its network (NETWORK); page_html, when given, is served
    in place of the game's page. before_goto(page), when given, runs before the page loads (a listener that must see
    the load). The one page setup: play() and scripts/check-webkit.py (contract WEBKIT-SMOKE) both open games here."""
    ctx = await browser.new_context(**kw)
    await ctx.add_init_script(CHECK_SITE.TIER3_INIT)
    await ctx.add_init_script(INIT % {'scale': TIME_SCALE, 'seed': SEED})   # after: its mfg recorder wins
    await NETWORK(ctx, base)
    if page_html is not None:
        pat = re.compile(r'/games/%s/(\?[^/]*)?$' % re.escape(slug))
        await ctx.route(lambda u: bool(pat.search(u)), lambda r: r.fulfill(
            status=200, content_type='text/html; charset=utf-8', body=page_html))
    page = await ctx.new_page()
    errs = []
    # Reading el.onclick (the tier 3 probe) compiles an inline handler; a malformed one throws here and is the
    # page's markup fault, not a marking fault (equatle :337 had one until F1 batch 2 restored it).
    page.on('pageerror', lambda e: errs.append(str(e)[:120])
            if "Failed to read the 'onclick' property" not in str(e) else None)
    if before_goto:
        before_goto(page)
    await page.goto(url, wait_until='load', timeout=LOAD_MS)
    await page.wait_for_timeout(300)
    return ctx, page, errs


async def type_ready_look(page, d, slug):
    """TYPE-READY: one look at whether a step waiting for typing has the cursor in a box (first four looks per game)."""
    if len(TYPE_READY.get(slug, [])) >= 4:
        return
    await d.until('() => __lockSettled()')
    await page.wait_for_timeout(250)
    tr = await d.ev(TYPE_READY_JS)
    for _ in range(15):                      # the page may put the cursor there a moment after the box appears
        if not tr or tr['ok']:
            break
        await page.wait_for_timeout(100)
        tr = await d.ev(TYPE_READY_JS)
    if tr:
        TYPE_READY.setdefault(slug, []).append(tr)


async def play(browser, base, slug, level, page_html, engine='chromium'):
    """[fault] for one game, played in `browser`, whose engine is `engine` (Chromium unless a caller says otherwise:
    contract WEBKIT-SMOKE; nothing in the play depends on it today, and this check passes 'chromium')."""
    faults = []
    hint = read_hint(page_html if page_html is not None else
                     open(os.path.join(ROOT, 'games', slug, 'index.html'), encoding='utf-8').read())[0]
    level = hint.get('level', level)
    url = base + '/games/%s/%s' % (slug, ('?level=%s' % level) if level else '')

    async def new_page(**kw):
        return await open_page(browser, base, slug, url, page_html, **kw)

    async def touch():
        """3: at 390px by touch, a wrong answer's pause (WRONG-PAUSE-NEXT), then a double tap on Next. [fault]"""
        out = []
        ctx, page, errs = await new_page(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True)
        d = Driver(page, slug, hint)
        s = await d.start() and await d.answer_wrong(touch=True)
        if s:
            pause = await d.wrong_pause(s) if s['lastCorrect'] is False else [
                'wrong answer: none reached to judge its pause (the game marks right answers only; WRONG-PAUSE-NEXT)']
            if pause_list(slug):
                PAUSE_REPORTED[slug] = pause[0] if pause else 'passes'
            else:
                out += pause
            c = None
            for _ in range(80):
                c = await d.ev('() => __lockContinue()')
                if c and c['ready']:
                    break
                await page.wait_for_timeout(50)
            if c and c['ready']:
                before = await d.snap()
                await page.touchscreen.tap(c['rect']['x'], c['rect']['y'])
                await page.wait_for_timeout(60)
                await page.touchscreen.tap(c['rect']['x'], c['rect']['y'])
                await page.wait_for_timeout(500)
                after = await d.snap()
                if after['answered'] != before['answered']:
                    out.append('double-tap on %s at 390px: the second tap marked %s' % (c['kind'], diff(before, after)))
        else:
            out.append('390px: could not reach a wrong answer by touch')
        LOGS.setdefault(slug, {})['touch'] = await event_log(d)
        await ctx.close()
        return out

    if PAUSE_ONLY:                      # the self-test's pause plants: the touch phase alone
        return await touch()

    # 1 and 2: desktop
    ctx, page, errs = await new_page(viewport={'width': 1280, 'height': 900})
    d = Driver(page, slug, hint)
    if not await d.start(dbl=True):
        await ctx.close()
        return ['UNPLAYABLE: no option group or input after Start (declare it in the page: maffs-lock-hint, canon 7.6.0)']
    s = await d.snap()
    if s['answered']:
        faults.append('dblclick on Start: its second click answered the first question')
    s0 = await d.answer_wrong()
    if s0 is None:
        await ctx.close()
        return faults + ['UNPLAYABLE: no wrong answer marked in 8 questions with seed %d (declare it in the page: '
                         'maffs-lock-hint, canon 7.6.0; a two-option game picks the option that differs from the key)' % SEED]
    rects = await d.ev('() => __lockGroupRects()')
    if hint.get('surface'):
        rects += await d.ev('''(sel) => { const e = document.querySelector(sel); if (!e) return [];
            e.scrollIntoView({block: 'center'}); const r = e.getBoundingClientRect();
            return [[0.5, 0.5], [0.1, 0.1], [0.9, 0.9], [0.1, 0.9]].map(f => ({x: r.left + r.width * f[0], y: r.top + r.height * f[1]})); }''',
                            hint['surface'])
    for r in rects:
        if r:
            await page.mouse.click(r['x'], r['y'])
    for k in hint.get('keys', []):
        await page.keyboard.press(k)
    if hint.get('repeat'):
        await d.ev('() => { %s }' % hint['repeat'])
    await d.ev('() => __lockKeyOptions()')   # Enter and Space on the options themselves (a page-level Enter
                                             # may be the game's own Next: it is pressed in the tap-through)
    await page.wait_for_timeout(250)
    s1 = await d.snap()
    if not same(s0, s1):
        faults.append('re-mark: clicking, Enter and Space on the answered question changed %s' % diff(s0, s1))
    # Next, double-clicked
    c = None
    for _ in range(80):
        c = await d.ev('() => __lockContinue()')
        if c and c['ready']:
            break
        await page.wait_for_timeout(50)
    if c and c['ready']:
        before = await d.snap()
        await page.mouse.dblclick(c['rect']['x'], c['rect']['y'])
        await page.wait_for_timeout(500)
        after = await d.snap()
        if after['answered'] != before['answered'] or after['completed'] != before['completed']:
            faults.append('dblclick on %s: its second click marked %s' % (c['kind'], diff(before, after)))
    elif await d.ev('() => __lockActionable()') and (await d.snap())['answered'] == s0['answered']:
        if s0['lastCorrect'] is False:        # (a mark_any game's right answer moves on by itself, as it should)
            AUTO_ADVANCE.add(slug)            # moved on by itself after a wrong answer: no Next to double-click
    else:
        faults.append('no continue control after a wrong answer, and the game did not move on')
    # 4: tap through to the end; each continue pressed with two Enters and no gap (shape-shifter-t3-005)
    mark = len(await d.ev('() => __lockEvents'))
    t_end = asyncio.get_event_loop().time() + 180      # the outer guard; OVERRUN_ANSWERS ends a session that never ends
    tapped = 0
    while asyncio.get_event_loop().time() < t_end:
        tapped = await d.ev('(m) => __lockEvents.slice(m).filter(r => r.e === "question_answered").length', mark)
        if tapped > OVERRUN_ANSWERS and not (await d.snap())['completed']:
            faults.append('overrun: %d answers without game_completed (session never ended)' % tapped)
            break
        for _ in range(40):                  # wait until the game offers something (a right answer moves on itself)
            if await d.ev('() => __lockActionable()'):
                break
            await page.wait_for_timeout(50)
        await d.until('() => __lockSettled()')   # past MaffsLock's fresh window on what just rendered
        if not TYPE_READY.get(slug):               # the first question's look; later ones are taken right after the continue
            await type_ready_look(page, d, slug)
        if hint.get('each'):
            await d.ev('() => { %s }' % hint['each'])
        s = await d.snap()
        if s['completed'] or (await d.probe())['atEnd']:
            break
        if await d.answer(0, ms=1500) is None and not (await d.snap())['completed']:
            pt = await d.ev('() => __lockBlankPoint()')      # a reveal or interstitial screen: tap it
            if pt:
                await page.mouse.click(pt['x'], pt['y'])
            await page.wait_for_timeout(int(1000 * TIME_SCALE))
        c = await d.ev('() => __lockContinue()')
        if c and c['ready']:
            await d.ev('() => { try { __lockContEl.focus(); } catch (x) {} }')
            await page.keyboard.press('Enter')
            await page.keyboard.press('Enter')
            if (await d.ev('() => !!(__lockContEl && __lockContEl.isConnected && __lockContEl.offsetParent && !__lockContEl.disabled)')):
                await page.mouse.dblclick(c['rect']['x'], c['rect']['y'])     # Enter did not reach it: click
            await type_ready_look(page, d, slug)    # the cursor, right after the continue and before anything else is clicked
        await page.wait_for_timeout(60)
    tapped = await d.ev('(m) => __lockEvents.slice(m).filter(r => r.e === "question_answered").length', mark)
    TAP_ANSWERS[slug] = max(TAP_ANSWERS.get(slug, 0), tapped)
    for _ in range(12):                      # tap the end screen, as a student does
        pt = await d.ev('() => __lockBlankPoint()')
        if pt:
            await page.mouse.click(pt['x'], pt['y'])
        await page.wait_for_timeout(int(1000 * TIME_SCALE))
    await page.wait_for_timeout(int(9000 * TIME_SCALE) + 500)
    end = await d.snap()
    idx = [r['i'] for r in (await d.ev('() => __lockEvents'))[mark:]
           if r['e'] == 'question_answered' and isinstance(r.get('i'), int)]
    gaps = [(a, b) for a, b in zip(idx, idx[1:]) if b - a > 1]
    if gaps:
        faults.append('skip: question_index jumped %s during the tap-through (a question skipped unseen)'
                      % ', '.join('%d -> %d' % g for g in gaps[:3]))
    if VERBOSE:
        print('    [%s] end of run: %s; probe %s' % (slug, end, await d.probe()))
    if end['completed'] != 1:
        faults.append('finish: game_completed %d time(s) (once)' % end['completed'])
    if end['submits'] > 1:
        faults.append('finish: submitScore %d times (at most once)' % end['submits'])
    r = await d.ev('() => __lockAgainRect()')
    again_tried = bool(r)
    if r:
        # A double-click on Play again (contract PLAY-AGAIN-SCREEN): its second click must land in a fresh window
        # on the screen the first one showed, never on that screen's controls (the /leaderboards/ link took
        # students off the page). The fresh window is stretched for the probe, so the verdict never depends on
        # how fast the runner is (canon 7.6.0); the two clicks are made apart, with the probe between them.
        url0 = page.url
        fresh0 = await d.ev('() => { const f = MaffsLock.FRESH_MS; MaffsLock.FRESH_MS = 5000; return f; }')
        await d.ev('() => __lockMarkShown()')
        await page.mouse.click(r['x'], r['y'])
        under = await d.ev('() => __lockUnder(%d, %d)' % (r['x'], r['y']))
        bare = await d.ev('() => __lockNewUncovered()')
        await page.mouse.click(r['x'], r['y'])
        await d.ev('() => { MaffsLock.FRESH_MS = %s; }' % fresh0)
        await page.wait_for_timeout(600)
        if page.url != url0:
            faults.append('dblclick on Play again: the second click left the game for %s' % page.url)
        elif under.get('clickable') and not under.get('covered'):
            faults.append('dblclick on Play again: the screen it shows is not fresh (not MaffsLock.screen): '
                          'the second click lands on %s' % under['desc'])
        elif bare:
            faults.append('Play again: the screen it shows is not fresh (not MaffsLock.screen): %d control(s) '
                          'open to a second click, e.g. %s' % (len(bare), ', '.join(bare[:2])))
        again = await d.snap()
        if again['answered'] != end['answered']:
            faults.append('dblclick on Play again: its second click answered the first question')
    faults += type_ready_faults(slug, TYPE_READY.get(slug, []), set() if os.environ.get('TYPE_READY_ALL') else TYPE_READY_NOT_YET)   # TYPE_READY_ALL=1: judge every game, to seed or shrink the list
    faults += ['page error: %s' % e for e in errs[:2]]
    LOGS[slug] = {'desktop': await event_log(d)}
    await ctx.close()

    # 3: at 390px by touch: the wrong answer's pause, then a double tap on Next
    faults += await touch()
    if slug in SCREEN_NOT_YET:
        screen = [f for f in faults if 'is not fresh (not MaffsLock.screen)' in f]
        if screen:
            SCREEN_REPORTED[slug] = screen[0]
            faults = [f for f in faults if f not in screen]
        elif again_tried:
            faults.append('Play again: passes, but the game is on SCREEN_NOT_YET: take it off (the list only shrinks)')
    return faults


async def event_log(d):
    """The run's events as (event, correct, question_index): one seed gives the same log every run."""
    return [(r['e'], r.get('correct'), r.get('i')) for r in await d.ev('() => __lockEvents')]


def diff(a, b):
    return ', '.join('%s %s -> %s' % (k, a[k], b[k]) for k in ('answered', 'correct', 'completed', 'submits', 'scores')
                     if a[k] != b[k]) or 'nothing'


def unit_id(slug):
    """A judged game's work unit (contract SHARD): one game, played in full."""
    return 'game: %s' % slug


async def play_all(games, against, unit=None, engine='chromium'):
    """{slug: [fault]} for the games, WORKERS at once in one browser of `engine` (Chromium by default; contract
    WEBKIT-SMOKE). unit(slug), when given, is the context the game's own play runs in (its work unit's timer: started
    once the game has a worker, so the wait for one is not counted)."""
    from playwright.async_api import async_playwright
    unit = unit or (lambda slug: contextlib.nullcontext())
    proc, base = bc.start_stub_server()
    results = {}
    try:
        async with async_playwright() as p:
            browser = await getattr(p, engine).launch()
            sem = asyncio.Semaphore(WORKERS)

            async def one(slug, level):
                async with sem:
                    with unit(slug):
                        html = open(against, encoding='utf-8').read() if against else None
                        try:
                            results[slug] = await asyncio.wait_for(play(browser, base, slug, level, html, engine), 300)
                        except Exception as e:      # a crash is a failure, never a pass
                            results[slug] = ['driver error: %s' % str(e)[:160]]
            await asyncio.gather(*(one(s, l) for s, l in games))
            await browser.close()
    finally:
        proc.terminate()
        proc.wait()
    return results


CHECK_SITE = None
VERBOSE = False
TAP_ANSWERS = {}       # slug -> the question_answered count of its tap-through (phase 4), this run
# The tap-through's answer bound (contract ANSWER-LOCK-SELFTEST-SPLIT, amendment 1, 21 Nov 2026): past it with no
# game_completed, the session never ends, and the run says so at once ("overrun: ...") instead of answering until the
# 180 s clock runs out (the no-lock plant made 2,241 answers in 193 s). 2 x the most answers any migrated game makes in a
# passing tap-through on main 03d1f74 at seed 1: prime-or-composite 65 (then expectation-station 47,
# probability-pioneer 44, boolean-blitz 41, factor-theorem 39; all 110 measured). A game that passes half of it is noted.
OVERRUN_ANSWERS = 130
AUTO_ADVANCE = set()   # games that moved on by themselves after a wrong answer (no Next): reported
LOGS = {}              # slug -> {'desktop': [...], 'touch': [...]}: each play's event log (contract DET's proof)
SWALLOWED = set()      # games where a driver tap landed in a fresh window and was made again: reported
# PLAY-AGAIN-SCREEN batch 2 (contract PLAY-AGAIN-SCREEN, 9 Oct 2026; may only shrink): games whose Play again still
# shows a screen without MaffsLock.screen(), through their own screen code rather than a show(id) helper. Their
# "not fresh" fault is reported, not failed, until batch 2 converts them; a listed game that passes fails, so the
# list cannot go stale. Empty since 13 Oct 2026 (CQ-PLAY-AGAIN-SCREEN converted the last, characteristic-quest);
# it may only shrink, so nothing is added back.
SCREEN_NOT_YET = set('''
'''.split())
SCREEN_REPORTED = {}   # slug -> the not-fresh fault, for a game on SCREEN_NOT_YET
# TYPE-READY (contract of 31 Dec 2026): on a computer, once a question waits for typing, the cursor is already in one of
# its boxes (MaffsKeypad.mount puts it there; the pages that do not use the shared keypad do it themselves). The check
# reads document.activeElement on the first questions of the desktop tap-through, at the moment a visible, empty,
# enabled text box is waiting. TYPE_READY_NOT_YET (may only shrink; a listed game that passes fails, so the list cannot go
# stale): games not yet doing it, each fixed in TYPE-READY PR 2 and then taken off.
TYPE_READY_NOT_YET = set('''
'''.split())
TYPE_READY = {}        # slug -> [{'ok': bool, 'n': boxes waiting, 'ids': their ids}], from the desktop tap-through
TYPE_READY_JS = '''() => {
  const vis = e => !!(e.offsetParent || e.getClientRects().length) && getComputedStyle(e).visibility !== 'hidden' && !e.closest('[hidden]');
  const boxes = [...document.querySelectorAll('input, textarea')].filter(e => {
    const t = (e.type || 'text').toLowerCase();
    return e.tagName === 'TEXTAREA' || ['text', 'number', 'tel', 'search', ''].includes(t); })
    .filter(e => vis(e) && !e.disabled && !e.readOnly && e.value === '')
    .filter(e => !/name|nick|player|initial|leaderboard|\\blb|search|email|password|code/i.test([e.id, e.name, e.className, e.placeholder, e.getAttribute('aria-label')].join(' ')));
  if (!boxes.length) return null;
  return {ok: boxes.includes(document.activeElement), n: boxes.length, ids: boxes.slice(0, 3).map(e => e.id || e.name || e.className),
          active: document.activeElement ? document.activeElement.tagName + '#' + document.activeElement.id : ''};
}'''


def type_ready_faults(slug, seen, listed):
    """[fault] from what the desktop tap-through saw: seen is the list of probes made while a step was waiting for typing."""
    if not seen:
        return []
    # The first look follows this driver's own double-click on Start and its clicks on the first question (a click
    # elsewhere takes the cursor out of a box), so it is not judged when there are later ones: a page that puts the cursor
    # in only its first question fails on the second.
    judged = seen[1:] or seen
    bad = [x for x in judged if not x['ok']]
    if bad and slug not in listed:
        return ['type-ready: a question waits for typing and the cursor is not in a box (%d of %d looks; boxes %s): '
                'MaffsKeypad.mount puts it there with a mouse, or the page does it itself (TYPE-READY)'
                % (len(bad), len(judged), ', '.join(map(str, bad[0]['ids'])) + '; the cursor is in ' + bad[0].get('active', '?') + '; looks ' + ' '.join('ok' if x['ok'] else 'NOT' for x in seen))]
    if not bad and slug in listed:
        return ['type-ready: passes, but the game is on TYPE_READY_NOT_YET: take it off (the list only shrinks)']
    return []
# WRONG-PAUSE-NEXT (contract of 19 Nov 2026; canon 7.6): after a wrong answer the game waits on Next. PAUSE_S is the
# window, real clock: Next on screen by its end, and the question unchanged through it with Next not pressed.
PAUSE_S = 3.0
PAUSE_ONLY = False     # the self-test's pause plants play the touch phase alone
# Games whose Next after a wrong answer is their own control, not MaffsNext's: slug -> the one-line reason.
OWN_NEXT = {
    'lend-me-a-fiver': 'its own Next arrow (#nextBtn), shown with the rekenrek moved to the right arrangement while the voice says the structure; a Reception child reads no word, so it is a picture with hidden text',
    'estimation-golf': 'its own "Next Hole" button (#nextBtn) under each hole\'s result',
    'spot-the-error': 'its own "Next" (a .dismiss-btn) under the explanation of the error',
    'truth-buster': 'its own Next button (#nextBtn), shown 3 s after the verdict and its reason',
    'spot-the-muppet': 'its own "Next Question" button (#nextBtn), shown with the explanation',
    'terrible-advice': 'its own "Next Question" button (#nextBtn), shown with the reveal',
    'expected-damage': 'every answer waits on its own Next (#nextBtn): the outcome is worth reading (Jon, 1 Oct 2026)',
    'think-of-a-number': 'its own Next button (#nextBtn) under the feedback',
    'four-quadrant-explorer': 'its own Next button (#nextBtn), shown by showNextBtn() after the feedback',
    'like-terms-collector': 'its own Next button (#nextBtn) under the feedback',
    'probability-pioneer': 'its own Next button per question type (#scaleNextBtn, #mcqNextBtn, #tfNextBtn)',
    'core-maths-paper1': 'its own "Next Question" button (#nextBtn) under the marked answer',
    'core-maths-paper2a': 'its own "Next Question" button (#nextBtn) under the marked answer',
    'core-maths-paper2b': 'its own "Next Question" button (#nextBtn) under the marked answer',
    'core-maths-paper2c': 'its own "Next Question" button (#nextBtn) under the marked answer',
    'stat-attack': 'its own "Next Scenario" button on the scenario\'s feedback',
    'fermi-lab': 'its own "Next Question" button (#nextBtn) under the estimate\'s feedback',
    'truth-will-set-you-free': 'its own "Continue to Expression" button after the verdict on each statement',
}
# Games the pause check cannot judge: reported, never failed. It may only shrink: it must stay a subset of the list as
# it began (WRONG_PAUSE_UNCHECKED_AT_START, frozen), so a new game is judged from the start. Each with its reason.
WRONG_PAUSE_UNCHECKED_AT_START = frozenset('''
expectation-station maths-court tax-theft chart-interrogator prime-factorisation prisoners-dilemma
'''.split())
WRONG_PAUSE_UNCHECKED = {
    'expectation-station': 'a staged flow the #838 survey could not trace',
    'maths-court': 'a staged flow the #838 survey could not trace',
    'tax-theft': 'a staged flow the #838 survey could not trace',
    'chart-interrogator': 'the run reaches no wrong answer: it logs right answers only (mark_any)',
    'prime-factorisation': 'the run reaches no wrong answer: it logs right answers only (mark_any)',
    'prisoners-dilemma': 'the run reaches no wrong answer: it logs right answers only (mark_any)',
}
# Games where a wrong answer rightly does not wait on Next: reported, never failed. Changes need Jon (ruling of 19 Nov 2026).
WRONG_PAUSE_EXEMPT = {
    'higher-power': 'a wrong guess ends the run; the results screen follows (games/higher-power/index.html:604-607)',
    'trig-wars': 'turn-based artillery: a miss shows its tip for 2.8 s and passes the turn (games/trig-wars/index.html:982)',
}
# Games that fail the pause and wait for their own fix: reported, never failed; only shrinks (Jon, 19 Nov 2026).
WRONG_PAUSE_KNOWN_FAIL_AT_START = frozenset('''
'''.split())
WRONG_PAUSE_KNOWN_FAIL = {
}
PAUSE_REPORTED = {}    # slug -> its pause fault (or 'passes'), for a game on one of the three reported lists


def pause_list(slug):
    """(list name, reason) for a game whose pause is reported, not failed; None when it is judged."""
    for name, d in (('WRONG_PAUSE_UNCHECKED', WRONG_PAUSE_UNCHECKED), ('WRONG_PAUSE_EXEMPT', WRONG_PAUSE_EXEMPT),
                    ('WRONG_PAUSE_KNOWN_FAIL', WRONG_PAUSE_KNOWN_FAIL)):
        if slug in d:
            return name, d[slug]
    return None


def counts(slug, remaining):
    """Does a failure of this game fail the check? Yes, unless the game is not yet MIGRATED and is still on the
    cloud lane's remaining list (then it is reported). Contract LH: that state ends when the list drops it."""
    return slug in MIGRATED or slug not in remaining


# A page with no lock at all: lock() never refuses, nothing is ever locked, no fresh window.
PLANT = ('<script>MaffsLock.lock = function () { return true; }; MaffsLock.isLocked = function () { return false; };'
         ' MaffsLock.fresh = function () {}; MaffsLock.screen = function () { MaffsLock.clearTimers(); };</script>\n')


PLANT_GAME = 'decimal-detective'   # the self-test's planted game (#133's): it needs MaffsLock to pass
KATEX_GAME = 'trig-identity-duel'  # the self-test's dead-network game: its page names KaTeX's stylesheet and script on the CDN


def static_results(judged, page, remaining, only=None, against=None):
    """(fails, reported) from the static rules over the judged games: a fault fails, unless the game is on the cloud
    lane's list (an unlisted game it adopted), where it is reported. No browser, no state from play."""
    fails, reported = [], []
    for s, _ in judged:
        if only and s not in only:
            continue
        for f in static_faults(s, open(against, encoding='utf-8').read() if against else page[s]):
            (fails if counts(s, remaining) or against else reported).append('%s: %s' % (s, f))
    return fails, reported


CI_LINE = re.compile(r'^# ci-line:\s*lock\s*\|\s*([^|]+?)\s*\|\s*(.*)$', re.M)
CI_SHARDS = re.compile(r'^# ci-shards:\s*lock\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*(\d+)\s*$', re.M)


def layout_errors(games):
    """ANSWER-LOCK-STATIC (22 Oct 2026), from this file's own CI headers: the static report runs on exactly one line
    (the ci-line), which runs the self-test's browserless checks and plays nothing (--static in every run); the games
    and the self-test's plays are played by the parts of the one ci-shards header, which runs no --selftest and plays
    every judged game (no --static, no --game), one unit each, and every self-test play, one unit each
    (ANSWER-LOCK-SELFTEST-SPLIT, 21 Nov 2026). Which part plays which unit is ci_shards' deal, a partition by
    construction (contract SHARD, 27 Oct 2026)."""
    errs = []
    text = open(os.path.abspath(__file__), encoding='utf-8').read()
    static = CI_LINE.findall(text)
    if len(static) != 1:
        errs.append('%d lines report the static rules (exactly one: the ci-line; the games are the ci-shards parts)'
                    % len(static))
    elif '--selftest' not in static[0][1] or not all(re.search(r'--static\b', run) for run in static[0][1].split('&&')):
        errs.append('the static line %r must run --selftest, and --static in every run (no game or self-test play: '
                    'those are the ci-shards parts\' units)' % static[0][1])
    shards = CI_SHARDS.findall(text)
    if len(shards) != 1:
        errs.append('%d lock ci-shards headers play the games (exactly one)' % len(shards))
    elif '--selftest' in shards[0][1]:
        errs.append('a play line runs the self-test (it belongs to the static line)')
    elif re.search(r'--static\b|--game\b', shards[0][1]):
        errs.append('the play parts (%r) must play every judged game: no --static or --game' % shards[0][1])
    judged = [(s, l) for s, l in games if s not in NOT_YET]
    units = play_units(judged)
    bad = ci_shards.check_ids(units)
    if bad or len(units) != len({s for s, _ in judged}) + len(set(SELFTEST_IDS)):
        errs.append('the play units are not one per judged game and one per self-test play: %s'
                    % ('; '.join(bad) or 'a game or a play twice'))
    return errs


def selftest(games, plays=True):
    """The reported state is bounded: a planted failing game off the cloud lane's list is caught, on it reported. With
    plays False (--selftest --static, the static line), the checks that need no browser only: the plays are work units
    of the play parts (SELFTEST_PLAYS)."""
    errs = []
    if cloud_remaining('{"cloud-remaining": ["a", "b"]}') != {'a', 'b'}:
        errs.append('cloud_remaining() misreads a list')
    for bad in ('{}', '{"cloud-remaining": ["a"], "cloud-remaining": ["b"]}', '{"cloud-remaining": "a b"}',
                '{"cloud-remaining": ["a"], "other": []}', '["a"]', 'cloud-remaining: a'):
        try:
            cloud_remaining(bad)
            errs.append('cloud_remaining() accepted %r (a missing, doubled or malformed list must fail)' % bad)
        except ValueError:
            pass
    try:
        cloud_remaining()
    except ValueError as e:
        errs.append(str(e))
    errs += layout_errors(games)
    probe = next(g for g in games if g[0] == PLANT_GAME)
    bare = re.sub(INCLUDE, '', open(os.path.join(ROOT, 'games', probe[0], 'index.html'), encoding='utf-8').read())
    sf, _ = static_results([probe], {probe[0]: bare}, set())
    if not sf:
        errs.append('a static fault (%s without answer-lock.js) did not fail on the static line' % probe[0])
    else:
        print('  self-test: a static fault (%s without answer-lock.js) fails on the static line: CAUGHT (%s)' % (probe[0], sf[0][:90]))
    roster = ('## GCSE Games (2)\n| 1 | A | `listed-a` | GCSE |\n## Unlisted (1)\n- note\n\n| 2 | B | `unl-b` | GCSE |\n'
              '## Withdrawn (0)\n| \u2014 | C | `gone-c` | GCSE |\n')
    if unlisted_games(roster) != {'unl-b'}:
        errs.append('unlisted_games() misreads the roster: %r' % unlisted_games(roster))
    if exempt({'listed-a', 'unl-b'}, unlisted_games(roster)) != {'unl-b'}:
        errs.append('a listed game on the cloud line is exempted (it must be judged as unclaimed)')
    if not unlisted_games():
        errs.append('the roster has no Unlisted rows: unlisted_games() found none')
    for page, why in (('<!-- maffs-lock-hint\n{"answer": \n-->', 'not JSON'),
                      ('<!-- maffs-lock-hint\n{"anwser": "x"}\n-->', 'an unknown key'),
                      ('<p>no declaration</p>', 'no declaration')):
        if not read_hint(page)[1]:
            errs.append('a maffs-lock-hint with %s passed' % why)
    if read_hint('<!-- maffs-lock-hint x\n{"answer": ["a;", " b"], "keys": ["p"]}\n-->') != ({'answer': 'a; b', 'keys': ['p']}, []):
        errs.append('read_hint() misreads a declaration')
    for what, got, want in (
            ('a question waiting for typing with the cursor elsewhere', type_ready_faults('g', [{'ok': True, 'n': 1, 'ids': ['a']}, {'ok': False, 'n': 1, 'ids': ['a']}], set()), True),
            ('only the first look wrong (the driver clicked first)', type_ready_faults('g', [{'ok': False, 'n': 1, 'ids': ['a']}, {'ok': True, 'n': 1, 'ids': ['a']}], set()), False),
            ('a page that puts the cursor in its first question only', type_ready_faults('g', [{'ok': True, 'n': 1, 'ids': ['a']}, {'ok': False, 'n': 1, 'ids': ['a']}], set()), True),
            ('every look with the cursor in a box', type_ready_faults('g', [{'ok': True, 'n': 1, 'ids': ['a']}], set()), False),
            ('a listed game that now passes', type_ready_faults('g', [{'ok': True, 'n': 1, 'ids': ['a']}], {'g'}), True),
            ('a listed game that still fails', type_ready_faults('g', [{'ok': False, 'n': 1, 'ids': ['a']}], {'g'}), False),
            ('a game that never waits for typing', type_ready_faults('g', [], set()), False)):
        if bool(got) != want:
            errs.append('type_ready_faults(): %s: %s' % (what, 'not caught' if want else 'failed'))
    errs += selftest_unit_faults_proof(games)
    if plays:
        for uid in SELFTEST_IDS:
            errs += run_selftest_play(uid, games)
    for e in errs:
        print('FAIL  self-test: ' + e)
    return errs


# The self-test's plays (contract ANSWER-LOCK-SELFTEST-SPLIT, 21 Nov 2026). Until then they ran one after another inside
# --selftest, on one CI line of 296 s against a 315 s limit, which a slower job setup (median 26 s) put over it. Now each
# play is a work unit, "selftest: <plant>", dealt with the games into the "Answer lock in play" parts (ci_shards.deal),
# and a --shard part plays the self-test units it is dealt after its games. The static line runs --selftest --static:
# the self-test without its plays. A plain --selftest still runs every play, in order.
#
# Every play runs with the network dead (contract ANSWER-LOCK-FLAKE, 15 Nov 2026): a route registered first, so it is
# asked last, takes every request the check's own routes leave for the network and never answers it, the way a stalled
# CDN does. Nothing may reach it (except in the old-route plant, which needs it), and the plants must still be caught.
WAITING = []           # the requests left for the dead network, this play


def dead_under(routes):
    async def network(ctx, base):
        await ctx.route(lambda u: not u.startswith(base), lambda r: WAITING.append(r.request.url))
        await routes(ctx, base)
    return network


async def old_route(ctx, base):     # the line this check carried until 15 Nov 2026: KaTeX left to the CDN
    await ctx.route(lambda u: not u.startswith(base) and '/katex@' not in u, lambda r: r.abort())   # offline-ok: the plant


def st_no_lock(games):
    """The plant: one named migrated game, its MaffsLock.lock never refusing, played as a game the cloud lane
    adopted and has taken off its list. Named, not "the first in MIGRATED": a game that also guards itself
    (binomial-blaster, first once the cloud lane's games joined) plays clean without the lock, and a plant
    that cannot fail proves nothing."""
    import tempfile
    errs = []
    slug, level = next(g for g in games if g[0] == PLANT_GAME)
    html = open(os.path.join(ROOT, 'games', slug, 'index.html'), encoding='utf-8').read()
    m = INCLUDE.search(html)
    end = html.index('\n', m.end()) + 1
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='') as f:
        f.write(html[:end] + PLANT + html[end:])
    try:
        res = asyncio.run(play_all([(slug, level)], f.name)).get(slug, [])
    finally:
        os.unlink(f.name)
    saved = set(MIGRATED)
    MIGRATED.discard(slug)
    try:
        if not res:
            errs.append('planted %s (no lock: MaffsLock.lock never refuses, no fresh window) played clean: the check cannot see a missing lock' % slug)
        elif not any(x.startswith('overrun:') for x in res):
            errs.append('planted %s (a session that never ends) was not stopped by the overrun bound (%d answers): %s'
                        % (slug, OVERRUN_ANSWERS, res[0][:120]))
        elif not counts(slug, set()):
            errs.append('planted %s fails, off the cloud list, but its failure is not counted' % slug)
        elif counts(slug, {slug}):
            errs.append('planted %s on the cloud list is failed, not reported' % slug)
        else:
            print('  self-test: planted %s (no lock: MaffsLock.lock never refuses, no fresh window), off the cloud list: CAUGHT (%d, e.g. %s);'
                  ' on the list: reported' % (slug, len(res), next(x for x in res if x.startswith('overrun:'))[:90]))
    finally:
        MIGRATED.clear()
        MIGRATED.update(saved)
    return errs


def st_bare_show(games):
    """The PLAY-AGAIN-SCREEN plant: angle-ace with its show() a bare screen change again (no MaffsLock.screen), as
    24 games were before 9 Oct. Its Play again shows the menu, whose controls must then be caught uncovered."""
    import tempfile
    errs = []
    pslug, pcall = 'angle-ace', ';MaffsLock.screen(document.getElementById(id))}'
    phtml = open(os.path.join(ROOT, 'games', pslug, 'index.html'), encoding='utf-8').read()
    if pcall not in phtml:
        errs.append('play-again plant: %s show() no longer ends with %r' % (pslug, pcall))
        return errs
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='') as f:
        f.write(phtml.replace(pcall, '}', 1))
    try:
        pres = asyncio.run(play_all([(pslug, dict(games).get(pslug))], f.name)).get(pslug, [])
    finally:
        os.unlink(f.name)
    hit = [x for x in pres if 'is not fresh (not MaffsLock.screen)' in x]
    if not hit:
        errs.append('planted %s (bare show(), no MaffsLock.screen) passed the Play again check: %s' % (pslug, pres or 'clean'))
    else:
        print('  self-test: planted %s (a bare show(): no MaffsLock.screen): CAUGHT (%s)' % (pslug, hit[0][:110]))
    return errs


def st_network_clean(games):
    """The dead network: a game whose page names KaTeX on the CDN plays clean with this check's routes, and nothing is
    left waiting on the network."""
    kgame = next(g for g in games if g[0] == KATEX_GAME)
    clean = asyncio.run(play_all([kgame], None)).get(kgame[0], [])
    left = list(WAITING)
    if clean:
        return ['with the network dead, %s does not play clean: %s' % (kgame[0], clean[0][:160])]
    if left:
        return ['with the network dead, %s left %d request(s) waiting on it, e.g. %s' % (kgame[0], len(left), left[0])]
    print('  self-test: the network dead (every request left for it held, never answered): %s plays clean and nothing '
          'waits on it' % kgame[0])
    return []


def st_network_old(games):
    """The dead-network plant: with the old route planted, KaTeX's stylesheet and script go to the network, which never
    answers, and the page never reaches 'load': main run 43590939932's failure, word for word."""
    global NETWORK, LOAD_MS
    kgame = next(g for g in games if g[0] == KATEX_GAME)
    NETWORK, LOAD_MS = dead_under(old_route), 4000      # (a short wait is enough: the answer never comes)
    old = asyncio.run(play_all([kgame], None)).get(kgame[0], [])
    held = sorted(set(u.rsplit('/', 1)[-1] for u in WAITING if '/katex@' in u))
    if not any('Page.goto: Timeout' in x for x in old) or not held:
        return ['the old route (KaTeX left to the CDN), planted over a dead network, was not caught: %s; waiting on the '
                'network: %s' % (old or 'played clean', held or 'nothing')]
    print('  self-test: the old route (KaTeX left to the CDN) planted over the dead network: CAUGHT (%s; waiting on the '
          'network: %s)' % (old[0].split('\n')[0][:70], ', '.join(held)))
    return []


# WRONG-PAUSE-NEXT's plants: the pause game as it is passes; each change below must FAIL the pause check. Each plant
# rides on the shared Next control's include, never on the game's own handler text, which a game may rightly rewrite.
PAUSE_GAME = 'binomial-blaster'
NEXT_INCLUDE = '<script src="../../schools/assets/next-control.js"></script>\n'
PAUSE_PLANTS = (
    ("a wrong answer back on a 1 s timer, with no Next",
     NEXT_INCLUDE, NEXT_INCLUDE + '<script>MaffsNext.wrong=function(o){MaffsLock.timer(o.onAdvance,1000)};</script>\n'),
    ("a Next that advances by itself in under 2 s (MaffsNext's fallback at 400 ms)",
     NEXT_INCLUDE, NEXT_INCLUDE + '<script>(function(){var w=MaffsNext.wrong;MaffsNext.wrong=function(o){'
                                  'o.fallbackMs=400;return w(o)}})();</script>\n'),
)


def pause_play(games, plant=None):
    """[error]: the pause game as it is plays clean (plant None), or with PAUSE_PLANTS[plant] it is caught by the pause
    check. The touch phase alone."""
    import tempfile
    global PAUSE_ONLY
    errs = []
    game = next(g for g in games if g[0] == PAUSE_GAME)
    PAUSE_ONLY = True
    try:
        if plant is None:
            clean = asyncio.run(play_all([game], None)).get(PAUSE_GAME, ['not played'])
            if clean:
                errs.append('pause plants: %s as it is does not pass: %s' % (PAUSE_GAME, clean[0][:120]))
            else:
                print('  self-test: %s as it is passes the pause check' % PAUSE_GAME)
            return errs
        why, old, new = PAUSE_PLANTS[plant]
        html = open(os.path.join(ROOT, 'games', PAUSE_GAME, 'index.html'), encoding='utf-8').read()
        if html.count(old) != 1:
            errs.append('pause plant (%s): %s no longer holds %r once' % (why, PAUSE_GAME, old))
            return errs
        with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8', newline='') as f:
            f.write(html.replace(old, new, 1))
        try:
            res = asyncio.run(play_all([game], f.name)).get(PAUSE_GAME, [])
        finally:
            os.unlink(f.name)
        hit = [x for x in res if x.startswith('wrong answer:')]
        if not hit:
            errs.append('pause plant (%s) passed the pause check: %s' % (why, res or 'clean'))
        else:
            print('  self-test: planted %s, %s: CAUGHT (%s)' % (PAUSE_GAME, why, hit[0][:100]))
    finally:
        PAUSE_ONLY = False
    return errs


# The self-test's plays, one work unit each, in run order: (unit id, play, the play judges the dead network's
# requests itself). A plant added here is dealt into a part automatically; selftest_unit_faults() proves the parts
# together run each exactly once.
SELFTEST_PREFIX = 'selftest: '
SELFTEST_PLAYS = (
    (SELFTEST_PREFIX + '%s without the lock' % PLANT_GAME, st_no_lock, False),
    (SELFTEST_PREFIX + 'angle-ace with a bare show()', st_bare_show, False),
    (SELFTEST_PREFIX + '%s pause as it is' % PAUSE_GAME, lambda g: pause_play(g), False),
    (SELFTEST_PREFIX + '%s pause, wrong path on a timer' % PAUSE_GAME, lambda g: pause_play(g, 0), False),
    (SELFTEST_PREFIX + '%s pause, a self-advancing Next' % PAUSE_GAME, lambda g: pause_play(g, 1), False),
    (SELFTEST_PREFIX + '%s over the dead network' % KATEX_GAME, st_network_clean, True),
    (SELFTEST_PREFIX + '%s with the old KaTeX route' % KATEX_GAME, st_network_old, True),
)
SELFTEST_IDS = [u for u, _, _ in SELFTEST_PLAYS]


def run_selftest_play(uid, games):
    """[error] from one self-test play, over the dead network (set up here and restored after)."""
    global NETWORK, LOAD_MS
    _, play, own = next(p for p in SELFTEST_PLAYS if p[0] == uid)
    real_network, real_load = NETWORK, LOAD_MS
    real_taps = dict(TAP_ANSWERS)           # a plant's tap-through is no game's count (the near-the-bound note)
    NETWORK = dead_under(real_network)
    del WAITING[:]
    try:
        errs = play(games)
        if WAITING and not own:
            errs.append('%s left %d request(s) for the network (dead in the self-test), e.g. %s'
                        % (uid, len(WAITING), WAITING[0]))
    except Exception as e:      # a crash is a failure, never a pass
        errs = ['%s: driver error: %s' % (uid, str(e)[:160])]
    finally:
        NETWORK, LOAD_MS = real_network, real_load
        del WAITING[:]
        TAP_ANSWERS.clear()
        TAP_ANSWERS.update(real_taps)
    return errs


def play_units(judged):
    """The play parts' work units, in run order: one per judged game ("game: <slug>"), then each self-test play."""
    return [unit_id(s) for s, _ in judged] + list(SELFTEST_IDS)


def selftest_unit_faults(parts):
    """[fault] unless the self-test units across the dealt parts are exactly the plays (SELFTEST_IDS): none dropped,
    none doubled, none unknown."""
    got = [u for p in parts for u in p if u.startswith(SELFTEST_PREFIX)]
    out = ['self-test unit %r is in no part (dropped)' % u for u in SELFTEST_IDS if u not in got]
    out += ['self-test unit %r is in %d parts (doubled)' % (u, got.count(u)) for u in SELFTEST_IDS if got.count(u) > 1]
    out += ['self-test unit %r is no play of the self-test' % u for u in sorted(set(got) - set(SELFTEST_IDS))]
    return out


def pack_parts():
    """The play parts' count in scripts/ci-pack.json ("shards"), or None."""
    try:
        import json
        with open(os.path.join(HERE, 'ci-pack.json'), encoding='utf-8') as f:
            return json.load(f)['shards'][os.path.basename(__file__)]['parts']
    except (OSError, ValueError, KeyError, TypeError):
        return None


def selftest_unit_faults_proof(games):
    """[error]: dealt with ci_shards.deal and the committed times into the pack's parts (and 1 to 12), the self-test
    units are exactly the plays; a deal that drops one, doubles one or adds an unknown one is caught."""
    errs = []
    units = play_units([(s, l) for s, l in games if s not in NOT_YET])
    times = ci_shards.unit_times(__file__)
    ks = sorted({k for k in range(1, 13)} | ({pack_parts()} - {None}))
    for k in ks:
        bad = selftest_unit_faults(ci_shards.deal(units, k, times))
        if bad:
            errs.append('dealt into %d parts: %s' % (k, '; '.join(bad)))
    parts = ci_shards.deal(units, pack_parts() or 8, times)
    dropped = [[u for u in p if u != SELFTEST_IDS[0]] for p in parts]
    doubled = [list(p) for p in parts]
    doubled[next((n for n, p in enumerate(parts) if SELFTEST_IDS[-1] not in p), 0)].append(SELFTEST_IDS[-1])
    unknown = [parts[0] + [SELFTEST_PREFIX + 'not a play']] + parts[1:]
    for name, planted in (('dropped', dropped), ('doubled', doubled), ('unknown', unknown)):
        if not selftest_unit_faults(planted):
            errs.append('a deal with a self-test unit %s passed selftest_unit_faults()' % name)
    if not errs:
        print('  self-test: the %d self-test plays are each in exactly one of the parts (the pack\'s %s, and 1 to 12); '
              'a dropped, doubled or unknown unit planted: CAUGHT' % (len(SELFTEST_IDS), pack_parts()))
    return errs


def main():
    global CHECK_SITE, VERBOSE, SEED
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', action='append', help='only this game (repeatable)')
    ap.add_argument('--against', help='play this file as the (single) --game page')
    ap.add_argument('--not-yet', action='store_true', help='play the NOT_YET games too (reported only)')
    ap.add_argument('--static', action='store_true', help='static rules only, no browser')
    bc.shard_args(ap)       # --shard i/k: play only part i of k of the judged games (CI); --list-units
    ap.add_argument('--selftest', action='store_true', help='a planted failing game off the cloud list is caught')
    ap.add_argument('--seed', type=int, default=SEED, help="seeds every page's Math.random (default %d)" % SEED)
    ap.add_argument('-v', '--verbose', action='store_true')
    args = ap.parse_args()
    VERBOSE = args.verbose
    SEED = args.seed
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    CHECK_SITE = load_check_site()
    games = roster_games()
    if args.selftest:
        errs = selftest(games, plays=not args.static)
        print('FAILED' if errs else 'PASS')
        return 1 if errs else 0
    slugs = {s for s, _ in games}
    fails = []
    try:
        claimed = cloud_remaining()
    except ValueError as e:
        fails.append(str(e))
        claimed = set()
    remaining = exempt(claimed, unlisted_games())     # what the list exempts: its unlisted games only
    for s in sorted(NOT_YET - NOT_YET_AT_START):
        fails.append('%s: on NOT_YET but not in NOT_YET_AT_START (a new game is migrated from the start)' % s)
    for s in sorted(NOT_YET - slugs):
        fails.append('%s: on NOT_YET but not a roster game that records question_answered' % s)
    for s in sorted(set(WRONG_PAUSE_UNCHECKED) - WRONG_PAUSE_UNCHECKED_AT_START):
        fails.append('%s: on WRONG_PAUSE_UNCHECKED but not on WRONG_PAUSE_UNCHECKED_AT_START (the list only shrinks)' % s)
    for s in sorted(WRONG_PAUSE_UNCHECKED_AT_START - slugs):
        fails.append('%s: on WRONG_PAUSE_UNCHECKED_AT_START but not a roster game that records question_answered' % s)
    for s in sorted(set(WRONG_PAUSE_KNOWN_FAIL) - WRONG_PAUSE_KNOWN_FAIL_AT_START):
        fails.append('%s: on WRONG_PAUSE_KNOWN_FAIL but not on WRONG_PAUSE_KNOWN_FAIL_AT_START (the list only shrinks)' % s)
    pause_lists = (('OWN_NEXT', OWN_NEXT), ('WRONG_PAUSE_UNCHECKED', WRONG_PAUSE_UNCHECKED),
                   ('WRONG_PAUSE_EXEMPT', WRONG_PAUSE_EXEMPT), ('WRONG_PAUSE_KNOWN_FAIL', WRONG_PAUSE_KNOWN_FAIL))
    for name, d in pause_lists:
        for s in sorted(set(d) - slugs):
            fails.append('%s: on %s but not a roster game that records question_answered' % (s, name))
        for s in sorted(k for k, v in d.items() if not (isinstance(v, str) and v.strip())):
            fails.append('%s: on %s with no reason' % (s, name))
    for i, (a, da) in enumerate(pause_lists):
        for b, db in pause_lists[i + 1:]:
            for s in sorted(set(da) & set(db)):
                fails.append('%s: on both %s and %s (one list each)' % (s, a, b))
    page = {s: open(os.path.join(ROOT, 'games', s, 'index.html'), encoding='utf-8').read() for s, _ in games}
    # Adopted: on NOT_YET, but the page loads the lock (the cloud lane migrates its own games). Judged in full.
    adopted = {s for s in NOT_YET & slugs if INCLUDE.search(page[s])}
    judged = [(s, l) for s, l in games if s not in NOT_YET or s in adopted]
    sf, reported = static_results(judged, page, remaining, args.game, args.against)
    fails += sf
    to_play = [(s, l) for s, l in judged if not args.game or s in args.game]
    # One work unit per game (contract SHARD) and one per self-test play (ANSWER-LOCK-SELFTEST-SPLIT): a --shard run
    # plays its slice of them, the games first. A run without --shard plays the games only (--selftest plays the rest).
    shard = bc.Shard(__file__, args, concurrency=WORKERS)
    mine = set(shard.pick(play_units(to_play) if not (args.game or args.against) else [unit_id(s) for s, _ in to_play]))
    st_mine = [u for u in SELFTEST_IDS if u in mine] if args.shard and not args.static else []
    if args.shard:
        to_play = [(s, l) for s, l in to_play if unit_id(s) in mine]
        # A part plays games only (contract ANSWER-LOCK-STATIC, 22 Oct 2026): the static rules, NOT_YET and the cloud
        # list are reported once, by the line run without --shard ("Answer lock, static rules and self-test").
        fails, reported = [], []
    if args.not_yet:
        to_play += [(s, l) for s, l in games if s in NOT_YET - adopted and (not args.game or s in args.game)]
    if args.game and args.against and len(args.game) == 1:
        to_play = [(s, l) for s, l in games if s in args.game]
    print('Answer lock (canon 7.6.0): %d roster games record question_answered; %d migrated, %d adopted by the '
          'cloud lane, %d on NOT_YET; the cloud lane\'s remaining list: %s'
          % (len(games), len(slugs - NOT_YET), len(adopted), len(NOT_YET & slugs - adopted),
             ' '.join(sorted(claimed)) or '(empty)') + '; seed %d' % SEED)
    if claimed - remaining:
        print('  note: claimed by the cloud lane but listed, so judged as unclaimed (a process lock only, canon 7.8.2): %s'
              % ', '.join(sorted(claimed - remaining)))
    if not args.static and to_play:
        # Each unit is timed around its own game's play; a NOT_YET game played with --not-yet is no unit.
        results = asyncio.run(play_all(to_play, args.against, lambda s: (
            shard.unit(unit_id(s)) if unit_id(s) in mine else contextlib.nullcontext())))
        for s, _ in to_play:
            res = results.get(s, ['not played'])
            hard = args.against or (s not in NOT_YET or s in adopted) and counts(s, remaining)
            tag = 'PASS' if not res else ('FAIL' if hard else ('REPORTED' if s in adopted else 'NOT_YET'))
            print('  %-8s %s%s' % (tag, s, ('' if not res else ': ' + '; '.join(res))))
            if res and hard:
                fails += ['%s: %s' % (s, r) for r in res]
            elif res and s in adopted:
                reported += ['%s: %s' % (s, r) for r in res]
    if st_mine:
        # The self-test's plays, one after another (each changes the module's network and lock state for its play),
        # each timed at its wall time: they do not share the line with WORKERS games.
        st_shard = bc.Shard(__file__, concurrency=1)
        for uid in st_mine:
            with st_shard.unit(uid):
                errs = run_selftest_play(uid, games)
            print('  %-8s %s%s' % ('FAIL' if errs else 'PASS', uid, ('' if not errs else ': ' + '; '.join(errs))))
            fails += ['self-test: %s' % e for e in errs]
    for s in sorted(adopted):
        print('  note: %s loads answer-lock.js and is on NOT_YET: %s' % (s, (
            'on the cloud lane\'s list, so its failures are reported, not failed' if s in remaining else
            'off the cloud lane\'s list, so it is judged in full; the home lane adds it to MIGRATED once it passes')))
    for r in reported:
        print('  REPORTED (on the cloud lane\'s list) ' + r)
    for slug in sorted(SCREEN_REPORTED):
        print('  REPORTED (SCREEN_NOT_YET, PLAY-AGAIN-SCREEN batch 2) %s: %s' % (slug, SCREEN_REPORTED[slug][:120]))
    if SWALLOWED:
        print('  note: a tap landed in a fresh window and was made again once it closed: %s' % ', '.join(sorted(SWALLOWED)))
    for slug in sorted(PAUSE_REPORTED):
        name, why = pause_list(slug)
        print('  REPORTED (%s, %s) %s: %s' % (name, why, slug, PAUSE_REPORTED[slug][:120]))
        if name == 'WRONG_PAUSE_KNOWN_FAIL' and PAUSE_REPORTED[slug] == 'passes':
            print('  note: %s now passes the pause: take it off WRONG_PAUSE_KNOWN_FAIL' % slug)
    near = sorted((n, g) for g, n in TAP_ANSWERS.items() if n > OVERRUN_ANSWERS // 2)
    if near:
        print('  note: tap-through answers past half the overrun bound (%d): %s'
              % (OVERRUN_ANSWERS, ', '.join('%s %d' % (g, n) for n, g in reversed(near))))
    if AUTO_ADVANCE:
        print('  note: no Next after a wrong answer (the game moves on by itself; canon 7.6 asks for Next): %s'
              % ', '.join(sorted(AUTO_ADVANCE)))
    if NOT_YET & slugs - adopted:
        print('  NOT_YET (%d): %s' % (len(NOT_YET & slugs - adopted), ', '.join(sorted(NOT_YET & slugs - adopted))))
    for f in fails:
        print('FAIL  ' + f)
    print('FAILED' if fails else 'PASS')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
