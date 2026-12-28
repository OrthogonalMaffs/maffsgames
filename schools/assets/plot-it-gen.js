/* Maffs It, Then Plot It, Bruv: the question bank (contract MAFFS-IT-PLOT-IT, build lane, 22 Dec 2026; bank-first, canon 8.2.1).
 *
 * One module, no DOM. games/maffs-it-then-plot-it-bruv/ imports it, and the verifier recomputes every number from the
 * item's own formula (fn), never from this file's text. Every y is computed here from fn with whole-number arithmetic
 * (a common denominator where a half is asked), so each answer is right by construction.
 *
 *   MaffsPlotIt.STAGES                    four stages (name, blurb, mode)
 *   MaffsPlotIt.bank(stage)               at least 48 distinct items, fixed seed
 *   MaffsPlotIt.session(stage, seed, n)   n items (6), easiest first, no repeats
 *   MaffsPlotIt.evalFn(fn, x)             the value of the item's formula at x (a number)
 *   MaffsPlotIt.cellSlips(item, i)        [{v, name, line}]: the values a named slip gives in the item's table cell i
 *   MaffsPlotIt.cellWorked(item, i)       the working for cell i, as one line of text with TeX between the § marks
 *   MaffsPlotIt.readOk(item, n)           true when the number n lies in the read-off's accepted interval (lo to hi)
 *   MaffsPlotIt.scale(item)               [gx, gy]: what one square is worth along and up
 *   MaffsPlotIt.tapOk(item, x, y, p)      true when the crossing p = [a, b] is a right place for the table point (x, y)
 *   MaffsPlotIt.tapSlip(item, x, y, p)    'swapped' | 'square' | '' for a crossing that is not right for (x, y)
 *
 * An item: {
 *   key, stage, kind, difficulty,
 *   fn: { t: 'poly', co: [c0, c1, c2, c3], den } | { t: 'rec', k },     y = (c0 + c1 x + c2 x^2 + c3 x^3) / den, or y = k / x
 *   eq,                       the formula in TeX, "y = 2x - 3"
 *   xv, yv, xu, yu,           the variable letters and their units (the units are '' for a pure graph)
 *   ctx?,                     { title, line }: the real-life story, stage 4
 *   xs, ys, given,            the table: the x values, each y, and the indices of the y values the table gives
 *   win: { x: [a, b], y: [c, d] },   the grid's ends, each a whole number of squares
 *   sc?: [gx, gy],             what one square is worth on each axis (1, 2, 5, 10, 20 or 50); absent: 1 and 1. Every
 *                              table x is on a grid line; a y may fall between lines (PLOT-SCALE, Jon, 27 Dec 2026)
 *   ro: { kind, ask, ans, tol, lo, hi, unit }  or  { kind: 'choice', ask, options: [...], right }   the one read-off
 * }
 * Text with a pair of § marks holds TeX between them.
 */
