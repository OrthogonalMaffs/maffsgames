#!/usr/bin/env python3
# ci-shards: Bearing Blitz (every whole-degree bearing dragged on the real compass and read back; the needle drawn checked; hit, miss, points (200 dead on, the GOAT message) and message figures recomputed around 0/360; the "n / 20" counter and the start-screen line checked; lives and end flows played in Chromium; fault-injection self-test: every planted fault caught) | | 2
"""Bearing Blitz: a target bearing is shown ("045°"); the student drags the needle by eye and fires; within ±5° is a hit.

Generated, not banked: `generateBearings()` gives 16 fixed bearings (0, 30, 45, 60, 90, ... 330) and 8 drawn from 0..359, shuffled;
a game is at most 20 targets. There is no option list: the key is the target bearing and the mark is the angle between the needle
and it. Coverage: all 360 whole-degree bearings are dragged and read back, and hit/miss marking is played for 38 targets (the 16
fixed, 0, 359, 1, 180 and others spread round the circle) at needle offsets of -10..+10 degrees, so every wrap across 0/360 is tried.

Checks, independent of the game's code (bearings measured clockwise from North, Python's math):
  Reading the needle: a mouse press at the canvas point at bearing B (60% of the radius out, in the drawn compass's own pixel
    frame) sets the needle to B, for every whole degree; the needle is then drawn pointing at B (its colour at 60% of the radius
    along B and not along B + 90, B + 180 or B + 270).
  Reason (SR-36): after every shot, hit or miss, a line says where the target bearing is, clockwise from the compass
    point before it (all 360 bearings); it waits on a Next that works at once after a hit.
  Display: the target reads as three digits and a degree sign ("005°"); North is marked at the top.
  Marking (each shot through the game's own Fire button): the error is the shorter way round, min(|n - t|, 360 - |n - t|); 5 or
    under is a hit worth 200 (0 off), 150 (1), 100 (2-3) or 50 (4-5); the message reads "💥 HIT! Target was TTT° — you were D°
    off. +P points", except dead on (0 off): "💥 HIT! 0° off. The radar operator whispers: “this one is the GOAT.” +200 points";
    over 5 is a miss that costs a life, shows the target line, and reads "... You were D° off. Target was TTT°. N lives left!"
    with the Next control. The 0-off shots are set through the real compass too: a press at the target's own bearing, fired.
  Counter: "Ships sunk" reads "n / 20" (20 the run's length): "0 / 20" at the start, "1 / 20" after a hit, "0 / 20" after a
    miss, and "k / 20" after each of the twenty hits in the winning flow.
  Start screen: its first line, in bold, reads "20 enemy ships. Only 22 torpedoes. Can you become a legend?" (22: a third
    miss ends the game, so 20 hits and 2 misses, or 19 and 3, is the most any game fires).
  Sessions: startGame() dealt five times: 24 bearings, whole numbers 0..359, the 16 fixed ones all present.
  Flows: three misses read "HIT! Surface ships locked onto your position." and Next shows "Submarine Destroyed!" with the shots, hits and accuracy; twenty hits end
    with "All Ships Sunk!" and the score added up here under the points above (two of the twenty dead on).
No analytics or leaderboard request leaves the stub server (every other request is aborted).

    python scripts/verify-bearing-blitz.py [--no-selftest] [--against FILE] [--shard I/K] [--list-units]

Work units (contract SHARD): "base run" (every check above, in order on one page: the needle section leaves the canvas the
North marker is read from, and page errors are counted over the whole session, so it is one unit), then one per planted
fault ("plant: <fault>"), each a full play on its planted page. --no-selftest or --against drops the plant units, as it
dropped the self-test before; CI runs its slice --shard i/k of every unit.
"""
import argparse
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'bearing-blitz'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
FIXED = [0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330]
TARGETS = sorted(set(FIXED + [359, 1, 180] + [(17 * k + 7) % 360 for k in range(21)]))
NEEDLE_RGB = (14, 116, 144)         # #0e7490, the needle (--primary) deepened to 3:1 on cream (NEW-LOOK-REST)


def err(n, t):
    d = abs(n - t) % 360
    return min(d, 360 - d)


