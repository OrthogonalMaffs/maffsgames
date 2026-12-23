#!/usr/bin/env python3
# ci-shards: Lend Me a Fiver? (every item of all 17 stages regenerated and recomputed from the bead model: 72 Reception, 131 Year 1, 140 Year 2; a run of 5 played in every stage, right and wrong, the beads set by real taps, the stars, events and spoken lines counted; large text without a voice; the layers clear of every tap target; planted faults caught) | --selftest | 2
# ci-deps: games/lend-me-a-fiver/ tools/lend-me-a-fiver/ tools/voice/ schools/assets/rekenrek.js schools/assets/rekenrek.css schools/assets/speak.js
r"""Independent verification for Lend Me a Fiver? (games/lend-me-a-fiver/), contract LEND-ME-A-FIVER, 16 Dec 2026.

WHAT THIS DOES NOT TRUST
-------------------------------------------------------------------------------
The bank is made by tools/lend-me-a-fiver/bank.py. This script never takes its numbers from that file:

  Bank      bank.py's output regenerated and compared byte for byte with games/lend-me-a-fiver/bank.json. The counts
            (Reception 72, Year 1 131, Year 2 140, by stage as the contract lists them); each stage's set of items is
            the complete set, built here from scratch (R1 n 1..10; R2 w 2..5 and h 1..w; R3 n 1..5 and the 10 splits;
            R4 one more n 1..9, one less n 2..10; R5 a 1..5; R6 n 1..10; Y1S1 n 6..9, 11..19; Y1S2 p 0..10; Y1S3 w 6..10
            and h 1..w; Y1S4 n 1..20; Y1S5 two more n 1..18, two less n 3..20; Y1S6 even w 4, 6, 8, 10 twice and odd w
            5, 7, 9; Y2S1 p 0..10; Y2S2 p 0..20; Y2S3-5 a, b 2..9 with a + b at least 11). Every item's answer, arrangement
            and spoken line recomputed from a model of the beads (rows of ten, pushed to the left): the number asked for
            read from the spoken question, never from a field; every hidden count within the whole; every bond sums to 10
            or 20; every bridging item crosses 10 with the stated parts; every pairs(n) odd or even right.
  Play      every stage in a run of 5, once all right and once alternately wrong, through the page's own controls: the
            beads set by real taps on the rekenrek (the one-push rule), the tick or the numeral or the picture button
            pressed, Next; the rekenrek then shows the item's arrangement; the stars lit exactly for the right first
            tries; five distinct items, easiest first; no item repeated before the stage's items are used; one
            game_started, five question_answered (correct as played, attempts 1), one game_completed with the stars; the
            spoken lines (a mocked local voice): the question, then "Well done! " and the feedback after a right answer,
            the feedback alone after a wrong one; no buzzer, no red, no cross (nothing on the page names a wrong answer).
  Show me   the teacher's button lays out the arrangement, scores nothing, logs no question_answered.
  Voice     with no voice: the start screen tells the adult, the question shows in large text, the speaker shows a cross.
  Layers    1366x768 landscape and 390x844 portrait: every control a child taps sits in the lower two-thirds of the screen;
            the window and the bookshelf each shown only where they overlap no tap target and not the Rekencorn.

The self-test plants three faults (a wrong bond, a bridging item that does not cross 10, a miscounted star); each must be
caught.

    python scripts/verify-lend-me-a-fiver.py [--selftest] [--verbose]
"""
import argparse
import importlib.util
import json
import math
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402
import contextlib  # noqa: E402

SLUG = 'lend-me-a-fiver'
GAME = os.path.join(ROOT, 'games', SLUG, 'index.html')
BANK = os.path.join(ROOT, 'games', SLUG, 'bank.json')
GEN = os.path.join(ROOT, 'tools', SLUG, 'bank.py')
COUNTS = {'reception': 72, 'year1': 131, 'year2': 140}
STAGES = {'reception': ['r1', 'r2', 'r3', 'r4', 'r5', 'r6'], 'year1': ['y1s1', 'y1s2', 'y1s3', 'y1s4', 'y1s5', 'y1s6'],
          'year2': ['y2s1', 'y2s2', 'y2s3', 'y2s4', 'y2s5']}
STAGE_COUNTS = {'r1': 10, 'r2': 14, 'r3': 15, 'r4': 18, 'r5': 5, 'r6': 10, 'y1s1': 13, 'y1s2': 11, 'y1s3': 40, 'y1s4': 20,
                'y1s5': 36, 'y1s6': 11, 'y2s1': 11, 'y2s2': 21, 'y2s3': 36, 'y2s4': 36, 'y2s5': 36}


# ---------------------------------------------------------------- the model of the beads
def split(n):
    """n beads on rows of ten, the top row filled first."""
    return [min(n, 10), max(n - 10, 0)]


def nums(text):
    return [int(x) for x in re.findall(r'\d+', text)]


def stage_keys():
    """{stage: set of keys}: each stage's complete set, built here from the contract's wording."""
    k = {}
    k['r1'] = {(n,) for n in range(1, 11)}
    k['r2'] = {(w, h) for w in range(2, 6) for h in range(1, w + 1)}
    k['r3'] = {(n, n, 0) for n in range(1, 6)} | {(n, a, n - a) for n in range(2, 6) for a in range(1, n)}
    k['r4'] = {('more', n) for n in range(1, 10)} | {('less', n) for n in range(2, 11)}
    k['r5'] = {(a,) for a in range(1, 6)}
    k['r6'] = {(n,) for n in range(1, 11)}
    k['y1s1'] = {(n,) for n in list(range(6, 10)) + list(range(11, 20))}
    k['y1s2'] = {(p,) for p in range(0, 11)}
    k['y1s3'] = {(w, h) for w in range(6, 11) for h in range(1, w + 1)}
    k['y1s4'] = {(n,) for n in range(1, 21)}
    k['y1s5'] = {('more', n) for n in range(1, 19)} | {('less', n) for n in range(3, 21)}
    k['y1s6'] = {('even', w) for w in (4, 6, 8, 10)} | {('odd', w) for w in (4, 6, 8, 10)} | {('mixed', w) for w in (5, 7, 9)}
    k['y2s1'] = {(p,) for p in range(0, 11)}
    k['y2s2'] = {(p,) for p in range(0, 21)}
    pairs = {(a, b) for a in range(2, 10) for b in range(2, 10) if a + b >= 11}
    k['y2s3'] = pairs
    k['y2s4'] = {(a + b, b) for a, b in pairs}
    k['y2s5'] = {(a, a + b) for a, b in pairs}
    return k


