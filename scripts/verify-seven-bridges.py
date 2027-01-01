#!/usr/bin/env python3
# ci-line: E2 | Seven Bridges (every puzzle's answer recomputed from its edges, no edge drawn through a vertex it does not join, the solution animation stops at Next; Chromium) |
"""Seven Bridges: every puzzle's answer follows from its edges, its drawing shows those edges, and nothing
from one puzzle reaches the next.

The game deals 10 graphs a session from three banks (ks3, gcse, alevel). The student traces an Eulerian path
or declares the graph impossible; a wrong "Impossible" shows the solution, animated, under the Next control.
The tranche 4 audit of 6 Oct 2026 found (contract LISTED-HIGH, 9 Oct 2026):
  seven-bridges-t4-001  the solution animation was never cancelled and traced onto the next puzzle, which then
                        opened part-drawn and unsolvable. Fixed on main by F1 batch 9 (its timers are MaffsLock
                        timers, and the Next control's advance cancels them); this verifier keeps it fixed.
  seven-bridges-t4-002  al_15's E sat at the midpoint of AC and BD, so edges A-C and B-D were drawn through E:
                        the screen showed four odd vertices where the data has none.
  Jon's ruling (9 Oct 2026, 18:03): the same fault, edges grazing a vertex's disc at 19.8-21.1 px, in al_10
  (A-C by B, B-D by C), al_18 (E-G by F) and al_21 (K-O by B, B-W by O) is fixed too: CLEAR rose to 28 px and
  each layout now mirrors its own other half (B and C, B and O up 20 px; F down 30 px). Edges unchanged.

Checks:
  every puzzle: degrees from its edges give its oddVertices, hasEulerianPath (connected, 0 or 2 odd) and
  hasEulerianCircuit; its sampleSolution uses every edge exactly once (an Euler circuit when it says so);
  every edge, drawn as the page draws it (a line, or a curve for parallel edges), passes no vertex it does not
  join by less than CLEAR px (28: the current vertex's disc and stroke, and half an edge's width);
  in Chromium (390x844, the real timers), on one level (the animation is one function for all three): a wrong
  "Impossible" on a possible puzzle, Next pressed while its solution is still being drawn, and the next puzzle
  must open with nothing traced, and stay so.
A self-test plants al_15's old E, al_10's, al_18's and al_21's old vertices, and a raw setTimeout in the animation (main before F1 batch 9); each must FAIL.

    python scripts/verify-seven-bridges.py [--no-selftest] [--against FILE]
"""
import argparse
import json
import math
import os
import re
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'seven-bridges'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
BANKS = {'ks3': 'KS3_PUZZLES', 'gcse': 'GCSE_PUZZLES', 'alevel': 'ALEVEL_PUZZLES'}
# px between an edge and the centre of a vertex it does not join. The drawing sets it: the current vertex is a disc
# of radius 24 with a 4 px stroke (26 px out), and an edge is at most 4 px wide (2 px each side), so an edge nearer
# than 28 px can touch a vertex on screen (Jon, 9 Oct 2026, 18:03). Measured on main: the five grazes in al_10, al_18
# and al_21 at 19.8-21.1 px; every other edge 28.1 px (gcse_10) or more.
CLEAR = 28


def banks(html):
    out = {}
    for lv, name in BANKS.items():
        m = re.search(r'const %s = (\[.*?\]);\n' % name, html)
        out[lv] = json.loads(m.group(1)) if m else None
    return out


