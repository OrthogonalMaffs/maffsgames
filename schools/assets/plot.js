/* MaffsPlot: one pair of axes and the curves on it, drawn in SVG. One copy, for every game that only draws a graph
 * (Jon, 27 Nov 2026; contract D-BY-DX-GRAPH).
 *
 * WHY THIS EXISTS
 * ---------------
 * Y So Steep?, Graph Transformer, Graph Sketcher and Gradient Hunter each draw axes, a curve and labels on a canvas
 * of their own: the same job done four times, in four ways. This is the one plotter for that job. No canvas, no
 * library: an <svg> that scales with its box, and KaTeX (which the page already loads) for every piece of text.
 *
 * WHO USES IT
 * -----------
 *   games/d-by-dx-why/   the question's graph (f, then the gradient function f' drawn in over it once answered) and
 *                        the start screen (two pens drawing f and f' together).
 *   Still to come: integration's check step in the same game, and the four graphing games above where they only draw
 *   (docs/todo.md, PLOT-MIGRATE). Their dragging and tapping stays in their own pages: this reads no pointer.
 *
 * WHAT IT DRAWS
 * -------------
 *   var plot = MaffsPlot.create(mount, {
 *     x: [x0, x1], y: [y0, y1],    the window. The caller gives it; this never chooses one.
 *     square: true,                optional: one grid unit is the same length on both axes. The picture is shaped from
 *                                  the window (the longer span is 360 viewBox units, the other follows, margins as they
 *                                  are), so a tall window gives a tall picture; plot.state().viewBox and .box give its
 *                                  size. Without it the picture is the fixed 480 x 340 and each axis fills its side
 *                                  (Y So Steep and d by dx draw exactly as before).
 *     ticks: 'num' | 'pi',         x ticks at nice numbers (1, 2 or 5 times a power of ten), or at multiples of pi/2
 *     grid: 1,                     optional: a grid line at every multiple of this on both axes (a squared grid where
 *                                  the caller's window has equal units), and ticks at multiples of it (1, 2, 5 or 10 times
 *                                  it), the same step on both axes, at most nine gaps across the wider of the two spans.
 *                                  Grid lines closer than 7 viewBox units are left out. Without it, as above.
 *     grid: [gx, gy],              a scale for each axis: one square is worth gx along and gy up, and is still drawn
 *                                  square (with square: true the picture is shaped from the window counted in squares).
 *                                  Ticks at the same number of squares on both axes, numbered in each axis's own units.
 *     xLabel: 't', yLabel: 's',    the axis letters, in TeX
 *     aria: 'Graph of ...'         what a screen reader is told (the picture is one image to it)
 *   });
 *   plot.add('f', fn, { tone: 1, label: 'f(t)' });                      a curve, there at once
 *   plot.add('d', fn, { tone: 2, label: "f'(t)", reveal: true });       a curve that draws in, left to right (0.6 s)
 *   plot.pens([{ id, fn, tone, label }, ...], { duration, hold, onLand, onDone });   curves drawn together at the same
 *                                    x, each with a blinking tip; onLand runs as they finish, onDone `hold` ms later
 *   plot.point('c', 0, 3, { tone: 3, label: '(0, 3)', pos: 'nw', hollow: false })    a dot at (x, y) in the plot's
 *                                    coordinates, 12 viewBox units across (9 px on a 360 px-wide plot); hollow draws a
 *                                    ring. Its label sits clear of the dot, on the side `pos` names (n, ne, e, se, s, sw,
 *                                    w, nw; ne by default)
 *   plot.segment('run', [1, 5], [2, 5], { tone: 3, dash: true, label: '1', side: -1, align: 'start' })   a straight
 *                                    segment, its label at the midpoint, offset from the line: above it (to the right of an
 *                                    upright one, and above a segment of no length) by default, the other side with
 *                                    side: -1; align: 'start' starts the label level with the segment's first end instead
 *                                    (a label longer than its segment then runs on past the second end, not the first)
 *                                    Marks have no reveal: they are there at once, so reduced motion changes nothing.
 *   plot.shade('R', [[x, y], ...], { tone: 3, pattern: 'hatch' | 'dots' | 'cross', label: 'R' })   a filled region (a polygon in
 *                                    the plot's coordinates) under every curve and mark, clipped to the box: the tone's colour at
 *                                    low strength and a pattern in it, so it never relies on colour alone. Redrawn by id, removed
 *                                    by plot.remove(id). A page that never calls it draws exactly as before.
 *   plot.through('c', [[x, y], ...], { tone: 1, smooth: true, tension: 0.3 })   a curve through the given points (Gradient Hunter,
 *                                    PLOT-MIGRATE): a cardinal spline with smooth: true (3 or more points), otherwise straight lines
 *                                    between them. Same options as plot.add. The curve passes through every point; its slope
 *                                    at a point is (y[i+1] - y[i-1]) / (x[i+1] - x[i-1]) (one-sided at an end), whatever the
 *                                    tension. The points' x must rise. MaffsPlot.through(pts, o) is the same curve as a plain
 *                                    function of x, for a caller that wants its values.
 *   plot.point('c', x, y, { pulse: true })   a dot that pulses (grows and fades, once a second) to say "press me";
 *                                    still, and ringed, under prefers-reduced-motion. data-pulse is on the circle.
 *   plot.toData(px, py)    where a point of the page (client pixels) is, in the plot's coordinates: { x, y, inside } (inside: within the box).
 *   plot.toClient(x, y)              the reverse: { x, y } in client pixels, so a caller can measure how many pixels a press
 *                                    missed a point by. The plot reads no pointer itself: the page listens and asks.
 *   plot.remove(id)  plot.clear()  plot.reset(opts)  plot.finish()  plot.pause()  plot.resume()  plot.destroy()
 *   plot.describe(text)              change what a screen reader is told
 *   plot.state()                     the window, the box, each curve's progress and each mark (for a verifier)
 *
 *   - Axes go through 0 where 0 is in the window, otherwise along the edge nearer 0; a light grid and ticks at the
 *     same steps. Tick labels, the axis letters and each curve's label (at the curve's right-hand end, in the curve's
 *     colour) are KaTeX in an HTML layer over the SVG.
 *   - A curve is a function of one number, sampled at least once for every 2 px of width. A value that is not finite
 *     breaks the line: the two sides are never joined across it.
 *   - Marks (points and segments) are drawn over the curves; segments are clipped to the box as curves are,
 *     points are not. A mark's label is placed once its size is known (and again whenever the plot changes size), kept
 *     inside the picture, and a tick label it would cover is hidden while it is there.
 *   - Animation runs on animation frames, only while the plot is on screen and the tab is showing (a hidden tab or a
 *     closed fold-out pauses it, and it carries on from where it was). With prefers-reduced-motion nothing animates:
 *     a curve is there at once, pens have no tips.
 *
 * COLOURS
 * -------
 * From the page's CSS variables, with currentColor where a page sets none:
 *   --maffs-plot-1, --maffs-plot-2   the two curve tones (a page chooses each at 3:1 or better on its background)
 *   --maffs-plot-3                   a third tone, for marks only (points and segments): curves take 1 or 2
 *   --maffs-plot-axis, --maffs-plot-grid
 *   --maffs-plot-halo                a mark label's halo, the page's background behind the plot (none if unset),
 *                                    so a label stays legible where it crosses a line or an axis
 * The tones never differ by colour alone: tone 2 is drawn wider, and a curve given `dash: true` is dashed. A segment
 * of tone 2 is the widest, tone 3 between tones 1 and 2; dash: true dashes it; a hollow point is a ring.
 *
 * FOR A VERIFIER
 * --------------
 * The <svg> has a viewBox of 0 0 480 340. Each curve's <path class="maffs-plot-curve"> carries data-curve (its id),
 * data-tone, data-progress (0 to 1), the window as data-x0, data-x1, data-y0, data-y1 and the plot box as data-box
 * ("left top width height", viewBox units), so a point (px, py) of its `d` maps back to
 *   x = x0 + (px - left) / width * (x1 - x0),   y = y1 - (py - top) / height * (y1 - y0).
 * A pen's tip is <circle class="maffs-plot-tip" data-curve="..."> at the same coordinates.
 * A point is <circle class="maffs-plot-point" data-point="id"> (its centre cx, cy), a segment <line class="maffs-plot-seg"
 * data-segment="id"> (x1 y1 x2 y2), each with data-tone and the same data-x0..data-y1 and data-box as a curve; a mark's
 * A shade is <polygon class="maffs-plot-shade" data-shade="id"> (data-tone, data-pattern, the points in viewBox units, the same
 * data-x0..data-y1 and data-box), its label <text class="maffs-plot-shade-label">; plot.state().shades lists them in plot units.
 * A mark's label is <span class="maffs-plot-mark-label"> with data-point or data-segment (its id), in the HTML layer.
 */