def bearing_of(cx, cy, left, top, w, h):
    """The bearing, clockwise from North, of a whole-pixel press at (cx, cy) in the compass's 320-unit frame."""
    x = (cx - left) * 320 / w - 160
    y = (cy - top) * 320 / h - 160
    return math.degrees(math.atan2(x, -y)) % 360


def press_point(b, left, top, w, h):
    """A whole-pixel point near bearing b, 0.9 of the radius out, whose own bearing is within 0.35 degrees of b."""
    fx = left + (160 + 145 * 0.9 * math.sin(math.radians(b))) * w / 320
    fy = top + (160 - 145 * 0.9 * math.cos(math.radians(b))) * h / 320
    best = None
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            cx, cy = round(fx) + dx, round(fy) + dy
            e = abs((bearing_of(cx, cy, left, top, w, h) - b + 180) % 360 - 180)
            if best is None or e < best[0]:
                best = (e, cx, cy)
    assert best[0] < 0.35, (b, best)
    return [best[1], best[2]]


def points(d):
    return 200 if d == 0 else 150 if d <= 1 else 100 if d <= 3 else 50


RUNS, TORPEDOES = 20, 22             # a third miss ends the game: 20 hits + 2 misses, or 19 + 3
START_LINE = '%d enemy ships. Only %d torpedoes. Can you become a legend?' % (RUNS, TORPEDOES)
GOAT = '💥 HIT! 0° off. The radar operator whispers: “this one is the GOAT.” +200 points'


def why_line(b):
    """SR-36: the target's bearing as a turn clockwise from the compass point before it."""
    if b == 0:
        return '000° is due north, where every bearing starts.'
    card, off = divmod(b, 90)
    name = ('north', 'east', 'south', 'west')[card]
    if off == 0:
        return '%03d° is due %s: %d° clockwise from north.' % (b, name, b)
    return '%03d° is %d° clockwise past %s (%03d°).' % (b, off, name, 90 * card)


def counter(n):
    return '%d / %d' % (n, RUNS)


RECT_JS = "() => { const r = canvas.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }"
PRESS_JS = r"""(pts) => {
  // pts: [bearing, clientX, clientY], chosen in Python on whole pixels; the compass is drawn in a 320-unit frame centred (160, 160)
  const out = [];
  const dpr = canvas.width / 320;
  const isNeedle = (x, y) => { const d = ctx.getImageData(Math.round(x * dpr), Math.round(y * dpr), 1, 1).data;
    return Math.abs(d[0] - %d) < 30 && Math.abs(d[1] - %d) < 30 && Math.abs(d[2] - %d) < 30; };
  const at = (b, f) => [160 + 145 * f * Math.sin(b * Math.PI / 180), 160 - 145 * f * Math.cos(b * Math.PI / 180)];
  for (const [b, cx, cy] of pts) {
    canvas.dispatchEvent(new MouseEvent('mousedown', {clientX: cx, clientY: cy, bubbles: true}));
    document.dispatchEvent(new MouseEvent('mouseup', {bubbles: true}));
    out.push({b: b, read: currentAngle, along: isNeedle(...at(b, 0.6)),
              off: [90, 180, 270].map(o => isNeedle(...at(b + o, 0.6)))});
  }
  return out;
}""" % NEEDLE_RGB
SHOT_JS = r"""([t, n]) => {
  startGame(); MaffsLock.clearTimers();
  const before = document.getElementById('sunk').textContent;
  line = [t]; sunkCount = 0; nextTarget();
  const shown = document.getElementById('targetBearing').textContent;
  currentAngle = n; drawCompass();
  document.getElementById('fireBtn').click();
  const res = {shown: shown, msg: document.getElementById('message').textContent, score: score, lives: livesLeft, sunk: sunkCount,
               before: before, counter: document.getElementById('sunk').textContent,
               next: document.getElementById('nextMount').querySelectorAll('button').length,
               why: document.getElementById('whyLine').textContent};
  MaffsLock.clearTimers();
  return res;
}"""
SESSION_JS = r"""() => { const out = [];
  for (let k = 0; k < 5; k++) { startGame(); MaffsLock.clearTimers(); out.push(bearings.slice()); }
  return out; }"""