def drawn(p):
    """Each edge as the page draws it (renderGraph): [(edge, [points])]."""
    V = {v['id']: (v['x'], v['y']) for v in p['vertices']}
    count, index = Counter(), []
    for e in p['edges']:
        k = '-'.join(sorted(e))
        index.append(count[k])
        count[k] += 1
    out = []
    for i, e in enumerate(p['edges']):
        (x1, y1), (x2, y2) = V[e[0]], V[e[1]]
        total = count['-'.join(sorted(e))]
        if total > 1:
            dx, dy = x2 - x1, y2 - y1
            dist = math.hypot(dx, dy)
            c = (index[i] - (total - 1) / 2) * min(60, dist * 0.4)
            cx, cy = (x1 + x2) / 2 - dy / dist * c, (y1 + y2) / 2 + dx / dist * c
            pts = [((1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t * t * x2,
                    (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t * t * y2) for t in (k / 200 for k in range(201))]
        else:
            pts = [(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t) for t in (k / 200 for k in range(201))]
        out.append((e, pts))
    return out


def connected(p):
    used = {v for e in p['edges'] for v in e}
    if not used:
        return True
    seen, todo = set(), [next(iter(used))]
    while todo:
        v = todo.pop()
        if v in seen:
            continue
        seen.add(v)
        todo += [b if a == v else a for a, b in p['edges'] if v in (a, b)]
    return seen == used


def check_bank(fails, bk):
    for lv in BANKS:
        if not bk.get(lv):
            fails.append('%s: bank not found' % lv)
            continue
        for p in bk[lv]:
            w = '%s %s' % (lv, p['id'])
            V = {v['id']: (v['x'], v['y']) for v in p['vertices']}
            deg = Counter(v for e in p['edges'] for v in e)
            odd = sorted(v for v in V if deg[v] % 2)
            path = connected(p) and len(odd) in (0, 2)
            if sorted(p['oddVertices']) != odd:
                fails.append('%s: oddVertices %s, the edges give %s' % (w, p['oddVertices'], odd))
            if p['hasEulerianPath'] != path or p['hasEulerianCircuit'] != (path and not odd):
                fails.append('%s: hasEulerianPath %s / Circuit %s, the edges give %s / %s'
                             % (w, p['hasEulerianPath'], p['hasEulerianCircuit'], path, path and not odd))
            sol = p.get('sampleSolution')
            if path:
                left = Counter(tuple(sorted(e)) for e in p['edges'])
                ok = bool(sol) and len(sol) == len(p['edges']) + 1
                for a, b in zip(sol or [], (sol or [])[1:]):
                    k = tuple(sorted((a, b)))
                    ok = ok and left[k] > 0
                    left[k] -= 1
                if not ok or (p['hasEulerianCircuit'] and sol[0] != sol[-1]):
                    fails.append('%s: sampleSolution %s does not use every edge exactly once' % (w, sol))
            for e, pts in drawn(p):
                for vid, (x, y) in V.items():
                    if vid in e:
                        continue
                    d = min(math.hypot(x - px, y - py) for px, py in pts)
                    if d < CLEAR:
                        fails.append('%s: edge %s-%s is drawn %.0f px from %s, a vertex it does not join (t4-002)'
                                     % (w, e[0], e[1], d, vid))


DEGREE_JS = """() => { const out = [];
  // #1436 change 1: after marking, each vertex's degree is on a solid card, 4.5 to 1, clear of every island's letter, every bridge line and
  // every other card, and at least 12 CSS px tall at this window (390 px wide).
  const lum = c => { const m = c.match(/[\\d.]+/g).map(Number).slice(0, 3).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * m[0] + .7152 * m[1] + .0722 * m[2]; };
  for (const lv in PUZZLE_BANKS) PUZZLE_BANKS[lv].forEach(q => {
    S.level = lv; startGame(); S.session = [q]; S.idx = 0; loadPuzzle(0); toGraph(); renderDegreeLabels();
    const svg = document.querySelector('#svgWrap svg'), cards = [...svg.querySelectorAll('.degree-card')], sc = svg.getScreenCTM().a;
    if (cards.length !== q.vertices.length) { out.push(q.id + ': ' + cards.length + ' cards for ' + q.vertices.length + ' vertices'); return; }
    const rects = cards.map(c => { const r = c.querySelector('rect'); return { x: +r.getAttribute('x'), y: +r.getAttribute('y'), w: +r.getAttribute('width'), h: +r.getAttribute('height') }; });
    cards.forEach((c, i) => {
      const r = rects[i], t = c.querySelector('text'), tb = t.getBoundingClientRect();
      const a = lum(getComputedStyle(c.querySelector('rect')).fill), b = lum(getComputedStyle(t).fill), ratio = (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
      if (ratio < 4.5) out.push(q.id + ': a degree card is ' + ratio.toFixed(1) + ' to 1');
      const vbx = svg.viewBox.baseVal; if (r.x < vbx.x - .5 || r.y < vbx.y - .5 || r.x + r.w > vbx.x + vbx.width + .5 || r.y + r.h > vbx.y + vbx.height + .5) out.push(q.id + ': a degree card is outside the drawing');
      if (tb.height < 12) out.push(q.id + ': the degree text is ' + tb.height.toFixed(1) + ' px tall');
      q.vertices.forEach(v => { const dx = Math.max(r.x - v.x, 0, v.x - (r.x + r.w)), dy = Math.max(r.y - v.y, 0, v.y - (r.y + r.h)); if (Math.hypot(dx, dy) < 20) out.push(q.id + ': a degree card covers island ' + v.id); });
      rects.forEach((o, j) => { if (j > i && r.x < o.x + o.w && o.x < r.x + r.w && r.y < o.y + o.h && o.y < r.y + r.h) out.push(q.id + ': two degree cards overlap'); });
      svg.querySelectorAll('.edge-line').forEach(e => { const L = e.getTotalLength(); for (let k = 0; k <= 40; k++) { const pt = e.getPointAtLength(L * k / 40);
        if (pt.x > r.x - 1 && pt.x < r.x + r.w + 1 && pt.y > r.y - 1 && pt.y < r.y + r.h + 1) { out.push(q.id + ': a degree card sits on a bridge line'); break; } } });
    });
  });
  return [...new Set(out)]; }"""

MAP_JS = """() => { const out = [];
  // SETTINGS-THREE 1: the picture must not lie. Every island (its drawn ground, radius r) keeps clear of every bridge that does not stop
  // there: the bridge's full width (deck 10 + its outline, 7.5 each side) and the island's radius, measured along the drawn paths;
  // and every island is at least 44 CSS px across at this 390 px window, so it can be tapped.
  selectLevel('ks3'); startGame();
  let minTap = 1e9, minTapId = '';
  for (const lv in PUZZLE_BANKS) for (const p of PUZZLE_BANKS[lv]) {
    S.puzzle = p; S.path = []; S.traversedEdges = []; renderGraph();
    const svg = document.querySelector('#svgWrap svg');
    const isl = [...svg.querySelectorAll('.isl-ground')], edges = [...svg.querySelectorAll('.edge-line')];
    if (isl.length !== p.vertices.length || edges.length !== p.edges.length) { out.push(p.id + ': ' + isl.length + ' islands and ' + edges.length + ' bridges drawn for ' + p.vertices.length + ' vertices and ' + p.edges.length + ' edges'); continue; }
    isl.forEach((g, vi) => { const v = p.vertices[vi], w = g.getBoundingClientRect().width;
      if (w < minTap) { minTap = w; minTapId = p.id + ' ' + v.id; }
      edges.forEach((el, i) => { const e = p.edges[i]; if (e[0] === v.id || e[1] === v.id) return; const L = el.getTotalLength();
        for (let k = 0; k <= 80; k++) { const pt = el.getPointAtLength(L * k / 80), d = Math.hypot(pt.x - v.x, pt.y - v.y) - (+g.getAttribute('r')) - 7.5;
          if (d < 0) { out.push(p.id + ': island ' + v.id + ' covers or touches the bridge ' + e.join('-') + ' by ' + (-d).toFixed(1) + ' units'); break; } } }); });
  }
  if (minTap < 43.5) out.push('an island is ' + minTap.toFixed(1) + ' px across at 390 px wide (' + minTapId + '), under the 44 px to tap: move that layout\\'s vertices, never its edges');
  return out; }"""

KOENIGSBERG_JS = """() => { const out = [];
  for (const lv in PUZZLE_BANKS) {
    const ks = PUZZLE_BANKS[lv].filter(q => q.koenigsberg);
    if (ks.length !== 1) { out.push(lv + ': ' + ks.length + ' Konigsberg puzzles in the bank, not one'); continue; }
    const k = ks[0], deg = {}; for (const [a, b] of k.edges) { deg[a] = (deg[a] || 0) + 1; deg[b] = (deg[b] || 0) + 1; }
    const key = k.edges.map(e => e.slice().sort().join('')).sort().join(',');
    if (k.edges.length !== 7 || key !== 'AC,AC,AD,BC,BC,BD,CD' || deg.C !== 5 || deg.A !== 3 || deg.B !== 3 || deg.D !== 3 || k.hasEulerianPath || k.hasEulerianCircuit || k.oddVertices.length !== 4)
      out.push(lv + ': the Konigsberg puzzle is not Euler\\'s (A-C twice, B-C twice, C-D, A-D, B-D; degrees C 5, A, B, D 3; impossible)');
    for (let r = 0; r < 30; r++) {
      S.level = lv; startGame();
      const last = S.session[9], others = S.session.slice(0, 9);
      if (S.session.length !== 10 || !last.koenigsberg || others.some(q => q.koenigsberg) || new Set(S.session.map(q => q.id)).size !== 10) { out.push(lv + ': run ' + r + ' is not nine others then Konigsberg last'); break; }
    }
    // marked: its own line, in plain words
    S.level = lv; startGame(); MaffsLock.newSession(); MaffsLock.screen(gameEl()); S.puzzle = k; S.scores = []; S.hintsUsed = 0; S.puzzleIdx = 9; S.session[9] = k; loadPuzzle(); declareImpossible();
    const t = document.getElementById('statusMsg').textContent;
    if (!t.includes('These are the seven bridges of K\\u00f6nigsberg. In 1736 Euler proved nobody could cross them all exactly once.')) out.push(lv + ': no Konigsberg line after marking: ' + t.slice(0, 80));
    if (!document.getElementById('svgWrap').classList.contains('graph-mode')) out.push(lv + ': the map did not become the graph after marking');
  }
  // the words while playing: bridges and islands
  selectLevel('ks3'); startGame(); const bar = document.getElementById('edgeCount').textContent;
  if (!/^0 of \\d+ bridges$/.test(bar)) out.push('the count reads "' + bar + '", not "0 of N bridges"');
  showHint(); const h1 = document.getElementById('hintText').textContent;
  if (!/bridges at each island/.test(h1) || /vertex|vertices|lines/.test(h1)) out.push('hint 1 is not in bridges and islands: ' + h1);
  return out; }"""


STALE_JS = """(lv) => { S.level = lv; startGame();
  const bank = PUZZLE_BANKS[lv];
  const poss = bank.find(q => q.hasEulerianPath && q.sampleSolution && q.sampleSolution.length > 6);
  S.session[0] = poss; S.session[1] = bank.find(q => q !== poss); S.puzzleIdx = 0; loadPuzzle();
  return [poss.id, S.session[1].id]; }"""


S1 = (('hint 1', 'Hint 1:</strong> Count the bridges at each island (two bridges to the same island count as two). How many islands have an odd number?',
        'Hint 1 must say to count the bridges at each island, two bridges to one island counting as two (R3, seven-bridges-s1-001; SETTINGS-THREE 1 words)'),
      ('rules', 'You may finish at a different island from where you started',
       'the rules must say a route can end away from where it began (R2, seven-bridges-s1-002)'),
      ('feedback', ', and a path exists when there are 0 or 2.',
       'the wrong-IMPOSSIBLE feedback must give the rule as well as the count (R3, seven-bridges-s1-004)'))


def check_text(fails, html):
    for tag, need, why in S1:
        if need not in html:
            fails.append('%s: %s' % (tag, why))


def play(fails, html):
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={'width': 390, 'height': 844})
            ctx.add_init_script(bc.NO_NEXT_FLOOR_INIT)       # Next at once; the animation keeps its real timing
            page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
            ctx.route(lambda url: not url.startswith(base), lambda route: route.abort())
            ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
                status=200, content_type='text/html; charset=utf-8', body=html))
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof PUZZLE_BANKS !== "undefined"', timeout=15000)
            for lv in ('ks3',):
                first, second = page.evaluate(STALE_JS, lv)
                time.sleep(0.4)                              # MaffsLock's fresh window on a new puzzle
                page.evaluate('() => declareImpossible()')
                time.sleep(1.8)                              # the animation starts after 1 s, a step every 300 ms
                mid = page.evaluate('() => S.path.length')
                # Count every redraw of the graph from here: a stale animation step redraws it with no input.
                page.evaluate('() => { const f = renderGraph; window.__draws = 0;'
                              ' renderGraph = function () { window.__draws++; return f.apply(this, arguments); }; }')
                page.locator('#nextMount button').first.click()
                time.sleep(0.2)
                opened = page.evaluate('() => window.__draws')
                time.sleep(2.5)                              # long enough for several more animation steps
                now, traced, edges, draws = page.evaluate(
                    '() => [S.puzzle.id, S.path.length, S.traversedEdges.length, window.__draws]')
                if mid == 0:
                    fails.append('%s (t4-001): %s\'s solution was not being drawn when Next was pressed' % (lv, first))
                if now != second or traced or edges or draws != opened:
                    fails.append('%s (t4-001): after Next on %s, %s opened with %d vertices and %d edges traced, and '
                                 'was redrawn %d times with no input' % (lv, first, now, traced, edges, draws - opened))
            # SR-36 (FEEDBACK-TEACHES): a solved puzzle says why a path exists, from this graph's own degrees.
            got = page.evaluate('''() => { animateSuccess = done => done(); const out = [];   // no flash: the message is read at once
              for (const lv in PUZZLE_BANKS) for (const p of PUZZLE_BANKS[lv]) {
                const deg = {}; for (const [a, b] of p.edges) { deg[a] = (deg[a] || 0) + 1; deg[b] = (deg[b] || 0) + 1; }
                const odd = Object.keys(deg).filter(v => deg[v] % 2).sort();
                if (odd.length > 2) continue;
                MaffsLock.newSession(); MaffsLock.screen(gameEl()); if (window.MaffsNext) MaffsNext.clear(document.getElementById('nextMount'));
                S.puzzle = p; S.scores = []; S.hintsUsed = 0; puzzleSolved();
                const t = document.getElementById('statusMsg').textContent;
                const want = odd.length ? 'Only ' + odd.join(' and ') : 'Every vertex has an even degree';
                const got = odd.length ? (t.match(/Only (\\w+) and (\\w+) have an odd/) || []).slice(1).sort().join(' and ') : '';
                if (odd.length ? got !== odd.join(' and ') : !t.includes(want)) out.push(p.id + ': ' + t);
              }
              return out; }''')
            for m in got[:10]:
                fails.append('SR-36: a solved puzzle gives no right reason: %s' % m)
            for m in page.evaluate(MAP_JS)[:12]:
                fails.append('map: %s' % m)
            for m in page.evaluate(DEGREE_JS)[:10]:
                fails.append('degree cards: %s' % m)
            for m in page.evaluate(KOENIGSBERG_JS)[:8]:
                fails.append('koenigsberg: %s' % m)
            browser.close()
            if errors:
                fails.append('page errors: %s' % '; '.join(errors[:3]))
    finally:
        proc.terminate()
        proc.wait()


