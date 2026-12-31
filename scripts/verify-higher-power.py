#!/usr/bin/env python3
# ci-line: B2 | Higher Power (Pairs: two cards match exactly when they are worth the same; Higher or Lower: every card's label, expression and value inside its face at three phone sizes, normal and Aa, and two laptop sizes; Pairs on big screens only: greyed out with the reason at four phone sizes, and at five tablet and laptop sizes, normal and Aa, every card's text inside its face at 14 px or more with the 20 cards on one screen; the reveal: Higher or Lower turns the hidden card to the face that shows its value; in Chromium) |
"""Higher Power. Pairs mode: two cards match exactly when they are worth the same. Higher or Lower: every card
sits inside its face on a phone and a laptop, and the hidden card turns over to show its value. Pairs is a
big-screen game: on a phone it is greyed out and says why; on a tablet or laptop every card's text is inside its
face at 14 px or more and the whole grid is on one screen.

Pairs deals 10 cards from the level's pool as 20 face-down cards: each card's expression and its value. The
tranche 2 audit of 6 Oct 2026 found the match decided by the deal's pairId, not by value: 2^8 turned over with
the 256 belonging to 4^4 was rejected, though the two 256 cards look identical (also the two golden-ratio
cards, the two zeros and the two pi^2/6 cards; higher-power-t2-001, HIGH; contract LISTED-HIGH, 9 Oct 2026:
match by value, so 2^8 with any card worth 256 is a match).

What each card is worth, independently of the game's rule: its stored value when finite; the two cards stored as
Infinity are told apart by what they are (WORTH): a googolplex is finite, the harmonic series diverges.
Checks, every level, in Chromium (390x844), each pair turned over through pairsFlip() and the match read from
the cards' state: every card's expression with its own value card matches; every card with every other card
worth the same (its value card and its expression card) matches; every card with the card nearest to it in
value but worth something else does not, nor a googolplex with infinity. Cards that look the same must be
worth the same. A perfect number's fact lists exactly its proper divisors (SWEEP-1, 13 Oct 2026).

Card fit (contract HIGHER-POWER-PHONE, 1 Dec 2026). Stacked on a phone, a Higher or Lower card had only a minimum
height, so its absolutely placed faces collapsed to their padding and the label, expression and value were drawn
outside the card; a long description (KaTeX \\text, which never wraps) also ran off both sides. Checked in Chromium,
in the real text faces (scripts/fonts/), at 320x568, 375x667 and 390x844, in normal and Aa mode, and at 1280x720 and
1366x768 in normal mode (contract HIGHER-POWER-PAIRS: the wrap rule was inside the phone block only, so the chessboard
card's description ran off its card on a laptop), for every card of
every level and the cards RAZOR_PAIRS defines, as the left card and as the revealed right card (drawn by the
page's own revealRightCard(), which holAnswer() calls; holAnswer itself is not called here, so nothing is
logged): the face fills its card; the label, the expression and the value, with every KaTeX box inside them, lie
inside the face; the face is at least as tall as its content and padding; the value is on one line. Once per
size and mode: the flip turns the right card (rotateY), and a new pair starts unturned. On the revealed right
card the face measured is the one turned to the viewer after the turn (as the reveal check finds it).

Reveal (contract HIGHER-POWER-REVEAL, 1 Dec 2026). The right card's value sat on the face that the turn takes
away, and a "?" face came round instead, so a student never saw the number they had guessed about. Checked in
Chromium at 390x844 and 1280x720, in normal and Aa mode, for every card of every level (and RAZOR_PAIRS's own) as
the hidden card. A face is turned to the viewer when its own transform combined with the turning inner's is a
rotation of 0 (mod 360) about the vertical; every face must hide its back. At rest: exactly one face is turned
to the viewer, and it shows the card's expression and "???". Then Higher or Lower is pressed through the page's
own button (alternately), the turn is waited for, and: exactly one face is turned to the viewer, it is not the
at-rest face, the browser's own hit test at the card's centre lands on it, and it shows the card's expression
and its value, each compared as text with KaTeX's own rendering of the card's display and valueDisplay (no
"???"). Every card is turned with prefers-reduced-motion set (the page's own rule makes the turn instant), and
the first card of each level also with motion, waiting for the 0.6 s turn to end.

Pairs big (contract HIGHER-POWER-PAIRS-BIG, 1 Dec 2026; it replaces HIGHER-POWER-PAIRS's Pairs fit, whose floor
of "no smaller text than now" kept every card's text at 8.4 px). Jon's ruling: Pairs is for big screens only.
Checked in Chromium, in the real text faces, in normal and Aa mode.
(a) The gate, at 320x568, 375x667, 390x844 and 844x390 (a phone held sideways): the Pairs button is disabled
(the attribute and aria-disabled), #modeDesc shows the line PAIRS_LINE, and with Pairs selected startGame() and the
Play button leave the menu showing and the Pairs screen hidden. At 1280x720, once: the button is enabled and the
line is absent; shrinking the window on the menu disables it and growing it enables it again; a Pairs game in
progress is still on screen after the window shrinks to a phone's size.
(b) The cards, at 768x1024, 1024x768, 1280x720, 1366x768 and 1920x1080: every card of each level's pool, ten at a
time, is dealt as the page deals it (its expression card and its value card, 20 cards drawn by renderPairsGrid(),
all turned up and matched, so each tick is drawn), and for each face: the content (its span, every KaTeX box,
every glyph's own box, fraction bars and root signs) lies inside the face's border; its text size, as the browser
computes it (KaTeX's base size, or the plain text's), is at least 14 px; the tick's box (read from the card's
::after) does not overlap the content; a card that is only words (\text{...}, found here by a pattern of this
script's own) is plain text in the body's font and any other is KaTeX. Each deal: 20 cards, the HUD on screen, no
sideways scroll, the last card above the fold (the viewport less the fixed site footer, as measure-phone-fit.py
has it). At 1920x1080 each card is at least 150 px each way.

A self-test plants main's pairId rule back, ks3_35's old fact, the phone rule without the card's height (the
collapse), the value written on the face that turns away (main's reveal), the wrap rule back inside the phone block
(the chessboard card spills on a laptop), main's 8.4 px Pairs text, the 600 px cap on the Pairs grid (cards under
150 px at 1920x1080) and the big-screen threshold removed (Pairs starts at 375x667); each must FAIL.

    python scripts/verify-higher-power.py [--no-selftest] [--against FILE] [--katex-dir DIR]
"""
import argparse
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank_common as bc  # noqa: E402

SLUG = 'higher-power'
GAME = os.path.join(os.path.dirname(HERE), 'games', SLUG, 'index.html')
LEVELS = ('ks3', 'gcse', 'alevel')
# Cards stored as Infinity, by id: what each is really worth (a finite number too big to store, or infinity).
WORTH = {'al_32': ('googolplex', 10.0 ** 300), 'al_38': ('infinity', math.inf)}


