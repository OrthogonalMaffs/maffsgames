/* "But They've Got a Bigger Bit!": the question banks (spec docs/queue/bigger-bit-spec.md, Project Claude, 28 Dec 2026).
 *
 * One module, no DOM. games/bigger-bit/ imports it; scripts/verify-bigger-bit.py recomputes every item with separate
 * code (exact fractions), from the item's own numbers, never from this file's answers.
 *
 *   MaffsInequality.STAGES                 six stages: name, mode (stage-1 to stage-6), Higher flag
 *   MaffsInequality.bank(stage)            the whole bank of a stage (1 to 6): 48 items, a fixed seed, no repeats
 *   MaffsInequality.session(stage, seed, count)   8 items of the bank by default, easiest first, no repeats
 *   MaffsInequality.tex(ineq)              an inequality in one variable, as TeX
 *
 * Numbers are [n, d] pairs (lowest terms, d > 0). An inequality in one variable is
 *   { lo: {v, strict} | null, hi: {v, strict} | null }       "lo < x <= hi"; one end null for "x > 3"
 * Every item holds its own numbers (the coefficients, the ends, the lines), its answer computed from them by exact
 * arithmetic, and its named slips: wrong answers that each name the mistake behind them (SR-36).
 * Item fields shared by every stage: key (a string, unique in the stage), stage, kind, bucket (the kind, in teaching
 * order), d (difficulty inside the bucket, for ordering a session).
 *
 * No marking lives here: the page marks an answer by comparing it with item.answer and item.slips by value.
 */