def want(it):
    """(key, faults): the item's key as the model reads it from the spoken question, and every disagreement."""
    f = []
    m, s, n = it['mode'], it['say'], nums(it['say'])

    def need(cond, text):
        if not cond:
            f.append('%s: %s' % (it['id'], text))

    def is_ans(v):
        need(it['answer'] == v, 'answer %r, the model says %r' % (it['answer'], v))

    def arr(a, b=None):
        need(it['start'] == [a, 0 if b is None else b], 'start %r, want %r' % (it['start'], [a, 0 if b is None else b]))
    key = None
    kind = it['kind']
    if kind == 'show':
        key = (n[0],)
        need(it['mark'] == {'total': n[0], 'topFull': n[0] > 10}, 'mark %r' % it['mark'])
        need(it['show'] == split(n[0]), 'shows %r' % it['show'])
        need(it['rows'] == (2 if n[0] > 10 else 1), 'rows %d' % it['rows'])
        if m == 'y1s1':
            need(it['fb'] == ('%d is five and %d more.' % (n[0], n[0] - 5) if n[0] < 10 else '%d is ten and %d more.' % (n[0], n[0] - 10)), 'line %r' % it['fb'])
        else:
            need(it['fb'] == "That's %d." % n[0], 'line %r' % it['fb'])
        need(s == 'Show me %d.' % n[0], 'question %r' % s)
    elif kind == 'hidden':
        w = n[0]
        h = it['cover'][2] - it['cover'][1] + 1
        key = (w, h)
        need(s == 'Here are %d. How many are hiding?' % w, 'question %r' % s)
        arr(w)
        need(it['cover'] == [0, w - h + 1, w] and 1 <= h <= w, 'cloth %r over %d' % (it['cover'], w))
        is_ans(h)
        need(it['track'] == (5 if m == 'r2' else 10) and w <= it['track'], 'track %r' % it['track'])
        need(it['fb'] == "That's %d." % h, 'line %r' % it['fb'])
    elif kind == 'subitise':
        a, b = it['start']
        total = a + b
        key = (total, a, b)
        need(it['flash'] and s == 'How many?' and it['track'] == 5, 'flash, question or track')
        need(1 <= total <= 5 and (it['rows'] == 1 and b == 0 or it['rows'] == 2 and a >= 1 and b >= 1), 'split %r' % it['start'])
        is_ans(total)
        need(it['fb'] == "That's %d." % total, 'line %r' % it['fb'])
    elif kind in ('more', 'less'):
        d = 1 if kind == 'more' else -1
        key = (kind, n[0])
        need(s == 'Show me one %s than %d.' % ('more' if d > 0 else 'less', n[0]), 'question %r' % s)
        t = n[0] + d
        need(1 <= t <= 10 and it['mark'] == {'total': t, 'topFull': False} and it['show'] == [t, 0], 'target %r' % it['mark'])
        need(it['fb'] == "That's %d." % t, 'line %r' % it['fb'])
    elif kind == 'double':
        a = n[0] if n else 0
        a = it['start'][0]
        key = (a,)
        need(it['start'] == [a, a] and s == 'How many altogether?', 'start %r' % it['start'])
        is_ans(2 * a)
        need(it['track'] == 10 and it['fb'] == '%d and %d make %d.' % (a, a, 2 * a), 'track or line')
    elif kind == 'oddeven':
        nn = n[0]
        key = (nn,)
        need(s == 'Is %d odd or even?' % nn, 'question %r' % s)
        need(it['start'] == [(nn + 1) // 2, nn // 2] and it['show'] == it['start'], 'pairs(%d) is %r, not %r' % (nn, [(nn + 1) // 2, nn // 2], it['start']))
        is_ans('even' if nn % 2 == 0 else 'odd')
        need(it['fb'] == ('%d is even: every bead has a partner.' if nn % 2 == 0 else '%d is odd: one bead is on its own.') % nn, 'line %r' % it['fb'])
    elif kind == 'maketen':
        p = n[0]
        key = (p,)
        need(s == '%d and what make 10?' % p and it['start'] == [p, 0], 'question or start')
        is_ans(10 - p)
        need(it['mark'] == {'total': 10, 'topFull': False} and it['show'] == [10, 0] and it['track'] == 10, 'mark or track')
        need(it['fb'] == '%d and %d make 10.' % (p, 10 - p), 'line %r' % it['fb'])
    elif kind in ('more2', 'less2'):
        d = 2 if kind == 'more2' else -2
        key = (kind[:4], n[0])
        need(s == 'Show me two %s than %d.' % ('more' if d > 0 else 'less', n[0]), 'question %r' % s)
        t = n[0] + d
        need(1 <= t <= 20 and it['mark'] == {'total': t, 'topFull': False} and it['show'] == split(t), 'target %r' % it['mark'])
        need(it['fb'] == "That's %d." % t, 'line %r' % it['fb'])
    elif kind == 'parts':
        w = n[0]
        part = it['mark']['parts']
        key = (part, w)
        word = {'even': 'two even parts', 'odd': 'two odd parts', 'mixed': 'an odd part and an even part'}[part]
        need(s == 'Make %d with %s.' % (w, word), 'question %r' % s)
        a, b = it['show']
        ok = a >= 1 and b >= 1 and a + b == w and ((a % 2, b % 2) == ((0, 0) if part == 'even' else (1, 1) if part == 'odd' else (a % 2, 1 - a % 2)))
        need(ok, 'the arrangement %r is not %s of %d' % (it['show'], word, w))
        need(it['mark'] == {'parts': part, 'total': w}, 'mark %r' % it['mark'])
    elif kind == 'bond':
        t = 10 if m == 'y2s1' else 20
        p = n[0]
        key = (p,)
        need(s == '%d and what make %d?' % (p, t) and n[1] == t, 'question %r' % s)
        need(it['start'] == split(p) and it['show'] == split(t), 'start or show')
        is_ans(t - p)
        need(it['track'] == t and 0 <= p <= t and p + it['answer'] == t, 'sum or track')
        need(it['fb'] == '%d and %d make %d.' % (p, t - p, t), 'line %r' % it['fb'])
    elif kind == 'bridge':
        a, b = n[0], n[1]
        c, k = a + b, 10 - a
        key = (a, b)
        need(s == '%d add %d.' % (a, b) and 2 <= a <= 9 and 2 <= b <= 9 and c >= 11 and a < 10 < c, 'not a bridge through ten: %d + %d' % (a, b))
        need(it['start'] == [a, 0] and it['mark'] == {'top': 10, 'bottom': c - 10} and it['show'] == split(c), 'beads')
        is_ans(c)
        need(it['track'] == 20, 'track')
        need(it['fb'] == '%d and %d: %d and %d make ten, and %d more make %d.' % (a, b, a, k, b - k, c), 'line %r' % it['fb'])
    elif kind == 'takeaway':
        c, b = n[0], n[1]
        a = c - b
        r = c - 10
        key = (c, b)
        need(s == '%d take away %d.' % (c, b) and 2 <= a <= 9 and 2 <= b <= 9 and c >= 11 and a + b == c, 'not the inverse of a bridge: %d - %d' % (c, b))
        need(it['start'] == split(c) and it['mark'] == {'top': a, 'bottom': 0} and it['show'] == [a, 0], 'beads')
        is_ans(a)
        need(it['track'] == 20, 'track')
        need(it['fb'] == '%d take away %d: take %d to get to ten, then %d more, leaves %d.' % (c, b, r, b - r, a), 'line %r' % it['fb'])
    elif kind == 'missing':
        a, c = n[0], n[1]
        b = c - a
        key = (a, c)
        need(s == '%d and what make %d?' % (a, c) and 2 <= a <= 9 and 2 <= b <= 9 and c >= 11, 'not a bridge pair: %d + ? = %d' % (a, c))
        need(it['start'] == [a, 0] and it['show'] == split(c), 'beads')
        is_ans(b)
        need(it['track'] == 20 and it['fb'] == '%d and %d make %d.' % (a, b, c), 'track or line')
    else:
        f.append('%s: unknown kind %r' % (it['id'], kind))
    return key, f


def check_bank(bank, fails, verbose=False):
    items = bank['items']
    ids = [i['id'] for i in items]
    if len(ids) != len(set(ids)):
        fails.append('bank: duplicate ids')
    for lv, n in COUNTS.items():
        got = sum(1 for i in items if i['level'] == lv)
        if got != n:
            fails.append('bank: %s has %d items, want %d' % (lv, got, n))
    keys = stage_keys()
    for st, n in STAGE_COUNTS.items():
        its = [i for i in items if i['mode'] == st]
        if len(its) != n:
            fails.append('bank: stage %s has %d items, want %d' % (st, len(its), n))
        got = set()
        for it in its:
            k, f = want(it)
            fails.extend(f)
            if k in got:
                fails.append('%s: the same item twice (%r)' % (it['id'], k))
            got.add(k)
        if got != keys[st]:
            fails.append('bank: stage %s is not the complete set (missing %s, extra %s)'
                         % (st, sorted(map(str, keys[st] - got))[:4], sorted(map(str, got - keys[st]))[:4]))
        lvl = next((l for l, ss in STAGES.items() if st in ss), None)
        if any(i['level'] != lvl for i in its):
            fails.append('bank: stage %s has an item of another level' % st)
    if verbose:
        print('  bank: %d items, every answer recomputed' % len(items))


INSTRUCTION = 'Push the beads, then press the tick.'


def check_lines(html, fails):
    """The page's LINES must be exactly Jon's lines (REKENCORN-LINES), verbatim and in order."""
    m = re.search(r'var LINES = \{(.*?)\n  \};', html, re.S)
    if not m:
        fails.append('LINES: the block is missing from the page')
        return
    # BEAD-NUDGE: the one instruction line is a named constant, verbatim. VOICE-INSTRUCTION: it is recorded like the other
    # teacher lines, so check_voice's list (tools/voice/generate.py strings()) includes it.
    ins = re.search(r"var INSTRUCTION = '(.*?)';", html)
    if not ins or ins.group(1) != INSTRUCTION:
        fails.append('INSTRUCTION is not %r (%r)' % (INSTRUCTION, ins.group(1) if ins else None))
    for key, want in (('praise', PRAISE), ('soft', SOFT), ('encourage', ENCOURAGE)):
        k = re.search(key + r': (\[.*?\n  \])', m.group(1), re.S)
        try:
            got = json.loads(k.group(1)) if k else None
        except ValueError:
            got = None
        if got != want:
            fails.append('LINES.%s is not Jon\'s lines verbatim (%r)' % (key, got if got is None else [x for x in got if x not in want][:2]))


def regenerate(fails):
    out = subprocess.run([sys.executable, '-X', 'utf8', GEN, '--print'], capture_output=True, text=True, encoding='utf-8')
    if out.returncode != 0:
        fails.append('bank.py failed: %s' % out.stderr.strip()[:200])
        return
    with open(BANK, encoding='utf-8', newline='') as fh:
        if fh.read() != out.stdout:
            fails.append('games/%s/bank.json is not tools/%s/bank.py\'s output (regenerate it)' % (SLUG, SLUG))


# Jon's lines (18 Dec 2026, REKENCORN-LINES), verbatim: the page's LINES must be exactly these, and only these are spoken in his voice.
PRAISE = ["High five! I have hooves, so it's more of a high clonk.", "Extra sparkles for that answer. Well counted!",
          "My horn just went glittery. That was brilliant.", "Five red beads. Five white beads. One clever you.",
          "That's right! I'm doing a happy hop.", "You counted that like a champion unicorn.",
          "Spot on. That's going in my sparkle jar.", "Yes! You know your fives. Fives are my favourite number.",
          "Correct! Even my tail is impressed.", "That's right! Can I borrow a fiver now? No? Fair enough.",
          "Brilliant. Give me five. Give me ten!", "You're a bead-counting superstar."]
SOFT = ["Nearly! Let's count the beads together.", "Not quite. Count the red beads first.", "Let's look again. Five red, then count on.",
        "Close! Find the five, then count the rest.", "That's OK. I once counted my own hooves by mistake.", "Not this time. The beads will help us."]
ENCOURAGE = ["Ready? Let's count some beads.", "Here comes another one. You've got this.",
             "Take your time. Unicorns are never in a hurry.", "Slower but correct wins over fast and wrong, every time."]


# ---------------------------------------------------------------- the page
VOICE_INIT = """
window.__said = []; window.__utt = [];
(function () {
  var voices = [{ name: 'Test', lang: 'en-GB', localService: true }];
  Object.defineProperty(window, 'speechSynthesis', { configurable: true, value: { getVoices: function () { return voices; }, speak: function (u) { window.__said.push(u.text); window.__utt.push({ t: u.text, pitch: u.pitch, rate: u.rate }); }, cancel: function () {}, addEventListener: function () {} } });
  window.SpeechSynthesisUtterance = function (t) { this.text = t; };
})();
"""
EVENTS_INIT = "window.__ev = [];"
LABEL_JS = """() => { const s = document.querySelector('.rkbox.on svg'); return s ? s.getAttribute('aria-label') : null; }"""


def parse_label(label, rows):
    m = re.match(r'Rekenrek: top row (\d+), bottom row (\d+)', label or '')
    if m:
        return [int(m.group(1)), int(m.group(2))]
    m = re.match(r'Rekenrek: (\d+) beads', label or '')
    return [int(m.group(1)), 0] if m else None


def tap_row(page, row, cur, tgt):
    """Real taps that take a row from cur to tgt under the one-push rule (tap bead i: v = i if i > v else i - 1)."""
    if cur == tgt:
        return
    bead = tgt if tgt > cur else tgt + 1
    page.locator('.rkbox.on .mrk-hit[data-row="%d"][data-bead="%d"]' % (row, bead)).first.click(force=True)


def set_beads(page, it, top, bottom):
    cur = parse_label(page.evaluate(LABEL_JS), it['rows']) or [0, 0]
    tap_row(page, 0, cur[0], top)
    if it['rows'] == 2:
        tap_row(page, 1, cur[1], bottom)


def target_for(m, right):
    if 'parts' in m:
        if right:
            a = 2 if m['parts'] == 'even' else 1
            return [a, m['total'] - a]
        return [0, m['total']]
    if 'top' in m:
        return [m['top'], m['bottom']] if right else [1 if m['top'] == 0 else m['top'] - 1, m['bottom']]
    tot = m['total'] if right else (2 if m['total'] == 1 else m['total'] - 1)
    return split(tot)


# A stand-in for the audio element: notes what was asked for and finishes at once. __refuse names a file to fail.
AUDIO_INIT = """
window.__played = []; window.__refuse = null; window.__hold = false; window.__audioEnd = null; window.__lost = false;
window.Audio = function () {
  var a = this;
  a.pause = function () {};
  a.play = function () {
    a.duration = window.__dur || 2;
    var f = a.src.split('/').pop();
    if (f === window.__refuse) return Promise.reject(new Error('refused'));
    window.__played.push(f);
    if (a.onloadedmetadata) setTimeout(a.onloadedmetadata, 0);
    if (window.__lost) return Promise.resolve();   // a clip whose ended event never comes (NUDGE-PHONE)
    if (window.__hold) { window.__audioEnd = function () { if (a.onended) a.onended(); }; return Promise.resolve(); }
    setTimeout(function () { if (a.onended) a.onended(); }, 0);
    return Promise.resolve();
  };
};
"""


def voice_generator():
    spec = importlib.util.spec_from_file_location('voice_generate', os.path.join(ROOT, 'tools', 'voice', 'generate.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_voice(fails, manifest=None):
    """VOICE-FILES: every line the game can speak has its recording, under the right name, and nothing is left over."""
    gen = voice_generator()
    folder = os.path.join(ROOT, 'games', SLUG, 'voice')
    if manifest is None:
        with open(os.path.join(folder, 'index.json'), encoding='utf-8') as fh:
            manifest = json.load(fh)
    want = {}
    for mood, text in gen.strings():
        want.setdefault(mood, {})[text] = gen.file_name(mood, text)
    for mood, rows in want.items():
        got = manifest.get('files', {}).get(mood, {})
        missing = [x for x in rows if x not in got]
        stale = [x for x in rows if x in got and got[x] != rows[x]]
        extra = [x for x in got if x not in rows]
        if missing or stale or extra:
            fails.append('voice %s: %d missing, %d out of date, %d not spoken by the game (first: %r); run '
                         'tools/voice/generate.py' % (mood, len(missing), len(stale), len(extra), (missing + stale + extra)[0]))
    noted = {}
    for (mood, text), (_, note) in gen.EARLIER.items():
        noted.setdefault(mood, {})[text] = note
    if manifest.get('earlier', {}) != noted:
        fails.append('voice: the manifest does not record which files came from an earlier prompt')
    named = {f for rows in manifest.get('files', {}).values() for f in rows.values()}
    there = {n for n in os.listdir(folder) if n != 'index.json'}
    if there - named:
        fails.append('voice: %d files the manifest does not name (%s)' % (len(there - named), sorted(there - named)[0]))
    empty = [n for n in sorted(named) if n not in there or os.path.getsize(os.path.join(folder, n)) < 1000]
    if empty:
        fails.append('voice: %d recordings missing or empty (%s)' % (len(empty), empty[0]))


def recorded(base, bank, fails):
    """With recordings: they are played in order, a failed one falls back to the device voice, and no note shows."""
    from playwright.sync_api import sync_playwright
    gen = voice_generator()
    f = gen.file_name
    by_id = {i['id']: i for i in bank['items']}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx, page, errors = new_page(browser, base, 1366, 768, voice=False, recordings=True)
        page.wait_for_function("MaffsSpeak.available()", timeout=8000)
        if not page.evaluate("document.getElementById('voiceNote').hidden"):
            fails.append('recordings, no device voice: the start screen still says it cannot read aloud')
        page.evaluate("LMF.ui.start('y2s5')")
        page.wait_for_function("LMF.ui.ready()", timeout=8000)
        it = by_id[page.evaluate("LMF.ui.state().id")]
        page.wait_for_function("window.__played.length >= 2", timeout=4000)
        got = page.evaluate("window.__played")
        if got[0] not in {f('encourage', x) for x in ENCOURAGE} or got[1] != f('teacher', it['say']):
            fails.append('recordings: a run must open with an encourage line then the question, played %r' % got[:2])
        page.evaluate("window.__played = []")
        page.wait_for_timeout(700)
        page.wait_for_selector('#track:not([hidden]) .num', timeout=6000)
        settle(page)
        page.click('#track .num[data-val="%d"]' % it['answer'])
        page.wait_for_function("window.__played.length >= 3", timeout=4000)
        got = page.evaluate("window.__played")
        if got[:2] != [f('teacher', 'Well done!'), f('teacher', it['fb'])] or got[2] not in {f('praise', x) for x in PRAISE}:
            fails.append('recordings: after a right answer want "Well done!", the explanation, a praise line; played %r' % got)
        ctx.close()
        ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, recordings=True)
        page.wait_for_function("MaffsSpeak.available()", timeout=8000)
        page.evaluate("window.__said = []; window.__refuse = %s" % json.dumps(f('teacher', 'Show me 1.')))
        page.evaluate("MaffsSpeak.say('Show me 1.', {mood: 'teacher'})")
        page.wait_for_timeout(300)
        if page.evaluate("window.__said") != ['Show me 1.']:
            fails.append('recordings: a file that will not play was not said by the device voice')
        ctx.close()
        browser.close()


# A voice whose utterances end only when the test says so (window.__endAll), and never for a line cancelled first. It reports
# speaking while a line is waiting to end, as a real engine does. With window.__early set it reports each line's end at once,
# while it is still being said (the engine fault BEAD-NUDGE-TIMING is about).
ENDING_INIT = """
(function () {
  var s = window.speechSynthesis, sp = s.speak; window.__pend = []; window.__early = false;
  s.speak = function (u) { sp.call(s, u); window.__pend.push(u); if (window.__early) setTimeout(function () { if (u.onend) u.onend(); }, 0); };
  s.cancel = function () { window.__pend = []; };
  Object.defineProperty(s, 'speaking', { get: function () { return window.__pend.length > 0; } });
  Object.defineProperty(s, 'pending', { get: function () { return false; } });
  window.__endAll = function () { var p = window.__pend; window.__pend = []; p.forEach(function (u) { if (u.onend) u.onend(); }); };
})();
"""


def new_page(browser, base, vw, vh, voice=True, route=None, html=None, recordings=False, ending=False, touch=False, clock=False, stuck=False):
    ctx = browser.new_context(viewport={'width': vw, 'height': vh}, has_touch=touch)
    ctx.route(lambda url: not url.startswith(base), lambda r: r.abort())
    if recordings:
        ctx.add_init_script(AUDIO_INIT)
    else:   # the device-voice checks: the recordings are kept away
        ctx.route(re.compile(r'/games/%s/voice/' % SLUG), lambda r: r.abort())
    if html is not None:
        ctx.route(re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG), lambda r: r.fulfill(status=200, content_type='text/html; charset=utf-8', body=html))
    if route:
        route(ctx)
    ctx.route(lambda url: bc.is_font_cdn(url), bc.serve_real_font)
    ctx.add_init_script(EVENTS_INIT)
    ctx.add_init_script(VOICE_INIT if voice else VOICE_INIT.replace("localService: true", "localService: false"))
    if ending:
        # stuck: the engine's own speaking flag stays true for ever, as Chrome on Android leaves it (NUDGE-PHONE)
        ctx.add_init_script(ENDING_INIT.replace("return window.__pend.length > 0;", "return true;") if stuck else ENDING_INIT)
    page = ctx.new_page()
    if clock:
        page.clock.install()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
    page.wait_for_function('window.LMF && LMF.bank', timeout=8000)
    page.evaluate("window.mfg = (n, p) => window.__ev.push([n, p])")
    return ctx, page, errors


RING_JS = """() => { const svg = document.querySelector('.rkbox.on svg.mrk'); if (!svg) return null;
  return [...svg.querySelectorAll('.mrk-bead')].map((g, i) => g.querySelector('.lmf-ring') ? [Math.floor(i / 10), i % 10 + 1] : null).filter(Boolean); }"""

ENC_STATE = {'last': None}


def settle(page):
    page.wait_for_timeout(340)   # MaffsLock.fresh: input just after a question or step renders is ignored for 300 ms


def play_run(page, bank_by_id, stage, mode, fails, said_check=True):
    """One run of 5 in `stage`; mode 'right' or 'alt' (wrong, right, wrong ...). Returns the ids played."""
    page.evaluate("window.__ev = []; window.__said = []; window.__utt = []")
    page.evaluate("LMF.ui.start(%s)" % json.dumps(stage))
    ids, expect = [], []
    for q in range(5):
        page.wait_for_function("LMF.ui.ready() || LMF.ui.state().qi >= 5", timeout=8000)
        if q == 0:
            pass
        sid = page.evaluate("LMF.ui.state().id")
        it = bank_by_id[sid]
        ids.append(sid)
        right = mode == 'right' or q % 2 == 1
        said0 = len(page.evaluate("window.__said"))
        page.wait_for_function("window.__said.length >= 1", timeout=3000)
        if it['mark']:
            settle(page)
            t = target_for(it['mark'], right)
            set_beads(page, it, t[0], t[1])
            page.click('#tickBtn')
            if right and page.evaluate("LMF.ui.state().qDone") and it['track'] and it['kind'] != 'maketen':
                fails.append('%s: the right arrangement %r was marked wrong (the rekenrek read %r)' % (sid, t, parse_label(page.evaluate(LABEL_JS), it['rows'])))
                return ids
        # Make 10 is answered whole by the beads and the tick (BEAD-NUDGE): the number track is the other route, tested in nudge_checks
        if (it['track'] or it['kind'] == 'oddeven') and ((not it['mark']) or (right and it['kind'] != 'maketen')):
            try:
                page.wait_for_function("document.querySelector('#track:not([hidden]) .num, #oe:not([hidden]) button')", timeout=6000)
            except Exception:
                fails.append('%s (%s): the answer buttons never opened (state %r, kind %s)' % (sid, 'right' if right else 'wrong', page.evaluate("LMF.ui.state()"), it['kind']))
                return ids
            settle(page)
            if it['kind'] == 'oddeven':
                pick = it['answer'] if right else ('odd' if it['answer'] == 'even' else 'even')
                page.click('#oe button[data-val="%s"]' % pick)
            else:
                v = it['answer'] if right else (it['answer'] + 1 if it['answer'] + 1 <= it['track'] else it['answer'] - 1)
                page.click('#track .num[data-val="%d"]' % v)
        try:
            page.wait_for_selector('#nextRow:not([hidden])', timeout=4000)
        except Exception:
            fails.append('%s (%s): Next never appeared (state %r, kind %s)' % (sid, 'right' if right else 'wrong', page.evaluate("LMF.ui.state()"), it['kind']))
            return ids
        lab = parse_label(page.evaluate(LABEL_JS), it['rows'])
        if lab != (it['show'] if it['rows'] == 2 else [it['show'][0], 0]):
            fails.append('%s (%s): after the answer the rekenrek shows %r, want %r' % (sid, 'right' if right else 'wrong', lab, it['show']))
        rings = page.evaluate(RING_JS)
        want_rings = [[it['cover'][0], b] for b in range(it['cover'][1], it['cover'][2] + 1)] if it.get('cover') else []
        if rings != want_rings:
            fails.append('%s (%s): the beads ringed on the reveal are %r, want exactly the covered ones %r' % (sid, 'right' if right else 'wrong', rings, want_rings))
        said = page.evaluate("window.__said")
        expect.append(right)
        if said_check:
            utt = page.evaluate("window.__utt")
            if len(utt) < 2:
                fails.append('%s: want the maths then a line, got %r' % (sid, said))
            else:
                maths, ln = utt[-2], utt[-1]
                want_line = ('Well done! ' if right else '') + it['fb']
                if maths['t'] != want_line:
                    fails.append('%s (%s): the Rekencorn said %r, want %r' % (sid, 'right' if right else 'wrong', maths['t'], want_line))
                if ln['t'] not in (PRAISE if right else SOFT):
                    fails.append('%s (%s): the line %r is not one of Jon\'s %s lines' % (sid, 'right' if right else 'wrong', ln['t'], 'praise' if right else 'soft'))
                if ln.get('pitch') != 1.15 or ln.get('rate') != 0.9:
                    fails.append('%s: the line %r was spoken at pitch %r rate %r, want 1.15 and 0.9' % (sid, ln['t'], ln.get('pitch'), ln.get('rate')))
                if maths.get('pitch') is not None or maths.get('rate') is not None:
                    fails.append('%s: the maths was spoken in the character voice (pitch %r)' % (sid, maths.get('pitch')))
            if q == 0:
                u0 = page.evaluate("window.__utt")
                if len(u0) < 2 or u0[0]['t'] not in ENCOURAGE or u0[0].get('pitch') != 1.15 or u0[0].get('rate') != 0.9 or u0[1]['t'] != it['say']:
                    fails.append('%s: a run must open with one encourage line (pitch 1.15, rate 0.9) then the first question, got %r' % (sid, [u['t'] for u in u0[:2]]))
                else:
                    k = ENCOURAGE.index(u0[0]['t'])
                    if ENC_STATE['last'] is not None and k != (ENC_STATE['last'] + 1) % len(ENCOURAGE):
                        fails.append('%s: the encourage lines are not in order (%d after %d)' % (sid, k, ENC_STATE['last']))
                    ENC_STATE['last'] = k
            if it['say'] not in said:
                fails.append('%s: the question %r was not spoken' % (sid, it['say']))
        st = page.evaluate("LMF.ui.state()")
        if (st['qDone'] is not True):
            fails.append('%s: not marked done after the answer' % sid)
        lit = page.evaluate("document.querySelectorAll('#stars .star:not(.off)').length")
        if lit != sum(1 for e in expect if e):
            fails.append('%s: %d stars lit after %d right answers' % (sid, lit, sum(1 for e in expect if e)))
        settle(page)
        page.click('#nextBtn')
    ev = page.evaluate("window.__ev")
    names = [e[0] for e in ev]
    if names.count('game_started') != 1 or names.count('game_completed') != 1 or names.count('question_answered') != 5:
        fails.append('%s: events %r (want 1 started, 5 answered, 1 completed)' % (stage, names))
    else:
        qa = [e[1] for e in ev if e[0] == 'question_answered']
        if [x['correct'] for x in qa] != expect or any(x.get('attempts') != 1 for x in qa):
            fails.append('%s: question_answered correct %r attempts %r, played %r' % (stage, [x['correct'] for x in qa], [x.get('attempts') for x in qa], expect))
        if [x['question_index'] for x in qa] != [1, 2, 3, 4, 5]:
            fails.append('%s: question_index %r' % (stage, [x['question_index'] for x in qa]))
        done = [e[1] for e in ev if e[0] == 'game_completed'][0]
        if done['score'] != sum(expect) or done['questions_answered'] != 5 or done['questions_correct'] != sum(expect):
            fails.append('%s: game_completed %r, played %r' % (stage, done, expect))
        for e in ev:
            if e[1].get('game_slug') != SLUG or e[1].get('mode') != stage or e[1].get('level') != next(l for l, ss in STAGES.items() if stage in ss):
                fails.append('%s: %s payload %r (slug, level or mode wrong)' % (stage, e[0], e[1]))
                break
    if len(set(ids)) != 5:
        fails.append('%s: the run repeated an item: %r' % (stage, ids))
    if [bank_by_id[i]['order'] for i in ids] != sorted(bank_by_id[i]['order'] for i in ids):
        fails.append('%s: the run is not easiest first: %r' % (stage, ids))
    stars = page.evaluate("document.querySelectorAll('#resStars .star:not(.off)').length")
    if stars != sum(expect):
        fails.append('%s: the results show %d stars, played %d right' % (stage, stars, sum(expect)))
    return ids


def play(base, bank, fails, html=None, bank_route=None, only=None, verbose=False):
    from playwright.sync_api import sync_playwright
    by_id = {i['id']: i for i in bank['items']}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        route = None
        if bank_route:
            def route(ctx):
                ctx.route(re.compile(r'/games/%s/bank\.json' % SLUG), lambda r: r.fulfill(status=200, content_type='application/json', body=bank_route))
        ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, route=route, html=html)
        for stage in sum(STAGES.values(), []):
            if only and stage not in only:
                continue
            ENC_STATE['last'] = None
            first = play_run(page, by_id, stage, 'right', fails)
            second = play_run(page, by_id, stage, 'alt', fails)
            if STAGE_COUNTS[stage] >= 10 and set(first) & set(second):
                fails.append('%s: an item came again before the stage\'s %d items were used: %r' % (stage, STAGE_COUNTS[stage], sorted(set(first) & set(second))))
            if STAGE_COUNTS[stage] == 5 and set(first) != set(second):
                fails.append('%s: the second run is not the same five (all five are used)' % stage)
            if verbose:
                print('  played %s' % stage)
            # back to the start screen for the next stage
            page.evaluate("document.getElementById('menuBtn').click()")
        if errors:
            fails.append('page errors: %s' % '; '.join(errors[:3]))
        ctx.close()
        browser.close()


def extras(base, bank, fails):
    from playwright.sync_api import sync_playwright
    by_id = {i['id']: i for i in bank['items']}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        # Show me scores nothing and logs no question
        ctx, page, errors = new_page(browser, base, 1366, 768, voice=True)
        page.evaluate("LMF.ui.start('y2s5')")
        page.wait_for_function("LMF.ui.ready()", timeout=8000)
        sid = page.evaluate("LMF.ui.state().id")
        page.wait_for_timeout(700)   # MaffsLock.screen: taps just after a screen change are ignored
        page.click('#showMe')
        page.wait_for_selector('#nextRow:not([hidden])', timeout=3000)
        it = by_id[sid]
        lab = parse_label(page.evaluate(LABEL_JS), 2)
        if lab != it['show']:
            fails.append('Show me: the rekenrek shows %r, want %r' % (lab, it['show']))
        ev = page.evaluate("window.__ev")
        if [e[0] for e in ev if e[0] == 'question_answered'] or page.evaluate("document.querySelectorAll('#stars .star:not(.off)').length"):
            fails.append('Show me: logged an answer or lit a star')
        ctx.close()
        # Show me on a hiding item rings the beads that were under the cloth, as an answer does
        ctx, page, errors = new_page(browser, base, 390, 844, voice=True)
        page.evaluate("LMF.ui.start('r2')")
        page.wait_for_function("LMF.ui.ready()", timeout=8000)
        sid = page.evaluate("LMF.ui.state().id")
        page.wait_for_timeout(700)
        page.click('#showMe')
        page.wait_for_selector('#nextRow:not([hidden])', timeout=3000)
        it = by_id[sid]
        want = [[it['cover'][0], b] for b in range(it['cover'][1], it['cover'][2] + 1)]
        got = page.evaluate(RING_JS)
        if got != want:
            fails.append('Show me (%s): the beads ringed are %r, want the covered %r' % (sid, got, want))
        settle(page)
        page.click('#nextBtn')
        page.wait_for_function("LMF.ui.ready()", timeout=8000)
        if page.evaluate(RING_JS):
            fails.append('a ring is left on the rekenrek after Next')
        ctx.close()
        # No voice: the adult is told, the question is in large text, the speaker has a cross
        ctx, page, errors = new_page(browser, base, 1366, 768, voice=False)
        if page.evaluate("document.getElementById('voiceNote').hidden"):
            fails.append('no voice: the start screen does not tell the adult')
        page.evaluate("LMF.ui.start('r1')")
        page.wait_for_function("LMF.ui.ready()", timeout=8000)
        vis = page.evaluate("(() => { const q = document.getElementById('qtext'), s = document.getElementById('speakBtn'); return [!q.hidden && q.offsetHeight > 0 && q.textContent.length > 0, s.classList.contains('mute')]; })()")
        if vis != [True, True]:
            fails.append('no voice: large question text %r / cross %r' % (vis[0], vis[1]))
        ctx.close()
        # Layers: every tap target in the lower two-thirds of the stage; window and shelf clear of the rest. On the wide screens only: on a
        # portrait phone the stage is a compact grid (LMAF-PHONE, Jon, 22 Dec 2026: tiles and speaker above the fold, no gap), checked by layout_checks.
        for vw, vh in ((1366, 768), (1920, 1080)):
            ctx, page, errors = new_page(browser, base, vw, vh, voice=True)
            for stage in ('r2', 'y2s3', 'r6'):
                page.evaluate("document.getElementById('menuBtn').click()")
                page.evaluate("LMF.ui.start(%s)" % json.dumps(stage))
                page.wait_for_function("LMF.ui.ready()", timeout=8000)
                page.wait_for_timeout(300)
                got = page.evaluate("""() => {
                  const st = document.getElementById('stage').getBoundingClientRect(), out = [];
                  const taps = [...document.querySelectorAll('#stage .mrk-hit, #stage .num, #stage .oe button, #stage .big, #stage .speak')]
                    .filter(e => e.offsetWidth > 0 && e.getBoundingClientRect().height > 0 && !e.closest('[hidden]'));
                  for (const e of taps) { const r = e.getBoundingClientRect(); if (r.height > 0 && r.top < innerHeight / 3 - 2) out.push(['high', String(e.className.baseVal || e.className), Math.round(r.top), innerHeight]); }
                  const solids = [...document.querySelectorAll('#stage .solid, #stage .solid *')].filter(e => e.offsetWidth > 0).map(e => e.getBoundingClientRect());
                  for (const id of ['win', 'shelf']) {
                    const d = document.getElementById(id); if (d.style.display === 'none' || !d.offsetWidth) continue;
                    const r = d.getBoundingClientRect();
                    for (const s of solids) if (s.width > 0 && !(r.right <= s.left || r.left >= s.right || r.bottom <= s.top || r.top >= s.bottom)) { out.push(['overlap', id]); break; }
                  }
                  const hitTop = Math.min(...[...document.querySelectorAll('#stage .rkbox.on .mrk-hit')].map(e => e.getBoundingClientRect().top));
                  if (hitTop < innerHeight / 3 - 2) out.push(['beads high', Math.round(hitTop), innerHeight]);
                  return out;
                }""")
                for g in got:
                    fails.append('layout %dx%d %s: %r' % (vw, vh, stage, g))
            ctx.close()
        browser.close()


# LMAF-PHONE (22 Dec 2026): the phone layout. Every stage of all three levels at four portrait sizes, in normal text and Aa: no two of
# the question box, the Rekencorn, the rekenrek, the answer tiles, the wooden panel, the speaker and Show me overlap (the tiles, the
# speaker and the tick or Next belong inside the panel); no text runs outside its box; no scroll sideways; the tiles are in rows of
# equal count and never leave one alone; on a screen 780 px tall or more the tiles and the speaker are above the fold. The start
# screen: no label spills over its level card and a card is no taller than its content.
LAYOUT_SIZES = ((320, 568), (360, 780), (390, 844), (768, 1024))
LAYOUT_JS = r"""() => {
  const out = [], R = e => e.getBoundingClientRect();
  const vis = e => e && e.offsetWidth > 0 && e.offsetHeight > 0 && !e.closest('[hidden]') && getComputedStyle(e).visibility !== 'hidden';
  const parts = [];
  const add = (name, e, inPanel) => { if (vis(e)) parts.push({ name: name, e: e, r: R(e), inPanel: !!inPanel }); };
  add('stars', document.getElementById('stars')); add('question box', document.getElementById('qcard'));
  add('Rekencorn', document.getElementById('corn')); add('rekenrek', document.querySelector('.rkbox.on'));
  add('Show me', document.getElementById('showMe')); add('panel', document.querySelector('.below'));
  add('speaker', document.getElementById('speakBtn'), true);
  document.querySelectorAll('#track .num').forEach(e => add('tile ' + e.textContent, e, true));
  document.querySelectorAll('#oe button').forEach(e => add('odd/even ' + e.dataset.val, e, true));
  document.querySelectorAll('.act .big').forEach(e => add('button ' + (e.id || ''), e, true));
  const hit = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1;
  for (let i = 0; i < parts.length; i++) for (let j = i + 1; j < parts.length; j++) {
    const a = parts[i], b = parts[j];
    if ((a.name === 'panel' && b.inPanel) || (b.name === 'panel' && a.inPanel)) continue;
    if (hit(a.r, b.r)) out.push(['overlap', a.name, b.name]);
  }
  const panel = parts.find(p => p.name === 'panel');
  for (const p of parts) if (p.inPanel && panel && !(p.r.left >= panel.r.left - 1 && p.r.right <= panel.r.right + 1 && p.r.top >= panel.r.top - 1 && p.r.bottom <= panel.r.bottom + 1)) out.push(['outside the panel', p.name]);
  for (const p of parts) if (p.r.left < -1 || p.r.right > innerWidth + 1) out.push(['outside the screen', p.name]);
  // the text of each box stays in it
  const text = [['#qtext', '#qcard'], ['#qpic', '#qcard'], ['#showMe', null], ['#track .num', null], ['#oe button', null], ['.act .big [aria-hidden]', '.big']];
  for (const [sel, boxSel] of text) document.querySelectorAll(sel).forEach(e => {
    if (!vis(e)) return;
    const box = boxSel ? e.closest(boxSel) : e, b = R(box), rg = document.createRange(); rg.selectNodeContents(e);
    const t = rg.getBoundingClientRect();
    if (t.width && (t.left < b.left - 0.5 || t.right > b.right + 0.5 || t.top < b.top - 0.5 || t.bottom > b.bottom + 0.5)) out.push(['text outside its box', sel, e.textContent.trim().slice(0, 20)]);
  });
  // the tiles: rows of equal count, never one alone
  const tiles = [...document.querySelectorAll('#track .num')].filter(vis);
  if (tiles.length) {
    const rows = {}; tiles.forEach(e => { const k = Math.round(R(e).top); rows[k] = (rows[k] || 0) + 1; });
    const counts = Object.keys(rows).map(Number).sort((a, b) => a - b).map(k => rows[k]);
    if (counts.length > 1 && counts[counts.length - 1] < 2) out.push(['a tile alone', counts.join('+')]);
    if (counts.slice(0, -1).some(c => c !== counts[0])) out.push(['uneven rows', counts.join('+')]);
    if (counts.length > 1 && counts[counts.length - 1] > counts[0]) out.push(['uneven rows', counts.join('+')]);
  }
  if (document.documentElement.scrollWidth > innerWidth + 1) out.push(['scrolls sideways', document.documentElement.scrollWidth]);
  if (innerHeight >= 780) for (const p of parts) if (p.inPanel && p.r.bottom > innerHeight - 44 + 1) out.push(['below the fold', p.name, Math.round(p.r.bottom)]);
  return out;
}"""
MENU_JS = r"""() => {
  const out = [], R = e => e.getBoundingClientRect();
  document.querySelectorAll('.lvl').forEach(card => {
    const c = R(card), kids = [...card.children].map(R);
    card.querySelectorAll('span').forEach(sp => {
      const rg = document.createRange(); rg.selectNodeContents(sp); const t = rg.getBoundingClientRect(), cs = getComputedStyle(card);
      if (t.left < c.left + parseFloat(cs.borderLeftWidth) - 0.5 || t.right > c.right - parseFloat(cs.borderRightWidth) + 0.5) out.push(['label spills over its card', sp.textContent]);
    });
    const cs = getComputedStyle(card), top = Math.min(...kids.map(k => k.top)), bot = Math.max(...kids.map(k => k.bottom));
    const slack = c.height - (bot - top) - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom) - parseFloat(cs.borderTopWidth) - parseFloat(cs.borderBottomWidth);
    if (slack > 6) out.push(['card taller than its content', card.dataset.level, Math.round(slack)]);
  });
  document.querySelectorAll('.stage-btn').forEach(b => { const x = R(b); b.querySelectorAll('span').forEach(sp => { const rg = document.createRange(); rg.selectNodeContents(sp); const t = rg.getBoundingClientRect();
    if (t.right > x.right + 0.5 || t.left < x.left - 0.5) out.push(['stage name outside its button', sp.textContent.slice(0, 20)]); }); });
  if (document.documentElement.scrollWidth > innerWidth + 1) out.push(['scrolls sideways', document.documentElement.scrollWidth]);
  return out;
}"""


def layout_checks(base, bank, fails, size, html=None, stages=None, verbose=False):
    """One viewport: the start screen at each level, then each stage's first item (twice for a stage with both one- and two-row items),
    in normal text and Aa. `html` serves a planted page."""
    from playwright.sync_api import sync_playwright
    vw, vh = size
    stages = stages or [m for ms in STAGES.values() for m in ms]
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for aa in (False, True):
            for voice in ((True, False) if (vw, vh) in ((320, 568), (390, 844)) and not aa else (True,)):
                ctx, page, errors = new_page(browser, base, vw, vh, voice=voice, html=html, touch=True)
                tag = '%dx%d%s%s' % (vw, vh, ' Aa' if aa else '', '' if voice else ' no voice')
                if aa:
                    page.evaluate("document.body.classList.add('accessible')")
                for lvl in STAGES:
                    page.click('.lvl[data-level="%s"]' % lvl)
                    for g in page.evaluate(MENU_JS):
                        fails.append('layout %s start screen %s: %r' % (tag, lvl, g))
                for stage in stages:
                    seen = set()
                    for attempt in range(1 if len(set(i['rows'] for i in bank['items'] if i['mode'] == stage)) == 1 else 5):
                        page.evaluate("document.getElementById('menuBtn').click()")
                        page.evaluate("LMF.ui.start(%s)" % json.dumps(stage))
                        page.wait_for_function("LMF.ui.ready()", timeout=8000)
                        page.wait_for_timeout(350)
                        rows = page.evaluate("document.querySelector('.rkbox.on').classList.contains('r1') ? 1 : 2")
                        if rows in seen:
                            continue
                        seen.add(rows)
                        for g in page.evaluate(LAYOUT_JS):
                            fails.append('layout %s %s (%d-row): %r' % (tag, stage, rows, g))
                if errors:
                    fails.append('layout %s: page errors %r' % (tag, errors[:2]))
                ctx.close()
        browser.close()


NUDGE_JS = "() => ({hand: document.querySelectorAll('.rkbox.on .mrk-hand').length, bob: document.querySelectorAll('.rkbox.on .mrk-bob').length})"
TICK_JS = "() => { const b = document.getElementById('tickBtn'); return {disabled: b.disabled, hidden: document.getElementById('tickRow').hidden, opacity: +getComputedStyle(b).opacity}; }"


def nudge_checks(base, bank, fails, html=None, only=None, speak=None):
    """BEAD-NUDGE: the greyed tick, the instruction line, the idle nudge (5 s after the speech ends) and Make 10's two routes."""
    from playwright.sync_api import sync_playwright
    by_id = {i['id']: i for i in bank['items']}
    want = lambda name: only is None or name in only
    def adv(page, ms):
        # The page's clock is run forward (Playwright's clock, installed before the page loads): a 5 s idle wait costs no time. run_for, not
        # fast_forward, because the nudge waits by polling speaking() every 100 ms and fast_forward fires a timer only once.
        page.clock.run_for(ms)
    def beads_state(page):
        return parse_label(page.evaluate(LABEL_JS), 1)
    def fail(msg):
        fails.append(msg)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        # ---- a bead stage (Show me 6): tick greyed, instruction once, nudge after the speech ends, stopped by a bead
        if want('idle'):
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, clock=True, html=html)
            page.evaluate("window.__utt = []; window.__said = []")
            page.evaluate("LMF.ui.start('y1s1')")
            page.wait_for_function("LMF.ui.ready()", timeout=8000)
            utt = page.evaluate("window.__utt")
            if [u['t'] for u in utt][-1:] != [INSTRUCTION] or sum(1 for u in utt if u['t'] == INSTRUCTION) != 1 or len(utt) != 3:
                fail('instruction: the first question of a bead stage must be said as encourage line, question, then %r once; said %r' % (INSTRUCTION, [u['t'] for u in utt]))
            elif utt[-1].get('pitch') is not None or utt[-1].get('rate') is not None:
                fail('instruction: it must be in the teacher voice, not the Rekencorn\'s (pitch %r)' % utt[-1].get('pitch'))
            tk = page.evaluate(TICK_JS)
            if not tk['disabled'] or tk['hidden'] or tk['opacity'] > 0.5:
                fail('tick: before a bead is pushed it must be shown and visibly greyed (disabled, opacity <= .5): %r' % tk)
            adv(page, 5600)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                fail('nudge: it started while the speech had not ended (%r)' % page.evaluate(NUDGE_JS))
            page.evaluate("window.__endAll()")
            adv(page, 4400)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                fail('nudge: it started less than 5 s after the speech ended (%r)' % page.evaluate(NUDGE_JS))
            adv(page, 1000)
            n = page.evaluate(NUDGE_JS)
            if n != {'hand': 1, 'bob': 10}:
                fail('nudge: 5 s after the speech ended the beads should bob with the hand pointing (%r)' % n)
            if beads_state(page) != [0, 0] or page.evaluate(TICK_JS)['disabled'] is not True:
                fail('nudge: it changed the beads or woke the tick')
            # a speaker press ends it; it starts again only when that speech has ended
            page.click('#speakBtn')
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                fail('nudge: the speaker button did not end it')
            page.evaluate("window.__endAll()"); adv(page, 5600)
            if page.evaluate(NUDGE_JS)['hand'] != 1: fail('nudge: it did not return after the speaker button\'s speech ended')
            # a push ends it and wakes the tick
            tap_row(page, 0, 0, 3)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0} or page.evaluate(TICK_JS)['disabled']:
                fail('a bead push must end the nudge and wake the tick (%r, %r)' % (page.evaluate(NUDGE_JS), page.evaluate(TICK_JS)))
            adv(page, 5600)
            if page.evaluate(NUDGE_JS)['hand'] != 0: fail('nudge: it came back after a bead was pushed')
            ctx.close()
            # a bead pushed before the 5 s are up: no nudge at all
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, clock=True, html=html)
            page.evaluate("LMF.ui.start('y1s1')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            page.evaluate("window.__endAll()"); adv(page, 2000)
            tap_row(page, 0, 0, 2); adv(page, 5000)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}: fail('nudge: it showed after a bead had been pushed')
            ctx.close()
            # a bead pushed while the question is still being said: when the speech ends there is nothing to nudge
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, clock=True, html=html)
            page.evaluate("LMF.ui.start('y1s1')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            adv(page, 340); tap_row(page, 0, 0, 2)
            page.evaluate("window.__endAll()"); adv(page, 5800)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}: fail('nudge: it started after the speech ended although a bead had already been pushed')
            ctx.close()
        # ---- BEAD-NUDGE-TIMING: the nudge waits 5 s from when the speech stops, whatever the engine reports; a first and a later question,
        # with the device voice and with recordings, with an engine that reports each line's end at once (window.__early).
        if want('timing'):
            route = None
            if speak is not None:
                src = speak(open(os.path.join(ROOT, 'schools', 'assets', 'speak.js'), encoding='utf-8').read())
                route = lambda c: c.route(re.compile(r'/schools/assets/speak\.js'), lambda r: r.fulfill(
                    status=200, content_type='application/javascript; charset=utf-8', body=src))
            def under_way(page, label):
                # speech still being said: 6 s of the page's clock pass and nothing is shown
                adv(page, 6000)
                if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                    fail('timing (%s): the nudge showed while speech was under way' % label)
            def after_speech(page, label):
                # the last held recording (the instruction, on a first question) ends with the device voice's last line
                page.evaluate("window.__endAll(); { const f = window.__audioEnd; window.__audioEnd = null; if (f) f(); }")
                adv(page, 4400)
                if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                    fail('timing (%s): the nudge showed less than 5 s after the speech stopped' % label)
                adv(page, 1000)
                if page.evaluate(NUDGE_JS) != {'hand': 1, 'bob': 10}:
                    fail('timing (%s): no nudge 5 s after the speech stopped (%r)' % (label, page.evaluate(NUDGE_JS)))
            for early, recs in ((False, False), (True, False), (True, True)):
                label = '%s voice%s' % ('recorded' if recs else 'device', ', end reported early' if early else '')
                ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, recordings=recs, clock=True, html=html, route=route)
                page.evaluate("window.__early = %s; window.__hold = %s" % (str(early).lower(), str(recs).lower()))
                page.evaluate("window.__dur = 60")     # a held recording is a long one: its own timer must not end it within this test
                page.evaluate("LMF.ui.start('y1s1')")
                page.wait_for_function("LMF.ui.ready()", timeout=8000)
                if recs:      # the recordings play one after another (mood line, question, instruction): the first two end, the instruction is still being said
                    page.evaluate("for (let i = 0; i < 2 && window.__audioEnd; i++) { const f = window.__audioEnd; window.__audioEnd = null; f(); }")
                under_way(page, label + ', first question')
                after_speech(page, label + ', first question')
                page.click('#showMe')
                page.evaluate("window.__endAll()")
                adv(page, 340); page.click('#nextBtn')
                page.wait_for_function("LMF.ui.state().qi === 1", timeout=3000)
                if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                    fail('timing (%s): Next left the nudge showing' % label)
                under_way(page, label + ', later question')     # the question's recording is still playing (held)
                if recs:
                    page.evaluate("for (let i = 0; i < 6 && window.__audioEnd; i++) { const f = window.__audioEnd; window.__audioEnd = null; f(); }")
                after_speech(page, label + ', later question')
                ctx.close()
        # ---- NUDGE-PHONE: the nudge needs only the page's own speech to have ended. The engine's speaking flag stuck true (Chrome on
        # Android), and a recording whose ended event never comes, both still give the nudge 5 s after the line's end; ?voice-debug shows the state.
        if want('stuck'):
            route = None
            if speak is not None:
                src = speak(open(os.path.join(ROOT, 'schools', 'assets', 'speak.js'), encoding='utf-8').read())
                route = lambda c: c.route(re.compile(r'/schools/assets/speak\.js'), lambda r: r.fulfill(
                    status=200, content_type='application/javascript; charset=utf-8', body=src))
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, stuck=True, clock=True, html=html, route=route)
            page.evaluate("LMF.ui.start('y1s1')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            adv(page, 2000)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                fail('stuck engine flag: the nudge showed while the lines were still being said')
            page.evaluate("window.__endAll()")
            adv(page, 4400)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                fail('stuck engine flag: the nudge showed less than 5 s after the speech ended')
            adv(page, 1000)
            if page.evaluate(NUDGE_JS) != {'hand': 1, 'bob': 10}:
                fail('stuck engine flag: no nudge 5 s after the speech ended (the engine still said it was speaking): %r' % page.evaluate(NUDGE_JS))
            ctx.close()
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, clock=True, html=html, route=route)
            page.evaluate("LMF.ui.start('y1s1')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            adv(page, 4000)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                fail('engine with no end events: the nudge showed while the lines were within their time')
            adv(page, 14000)      # the engine never reports an end (__endAll is not called): each line's cap ends it, then 5 s
            if page.evaluate(NUDGE_JS) != {'hand': 1, 'bob': 10}:
                fail('engine with no end events: a line that never reported its end held the nudge back (%r)' % page.evaluate(NUDGE_JS))
            ctx.close()
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, recordings=True, clock=True, html=html, route=route)
            page.evaluate("window.__lost = true")
            page.evaluate("LMF.ui.start('y1s1')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            adv(page, 6000)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}:
                fail('lost recording: the nudge showed while the recordings were still playing')
            adv(page, 16000)
            if page.evaluate(NUDGE_JS) != {'hand': 1, 'bob': 10}:
                fail('lost recording: a recording whose ended event never came held the nudge back (%r, played %r)' % (page.evaluate(NUDGE_JS), page.evaluate("window.__played")))
            ctx.close()
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, html=html, route=route)
            page.goto(base + '/games/%s/?voice-debug' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function("document.getElementById('maffs-voice-debug')", timeout=4000)
            dbg = page.evaluate("document.getElementById('maffs-voice-debug').textContent")
            if not all(k in dbg for k in ('speaking()', 'recording', 'queued', 'device lines', 'engine')):
                fail('?voice-debug: the line does not show the voice state: %r' % dbg)
            page.goto(base + '/games/%s/' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_timeout(600)
            if page.evaluate("!!document.getElementById('maffs-voice-debug')"):
                fail('?voice-debug: the line shows without ?voice-debug')
            ctx.close()
        # ---- a run: the instruction once, not on the second question; Show me and Next end the nudge
        if want('run'):
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, clock=True, html=html)
            page.evaluate("window.__utt = []")
            page.evaluate("LMF.ui.start('y1s1')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            page.evaluate("window.__endAll()"); adv(page, 5600)
            if page.evaluate(NUDGE_JS)['hand'] != 1: fail('nudge: not shown in the run test')
            page.click('#showMe')
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}: fail('nudge: Show me did not end it')
            page.evaluate("window.__utt = []")
            adv(page, 340); page.click('#nextBtn')
            page.wait_for_function("LMF.ui.state().qi === 1", timeout=3000)
            u = [x['t'] for x in page.evaluate("window.__utt")]
            if INSTRUCTION in u or len(u) != 1 or u[0] != by_id[page.evaluate("LMF.ui.state().id")]['say']:
                fail('instruction: the second question must be said alone, no instruction (%r)' % u)
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0}: fail('nudge: Next left it showing or started it before the speech ended')
            ctx.close()
        # ---- the question's picture: every sum is "a + b" or "a − b" with a space each side of the sign (Jon, 20 Dec 2026)
        if want('pic'):
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=False, clock=True, html=html)
            seen = set()
            for stage, kinds in (('r4', {'more', 'less'}), ('y1s5', {'more2', 'less2'}), ('y2s3', {'bridge'}), ('y2s4', {'takeaway'})):
                for attempt in range(25):   # a run is 5 of the stage's items: deal again until every kind has been seen
                    page.evaluate("document.getElementById('menuBtn').click()")
                    page.evaluate("LMF.ui.start(%s)" % json.dumps(stage))
                    for q in range(5):
                        page.wait_for_function("LMF.ui.ready()", timeout=8000)
                        it = by_id[page.evaluate("LMF.ui.state().id")]
                        pic = page.evaluate("document.getElementById('qpic').textContent")
                        if it['kind'] in kinds:
                            seen.add(it['kind'])
                            if not re.match(r'^\d+ [+\u2212] \d+$', pic):
                                fail('picture %s (%s): %r is not "a + b" or "a \u2212 b" with a space each side of the sign' % (it['id'], it['kind'], pic))
                        adv(page, 700)
                        page.click('#showMe'); page.wait_for_selector('#nextRow:not([hidden])', timeout=3000); adv(page, 340); page.click('#nextBtn')
                    if kinds <= seen:
                        break
            if seen != {'more', 'less', 'more2', 'less2', 'bridge', 'takeaway'}:
                fail('picture check: only saw %r' % sorted(seen))
            ctx.close()
        # ---- a stage with no bead step: no instruction, no tick, no nudge
        if want('nobead'):
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, ending=True, clock=True, html=html)
            page.evaluate("window.__utt = []")
            page.evaluate("LMF.ui.start('r2')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            page.evaluate("window.__endAll()"); adv(page, 5600)
            if INSTRUCTION in [x['t'] for x in page.evaluate("window.__utt")]: fail('instruction: said in a stage with no bead step')
            if page.evaluate(NUDGE_JS) != {'hand': 0, 'bob': 0} or not page.evaluate(TICK_JS)['hidden']: fail('nudge or tick shown in a stage with no bead step')
            ctx.close()
        # ---- no voice: the nudge counts 5 s from the question appearing
        if want('novoice'):
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=False, clock=True, html=html)
            page.evaluate("LMF.ui.start('y1s1')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
            adv(page, 4200)
            if page.evaluate(NUDGE_JS)['hand'] != 0: fail('nudge (no voice): shown before 5 s')
            adv(page, 1500)
            if page.evaluate(NUDGE_JS) != {'hand': 1, 'bob': 10}: fail('nudge (no voice): not shown 5 s after the question appeared (%r)' % page.evaluate(NUDGE_JS))
            ctx.close()
        # ---- two-row stages point at the row the next push is on
        if want('rows'):
            ctx, page, errors = new_page(browser, base, 1366, 768, voice=False, clock=True, html=html)
            for stage, row in (('y2s3', 0), ('y2s4', 1)):
                page.evaluate("document.getElementById('menuBtn').click()")
                page.evaluate("LMF.ui.start(%s)" % json.dumps(stage)); page.wait_for_function("LMF.ui.ready()", timeout=8000)
                adv(page, 5600)
                rows = page.evaluate("[...document.querySelectorAll('.rkbox.on .mrk-bob .mrk-hit')].map(e => +e.dataset.row)")
                if not rows or set(rows) != {row}: fail('nudge (%s): bobbing in rows %r, the next push is on row %d' % (stage, sorted(set(rows)), row))
                if page.evaluate("document.getElementById('track').hidden") is not True: fail('%s: the number track must stay shut until the tick' % stage)
            ctx.close()
        # ---- Make 10: beads and the number track side by side; the first route locks the other
        if want('maketen'):
            def fresh(not_ten=False):
                # not_ten: a first item whose beads do not already show 10 (the run is dealt again until it is: 10 and what make 10? is dealt in 5 runs of 11)
                ctx, page, errors = new_page(browser, base, 1366, 768, voice=True, clock=True, html=html)
                for _ in range(40):
                    page.evaluate("LMF.ui.start('y1s2')"); page.wait_for_function("LMF.ui.ready()", timeout=8000)
                    it = by_id[page.evaluate("LMF.ui.state().id")]
                    if not not_ten or it['start'][0] != 10:
                        break
                    page.evaluate("document.getElementById('menuBtn').click()")
                adv(page, 340)
                return ctx, page, it
            ctx, page, it = fresh(not_ten=True)
            if page.evaluate("document.querySelectorAll('#track:not([hidden]) .num').length") != 11 or page.evaluate(TICK_JS)['hidden']:
                fail('Make 10: the number track and the tick must both be on screen from the start')
            set_beads(page, it, 10, 0); page.click('#tickBtn')
            st = page.evaluate("LMF.ui.state()")
            if not (st['qDone'] and st['stars'] == 1): fail('Make 10: ten beads and the tick did not conclude right (%r)' % st)
            ctx.close()
            ctx, page, it = fresh(not_ten=True)
            set_beads(page, it, 5 if it['start'][0] != 5 else 4, 0); page.click('#tickBtn')
            st = page.evaluate("LMF.ui.state()")
            if not (st['qDone'] and st['stars'] == 0): fail('Make 10: nine beads and the tick did not conclude wrong (%r)' % st)
            ctx.close()
            ctx, page, it = fresh(not_ten=True)
            set_beads(page, it, it['start'][0] - 1 if it['start'][0] else 1, 0)
            if page.evaluate("[...document.querySelectorAll('#track .num')].every(b => b.disabled)") is not True: fail('Make 10: after a bead was pushed the number track stayed open')
            page.locator('#track .num[data-val="%d"]' % it['answer']).first.click(force=True)
            if page.evaluate("LMF.ui.state().qDone"): fail('Make 10: a number was accepted after the beads were taken as the route')
            ctx.close()
            ctx, page, it = fresh()
            page.click('#track .num[data-val="%d"]' % it['answer'])
            st = page.evaluate("LMF.ui.state()")
            if not (st['qDone'] and st['stars'] == 1): fail('Make 10: the right number did not conclude right (%r)' % st)
            ctx.close()
            ctx, page, it = fresh()
            page.click('#track .num[data-val="%d"]' % (it['answer'] - 1 if it['answer'] > 0 else 1))
            st = page.evaluate("LMF.ui.state()")
            if not (st['qDone'] and st['stars'] == 0): fail('Make 10: a wrong number did not conclude wrong (%r)' % st)
            before = beads_state(page)
            page.locator('.rkbox.on .mrk-hit[data-row="0"][data-bead="4"]').first.click(force=True)
            if beads_state(page) != before: fail('Make 10: the beads moved after the number was chosen')
            ctx.close()
        # ---- the fold: every tap target of Make 10 (track, tick, Show me) is on screen
        if want('fold'):
            for vw, vh, touch in ((1366, 768, False), (1920, 1080, False), (667, 375, True), (375, 667, True), (390, 844, True)):
                ctx, page, errors = new_page(browser, base, vw, vh, voice=False, clock=True, html=html, touch=touch)
                for stage in ('y1s2', 'y1s1', 'y2s3'):
                    page.evaluate("document.getElementById('menuBtn').click()")
                    page.evaluate("LMF.ui.start(%s)" % json.dumps(stage)); page.wait_for_function("LMF.ui.ready()", timeout=8000)
                    adv(page, 5600)   # the nudge is showing: its hand must not push anything off screen
                    low = page.evaluate("""() => [...document.querySelectorAll('#stage .mrk-hit, #stage .num, #stage .big, #stage .speak, #showMe')]
                      .filter(e => e.getBoundingClientRect().height > 0 && !e.closest('[hidden]') && e.closest('.rkbox:not(.on)') === null)
                      .map(e => Math.round(e.getBoundingClientRect().bottom)).filter(b => b > innerHeight + 1)""")
                    if low: fail('fold %dx%d %s: a tap target ends below the screen (%r, height %d)' % (vw, vh, stage, low[:3], vh))
                ctx.close()
        browser.close()


def work_units(selftest):
    """The verifier's work units (SHARD-LEND-ME-A-FIVER, 21 Dec 2026): one per level of the stage plays, one for the nudge's
    checks, and in --selftest one per planted fault, so ci-groups.py can deal them into parts. The unit ids are the plans'
    keys; a unit never depends on another's result."""
    units = ['bank'] + ['play ' + lvl for lvl in STAGES] + ['extras', 'nudge', 'recorded'] + ['layout %dx%d' % sz for sz in LAYOUT_SIZES]
    if selftest:
        units += ['plant: model', 'plant: a miscounted star'] + ['plant: ' + p[0] for p in NUDGE_PLANTS] + ['plant: ' + p[0] for p in LAYOUT_PLANTS] + ['plant: ' + p[0] for p in RING_PLANTS]
    return units


def run_all(verbose=False, selftest=False, shard=None):
    fails = []
    units = work_units(selftest)
    mine = shard.pick(units) if shard is not None else units
    unit = lambda uid: shard.unit(uid) if shard is not None else contextlib.nullcontext()
    with open(BANK, encoding='utf-8') as fh:
        bank = json.load(fh)
    if 'bank' in mine:
        with unit('bank'):
            regenerate(fails)
            with open(GAME, encoding='utf-8') as fh:
                check_lines(fh.read(), fails)
            check_bank(bank, fails, verbose)
            check_voice(fails)
    ok = True
    if len(mine) > (1 if 'bank' in mine else 0):
        proc, base = bc.start_stub_server()
        try:
            for lvl, stages in STAGES.items():
                if 'play ' + lvl in mine:
                    with unit('play ' + lvl):
                        play(base, bank, fails, only=set(stages), verbose=verbose)
            if 'extras' in mine:
                with unit('extras'):
                    extras(base, bank, fails)
            if 'nudge' in mine:
                with unit('nudge'):
                    nudge_checks(base, bank, fails)
            if 'recorded' in mine:
                with unit('recorded'):
                    recorded(base, bank, fails)
            for sz in LAYOUT_SIZES:
                if 'layout %dx%d' % sz in mine:
                    with unit('layout %dx%d' % sz):
                        layout_checks(base, bank, fails, sz)
            if selftest:
                ok = plants(base, bank, mine, unit)
        finally:
            proc.terminate()
            proc.wait()
    return fails, ok


def plants(base, bank, mine=None, unit=None):
    """The planted faults: each unit in `mine` (all of them with none given) runs, and reports, on its own."""
    run = lambda uid: mine is None or uid in mine
    unit = unit or (lambda uid: contextlib.nullcontext())
    ok = True
    with open(GAME, encoding='utf-8') as fh:
        html = fh.read()
    if run('plant: model'):
        with unit('plant: model'):
            # 1 a wrong bond, 2 a bridging item that does not cross ten (in the bank the model reads)
            bad1 = json.loads(json.dumps(bank))
            for i in bad1['items']:
                if i['id'] == 'y2s1-p3':
                    i['answer'] = 6
            f = []
            check_bank(bad1, f)
            hit = [x for x in f if x.startswith('y2s1-p3')]
            print('  self-test %-58s %s' % ('a wrong bond (3 and 6 make 10)', ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
            ok = ok and bool(hit)
            bad2 = json.loads(json.dumps(bank))
            for i in bad2['items']:
                if i['id'] == 'y2s3-a2b9':
                    i['say'] = '2 add 5.'
            f = []
            check_bank(bad2, f)
            hit = [x for x in f if x.startswith('y2s3-a2b9') or 'y2s3' in x]
            print('  self-test %-58s %s' % ('a bridging item that does not cross ten (2 + 5)', ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
            ok = ok and bool(hit)
            f = []
            check_lines(html.replace("Nearly! Let's count the beads together.", "Nearly! Let us count the beads together."), f)
            hit = [x for x in f if x.startswith('LINES.soft')]
            print('  self-test %-58s %s' % ('a changed line (one word of Jon\'s soft line)', ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
            ok = ok and bool(hit)
            with open(os.path.join(ROOT, 'games', SLUG, 'voice', 'index.json'), encoding='utf-8') as fh:
                manifest = json.load(fh)
            manifest['files']['teacher'].popitem()
            f = []
            check_voice(f, manifest)
            hit = [x for x in f if '1 missing' in x]
            print('  self-test %-58s %s' % ('a line with no recording', ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
            ok = ok and bool(hit)
    if run('plant: a miscounted star'):
        with unit('plant: a miscounted star'):
            # 3 a miscounted star: the page lights a star for a wrong answer too
            old = "if (ok) { rights++; stars++; paintStars($('stars'), stars); }"
            if html.count(old) != 1:
                print('  self-test %-58s *** CANNOT PLANT ***' % 'a miscounted star')
                ok = False
            else:
                f = []
                play(base, bank, f, html=html.replace(old, "rights++; stars++; paintStars($('stars'), stars);"), only={'r1'})
                hit = [x for x in f if 'stars' in x]
                print('  self-test %-58s %s' % ('a miscounted star (a wrong answer lights one)', ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
                ok = ok and bool(hit)
    # BEAD-NUDGE plants: (name, test it must fail, before, after)
    speak_src = open(os.path.join(ROOT, 'schools', 'assets', 'speak.js'), encoding='utf-8').read()
    for name, test, before, after, *where in NUDGE_PLANTS:
        if not run('plant: ' + name):
            continue
        with unit('plant: ' + name):
            in_speak = bool(where)
            if any((speak_src if in_speak else html).count(x) != 1 for x in ((before,) if isinstance(before, str) else before)):
                print('  self-test %-58s *** CANNOT PLANT ***' % name)
                ok = False
                continue
            f = []
            if in_speak:
                pairs = [(before, after)] if isinstance(before, str) else list(zip(before, after))
                def patch(src, pairs=pairs):
                    for x, y in pairs:
                        src = src.replace(x, y)
                    return src
                nudge_checks(base, bank, f, html=html, only={test}, speak=patch)
            else:
                nudge_checks(base, bank, f, html=html.replace(before, after), only={test})
            hit = [x for x in f]
            print('  self-test %-58s %s' % (name, ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
            ok = ok and bool(hit)
    for name, css, size, stages, key in LAYOUT_PLANTS:
        if not run('plant: ' + name):
            continue
        with unit('plant: ' + name):
            if html.count('</style>') != 1:
                print('  self-test %-58s *** CANNOT PLANT ***' % name)
                ok = False
                continue
            f = []
            layout_checks(base, bank, f, size, html=html.replace('</style>', css + '\n</style>'), stages=stages)
            hit = [x for x in f if key in x]
            print('  self-test %-58s %s' % (name, ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
            ok = ok and bool(hit)
    for name, before, after in RING_PLANTS:
        if not run('plant: ' + name):
            continue
        with unit('plant: ' + name):
            if html.count(before) != 1:
                print('  self-test %-58s *** CANNOT PLANT ***' % name)
                ok = False
                continue
            f = []
            play(base, bank, f, html=html.replace(before, after), only={'r2'})
            hit = [x for x in f if 'ringed' in x]
            print('  self-test %-58s %s' % (name, ('caught: ' + hit[0][:90]) if hit else '*** MISSED ***'))
            ok = ok and bool(hit)
    return ok


# LMAF-PHONE plants: (name, css added to the page, viewport, stages, the failure it must produce)
LAYOUT_PLANTS = [
    ('the Rekencorn under the question box', '.corn{margin-right:-60px}', (390, 844), ['r2'], 'overlap'),
    ('the tiles lifted off the panel onto the rekenrek', '.track{transform:translateY(-90px)}', (390, 844), ['r2'], 'outside the panel'),
    ('a lone tile on its own row', '.track{grid-template-columns:repeat(5,minmax(0,1fr))!important}', (390, 844), ['r2'], 'a tile alone'),
    ('a level label spilling over its card', '.lvl span{white-space:nowrap!important;font-size:2.6rem!important}', (320, 568), ['r1'], 'spills'),
    ('a level card taller than its content', '.lvl{min-height:140px!important}', (390, 844), ['r1'], 'taller'),
    ('the speaker over the tiles', '.speak{position:relative;top:-70px}', (390, 844), ['r2'], 'overlap'),
    ('Show me over the question box', '.showme{position:relative;top:55px}', (390, 844), ['r2'], 'overlap'),
    ('a gap that pushes the tiles below the fold', '.rkzone{padding-bottom:520px!important}', (390, 844), ['r2'], 'below the fold'),
    ('text running out of the question box', '.qpic{font-size:4rem!important;white-space:nowrap}', (320, 568), ['y2s1'], 'text outside'),
]
RING_PLANTS = [
    ('the rings on the wrong beads (the first h, not the covered)', "for (var i = item.cover[1]; i <= item.cover[2]; i++) {", "for (var i = 1; i <= item.cover[2] - item.cover[1] + 1; i++) {"),
    ('no rings on the reveal', "rk.lock(); rk.uncover(); rk.set(item.show[0], item.show[1]); markHidden();\n    document.querySelectorAll('#track .num, #oe button').forEach(function (b) {\n      b.classList.toggle('is-answer', String(item.answer) === b.dataset.val);\n    });",
     "rk.lock(); rk.uncover(); rk.set(item.show[0], item.show[1]);\n    document.querySelectorAll('#track .num, #oe button').forEach(function (b) {\n      b.classList.toggle('is-answer', String(item.answer) === b.dataset.val);\n    });"),
]


NUDGE_PLANTS = [
    ('a tick that is live before any bead is pushed', 'idle', "$('tickBtn').disabled = true;", "$('tickBtn').disabled = false;"),
    ('a nudge that starts after 1 s, not 5 s', 'idle', "var IDLE_MS = 5000;", "var IDLE_MS = 1000;"),
    ('a nudge that ignores a bead being pushed', 'idle', "moved = true; stopIdle();", "stopIdle();"),
    ('an early end event believed: the count starts before the voice has begun', 'timing',
     "if (early && busy && now() - t0 < cap) {", "if (false) {", 'speak'),
    ('speaking() reading the engine\'s own flag, stuck true on a phone', 'stuck',
     "if (devBusy > 0 && now() < devUntil) return true;", "if (devBusy > 0 && now() < devUntil) return true;\n    try { if (synth && (synth.speaking || synth.pending)) return true; } catch (e) {}", 'speak'),
    ('a recording with no timer: a lost ended event holds the nudge', 'stuck',
     "clipTimer = root.setTimeout(done, ", "clipTimer = root.setTimeout(function () {}, ", 'speak'),
    ('a device line with no cap: an end event that never comes', 'stuck',
     "root.setTimeout(function () { if (mine === turn) release(); }, cap + 200);", "", 'speak'),
    ('?voice-debug shown whatever the address says', 'stuck',
     "if (!/[?&]voice-debug(=|&|$)/.test(q)) return;", "if (false) return;", 'speak'),
    ('whenQuiet counting from before the speech stopped', 'timing', "if (since === null) { since = now(); return; }", "if (since === null) { since = now() - ms; return; }", 'speak'),
    ('the instruction said on every question', 'run', "instr = first && !!item.mark;", "instr = !!item.mark;"),
    ('the instruction said in a stage with no bead step', 'nobead', "instr = first && !!item.mark;", "instr = first;"),
    ('no voice: the nudge never starts', 'novoice', "if (!voice()) { if (arm) arm(); return; }", "if (!voice()) { return; }"),
    ('Make 10 right by the beads still asking for the number', 'maketen', "if (item.track && item.kind !== 'maketen') openStepB(rk);", "if (item.track) openStepB(rk);"),
    ('Make 10 with the track left open after a bead', 'maketen', "if (item.kind === 'maketen') document.querySelectorAll('#track .num').forEach(function (b) { b.disabled = true; });", ""),
    ('a sum written with no space before the 1 (3 +1)', 'pic', "case 'more': return sum(m[0], '+', 1);", "case 'more': return m[0] + ' +1';"),
    ('a two-row stage nudging the wrong row', 'rows', "return item.kind === 'takeaway' ? (g.bottom !== m.bottom ? 1 : 0) : (g.top !== m.top ? 0 : 1);", "return 0;"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--verbose', action='store_true')
    bc.shard_args(ap)
    args = ap.parse_args()
    shard = bc.Shard(__file__, args)
    fails, ok = run_all(args.verbose, args.selftest, shard)
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    n = sum(COUNTS.values())
    if not fails and ok:
        print('%s: %d items in 17 stages regenerated and recomputed; every stage played right and wrong in Chromium' % (SLUG, n))
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