SURV_JS = r"""(lives) => {
  startGame(); MaffsLock.clearTimers(); livesLeft = lives;
  for (let k = 0; k < 20; k++) {
    currentAngle = targetBearing; drawCompass();
    document.getElementById('fireBtn').click();
    MaffsLock.clearTimers();
    nextTarget();
  }
  return {stats: document.getElementById('statsLine').textContent};
}"""
WIN_JS = r"""(offs) => {
  startGame(); MaffsLock.clearTimers();
  const ts = [], counters = [];
  for (let k = 0; k < 20; k++) {
    ts.push(targetBearing);
    currentAngle = (targetBearing + offs[k] + 360) % 360; drawCompass();
    document.getElementById('fireBtn').click();
    counters.push(document.getElementById('sunk').textContent);
    MaffsLock.clearTimers();
    nextTarget();
  }
  return {ts: ts, counters: counters, title: document.getElementById('resultTitle').textContent, score: document.getElementById('finalScore').textContent,
          stats: document.getElementById('statsLine').textContent};
}"""


RETRY_JS = r"""() => {
  const out = {};
  const press = (type, target, x, y) => target.dispatchEvent(new MouseEvent(type, {clientX: x, clientY: y, bubbles: true}));
  startGame(); MaffsLock.clearTimers();
  const r = canvas.getBoundingClientRect();     // read with the game screen up (on the menu the canvas has no size)
  const at = (b) => [r.left + (160 + 130 * Math.sin(b * Math.PI / 180)) * r.width / 320, r.top + (160 - 130 * Math.cos(b * Math.PI / 180)) * r.height / 320];
  const fire = (a) => { currentAngle = a; drawCompass(); document.getElementById('fireBtn').click(); MaffsLock.clearTimers(); };
  // a miss on the ship 120: a drag begun before Fire, then drags during the feedback; then three hits; then the missed ship
  line = [120, 100, 200, 300, 50, 260]; sunkCount = 0; nextTarget();
  const seq = [];
  currentAngle = 240; drawCompass();
  press('mousedown', canvas, ...at(240));                     // a drag begun before Fire
  document.getElementById('fireBtn').click(); MaffsLock.clearTimers();
  const fired = currentAngle;
  press('mousemove', document, ...at(200)); press('mouseup', document);
  out.frozen_begun = currentAngle === fired;
  press('mousedown', canvas, ...at(270)); press('mousemove', document, ...at(300)); press('mouseup', document);
  out.frozen_same = currentAngle === fired;
  for (let k = 0; k < 3; k++) {                               // the three ships after the miss
    nextTarget(); seq.push(targetBearing); if (k === 0) out.home = currentAngle; fire(targetBearing);
  }
  out.back = [sunkCount];
  nextTarget(); seq.push(targetBearing);                      // the missed ship
  const before = score; fire(targetBearing); out.back.push(sunkCount); out.score_back = score - before;
  nextTarget(); seq.push(targetBearing);                      // then the rest of the line
  out.seq = seq;
  // fewer than three ships left, and one left
  startGame(); MaffsLock.clearTimers(); line = [300, 200, 250]; nextTarget();
  fire((targetBearing + 90) % 360);
  const sh = []; for (let k = 0; k < 3; k++) { nextTarget(); sh.push(targetBearing); fire(targetBearing); }
  out.short = sh;
  startGame(); MaffsLock.clearTimers(); line = [77]; nextTarget(); const o1 = targetBearing; fire((o1 + 90) % 360); nextTarget();
  out.only = [o1, targetBearing];
  // the needle's start: never within 15 degrees of the ship
  const starts = [];
  for (const [cur, t] of [[0, 10], [175, 170], [0, 195], [0, 350], [180, 185]]) {
    startGame(); MaffsLock.clearTimers(); line = [t]; currentAngle = cur; sunkCount = 0; nextTarget(); starts.push(currentAngle);
  }
  out.clear = starts;
  return out;
}"""