(function (root) {
  'use strict';

  /* ---------- exact numbers ---------- */
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a || 1; }
  function F(n, d) { d = d === undefined ? 1 : d; if (d < 0) { n = -n; d = -d; } var g = gcd(n, d); return [n / g, d / g]; }
  function add(a, b) { return F(a[0] * b[1] + b[0] * a[1], a[1] * b[1]); }
  function mul(a, b) { return F(a[0] * b[0], a[1] * b[1]); }
  function fstr(f) { return f[1] === 1 ? String(f[0]) : f[0] + '/' + f[1]; }
  function ftex(f) { return f[1] === 1 ? String(f[0]) : (f[0] < 0 ? '-' : '') + '\\frac{' + Math.abs(f[0]) + '}{' + f[1] + '}'; }
  function fnum(f) { return f[0] / f[1]; }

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
  function ri(rng, lo, hi) { return lo + Math.floor(rng() * (hi - lo + 1)); }
  function pick(rng, arr) { return arr[Math.floor(rng() * arr.length)]; }
  function shuffle(rng, arr) {
    var a = arr.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rng() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }

  /* ---------- symbols and inequalities in one variable ---------- */
  var SYM = { lt: '<', gt: '>', le: '\u2264', ge: '\u2265' };
  var SYMTEX = { lt: '<', gt: '>', le: '\\le', ge: '\\ge' };
  var FLIP = { lt: 'gt', gt: 'lt', le: 'ge', ge: 'le' };
  function isStrict(s) { return s === 'lt' || s === 'gt'; }

  function ineq(lo, loStrict, hi, hiStrict) {
    return { lo: lo === null ? null : { v: lo, strict: !!loStrict }, hi: hi === null ? null : { v: hi, strict: !!hiStrict } };
  }
  function copyIneq(q) {
    return { lo: q.lo ? { v: q.lo.v.slice(), strict: q.lo.strict } : null, hi: q.hi ? { v: q.hi.v.slice(), strict: q.hi.strict } : null };
  }
  function ineqKey(q) {
    return (q.lo ? (q.lo.strict ? '(' : '[') + fstr(q.lo.v) : '(-inf') + ',' + (q.hi ? fstr(q.hi.v) + (q.hi.strict ? ')' : ']') : '+inf)');
  }
  // "x > 3", "-2 < x <= 3"
  function tex(q) {
    if (q.lo && q.hi) return ftex(q.lo.v) + ' ' + (q.lo.strict ? '<' : '\\le') + ' x ' + (q.hi.strict ? '<' : '\\le') + ' ' + ftex(q.hi.v);
    if (q.lo) return 'x ' + (q.lo.strict ? '>' : '\\ge') + ' ' + ftex(q.lo.v);
    return 'x ' + (q.hi.strict ? '<' : '\\le') + ' ' + ftex(q.hi.v);
  }
  // x sym v as an inequality
  function one(sym, v) {
    return (sym === 'gt' || sym === 'ge') ? ineq(v, sym === 'gt', null, false) : ineq(null, false, v, sym === 'lt');
  }
  function dedupeSlips(slips, keyFn, answerKey) {
    var seen = {}, out = [];
    seen[answerKey] = true;
    slips.forEach(function (s) { var k = keyFn(s); if (!seen[k]) { seen[k] = true; out.push(s); } });
    return out;
  }

  /* ---------- Stage 1: which bit's bigger ---------- */
  var BARE = [['at least', 'ge'], ['at most', 'le'], ['more than', 'gt'], ['less than', 'lt'],
              ['no more than', 'le'], ['no less than', 'ge'], ['a minimum of', 'ge'], ['a maximum of', 'le']];
  var CONTEXT = [
    ['A minibus holds', 'pupils', 'p', 'at least', 'ge'], ['A lift can carry', 'people', 'n', 'at most', 'le'],
    ['A club has', 'members', 'm', 'over', 'gt'], ['A bag holds', 'sweets', 's', 'fewer than', 'lt'],
    ['A tray carries', 'cups', 'c', 'no more than', 'le'], ['A class has', 'students', 'k', 'a minimum of', 'ge'],
    ['A bus is allowed', 'children', 'b', 'up to', 'le'], ['A team has', 'players', 'q', 'under', 'lt']];
  var STAGE1_WHY = {
    ge: { gt: 'It includes the number itself, so it needs "or equal to": \u2265, not >.', le: 'The symbol points the wrong way: "at least" means this big or bigger.', lt: '"At least" was read as <: it means this big or bigger.' },
    le: { lt: 'It includes the number itself, so it needs "or equal to": \u2264, not <.', ge: 'The symbol points the wrong way: "at most" means this big or smaller.', gt: '"At most" was read as >: it means this big or smaller.' },
    gt: { ge: 'It leaves the number itself out, so it is strict: >, not \u2265.', lt: 'The symbol points the wrong way.', le: 'The symbol points the wrong way, and "or equal to" is not wanted.' },
    lt: { le: 'It leaves the number itself out, so it is strict: <, not \u2264.', gt: 'The symbol points the wrong way.', ge: 'The symbol points the wrong way, and "or equal to" is not wanted.' }
  };
  function symbolItems(rng) {
    var items = [], seen = {};
    function make(kind, phrase, sym, n, variable, stem) {
      var key = 's1:sym:' + variable + ':' + phrase + ':' + n;
      if (seen[key]) return;
      seen[key] = true;
      var slips = ['lt', 'gt', 'le', 'ge'].filter(function (s) { return s !== sym; })
        .map(function (s) { return { sym: s, why: STAGE1_WHY[sym][s] }; });
      items.push({ stage: 1, kind: 'symbol', key: key, bucket: 0, d: kind === 'bare' ? 0 : 1, stem: stem, variable: variable,
                   n: n, phrase: phrase, answer: { sym: sym }, options: ['lt', 'gt', 'le', 'ge'], slips: slips });
    }
    BARE.forEach(function (b) {
      var v = pick(rng, ['x', 'x', 'y', 'n']), n = ri(rng, 2, 19);
      make('bare', b[0], b[1], n, v, v + ' is ' + b[0] + ' ' + n);
    });
    CONTEXT.forEach(function (c) {
      var n = ri(rng, 4, 40);
      make('context', c[3], c[4], n, c[2], c[0] + ' ' + c[3] + ' ' + n + ' ' + c[1] + '. Let ' + c[2] + ' be the number of ' + c[1] + '.');
    });
    return items;
  }

  function integersIn(q) {
    var lo = q.lo.v[0], hi = q.hi.v[0], out = [];
    for (var x = lo; x <= hi; x++) {
      if (x === lo && q.lo.strict) continue;
      if (x === hi && q.hi.strict) continue;
      out.push(x);
    }
    return out;
  }
  function listSlips(q, answerList) {
    var lo = q.lo.v[0], hi = q.hi.v[0], slips = [];
    var withStrict = answerList.slice();
    if (q.lo.strict && withStrict.indexOf(lo) < 0) withStrict.push(lo);
    if (q.hi.strict && withStrict.indexOf(hi) < 0) withStrict.push(hi);
    if (q.lo.strict || q.hi.strict) slips.push({ list: withStrict.sort(function (a, b) { return a - b; }), why: 'A strict end (<) was included: the number at a < end is not in the answer.' });
    var without = answerList.slice();
    if (!q.lo.strict) without = without.filter(function (x) { return x !== lo; });
    if (!q.hi.strict) without = without.filter(function (x) { return x !== hi; });
    if (!q.lo.strict || !q.hi.strict) slips.push({ list: without, why: 'An "or equal to" end (\u2264) was left out: that number is in the answer.' });
    if (answerList.indexOf(0) >= 0 && answerList.length > 1) {
      slips.push({ list: answerList.filter(function (x) { return x !== 0; }), why: 'Zero was missed: it is an integer, and it satisfies the inequality.' });
    }
    return slips.filter(function (s) { return s.list.join(',') !== answerList.join(','); });
  }
  function listItems(rng) {
    var items = [], seen = {}, combos = [[true, true], [true, false], [false, true], [false, false]];
    var perCombo = 8, crossQuota = 5;
    combos.forEach(function (cb) {
      var made = 0, crossed = 0, tries = 0;
      while (made < perCombo && tries < 4000) {
        tries++;
        var lo = ri(rng, -7, 3), hi = lo + ri(rng, 2, 8);
        var q = ineq(F(lo), cb[0], F(hi), cb[1]), list = integersIn(q);
        if (list.length < 3 || list.length > 7) continue;
        var crosses = lo < 0 && hi > 0;
        if (crosses && crossed >= crossQuota) continue;
        if (!crosses && made - crossed >= perCombo - crossQuota) continue;
        var key = 's1:list:' + ineqKey(q);
        if (seen[key]) continue;
        seen[key] = true; made++; if (crosses) crossed++;
        items.push({ stage: 1, kind: 'list', key: key, bucket: 1, d: list.length + (crosses ? 0.5 : 0), ineq: q,
                     strip: { from: lo - 2, to: hi + 2 }, answer: { list: list }, slips: listSlips(q, list) });
      }
    });
    return items;
  }
  function bankStage1(rng) { return symbolItems(rng).concat(listItems(rng)); }

  /* ---------- Stage 2: on the line ---------- */
  function lineWindow(q) {
    var vals = [];
    if (q.lo) vals.push(fnum(q.lo.v));
    if (q.hi) vals.push(fnum(q.hi.v));
    var lo = Math.floor(Math.min.apply(null, vals) - 3), hi = Math.ceil(Math.max.apply(null, vals) + 3);
    while (hi - lo < 8) { lo--; hi++; }
    return [lo, hi];
  }
  function lineSlips(q) {
    var slips = [], ends = [];
    if (q.lo) ends.push('lo');
    if (q.hi) ends.push('hi');
    ends.forEach(function (e) {
      var c = copyIneq(q); c[e].strict = !c[e].strict;
      slips.push({ ineq: c, why: 'The circle is the wrong way round: ' + (q[e].strict ? 'a < or > end is an open circle' : 'a \u2264 or \u2265 end is a filled circle') + '.' });
    });
    if (ends.length === 1) {
      var e1 = ends[0], f = copyIneq(q), o = e1 === 'lo' ? 'hi' : 'lo';
      f[o] = { v: f[e1].v, strict: f[e1].strict }; f[e1] = null;
      slips.push({ ineq: f, why: 'The arrow points the wrong way: it should run towards ' + (e1 === 'lo' ? 'the larger' : 'the smaller') + ' numbers.' });
    }
    ends.forEach(function (e, i) {
      [-1, 1].forEach(function (dv) {
        if (ends.length === 2 && i === 1 && dv === 1) return;
        var c = copyIneq(q); c[e].v = add(c[e].v, F(dv));
        if (c.lo && c.hi && fnum(c.lo.v) >= fnum(c.hi.v)) return;
        slips.push({ ineq: c, why: 'The end is one place out: it should be at ' + fstr(q[e].v) + '.' });
      });
    });
    if (ends.length === 2) {
      slips.push({ ineq: ineq(q.lo.v, q.lo.strict, null, false), why: 'One end is missing: the line stops at ' + fstr(q.hi.v) + ' too.' });
      slips.push({ ineq: ineq(null, false, q.hi.v, q.hi.strict), why: 'One end is missing: the line starts at ' + fstr(q.lo.v) + ' too.' });
    }
    return dedupeSlips(slips, function (s) { return ineqKey(s.ineq); }, ineqKey(q));
  }
  function stage2Items(rng) {
    var items = [], seen = {};
    ['read', 'draw'].forEach(function (mode) {
      ['one', 'two'].forEach(function (sides) {
        var made = 0, tries = 0;
        while (made < 12 && tries < 4000) {
          tries++;
          var q;
          if (sides === 'one') { q = one(pick(rng, ['lt', 'gt', 'le', 'ge']), F(ri(rng, -6, 7))); }
          else { var lo = ri(rng, -7, 3); q = ineq(F(lo), rng() < 0.5, F(lo + ri(rng, 2, 8)), rng() < 0.5); }
          var key = 's2:' + mode + ':' + ineqKey(q);
          if (seen[key]) continue;
          seen[key] = true; made++;
          items.push({ stage: 2, kind: mode, key: key, bucket: (mode === 'read' ? 0 : 1) * 2 + (sides === 'one' ? 0 : 1), d: sides === 'one' ? 0 : 1,
                       sides: sides, window: lineWindow(q), step: 1, answer: { ineq: q }, slips: lineSlips(q) });
        }
      });
    });
    return items;
  }

  /* ---------- Stage 3: solving, one-sided ---------- */
  // each side is p x + q; the item's tex is built from its shape (so a(x + b) keeps its bracket)
  function coefTex(p) { return p === 1 ? 'x' : p === -1 ? '-x' : p + 'x'; }
  function sideTex(p, q) {
    var s = '';
    if (p !== 0) s += coefTex(p);
    if (q !== 0 || p === 0) s += (p !== 0 ? (q < 0 ? ' - ' : ' + ') + Math.abs(q) : String(q));
    return s;
  }
  function solve3(L, R, sym) {
    var k = L.p - R.p, m = R.q - L.q;
    return { sym: k < 0 ? FLIP[sym] : sym, value: F(m, k), coef: k, rhs: m };
  }
  function bracketTex(a, b) { return a + '(x ' + (b < 0 ? '- ' : '+ ') + Math.abs(b) + ')'; }
  function slips3(item) {
    var out = [], L = item.L, R = item.R, sym = item.sym, ans = item.answer;
    if (ans.coef < 0) out.push({ sym: sym, value: ans.value, why: 'The sign was not flipped after dividing by a negative number.' });
    else out.push({ sym: FLIP[sym], value: ans.value, why: 'The sign was flipped, but nothing negative was divided by.' });
    out.push({ sym: 'eq', value: ans.value, why: 'An equals sign was typed: this is an inequality, so it needs the symbol.' });
    if (item.shape === 3) {
      var a2 = solve3({ p: L.p, q: item.bracket.b }, R, sym);
      out.push({ sym: a2.sym, value: a2.value, why: 'Only the first term in the bracket was multiplied: ' + item.bracket.a + '(x + b) is ' + item.bracket.a + 'x + ' + item.bracket.a + 'b.' });
    }
    if (L.q !== 0) {
      var v2 = F(R.q + L.q, L.p - R.p);
      out.push({ sym: ans.sym, value: v2, why: 'A term was moved across without changing its sign: +' + L.q + ' becomes \u2212' + L.q + ' on the other side.' });
    }
    return dedupeSlips(out, function (s) { return s.sym + ':' + fstr(s.value); }, ans.sym + ':' + fstr(ans.value));
  }
  function workLines(item) {
    var L = item.L, R = item.R, sym = item.sym, a = item.answer, S = SYMTEX, lines = [item.tex];
    if (item.shape === 3) lines.push(sideTex(L.p, L.q) + ' ' + S[sym] + ' ' + sideTex(R.p, R.q));
    if (R.p !== 0 || L.q !== 0 || item.shape === 3) lines.push(coefTex(L.p - R.p) + ' ' + S[sym] + ' ' + (R.q - L.q));
    lines.push('x ' + S[a.sym] + ' ' + ftex(a.value));
    var route2 = null;
    if (a.coef < 0) {
      var kk = -a.coef, mm = a.rhs;
      // the x term is written with coefTex (never "1x"), "0 +" is left out when the constant is 0, and a line that repeats the one before is dropped
      var r2 = ['0 ' + S[sym] + ' ' + (mm === 0 ? '' : mm + ' + ') + coefTex(kk), (-mm) + ' ' + S[sym] + ' ' + coefTex(kk), ftex(F(-mm, kk)) + ' ' + S[sym] + ' x', 'x ' + S[a.sym] + ' ' + ftex(a.value)];
      route2 = r2.filter(function (l, i) { return i === 0 || l !== r2[i - 1]; });
    }
    return { lines: lines, route2: route2 };
  }
  function testPoint(v, sym) {
    return (sym === 'gt' || sym === 'ge') ? Math.floor(v[0] / v[1]) + 1 : Math.ceil(v[0] / v[1]) - 1;
  }
  function stage3Items(rng) {
    var plan = [[0, 4], [1, 6], [2, 8], [3, 6], [4, 8], [5, 16]], items = [], seen = {}, halves = 0;
    plan.forEach(function (pl) {
      var shape = pl[0], want = pl[1], made = 0, tries = 0;
      while (made < want && tries < 8000) {
        tries++;
        var sym = pick(rng, ['lt', 'gt', 'le', 'ge']);
        var half = halves < 8 && (shape === 1 || shape === 2 || shape === 4) && rng() < 0.18;
        var v = half ? F(2 * ri(rng, -6, 5) + 1, 2) : F(ri(rng, -9, 9));
        var L, R, bracket = null, tx;
        if (shape === 0) {
          if (v[1] !== 1) continue;
          var a0 = ri(rng, 1, 12) * (rng() < 0.5 ? 1 : -1);
          L = { p: 1, q: a0 }; R = { p: 0, q: v[0] + a0 };
          tx = sideTex(1, a0) + ' ' + SYMTEX[sym] + ' ' + R.q;
        } else if (shape === 1) {
          var a1 = ri(rng, 2, 9); if (half && a1 % 2) a1++;
          var r1 = mul([a1, 1], v); if (r1[1] !== 1) continue;
          L = { p: a1, q: 0 }; R = { p: 0, q: r1[0] };
          tx = a1 + 'x ' + SYMTEX[sym] + ' ' + R.q;
        } else if (shape === 2) {
          var a2 = ri(rng, 2, 7); if (half && a2 % 2) a2++;
          var b2 = ri(rng, -9, 9); if (b2 === 0) continue;
          var r2 = add(mul([a2, 1], v), [b2, 1]); if (r2[1] !== 1) continue;
          L = { p: a2, q: b2 }; R = { p: 0, q: r2[0] };
          tx = sideTex(a2, b2) + ' ' + SYMTEX[sym] + ' ' + R.q;
        } else if (shape === 3) {
          var a3 = ri(rng, 2, 6), b3 = ri(rng, -6, 6); if (b3 === 0 || v[1] !== 1) continue;
          L = { p: a3, q: a3 * b3 }; R = { p: 0, q: a3 * (v[0] + b3) }; bracket = { a: a3, b: b3 };
          tx = bracketTex(a3, b3) + ' ' + SYMTEX[sym] + ' ' + R.q;
        } else if (shape === 4) {
          var pl2 = ri(rng, 3, 9), pr2 = ri(rng, 1, pl2 - 1), ql = ri(rng, -8, 8);
          var qr = mul([pl2 - pr2, 1], v); if (qr[1] !== 1) continue;
          qr = qr[0] + ql;
          L = { p: pl2, q: ql }; R = { p: pr2, q: qr };
          tx = sideTex(pl2, ql) + ' ' + SYMTEX[sym] + ' ' + sideTex(pr2, qr);
        } else {
          var form = made % 3;
          if (form === 0) {
            if (v[1] !== 1) continue;
            var a5 = ri(rng, 1, 7), b5 = ri(rng, 1, 15), c5 = b5 - a5 * v[0];
            L = { p: -a5, q: b5 }; R = { p: 0, q: c5 };
            tx = b5 + ' - ' + (a5 === 1 ? '' : a5) + 'x ' + SYMTEX[sym] + ' ' + c5;
          } else if (form === 1) {
            var a6 = ri(rng, 2, 8); if (half && a6 % 2) a6++;
            var c6 = mul([-a6, 1], v); if (c6[1] !== 1) continue;
            L = { p: -a6, q: 0 }; R = { p: 0, q: c6[0] };
            tx = coefTex(-a6) + ' ' + SYMTEX[sym] + ' ' + R.q;
          } else {
            var pr6 = ri(rng, 3, 9), pl6 = ri(rng, 1, pr6 - 1), ql6 = ri(rng, -8, 8);
            var d6 = mul([pl6 - pr6, 1], v); if (d6[1] !== 1) continue;
            var qr6 = d6[0] + ql6;
            L = { p: pl6, q: ql6 }; R = { p: pr6, q: qr6 };
            tx = sideTex(pl6, ql6) + ' ' + SYMTEX[sym] + ' ' + sideTex(pr6, qr6);
          }
        }
        var ans = solve3(L, R, sym);
        if (ans.coef === 0 || fnum(ans.value) !== fnum(v)) continue;
        var key = 's3:' + tx;
        if (seen[key]) continue;
        seen[key] = true; made++; if (v[1] !== 1) halves++;
        var item = { stage: 3, kind: 'solve', key: key, bucket: shape, d: Math.abs(fnum(v)) + (v[1] !== 1 ? 5 : 0), shape: shape, tex: tx, sym: sym,
                     L: L, R: R, bracket: bracket, answer: ans };
        item.slips = slips3(item);
        item.working = workLines(item);
        item.test = { x: testPoint(ans.value, ans.sym) };
        // the line the answer is drawn on: its window, and a half step where the end is a half (the shared line's `step`)
        item.window = lineWindow(ans.sym === 'lt' || ans.sym === 'le' ? { lo: null, hi: { v: ans.value } } : { lo: { v: ans.value }, hi: null });
        item.step = v[1] !== 1 ? 0.5 : 1;
        items.push(item);
      }
    });
    return items;
  }

  /* ---------- Stage 4: solving, two-sided ---------- */
  function exprTex(a, b) {
    if (a < 0 && b !== 0) return b + ' - ' + (Math.abs(a) === 1 ? '' : Math.abs(a)) + 'x';
    return sideTex(a, b);
  }
  function stage4Items(rng) {
    var items = [], seen = {}, negs = 0, made = 0, tries = 0;
    while (made < 48 && tries < 40000) {
      tries++;
      var negItem = negs < 8 && made % 6 === 5;
      var a = negItem ? -ri(rng, 1, 4) : ri(rng, 1, 5), b = ri(rng, -9, 9);
      if (a === 1 && b === 0) continue;
      var xlo = ri(rng, -6, 3), xhi = xlo + ri(rng, 2, 8), ls = rng() < 0.5, hs = rng() < 0.5;
      var xq = ineq(F(xlo), ls, F(xhi), hs), list = integersIn(xq);
      if (list.length < 2 || list.length > 8) continue;
      var lowE, highE, lowS, highS;
      if (a > 0) { lowE = a * xlo + b; highE = a * xhi + b; lowS = ls; highS = hs; }
      else { lowE = a * xhi + b; highE = a * xlo + b; lowS = hs; highS = ls; }
      var tx = lowE + ' ' + (lowS ? '<' : '\\le') + ' ' + exprTex(a, b) + ' ' + (highS ? '<' : '\\le') + ' ' + highE;
      var key = 's4:' + tx;
      if (seen[key]) continue;
      seen[key] = true; made++; if (a < 0) negs++;
      var slips = [];
      if (b !== 0) {
        var xa = F(highE, a), xb = F(lowE - b, a), c2;
        if (a > 0) c2 = ineq(xb, lowS, xa, highS); else c2 = ineq(xa, highS, xb, lowS);
        if (fnum(c2.lo.v) < fnum(c2.hi.v)) slips.push({ ineq: c2, why: 'The subtraction was done to one part only: ' + b + ' must come off the middle and both ends.' });
      }
      if (ls !== hs) slips.push({ ineq: ineq(F(xlo), hs, F(xhi), ls), why: 'The symbols were swapped between the ends: each end keeps its own symbol.' });
      items.push({ stage: 4, kind: 'twosided', key: key, bucket: a < 0 ? 1 : 0, d: Math.abs(a) + (b !== 0 ? 1 : 0), tex: tx,
                   a: a, b: b, lowE: lowE, highE: highE, lowStrict: lowS, highStrict: highS,
                   window: lineWindow(xq), step: 1,
                   answer: { ineq: xq, list: list }, slips: dedupeSlips(slips, function (s) { return ineqKey(s.ineq); }, ineqKey(xq)),
                   listSlips: listSlips(xq, list) });
    }
    return items;
  }

  /* ---------- Stage 5: regions on a graph ---------- */
  function clipPoly(poly, A, B, C, s) {   // keep the points with s * (A x + B y - C) >= 0
    var out = [];
    for (var i = 0; i < poly.length; i++) {
      var P = poly[i], Q = poly[(i + 1) % poly.length];
      var vp = s * (A * P[0] + B * P[1] - C), vq = s * (A * Q[0] + B * Q[1] - C);
      if (vp >= 0) out.push(P);
      if ((vp >= 0) !== (vq >= 0)) {
        var t = vp / (vp - vq);
        out.push([P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])]);
      }
    }
    return out;
  }
  function polyArea(p) {
    var s = 0;
    for (var i = 0; i < p.length; i++) { var a = p[i], b = p[(i + 1) % p.length]; s += a[0] * b[1] - b[0] * a[1]; }
    return Math.abs(s) / 2;
  }
  function centroid(p) {
    var x = 0, y = 0; p.forEach(function (q) { x += q[0]; y += q[1]; });
    return [x / p.length, y / p.length];
  }
  function lineValue(L, x, y) { return L.A * x + L.B * y - L.C; }
  function lineKind(A, B) {
    if (B === 0) return 'x';
    if (A === 0) return 'y';
    if (B === 1 && A === 1) return 'sum';
    if (B === 1) return 'mx';
    return 'gen';
  }
  // the inequality written in its own form (TeX)
  function lineForm(L, sym) {
    var s = SYMTEX[sym], A = L.A, B = L.B, C = L.C;
    if (L.kind === 'x') return 'x ' + s + ' ' + C / A;
    if (L.kind === 'y') return 'y ' + s + ' ' + C / B;
    if (L.kind === 'mx') return 'y ' + s + ' ' + sideTex(-A, C);
    if (L.kind === 'sum') return 'x + y ' + s + ' ' + C;
    return coefTex(A) + (B < 0 ? ' - ' : ' + ') + (Math.abs(B) === 1 ? '' : Math.abs(B)) + 'y ' + s + ' ' + C;
  }
  function lineEq(L) { return lineForm(L, 'le').replace('\\le', '='); }
  // the two sides of the inequality, as numbers, at (x, y)
  function sides(L, x, y) {
    if (L.kind === 'x') return { lhs: x, rhs: L.C / L.A };
    if (L.kind === 'y') return { lhs: y, rhs: L.C / L.B };
    if (L.kind === 'mx') return { lhs: y, rhs: -L.A * x + L.C };
    return { lhs: L.A * x + L.B * y, rhs: L.C };
  }
  function lattice(L, win) {
    var pts = [];
    for (var x = win[0]; x <= win[1]; x++) for (var y = win[0]; y <= win[1]; y++) if (lineValue(L, x, y) === 0) pts.push([x, y]);
    return pts;
  }
  function crosses(L, win) {
    var c = [[win[0], win[0]], [win[0], win[1]], [win[1], win[0]], [win[1], win[1]]].map(function (p) { return lineValue(L, p[0], p[1]); });
    return Math.min.apply(null, c) < 0 && Math.max.apply(null, c) > 0;
  }
  function threeMeet(lines) {
    function inter(L1, L2) {
      var det = L1.A * L2.B - L2.A * L1.B;
      if (det === 0) return null;
      return [(L1.C * L2.B - L2.C * L1.B) / det, (L1.A * L2.C - L2.A * L1.C) / det];
    }
    for (var i = 0; i < lines.length; i++) for (var j = i + 1; j < lines.length; j++) for (var k = j + 1; k < lines.length; k++) {
      var p = inter(lines[i], lines[j]);
      if (p && Math.abs(lineValue(lines[k], p[0], p[1])) < 1e-9) return true;
    }
    return false;
  }
  // The whole-number point of a region to test: strictly inside, on no line, off the edge of the grid, and as far from every line
  // and from the edge as it can be (so never a corner of the grid). null when the region holds none.
  function insideInt(lines, signs, win) {
    var best = null, bestD = -1;
    for (var x = win[0]; x <= win[1]; x++) for (var y = win[0]; y <= win[1]; y++) {
      var ok = true, d = Math.min(x - win[0], win[1] - x, y - win[0], win[1] - y, Math.abs(x) + 0.5, Math.abs(y) + 0.5);   // the axes count as lines: the point is marked on the graph, and tick labels sit along them
      for (var i = 0; i < lines.length && ok; i++) {
        var v = signs[i] * lineValue(lines[i], x, y);
        if (v <= 0) ok = false; else d = Math.min(d, v / Math.sqrt(lines[i].A * lines[i].A + lines[i].B * lines[i].B));
      }
      if (ok && d > bestD + 1e-9) { best = [x, y]; bestD = d; }
    }
    return best && bestD > 0 ? best : null;
  }
  // Where a region's letter goes: the point of the region (on a quarter grid) furthest from every line and from the edge of the
  // grid, and at least 1.2 from the region's test point where it can be, so a letter and a marked point never sit together.
  function letterSpot(lines, signs, win, avoid) {
    var best = null, bestD = -1, far = null, farD = -1;
    for (var x = win[0]; x <= win[1] + 1e-9; x += 0.25) for (var y = win[0]; y <= win[1] + 1e-9; y += 0.25) {
      var ok = true, d = Math.min(x - win[0], win[1] - x, y - win[0], win[1] - y);
      for (var i = 0; i < lines.length && ok; i++) {
        var v = signs[i] * lineValue(lines[i], x, y);
        if (v <= 0) ok = false; else d = Math.min(d, v / Math.sqrt(lines[i].A * lines[i].A + lines[i].B * lines[i].B));
      }
      if (!ok) continue;
      if (d > farD + 1e-9) { far = [x, y]; farD = d; }
      if (avoid && Math.hypot(x - avoid[0], y - avoid[1]) < 1.2) continue;
      if (d > bestD + 1e-9) { best = [x, y]; bestD = d; }
    }
    return best || far;
  }
  // The area of the window cut by every inequality but the one at `skip` (none skipped when skip is -1).
  function areaWithout(lines, signs, win, skip) {
    var poly = [[win[0], win[0]], [win[1], win[0]], [win[1], win[1]], [win[0], win[1]]];
    for (var i = 0; i < lines.length; i++) {
      if (i === skip) continue;
      poly = clipPoly(poly, lines[i].A, lines[i].B, lines[i].C, signs[i]);
      if (poly.length < 3) return 0;
    }
    return polyArea(poly);
  }
  function cellsOf(lines, win) {
    var n = lines.length, out = [];
    for (var m = 0; m < (1 << n); m++) {
      var signs = [], poly = [[win[0], win[0]], [win[1], win[0]], [win[1], win[1]], [win[0], win[1]]];
      for (var i = 0; i < n; i++) { signs.push((m >> i) & 1 ? 1 : -1); poly = clipPoly(poly, lines[i].A, lines[i].B, lines[i].C, signs[i]); if (poly.length < 3) break; }
      if (poly.length < 3 || polyArea(poly) < 1e-9) continue;
      out.push({ signs: signs, poly: poly, area: polyArea(poly) });
    }
    return out;
  }
  // One line of the kind asked for: "x" (x = a), "y" (y = b), or "slope" (y = mx + c, x + y = c, or ax + by = c). x = a and y = b
  // keep a off the edge of the grid; a sloping line passes through at least three crossings inside the grid.
  function lineOfKind(rng, win, want) {
    for (var t = 0; t < 200; t++) {
      var A, B, C, kd;
      if (want === 'x') { A = 1; B = 0; C = ri(rng, win[0] + 1, win[1] - 1); }
      else if (want === 'y') { A = 0; B = 1; C = ri(rng, win[0] + 1, win[1] - 1); }
      else {
        var P = [ri(rng, win[0], win[1]), ri(rng, win[0], win[1])], Q = [ri(rng, win[0], win[1]), ri(rng, win[0], win[1])];
        A = Q[1] - P[1]; B = -(Q[0] - P[0]);
        if (!A || !B) continue;
        var g = gcd(A, B); A /= g; B /= g;
        if (B < 0) { A = -A; B = -B; }
        C = A * P[0] + B * P[1];
        if (Math.abs(A) > 4 || B > 4) continue;
      }
      kd = lineKind(A, B);
      if (want === 'slope' && (kd === 'x' || kd === 'y')) continue;
      if (kd === 'mx' && Math.abs(A) > 3) continue;
      var cand = { A: A, B: B, C: C, kind: kd };
      if (!crosses(cand, win)) continue;
      if (want === 'slope' && lattice(cand, win).length < 3) continue;
      return cand;
    }
    return null;
  }
  // The kinds of line each question has. A three-line question is always x = a, y = b and one sloping line, so a run of eight
  // (four of each) always meets both an x = a and a y = b. A two-line question is, in turn: x = a and y = b; one of those and a
  // sloping line; two sloping lines. No question has two lines on the same letter (a band needs its own rule).
  function kindsFor(nLines, m) {
    if (nLines === 3) return ['x', 'y', 'slope'];
    var r = m % 3, axis = Math.floor(m / 3) % 2 ? 'x' : 'y';
    return r === 0 ? ['x', 'y'] : r === 1 ? [axis, 'slope'] : ['slope', 'slope'];
  }
  // One Stage 5 item from its lines, the symbol of each, the side each wants, the window and the cells the lines make.
  function assemble5(lines, syms, signs, win, cells, key, bucket, originIn, testPoint) {
    cells.sort(function (a, b) { var ca = centroid(a.poly), cb = centroid(b.poly); return ca[0] - cb[0] || cb[1] - ca[1]; });
    var rnd = function (v) { return Math.round(v * 1e6) / 1e6; };
    var regions = cells.map(function (c, i) {
      var req = c.signs.join() === signs.join();
      if (req && testPoint) c.point = testPoint;
      var spot = letterSpot(lines, c.signs, win, c.point);
      return { letter: String.fromCharCode(65 + i), signs: c.signs, poly: c.poly.map(function (p) { return [rnd(p[0]), rnd(p[1])]; }),
               area: rnd(c.area), point: c.point, spot: spot, required: req,
               originIn: c.signs.every(function (s, i2) { return s * lineValue(lines[i2], 0, 0) > 0; }) };
    });
    regions.forEach(function (r) {
      if (r.required) return;
      var bad = -1;
      for (var i = 0; i < lines.length; i++) if (r.signs[i] !== signs[i]) { bad = i; break; }
      var s = sides(lines[bad], r.point[0], r.point[1]);
      r.wrong = { line: bad, point: r.point, lhs: s.lhs, rhs: s.rhs, sym: syms[bad], text: lineForm(lines[bad], syms[bad]) };
    });
    var lineItems = lines.map(function (L, i) {
      return { A: L.A, B: L.B, C: L.C, kind: L.kind, sym: syms[i], side: signs[i], dashed: isStrict(syms[i]), eq: lineEq(L),
               tex: lineForm(L, syms[i]), cross: lattice(L, win) };
    });
    return { stage: 5, kind: 'region', key: key, bucket: level5(lines), d: lines.length + (originIn ? 0 : 0.5), win: win, lines: lineItems, regions: regions,
             answer: { region: regions.filter(function (r) { return r.required; })[0].letter } };
  }
  // The worked example: x > 1 and x + y <= 5 on the -6 to 6 grid, tested at (2, 1). Not an item of the bank.
  function exampleRegion() {
    var lines = [{ A: 1, B: 0, C: 1, kind: 'x' }, { A: 1, B: 1, C: 5, kind: 'sum' }], syms = ['gt', 'le'], signs = [1, -1], win = [-6, 6];
    var cells = cellsOf(lines, win);
    cells.forEach(function (c) { c.point = insideInt(lines, c.signs, win) || letterSpot(lines, c.signs, win, null); });
    return assemble5(lines, syms, signs, win, cells, 's5:example', 0, false, [2, 1]);
  }
  function stage5Items(rng) {
    var items = [], seen = {};
    [2, 3].forEach(function (nLines) {
      var made = 0, tries = 0;
      while (made < 24 && tries < 60000) {
        tries++;
        var win = rng() < 0.6 ? [-6, 6] : [0, 10], lines = [], ok = true, kinds = kindsFor(nLines, made);
        for (var li = 0; li < nLines && ok; li++) {
          var L = lineOfKind(rng, win, kinds[li]);
          if (!L || lines.some(function (o) { return o.A === L.A && o.B === L.B && o.C === L.C; })) ok = false; else lines.push(L);
        }
        if (!ok || threeMeet(lines)) continue;
        var syms = lines.map(function () { return pick(rng, ['lt', 'gt', 'le', 'ge']); });
        // the side of A x + B y - C the inequality wants: every line is written with its x, or its y, or its y-form coefficient positive
        var signs = syms.map(function (s) { return (s === 'gt' || s === 'ge') ? 1 : -1; });
        var cells = cellsOf(lines, win);
        if (cells.some(function (c) { return c.area < 1; })) continue;
        var req = cells.filter(function (c) { return c.signs.join() === signs.join(); })[0];
        // (b) the region is at least 8 squares; (a) every inequality matters: leave any one out and the region grows by at least 4
        if (!req || req.area < 8) continue;
        var matters = true;
        for (var k = 0; k < lines.length; k++) if (areaWithout(lines, signs, win, k) - req.area < 4 - 1e-9) matters = false;
        if (!matters) continue;
        // (c) the region holds a whole-number point that is on no line and not on the edge of the grid (insideInt)
        var good = true;
        cells.forEach(function (c) { c.point = insideInt(lines, c.signs, win); if (!c.point) good = false; });
        if (!good) continue;
        var originIn = signs.every(function (s, i) { return s * lineValue(lines[i], 0, 0) > 0; });
        if (made < 10 && originIn) continue;       // at least 10 a block of 24, 20 in all, have the origin outside the region
        var key = 's5:' + win.join('_') + ':' + lines.map(function (l, i) { return l.A + ',' + l.B + ',' + l.C + SYM[syms[i]]; }).join('|');
        if (seen[key]) continue;
        seen[key] = true; made++;
        items.push(assemble5(lines, syms, signs, win, cells, key, nLines - 2, originIn));
      }
    });
    return items;
  }

  /* ---------- Stage 6: quadratic inequalities ---------- */
  // plain-text maths for a reason line: unicode minus, squares and the two signs
  function plainMaths(t) { return t.replace(/\\le/g, '\u2264').replace(/\\ge/g, '\u2265').replace(/\^2/g, '\u00b2').replace(/-/g, '\u2212'); }
  // the item's own reason for the reversed answer: the sign says whether the curve is below or above the axis, and that says where
  function reverseWhy(type, lead, b, c, kk, sym, wantBetween) {
    var curve = type === 'square' ? polyTex(1, 0, -kk) : polyTex(lead, b, c);
    var stem = type === 'square' ? 'x^2 ' + SYMTEX[sym] + ' ' + kk : polyTex(lead, b, c) + ' ' + SYMTEX[sym] + ' 0';
    return plainMaths(stem) + ' asks where the curve y = ' + plainMaths(curve) + ' is ' + (sym === 'lt' || sym === 'le' ? 'below' : 'above') + ' the x-axis: that is '
      + (wantBetween ? 'between the roots, not outside them.' : 'outside the roots, not between them.');
  }
  function polyTex(lead, b, c) {
    var s = lead === -1 ? '-x^2' : 'x^2';
    if (b !== 0) s += (b < 0 ? ' - ' : ' + ') + (Math.abs(b) === 1 ? '' : Math.abs(b)) + 'x';
    if (c !== 0) s += (c < 0 ? ' - ' : ' + ') + Math.abs(c);
    return s;
  }
  function setTex(set) {
    if (!set) return null;
    return set.map(function (iv) {
      if (iv.lo === null) return 'x ' + (iv.hiOpen ? '<' : '\\le') + ' ' + iv.hi;
      if (iv.hi === null) return 'x ' + (iv.loOpen ? '>' : '\\ge') + ' ' + iv.lo;
      return iv.lo + ' ' + (iv.loOpen ? '<' : '\\le') + ' x ' + (iv.hiOpen ? '<' : '\\le') + ' ' + iv.hi;
    }).join(' \\text{ or } ');
  }
  function stage6Items(rng) {
    var items = [], seen = {}, types = [], i;
    for (i = 0; i < 28; i++) types.push('quad');
    for (i = 0; i < 12; i++) types.push('square');
    for (i = 0; i < 8; i++) types.push('neg');
    types = shuffle(rng, types);
    types.forEach(function (type, idx) {
      var done = false, t = 0;
      while (!done && t++ < 4000) {
        var r1, r2, lead = 1, b, c, kk = null;
        if (type === 'square') { var s = ri(rng, 2, 7); r1 = -s; r2 = s; kk = s * s; b = 0; c = -kk; }
        else { r1 = ri(rng, -6, 3); r2 = r1 + ri(rng, 1, 8); lead = type === 'neg' ? -1 : 1; b = -lead * (r1 + r2); c = lead * r1 * r2; }
        var wantBetween = (idx % 2 === 0), dirLt = (lead === 1) === wantBetween, open = rng() < 0.5;
        var sym = dirLt ? (open ? 'lt' : 'le') : (open ? 'gt' : 'ge');
        var key = 's6:' + type + ':' + lead + ':' + b + ':' + c + ':' + sym;
        if (seen[key]) continue;
        seen[key] = true;
        var keySet = wantBetween ? [{ lo: r1, hi: r2, loOpen: open, hiOpen: open }]
                                 : [{ lo: null, hi: r1, loOpen: null, hiOpen: open }, { lo: r2, hi: null, loOpen: open, hiOpen: null }];
        var cands = [];
        var revSet = wantBetween ? [{ lo: null, hi: r1, loOpen: null, hiOpen: open }, { lo: r2, hi: null, loOpen: open, hiOpen: null }] : [{ lo: r1, hi: r2, loOpen: open, hiOpen: open }];
        cands.push({ id: 'reverse', set: revSet, why: reverseWhy(type, lead, b, c, kk, sym, wantBetween) });
        cands.push({ id: 'strictswap', set: keySet.map(function (iv) { return { lo: iv.lo, hi: iv.hi, loOpen: iv.loOpen === null ? null : !iv.loOpen, hiOpen: iv.hiOpen === null ? null : !iv.hiOpen }; }),
                     why: 'The strict and "or equal to" signs were swapped: the roots themselves are ' + (open ? 'not ' : '') + 'in the answer, so the signs are ' + (open ? '< and >' : '\u2264 and \u2265') + '.' });
        if (!wantBetween) cands.push({ id: 'onestatement', set: null, tex: r1 + ' ' + (open ? '>' : '\\ge') + ' x ' + (open ? '>' : '\\ge') + ' ' + r2,
                                       why: 'This is one statement, but no number is both below ' + r1 + ' and above ' + r2 + '. Outside the roots is two separate statements.' });
        if (type === 'square') cands.push({ id: 'pm', set: null, tex: 'x ' + (wantBetween ? (open ? '<' : '\\le') : (open ? '>' : '\\ge')) + ' \\pm ' + r2,
                                            why: '\u00b1 does not go in an inequality: x\u00b2 ' + (wantBetween ? '<' : '>') + ' ' + kk + ' is two statements about x.' });
        if (wantBetween && type !== 'square' && r1 !== -r2) cands.push({ id: 'signwrong', set: [{ lo: -r2, hi: -r1, loOpen: open, hiOpen: open }],
                                                           why: 'The roots have the wrong signs: the factors give x = ' + r1 + ' and x = ' + r2 + '.' });
        if (cands.length < 3) continue;     // an item needs three named wrong ways of writing it
        done = true;
        cands.forEach(function (cd) { if (cd.set && !cd.tex) cd.tex = setTex(cd.set); });
        var opts = shuffle(rng, [{ id: 'key', set: keySet, tex: setTex(keySet), why: null }].concat(shuffle(rng, cands).slice(0, 3)));
        items.push({ stage: 6, kind: 'quadratic', key: key, bucket: type === 'quad' ? 0 : type === 'square' ? 1 : 2, d: Math.abs(r2 - r1) + (wantBetween ? 0 : 0.5),
                     type: type, lead: lead, b: b, c: c, k: kk, sym: sym, tex: type === 'square' ? 'x^2 ' + SYMTEX[sym] + ' ' + kk : polyTex(lead, b, c) + ' ' + SYMTEX[sym] + ' 0',
                     roots: [r1, r2], between: wantBetween, answer: { set: keySet, tex: setTex(keySet) }, options: opts });
      }
    });
    return items;
  }

  // Stage 5's level, from its hardest line: 0 two lines, both x = a or y = b; 1 two lines, the hardest with y whole for every
  // whole x; 2 two lines with y whole for only some x; 3 and 4 three lines, the sloping one as in 1 and as in 2.
  function level5(lines) {
    var hard = Math.max.apply(null, lines.map(function (L) {
      return L.kind === 'x' || L.kind === 'y' ? 0 : L.A % L.B === 0 && L.C % L.B === 0 ? 1 : 2;
    }));
    return lines.length === 2 ? hard : hard + 2;
  }
  var RAMP5 = [0, 0, 1, 1, 2, 3, 3, 4];     // every Stage 5 session, question by question

  /* ---------- the banks and sessions ---------- */
  var STAGES = [
    { n: 1, mode: 'stage-1', name: "Which bit's bigger?", higher: false },
    { n: 2, mode: 'stage-2', name: 'On the line', higher: false },
    { n: 3, mode: 'stage-3', name: 'Sort it out', higher: false },
    { n: 4, mode: 'stage-4', name: 'Stuck in the middle', higher: false },
    { n: 5, mode: 'stage-5', name: 'Claim your bit', higher: true },
    { n: 6, mode: 'stage-6', name: 'The curvy bit', higher: true }
  ];
  var SEEDS = { 1: 0x1B1B01, 2: 0x1B1B02, 3: 0x1B1B03, 4: 0x1B1B04, 5: 0x1B1B05, 6: 0x1B1B06 };
  var cache = {};
  function bank(stage) {
    if (!cache[stage]) {
      var rng = makeRng(SEEDS[stage]);
      cache[stage] = [null, bankStage1, stage2Items, stage3Items, stage4Items, stage5Items, stage6Items][stage](rng);
    }
    return cache[stage];
  }
  function session(stage, seed, count) {
    count = count || 8;
    var rng = makeRng(seed), items = bank(stage), buckets = {};
    items.forEach(function (it) { (buckets[it.bucket] = buckets[it.bucket] || []).push(it); });
    var ids = Object.keys(buckets).map(Number).sort(function (a, b) { return a - b; });
    ids.forEach(function (b) { buckets[b] = shuffle(rng, buckets[b]); });
    if (stage === 5) {                        // a fixed ramp, not one of each in turn
      var used = {};
      return RAMP5.slice(0, count).map(function (b) { used[b] = (used[b] || 0) + 1; return buckets[b][used[b] - 1]; });
    }
    var chosen = [], round = 0;
    while (chosen.length < count) {
      var added = false;
      for (var i = 0; i < ids.length && chosen.length < count; i++) {
        if (buckets[ids[i]][round]) { chosen.push(buckets[ids[i]][round]); added = true; }
      }
      if (!added) break;
      round++;
    }
    return chosen.sort(function (a, b) { return a.bucket - b.bucket || a.d - b.d; });
  }

  root.MaffsInequality = { STAGES: STAGES, bank: bank, session: session, tex: tex, makeRng: makeRng, SYM: SYM, sides: sides, exampleRegion: exampleRegion };
})(typeof window !== 'undefined' ? window : globalThis);