def worth(card):
    if card['id'] in WORTH:
        return WORTH[card['id']]
    if card['value'] is None or not math.isfinite(card['value']):
        raise ValueError('%s is stored as %r: say in WORTH what it is worth' % (card['id'], card['value']))
    return ('number', card['value'])


def same_worth(a, b):
    wa, wb = worth(a), worth(b)
    if wa[0] != 'number' or wb[0] != 'number':
        return wa[0] == wb[0]
    return math.isclose(wa[1], wb[1], rel_tol=1e-9, abs_tol=1e-12)


def cases(pool):
    """[(i, type_i, j, type_j, should match, why)] for one level's pool."""
    out = []
    for i, a in enumerate(pool):
        out.append((i, 'expr', i, 'val', True, 'its own value card'))
        others = [j for j in range(len(pool)) if j != i]
        for j in others:
            if same_worth(a, pool[j]):
                out.append((i, 'expr', j, 'val', True, 'worth the same'))
                out.append((i, 'expr', j, 'expr', True, 'worth the same'))
        diff = [j for j in others if not same_worth(a, pool[j])]
        if diff and worth(a)[0] == 'number':
            near = min(diff, key=lambda j: abs(worth(pool[j])[1] - worth(a)[1]))
            out.append((i, 'expr', near, 'val', False, 'the nearest card worth something else'))
    ids = {c['id']: k for k, c in enumerate(pool)}
    if 'al_32' in ids and 'al_38' in ids:
        out.append((ids['al_32'], 'expr', ids['al_38'], 'val', False, 'a googolplex is not infinity'))
    return out


def check_perfect(fails, pools):
    """SWEEP-1 (13 Oct 2026, higher-power-s1-001): a perfect number's fact lists exactly its proper divisors, which
    sum to it, and never says its factors (which include itself) add up to it."""
    for lv in LEVELS:
        for c in pools[lv]:
            if 'perfect number' not in c['display']:
                continue
            n, fact = int(c['value']), c.get('fact', '')
            proper = [d for d in range(1, n) if n % d == 0]
            m = re.match(r'(\d+) = ([\d+ ]+)\.', fact)
            terms = [int(t) for t in m.group(2).replace(' ', '').split('+')] if m else None
            if not m or int(m.group(1)) != n or terms != proper or sum(proper) != n:
                fails.append('%s %s: the fact %r does not list %d\'s proper divisors, summing to it' % (lv, c['id'], fact, n))
            if re.search(r'factors add up', fact) and 'other than itself' not in fact:
                fails.append('%s %s: "%s": its factors include %d itself; only those other than itself add up to it'
                             % (lv, c['id'], fact, n))


def true_values():
    """The exact value (30 digits) of every card whose valueDisplay is a decimal expansion, by id."""
    from mpmath import mp, mpf, pi, e, sqrt, log, euler, catalan, zeta, sin, cos, quad, cbrt, phi
    mp.dps = 30
    return {'ks3_16': pi, 'ks3_17': sqrt(2), 'ks3_18': sqrt(3), 'ks3_19': sqrt(5), 'ks3_20': sqrt(10), 'ks3_40': pi ** 2,
            'gcse_10': sqrt(200), 'gcse_11': e, 'gcse_12': phi, 'gcse_13': (1 + sqrt(5)) / 2, 'gcse_14': log(2), 'gcse_15': log(10),
            'gcse_16': mpf('1.05') ** 10, 'gcse_17': mpf('1.1') ** 10, 'gcse_18': mpf('0.95') ** 20, 'gcse_19': mpf('1.02') ** 35,
            'gcse_20': pi ** 2, 'gcse_21': e ** 2, 'gcse_22': 3 * pi, 'gcse_23': phi ** 2, 'gcse_24': e + 1, 'gcse_25': sqrt(2) + sqrt(3),
            'gcse_26': sqrt(7), 'gcse_27': 3 * sqrt(2), 'gcse_28': sqrt(50), 'gcse_36': (mpf(3) / 2) ** 12,
            'al_01': e ** pi, 'al_02': pi ** e, 'al_03': e ** e, 'al_04': pi ** pi, 'al_05': log(pi), 'al_11': mp.log10(2),
            'al_12': log(10, 2), 'al_13': mp.log10(7), 'al_14': euler, 'al_15': catalan, 'al_16': zeta(3), 'al_17': pi ** 3,
            'al_18': e ** 3, 'al_19': cbrt(12), 'al_20': sqrt(e), 'al_22': sin(1), 'al_23': cos(1), 'al_34': quad(lambda x: x ** x, [0, 1]),
            'al_36': 1 - 1 / e, 'al_37': 1 / e, 'razor_04': sqrt(3) / 2, 'razor_05': mpf(23) / 6}


CARD_RE = re.compile(r'\{id:"(\w+)",display:"((?:[^"\\]|\\.)*)",displayType:"\w+",valueDisplay:"((?:[^"\\]|\\.)*)"(?:.*?fact:"((?:[^"\\]|\\.)*)")?')


def check_text(fails, html):
    """R1, R2, R3 (SWEEP-1 higher-power-s1-002 to -009): a decimal ending "..." is the truncated expansion; a rounded one
    is written with the approximately-equals sign; labels and facts say what is true."""
    from mpmath import mp, mpf, floor
    tv = true_values()
    cards = {m.group(1): m for m in CARD_RE.finditer(html)}
    for i, m in cards.items():
        shown = m.group(3)
        d = re.fullmatch(r'([\d.]+)\.\.\.', shown)
        r = re.fullmatch(r'\\\\approx ([\d.]+)', shown)
        if not (d or r) or i not in tv:
            if (d or r):
                fails.append('%s: %r is a decimal expansion with no true value in true_values()' % (i, shown))
            continue
        digits = (d or r).group(1)
        dp = len(digits.split('.')[1])
        trunc = floor(tv[i] * 10 ** dp) / mpf(10) ** dp
        rounded = floor(tv[i] * 10 ** dp + mpf(1) / 2) / mpf(10) ** dp
        want = mpf(digits)
        if d and abs(trunc - want) > mpf(10) ** (-dp - 3):
            fails.append('%s: %r ends "..." but the digits are rounded (true %s): write "\\approx" instead (R3)' % (i, shown, mp.nstr(tv[i], 12)))
        if r and abs(rounded - want) > mpf(10) ** (-dp - 3):
            fails.append('%s: %r is not the value rounded to %d places (true %s)' % (i, shown, dp, mp.nstr(tv[i], 12)))
    need = (('ks3_31', 'display', 'doubling'), ('gcse_34', 'display', 'known'), ('ks3_04', 'fact', 'mebibyte'),
            ('al_40', 'fact', 'fourth roots'), ('al_36', 'fact', 'large'))
    for i, field, word in need:
        m = cards.get(i)
        if not m or word not in m.group(2 if field == 'display' else 4):
            fails.append('%s: its %s must say %r (R1, R2, R3)' % (i, field, word))
    if cards.get('al_30') and 'Total chessboard grains.' in cards['al_30'].group(4):
        fails.append('al_30: 2^64 is not the board\'s total; the total is 2^64 \u2212 1 (R3)')
    if html.count('If the two are equal, either answer is right.') < 2:
        fails.append('start screen: it must say a tie accepts either answer (R2)')