def play(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    stats = {}
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
            ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.clock.install()
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof generateBearings === "function" && typeof fire === "function"', timeout=15000)
            page.evaluate('() => { startGame(); MaffsLock.clearTimers(); }')
            # reading and drawing the needle, every whole degree
            left, top, w, h = page.evaluate(RECT_JS)
            pts = []
            for b in range(360):
                pts.append([b] + press_point(b, left, top, w, h))
            for r in page.evaluate(PRESS_JS, pts):
                if r['read'] != r['b']:
                    fails.append('needle: a press at bearing %d reads %r (bearings run clockwise from North)' % (r['b'], r['read']))
                    break
                if not r['along'] or any(r['off']):
                    fails.append('needle: at bearing %d the needle is not drawn along it (along %s, at +90/180/270 %s)' % (r['b'], r['along'], r['off']))
                    break
            north = page.evaluate('() => { const d = ctx.getImageData(Math.round(160 * canvas.width / 320), Math.round((160 - 145 - 3) * canvas.width / 320), 1, 1).data; return [d[0], d[1], d[2]]; }')
            if not (north[0] > 180 and north[1] < 120):
                fails.append('needle: no North marker drawn at the top of the compass (pixel %r)' % north)
            # marking, around the circle
            n_shots = 0
            for t in TARGETS:
                for off in range(-10, 11):
                    n = (t + off) % 360
                    r = page.evaluate(SHOT_JS, [t, n])
                    n_shots += 1
                    d = err(n, t)
                    if r['shown'] != '%03d°' % t:
                        fails.append('display: target %d shows %r' % (t, r['shown']))
                    if d <= 5:
                        p = points(d)
                        want = GOAT if d == 0 else '💥 HIT! Target was %03d° — you were %d° off. +%d points' % (t, d, p)
                        ok = r['msg'] == want and r['score'] == p and r['sunk'] == 1 and r['lives'] == 3
                    else:
                        want = "💣 Depth charge dropped nearby! You were %d° off. Target was %03d°. 2 lives left!" % (d, t)
                        ok = r['msg'] == want and r['score'] == 0 and r['sunk'] == 0 and r['lives'] == 2 and r['next'] >= 1
                    if not ok:
                        fails.append('marking: target %03d, needle %03d (%d° off): %r, score %d, lives %d, expected %r' % (
                            t, n, d, r['msg'], r['score'], r['lives'], want))
                        break
                    if r['why'] != why_line(t):
                        fails.append('reason: target %03d reads %r, expected %r' % (t, r['why'], why_line(t)))
                        break
                    if r['next'] != 1:
                        fails.append('waiting: target %03d, needle %03d: %d Next control(s): every shot must wait on Next' % (t, n, r['next']))
                        break
                    want_c = counter(1 if d <= 5 else 0)
                    if r['before'] != counter(0) or r['counter'] != want_c:
                        fails.append('counter: target %03d, needle %03d (%d° off): reads %r at the start and %r after the shot, expected %r and %r' % (
                            t, n, d, r['before'], r['counter'], counter(0), want_c))
                        break
            # dead on through the real compass: a press at the target's own bearing, then the game's Fire button
            for t in (0, 45, 90, 180, 270, 359, 123):
                page.evaluate('([t]) => { startGame(); MaffsLock.clearTimers(); line = [t]; sunkCount = 0; nextTarget(); }', [t])
                left, top, w, h = page.evaluate(RECT_JS)
                cx, cy = press_point(t, left, top, w, h)
                page.evaluate(PRESS_JS, [[t, cx, cy]])
                r = page.evaluate('() => { const a = currentAngle; document.getElementById("fireBtn").click(); '
                                  'const res = {read: a, msg: document.getElementById("message").textContent, score: score, '
                                  'counter: document.getElementById("sunk").textContent}; MaffsLock.clearTimers(); return res; }')
                if r['read'] != t or r['msg'] != GOAT or r['score'] != 200 or r['counter'] != counter(1):
                    fails.append('marking: a press dead on target %03d through the compass reads %r and gives %r, score %r, counter %r; expected %d, %r, 200, %r' % (
                        t, r['read'], r['msg'], r['score'], r['counter'], t, GOAT, counter(1)))
                    break
            for b, said in enumerate(page.evaluate('() => [...Array(360).keys()].map(whyBearing)')):
                if said != why_line(b):
                    fails.append('reason: bearing %d reads %r, expected %r' % (b, said, why_line(b)))
                    break
            # a hit stays on screen until Next is pressed
            page.evaluate('() => { startGame(); currentAngle = targetBearing; drawCompass(); document.getElementById("fireBtn").click(); }')
            page.clock.run_for(100)   # well under a wrong answer's three seconds: after a hit Next works at once
            held = page.evaluate('() => !!document.querySelector("#nextMount button:disabled")')
            page.clock.run_for(4000)
            if held or not page.locator('#nextMount button').count() or page.evaluate(
                    '() => totalShots !== 1 || !document.getElementById("message").classList.contains("show")'):
                fails.append('waiting: a hit moved on by itself, or its Next was held (%s)' % held)
            else:
                page.locator('#nextMount button').first.click()
                if page.evaluate('() => document.getElementById("message").classList.contains("show") || document.getElementById("whyLine").textContent !== ""'):
                    fails.append('waiting: Next after a hit did not load a fresh target')
            for bs in page.evaluate(SESSION_JS):
                if len(bs) != 24 or any(not isinstance(b, int) or not 0 <= b <= 359 for b in bs) or any(f not in bs for f in FIXED):
                    fails.append('session: bearings %r: expected 24 whole numbers 0..359 including the 16 fixed' % bs)
                    break
            page.evaluate('() => { startGame(); MaffsLock.clearTimers(); }')
            msgs = []
            for _ in range(3):
                page.evaluate('() => { currentAngle = (targetBearing + 180) % 360; drawCompass(); document.getElementById("fireBtn").click(); }')
                msgs.append(page.evaluate('() => document.getElementById("message").textContent'))
                page.clock.run_for(1000)
                page.locator('#nextMount button').first.click()
            lose = page.evaluate('() => ({title: document.getElementById("resultTitle").textContent, stats: document.getElementById("statsLine").textContent, active: document.getElementById("results").classList.contains("active")})')
            lose['msgs'] = msgs
            want_last = 'HIT! Surface ships locked onto your position.'
            if (len(lose['msgs']) != 3 or 'Depth charge dropped nearby!' not in lose['msgs'][0] or "They're getting closer!" not in lose['msgs'][1]
                    or want_last not in lose['msgs'][2] or lose['title'] != 'Submarine Destroyed!' or not lose['active']
                    or '0 ships sunk from 3 torpedoes' not in lose['stats'] or 'Accuracy: 0%' not in lose['stats']):
                fails.append('flow: three misses read %r, then %r / %r' % (lose['msgs'], lose['title'], lose['stats']))
            offs = [(k % 11) - 5 for k in range(20)]
            win = page.evaluate(WIN_JS, offs)
            total = sum(points(abs(o)) for o in offs)
            if win['title'] != 'All Ships Sunk!' or win['score'] != str(total) or '20 ships sunk from 20 torpedoes' not in win['stats'] \
                    or 'Accuracy: 100%' not in win['stats']:
                fails.append('flow: twenty hits end %r, score %r (expected %d), %r' % (win['title'], win['score'], total, win['stats']))
            if win['counters'] != [counter(k) for k in range(1, 21)]:
                fails.append('counter: the twenty hits read %r, expected "1 / 20" .. "20 / 20"' % win['counters'])
            # BEARING-RETRY (Jon, 1 Jan 2027): the needle is frozen from Fire until the next ship is up; a miss goes back in the line three
            # ships later and the needle to north; no ship starts with the needle within 15 degrees of it
            rt = page.evaluate(RETRY_JS)
            if rt['frozen_same'] is not True or rt['frozen_begun'] is not True:
                fails.append('retry: the needle moved after Fire (a drag during the feedback: %s; a drag begun before Fire: %s)' % (rt['frozen_same'], rt['frozen_begun']))
            if rt['seq'] != [100, 200, 300, 120, 50]:
                fails.append('retry: after a miss on 120 the ships came in the order %r; expected 100, 200, 300, 120 (three ships later), 50' % rt['seq'])
            if rt['home'] != 0:
                fails.append('retry: the needle starts at %r after a miss, expected 0 (north)' % rt['home'])
            if rt['back'] != [3, 4] or rt['score_back'] != 200:
                fails.append('retry: the returned ship is not a full shot (sunk %r, score %r; expected 3 then 4 ships and +200)' % (rt['back'], rt['score_back']))
            if rt['short'] != [200, 250, 300] or rt['only'] != [77, 77]:
                fails.append('retry: a miss with fewer than three ships left, or with one left, put it back wrongly (%r, %r)' % (rt['short'], rt['only']))
            if rt['clear'] != [180, 0, 0, 180, 0]:
                fails.append('retry: the needle start for targets 010, 170, 195, 350 and 185 (from 0, 175, 0, 0, 180) is %r; expected 180, 0, 0, 180, 0' % rt['clear'])
            # SWEEP-1 (bearing-blitz-s1-002, R1): "Survived with 1 life", "... 2 lives"
            for lives, want in ((1, 'Survived with 1 life'), (2, 'Survived with 2 lives')):
                surv = page.evaluate(SURV_JS, lives)
                if want not in surv['stats'] or 'Survived with 1 lives' in surv['stats']:
                    fails.append('flow: twenty hits with %d life left read %r, expected %r' % (lives, surv['stats'], want))
            # SWEEP-1 (bearing-blitz-s1-001, -003, R6, R2): no death imagery, and the start screen says a miss repeats the target
            page.evaluate('() => { show("menu"); }')
            menu = page.inner_text('#menu')
            first = page.evaluate('() => { const m = document.querySelector("#menu .menu-info"); const s = m.firstElementChild; '
                                  'return {tag: s ? s.tagName : null, text: s ? s.textContent : null, lead: m.textContent.trim().split("\\n")[0].trim()}; }')
            if first['tag'] != 'STRONG' or first['text'] != START_LINE or first['lead'] != START_LINE:
                fails.append('start: the start screen\'s first line reads %r (%s), expected %r in bold' % (first['lead'], first['tag'], START_LINE))
            if 'Fire first.' not in menu or 'Fire or die' in menu:
                fails.append('start: the subtitle must read "Fire first." (SR-14: no "Fire or die", bearing-blitz-s1-001)')
            if 'Miss one and it comes back later.' not in menu or 'same target again' in menu:
                fails.append('start: the start screen must say "Miss one and it comes back later." (BEARING-RETRY; bearing-blitz-s1-003)')
            for bad in ('💀', 'DESTROYED!'):
                if bad in html:
                    fails.append('start: the page still carries %r (SR-14 death imagery, bearing-blitz-s1-005)' % bad)
            if errors:
                fails.append('page errors: %s' % '; '.join(errors[:3]))
            browser.close()
            stats = {'shots': n_shots}
    finally:
        proc.terminate()
        proc.wait()
    return stats


PLANTS = [
    ('s1-001: "Fire or die" back', 'start:', [("Fire first.</div>", "Fire or die.</div>")]),
    ('s1-005: the skull and DESTROYED back', 'start:', [("msg.textContent='HIT! Surface", "msg.textContent='💀 DESTROYED! Surface")]),
    ('s1-002: "Survived with 1 lives" back', 'flow:', [("(livesLeft===1?' life':' lives')", "' lives'")]),
    ('s1-003: a returning target not mentioned', 'start:', [(" Miss one and it comes back later.", "")]),
    ('the needle can be dragged after Fire', 'retry:', [("canvas.addEventListener('mousedown',e=>{if(needleFrozen)return;", "canvas.addEventListener('mousedown',e=>{"),
                                                      ("if(dragging&&!needleFrozen){currentAngle", "if(dragging){currentAngle")]),
    ('a missed ship never comes back', 'retry:', [("line.splice(Math.min(RETRY_GAP,line.length),0,targetBearing);", "")]),
    ('a missed ship comes back at once', 'retry:', [("const RETRY_GAP=3,", "const RETRY_GAP=0,")]),
    ('a missed ship comes back after one ship', 'retry:', [("const RETRY_GAP=3,", "const RETRY_GAP=1,")]),
    ('the needle not sent back to north after a miss', 'retry:', [("needleHome=true;   //", "needleHome=false;   //")]),
    ('the needle allowed to start on the ship', 'retry:', [("if(gap<=START_CLEAR){", "if(false){")]),
    ('a tolerance of 8 degrees', 'marking:', [("const TOLERANCE=5,MAX_TARGETS=20;", "const TOLERANCE=8,MAX_TARGETS=20;")]),
    ('no wrap at 0/360 (359 is 359 off 0)', 'marking:', [("if(diff>180)diff=360-diff;", "")]),
    ('the 100-point band at 2 degrees', 'marking:', [("else if(diff<=3)pts=100;", "else if(diff<=2)pts=100;")]),
    ('a wrong figure in the hit message', 'marking:', [("'° — you were '+diff+'° off.", "'° — you were '+(diff+1)+'° off.")]),
    ('bearings read anticlockwise from East', 'needle:', [("let angle=Math.atan2(x,-y)*180/Math.PI;", "let angle=Math.atan2(-y,x)*180/Math.PI;")]),
    ('the needle drawn a quarter turn out', 'needle:', [("const needleRad=(currentAngle-90)*Math.PI/180;", "const needleRad=(currentAngle)*Math.PI/180;")]),
    ('the target shown as the back bearing', 'display:',
     [("document.getElementById('targetBearing').textContent=pad3(targetBearing)+'°';",
       "document.getElementById('targetBearing').textContent=pad3((targetBearing+180)%360)+'°';")]),
    ('a fixed bearing dropped from the session', 'session:', [("const fixed=[0,30,45,60,", "const fixed=[0,30,60,")]),
    ('0 degrees off scoring 150', 'marking:', [("if(diff===0)pts=200;", "if(diff===0)pts=150;")]),
    ('the GOAT message shown at 1 degree off', 'marking:', [("msg.textContent=diff===0", "msg.textContent=diff<=1")]),
    ('the counter missing "/ 20"', 'counter:', [("textContent=sunkCount+' / '+MAX_TARGETS", "textContent=String(sunkCount)")]),
    ('a hit moving on by itself', 'waiting:',
     [("    MaffsNext.wrong({mount:document.getElementById('nextMount'),onAdvance:nextTarget,floorMs:0});", "    MaffsLock.timer(nextTarget,1800);")]),
    ('the reason counting from the wrong compass point', 'reason:', [("const card=Math.floor(b/90)", "const card=Math.round(b/90)")]),
    ('the start screen saying 21 torpedoes', 'start:', [("(MAX_TARGETS+2)", "(MAX_TARGETS+1)")]),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    bc.shard_args(ap)
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    # The units: the base run on the real page, then each plant (dropped by --no-selftest or --against, as before).
    units = ['base run']
    if not args.no_selftest and not args.against:
        units += ['plant: ' + what for what, _, _ in PLANTS]
    shard = bc.Shard(__file__, args)
    mine = shard.pick(units)
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    if 'base run' in mine:
        with shard.unit('base run'):
            st = play(fails, html)
            print('%s: all 360 bearings pressed on the compass and read back with the needle drawn; %d shots marked over %d targets at -10..+10 '
                  'degrees; sessions and both end flows played in Chromium' % (SLUG, st.get('shots', 0), len(TARGETS)))
    ok = True
    for what, tag, edits in PLANTS:
        if 'plant: ' + what not in mine:
            continue
        with shard.unit('plant: ' + what):
            bad = [o for o, n in edits if html.count(o) != 1]
            if bad:
                print('  self-test %-58s *** CANNOT PLANT (%r) ***' % (what, bad[0][:60]))
                ok = False
                continue
            planted = html
            for o, n in edits:
                planted = planted.replace(o, n)
            rep = []
            play(rep, planted)
            found = [f for f in rep if f.startswith(tag)]
            ok = ok and bool(found)
            print('  self-test %-58s %s' % (what, ('caught: ' + found[0][:100]) if found else '*** MISSED ***'))
    for f in fails[:40]:
        print('FAIL  ' + f[:400])
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
