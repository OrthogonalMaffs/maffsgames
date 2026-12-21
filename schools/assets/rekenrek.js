/* MaffsRekenrek: the site's one on-screen rekenrek (MN-CORE PR 4, 17 Dec 2026). Inline SVG, no dependencies.

   Two rows of ten beads (one row if asked). Each row's beads 1 to 5 are red and 6 to 10 white. Each row has a value v
   (0 to 10): beads 1..v sit on the left, the rest on the right; they start on the right (v = 0).

   THE TAP RULE. Tapping (or dragging, ending on) bead i of a row: if i > v then v = i, else v = i - 1. One push, never
   one bead at a time. A drag starts on a bead and ends on a bead of the same row; the bead it ends on is the one that counts.

   API:
     var rk = MaffsRekenrek.create(el, {rows: 1|2, interactive: true|false});
     rk.set(top, bottom)        show these values (clamped 0..10; bottom is ignored in a one-row rekenrek). Not an onChange event.
     rk.get()                   {top, bottom, total}
     rk.onChange(fn)            fn({top, bottom, total}) after every change the person makes by tapping or dragging
     rk.cover(row, from, to)    a cloth over beads from..to (1-based, inclusive) of row 0 (top) or 1 (bottom); uncover() takes all cloths off
     rk.uncover()
     rk.flash(top, bottom, ms)  show the beads, then clear them to 0 after ms (for subitising); locked meanwhile; returns a Promise
     rk.lock() / rk.unlock()    ignore (or take) taps; interactive:false is locked for good
     rk.pairs(n)                show n as pairs: top ceil(n/2), bottom floor(n/2)
     rk.nudge(row)              (BEAD-NUDGE, 20 Dec 2026) a prompt that the row (0 top, 1 bottom) is there to be pushed: the beads still on the
                                right of it bob together and a pointing hand rests at the wire's right-hand end, pointing along the wire, never
                                at one bead. Under prefers-reduced-motion nothing moves: the hand stays and a soft ring marks the row.
                                It never changes a value (get() is the same) and never fires onChange. It ends by itself on any press on
                                the rekenrek, and on lock(), set(), cover() and flash().
     rk.stopNudge()             end it now (a no-op when there is none)

   Every bead's tap area is at least 44 CSS px tall and as wide as the bead pitch (extended vertically on narrow screens),
   and works with touch, mouse and pen (pointer events). Beads slide in under 300 ms, and not at all with prefers-reduced-motion.
   THE LOOK (BEAD-LOOK, 21 Dec 2026, Jon's option B): a light wooden frame with a darker edge, a dark brown wire behind the beads,
   red and white beads shaded with a midtone so both read on the wood (the gradients below, set here; the frame, wire and shadow
   colours in rekenrek.css).

   THE BEAD (BEAD-SHADING, 19 Dec 2026; bands removed by BEAD-LOOK). Each bead is, in order: a soft brown shadow (the body's
   ellipse, 3 units down), the body (class mrk-red / mrk-white, filled with a radial gradient lit from the top left, four
   stops: a light tint, the bead's own colour, a deeper shade, the rim), a white highlight at the top left (full on a white
   bead, .7 on a red one), and the hit rect, last. Shapes and gradients only, no SVG filters. Each rekenrek has its own
   <defs>, ids prefixed mrk<N>-, so two on one page never share a gradient. */