def check_pools(fails, pools):
    check_perfect(fails, pools)
    for lv in LEVELS:
        pool = pools[lv]
        for a in pool:
            for b in pool:
                if a['id'] < b['id'] and a['valueDisplay'] == b['valueDisplay']:
                    try:
                        if not same_worth(a, b):
                            fails.append('%s: %s and %s show the same value card %r but are not worth the same'
                                         % (lv, a['id'], b['id'], a['valueDisplay']))
                    except ValueError as e:
                        fails.append('%s: %s' % (lv, e))


SWEEP_JS = r"""(all) => {
  window.setTimeout = () => 0;
  const out = [];
  for (const [lv, cs] of Object.entries(all)) {
    currentLevel = lv;
    const pool = getCardPool();
    for (const [i, ti, j, tj, want, why] of cs) {
      const a = pool[i], b = pool[j];
      // pairId is the card's place in the pool, as startPairs() deals it.
      pairsCards = [{pairId: i, type: ti, card: a, content: ti === 'expr' ? a.display : a.valueDisplay},
                    {pairId: j, type: tj, card: b, content: tj === 'expr' ? b.display : b.valueDisplay}];
      pairsState = pairsCards.map(() => ({flipped: false, matched: false}));
      pairsFirst = null; pairsAttempts = 0; pairsMatched = 0;
      renderPairsGrid();
      pairsFlip(0); pairsFlip(1);
      const got = pairsState[0].matched && pairsState[1].matched;
      if (got !== want) out.push([lv, a.id + ' (' + ti + ') with ' + b.id + ' (' + tj + ')',
                                  (got ? 'matched' : 'not matched') + ': ' + why]);
    }
  }
  return out;
}"""
KATEX_DIR = None


FIT_SIZES = ((320, 568), (375, 667), (390, 844))
FIT_LAPTOP = ((1280, 720), (1366, 768))                  # normal mode only
FIT_TAG = 'card fit'
# In the page: draw every card as the left card and as the revealed right card, and measure. Returns
# {flip: [...], bad: [[id, side, what], ...], tallest: px, card: px, n: cards}.
FIT_JS = r"""() => {
  const TOL = 0.75;
  const cards = [];
  for (const pool of Object.values(ALL_BANKS)) for (const c of pool) cards.push(c);
  for (const rp of RAZOR_PAIRS) for (const s of [rp.left, rp.right]) if (typeof s !== 'string') cards.push(s);
  const stop = document.createElement('style');          // measure the settled card, not a turn in progress
  stop.textContent = '.hol-card-inner{transition:none!important}.hol-card{animation:none!important}';
  document.head.appendChild(stop);
  currentMode = 'hol'; show('holGame');
  const inner = document.getElementById('rightInner');
  const turned = () => { const t = getComputedStyle(inner).transform; return t !== 'none' && new DOMMatrix(t).m11 < -0.99; };
  const out = {flip: [], bad: [], tallest: 0, card: 0};
  const box = (el) => {                                   // the element and every KaTeX box drawn inside it
    let b = null;
    const add = (r) => { if (!r.width && !r.height) return;
      b = b ? {l: Math.min(b.l, r.left), r: Math.max(b.r, r.right), t: Math.min(b.t, r.top), b: Math.max(b.b, r.bottom)}
            : {l: r.left, r: r.right, t: r.top, b: r.bottom}; };
    add(el.getBoundingClientRect());
    el.querySelectorAll('.katex-html .base').forEach(k => add(k.getBoundingClientRect()));
    return b;
  };
  const shown = (cardEl) => {                             // the faces turned to the viewer (see REVEAL_JS)
    const im = new DOMMatrix(getComputedStyle(cardEl.querySelector('.hol-card-inner')).transform);
    return [...cardEl.querySelectorAll('.hol-card-face')].filter(f => {
      const m = im.multiply(new DOMMatrix(getComputedStyle(f).transform));
      return m.m11 > 0.99 && m.m33 > 0.99; });
  };
  const measure = (id, side, cardEl) => {
    const faces = shown(cardEl);
    if (faces.length !== 1) { out.bad.push([id, side, faces.length + ' faces are turned to the viewer']); return; }
    const face = faces[0];
    const C = cardEl.getBoundingClientRect(), F = face.getBoundingClientRect();
    const say = (what) => out.bad.push([id, side, what]);
    out.card = C.height;
    if (Math.abs(F.top - C.top) > TOL || Math.abs(F.bottom - C.bottom) > TOL || Math.abs(F.left - C.left) > TOL || Math.abs(F.right - C.right) > TOL)
      say('the face (' + Math.round(F.width) + ' x ' + Math.round(F.height) + ') does not fill its card (' + Math.round(C.width) + ' x ' + Math.round(C.height) + ')');
    const cs = getComputedStyle(face), px = (v) => parseFloat(v) || 0;
    const kids = [face.querySelector('.card-label'), face.querySelector('.card-expr'), face.querySelector('.card-val')];
    const names = ['label', 'expression', 'value'];
    let need = px(cs.paddingTop) + px(cs.paddingBottom) + px(cs.borderTopWidth) + px(cs.borderBottomWidth) + px(cs.rowGap) * (kids.length - 1);
    kids.forEach((k, i) => {
      const b = box(k);
      if (i > 0 && !b) { say('the ' + names[i] + ' is not drawn'); return; }
      if (!b) return;                                     // the right card's label is empty
      need += b.b - b.t;
      if (b.t < F.top - TOL || b.b > F.bottom + TOL) say('the ' + names[i] + ' is outside the face, top to bottom (' + Math.round(b.t) + ' to ' + Math.round(b.b) + ', face ' + Math.round(F.top) + ' to ' + Math.round(F.bottom) + ')');
      if (b.l < F.left - TOL || b.r > F.right + TOL) say('the ' + names[i] + ' is outside the face, side to side (' + Math.round(b.r - b.l) + ' wide, face ' + Math.round(F.width) + ')');
    });
    out.tallest = Math.max(out.tallest, need);
    if (need > F.height + TOL) say('the face is ' + Math.round(F.height) + ' tall and its content needs ' + Math.round(need));
    const val = kids[2], h = val.getBoundingClientRect().height, was = val.style.whiteSpace;
    val.style.whiteSpace = 'nowrap';
    const one = val.getBoundingClientRect().height;
    val.style.whiteSpace = was;
    if (h > one + TOL) say('the value is on more than one line');
  };
  cards.forEach((c, n) => {
    holLeft = c; holRight = c; renderHOLCards();
    if (n === 0 && turned()) out.flip.push('the right card is turned before it is answered');
    revealRightCard();                                    // the reveal, as holAnswer() draws it
    if (n === 0 && !turned()) out.flip.push('.flipped does not turn the right card (rotateY)');
    measure(c.id, 'the left card', document.getElementById('leftCard'));
    measure(c.id, 'the revealed right card', document.getElementById('rightCard'));
  });
  out.n = cards.length;
  return out;
}"""
# Every card once, so KaTeX has asked for every font face before anything is measured.
FIT_WARM_JS = r"""() => {
  currentMode = 'hol'; show('holGame');
  const cards = [];
  for (const pool of Object.values(ALL_BANKS)) for (const c of pool) cards.push(c);
  for (const rp of RAZOR_PAIRS) for (const s of [rp.left, rp.right]) if (typeof s !== 'string') cards.push(s);
  const el = document.getElementById('factText');
  el.innerHTML = cards.map(c => katexStr(c.display) + katexStr(c.valueDisplay)).join(' ');
  void el.offsetHeight;
}"""


