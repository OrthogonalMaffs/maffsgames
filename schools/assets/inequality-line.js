/* MaffsInequalityLine: an inequality on a number line, drawn or shown (spec docs/queue/bigger-bit-spec.md, shared parts).
 * One copy for "But They've Got a Bigger Bit!" and any later page that reads or draws an inequality on a line.
 *
 *   var line = MaffsInequalityLine.create(mount, {
 *     min: -8, max: 8,            the integers the line runs across (every end sits on a step of it)
 *     step: 1,                    1 (default) or 0.5: where a tap snaps and how far ◀ ▶ and the arrow keys move; any other step throws.
 *                                 With 0.5 a short tick is drawn at each half; the labels stay on the integers.
 *     mode: 'draw' | 'show',      show: draws `ineq` and takes no input. draw: the student builds it
 *     ineq: {lo, hi},             show mode: the inequality drawn ({lo: {v: [n, d], strict} | null, hi: ...})
 *     aria: 'Number line ...',    what a screen reader is told
 *     onChange: function () {}    draw mode: called after every change
 *   });
 *   line.get()      draw mode: the inequality drawn, in the same shape, or null while it is incomplete (an end placed and
 *                   no arrow or second end chosen yet; or nothing placed)
 *   line.state()    {mode, ends: [{v, strict}], dir: 'left' | 'right' | 'two' | null, selected, complete} (for a verifier)
 *   line.set(ineq)  line.clear()  line.disable(true | false)  line.sweep()  line.destroy()
 *   MaffsInequalityLine.matches(drawn, target)   true when drawn is the same inequality as target, every end placed
 *                   through MaffsNumberLine.placementCorrect (number-line.js, snapped): there is no second marking rule
 *                   here, and no tolerance. The circle (open or filled) and the arrow's direction must match too.
 *
 * DRAWING (draw mode, nothing is marked until the page asks)
 *   0. Or drag: press on a number and drag the way the inequality goes. The circle lands on the number pressed and the bar
 *      follows; let go at or past the last number and it is an arrow, let go on another number and that is the second end. A drag
 *      shorter than half a step is a tap. No step needs a drag: everything below does the same.
 *   1. Tap the line to place an end: it snaps to the nearest step (a whole number, or a half with step 0.5). Tap it again to move the end there.
 *   2. Tap the circle, or press "Open / filled", to change it. Open (hollow) is for < and >, filled for ≤ and ≥.
 *   3. Choose "Arrow left", "Arrow right" or "Second end". A second end is placed by tapping again, and a bar joins them.
 *   Every tap has a button: \u25c0 \u25b6 move the end one place, so a position a thumb cannot hit is reachable; the arrow keys do
 *   the same on the line, Enter or Space changes the circle. Every control is at least 44 px square.
 * The picture is one <svg> that scales with its box; numbers on the line are written with a true minus sign.
 */