(function () {
  'use strict';
  if (window.MaffsPlot) return;

  var NS = 'http://www.w3.org/2000/svg';
  var VW0 = 480, VH0 = 340;                             // the viewBox
  var BOX0 = { l: 46, t: 28, w: 364, h: 280 };           // the plot box inside it: room for labels left, right, above, below
  var REVEAL_MS = 600;
  var SQUARE_LONG = 360;                                // square: true, the longer span's length in viewBox units
  var uid = 0;

  // A curve through points as a function of x (PLOT-MIGRATE, Gradient Hunter). smooth: a cardinal spline (the canvas's
  // bezier with control points p1 + t(p2 - p0) and p2 - t(p3 - p1), the end points repeated), found by bisection on the
  // segment's x; otherwise straight lines. NaN outside the first and last x, so the line is not joined past its ends.
  function through(pts, o) {
    o = o || {};
    var P = (pts || []).map(function (p) { return [+p[0], +p[1]]; });
    var n = P.length, t = typeof o.tension === 'number' ? o.tension : 0.3, smooth = o.smooth !== false && n > 2;
    return function (x) {
      if (!n || !(x >= P[0][0]) || !(x <= P[n - 1][0])) return NaN;
      var i = 0;
      while (i < n - 2 && x > P[i + 1][0]) i++;
      if (n === 1) return P[0][1];
      var p1 = P[i], p2 = P[i + 1];
      if (!smooth) return p2[0] === p1[0] ? p1[1] : p1[1] + (p2[1] - p1[1]) * (x - p1[0]) / (p2[0] - p1[0]);
      var p0 = P[Math.max(0, i - 1)], p3 = P[Math.min(n - 1, i + 2)];
      var c1x = p1[0] + (p2[0] - p0[0]) * t, c1y = p1[1] + (p2[1] - p0[1]) * t;
      var c2x = p2[0] - (p3[0] - p1[0]) * t, c2y = p2[1] - (p3[1] - p1[1]) * t;
      function bz(s, a, b, c, d) { var u = 1 - s; return u * u * u * a + 3 * u * u * s * b + 3 * u * s * s * c + s * s * s * d; }
      var lo = 0, hi = 1;
      for (var k = 0; k < 40; k++) { var mid = (lo + hi) / 2; if (bz(mid, p1[0], c1x, c2x, p2[0]) < x) lo = mid; else hi = mid; }
      return bz((lo + hi) / 2, p1[1], c1y, c2y, p2[1]);
    };
  }

  function reducedMotion() {
    return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  }

  function injectStyleOnce() {
    if (document.getElementById('maffs-plot-style')) return;
    var st = document.createElement('style');
    st.id = 'maffs-plot-style';
    st.textContent =
      '.maffs-plot{position:relative;width:100%;container-type:inline-size;line-height:1;}' +
      '.maffs-plot-svg{display:block;width:100%;height:auto;overflow:visible;}' +
      '.maffs-plot-grid line{stroke:var(--maffs-plot-grid,currentColor);stroke-opacity:.16;stroke-width:1;}' +
      '.maffs-plot-axes line{stroke:var(--maffs-plot-axis,currentColor);stroke-opacity:.8;stroke-width:1.6;}' +
      '.maffs-plot-axes polygon{fill:var(--maffs-plot-axis,currentColor);fill-opacity:.8;}' +
      '.maffs-plot-curve{fill:none;stroke-linecap:round;stroke-linejoin:round;}' +
      '.maffs-plot-curve[data-tone="1"]{stroke:var(--maffs-plot-1,currentColor);stroke-width:2.6;}' +
      '.maffs-plot-curve[data-tone="2"]{stroke:var(--maffs-plot-2,currentColor);stroke-width:4.4;}' +
      '.maffs-plot-curve[data-dash]{stroke-dasharray:11 7;}' +
      '.maffs-plot-tip{stroke:none;animation:maffs-plot-blink .8s ease-in-out infinite;}' +
      '.maffs-plot-tip[data-tone="1"]{fill:var(--maffs-plot-1,currentColor);}' +
      '.maffs-plot-tip[data-tone="2"]{fill:var(--maffs-plot-2,currentColor);}' +
      '@keyframes maffs-plot-blink{0%,100%{opacity:1;}50%{opacity:.3;}}' +
      '.maffs-plot-point{stroke:none;}' +
      '.maffs-plot-point[data-tone="1"]{fill:var(--maffs-plot-1,currentColor);}' +
      '.maffs-plot-point[data-tone="2"]{fill:var(--maffs-plot-2,currentColor);}' +
      '.maffs-plot-point[data-tone="3"]{fill:var(--maffs-plot-3,currentColor);}' +
      '.maffs-plot-point[data-pulse]{stroke-width:5;stroke-opacity:.4;}' +
      '.maffs-plot-point[data-pulse][data-tone="1"]{stroke:var(--maffs-plot-1,currentColor);}' +
      '.maffs-plot-point[data-pulse][data-tone="2"]{stroke:var(--maffs-plot-2,currentColor);}' +
      '.maffs-plot-point[data-pulse][data-tone="3"]{stroke:var(--maffs-plot-3,currentColor);}' +
      '@media (prefers-reduced-motion:no-preference){.maffs-plot-point[data-pulse]{transform-box:fill-box;transform-origin:center;animation:maffs-plot-pulse 1s ease-in-out infinite;}}' +
      '@keyframes maffs-plot-pulse{0%,100%{transform:scale(1);opacity:1;}50%{transform:scale(1.4);opacity:.7;}}' +
      '.maffs-plot-point[data-hollow]{fill:none;stroke-width:2.6;}' +
      '.maffs-plot-point[data-hollow][data-tone="1"]{stroke:var(--maffs-plot-1,currentColor);}' +
      '.maffs-plot-point[data-hollow][data-tone="2"]{stroke:var(--maffs-plot-2,currentColor);}' +
      '.maffs-plot-point[data-hollow][data-tone="3"]{stroke:var(--maffs-plot-3,currentColor);}' +
      '.maffs-plot-seg{stroke-linecap:round;}' +
      '.maffs-plot-seg[data-tone="1"]{stroke:var(--maffs-plot-1,currentColor);stroke-width:2.6;}' +
      '.maffs-plot-seg[data-tone="2"]{stroke:var(--maffs-plot-2,currentColor);stroke-width:4.4;}' +
      '.maffs-plot-seg[data-tone="3"]{stroke:var(--maffs-plot-3,currentColor);stroke-width:3.4;}' +
      '.maffs-plot-seg[data-dash]{stroke-dasharray:7 5;stroke-linecap:butt;}' +
      '.maffs-plot-shade-label{font-weight:700;font-size:22px;fill:var(--maffs-plot-1,currentColor);paint-order:stroke;stroke:var(--maffs-plot-halo,transparent);stroke-width:4px;stroke-linejoin:round;}' +
      '.maffs-plot-mark-label{font-weight:700;text-shadow:0 0 2px var(--maffs-plot-halo,transparent),0 0 3px var(--maffs-plot-halo,transparent),0 0 4px var(--maffs-plot-halo,transparent);}' +
      '.maffs-plot-mark-label[data-tone="1"]{color:var(--maffs-plot-1,currentColor);}' +
      '.maffs-plot-mark-label[data-tone="2"]{color:var(--maffs-plot-2,currentColor);}' +
      '.maffs-plot-mark-label[data-tone="3"]{color:var(--maffs-plot-3,currentColor);}' +
      '.maffs-plot-labels{position:absolute;top:0;left:0;right:0;bottom:0;pointer-events:none;' +
      'font-size:11px;font-size:clamp(10.5px,3.3cqw,15px);}' +
      '.maffs-plot-labels>span{position:absolute;white-space:nowrap;}' +
      '.maffs-plot-labels .katex{font-size:1em;}' +
      '.maffs-plot-tick{color:var(--maffs-plot-axis,currentColor);opacity:.9;}' +
      '.maffs-plot-tick-x{transform:translate(-50%,0);}' +
      '.maffs-plot-tick-y{transform:translate(-100%,-50%);}' +
      '.maffs-plot-letter{font-size:1.2em;color:var(--maffs-plot-axis,currentColor);}' +
      '.maffs-plot-letter-x{transform:translate(0,-50%);}' +
      '.maffs-plot-letter-y{transform:translate(-50%,-100%);}' +
      '.maffs-plot-name{font-size:1.2em;font-weight:700;transform:translate(0,-50%);opacity:0;transition:opacity .25s;}' +
      '.maffs-plot-name.is-on{opacity:1;}' +
      '.maffs-plot-name[data-tone="1"]{color:var(--maffs-plot-1,currentColor);}' +
      '.maffs-plot-name[data-tone="2"]{color:var(--maffs-plot-2,currentColor);}' +
      '@media (prefers-reduced-motion: reduce){.maffs-plot-tip{animation:none;}.maffs-plot-name{transition:none;}}';
    document.head.appendChild(st);
  }

  function svg(name, attrs, parent) {
    var el = document.createElementNS(NS, name);
    for (var k in attrs) if (Object.prototype.hasOwnProperty.call(attrs, k)) el.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(el);
    return el;
  }
  function num(v) { return (Math.round(v * 100) / 100).toString(); }

  // TeX into an element: KaTeX where the page has it, the bare string where it does not.
  function tex(el, s) {
    if (window.katex && typeof window.katex.render === 'function') {
      try { window.katex.render(String(s), el, { throwOnError: false }); return; } catch (e) { /* fall through */ }
    }
    el.textContent = String(s);
  }

  /* A step of 1, 2 or 5 times a power of ten that gives at most `most` gaps across the span. */
  function niceStep(span, most) {
    var raw = span / most, p = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10)), f = raw / p;
    return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 5 ? 5 : 10) * p;
  }
  // The multiples of step in [lo, hi], each with its label in TeX.
  function numTicks(lo, hi, most) {
    return stepTicks(lo, hi, niceStep(hi - lo, most));
  }
  function stepTicks(lo, hi, step) {
    var dec = Math.max(0, -Math.floor(Math.log(step) / Math.LN10 + 1e-9));
    var out = [], eps = step * 1e-6;
    for (var k = Math.ceil((lo - eps) / step); k * step <= hi + eps; k++) {
      var v = k * step;
      out.push({ v: v, tex: String(parseFloat(v.toFixed(dec))) });
    }
    return out;
  }
  /* With a grid: ticks at 1, 2, 5 or 10 times the grid step (and so on), the same on both axes, at most nine gaps
     across the wider span. */
  function gridStep(g, span) {
    var m = [1, 2, 5], k = 0, p = 1;
    while (span / (g * m[k] * p) > 9) { k++; if (k === 3) { k = 0; p *= 10; } }
    return g * m[k] * p;
  }
  // Multiples of pi/2 (of pi, or of 2 pi, when there would be more than eight), each named in pi.
  function piTicks(lo, hi) {
    var h = Math.PI / 2, m = 1;
    while ((hi - lo) / (h * m) > 8) m *= 2;
    var out = [], eps = 1e-9;
    for (var k = Math.ceil(lo / (h * m) - eps); k * h * m <= hi + eps; k++) {
      var n = k * m;                                   // the tick is n times pi/2
      var a = Math.abs(n), sign = n < 0 ? '-' : '', t;
      if (n === 0) t = '0';
      else if (a % 2 === 0) t = sign + (a === 2 ? '' : String(a / 2)) + '\\pi';
      else t = sign + '\\frac{' + (a === 1 ? '' : String(a)) + '\\pi}{2}';
      out.push({ v: n * h, tex: t });
    }
    return out;
  }

  function create(mount, opts) {
    if (!mount) return null;
    injectStyleOnce();
    var id = 'maffs-plot-' + (++uid);
    var root = document.createElement('div');
    root.className = 'maffs-plot';
    root.setAttribute('role', 'img');
    mount.appendChild(root);

    // This plot's picture: the fixed landscape one, or (square: true) one shaped from the window, see build().
    var VW = VW0, VH = VH0, BOX = { l: BOX0.l, t: BOX0.t, w: BOX0.w, h: BOX0.h };
    var win, el, layer, curves = [], marks = [], shades = [], anim = null, frame = 0, last = 0;
    var held = false, seen = true, destroyed = false, io = null, ro = null;

    function X(x) { return BOX.l + (x - win.x0) / (win.x1 - win.x0) * BOX.w; }
    function Y(y) { return BOX.t + (win.y1 - y) / (win.y1 - win.y0) * BOX.h; }
    function pct(v, of) { return (v / of * 100).toFixed(3) + '%'; }
    function span(cls, left, top, s) {
      var e = document.createElement('span');
      e.className = cls;
      e.style.left = pct(left, VW);
      e.style.top = pct(top, VH);
      if (s != null) tex(e, s);
      layer.appendChild(e);
      return e;
    }

    function build(o) {
      o = o || {};
      win = { x0: +o.x[0], x1: +o.x[1], y0: +o.y[0], y1: +o.y[1], ticks: o.ticks === 'pi' ? 'pi' : 'num', grid: +o.grid > 0 ? +o.grid : 0 };
      var scaled = Array.isArray(o.grid) && +o.grid[0] > 0 && +o.grid[1] > 0;
      win.gx = scaled ? +o.grid[0] : win.grid;
      win.gy = scaled ? +o.grid[1] : win.grid;
      if (scaled) win.grid = 1;
      if (o.square) {
        // One grid unit is as long on the y axis as on the x axis: the longer span is LONG viewBox units, the other
        // follows, and the margins stay as they are, so a tall window gives a tall picture.
        // With a scale per axis the window is counted in squares; otherwise in units, as before.
        var across = (win.x1 - win.x0) / (scaled ? win.gx : 1), up = (win.y1 - win.y0) / (scaled ? win.gy : 1);
        var u = SQUARE_LONG / Math.max(across, up);
        BOX.w = u * across; BOX.h = u * up;
        VW = BOX.l + BOX.w + (VW0 - BOX0.l - BOX0.w); VH = BOX.t + BOX.h + (VH0 - BOX0.t - BOX0.h);
        win.square = true;
      } else {
        VW = VW0; VH = VH0; BOX.w = BOX0.w; BOX.h = BOX0.h;
      }
      stopAnim();
      curves = [];
      marks = [];
      shades = [];
      root.innerHTML = '';
      root.setAttribute('aria-label', o.aria || 'A graph');
      el = svg('svg', { 'class': 'maffs-plot-svg', viewBox: '0 0 ' + VW + ' ' + VH, 'aria-hidden': 'true', focusable: 'false' }, root);
      var defs = svg('defs', {}, el);
      svg('rect', { x: BOX.l, y: BOX.t, width: BOX.w, height: BOX.h }, svg('clipPath', { id: id + '-box' }, defs));
      el._defs = defs;
      layer = document.createElement('div');
      layer.className = 'maffs-plot-labels';
      layer.setAttribute('aria-hidden', 'true');
      root.appendChild(layer);

      // The axes: through 0 where 0 is in the window, otherwise along the edge nearer 0.
      var ax = win.y0 <= 0 && 0 <= win.y1 ? 0 : (win.y0 > 0 ? win.y0 : win.y1);     // the x-axis is the line y = ax
      var ay = win.x0 <= 0 && 0 <= win.x1 ? 0 : (win.x0 > 0 ? win.x0 : win.x1);     // the y-axis is the line x = ay
      var both = ax === 0 && ay === 0;                  // the axes cross at 0: it is written once at most
      var xt = win.ticks === 'pi' ? piTicks(win.x0, win.x1) : numTicks(win.x0, win.x1, 5);
      var yt = numTicks(win.y0, win.y1, 6);
      var grid = svg('g', { 'class': 'maffs-plot-grid' }, el), axes = svg('g', { 'class': 'maffs-plot-axes' }, el);
      var b = BOX.t + BOX.h, r = BOX.l + BOX.w, i, t;
      if (win.grid) {                                   // a grid line at every multiple of the grid step; ticks at a step of it
        // Counted in squares along each axis (gx, gy), so the two axes are numbered every same number of squares.
        var cols = (win.x1 - win.x0) / win.gx, rows = (win.y1 - win.y0) / win.gy;
        var every = gridStep(1, Math.max(cols, rows));
        xt = stepTicks(win.x0, win.x1, every * win.gx);
        yt = stepTicks(win.y0, win.y1, every * win.gy);
        var lx = BOX.w / cols >= 7 ? win.gx : every * win.gx, ly = BOX.h / rows >= 7 ? win.gy : every * win.gy, k;
        for (k = Math.ceil(win.x0 / lx - 1e-9); k * lx <= win.x1 + 1e-9; k++) svg('line', { x1: num(X(k * lx)), y1: BOX.t, x2: num(X(k * lx)), y2: b, 'data-grid': 'x' }, grid);
        for (k = Math.ceil(win.y0 / ly - 1e-9); k * ly <= win.y1 + 1e-9; k++) svg('line', { x1: BOX.l, y1: num(Y(k * ly)), x2: r, y2: num(Y(k * ly)), 'data-grid': 'y' }, grid);
      }
      for (i = 0; i < xt.length; i++) {
        t = xt[i];
        if (!win.grid) svg('line', { x1: num(X(t.v)), y1: BOX.t, x2: num(X(t.v)), y2: b, 'data-grid': 'x' }, grid);
        svg('line', { x1: num(X(t.v)), y1: num(Y(ax) - 4), x2: num(X(t.v)), y2: num(Y(ax) + 4), 'data-tick': 'x', 'data-v': t.v }, axes);
        if (both && Math.abs(t.v) < 1e-9) continue;      // never under the crossing: the y-axis's 0 stands for both
        span('maffs-plot-tick maffs-plot-tick-x', X(t.v), Y(ax) + 7, t.tex).setAttribute('data-v', t.v);
      }
      for (i = 0; i < yt.length; i++) {
        t = yt[i];
        if (!win.grid) svg('line', { x1: BOX.l, y1: num(Y(t.v)), x2: r, y2: num(Y(t.v)), 'data-grid': 'y' }, grid);
        svg('line', { x1: num(X(ay) - 4), y1: num(Y(t.v)), x2: num(X(ay) + 4), y2: num(Y(t.v)), 'data-tick': 'y', 'data-v': t.v }, axes);
        if (both && win.x0 < 0 && Math.abs(t.v) < 1e-9) continue;   // nor on the x-axis's own line, when the y-axis is inside the window
        span('maffs-plot-tick maffs-plot-tick-y', X(ay) - 7, Y(t.v), t.tex).setAttribute('data-v', t.v);
      }
      svg('line', { x1: BOX.l, y1: num(Y(ax)), x2: r + 6, y2: num(Y(ax)), 'data-axis': 'x', 'data-at': ax }, axes);
      svg('line', { x1: num(X(ay)), y1: b, x2: num(X(ay)), y2: BOX.t - 6, 'data-axis': 'y', 'data-at': ay }, axes);
      svg('polygon', { points: [r + 12, Y(ax), r + 4, Y(ax) - 4, r + 4, Y(ax) + 4].map(num).join(' ') }, axes);
      svg('polygon', { points: [X(ay), BOX.t - 12, X(ay) - 4, BOX.t - 4, X(ay) + 4, BOX.t - 4].map(num).join(' ') }, axes);
      if (o.xLabel != null) span('maffs-plot-letter maffs-plot-letter-x', r + 16, Y(ax), o.xLabel).setAttribute('data-axis', 'x');
      if (o.yLabel != null) span('maffs-plot-letter maffs-plot-letter-y', X(ay), BOX.t - 14, o.yLabel).setAttribute('data-axis', 'y');

      el._shades = svg('g', { 'class': 'maffs-plot-shades', 'clip-path': 'url(#' + id + '-box)' }, el);   // under every curve and mark
      el._curves = svg('g', { 'class': 'maffs-plot-curves', 'clip-path': 'url(#' + id + '-box)' }, el);
      el._tips = svg('g', { 'class': 'maffs-plot-tips' }, el);
      el._segs = svg('g', { 'class': 'maffs-plot-segs', 'clip-path': 'url(#' + id + '-box)' }, el);
      el._points = svg('g', { 'class': 'maffs-plot-points' }, el);
      settle();
    }

    // How many samples: at least one for every 2 px of the plot's width on screen, and never fewer than 480.
    function samples() {
      var w = root.getBoundingClientRect().width || 0;
      return Math.max(480, Math.ceil(w / 2));
    }
    // The path of one curve: a new sub-path after every value that is not finite, so the line is never joined across it.
    function trace(c) {
      var n = samples(), d = '', open = false, count = 0, end = null;
      for (var i = 0; i <= n; i++) {
        var x = win.x0 + (win.x1 - win.x0) * i / n, y;
        try { y = c.fn(x); } catch (e) { y = NaN; }
        var py = typeof y === 'number' && isFinite(y) ? Y(y) : NaN;
        if (!isFinite(py) || Math.abs(py) > 1e5) { open = false; continue; }
        d += (open ? 'L' : 'M') + num(X(x)) + ' ' + num(py);
        open = true;
        count++;
        if (y >= win.y0 && y <= win.y1) end = { x: x, y: y };
      }
      c.n = n;
      c.count = count;
      c.end = end;
      c.path.setAttribute('d', d);
      c.path.setAttribute('data-samples', n);
    }
    function addCurve(cid, fn, o) {
      o = o || {};
      remove(cid);
      var tone = o.tone === 2 ? 2 : 1;
      var clip = svg('clipPath', { id: id + '-c-' + (++uid) }, el._defs);
      var rect = svg('rect', { x: BOX.l - 8, y: BOX.t - 8, width: 0, height: BOX.h + 16 }, clip);
      var g = svg('g', { 'clip-path': 'url(#' + clip.id + ')' }, el._curves);
      var path = svg('path', { 'class': 'maffs-plot-curve', 'data-curve': cid, 'data-tone': tone, 'data-progress': 0,
        'data-x0': win.x0, 'data-x1': win.x1, 'data-y0': win.y0, 'data-y1': win.y1,
        'data-box': [BOX.l, BOX.t, BOX.w, BOX.h].join(' ') }, g);
      if (o.dash) path.setAttribute('data-dash', '');
      var c = { id: cid, fn: fn, tone: tone, label: o.label, path: path, g: g, clip: clip, rect: rect, p: 0, name: null, tip: null };
      trace(c);
      if (o.label != null) {
        c.name = span('maffs-plot-name', 0, 0, o.label);
        c.name.setAttribute('data-curve', cid);
        c.name.setAttribute('data-tone', tone);
      }
      curves.push(c);
      return c;
    }
    // How much of a curve shows: everything left of the x that is p of the way across the window.
    function progress(c, p) {
      c.p = p;
      c.path.setAttribute('data-progress', (Math.round(p * 1000) / 1000).toString());
      c.rect.setAttribute('width', num(p >= 1 ? BOX.w + 16 : 8 + BOX.w * p));
      if (c.name) c.name.classList.toggle('is-on', p >= 1);
      if (!c.tip) return;
      var x = win.x0 + (win.x1 - win.x0) * p, y;
      try { y = c.fn(x); } catch (e) { y = NaN; }
      var on = p < 1 && typeof y === 'number' && isFinite(y) && y >= win.y0 && y <= win.y1;
      c.tip.setAttribute('data-x', x);
      if (on) { c.tip.setAttribute('cx', num(X(x))); c.tip.setAttribute('cy', num(Y(y))); c.tip.removeAttribute('display'); }
      else c.tip.setAttribute('display', 'none');
    }
    function dropTip(c) { if (c.tip && c.tip.parentNode) c.tip.parentNode.removeChild(c.tip); c.tip = null; }

    /* The labels at the right-hand ends: each beside its curve's last point in the window, moved apart (and clear of the
       x-axis's letter) where two would overlap. Positions are worked out as fractions of the box, so a zoomed page is
       laid out the same. */
    function settle() {
      if (destroyed || !layer) return;
      var box = root.getBoundingClientRect();
      if (!box.height) return;
      var items = [], i, c, e;
      var fixed = layer.querySelector('.maffs-plot-letter-x');
      if (fixed) items.push({ el: fixed, y: parseFloat(fixed.style.top) / 100, h: fixed.getBoundingClientRect().height / box.height, fixed: true });
      for (i = 0; i < curves.length; i++) {
        c = curves[i];
        if (!c.name || !c.end) continue;
        e = c.end;
        c.name.style.left = pct(Math.min(X(e.x) + (e.x >= win.x1 - 1e-9 ? 16 : 8), VW - 40), VW);
        items.push({ el: c.name, y: Y(e.y) / VH, h: c.name.getBoundingClientRect().height / box.height, fixed: false });
      }
      items.sort(function (a, b) { return a.y - b.y; });
      var gap = 2 / Math.max(box.height, 1), pass, need, d;
      for (pass = 0; pass < 4; pass++) {
        for (i = 1; i < items.length; i++) {
          need = (items[i - 1].h + items[i].h) / 2 + gap;
          d = need - (items[i].y - items[i - 1].y);
          if (d > 0) { if (items[i].fixed) items[i - 1].y -= d; else items[i].y += d; }
        }
        for (i = items.length - 2; i >= 0; i--) {
          need = (items[i + 1].h + items[i].h) / 2 + gap;
          d = need - (items[i + 1].y - items[i].y);
          if (d > 0) { if (items[i].fixed) items[i + 1].y += d; else items[i].y -= d; }
        }
      }
      for (i = 0; i < items.length; i++) {
        if (items[i].fixed) continue;
        var half = items[i].h / 2;
        items[i].el.style.top = (Math.max(half, Math.min(1 - half, items[i].y)) * 100).toFixed(3) + '%';
      }
      placeMarks(box);
    }

    /* ---- marks: points and segments. Each label is placed from its size (screen px turned into viewBox
       units by the plot's own width, so a zoomed page is laid out the same), kept inside the picture, and any tick label
       it covers is hidden while it is there. */
    var DIRS = { n: [0, -1], ne: [0.71, -0.71], e: [1, 0], se: [0.71, 0.71], s: [0, 1], sw: [-0.71, 0.71], w: [-1, 0], nw: [-0.71, -0.71] };
    function placeMarks(box) {
      var hidden = layer.querySelectorAll('.maffs-plot-tick[data-covered]');
      if (!marks.length && !hidden.length) return;
      var k = VW / (box.width || VW), rects = [], i, m;
      for (i = 0; i < marks.length; i++) {
        m = marks[i];
        if (!m.lab) continue;
        var r = m.lab.getBoundingClientRect(), w = r.width * k, h = r.height * k, cx, cy;
        if (m.kind === 'segment') {
          var dx = X(m.x2) - X(m.x), dy = Y(m.y2) - Y(m.y), len = Math.sqrt(dx * dx + dy * dy);
          var nx = len ? -dy / len : 0, ny = len ? dx / len : -1;                    // a segment of no length: its label above
          if (ny > 1e-9 || (Math.abs(ny) <= 1e-9 && nx < 0)) { nx = -nx; ny = -ny; }   // above, or to the right of an upright segment
          if (m.side === -1) { nx = -nx; ny = -ny; }
          var off = 6 + Math.abs(nx) * w / 2 + Math.abs(ny) * h / 2;
          cx = (X(m.x) + X(m.x2)) / 2 + nx * off;
          cy = (Y(m.y) + Y(m.y2)) / 2 + ny * off;
          if (m.align === 'start' && len) {             // slide along the segment: the label's near edge level with its first end
            var ux = dx / len, uy = dy / len, along = Math.abs(ux) * w / 2 + Math.abs(uy) * h / 2;
            cx += ux * (along - len / 2);
            cy += uy * (along - len / 2);
          }
        } else {
          var d = DIRS[m.pos] || DIRS.ne, gap = 10;
          cx = X(m.x) + d[0] * gap + (d[0] > 0 ? 1 : d[0] < 0 ? -1 : 0) * w / 2;    // the label's near corner (or edge) gap from the anchor
          cy = Y(m.y) + d[1] * gap + (d[1] > 0 ? 1 : d[1] < 0 ? -1 : 0) * h / 2;
        }
        var left = Math.max(0, Math.min(VW - w, cx - w / 2)), top = Math.max(0, Math.min(VH - h, cy - h / 2));
        m.lab.style.left = pct(left, VW);
        m.lab.style.top = pct(top, VH);
        rects.push([left, top, left + w, top + h]);
      }
      var ticks = layer.querySelectorAll('.maffs-plot-tick');
      for (i = 0; i < ticks.length; i++) {
        var t = ticks[i], tr = t.getBoundingClientRect(), rb = box, a = [(tr.left - rb.left) * k, (tr.top - rb.top) * k, (tr.right - rb.left) * k, (tr.bottom - rb.top) * k];
        var hit = false;
        for (var j = 0; j < rects.length && !hit; j++) hit = a[0] < rects[j][2] + 2 && a[2] > rects[j][0] - 2 && a[1] < rects[j][3] + 2 && a[3] > rects[j][1] - 2;
        if (hit) { t.setAttribute('data-covered', ''); t.style.visibility = 'hidden'; }
        else if (t.hasAttribute('data-covered')) { t.removeAttribute('data-covered'); t.style.visibility = ''; }
      }
    }
    function markAttrs(o) {
      o['data-x0'] = win.x0; o['data-x1'] = win.x1; o['data-y0'] = win.y0; o['data-y1'] = win.y1;
      o['data-box'] = [BOX.l, BOX.t, BOX.w, BOX.h].join(' ');
      return o;
    }
    function markLabel(m, kind, text, tone) {
      if (text == null) return;
      var e = document.createElement('span');
      e.className = 'maffs-plot-mark-label';
      e.setAttribute('data-' + kind, m.id);
      e.setAttribute('data-tone', tone);
      tex(e, text);
      layer.appendChild(e);
      m.lab = e;
    }
    function tone3(t) { return t === 2 || t === 3 ? t : 1; }
    function addMark(m) {
      remove(m.id);
      marks.push(m);
      settle();
      return api;
    }
    function point(mid, x, y, o) {
      o = o || {};
      var tone = tone3(o.tone);
      var m = { id: mid, kind: 'point', x: +x, y: +y, tone: tone, pos: o.pos, hollow: !!o.hollow, lab: null };
      m.el = svg('circle', markAttrs({ 'class': 'maffs-plot-point', 'data-point': mid, 'data-tone': tone, cx: num(X(m.x)), cy: num(Y(m.y)), r: 6 }), el._points);
      if (m.hollow) m.el.setAttribute('data-hollow', '');
      if (o.pulse) m.el.setAttribute('data-pulse', '');
      markLabel(m, 'point', o.label, tone);
      return addMark(m);
    }
    function segment(mid, a, b, o) {
      o = o || {};
      var tone = tone3(o.tone);
      var m = { id: mid, kind: 'segment', x: +a[0], y: +a[1], x2: +b[0], y2: +b[1], tone: tone, side: o.side === -1 ? -1 : 1, align: o.align === 'start' ? 'start' : 'middle', lab: null };
      m.el = svg('line', markAttrs({ 'class': 'maffs-plot-seg', 'data-segment': mid, 'data-tone': tone,
        x1: num(X(m.x)), y1: num(Y(m.y)), x2: num(X(m.x2)), y2: num(Y(m.y2)) }), el._segs);
      if (o.dash) m.el.setAttribute('data-dash', '');
      markLabel(m, 'segment', o.label, tone);
      return addMark(m);
    }


    // A filled region (REGION-SHADE, Bigger Bit PR 1): a polygon in the plot's coordinates, drawn under every curve and mark,
    // clipped to the box. Tone 1 to 3 as marks; the fill is the tone's colour at low strength AND a pattern in the tone's
    // colour (hatch, dots or cross), so the region never relies on colour alone. label: a short text (a letter) at the
    // polygon's centre. Nothing is drawn for fewer than three corners.
    function patternId(tone, pat) {
      var pid = id + '-pat-' + tone + '-' + pat;
      if (el._defs.querySelector('[id="' + pid + '"]')) return pid;
      var p = svg('pattern', { id: pid, patternUnits: 'userSpaceOnUse', width: 10, height: 10, 'data-pattern': pat, 'data-tone': tone }, el._defs);
      var col = 'var(--maffs-plot-' + tone + ',currentColor)';
      svg('rect', { width: 10, height: 10, style: 'fill:' + col + ';fill-opacity:.12;stroke:none' }, p);
      if (pat === 'dots') svg('circle', { cx: 5, cy: 5, r: 1.7, style: 'fill:' + col + ';stroke:none' }, p);
      else if (pat === 'cross') {
        svg('line', { x1: 0, y1: 5, x2: 10, y2: 5, style: 'stroke:' + col + ';stroke-width:1.6;stroke-opacity:.7' }, p);
        svg('line', { x1: 5, y1: 0, x2: 5, y2: 10, style: 'stroke:' + col + ';stroke-width:1.6;stroke-opacity:.7' }, p);
      } else {
        svg('line', { x1: 0, y1: 10, x2: 10, y2: 0, style: 'stroke:' + col + ';stroke-width:2;stroke-opacity:.7' }, p);
        svg('line', { x1: -2, y1: 2, x2: 2, y2: -2, style: 'stroke:' + col + ';stroke-width:2;stroke-opacity:.7' }, p);
        svg('line', { x1: 8, y1: 12, x2: 12, y2: 8, style: 'stroke:' + col + ';stroke-width:2;stroke-opacity:.7' }, p);
      }
      return pid;
    }
    function shade(sid, poly, o) {
      o = o || {};
      remove(sid);
      if (!poly || poly.length < 3) return api;
      var tone = tone3(o.tone), pat = o.pattern === 'dots' || o.pattern === 'cross' ? o.pattern : 'hatch';
      var g = svg('g', { 'class': 'maffs-plot-shade-g', 'data-shade': sid }, el._shades);
      svg('polygon', markAttrs({ 'class': 'maffs-plot-shade', 'data-shade': sid, 'data-tone': tone, 'data-pattern': pat,
        points: poly.map(function (p) { return num(X(+p[0])) + ' ' + num(Y(+p[1])); }).join(' '), fill: 'url(#' + patternId(tone, pat) + ')' }), g);
      var s = { id: sid, kind: 'shade', tone: tone, pattern: pat, poly: poly.map(function (p) { return [+p[0], +p[1]]; }), g: g, label: o.label == null ? null : String(o.label) };
      if (s.label !== null) {
        var cx = 0, cy = 0;
        s.poly.forEach(function (p) { cx += p[0]; cy += p[1]; });
        var t = svg('text', { 'class': 'maffs-plot-shade-label', 'data-shade': sid, x: num(X(cx / s.poly.length)), y: num(Y(cy / s.poly.length)),
          'text-anchor': 'middle', 'dominant-baseline': 'central' }, g);
        t.textContent = s.label;
      }
      shades.push(s);
      return api;
    }

    // ---- animation: one at a time, on animation frames, only while the plot shows
    function paused() { return held || !seen || document.hidden; }
    function stopAnim() {
      if (frame) { cancelAnimationFrame(frame); frame = 0; }
      anim = null;
    }
    function land() {                                    // the curves are all there: tips go, labels show
      if (!anim || anim.landed) return;
      anim.landed = true;
      for (var i = 0; i < anim.curves.length; i++) { dropTip(anim.curves[i]); progress(anim.curves[i], 1); }
      settle();
      if (typeof anim.onLand === 'function') anim.onLand();
    }
    function done() {
      var a = anim;
      stopAnim();
      if (a && typeof a.onDone === 'function') a.onDone();
    }
    function tick(ts) {
      frame = 0;
      if (!anim || destroyed) return;
      if (!paused()) {
        anim.t += last ? Math.min(ts - last, 100) : 0;   // a long gap (a tab that was away) counts as one frame
        last = ts;
        if (anim.t < anim.duration) {
          for (var i = 0; i < anim.curves.length; i++) progress(anim.curves[i], anim.t / anim.duration);
        } else {
          land();
          if (anim.t >= anim.duration + anim.hold) { done(); return; }
        }
      } else last = 0;
      frame = requestAnimationFrame(tick);
    }
    function start(list, o, tips) {
      finish();
      o = o || {};
      var still = reducedMotion();
      anim = { curves: list, t: 0, duration: still ? 0 : Math.max(0, o.duration), hold: Math.max(0, o.hold || 0), onLand: o.onLand, onDone: o.onDone, landed: false };
      for (var i = 0; i < list.length; i++) {
        if (tips && !still) {
          list[i].tip = svg('circle', { 'class': 'maffs-plot-tip', r: 5.5, 'data-curve': list[i].id, 'data-tone': list[i].tone }, el._tips);
        }
        progress(list[i], 0);
      }
      if (still) land();
      last = 0;
      if (still && !anim.hold) { done(); return; }
      frame = requestAnimationFrame(tick);
    }
    function finish() {
      if (!anim) return;
      land();
      done();
    }

    function add(cid, fn, o) {
      o = o || {};
      var c = addCurve(cid, fn, o);
      if (o.reveal) start([c], { duration: typeof o.duration === 'number' ? o.duration : REVEAL_MS, onDone: o.onDone }, false);
      else { progress(c, 1); settle(); }
      return api;
    }
    function pens(list, o) {
      o = o || {};
      finish();
      var made = [];
      for (var i = 0; i < list.length; i++) made.push(addCurve(list[i].id, list[i].fn, list[i]));
      start(made, { duration: typeof o.duration === 'number' ? o.duration : 4000, hold: o.hold, onLand: o.onLand, onDone: o.onDone }, true);
      return api;
    }
    function remove(cid) {
      for (var i = curves.length - 1; i >= 0; i--) {
        var c = curves[i];
        if (c.id !== cid) continue;
        if (anim && anim.curves.indexOf(c) !== -1) stopAnim();
        dropTip(c);
        if (c.g.parentNode) c.g.parentNode.removeChild(c.g);
        if (c.clip.parentNode) c.clip.parentNode.removeChild(c.clip);
        if (c.name && c.name.parentNode) c.name.parentNode.removeChild(c.name);
        curves.splice(i, 1);
      }
      for (var q = shades.length - 1; q >= 0; q--) {
        if (shades[q].id !== cid) continue;
        if (shades[q].g.parentNode) shades[q].g.parentNode.removeChild(shades[q].g);
        shades.splice(q, 1);
      }
      var gone = false;
      for (var j = marks.length - 1; j >= 0; j--) {
        var m = marks[j];
        if (m.id !== cid) continue;
        if (m.el && m.el.parentNode) m.el.parentNode.removeChild(m.el);
        if (m.lab && m.lab.parentNode) m.lab.parentNode.removeChild(m.lab);
        marks.splice(j, 1);
        gone = true;
      }
      if (gone && layer) placeMarks(root.getBoundingClientRect());     // a tick label it covered shows again
      return api;
    }
    function clear() {
      stopAnim();
      while (curves.length) remove(curves[0].id);
      while (marks.length) remove(marks[0].id);
      while (shades.length) remove(shades[0].id);
      return api;
    }
    function state() {
      return {
        window: { x: [win.x0, win.x1], y: [win.y0, win.y1], ticks: win.ticks, square: !!win.square },
        box: [BOX.l, BOX.t, BOX.w, BOX.h], viewBox: [VW, VH],
        curves: curves.map(function (c) { return { id: c.id, tone: c.tone, progress: c.p, samples: c.n, points: c.count, tip: !!c.tip }; }),
        marks: marks.map(function (m) {
          var o = { id: m.id, kind: m.kind, tone: m.tone, x: m.x, y: m.y, label: !!m.lab };
          if (m.kind === 'segment') { o.x2 = m.x2; o.y2 = m.y2; }
          if (m.kind === 'point') { o.hollow = m.hollow; o.pulse = m.el.hasAttribute('data-pulse'); }
          return o;
        }),
        shades: shades.map(function (s) { return { id: s.id, tone: s.tone, pattern: s.pattern, points: s.poly, label: s.label }; }),
        animating: !!anim, landed: !!(anim && anim.landed), paused: paused(), still: reducedMotion()
      };
    }
    function toData(sx, sy) {
      var r = el.getBoundingClientRect();
      if (!r.width || !r.height) return null;
      var px = (sx - r.left) / r.width * VW, py = (sy - r.top) / r.height * VH;
      return {
        x: win.x0 + (px - BOX.l) / BOX.w * (win.x1 - win.x0),
        y: win.y1 - (py - BOX.t) / BOX.h * (win.y1 - win.y0),
        inside: px >= BOX.l && px <= BOX.l + BOX.w && py >= BOX.t && py <= BOX.t + BOX.h
      };
    }
    function toClient(x, y) {
      var r = el.getBoundingClientRect();
      return { x: r.left + X(+x) / VW * r.width, y: r.top + Y(+y) / VH * r.height };
    }
    function destroy() {
      destroyed = true;
      stopAnim();
      if (io) io.disconnect();
      if (ro) ro.disconnect();
      document.removeEventListener('visibilitychange', onShow);
      if (root.parentNode) root.parentNode.removeChild(root);
    }
    function onShow() { last = 0; }

    var api = {
      el: root, add: add, pens: pens, toData: toData, toClient: toClient,
      through: function (cid, pts, o) { o = o || {}; return add(cid, through(pts, o), o); }, point: point, segment: segment, shade: shade, remove: remove, clear: clear, finish: finish, state: state, destroy: destroy,
      reset: function (o) { build(o); return api; },
      describe: function (text) { root.setAttribute('aria-label', text); return api; },
      pause: function () { held = true; return api; },
      resume: function () { held = false; last = 0; return api; }
    };

    build(opts);
    document.addEventListener('visibilitychange', onShow);
    // On screen or not: an animation waits while the plot is out of sight (below the fold, or in a closed fold-out).
    if (typeof IntersectionObserver === 'function') {
      seen = false;
      io = new IntersectionObserver(function (es) { seen = es[es.length - 1].isIntersecting; last = 0; });
      io.observe(root);
    }
    // The box changed size (first shown, a resized window): the labels are placed again, and a curve is sampled again
    // if the box is now wide enough to need more points.
    if (typeof ResizeObserver === 'function') {
      ro = new ResizeObserver(function () {
        var n = samples();
        for (var i = 0; i < curves.length; i++) if (curves[i].n < n) trace(curves[i]);
        settle();
      });
      ro.observe(root);
    }
    if (document.fonts && document.fonts.ready && typeof document.fonts.ready.then === 'function') {
      document.fonts.ready.then(function () { settle(); });
    }
    return api;
  }

  window.MaffsPlot = { create: create, through: through, reducedMotion: reducedMotion, VIEW: [VW0, VH0], BOX: [BOX0.l, BOX0.t, BOX0.w, BOX0.h], REVEAL_MS: REVEAL_MS };
})();