REVEAL_SIZES = ((390, 844), (1280, 720))
REVEAL_TAG = 'reveal'
# In the page: every card as the hidden card, answered through the page's own button. Argument: with motion or not
# (with motion only the first card of each level is turned, and the turn's end is waited for).
# Returns {bad: [[id, what], ...], n: cards turned}.
REVEAL_JS = r"""async (motion) => {
  const wait = window.setTimeout.bind(window);
  MaffsLock.timer = () => 0;                              // the next pair and the results screen never arrive
  const cards = [];
  for (const [lv, pool] of Object.entries(ALL_BANKS)) pool.forEach((c, i) => { if (!motion || i === 0) cards.push([lv, c]); });
  if (!motion) for (const rp of RAZOR_PAIRS) for (const s of [rp.left, rp.right]) if (typeof s !== 'string') cards.push(['alevel', s]);
  currentMode = 'hol'; show('holGame');
  const card = document.getElementById('rightCard'), inner = document.getElementById('rightInner');
  const faces = [...card.querySelectorAll('.hol-card-face')];
  const angle = () => new DOMMatrix(getComputedStyle(inner).transform);
  const facing = () => faces.filter(f => {                // rotateY of 0 (mod 360), the face's own with the inner's
    const m = angle().multiply(new DOMMatrix(getComputedStyle(f).transform));
    return m.m11 > 0.99 && m.m33 > 0.99; });
  const text = (el) => { const k = el && el.querySelector('.katex-html'); return (k ? k.textContent : '').replace(/\u00a0/g, ' '); };
  const katexText = (tex) => { const d = document.createElement('div'); d.innerHTML = katex.renderToString(tex, {throwOnError: false, displayMode: false}); return text(d); };
  const settled = async () => {                           // the turn has ended: the inner's matrix has stopped moving
    if (!inner.getAnimations().length) return;            // no turn in progress (reduced motion: it is instant)
    for (let i = 0, last = null, same = 0; i < 200; i++) {
      const now = String(angle());
      same = now === last ? same + 1 : 0; last = now;
      if (same >= 3 && !inner.getAnimations().length) return;
      await new Promise(r => wait(r, 25));
    }
  };
  const out = {bad: [], n: 0};
  let n = 0, prev = null;
  for (const [lv, c] of cards) {
    const left = prev || c; prev = c;
    const say = (what) => out.bad.push([c.id, what]);
    const want = {expr: katexText(c.display), val: katexText(c.valueDisplay)};
    currentLevel = lv; holLeft = left; holRight = c; renderHOLCards();
    await settled();
    for (const f of faces) if (getComputedStyle(f).backfaceVisibility !== 'hidden') say('a face does not hide its back');
    const rest = facing();
    if (rest.length !== 1) { say('at rest ' + rest.length + ' faces are turned to the viewer'); continue; }
    if (text(rest[0].querySelector('.card-expr')) !== want.expr) say('at rest the face shown does not show the expression');
    if (rest[0].querySelector('.card-val').textContent !== '???') say('at rest the face shown does not show "???" (' + rest[0].querySelector('.card-val').textContent + ')');
    document.getElementById(n++ % 2 ? 'btnLower' : 'btnHigher').click();
    if (!inner.classList.contains('flipped')) { say('the button did not turn the card'); continue; }
    if (motion && !inner.getAnimations().length) say('with motion the turn is not animated');
    if (!motion && inner.getAnimations().length) say('with reduced motion the turn is animated');
    await settled();
    out.n++;
    const now = facing();
    if (now.length !== 1) { say('after the turn ' + now.length + ' faces are turned to the viewer'); continue; }
    const face = now[0];
    if (face === rest[0]) say('after the turn the at-rest face is still the one shown');
    const R = card.getBoundingClientRect();
    const hit = document.elementFromPoint(R.left + R.width / 2, R.top + R.height / 2);
    if (!hit || hit.closest('.hol-card-face') !== face) say('after the turn the face at the centre of the card is not the one turned to the viewer');
    const expr = text(face.querySelector('.card-expr')), val = text(face.querySelector('.card-val'));
    if (expr !== want.expr) say('the face shown after the turn does not show the expression (' + (expr || 'nothing') + ')');
    if (!want.val || val !== want.val) say('the face shown after the turn does not show the value ' + want.val + ' (it shows ' + (face.textContent.trim() || 'nothing') + ')');
    if (face.textContent.includes('???')) say('the face shown after the turn still shows "???"');
    // SR-36: the reason names this card's value, then the left card's, with the word their order gives; then Next.
    const line = document.getElementById('holReason');
    const tex = [...line.querySelectorAll('annotation')].map(a => a.textContent);
    const words = line.textContent;
    const same = words.startsWith('Both cards are worth');
    if (tex[0] !== c.valueDisplay || (!same && tex[1] !== left.valueDisplay)) say('the reason does not quote the two values (' + tex.join(' | ') + ')');
    if (Number.isFinite(c.value) && Number.isFinite(left.value) && c.magnitude === undefined && left.magnitude === undefined) {
      const need = c.value > left.value ? ' is more than ' : c.value < left.value ? ' is less than ' : 'Both cards are worth';
      if (!words.includes(need)) say('the reason should say "' + need.trim() + '": ' + words.slice(0, 80));
    }
    if (!document.querySelector('#holNext button')) say('answered, and no Next: the reason does not wait to be read');
  }
  return out;
}"""