# (the text the failure must start with, what is planted, today's text, main's text before the fix).
PLANTS = [
    ('hint 1', 's1-001: Hint 1 says "connections"', "Hint 1:</strong> Count the bridges at each island (two bridges to the same island count as two). How many islands have an odd number?'",
     "Hint 1:</strong> Count the connections at each island. How many have an odd number?'"),
    ('SR-36', 'SR-36: a solved puzzle with no reason', "'<p>' + why + '</p>' +", "",),
    ('rules', 's1-002: the rules never say a route can end elsewhere', '. You may finish at a different island from where you started', ''),
    ('feedback', 's1-004: the wrong-IMPOSSIBLE feedback gives no rule', ', and a path exists when there are 0 or 2.', '.'),
    ('alevel al_15', "t4-002: al_15's E at the midpoint of AC and BD",
     '{"id":"E","x":300,"y":150}],"edges":[["A","B"],["B","C"],["C","D"],["D","A"],["A","E"]',
     '{"id":"E","x":300,"y":200}],"edges":[["A","B"],["B","C"],["C","D"],["D","A"],["A","E"]'),
    ('alevel al_10', "al_10's old vertices (A-C, B-D grazing B and C)", '[{"id":"A","x":110,"y":130},{"id":"B","x":250,"y":30},{"id":"C","x":400,"y":40},{"id":"D","x":550,"y":170},{"id":"E","x":530,"y":280},{"id":"F","x":430,"y":370},{"id":"G","x":250,"y":370},{"id":"H","x":170,"y":270}]', '[{"id":"A","x":100,"y":100},{"id":"B","x":250,"y":60},{"id":"C","x":400,"y":60},{"id":"D","x":550,"y":100},{"id":"E","x":550,"y":280},{"id":"F","x":400,"y":340},{"id":"G","x":250,"y":340},{"id":"H","x":100,"y":280}]'),
    ('alevel al_18', "al_18's F at y 390 (E-G grazing it)",
     '{"id":"E","x":450,"y":370},{"id":"F","x":300,"y":420}',
     '{"id":"E","x":450,"y":370},{"id":"F","x":300,"y":390}'),
    ('alevel al_21', "al_21's old vertices (K-O, B-W grazing B and O)", '[{"id":"K","x":100,"y":120},{"id":"B","x":220,"y":0},{"id":"O","x":390,"y":-20},{"id":"W","x":500,"y":110},{"id":"G","x":510,"y":220},{"id":"V","x":380,"y":330},{"id":"P","x":210,"y":340},{"id":"E","x":90,"y":250}]', '[{"id":"K","x":80,"y":100},{"id":"B","x":220,"y":60},{"id":"O","x":380,"y":60},{"id":"W","x":520,"y":100},{"id":"G","x":520,"y":280},{"id":"V","x":380,"y":340},{"id":"P","x":220,"y":340},{"id":"E","x":80,"y":280}]'),
    ('map', 'SETTINGS-THREE 1: every island one fixed size (covers a bridge it does not join)',
     'islandR[v.id] = Math.max(19, Math.min(38, c - BR_HW - BR_OUT - 1));', 'islandR[v.id] = 38;'),
    ('degree cards', '#1436: a degree card with no contrast', ".deg-card{fill:var(--sb-paper)", ".deg-card{fill:var(--sb-ink)"),
    ('degree cards', '#1436: degree cards on their islands', "rr = 40 + ring * 22", "rr = 0"),
    ('koenigsberg', "SETTINGS-THREE 1: Konigsberg not dealt last", ".concat(bank.filter(function(q) { return q.koenigsberg; }))", ""),
    ('ks3 (t4-001)', 't4-001: the animation on a raw setTimeout (before F1 batch 9)',
     '      MaffsLock.timer(nextStep, delay);\n    }\n  }\n\n  nextStep();',
     '      setTimeout(nextStep, delay);\n    }\n  }\n\n  nextStep();'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    bk = banks(html)
    check_bank(fails, bk)
    check_text(fails, html)
    play(fails, html)
    print('%s: %d puzzles, every answer recomputed and every edge measured; Next during a solution, in Chromium'
          % (SLUG, sum(len(v or []) for v in bk.values())))
    ok = True
    if not args.no_selftest and not args.against:
        for tag, what, new, old in PLANTS:
            if html.count(new) != 1:
                print('  self-test %-46s *** CANNOT PLANT (%d) ***' % (what, html.count(new)))
                ok = False
                continue
            planted = html.replace(new, old)
            rep = []
            check_bank(rep, banks(planted))
            check_text(rep, planted)
            if not any(f.startswith(tag) for f in rep):
                play(rep, planted)
            hit = [f for f in rep if f.startswith(tag)]
            ok = ok and bool(hit)
            print('  self-test %-46s %s' % (what, ('caught: ' + hit[0][:110]) if hit else '*** MISSED ***'))
    for f in fails:
        print('FAIL  ' + f)
    if not ok:
        print('FAIL  self-test: a planted fault was not caught')
    print('FAILED' if fails or not ok else 'PASS')
    return 1 if fails or not ok else 0


if __name__ == '__main__':
    sys.exit(main())