(function () {
  'use strict';
  if (window.MaffsInequalityLine) return;

  var NS = 'http://www.w3.org/2000/svg';
  var VW = 360, VH = 78, PAD = 22, AXIS = 40;
  var uid = 0;

  function svg(name, attrs, parent) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) if (Object.prototype.hasOwnProperty.call(attrs, k)) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function el(tag, cls, text, parent) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function inject() {
    if (document.getElementById('maffs-ineqline-style')) return;
    var st = document.createElement('style');
    st.id = 'maffs-ineqline-style';
    st.textContent =
      '.maffs-ineqline{width:100%;max-width:560px;margin:0 auto;}' +
      '.maffs-ineqline-svg{display:block;width:100%;height:auto;touch-action:manipulation;cursor:pointer;}' +
      '.maffs-ineqline-svg[data-draw]{touch-action:none;}' +      // a sideways drag draws; the page still scrolls from anywhere else
      '.maffs-ineqline-svg:focus-visible{outline:3px solid var(--maffs-ineq-focus,currentColor);outline-offset:2px;}' +
      '.maffs-ineqline-axis{stroke:var(--maffs-ineq-ink,currentColor);stroke-width:2;}' +
      '.maffs-ineqline-tick{stroke:var(--maffs-ineq-ink,currentColor);stroke-width:1.4;}' +
      '.maffs-ineqline-num{fill:var(--maffs-ineq-ink,currentColor);font-size:12px;text-anchor:middle;}' +
      '.maffs-ineqline-bar{stroke:var(--maffs-ineq-mark,currentColor);stroke-width:6;stroke-linecap:butt;}' +
      '.maffs-ineqline-arrow{fill:var(--maffs-ineq-mark,currentColor);}' +
      '.maffs-ineqline-end{stroke:var(--maffs-ineq-mark,currentColor);stroke-width:3.2;}' +
      '.maffs-ineqline-end[data-fill="open"]{fill:var(--maffs-ineq-bg,#fff);}' +
      '.maffs-ineqline-end[data-fill="filled"]{fill:var(--maffs-ineq-mark,currentColor);}' +
      '.maffs-ineqline-end[data-selected]{stroke-width:4.6;}' +
      '.maffs-ineqline-hit{fill:transparent;stroke:none;}' +
      '.maffs-ineqline-controls{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:8px;}' +
      '.maffs-ineqline-controls button{min-width:44px;min-height:44px;padding:6px 12px;font:inherit;font-weight:600;cursor:pointer;' +
      'border:2px solid var(--maffs-ineq-ink,currentColor);border-radius:8px;background:var(--maffs-ineq-bg,#fff);color:var(--maffs-ineq-ink,inherit);}' +
      '.maffs-ineqline-controls button[aria-pressed="true"]{background:var(--maffs-ineq-mark,currentColor);color:var(--maffs-ineq-bg,#fff);}' +
      '.maffs-ineqline-controls button:disabled{opacity:.45;cursor:default;}';
    document.head.appendChild(st);
  }

  function num(f) { return Array.isArray(f) ? f[0] / f[1] : f; }
  function minus(n) { return (n < 0 ? '\u2212' : '') + Math.abs(n); }

  // the same inequality? every end through MaffsNumberLine.placementCorrect (snapped), then its circle
  function matches(a, b) {
    if (!a || !b) return false;
    var NL = window.MaffsNumberLine;
    if (!NL || typeof NL.placementCorrect !== 'function') throw new Error('MaffsInequalityLine: number-line.js must be loaded');
    var ok = true;
    ['lo', 'hi'].forEach(function (e) {
      var x = a[e], y = b[e];
      if (!x && !y) return;
      if (!x || !y) { ok = false; return; }
      if (!NL.placementCorrect({ placed: num(x.v), target: num(y.v), mode: 'snapped' })) ok = false;
      if (!!x.strict !== !!y.strict) ok = false;
    });
    return ok;
  }

  function create(mount, opts) {
    if (!mount) return null;
    inject();
    opts = opts || {};
    var min = opts.min | 0, max = opts.max | 0, mode = opts.mode === 'draw' ? 'draw' : 'show';
    var step = opts.step === undefined ? 1 : opts.step;
    if (step !== 1 && step !== 0.5) throw new Error('MaffsInequalityLine: step must be 1 or 0.5, got ' + opts.step);
    function frac(v) { return step === 0.5 && v % 1 !== 0 ? [Math.round(v * 2), 2] : [v, 1]; }
    var id = 'maffs-ineqline-' + (++uid);
    var root = el('div', 'maffs-ineqline', null, mount);
    var s = svg('svg', { 'class': 'maffs-ineqline-svg', viewBox: '0 0 ' + VW + ' ' + VH, role: 'img', 'aria-label': opts.aria || 'A number line' }, root);
    if (mode === 'draw') { s.setAttribute('tabindex', '0'); s.setAttribute('aria-roledescription', 'number line you can draw on'); s.setAttribute('data-draw', ''); }
    var W = VW - 2 * PAD;
    function X(v) { return PAD + (v - min) / (max - min) * W; }
    function nearest(clientX) {
      var r = s.getBoundingClientRect();
      var vx = (clientX - r.left) / r.width * VW;
      return Math.max(min, Math.min(max, Math.round((min + (vx - PAD) / W * (max - min)) / step) * step));
    }

    var state = { ends: [], dir: null, selected: 0, awaitingSecond: false, disabled: false };
    var layer = svg('g', { 'class': 'maffs-ineqline-layer' }, s);
    var controls = null, btn = {};

    function everyLabel() { return (max - min) > 18 ? 2 : 1; }
    function drawAxis() {
      svg('line', { 'class': 'maffs-ineqline-axis', x1: PAD - 8, y1: AXIS, x2: VW - PAD + 8, y2: AXIS }, s);
      for (var v = min; v <= max; v += step) {
        var whole = v % 1 === 0;
        svg('line', { 'class': 'maffs-ineqline-tick' + (whole ? '' : ' maffs-ineqline-tick-half'), x1: X(v), y1: AXIS - (whole ? 6 : 4), x2: X(v), y2: AXIS + (whole ? 6 : 4), 'data-tick': v }, s);
        if (whole && (v - min) % everyLabel() === 0) {
          var t = svg('text', { 'class': 'maffs-ineqline-num', x: X(v), y: AXIS + 22 }, s);
          t.textContent = minus(v);
        }
      }
    }
    drawAxis();
    s.insertBefore(layer, null);

    function complete() {
      return state.ends.length === 2 || (state.ends.length === 1 && (state.dir === 'left' || state.dir === 'right'));
    }
    function build() {
      var ends = state.ends.slice().sort(function (a, b) { return a.v - b.v; });
      if (!complete()) return null;
      if (ends.length === 2) return { lo: { v: frac(ends[0].v), strict: ends[0].strict }, hi: { v: frac(ends[1].v), strict: ends[1].strict } };
      var e = ends[0];
      return state.dir === 'right' ? { lo: { v: frac(e.v), strict: e.strict }, hi: null } : { lo: null, hi: { v: frac(e.v), strict: e.strict } };
    }
    function render() {
      while (layer.firstChild) layer.removeChild(layer.firstChild);
      var ends = state.ends.slice().sort(function (a, b) { return a.v - b.v; });
      var two = ends.length === 2;
      if (two) svg('line', { 'class': 'maffs-ineqline-bar', x1: X(ends[0].v), y1: AXIS, x2: X(ends[1].v), y2: AXIS, 'data-part': 'bar' }, layer);
      if (!two && ends.length === 1 && (state.dir === 'left' || state.dir === 'right')) {
        var x0 = X(ends[0].v), right = state.dir === 'right', xe = right ? VW - PAD + 6 : PAD - 6;
        svg('line', { 'class': 'maffs-ineqline-bar', x1: x0, y1: AXIS, x2: xe, y2: AXIS, 'data-part': 'bar' }, layer);
        svg('polygon', { 'class': 'maffs-ineqline-arrow', 'data-part': 'arrow', 'data-dir': state.dir,
          points: [xe + (right ? 12 : -12), AXIS, xe, AXIS - 9, xe, AXIS + 9].join(' ') }, layer);
      }
      ends.forEach(function (e, i) {
        var idx = state.ends.indexOf(e);
        var c = svg('circle', { 'class': 'maffs-ineqline-end', cx: X(e.v), cy: AXIS, r: 8, 'data-end': e.v, 'data-fill': e.strict ? 'open' : 'filled' }, layer);
        if (mode === 'draw' && idx === state.selected) c.setAttribute('data-selected', '');
        if (mode === 'draw') {
          var hit = svg('circle', { 'class': 'maffs-ineqline-hit', cx: X(e.v), cy: AXIS, r: 24, 'data-hit': e.v }, layer);
          hit.addEventListener('click', function (ev) { ev.stopPropagation(); if (!state.disabled) { state.selected = idx; toggleFill(); } });
        }
      });
      if (controls) refreshControls();
      var desc = describe();
      s.setAttribute('aria-label', (opts.aria || 'A number line') + (desc ? '. ' + desc : ''));
    }
    function describe() {
      var q = build();
      if (!q) return state.ends.length ? 'An end is placed at ' + minus(state.ends[0].v) + (state.ends[0].strict ? ' (open)' : ' (filled)') + '; choose an arrow or a second end.' : '';
      var t = function (e) { return minus(num(e.v)) + (e.strict ? ' open' : ' filled'); };
      return q.lo && q.hi ? 'From ' + t(q.lo) + ' to ' + t(q.hi) : q.lo ? 'From ' + t(q.lo) + ', arrow right' : 'From ' + t(q.hi) + ', arrow left';
    }
    function changed() { render(); if (typeof opts.onChange === 'function') opts.onChange(); }

    function place(v) {
      if (state.disabled) return;
      if (state.awaitingSecond && state.ends.length === 1) {
        if (v === state.ends[0].v) return;
        state.ends.push({ v: v, strict: state.ends[0].strict });
        state.selected = 1; state.awaitingSecond = false; state.dir = 'two';
      } else if (!state.ends.length) {
        state.ends.push({ v: v, strict: true });
        state.selected = 0;
      } else {
        var other = state.ends[1 - state.selected];
        if (other && other.v === v) return;
        state.ends[state.selected].v = v;
      }
      changed();
    }
    function nudge(d) {
      if (state.disabled || !state.ends.length) return;
      // after "Second end" the first step left or right puts that end beside the first, so it can be drawn without tapping
      if (state.awaitingSecond && state.ends.length === 1) { var w = state.ends[0].v + d * step; if (w >= min && w <= max) place(w); return; }
      var e = state.ends[state.selected], v = Math.max(min, Math.min(max, e.v + d * step)), other = state.ends[1 - state.selected];
      if (other && other.v === v) return;
      e.v = v; changed();
    }
    function toggleFill() {
      if (state.disabled || !state.ends.length) return;
      state.ends[state.selected].strict = !state.ends[state.selected].strict;
      changed();
    }
    function chooseDir(d) {
      if (state.disabled || state.ends.length !== 1) return;
      if (d === 'two') { state.awaitingSecond = true; state.dir = null; } else { state.awaitingSecond = false; state.dir = d; }
      changed();
    }
    function clear() { state = { ends: [], dir: null, selected: 0, awaitingSecond: false, disabled: state.disabled }; render(); if (typeof opts.onChange === 'function') opts.onChange(); }
    function setIneq(q) {
      state.ends = []; state.dir = null; state.awaitingSecond = false; state.selected = 0;
      if (q) {
        if (q.lo && q.hi) { state.ends = [{ v: num(q.lo.v), strict: !!q.lo.strict }, { v: num(q.hi.v), strict: !!q.hi.strict }]; state.dir = 'two'; }
        else if (q.lo) { state.ends = [{ v: num(q.lo.v), strict: !!q.lo.strict }]; state.dir = 'right'; }
        else if (q.hi) { state.ends = [{ v: num(q.hi.v), strict: !!q.hi.strict }]; state.dir = 'left'; }
      }
      render();
    }

    if (mode === 'draw') {
      // Drag to draw. The pointer is captured only once it has moved half a step, so a tap (on the line or on a circle) is as it was.
      var drag = null, dragged = false;
      function steps(clientX) {       // where the pointer is, in the line's own numbers, not snapped
        var r = s.getBoundingClientRect();
        return min + ((clientX - r.left) / r.width * VW - PAD) / W * (max - min);
      }
      function snapshot() { return { ends: state.ends.map(function (e) { return { v: e.v, strict: e.strict }; }), dir: state.dir, selected: state.selected, awaitingSecond: state.awaitingSecond }; }
      function restore(was) { state.ends = was.ends; state.dir = was.dir; state.selected = was.selected; state.awaitingSecond = was.awaitingSecond; }
      s.addEventListener('pointerdown', function (ev) {
        dragged = false;
        if (state.disabled || ev.button > 0 || ev.isPrimary === false) return;
        drag = { id: ev.pointerId, from: nearest(ev.clientX), x: steps(ev.clientX), was: snapshot() };
      });
      s.addEventListener('pointermove', function (ev) {
        if (!drag || ev.pointerId !== drag.id || state.disabled) return;
        if (!dragged) {
          if (Math.abs(steps(ev.clientX) - drag.x) < step / 2) return;
          dragged = true;
          try { s.setPointerCapture(drag.id); } catch (e) { /* a pointer the browser no longer holds: the drag goes on without capture */ }
        }
        var from = drag.from, to = nearest(ev.clientX);
        var had = drag.was.ends.filter(function (e) { return e.v === from; })[0], strict = had ? had.strict : true;
        state.ends = [{ v: from, strict: strict }]; state.selected = 0; state.awaitingSecond = false; state.dir = null;
        if (to !== from) {
          if (to === max && to > from) state.dir = 'right';
          else if (to === min && to < from) state.dir = 'left';
          else { state.ends.push({ v: to, strict: strict }); state.selected = 1; state.dir = 'two'; }
        }
        changed();
      });
      s.addEventListener('pointerup', function (ev) { if (drag && ev.pointerId === drag.id) drag = null; });
      s.addEventListener('pointercancel', function (ev) {
        if (!drag || ev.pointerId !== drag.id) return;
        if (dragged) { restore(drag.was); changed(); }
        drag = null;
      });
      // the click that ends a drag places nothing and toggles nothing: caught on the way down, before a circle can hear it
      s.addEventListener('click', function (ev) { if (dragged) { dragged = false; ev.stopImmediatePropagation(); } }, true);
      s.addEventListener('click', function (ev) { if (!state.disabled) place(nearest(ev.clientX)); });
      s.addEventListener('keydown', function (ev) {
        if (ev.key === 'ArrowLeft') { nudge(-1); ev.preventDefault(); }
        else if (ev.key === 'ArrowRight') { nudge(1); ev.preventDefault(); }
        else if (ev.key === 'Enter' || ev.key === ' ') { if (state.ends.length) toggleFill(); else place(Math.round((min + max) / 2)); ev.preventDefault(); }
      });
      controls = el('div', 'maffs-ineqline-controls', null, root);
      var mk = function (name, label, aria, fn) {
        var b = el('button', null, label, controls);
        b.type = 'button'; b.setAttribute('aria-label', aria); b.setAttribute('data-btn', name);
        b.addEventListener('click', fn);
        btn[name] = b;
      };
      mk('left', '\u25c0', 'Move the end one step left', function () { nudge(-1); });
      mk('right', '\u25b6', 'Move the end one step right', function () { nudge(1); });
      mk('fill', 'Open / filled', 'Change the circle between open and filled', toggleFill);
      mk('arrow-left', 'Arrow \u25c0', 'Arrow pointing left', function () { chooseDir('left'); });
      mk('arrow-right', 'Arrow \u25b6', 'Arrow pointing right', function () { chooseDir('right'); });
      mk('two', 'Second end', 'Add a second end', function () { chooseDir('two'); });
      mk('clear', 'Clear', 'Start the line again', clear);
    }
    function refreshControls() {
      var one = state.ends.length === 1, any = state.ends.length > 0;
      btn.left.disabled = btn.right.disabled = btn.fill.disabled = !any || state.disabled;
      btn['arrow-left'].disabled = btn['arrow-right'].disabled = btn.two.disabled = !one || state.disabled;
      btn['arrow-left'].setAttribute('aria-pressed', String(state.dir === 'left'));
      btn['arrow-right'].setAttribute('aria-pressed', String(state.dir === 'right'));
      btn.two.setAttribute('aria-pressed', String(!!state.awaitingSecond));
      btn.clear.disabled = !any || state.disabled;
    }

    function sweep() {
      if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      var bar = layer.querySelector('[data-part=bar]');
      if (!bar || !bar.animate) return;
      var from = +bar.getAttribute('x1'), to = +bar.getAttribute('x2'), arrow = layer.querySelector('[data-part=arrow]'), how = { duration: 900, easing: 'linear' };
      bar.style.transformOrigin = from + 'px ' + AXIS + 'px';
      bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], how);
      if (arrow) arrow.animate([{ transform: 'translateX(' + (from - to) + 'px)' }, { transform: 'translateX(0px)' }], how);
    }
    if (opts.ineq) setIneq(opts.ineq); else render();
    return {
      el: root, svg: s,
      get: build,
      state: function () { return { mode: mode, step: step, ends: state.ends.map(function (e) { return { v: e.v, strict: e.strict }; }), dir: state.dir, selected: state.selected, complete: complete(), disabled: state.disabled, window: [min, max] }; },
      // set(ineq, { endsOnly: true }) shows a one-ended inequality's circle alone, with no bar or arrow yet (a worked example's step)
      set: function (q, o) { setIneq(q); if (o && o.endsOnly && state.ends.length === 1) { state.dir = null; render(); } }, clear: clear,
      disable: function (on) { state.disabled = !!on; render(); },
      // A worked example: the bar (and arrow) draw out from the first end, as a finger would drag them. Nothing moves under
      // reduced motion, and the finished drawing is there either way.
      sweep: sweep,
      destroy: function () { if (root.parentNode) root.parentNode.removeChild(root); }
    };
  }

  window.MaffsInequalityLine = { create: create, matches: matches };
})();