def new_context(browser, base, html, width, height, aa=False, real_fonts=False):
    ctx = browser.new_context(viewport={'width': width, 'height': height})
    ctx.add_init_script(bc.NO_LOCK_FRESH_INIT)
    if aa:
        ctx.add_init_script("try { localStorage.setItem('mfg_accessible', 'true'); } catch (e) {}")
    page_url = re.compile(r'/games/%s/(\?[^/]*)?$' % SLUG)
    bc.offline(ctx, base)
    if real_fonts:
        ctx.route(lambda url: bc.is_font_cdn(url), bc.serve_real_font)
    if KATEX_DIR:
        ctx.route(lambda url: '/katex@' in url and '/dist/' in url, lambda route: route.fulfill(
            path=os.path.join(KATEX_DIR, route.request.url.split('/dist/', 1)[1].split('?')[0])))
    ctx.route(lambda url: bool(page_url.search(url)), lambda route: route.fulfill(
        status=200, content_type='text/html; charset=utf-8', body=html))
    return ctx


def card_fit(fails, browser, base, html):
    """Every Higher or Lower card inside its face, at each phone size, in normal and Aa mode. Returns the figures
    for the summary line: {mode: (cards, the tallest face any card needs, the card's height)}."""
    figures = {}
    for aa in (False, True):
        mode = 'Aa' if aa else 'normal'
        for width, height in FIT_SIZES + (() if aa else FIT_LAPTOP):
            where = '%s, %s %dx%d' % (FIT_TAG, mode, width, height)
            ctx = new_context(browser, base, html, width, height, aa=aa, real_fonts=True)
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=fit' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof ALL_BANKS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
            if page.evaluate("() => document.body.classList.contains('accessible')") != aa:
                fails.append('%s: the page is not in %s mode' % (where, mode))
            page.evaluate(FIT_WARM_JS)
            bc.wait_settled(page)
            got = page.evaluate(FIT_JS)
            ctx.close()
            for f in got['flip']:
                fails.append('%s: %s' % (where, f))
            bad = got['bad']
            for cid, side, what in bad[:4]:
                fails.append('%s: %s as %s: %s' % (where, cid, side, what))
            if len(bad) > 4:
                fails.append('%s: and %d more (%d cards in all)' % (where, len(bad) - 4, len({b[0] for b in bad})))
            if errors:
                fails.append('%s: page errors: %s' % (where, '; '.join(errors[:3])))
            if (width, height) in FIT_LAPTOP:               # a laptop card takes its height from its row
                continue
            old = figures.get(mode, (0, 0, 0))
            figures[mode] = (got['n'], max(old[1], got['tallest']), got['card'])
    return figures


PAIRS_TAG = 'Pairs big'
GATE_TAG = 'Pairs gate'
PAIRS_LINE = 'Pairs needs a bigger screen: try it on a laptop or tablet. Higher or Lower works on any screen.'
GATE_SIZES = ((320, 568), (375, 667), (390, 844), (844, 390))
BIG_SIZES = ((768, 1024), (1024, 768), (1280, 720), (1366, 768), (1920, 1080))
BIG_MIN_TEXT = 14                                        # px: Jon's floor, 1 Dec 2026
BIG_MIN_CARD = {(1920, 1080): 150}                       # px each way: the cards grow with the screen
ONLY_WORDS = re.compile(r'\\text\{((?:[^{}\\$^_~]|\{,\})*)\}')    # a card that is a description and nothing else

# In the page, on the menu. Argument: the line. Returns [what is wrong, ...].
GATE_JS = r"""(line) => {
  const bad = [];
  const btn = document.querySelector('.mode-btn[data-mode="pairs"]'), desc = document.getElementById('modeDesc');
  const on = (id) => document.getElementById(id).classList.contains('active');
  const state = (when) => {
    if (!btn.disabled) bad.push(when + ': the Pairs button is not disabled');
    if (btn.getAttribute('aria-disabled') !== 'true') bad.push(when + ': the Pairs button has aria-disabled="' + btn.getAttribute('aria-disabled') + '"');
    if (!desc.textContent.includes(line)) bad.push(when + ': #modeDesc does not show the line (' + desc.textContent.trim().slice(0, 60) + ')');
    const r = desc.getBoundingClientRect();
    if (!r.height || getComputedStyle(desc).visibility === 'hidden') bad.push(when + ': #modeDesc is not drawn');
    if (!on('menu')) bad.push(when + ': the menu is not showing');
    if (on('pairsGame')) bad.push(when + ': Pairs starts (the Pairs screen is showing)');
  };
  state('on the menu');
  btn.click();
  if (currentMode !== 'hol') bad.push('a click on the disabled Pairs button selects Pairs');
  currentMode = 'pairs'; startGame();
  state('after startGame() with Pairs selected');
  currentMode = 'pairs'; document.querySelector('.play-btn').click();
  state('after Play with Pairs selected');
  return bad;
}"""