(function (root) {
  'use strict';

  var YMAX = 12;           // the largest |y| a table holds; a taller graph is scrolled, never shrunk (contract)
  var SPAN_Y = 28;         // the window's height in grid units, at most
  var SPAN_X = 18;

  var STAGES = {
    1: { name: 'Straight lines', mode: 'lines', blurb: 'Fill in the table, plot the points, read the line.' },
    2: { name: 'Quadratics', mode: 'quadratics', blurb: 'Squares, and the curve they make: roots and the turning point.' },
    3: { name: 'Cubics and reciprocals', mode: 'higher', blurb: 'Cubes, and y = k over x. Higher.' },
    4: { name: 'Real life', mode: 'real-life', blurb: 'Taxi fares, phone plans and a ball thrown up.' }
  };
  var LAST = 4;

  function makeRng(seed) {
    var s = seed >>> 0;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      var t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function shuffle(a, rng) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rng() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }

  /* ---------- the formula ---------- */
  function evalFn(fn, x) {
    if (fn.t === 'rec') return fn.k / x;
    var co = fn.co, v = 0;
    for (var p = 0; p < co.length; p++) v += co[p] * Math.pow(x, p);
    return v / fn.den;
  }
  function exactAt(fn, x) {            // the value as a number that is whole, or null when it is not
    var v = evalFn(fn, x);
    return Math.abs(v - Math.round(v)) < 1e-9 ? Math.round(v) : null;
  }
  function minus(n) { return n < 0 ? '\u2212' + Math.abs(n) : String(n); }
  function texNum(n) { return n < 0 ? '-' + Math.abs(n) : String(n); }

  /* y = ... in TeX from the coefficients */
  function polyTex(co, den, v) {
    var parts = [], pw = [function () { return ''; }, function () { return v; }, function () { return v + '^2'; }, function () { return v + '^3'; }];
    for (var p = co.length - 1; p >= 0; p--) {
      var c = co[p];
      if (!c) continue;
      var a = Math.abs(c), term;
      if (den === 2 && p === 1 && a === 1) term = '\\frac{1}{2}' + v;
      else if (p === 0) term = String(den === 2 ? a / 2 : a);   // a half-gradient line's co[0] is twice its c
      else term = (a === 1 ? '' : String(a)) + pw[p]();
      parts.push({ neg: c < 0, term: term });
    }
    if (!parts.length) return '0';
    var out = (parts[0].neg ? '-' : '') + parts[0].term;
    for (var i = 1; i < parts.length; i++) out += (parts[i].neg ? ' - ' : ' + ') + parts[i].term;
    return out;
  }

  /* ---------- the table's cells: named slips and the working ---------- */
  function powers(fn, x) {              // each term's value at x: [{p, c, v}]
    var out = [];
    for (var p = fn.co.length - 1; p >= 0; p--) if (fn.co[p]) out.push({ p: p, c: fn.co[p], v: fn.co[p] * Math.pow(x, p) });
    return out;
  }
  function cellSlips(item, i) {
    var fn = item.fn, x = item.xs[i], right = item.ys[i], out = [];
    function add(v, name, line) {
      if (v === right || !isFinite(v)) return;
      for (var k = 0; k < out.length; k++) if (out[k].v === v) return;
      out.push({ v: v, name: name, line: line });
    }
    if (fn.t === 'rec') {
      add(Math.abs(right) * (right < 0 ? 1 : -1), 'rec-sign', 'Look at the signs: a positive over a negative is negative, and a negative over a negative is positive.');
      return out;
    }
    var co = fn.co, den = fn.den;
    if (x < 0 && co[2] > 0) {
      // (-2)^2 taken as -4: the square of a negative lost its sign (for -x^2 the same value is the minus slip below)
      var v1 = (co[0] + co[1] * x - co[2] * x * x + (co[3] || 0) * x * x * x) / den;
      add(v1, 'neg-square', 'A negative number squared is positive: (' + minus(x) + ')\u00b2 = ' + (x * x) + ', not \u2212' + (x * x) + '.');
    }
    if (co[2] && co[2] < 0) {
      // -x^2 taken as (-x)^2: the minus lost
      var v2 = (co[0] + co[1] * x + Math.abs(co[2]) * x * x + (co[3] || 0) * x * x * x) / den;
      add(v2, 'minus-square', 'In \u2212x\u00b2 only x is squared, then the sign goes on: \u2212(' + minus(x) + ')\u00b2 = \u2212' + (x * x) + '.');
    }
    if (x < 0 && co[1] && !co[2] && !co[3]) {
      var v3 = (co[0] + co[1] * Math.abs(x)) / den;
      add(v3, 'lost-sign', 'Multiplying by a negative x: ' + minus(co[1]) + ' \u00d7 (' + minus(x) + ') = ' + minus(co[1] * x) + ', the sign comes with it.');
    }
    if (x < 0 && co[3]) {
      var v4 = (co[0] + co[1] * x + co[2] * x * x - co[3] * x * x * x) / den;
      add(v4, 'neg-cube', 'A negative number cubed stays negative: (' + minus(x) + ')\u00b3 = ' + minus(x * x * x) + '.');
    }
    return out;
  }
  function cellWorked(item, i) {
    var fn = item.fn, x = item.xs[i], v = item.xv, w = item.yv, y = item.ys[i];
    var xs = x < 0 ? '(' + texNum(x) + ')' : String(x);
    if (fn.t === 'rec') return '§' + w + ' = \\frac{' + texNum(fn.k) + '}{' + xs + '} = ' + texNum(y) + '§';
    var ts = powers(fn, x), sub = '', vals = '';
    ts.forEach(function (t, n) {
      var a = Math.abs(t.c) / (fn.den > 2 ? fn.den : 1), neg = t.c < 0;
      var base = t.p === 0 ? '' : (t.p === 1 ? xs : xs + '^' + t.p);
      var term = t.p === 0 ? String(a) : (a === 1 ? '' : String(a)) + (a === 1 || fn.den === 2 ? '' : '') + base;
      if (t.p > 0 && a !== 1) term = a + '\\times ' + base;
      if (t.p > 0 && a === 1) term = base;
      if (fn.den === 2 && t.p === 1 && a === 1) term = '\\frac{1}{2}\\times ' + base;
      sub += (n === 0 ? (neg ? '-' : '') : (neg ? ' - ' : ' + ')) + term;
      var tv = t.v / fn.den;
      vals += (n === 0 ? (tv < 0 ? '-' : '') : (tv < 0 ? ' - ' : ' + ')) + Math.abs(tv);
    });
    if (ts.length === 1) return '§' + w + ' = ' + sub + ' = ' + texNum(y) + '§';
    return '§' + w + ' = ' + sub + ' = ' + vals + ' = ' + texNum(y) + '§';
  }

  /* ---------- the reading: one question from the drawn graph ---------- */
  // geo: where the answer sits on the graph, for the guides drawn after marking: a point and the dashed legs to it.
  function ro(kind, ask, ans, tol, unit, geo) {
    ans = ans + 0;   // never -0
    return { kind: kind, ask: ask, ans: ans, tol: tol, lo: ans - tol, hi: ans + tol, unit: unit || '', geo: geo || null };
  }
  function legs(x, y) { return { pt: [x + 0, y + 0], legs: [[[x + 0, 0], [x + 0, y + 0]], [[0, y + 0], [x + 0, y + 0]]] }; }
  function at(x, y) { return { pt: [x + 0, y + 0], legs: [] }; }

  /* ---------- an item from its formula ---------- */
  function build(spec) {
    var fn = spec.fn, xs = spec.xs, ys = xs.map(function (x) { return exactAt(fn, x); });
    if (ys.some(function (y) { return y === null; })) return null;
    var big = 0;
    ys.forEach(function (y) { big = Math.max(big, Math.abs(y)); });
    var sc = spec.sc || [1, 1];
    if (big / sc[1] > (spec.ymax || YMAX)) return null;
    if (xs.some(function (x) { return x % sc[0] !== 0; })) return null;
    // two neighbouring points with different y must not go on the same grid line: the shape could not be shown
    if (xs.some(function (x, i) { return i > 0 && ys[i] !== ys[i - 1] && Math.round(ys[i] / sc[1]) === Math.round(ys[i - 1] / sc[1]); })) return null;
    var rd = spec.ro({ x: [0, 0], y: [0, 0] }, ys);            // the read-off does not use the window; the window is built round it
    if (!rd) return null;
    // a read-off is accepted within half a square of the axis it is read from (the turning point's 0.25 stays)
    if (spec.sc && rd.tol === 0.5) {
      var half = sc[rd.kind === 'xat' || rd.kind === 'roots' || rd.kind === 'tmax' ? 0 : 1] / 2;
      rd.tol = half; rd.lo = rd.ans - half; rd.hi = rd.ans + half;
    }
    var win = windowFor(spec, ys, rd);
    if (!win) return null;
    var it = {
      key: spec.key, fkey: spec.stage + ':' + spec.eq, stage: spec.stage, kind: spec.kind, difficulty: spec.difficulty, fn: fn, eq: spec.eq,
      xv: spec.xv || 'x', yv: spec.yv || 'y', xu: spec.xu || '', yu: spec.yu || '',
      ctx: spec.ctx || null, xs: xs, ys: ys, given: spec.given, win: win, ro: rd
    };
    if (spec.sc) it.sc = spec.sc.slice();
    return it;
  }
  // The window holds the table's points and the read-off's answer point and its dashed legs (a point is 1 grid unit
  // or more inside the edge), and no more than one grid unit beyond them: PLOT-SHAPE, Jon, 22 Dec 2026. The graph is
  // drawn with square squares, so a window wider than it needs makes every square smaller.
  function windowFor(spec, ys, rd) {
    var x0 = Math.min.apply(null, spec.xs), x1 = Math.max.apply(null, spec.xs);
    var y0 = Math.min.apply(null, ys.concat([0])), y1 = Math.max.apply(null, ys.concat([0]));
    var pts = [];
    if (rd.geo) {
      pts.push(rd.geo.pt);
      rd.geo.legs.forEach(function (l) { pts.push(l[0]); pts.push(l[1]); });
    }
    pts.forEach(function (p) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); });
    var gx = spec.sc ? spec.sc[0] : 1, gy = spec.sc ? spec.sc[1] : 1;   // the window is a whole number of squares
    x0 = (Math.floor(x0 / gx) - 1) * gx; x1 = (Math.ceil(x1 / gx) + 1) * gx; y0 = (Math.floor(y0 / gy) - 1) * gy; y1 = (Math.ceil(y1 / gy) + 1) * gy;
    if (spec.nonneg) { x0 = Math.max(x0, -gx); y0 = Math.max(y0, -gy); }
    if ((x1 - x0) / gx > SPAN_X || (y1 - y0) / gy > SPAN_Y) return null;
    return { x: [x0, x1], y: [y0, y1] };
  }
  function pickGiven(n, rng, always) {
    // 2 or 3 given values, never the first and last only (the line would be read off two ends)
    var idx = [], want = rng() < 0.5 ? 2 : 3, pool = [];
    for (var i = 0; i < n; i++) pool.push(i);
    pool = shuffle(pool, rng);
    (always || []).forEach(function (a) { if (idx.indexOf(a) < 0) idx.push(a); });
    for (var k = 0; k < pool.length && idx.length < want; k++) if (idx.indexOf(pool[k]) < 0) idx.push(pool[k]);
    return idx.sort(function (a, b) { return a - b; });
  }
  function range(a, b) { var o = []; for (var i = a; i <= b; i++) o.push(i); return o; }

  /* ---------- stage 1: straight lines ---------- */
  function stage1(rng) {
    var out = [], n = 0;
    [1, 2, 3, -1, -2, -3, 0.5, -0.5].forEach(function (m) {
      for (var c = -5; c <= 5; c++) {
        [3].forEach(function (L) {
          if (out.some(function (o) { return o.m === m && o.c === c; })) return;
          var half = Math.abs(m) === 0.5;
          var xs = half ? range(-L, L).map(function (x) { return 2 * x; }) : range(-L, L);
          var fn = half ? { t: 'poly', co: [2 * c, m > 0 ? 1 : -1], den: 2 } : { t: 'poly', co: [c, m], den: 1 };
          var extra = L + 1;
          ['yat', 'xat', 'yint'].forEach(function (kind) {
          var item = build({
            key: 's1-' + pad(n + 1), stage: 1, kind: 'lin', difficulty: Math.abs(m) * 2 + Math.abs(c) * 0.3 + (half ? 6 : 0) + (m < 0 ? 1 : 0),
            fn: fn, eq: 'y = ' + polyTex(fn.co, fn.den, 'x'), xs: xs, given: pickGiven(xs.length, rng),
            extra: [[half ? 2 * extra : extra, 0], [half ? -2 * extra : -extra, 0]].concat([[half ? 2 * extra : extra, evalFn(fn, half ? 2 * extra : extra)], [half ? -2 * extra : -extra, evalFn(fn, half ? -2 * extra : -extra)]]),
            ro: function (w, ys) {
              var xx = half ? 2 * extra : extra;
              if (kind === 'yat') {
                var s = rng() < 0.5 ? 1 : -1, x = s * xx, y = evalFn(fn, x);
                return ro('yat', 'Read the graph: what is §y§ when §x = ' + texNum(x) + '§?', y, 0.5, '', legs(x, y));
              }
              if (kind === 'xat') {
                var xr = (rng() < 0.5 ? 1 : -1) * (half ? 2 * L : L), yr = evalFn(fn, xr);
                return ro('xat', 'Read the graph: what is §x§ when §y = ' + texNum(yr) + '§?', xr, 0.5, '', legs(xr, yr));
              }
              return ro('yint', 'Where does the line cross the §y§-axis? Give the value of §y§.', c, 0.5, '', at(0, c));
            }
          });
          if (item) { out.push({ m: m, c: c, item: item }); n++; }
          });
        });
      }
    });
    return out.map(function (o) { return o.item; });
  }
  function pad(n) { return (n < 10 ? '00' : n < 100 ? '0' : '') + n; }

  /* ---------- stage 2: quadratics ---------- */
  function stage2(rng) {
    var out = [], n = 0, seen = {};
    function add(co, label, kinds) {
      var key = co.join(',');
      if (seen[key]) return;
      var fn = { t: 'poly', co: co, den: 1 }, xs = range(-3, 3), made = 0;
      kinds.forEach(function (kind) {
      var item = build({
        key: 's2-' + pad(n + 1), stage: 2, kind: 'quad', difficulty: Math.abs(co[0]) * 0.4 + (co[1] ? 3 : 0) + (co[2] < 0 ? 2 : 0) + (label === 'sq' ? 0 : 1),
        fn: fn, eq: 'y = ' + polyTex(co, 1, 'x'), xs: xs, given: pickGiven(xs.length, rng),
        extra: [[-4, 0], [4, 0]],
        ro: function (w, ys) { return quadRead(co, kind, rng); }
      });
      if (item && !out.some(function (o) { return o.fkey === item.fkey && o.ro.kind === item.ro.kind; })) { out.push(item); n++; made++; }
      });
      if (made) seen[key] = 1;
    }
    // x^2, x^2 + c
    for (var c = -4; c <= 3; c++) add([c, 0, 1], 'sq', ['roots', 'tp', 'half']);
    // x^2 + bx + c with whole roots
    for (var r1 = -4; r1 <= 2; r1++) for (var r2 = r1; r2 <= 3; r2++) add([r1 * r2, -(r1 + r2), 1], 'fac', ['roots', 'tp', 'half', 'tpy']);
    // -x^2 + c
    for (c = -2; c <= 5; c++) add([c, 0, -1], 'neg', ['tp', 'tpy', 'half']);
    // -x^2 + bx + c
    for (r1 = -3; r1 <= 1; r1++) for (r2 = r1 + 1; r2 <= 3; r2++) add([-r1 * r2, r1 + r2, -1], 'negfac', ['tp', 'half', 'roots']);
    return out;
  }
  function quadRead(co, kind, rng) {
    var a = co[2], b = co[1], c = co[0], disc = b * b - 4 * a * c, f = function (x) { return a * x * x + b * x + c; };
    var tpx = -b / (2 * a);
    var sq = Math.sqrt(disc);
    var whole = disc >= 0 && Math.abs(sq - Math.round(sq)) < 1e-9;
    if (kind === 'roots' && whole && disc > 0) {
      var r = [(-b - sq) / (2 * a), (-b + sq) / (2 * a)].sort(function (p, q) { return p - q; });
      if (Math.abs(r[0] - Math.round(r[0])) < 1e-9) return ro('roots', 'Where does the curve cross the §x§-axis? Give the smaller value of §x§.', Math.round(r[0]), 0.5, '', at(Math.round(r[0]), 0));
    }
    if (kind === 'tpy') return Math.abs(f(tpx) - Math.round(f(tpx))) < 1e-9 ? ro('tpy', 'What is the ' + (a > 0 ? 'lowest' : 'highest') + ' value of §y§ on the curve?', Math.round(f(tpx)), 0.5, '', at(tpx, f(tpx))) : ro('tp', 'What is the §x§ value of the turning point?', tpx, 0.25, '', at(tpx, f(tpx)));
    if (kind === 'half') {
      var hx = (rng() < 0.5 ? 1 : -1) * (1 + 2 * Math.floor(rng() * 3) + 0.5) / 1; // 1.5, 3.5 -> keep within the table 
      hx = [-2.5, -1.5, -0.5, 0.5, 1.5, 2.5][Math.floor(rng() * 6)];
      return ro('half', 'Read the graph: what is §y§ when §x = ' + hx + '§?', f(hx), 0.5, '', legs(hx, f(hx)));
    }
    return ro('tp', 'What is the §x§ value of the turning point?', tpx, 0.25, '', at(tpx, f(tpx)));
  }

  /* ---------- stage 3: cubics and reciprocals ---------- */
  function stage3(rng) {
    var out = [], n = 0, seen = {};
    function addCubic(co) {
      var key = co.join(','); if (seen[key]) return;
      var fn = { t: 'poly', co: co, den: 1 }, xs = range(-2, 2), made = 0;
      // "what is x when y = N" has one answer only where the curve is monotone: not x^3 - kx, which turns
      (co[1] ? ['yat', 'yint'] : ['yat', 'xat', 'yint']).forEach(function (kind) {
      var item = build({
        key: 's3-' + pad(n + 1), stage: 3, kind: 'cub', difficulty: (co[3] < 0 ? 2 : 0) + (co[1] ? 3 : 0) + Math.abs(co[0]) * 0.4,
        fn: fn, eq: 'y = ' + polyTex(co, 1, 'x'), xs: xs, given: pickGiven(xs.length, rng), extra: [[-3, 0], [3, 0]],
        ro: function (w, ys) {
          if (kind === 'yat') { var x = rng() < 0.5 ? 1 : -1; var y = evalFn(fn, x); return ro('yat', 'Read the graph: what is §y§ when §x = ' + x + '§?', y, 0.5, '', legs(x, y)); }
          if (kind === 'xat') { var xr = [-2, -1, 1, 2][Math.floor(rng() * 4)], yr = evalFn(fn, xr); return ro('xat', 'Read the graph: what is §x§ when §y = ' + texNum(yr) + '§?', xr, 0.5, '', legs(xr, yr)); }
          return ro('yint', 'Where does the curve cross the §y§-axis? Give the value of §y§.', co[0], 0.5, '', at(0, co[0]));
        }
      });
      if (item) { out.push(item); n++; made++; }
      });
      if (made) seen[key] = 1;
    }
    for (var c = -3; c <= 3; c++) { addCubic([c, 0, 0, 1]); addCubic([c, 0, 0, -1]); }
    for (var k = 1; k <= 4; k++) { addCubic([0, -k, 0, 1]); addCubic([0, k, 0, -1]); for (c = -2; c <= 2; c++) addCubic([c, -k, 0, 1]); }
    // reciprocals
    [[6, [-6, -3, -2, -1, 1, 2, 3, 6]], [-6, [-6, -3, -2, -1, 1, 2, 3, 6]], [12, [-6, -4, -3, -2, 2, 3, 4, 6]], [-12, [-6, -4, -3, -2, 2, 3, 4, 6]],
     [4, [-4, -2, -1, 1, 2, 4]], [-4, [-4, -2, -1, 1, 2, 4]], [8, [-8, -4, -2, -1, 1, 2, 4, 8].filter(function (x) { return Math.abs(8 / x) <= 8; })], [-8, [-8, -4, -2, -1, 1, 2, 4, 8].filter(function (x) { return Math.abs(8 / x) <= 8; })],
     [2, [-4, -2, -1, 1, 2, 4]], [-2, [-4, -2, -1, 1, 2, 4]],
     [10, [-5, -2, -1, 1, 2, 5]], [-10, [-5, -2, -1, 1, 2, 5]], [9, [-9, -3, -1, 1, 3, 9].filter(function (x) { return Math.abs(9 / x) <= 8; })], [-9, [-9, -3, -1, 1, 3, 9].filter(function (x) { return Math.abs(9 / x) <= 8; })]]
      .forEach(function (kx) {
        var fn = { t: 'rec', k: kx[0] }, xs = kx[1], made = 0;
        var key = 'rec' + kx[0]; if (seen[key]) return;
        ['yat', 'xat', 'near'].forEach(function (kind) {
        var item = build({
          key: 's3-' + pad(n + 1), stage: 3, kind: 'rec', difficulty: 8 + Math.abs(kx[0]) * 0.2 + (kx[0] < 0 ? 1 : 0),
          fn: fn, eq: 'y = \\frac{' + texNum(kx[0]) + '}{x}', xs: xs, given: pickGiven(xs.length, rng), extra: [],
          ro: function (w, ys) {
            var xv = xs.filter(function (x) { return x !== 0; });
            if (kind === 'yat') { var x = xv[Math.floor(rng() * xv.length)], y = kx[0] / x; return ro('yat', 'Read the graph: what is §y§ when §x = ' + texNum(x) + '§?', y, 0.5, '', legs(x, y)); }
            if (kind === 'xat') { var xr = xv[Math.floor(rng() * xv.length)], yr = kx[0] / xr; return ro('xat', 'Read the graph: what is §x§ when §y = ' + texNum(yr) + '§?', xr, 0.5, '', legs(xr, yr)); }
            return { kind: 'choice', ask: 'What happens to the curve near §x = 0§?', options: [
              'It gets closer and closer to the §y§-axis but never touches it.',
              'It crosses the §y§-axis at §(0, ' + texNum(kx[0]) + ')§.',
              'It stops at §x = 1§.'], right: 0 };
          }
        });
        if (item) { out.push(item); n++; made++; }
        });
        if (made) seen[key] = 1;
      });
    // cubics from x = -3 to 3 (PLOT-SCALE): 5 a square where the values pass 12, else 1. After everything above, so
    // no earlier item moves.
    [1, 4, 5, 7].forEach(function (k) {
      [[0, -k, 0, 1], [0, k, 0, -1]].forEach(function (co) {
        var fn = { t: 'poly', co: co, den: 1 }, xs = range(-3, 3), big = 0;
        xs.forEach(function (x) { big = Math.max(big, Math.abs(evalFn(fn, x))); });
        [2, 3].forEach(function (at_) {
          var item = build({
            key: 's3-' + pad(n + 1), stage: 3, kind: 'cub', difficulty: 7 + (co[3] < 0 ? 1 : 0) + at_ * 0.3 + big * 0.02,
            fn: fn, eq: 'y = ' + polyTex(co, 1, 'x'), xs: xs, given: pickGiven(xs.length, rng), extra: [], sc: big > 12 ? [1, 5] : [1, 1],
            ro: function () { var x = rng() < 0.5 ? at_ : -at_, y = evalFn(fn, x); return ro('yat', 'Read the graph: what is §y§ when §x = ' + texNum(x) + '§?', y, 0.5, '', legs(x, y)); }
          });
          if (item) { out.push(item); n++; }
        });
      });
    });
    return out;
  }

  /* ---------- stage 4: real life ---------- */
  function stage4(rng) {
    var out = [], n = 0, seen = {};
    function add(spec) {
      var key = spec.cid + spec.co.join(','); if (seen[key]) return;
      var fn = { t: 'poly', co: spec.co, den: spec.den || 1 }, made = 0;
      [0, 1, 2].forEach(function (kk) {
      var item = build({
        key: 's4-' + pad(n + 1), stage: 4, kind: 'real', difficulty: spec.diff, fn: fn, eq: spec.eq, xv: spec.xv, yv: spec.yv, xu: spec.xu, yu: spec.yu,
        ymax: spec.ymax, sc: spec.sc, ctx: { title: spec.title, line: spec.line }, xs: spec.xs, given: pickGiven(spec.xs.length, rng, spec.always), extra: spec.extra || [], nonneg: true,
        ro: function (w, ys) { return spec.ro(fn, rng, kk); }
      });
      if (item && !out.some(function (o) { return o.fkey === item.fkey && o.ro.kind === item.ro.kind && o.ro.ask === item.ro.ask; })) { out.push(item); n++; made++; }
      });
      if (made) seen[key] = 1;
    }
    function lin(cid, title, line, a, b, xv, yv, xu, yu, xs, asks, sc, diff) {
      add({
        sc: sc,
        cid: cid, co: [a, b], eq: yv + ' = ' + (a ? a + ' + ' : '') + (b === 1 ? '' : b) + xv, title: title, line: line, xv: xv, yv: yv, xu: xu, yu: yu, xs: xs, diff: diff || 1 + b * 0.5 + a * 0.2,
        extra: [[Math.max.apply(null, xs) + 1, a + b * (Math.max.apply(null, xs) + 1)]],
        ro: function (fn, rng, k) {
          var kind = asks[k % asks.length], xmax = Math.max.apply(null, xs) + 1;
          if (kind === 'cost') return ro('yat', 'Read the graph: what is the ' + title.toLowerCase() + ' for ' + xmax + ' ' + xu + '?', a + b * xmax, 0.5, yu, legs(xmax, a + b * xmax));
          if (kind === 'fixed') return ro('yint', 'What is the fixed charge (the cost when there are 0 ' + xu + ')?', a, 0.5, yu, at(0, a));
          var q = xs[Math.min(xs.length - 1, 3)], v = a + b * q;
          return ro('xat', 'Read the graph: how many ' + xu + ' for ' + v + ' ' + yu.replace('£', 'pounds') + '?', q, 0.5, xu, legs(q, v));
        }
      });
    }
    var taxi = [[2, 1], [3, 1], [1, 2], [2, 2], [3, 2], [4, 1], [1, 3], [2, 3]];
    taxi.forEach(function (p) { lin('taxi', 'taxi fare', 'A taxi charges a fixed fee and then a price for each mile.', p[0], p[1], 'd', 'C', 'miles', '\u00a3', range(0, 6), ['cost', 'fixed', 'back']); });
    var plan = [[3, 1], [4, 1], [5, 1], [2, 2], [3, 2], [5, 2], [1, 3], [4, 2]];
    plan.forEach(function (p) { lin('plan', 'phone bill', 'A phone plan costs a fixed amount a month plus a price for each GB of data used.', p[0], p[1], 'g', 'C', 'GB', '\u00a3', range(0, 6), ['cost', 'fixed', 'back']); });
    var hire = [[2, 1], [4, 1], [1, 2], [3, 2], [2, 3], [5, 1], [1, 1], [6, 1]];
    hire.forEach(function (p) { lin('hire', 'hire cost', 'A shop hires out a tool for a fixed fee and then a price for each hour.', p[0], p[1], 't', 'C', 'hours', '\u00a3', range(0, 6), ['fixed', 'cost', 'back']); });
    var deliv = [[1, 1], [2, 1], [3, 1], [4, 2], [1, 2], [5, 2], [2, 4], [1, 3]];
    deliv.forEach(function (p) { lin('deliv', 'delivery cost', 'A shop charges a fixed delivery fee and then a price for each item.', p[0], p[1], 'n', 'C', 'items', '\u00a3', range(0, 6), ['back', 'cost', 'fixed']); });
    // a ball thrown up: h = a t - b t^2 (whole numbers)
    [[20, 5, 4], [6, 1, 6], [4, 1, 4], [8, 2, 4], [8, 1, 8], [12, 3, 4], [5, 1, 5], [7, 1, 7]].forEach(function (p) {
      var a = p[0], b = p[1], T = p[2];
      add({
        cid: 'ball', co: [0, a, -b], eq: 'h = ' + a + 't - ' + (b === 1 ? '' : b) + 't^2', title: 'ball', line: 'A ball is thrown up. Its height, h metres, after t seconds is given by the formula.',
        xv: 't', yv: 'h', xu: 'seconds', yu: 'metres', xs: range(0, T), diff: 6 + a * 0.1, always: [], extra: [], ymax: 25,
        ro: function (fn, rng, k) {
          var kinds = ['top', 'up', 'tmax'], kind = kinds[k % 3], tp = a / (2 * b), hmax = a * tp - b * tp * tp;
          if (kind === 'top' && Math.abs(hmax - Math.round(hmax)) < 1e-9) return ro('top', 'What is the greatest height the ball reaches?', Math.round(hmax), 0.5, 'metres', at(tp, hmax));
          if (kind === 'up' && Math.abs(tp - Math.round(tp)) < 1e-9) return ro('tmax', 'After how many seconds is the ball highest?', Math.round(tp), 0.5, 'seconds', at(tp, hmax));
          var t2 = Math.max(1, Math.min(T - 1, 1 + (k % (T - 1)))), h2 = a * t2 - b * t2 * t2;
          return ro('hat', 'Read the graph: how high is the ball after ' + t2 + (t2 === 1 ? ' second' : ' seconds') + '?', h2, 0.5, 'metres', legs(t2, h2));
        }
      });
    });
    // Graphs with a real scale (PLOT-SCALE, Jon, 27 Dec 2026): after everything above, so no earlier item moves.
    // conversions: k = m x + c with m = num/10, asked forwards, backwards and (where it means something) at 0
    function conv(cid, title, line, c10, m10, eq, xv, yv, xu, yu, xs, sc, fwd, back, zero) {
      var fn = { t: 'poly', co: [c10, m10], den: 10 }, asks = [];
      fwd.forEach(function (x) { asks.push(['yat', x]); }); back.forEach(function (x) { asks.push(['xat', x]); });
      if (zero) asks.push(['yint', 0]);
      asks.forEach(function (q, i) {
        var x = q[1], y = evalFn(fn, x);
        var item = build({
          key: 's4-' + pad(n + 1), stage: 4, kind: 'real', difficulty: 8 + i * 0.1 + (c10 ? 1 : 0), fn: fn, eq: eq, xv: xv, yv: yv, xu: xu, yu: yu,
          sc: sc, ctx: { title: title, line: line }, xs: xs, given: pickGiven(xs.length, rng), extra: [], nonneg: true,
          ro: function () {
            if (q[0] === 'yat') return ro('yat', 'Read the graph: what is ' + amount(x, xu) + ' in ' + unitName(yu) + '?', y, 0.5, yu, legs(x, y));
            if (q[0] === 'xat') return ro('xat', 'Read the graph: what is ' + amount(y, yu) + ' in ' + unitName(xu) + '?', x, 0.5, xu, legs(x, y));
            return ro('yint', 'What is ' + amount(0, xu) + ' in ' + unitName(yu) + '?', y, 0.5, yu, at(0, y));
          }
        });
        if (item) { out.push(item); n++; }
      });
    }
    conv('km', 'miles and kilometres', '5 miles is about 8 kilometres.', 0, 16, 'k = 1.6m', 'm', 'k', 'miles', 'km', [0, 10, 20, 30, 40, 50], [5, 10], [25, 35, 45], [15, 25, 45], false);
    conv('eur', 'pounds and euros', 'The exchange rate is £1 = €1.20.', 0, 12, 'e = 1.2p', 'p', 'e', '£', '€', [0, 10, 20, 30, 40, 50], [5, 10], [25, 35, 45], [15, 25, 45], false);
    conv('temp', 'temperature', 'This formula changes a temperature from Celsius to Fahrenheit.', 320, 18, 'F = 1.8C + 32', 'C', 'F', '°C', '°F', [0, 10, 20, 30, 40], [5, 10], [5, 15, 25, 35], [15, 25, 35], true);
    var money = ['cost', 'fixed', 'back'];
    lin('taxi', 'taxi fare', 'A taxi charges a fixed fee and then a price for each mile.', 4, 2, 'd', 'C', 'miles', '£', range(0, 6), money, [1, 2], 9);
    lin('taxi', 'taxi fare', 'A taxi charges a fixed fee and then a price for each mile.', 4, 3, 'd', 'C', 'miles', '£', range(0, 6), money, [1, 2], 9.2);
    lin('hire', 'hire cost', 'A shop hires out a carpet cleaner for a fixed fee and then a price for each day.', 20, 10, 't', 'C', 'days', '£', range(0, 6), money, [1, 10], 9.4);
    lin('hire', 'hire cost', 'A shop hires out a floor sander for a fixed fee and then a price for each day.', 30, 15, 't', 'C', 'days', '£', range(0, 6), money, [1, 10], 9.6);
    lin('hire', 'hire cost', 'A firm hires out a van for a fixed fee and then a price for each day.', 40, 20, 't', 'C', 'days', '£', range(0, 6), money, [1, 20], 9.7);   // the last number is only the difficulty order
    return out;
  }

  // an amount with its unit, as a sentence says it: £5, 25 miles, 40 °C
  function amount(v, u) { return u === '£' || u === '€' ? u + v : v + ' ' + u; }
  function unitName(u) { return u === '£' ? 'pounds' : u === '€' ? 'euros' : u === 'km' ? 'kilometres' : u; }

  /* ---------- the plot step: scale, accepted crossings and named slips ---------- */
  function scale(item) { return item.sc || [1, 1]; }
  // right when the true value is within half a square of the crossing, on both axes (half way accepts either line)
  function tapOk(item, x, y, p) {
    var g = scale(item);
    return Math.abs(p[0] - x) <= g[0] / 2 + 1e-9 && Math.abs(p[1] - y) <= g[1] / 2 + 1e-9;
  }
  // judged in squares, each on its own axis; never fires on a right crossing
  function tapSlip(item, x, y, p) {
    var g = scale(item);
    if (tapOk(item, x, y, p)) return '';
    if (x !== y && tapOk(item, y, x, p)) return 'swapped';
    for (var a = Math.floor(x / g[0]) - 1; a <= Math.ceil(x / g[0]) + 1; a++) {
      for (var b = Math.floor(y / g[1]) - 1; b <= Math.ceil(y / g[1]) + 1; b++) {
        if (tapOk(item, x, y, [a * g[0], b * g[1]]) && Math.abs(p[0] / g[0] - a) + Math.abs(p[1] / g[1] - b) === 1) return 'square';
      }
    }
    return '';
  }

  var CACHE = {};
  function bank(stage) {
    if (CACHE[stage]) return CACHE[stage];
    var rng = makeRng(2026 * 100 + stage), list = [stage1, stage2, stage3, stage4][stage - 1](rng);
    CACHE[stage] = list;
    return list;
  }
  function session(stage, seed, n) {
    var all = bank(stage), rng = makeRng(seed >>> 0), pickList = [], seenF = {};
    shuffle(all, rng).forEach(function (it) {
      if (pickList.length >= (n || 6) || seenF[it.fkey]) return;
      seenF[it.fkey] = 1; pickList.push(it);
    });
    pickList.sort(function (a, b) { return a.difficulty - b.difficulty; });
    return pickList;
  }
  function readOk(item, n) {
    if (!isFinite(n)) return false;
    return n >= item.ro.lo - 1e-9 && n <= item.ro.hi + 1e-9;
  }

  root.MaffsPlotIt = { STAGES: STAGES, LAST: LAST, bank: bank, session: session, evalFn: evalFn, cellSlips: cellSlips,
    cellWorked: cellWorked, readOk: readOk, scale: scale, tapOk: tapOk, tapSlip: tapSlip, makeRng: makeRng, polyTex: polyTex, YMAX: YMAX };
  if (typeof module !== 'undefined' && module.exports) module.exports = root.MaffsPlotIt;
}(typeof window !== 'undefined' ? window : globalThis));