(function (root) {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var VW = 1000, BAND = 150, GAP = 20, PAD = 20;      // viewBox units
  var X0 = 50, X1 = 950, PITCH = 76, BEADS = 10;       // the wire runs X0..X1; a bead is one PITCH wide
  var MIN_HIT = 44;                                     // CSS px
  var RX = PITCH / 2 - 4, RY = 38;                      // a bead's body
  var uid = 0;                                          // one per rekenrek: its gradient ids
  // Four stops each (offset, colour). Red: a light coral, the site's tomato #ef5843, two deeper shades. White: pure white, a warm
  // off-white, a clear grey-tan and a darker rim, so the white bead has a midtone and its highlight shows (BEAD-LOOK: the old white
  // went from #ffffff to #fffdfa, so the bead was flat and its shine vanished).
  var GRAD = [['red', [[0, '#ffb3a3'], [.35, '#ef5843'], [.85, '#a82a18'], [1, '#7d1d10']]],
              ['white', [[0, '#ffffff'], [.3, '#f6f1e8'], [.75, '#cbbfab'], [1, '#9a8c76']]]];

  function svg(tag, attrs, cls) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (cls) n.setAttribute('class', cls);
    return n;
  }
  function clamp(v) { v = Math.round(Number(v)); return v > 0 ? (v < BEADS ? v : BEADS) : 0; }

  function create(el, opts) {
    opts = opts || {};
    var rows = opts.rows === 1 ? 1 : 2;
    var interactive = opts.interactive !== false;
    var locked = !interactive, flashing = false, flashTimer = null;
    var vals = [0, 0], listeners = [], cloths = [];
    var VH = PAD * 2 + rows * BAND + (rows - 1) * GAP;

    var root_ = svg('svg', { viewBox: '0 0 ' + VW + ' ' + VH, preserveAspectRatio: 'xMidYMid meet', role: 'img' }, 'mrk');
    var id = 'mrk' + (++uid), defs = svg('defs', {});
    GRAD.forEach(function (gr) {
      var g = svg('radialGradient', { id: id + '-' + gr[0], cx: '.38', cy: '.32', r: '.8' });
      gr[1].forEach(function (st) {
        var n = svg('stop', { offset: st[0] });
        n.style.stopColor = st[1];
        g.appendChild(n);
      });
      defs.appendChild(g);
    });
    root_.appendChild(defs);
    root_.appendChild(svg('rect', { x: 4, y: 4, width: VW - 8, height: VH - 8, rx: 26 }, 'mrk-frame'));   // inset by half its 8-unit edge, so the edge is not clipped by the viewBox
    var beads = [[], []], hits = [[], []];
    function cy(r) { return PAD + BAND / 2 + r * (BAND + GAP); }
    for (var r = 0; r < rows; r++) {
      if (r > 0) root_.appendChild(svg('rect', { x: 30, y: PAD + BAND + GAP / 2 - 3 + (r - 1) * (BAND + GAP), width: VW - 60, height: 6, rx: 3 }, 'mrk-sep'));
      root_.appendChild(svg('line', { x1: X0 - 20, x2: X1 + 20, y1: cy(r), y2: cy(r) }, 'mrk-wire'));
      for (var i = 1; i <= BEADS; i++) {
        var g = svg('g', {}, 'mrk-bead');
        var kind = i <= 5 ? 'red' : 'white';
        g.appendChild(svg('ellipse', { cx: 0, cy: 3, rx: RX, ry: RY }, 'mrk-shadow'));
        g.appendChild(svg('ellipse', { cx: 0, cy: 0, rx: RX, ry: RY, fill: 'url(#' + id + '-' + kind + ')' }, 'mrk-' + kind));
        g.appendChild(svg('ellipse', { cx: -RX * .38, cy: -RY * .45, rx: RX * .3, ry: RY * .17 }, 'mrk-shine mrk-shine-' + kind));
        var h = svg('rect', { x: -PITCH / 2, y: -BAND / 2, width: PITCH, height: BAND }, 'mrk-hit');
        h.setAttribute('data-row', r); h.setAttribute('data-bead', i);
        g.appendChild(h);
        root_.appendChild(g);
        beads[r][i] = g; hits[r][i] = h;
      }
    }
    el.appendChild(root_);

    // The nudge: bobbing is a CSS animation of the bead group's own `translate` property (its `transform` places it), so the
    // bead's structure is untouched; the hand and ring are separate nodes, taking no taps.
    var nudged = null;
    function stopNudge() {
      if (!nudged) return;
      for (var i = 1; i <= BEADS; i++) beads[nudged.row][i].classList.remove('mrk-bob');
      if (nudged.hand.parentNode) nudged.hand.parentNode.removeChild(nudged.hand);
      if (nudged.ring.parentNode) nudged.ring.parentNode.removeChild(nudged.ring);
      nudged = null;
    }
    function nudge(row) {
      stopNudge();
      row = row === 1 && rows === 2 ? 1 : 0;
      for (var i = vals[row] + 1; i <= BEADS; i++) beads[row][i].classList.add('mrk-bob');
      var ring = svg('rect', { x: 8, y: cy(row) - BAND / 2 + 4, width: VW - 16, height: BAND - 8, rx: 22 }, 'mrk-ring');
      var hand = svg('g', { transform: 'translate(' + (X1 - 36) + ',' + (cy(row) + 36) + ')', 'aria-hidden': 'true', 'pointer-events': 'none' }, 'mrk-hand');
      var fg = svg('g', {}, 'mrk-hand-in');
      fg.appendChild(svg('rect', { x: -44, y: -13, width: 52, height: 15, rx: 7.5 }));
      fg.appendChild(svg('rect', { x: -2, y: -15, width: 38, height: 34, rx: 11 }));
      fg.appendChild(svg('rect', { x: -4, y: 4, width: 30, height: 9, rx: 4.5 }));
      fg.appendChild(svg('rect', { x: -4, y: 13, width: 30, height: 9, rx: 4.5 }));
      hand.appendChild(fg);
      ring.setAttribute('pointer-events', 'none');
      root_.appendChild(ring); root_.appendChild(hand);
      nudged = { row: row, hand: hand, ring: ring };
    }
    root_.addEventListener('pointerdown', stopNudge, true);

    function xOf(i, v) { return i <= v ? X0 + (i - 0.5) * PITCH : X1 - (BEADS - i + 0.5) * PITCH; }
    function place(r) {
      for (var i = 1; i <= BEADS; i++) beads[r][i].style.transform = 'translate(' + xOf(i, vals[r]) + 'px,' + cy(r) + 'px)';
    }
    function label() {
      root_.setAttribute('aria-label', rows === 1 ? 'Rekenrek: ' + vals[0] + ' beads pushed across' :
        'Rekenrek: top row ' + vals[0] + ', bottom row ' + vals[1] + ', ' + (vals[0] + vals[1]) + ' in all');
    }
    function layoutCloths() {
      for (var c = 0; c < cloths.length; c++) {
        var k = cloths[c], a = xOf(k.from, vals[k.row]) - PITCH / 2, b = xOf(k.to, vals[k.row]) + PITCH / 2;
        var x = Math.min(a, b), w = Math.abs(b - a);
        k.node.setAttribute('x', x - 2); k.node.setAttribute('width', w + 4);
      }
    }
    function render() { for (var r = 0; r < rows; r++) place(r); layoutCloths(); label(); }
    function fit() {   // taller tap areas on narrow screens: at least MIN_HIT CSS px, never into the next row's
      var m = root_.getScreenCTM(), s = m ? m.a : 0;
      var h = s > 0 ? Math.min(Math.max(BAND, MIN_HIT / s), BAND + GAP) : BAND;
      for (var r = 0; r < rows; r++) for (var i = 1; i <= BEADS; i++) { hits[r][i].setAttribute('y', -h / 2); hits[r][i].setAttribute('height', h); }
    }
    function snapshot() { return { top: vals[0], bottom: rows === 2 ? vals[1] : 0, total: vals[0] + (rows === 2 ? vals[1] : 0) }; }
    function changed() { var s = snapshot(); for (var j = 0; j < listeners.length; j++) { try { listeners[j](s); } catch (e) {} } }

    function tap(r, i) {            // THE TAP RULE
      if (locked || flashing) return;
      var v = vals[r], nv = i > v ? i : i - 1;
      if (nv === v) return;
      vals[r] = nv; render(); changed();
    }

    // Pointer input: a press on a bead and a release on a bead of the same row (the same bead is a tap).
    var down = null;
    root_.addEventListener('pointerdown', function (e) {
      if (!e.isPrimary) return;
      var t = e.target && e.target.closest ? e.target.closest('[data-bead]') : null;
      down = t ? { row: +t.getAttribute('data-row') } : null;
    });
    root_.addEventListener('pointerup', function (e) {
      if (!e.isPrimary || !down) return;
      var u = document.elementFromPoint(e.clientX, e.clientY);
      var t = u && u.closest ? u.closest('[data-bead]') : null;
      var d = down; down = null;
      if (t && +t.getAttribute('data-row') === d.row && root_.contains(t)) tap(d.row, +t.getAttribute('data-bead'));
    });
    root_.addEventListener('pointercancel', function () { down = null; });

    if (typeof root.ResizeObserver === 'function') new root.ResizeObserver(fit).observe(root_);
    else root.addEventListener('resize', fit);

    var api = {
      set: function (top, bottom) { stopNudge(); vals[0] = clamp(top); vals[1] = rows === 2 ? clamp(bottom) : 0; render(); },
      get: snapshot,
      onChange: function (fn) { if (typeof fn === 'function') listeners.push(fn); },
      cover: function (row, from, to) {
        stopNudge();
        row = row === 1 && rows === 2 ? 1 : 0;
        from = clamp(from) || 1; to = clamp(to) || from;
        if (to < from) { var t = from; from = to; to = t; }
        var node = svg('rect', { y: cy(row) - BAND / 2 + 6, height: BAND - 12, rx: 14 }, 'mrk-cloth');
        root_.appendChild(node);
        cloths.push({ row: row, from: from, to: to, node: node });
        layoutCloths();
      },
      uncover: function () { while (cloths.length) { var k = cloths.pop(); if (k.node.parentNode) k.node.parentNode.removeChild(k.node); } },
      flash: function (top, bottom, ms) {
        stopNudge();
        if (flashTimer) { clearTimeout(flashTimer); flashTimer = null; }
        api.set(top, bottom); flashing = true;
        return new Promise(function (resolve) {
          flashTimer = setTimeout(function () { flashTimer = null; flashing = false; api.set(0, 0); resolve(); }, ms > 0 ? ms : 0);
        });
      },
      lock: function () { stopNudge(); locked = true; },
      nudge: nudge,
      stopNudge: stopNudge,
      unlock: function () { locked = !interactive; },
      pairs: function (n) { n = Math.max(0, Math.min(2 * BEADS, Math.round(Number(n)) || 0)); api.set(Math.ceil(n / 2), Math.floor(n / 2)); },
      el: root_
    };
    render(); fit();
    return api;
  }

  root.MaffsRekenrek = { create: create };
})(window);