# In the page: each level's pool, ten cards at a time, dealt and drawn as Pairs draws them, all turned up and matched.
# Argument: [ids of the cards that are only words, the least text size, the least card size or 0].
# Returns {bad: [[where, what], ...], n, ends, fold, card: [w, h], text: smallest px}.
BIG_JS = r"""([words, minText, minCard]) => {
  const TOL = 0.75;
  const stop = document.createElement('style');
  stop.textContent = '.pair-card-inner{transition:none!important}';
  document.head.appendChild(stop);
  currentMode = 'pairs'; show('pairsGame'); window.scrollTo(0, 0);
  const footer = document.querySelector('.site-footer');
  const fixed = footer && getComputedStyle(footer).position === 'fixed';
  const fold = innerHeight - (fixed ? footer.getBoundingClientRect().height : 0);
  const bodyFont = getComputedStyle(document.body).fontFamily.split(',')[0].trim();
  const out = {bad: [], n: 0, ends: 0, fold: fold, card: [1e9, 1e9], text: 1e9};
  // A computed length (a border, the tick's offsets and size) is in the page's own px and a box in screen px: under the
  // large-screen layer's zoom one page px is z screen px, so a length laid against a box is multiplied by it. Text sizes
  // are computed lengths, judged in page px; a card's size is its size on screen (it grows with the screen).
  const z = (window.MaffsLargeScreen ? MaffsLargeScreen.zoom() : 1);
  const own = (v) => parseFloat(v) || 0, px = (v) => own(v) * z;
  for (const lv of Object.keys(ALL_BANKS)) {
    currentLevel = lv;
    const pool = getCardPool();
    for (let start = 0; start < pool.length; start += 10) {
      pairsCards = [];
      for (let k = 0; k < 10; k++) {
        const c = pool[(start + k) % pool.length];
        pairsCards.push({pairId: k, type: 'expr', card: c, content: c.display});
        pairsCards.push({pairId: k, type: 'val', card: c, content: c.valueDisplay});
      }
      pairsState = pairsCards.map(() => ({flipped: true, matched: true}));
      renderPairsGrid();
      const deal = lv + ' cards ' + (start + 1) + ' to ' + (start + 10);
      const cards = [...document.querySelectorAll('#pairsGrid .pair-card')];
      if (cards.length !== 20) { out.bad.push([deal, cards.length + ' cards drawn, not 20']); continue; }
      let last = 0;
      cards.forEach((el, i) => {
        const pc = pairsCards[i], who = pc.card.id + ' (' + (pc.type === 'expr' ? 'expression' : 'value') + ')';
        const say = (what) => out.bad.push([who, what]);
        const R = el.getBoundingClientRect();
        last = Math.max(last, R.bottom);
        out.card = [Math.min(out.card[0], R.width), Math.min(out.card[1], R.height)];
        if (minCard && (R.width < minCard - TOL || R.height < minCard - TOL)) say('the card is ' + Math.round(R.width) + ' x ' + Math.round(R.height) + ' px, under ' + minCard);
        const face = el.querySelector('.pair-card-back'), F = face.getBoundingClientRect(), cs = getComputedStyle(face);
        const In = {l: F.left + px(cs.borderLeftWidth), r: F.right - px(cs.borderRightWidth), t: F.top + px(cs.borderTopWidth), b: F.bottom - px(cs.borderBottomWidth)};
        let C = null;
        const add = (r) => { if (!r.width && !r.height) return;
          C = C ? {l: Math.min(C.l, r.left), r: Math.max(C.r, r.right), t: Math.min(C.t, r.top), b: Math.max(C.b, r.bottom)}
                : {l: r.left, r: r.right, t: r.top, b: r.bottom}; };
        const span = face.querySelector('span');
        out.n++;
        if (!span || !span.textContent.trim()) { say('nothing is drawn on the face'); return; }
        add(span.getBoundingClientRect());
        span.querySelectorAll('.katex-html .base, .katex-html .frac-line, .katex-html .hide-tail').forEach(k => add(k.getBoundingClientRect()));
        const walk = document.createTreeWalker(span, NodeFilter.SHOW_TEXT);
        for (let n = walk.nextNode(); n; n = walk.nextNode()) {         // every glyph's own box
          if (n.parentElement.closest('.katex-mathml')) continue;
          const r = document.createRange(); r.selectNodeContents(n);
          for (const q of r.getClientRects()) add(q);
        }
        if (C.l < In.l - TOL || C.r > In.r + TOL || C.t < In.t - TOL || C.b > In.b + TOL)
          say('its text is ' + Math.round(C.r - C.l) + ' x ' + Math.round(C.b - C.t) + ' and the face holds ' + Math.round(In.r - In.l) + ' x ' + Math.round(In.b - In.t));
        const maths = span.querySelector('.katex');
        const isWords = pc.type === 'expr' && words.includes(pc.card.id);
        if (isWords && maths) say('a description is drawn by KaTeX, not as plain text in the page font');
        if (!isWords && !span.querySelector('.katex-html')) say('maths is not drawn by KaTeX');
        const size = own(getComputedStyle(maths || span).fontSize);
        out.text = Math.min(out.text, size);
        if (size < minText - 0.01) say('its text is ' + (Math.round(size * 10) / 10) + ' px, under ' + minText);
        if (!maths) { const f = getComputedStyle(span).fontFamily.split(',')[0].trim();
          if (f !== bodyFont) say('its words are in ' + f + ', not the page font ' + bodyFont); }
        const tk = getComputedStyle(el, '::after');
        if (tk.content === 'none' || !px(tk.width)) { say('the matched tick is not drawn'); return; }
        const T = {r: R.right - px(tk.right), t: R.top + px(tk.top)}; T.l = T.r - px(tk.width); T.b = T.t + px(tk.height);
        if (C.r > T.l + TOL && C.l < T.r - TOL && C.t < T.b - TOL && C.b > T.t + TOL) say('the tick overlaps its text');
      });
      out.ends = Math.max(out.ends, last);
      const hud = document.querySelector('#pairsGame .hp-hud').getBoundingClientRect();
      if (hud.top < -TOL || !hud.height) out.bad.push([deal, 'the HUD is not on screen (top ' + Math.round(hud.top) + ')']);
      if (document.documentElement.scrollWidth > innerWidth + 1) out.bad.push([deal, 'the page scrolls sideways (' + document.documentElement.scrollWidth + ' in ' + innerWidth + ')']);
      if (last > fold + TOL) out.bad.push([deal, 'the last card ends at ' + Math.round(last) + ', below the fold (' + fold + ')']);
    }
  }
  return out;
}"""


def open_page(fails, browser, base, html, where, width, height, aa, cb):
    ctx = new_context(browser, base, html, width, height, aa=aa, real_fonts=True)
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '/games/%s/?cb=%s' % (SLUG, cb), wait_until='load', timeout=20000)
    page.wait_for_function('typeof ALL_BANKS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
    if page.evaluate("() => document.body.classList.contains('accessible')") != aa:
        fails.append('%s: the page is not in %s mode' % (where, 'Aa' if aa else 'normal'))
    return ctx, page, errors


def pairs_gate(fails, browser, base, html):
    """Pairs is not offered on a phone, and says why; a resize on the menu re-checks; a game in progress is left
    alone. Returns the number of size-and-mode cases checked."""
    n = 0
    for aa in (False, True):
        mode = 'Aa' if aa else 'normal'
        for width, height in GATE_SIZES:
            where = '%s, %s %dx%d' % (GATE_TAG, mode, width, height)
            ctx, page, errors = open_page(fails, browser, base, html, where, width, height, aa, 'gate')
            bc.wait_settled(page)
            for what in page.evaluate(GATE_JS, PAIRS_LINE):
                fails.append('%s: %s' % (where, what))
            if errors:
                fails.append('%s: page errors: %s' % (where, '; '.join(errors[:3])))
            ctx.close()
            n += 1
    where = '%s, normal 1280x720' % GATE_TAG
    ctx, page, errors = open_page(fails, browser, base, html, where, 1280, 720, False, 'gate')
    bc.wait_settled(page)
    look = "() => { const b = document.querySelector('.mode-btn[data-mode=pairs]'); return [b.disabled, b.getAttribute('aria-disabled'), document.getElementById('modeDesc').textContent]; }"
    resized = "() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))"
    off, aria, text = page.evaluate(look)
    if off or aria != 'false' or PAIRS_LINE in text:
        fails.append('%s: on a big screen Pairs is not offered (disabled %s, aria-disabled %s)' % (where, off, aria))
    page.set_viewport_size({'width': 375, 'height': 667})
    page.evaluate(resized)
    off, aria, text = page.evaluate(look)
    if not off or aria != 'true' or PAIRS_LINE not in text:
        fails.append('%s: shrunk to 375x667 on the menu, Pairs is still offered' % where)
    page.set_viewport_size({'width': 1280, 'height': 720})
    page.evaluate(resized)
    off, aria, text = page.evaluate(look)
    if off or aria != 'false' or PAIRS_LINE in text:
        fails.append('%s: grown back to 1280x720 on the menu, Pairs is still not offered' % where)
    page.click('.mode-btn[data-mode="pairs"]')
    page.click('.play-btn')
    if not page.evaluate("() => document.getElementById('pairsGame').classList.contains('active') && document.querySelectorAll('#pairsGrid .pair-card').length === 20"):
        fails.append('%s: Pairs does not start on a big screen' % where)
    page.set_viewport_size({'width': 375, 'height': 667})
    page.evaluate(resized)
    if not page.evaluate("() => document.getElementById('pairsGame').classList.contains('active') && document.querySelectorAll('#pairsGrid .pair-card').length === 20"):
        fails.append('%s: a Pairs game in progress is interrupted when the window shrinks' % where)
    if errors:
        fails.append('%s: page errors: %s' % (where, '; '.join(errors[:3])))
    ctx.close()
    return n + 1


def pairs_big(fails, browser, base, html, pools):
    """Every Pairs card's text inside its face at 14 px or more, and the HUD and 20 cards on one screen, at each big
    size. Returns the figures for the summary: [(mode, width, height, faces, the smallest card's width and height,
    the smallest text, where the last card ends, the fold)]."""
    words = [c['id'] for lv in LEVELS for c in pools[lv] if ONLY_WORDS.fullmatch(c['display'])]
    figures = []
    for aa in (False, True):
        mode = 'Aa' if aa else 'normal'
        for width, height in BIG_SIZES:
            where = '%s, %s %dx%d' % (PAIRS_TAG, mode, width, height)
            ctx, page, errors = open_page(fails, browser, base, html, where, width, height, aa, 'pairs')
            page.evaluate(FIT_WARM_JS)
            page.evaluate("() => { document.getElementById('factText').textContent = ''; }")
            bc.wait_settled(page)
            got = page.evaluate(BIG_JS, [words, BIG_MIN_TEXT, BIG_MIN_CARD.get((width, height), 0)])
            ctx.close()
            bad = got['bad']
            for who, what in bad[:4]:
                fails.append('%s: %s: %s' % (where, who, what))
            if len(bad) > 4:
                fails.append('%s: and %d more' % (where, len(bad) - 4))
            if errors:
                fails.append('%s: page errors: %s' % (where, '; '.join(errors[:3])))
            figures.append((mode, width, height, got['n'], got['card'][0], got['card'][1], got['text'], got['ends'], got['fold']))
    if not words:
        fails.append('%s: no card is only words: ONLY_WORDS no longer matches the bank' % PAIRS_TAG)
    return figures


def reveal(fails, browser, base, html):
    """Higher or Lower turns the hidden card to the face that shows its value. Returns the cards turned, for the
    summary line: {mode: (with reduced motion, with motion)} at each of REVEAL_SIZES."""
    figures = {}
    for aa in (False, True):
        mode = 'Aa' if aa else 'normal'
        for width, height in REVEAL_SIZES:
            for motion in (False, True):
                where = '%s, %s %dx%d%s' % (REVEAL_TAG, mode, width, height, ', with motion' if motion else '')
                ctx = new_context(browser, base, html, width, height, aa=aa, real_fonts=True)
                page = ctx.new_page()
                page.emulate_media(reduced_motion='no-preference' if motion else 'reduce')
                errors = []
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.goto(base + '/games/%s/?cb=reveal' % SLUG, wait_until='load', timeout=20000)
                page.wait_for_function('typeof ALL_BANKS !== "undefined" && typeof katex !== "undefined"', timeout=15000)
                if page.evaluate("() => document.body.classList.contains('accessible')") != aa:
                    fails.append('%s: the page is not in %s mode' % (where, mode))
                bc.wait_settled(page)
                got = page.evaluate(REVEAL_JS, motion)
                ctx.close()
                bad = got['bad']
                for cid, what in bad[:4]:
                    fails.append('%s: %s: %s' % (where, cid, what))
                if len(bad) > 4:
                    fails.append('%s: and %d more (%d cards in all)' % (where, len(bad) - 4, len({b[0] for b in bad})))
                if errors:
                    fails.append('%s: page errors: %s' % (where, '; '.join(errors[:3])))
                old = figures.get(mode, (0, 0))
                figures[mode] = (max(old[0], got['n']), old[1]) if not motion else (old[0], max(old[1], got['n']))
    return figures


def play(fails, html, pairs=True, fit=True, turn=True, grid=True, gate=True):
    """Returns (pools, card-fit figures, reveal figures, Pairs-big figures, gate cases); pools is None when a card's
    worth cannot be told."""
    from playwright.sync_api import sync_playwright
    proc, base = bc.start_stub_server()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = new_context(browser, base, html, 390, 844)
            page = ctx.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base + '/games/%s/?cb=verify' % SLUG, wait_until='load', timeout=20000)
            page.wait_for_function('typeof ALL_BANKS !== "undefined"', timeout=15000)
            # Infinity does not survive JSON: read it as null, then WORTH names those cards.
            pools = page.evaluate('() => JSON.parse(JSON.stringify(ALL_BANKS))')
            try:
                all_cases = {lv: [list(c) for c in cases(pools[lv])] for lv in LEVELS}
            except ValueError as e:
                fails.append(str(e))
                browser.close()
                return None, {}, {}, [], 0
            if pairs:
                page.evaluate("() => show('pairsGame')")
                for lv, what, why in page.evaluate(SWEEP_JS, all_cases):
                    fails.append('%s Pairs in Chromium: %s %s' % (lv, what, why))
            ctx.close()
            figures = card_fit(fails, browser, base, html) if fit else {}
            turned = reveal(fails, browser, base, html) if turn else {}
            dealt = pairs_big(fails, browser, base, html, pools) if grid else []
            gated = pairs_gate(fails, browser, base, html) if gate else 0
            browser.close()
            if errors:
                fails.append('page errors: %s' % '; '.join(errors[:3]))
            return pools, figures, turned, dealt, gated
    finally:
        proc.terminate()
        proc.wait()


PLANTS = [
    ('ks3_19', 's1-009: 2.23607 rounded but shown with "..."', '"\\\\approx 2.23607"', '"2.23607..."'),
    ('ks3_31', 's1-002: the chessboard rule unstated', '(1, then doubling)', '(first half)'),
    ('al_30', 's1-005: 2^64 called the board total', 'One less than this is the total number of grains on the whole chessboard.', 'Total chessboard grains.'),
    ('al_36', 's1-004: 1 - 1/e for every n', 'As n gets large, ', ''),
    ('start screen', 's1-008: a tie never mentioned', 'If the two are equal, either answer is right. Build your streak!\n', 'Build your streak!\n'),
    ('ks3 ks3_35', "s1-001: 6's factors 'add up to itself'",
     'Its factors other than itself add up to 6.', 'Its factors add up to itself.'),
    ('ks3 Pairs in Chromium: ks3_02', "t2-001: the deal's pairId decides the match",
     'if(first!==second&&sameValue(pairsCards[first].card,pairsCards[second].card)){',
     'if(pairsCards[first].pairId===pairsCards[second].pairId&&first!==second){'),
    (FIT_TAG, 'the phone rule without the card\'s height (the collapse)',
     '.hol-card{flex:none;max-width:100%;min-height:0;height:148px;width:100%}',
     '.hol-card{max-width:100%;min-height:200px;width:100%}'),
    (REVEAL_TAG, 'SR-36: the reason says more for less',
     "(cmp>0?'more':'less')+' than '", "(cmp>0?'less':'more')+' than '"),
    (REVEAL_TAG, 'the value on the face that turns away (main)',
     "const expr=document.getElementById('revealExpr'),val=document.getElementById('revealVal');",
     "const expr=document.getElementById('rightExpr'),val=document.getElementById('rightVal');"),
    # From here: (tag, what, new, old, more edits [(new, old), ...], a word the catch must hold).
    (FIT_TAG + ', normal 1280x720', 'the wrap rule back inside the phone block',
     '.card-expr .katex .base{white-space:normal;width:auto}\n', '',
     [('  .hol-card-face{padding:.5rem 1rem;gap:.4rem}\n', '  .hol-card-face{padding:.5rem 1rem;gap:.4rem}\n  .card-expr .katex .base{white-space:normal;width:auto}\n')],
     'ks3_31'),
    (PAIRS_TAG, "main's 8.4 px Pairs text",
     'padding:6px;text-align:center;font-size:14px;line-height:1.25}', 'padding:6px;text-align:center;font-size:.75rem;line-height:1.25}',
     [('.pair-text{display:inline-block;max-width:100%}\n', '.pair-text{display:inline-block;max-width:100%}\n.pair-card-back .katex{font-size:.7em!important}\n'),
      ("  span.style.fontSize=Math.max(whole,loose,PAIR_TEXT_MIN)+'px';\n", "  span.style.fontSize='';\n")],
     'px, under 14'),
    (PAIRS_TAG + ', normal 1920x1080', 'the 600 px cap on the Pairs grid',
     'const room=Math.min(1400,document.documentElement.clientWidth/z)-pad;', 'const room=Math.min(600,document.documentElement.clientWidth)/z-pad;',
     [], 'under 150'),
    (GATE_TAG + ', normal 375x667', 'the big-screen threshold removed',
     'function pairsOffered(){const z=pageZoom();return window.innerWidth/z>=600&&window.innerHeight/z>=500;}', 'function pairsOffered(){return true;}',
     [], 'Pairs starts'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-selftest', action='store_true')
    ap.add_argument('--against', help='serve this file as the game page')
    ap.add_argument('--katex-dir', help='serve KaTeX from this local dist/ folder')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    global KATEX_DIR
    KATEX_DIR = args.katex_dir
    html = open(args.against or GAME, encoding='utf-8').read()
    fails = []
    check_text(fails, html)
    pools, figures, turned, dealt, gated = play(fails, html)
    if pools is not None:
        check_pools(fails, pools)
    n = sum(len(cases(pools[lv])) for lv in LEVELS) if pools and not fails else 0
    print('%s: Pairs, %d pairs of cards turned over in Chromium' % (SLUG, n))
    for mode, (cards, tallest, card) in figures.items():
        print('%s: card fit, %s: %d cards as the left and the revealed right card at %s; the tallest face needs %.1f px, '
              'the card is %.0f px%s' % (SLUG, mode, cards, ', '.join('%dx%d' % z for z in FIT_SIZES), tallest, card,
                                        '; and at %s' % ', '.join('%dx%d' % z for z in FIT_LAPTOP) if mode == 'normal' else ''))
    for mode, width, height, faces, card_w, card_h, text, ends, fold in dealt:
        print('%s: Pairs big, %s %dx%d: %d faces, each text inside its face and clear of the tick; cards %.0f x %.0f px; '
              'the smallest text %.1f px; the last card ends at %.0f, the fold is %.0f'
              % (SLUG, mode, width, height, faces, card_w, card_h, text, ends, fold))
    if gated:
        print('%s: Pairs gate: greyed out with its line, and startGame() and Play refused, at %s, normal and Aa; the '
              'resize checks at 1280x720 (%d cases)' % (SLUG, ', '.join('%dx%d' % z for z in GATE_SIZES), gated))
    for mode, (still, moving) in turned.items():
        print('%s: reveal, %s: %d hidden cards turned by Higher or Lower with reduced motion, and %d with motion, at %s; '
              'the face shown checked each time' % (SLUG, mode, still, moving, ', '.join('%dx%d' % z for z in REVEAL_SIZES)))
    ok = True
    if not args.no_selftest and not args.against:
        for tag, what, new, old, *more in PLANTS:
            edits = [(new, old)] + (more[0] if more else [])
            word = more[1] if more else ''
            stale = [n for n, _ in edits if html.count(n) != 1]
            if stale:
                print('  self-test %-46s *** CANNOT PLANT (%d) ***' % (what, html.count(stale[0])))
                ok = False
                continue
            rep = []
            bad_html = html
            for n, o in edits:
                bad_html = bad_html.replace(n, o)
            check_text(rep, bad_html)
            planted = None
            if tag.startswith(FIT_TAG):
                play(rep, bad_html, pairs=False, turn=False, grid=False, gate=False)
            elif tag == REVEAL_TAG:
                play(rep, bad_html, pairs=False, fit=False, grid=False, gate=False)
            elif tag.startswith(PAIRS_TAG):
                play(rep, bad_html, pairs=False, fit=False, turn=False, gate=False)
            elif tag.startswith(GATE_TAG):
                play(rep, bad_html, pairs=False, fit=False, turn=False, grid=False)
            elif tag.startswith(('ks3 ', 'gcse ', 'alevel ')):
                planted = play(rep, bad_html, fit=False, turn=False, grid=False, gate=False)[0]
            if planted is not None:
                check_pools(rep, planted)
            hit = [f for f in rep if f.startswith(tag) and word in f]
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
