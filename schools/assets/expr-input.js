/* MaffsExpr: the typed-algebra answer (contract FREE-TEXT, 15 Dec 2026). One copy, for any game that asks for an expression
 * (The Bracket Factor first; the 6 P's, Equation Builder, Simultaneous Solver and d by dx? Why? could follow). Stdlib only, no hex
 * colours: the page's theme tokens. Nothing typed is ever sent anywhere: no analytics event, no storage.
 *
 *   var e = MaffsExpr.mount(host, { variable: 'x', keypad: true, label: 'Your answer', onChange: function (parsed) {},
 *                                   onSubmit: function (parsed) {}, button: { label: 'Check', id: 'checkBtn' } });
 *     host      an element to draw into (its contents are replaced): one text box, a live read-back line under it, and, with
 *               keypad: true, MaffsKeypad's keys (touch screens only, with the algebra keys)

 *     onSubmit  Enter in the box; button (optional) draws a button beside the box that does the same, disabled while the
 *               entry cannot be read (it keeps room on a short phone: the box and the button share a row)
 *               On every device a short row of keys sits under the box (EXPR-KEYS, 18 Dec 2026): the variable's square, a power key, ( and ).
 *               A key types at the cursor and the focus stays in the box. Touch screens have MaffsKeypad's keys instead, so the row
 *               is hidden there (the same (pointer: coarse) query the keypad uses).
 *     e.setTarget(poly, form)  tells the box what the question wants (poly highest power first, as mark takes it): when the answer
 *               has a power of 2 or more and its form is not a factorised one, a hint line shows "For x squared, press x² or
 *               type x^2."; setTarget(null) hides it. A factorised answer is brackets, so no square is typed and no hint shows.
 *     e.value() the text typed        e.parse() parse(e.value())       e.clear()   e.focus()   e.disable()   e.enable()
 *     e.input   the <input> (for a lock or a test)                     e.read      the read-back element
 *
 *   MaffsExpr.parse(text, variable) -> { ok: true, tree, factors, poly, brackets, terms } | { ok: false, why }
 *     Whole-number coefficients; one variable (default x); + and -; times as * x · or implied (2x, 3(...), )(, x( ); round
 *     brackets; powers typed x² or x^2, the degree at most 3; unary minus; spaces ignored. Decimals, division and any other
 *     letter are refused, each with a short plain reason. poly is the whole thing multiplied out, HIGHEST POWER FIRST,
 *     always [x³, x², x, 1] (so 2x² + 3x is [0, 2, 3, 0]). factors is the product as typed, or null when the answer is a sum:
 *     { n: the number out in front (every number factor and the sign, multiplied), polys: [{ poly, bracket }] } with one
 *     entry per non-number factor (x and 2x count; bracket is true for a bracket). brackets: any ( was used. terms: for a
 *     sum, the polys of its terms as typed.
 *   MaffsExpr.mark(parsed, { target, form, slips, generic, formatWhy }) -> { kind: 'right'|'format'|'slip'|'wrong'|'none', why }
 *     target, and each slip's poly, are polynomials highest power first, any length up to 4 (the Bracket Factor's [c2, c1, c0]).
 *     Marked by value first: the same polynomial as the target is right, or format when the form asked for is not the form
 *     typed; a slip's polynomial is a slip with its own words; anything else is wrong with generic. An unreadable entry
 *     (parsed.ok false) is { kind: 'none', why }: it is never marked, so a game never counts it as an attempt.
 *     Forms: 'expanded' (no brackets; any order, like terms may be left uncollected), 'expanded-simplified' (and each power
 *     once, else format "Nearly: collect the like terms."), 'factorised' (a product with a bracket that multiplies out to the
 *     target; brackets in either order), 'fully-factorised' (as factorised, and what is outside the brackets is the
 *     highest common factor, number and x, with a positive number, with nothing common left inside, else format with
 *     formatWhy, led by "Take out a positive factor." where the sign is the fault).
 *   MaffsExpr.tex(parsed) -> the read-back's TeX, built from the parsed tree, highest power first.
 *
 * The read-back is built from the parsed tree, never from the raw text. Self-tests: scripts/test-expr-input.py (CI).
 */
(function (root) {
  'use strict';

  var MAXDEG = 3, MAXNUM = 999999;
  var WHY = {
    decimal: 'Use whole numbers only, with no decimal point.',
    divide: "Division and fractions aren't used here.",
    bracketShape: 'Use round brackets ( ).',
    equals: 'Leave out the = sign: type just the expression.',
    open: "A bracket isn't closed.",
    closeStray: 'There is a ) with no ( before it.',
    empty: 'There is nothing inside the brackets.',
    power: "Powers above x³ aren't used here.",
    bigNum: 'That number is too big.',
    numFirst: 'Put the number before the letter, like 2x.',
    powerNum: 'Type a whole number after ^, like x^2.',
    powerTwice: 'Use brackets for a power of a power.',
    nothing: 'Type your answer.'
  };
  function letterWhy(v) { return 'Use ' + v + ' as the letter.'; }
  function missingAfter(sym) { return 'Something is missing after the ' + sym + '.'; }
  function missingBefore(sym) { return 'Something is missing before the ' + sym + '.'; }

  /* ---------- polynomials: ascending arrays p[k] = the coefficient of x^k, length MAXDEG + 1 ---------- */
  function zero() { return [0, 0, 0, 0]; }
  function pAdd(a, b) { return a.map(function (c, i) { return c + b[i]; }); }
  function pNeg(a) { return a.map(function (c) { return -c; }); }
  function pMul(a, b) {
    var r = zero();
    for (var i = 0; i < a.length; i++) {
      if (!a[i]) continue;
      for (var j = 0; j < b.length; j++) {
        if (!b[j]) continue;
        if (i + j > MAXDEG) throw { why: WHY.power };
        r[i + j] += a[i] * b[j];
      }
    }
    return r;
  }
  function pDeg(a) { for (var i = a.length - 1; i >= 0; i--) if (a[i]) return i; return -1; }
  function pTerms(a) { return a.filter(function (c) { return c !== 0; }).length; }
  function pConst(a) { return pDeg(a) <= 0; }
  function same(a, b) { for (var i = 0; i < a.length; i++) if (a[i] !== b[i]) return false; return true; }
  function toHigh(a) { return a.slice().reverse(); }                                  // ascending -> [x³, x², x, 1]
  function fromHigh(h) {                                                              // any length up to 4, highest first
    var out = zero(), n = h.length;
    for (var i = 0; i < n; i++) out[n - 1 - i] = h[i];
    return out;
  }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }

  /* ---------- reading the text ---------- */
  function tokenise(text, v) {
    var s = String(text == null ? '' : text)
      .replace(/[−–—‒]/g, '-').replace(/[×·∙⋅]/g, '*')
      .replace(/²/g, '^2').replace(/³/g, '^3').replace(/\s+/g, '');
    var toks = [], i = 0, c;
    while (i < s.length) {
      c = s.charAt(i);
      if (/[0-9]/.test(c)) {
        var j = i;
        while (j < s.length && /[0-9]/.test(s.charAt(j))) j++;
        if (j < s.length && /[.,]/.test(s.charAt(j))) return { why: WHY.decimal };
        if (j - i > 6 || parseInt(s.slice(i, j), 10) > MAXNUM) return { why: WHY.bigNum };
        toks.push({ t: 'n', v: parseInt(s.slice(i, j), 10) });
        i = j; continue;
      }
      if (c === v) { toks.push({ t: 'v' }); i++; continue; }
      if (/[.,]/.test(c)) return { why: WHY.decimal };
      if (c === '/' || c === '÷') return { why: WHY.divide };
      if (/[A-Za-z]/.test(c)) return { why: letterWhy(v) };
      if (c === '[' || c === ']' || c === '{' || c === '}') return { why: WHY.bracketShape };
      if (c === '=') return { why: WHY.equals };
      if (c === '+' || c === '-' || c === '*' || c === '(' || c === ')' || c === '^') { toks.push({ t: c }); i++; continue; }
      return { why: 'The ' + c + ' symbol is not used here.' };
    }
    return { toks: toks };
  }

  // Grammar: sum := ['-'] term (('+' | '-') ['-'] term)*; term := factor (['*'] factor)*; factor := atom ['^' n]; atom := n | v | '(' sum ')'.
  function parseTree(toks) {
    var p = 0;
    function peek() { return toks[p]; }
    function fail(why) { throw { why: why }; }
    function startsAtom(t) { return t && (t.t === 'n' || t.t === 'v' || t.t === '('); }
    function sum(depth) {
      var items = [];
      for (;;) {
        var neg = false;
        if (items.length === 0 && peek() && peek().t === '+') fail(missingBefore('+'));
        while (peek() && peek().t === '-') { neg = !neg; p++; }
        var t = peek(), prev = toks[p - 1];
        if (!startsAtom(t)) {
          if (prev && (prev.t === '+' || prev.t === '-')) fail(missingAfter(prev.t));
          if (t && t.t === ')' && !prev) fail(WHY.closeStray);
          if (t && t.t === '*') fail(missingBefore('\u00d7'));
          if (t && (t.t === '+' || t.t === '^')) fail(missingBefore(t.t));
          fail(WHY.open);
        }
        items.push({ neg: neg, node: term(depth) });
        t = peek();
        if (t && (t.t === '+' || t.t === '-')) { if (t.t === '+') p++; continue; }
        break;
      }
      return { k: 'sum', items: items };
    }
    function term(depth) {
      var fs = [factor(depth)];
      for (;;) {
        var t = peek();
        if (t && t.t === '*') {
          p++;
          if (!startsAtom(peek())) fail(missingAfter('\u00d7'));
          fs.push(factor(depth));
        } else if (startsAtom(t)) {
          if (t.t === 'n') fail(WHY.numFirst);                       // 2x, never x2 or (x+1)2
          fs.push(factor(depth));
        } else break;
      }
      return fs.length === 1 ? fs[0] : { k: 'prod', items: fs };
    }
    function factor(depth) {
      var a = atom(depth), t = peek();
      if (t && t.t === '^') {
        p++;
        var e = peek();
        if (!e || e.t !== 'n') fail(WHY.powerNum);
        p++;
        if (e.v > MAXDEG) fail(WHY.power);
        if (peek() && peek().t === '^') fail(WHY.powerTwice);
        return { k: 'pow', base: a, e: e.v };
      }
      return a;
    }
    function atom(depth) {
      var t = peek();
      if (!t) fail(missingAfter('×'));
      if (t.t === 'n') { p++; return { k: 'n', v: t.v }; }
      if (t.t === 'v') { p++; return { k: 'x' }; }
      if (t.t === '(') {
        p++;
        if (peek() && peek().t === ')') fail(WHY.empty);
        var inner = sum(depth + 1);
        if (!peek() || peek().t !== ')') fail(WHY.open);
        p++;
        return { k: 'grp', node: inner };
      }
      fail(missingAfter('×'));
    }
    var tree = sum(0);
    if (p < toks.length) fail(toks[p].t === ')' ? WHY.closeStray : WHY.open);
    return tree;
  }

  function ev(n) {
    switch (n.k) {
      case 'n': return [n.v, 0, 0, 0];
      case 'x': return [0, 1, 0, 0];
      case 'grp': return ev(n.node);
      case 'sum': return n.items.reduce(function (acc, it) { var q = ev(it.node); return pAdd(acc, it.neg ? pNeg(q) : q); }, zero());
      case 'prod': return n.items.reduce(function (acc, m) { return pMul(acc, ev(m)); }, [1, 0, 0, 0]);
      case 'pow': { var r = [1, 0, 0, 0], b = ev(n.base); for (var i = 0; i < n.e; i++) r = pMul(r, b); return r; }
    }
    return zero();
  }
  function hasBrackets(n) {
    if (n.k === 'grp') return true;
    if (n.k === 'sum') return n.items.some(function (it) { return hasBrackets(it.node); });
    if (n.k === 'prod') return n.items.some(hasBrackets);
    if (n.k === 'pow') return hasBrackets(n.base);
    return false;
  }
  // The product as typed: only when the answer is one term (a sum of two or more terms has no factors).
  function factorsOf(tree) {
    if (tree.items.length !== 1) return null;
    var it = tree.items[0], node = it.node, ms = node.k === 'prod' ? node.items : [node], n = it.neg ? -1 : 1, polys = [];
    ms.forEach(function (m) {
      var q = ev(m);
      if (pConst(q) && !(m.k === 'x')) n *= q[0];
      else polys.push({ poly: q, bracket: m.k === 'grp' || (m.k === 'pow' && m.base.k === 'grp') });
    });
    return { n: n, polys: polys };
  }

  function parse(text, variable) {
    var v = variable || 'x', tk = tokenise(text, v);
    if (tk.why) return { ok: false, why: tk.why };
    if (!tk.toks.length) return { ok: false, why: WHY.nothing, empty: true };
    try {
      var tree = parseTree(tk.toks), poly = ev(tree);
      return {
        ok: true, tree: tree, variable: v, poly: toHigh(poly), factors: factorsOf(tree), brackets: hasBrackets(tree),
        terms: tree.items.length > 1 ? tree.items.map(function (it) { return it.neg ? pNeg(ev(it.node)) : ev(it.node); }).map(toHigh) : null
      };
    } catch (e) {
      if (e && e.why) return { ok: false, why: e.why };
      throw e;
    }
  }

  /* ---------- marking ---------- */
  var FORM_WHY = {
    brackets: 'That has the right value, but the brackets are still there. Multiply them out.',
    notFactorised: "That multiplies out correctly, but it isn't factorised. Write it with brackets multiplied together."
  };
  var DEFAULT_FORMAT_WHY = "That multiplies out correctly, but it isn't fully factorised yet. Take out the biggest factor you can, so nothing is left to share inside the bracket.";

  function isFactorised(parsed) {
    var f = parsed.factors;
    if (!f || !parsed.brackets) return false;
    var count = f.polys.length + (Math.abs(f.n) !== 1 ? 1 : 0);
    return count >= 2 && f.polys.some(function (q) { return q.bracket; });
  }
  // What is outside the brackets, and what is left inside, of a product as typed.
  function split(parsed) {
    var f = parsed.factors, coef = f.n, deg = 0, inside = [1, 0, 0, 0];
    f.polys.forEach(function (q) {
      var a = q.poly;
      if (pTerms(a) <= 1) { var d = pDeg(a); coef *= a[d]; deg += d; }
      else inside = pMul(inside, a);
    });
    return { coef: coef, deg: deg, inside: inside };
  }
  function hcf(target) {                                                              // number (positive) and power of x
    var g = 0, low = MAXDEG + 1;
    for (var i = 0; i <= MAXDEG; i++) if (target[i]) { g = gcd(g, target[i]); low = Math.min(low, i); }
    return { g: g || 1, deg: low > MAXDEG ? 0 : low };
  }
  function uncollected(parsed) {
    if (!parsed.terms) return false;
    var seen = {};
    for (var i = 0; i < parsed.terms.length; i++) {
      var d = pDeg(fromHigh(parsed.terms[i]));
      if (seen[d]) return true;
      seen[d] = true;
    }
    return false;
  }

  function mark(parsed, o) {
    o = o || {};
    if (!parsed || !parsed.ok) return { kind: 'none', why: parsed && parsed.why ? parsed.why : WHY.nothing };
    var target = fromHigh(o.target || []), have = fromHigh(parsed.poly.slice(0)), form = o.form || 'expanded';
    // parsed.poly is already [x³..1]; fromHigh of a 4-array is its reverse, which is the ascending form.
    if (!same(have, target)) {
      var slips = o.slips || [];
      for (var i = 0; i < slips.length; i++) if (same(fromHigh(slips[i].poly), have)) return { kind: 'slip', why: slips[i].why };
      return { kind: 'wrong', why: o.generic || '' };
    }
    if (form === 'expanded') {
      return parsed.brackets ? { kind: 'format', why: FORM_WHY.brackets } : { kind: 'right', why: '' };
    }
    if (form === 'expanded-simplified') {
      if (parsed.brackets) return { kind: 'format', why: FORM_WHY.brackets };
      if (uncollected(parsed)) return { kind: 'format', why: 'Nearly: collect the like terms.' };
      return { kind: 'right', why: '' };
    }
    if (form === 'factorised') {
      return isFactorised(parsed) ? { kind: 'right', why: '' } : { kind: 'format', why: FORM_WHY.notFactorised };
    }
    if (form === 'fully-factorised') {
      var h = hcf(target), why = o.formatWhy || DEFAULT_FORMAT_WHY, trivial = h.g === 1 && h.deg === 0;
      // A product with a bracket in it is a (partial) factorisation even as 1(6x + 18): the factor to take out is what is missing.
      var product = parsed.factors && parsed.brackets && parsed.factors.polys.some(function (q) { return q.bracket; });
      if (trivial ? !isFactorised(parsed) : !product) return { kind: 'format', why: FORM_WHY.notFactorised };
      var s = split(parsed);
      var insideOk = pTerms(s.inside) <= 1 ? false : (function () {
        var g = 0, low = MAXDEG + 1;
        for (var k = 0; k <= MAXDEG; k++) if (s.inside[k]) { g = gcd(g, s.inside[k]); low = Math.min(low, k); }
        return g === 1 && low === 0;                                                  // nothing common left inside
      })();
      // A target that is a monomial (nothing to bracket) cannot be fully factorised into a bracket: any product is fine.
      if (pTerms(target) <= 1) return { kind: 'right', why: '' };
      if (s.coef === h.g && s.deg === h.deg && insideOk) return { kind: 'right', why: '' };
      return { kind: 'format', why: (s.coef < 0 ? 'Take out a positive factor. ' : '') + why };
    }
    return { kind: 'right', why: '' };
  }

  /* ---------- the read-back (TeX built from the tree) ---------- */
  function degOf(node) { return pDeg(ev(node)); }
  function build(n, mode) {
    var T = mode === 'tex';
    switch (n.k) {
      case 'n': return String(n.v);
      case 'x': return 'x';
      case 'grp': return '(' + build(n.node, mode) + ')';
      case 'pow': return build(n.base, mode) + (T ? '^{' + n.e + '}' : (n.e === 2 ? '²' : n.e === 3 ? '³' : '^' + n.e));
      case 'prod': {
        var out = '';
        n.items.forEach(function (m, i) {
          var s = build(m, mode);
          if (i > 0) {
            var left = n.items[i - 1], needs = m.k === 'n' || (m.k !== 'grp' && left.k !== 'n' && left.k !== 'grp');
            out += needs ? (T ? ' \\times ' : ' × ') : '';
          }
          out += s;
        });
        return out;
      }
      case 'sum': {
        var items = n.items.map(function (it, i) { return { it: it, i: i, d: degOf(it.node) }; });
        items.sort(function (a, b) { return b.d - a.d || a.i - b.i; });
        return items.map(function (x, i) {
          var body = build(x.it.node, mode);
          return i === 0 ? (x.it.neg ? '-' : '') + body : (x.it.neg ? ' - ' : ' + ') + body;
        }).join('');
      }
    }
    return '';
  }
  function tex(parsed) { return parsed && parsed.ok ? build(parsed.tree, 'tex') : ''; }
  function plain(parsed) { return parsed && parsed.ok ? build(parsed.tree, 'text') : ''; }

  /* ---------- the box ---------- */
  var CSS = [
    '.mex{display:flex;flex-direction:column;gap:.35rem;width:100%}',
    '.mex-label{font-size:.82rem;font-weight:700;color:var(--muted)}',
    '.mex-row{display:flex;gap:.4rem;align-items:stretch}',
    '.mex-row .mex-in{flex:1 1 auto;min-width:0;width:auto}',
    '.mex-go{flex:none;min-width:5rem;min-height:48px;padding:.4rem .8rem;border-radius:9px;border:2px solid var(--accent);background:var(--accent);color:var(--on-accent);font:inherit;font-size:1rem;font-weight:700;cursor:pointer}',
    '.mex-go:disabled{opacity:.45;cursor:default}',
    '@media (max-height:620px){.mex-label{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}',
    '.mex-in{width:100%;min-height:48px;padding:.4rem .7rem;font:inherit;font-family:var(--font-num);font-size:1.2rem;font-weight:700;border:2px solid var(--border);border-radius:9px;background:var(--surface-alt);color:var(--text)}',
    '.mex-in:focus{outline:3px solid var(--accent);outline-offset:1px}',
    '.mex-in.maffs-keypad-selected{border-color:var(--text);outline-color:var(--text)}',
    '.mex-in:disabled{opacity:.7}',
    '.mex-read{min-height:2.4rem;display:flex;align-items:center;padding:.2rem .6rem;border-left:3px solid var(--border);border-radius:0 8px 8px 0;background:var(--surface);font-size:1.1rem;color:var(--text);overflow-x:auto}',
    '.mex-read.hint{color:var(--muted);font-size:.88rem}',
    '.mex-read.bad{font-size:.92rem;font-weight:600;border-left-color:var(--hint,var(--accent));color:var(--text)}',
    '.mex-read .katex{font-size:1.15em}',
    '.mex-keys{margin-top:.1rem}',
    '.mex-qkeys{display:flex;gap:.4rem}',
    '.mex-qk{flex:1 1 0;min-width:44px;min-height:44px;padding:.2rem .5rem;font:inherit;font-family:var(--font-num);font-size:1.1rem;font-weight:700;cursor:pointer}',
    '.mex-qk:focus-visible{outline:3px solid var(--accent);outline-offset:1px}',
    '@media (pointer:coarse){.mex-qkeys{display:none}}',
    '.mex-tip{font-size:.88rem;color:var(--muted)}',
    '.mex-tip[hidden]{display:none}',
    '.mex.off .mex-qkeys{pointer-events:none;opacity:.5}',
    '.mex.off .mex-keys{pointer-events:none;opacity:.5}'
  ].join('\n');
  var cssDone = false;
  function addCss() {
    if (cssDone || typeof document === 'undefined') return;
    cssDone = true;
    var st = document.createElement('style');
    st.setAttribute('data-maffs-expr', '');
    st.textContent = CSS;
    document.head.appendChild(st);
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var seq = 0;
  // [face, what it types, spoken name]. The power key is labelled as a Casio's: x with a small box for the exponent; it
  // types ^ and leaves the cursor there. No plain letter key: a keyboard types it (contract BRACKET-INTRO-KEYS).
  function QKEYS(v) {
    return [[v + '\u00b2', v + '\u00b2', v + ' squared'], [v + '<sup class="maffs-casio-box" aria-hidden="true"></sup>', '^', 'Power'],
      ['(', '(', 'Open bracket'], [')', ')', 'Close bracket']].map(function (k) {
      return '<button class="mex-qk maffs-casio" type="button" data-type="' + k[1] + '" aria-label="' + k[2] + '">' + k[0] + '</button>';
    }).join('');
  }

  function mount(host, opts) {
    opts = opts || {};
    addCss();
    var v = opts.variable || 'x', id = 'mex' + (++seq);
    host.innerHTML = '<div class="mex"><label class="mex-label" for="' + id + '">' + esc(opts.label || 'Your answer') + '</label>' +
      '<div class="mex-row"><input class="mex-in" id="' + id + '" type="text" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" maxlength="40" aria-describedby="' + id + 'r">' +
      (opts.button ? '<button class="mex-go" type="button"' + (opts.button.id ? ' id="' + esc(opts.button.id) + '"' : '') + ' disabled>' + esc(opts.button.label || 'Check') + '</button>' : '') + '</div>' +
      '<div class="mex-read hint" id="' + id + 'r" aria-live="polite"></div>' +
      '<div class="mex-tip" id="' + id + 't" hidden></div>' +
      (opts.keypad ? '<div class="mex-qkeys" role="group" aria-label="Keys for typing">' + QKEYS(v) + '</div><div class="mex-keys"></div>' : '') + '</div>';
    var wrap = host.firstChild, input = wrap.querySelector('input'), go = wrap.querySelector('.mex-go'), read = wrap.querySelector('.mex-read'), keysEl = wrap.querySelector('.mex-keys');
    var tip = wrap.querySelector('.mex-tip'), qkeys = wrap.querySelector('.mex-qkeys');
    // The key row: a key types its text at the cursor (the selection is replaced), the cursor lands after it, the focus stays in the box.
    if (qkeys) {
      qkeys.addEventListener('mousedown', function (e) { if (e.target.closest('.mex-qk')) e.preventDefault(); });
      qkeys.addEventListener('click', function (e) {
        var b = e.target.closest('.mex-qk');
        if (!b || input.disabled) return;
        var t = b.getAttribute('data-type'), a = input.selectionStart, z = input.selectionEnd;
        if (a == null) a = z = input.value.length;
        var next = input.value.slice(0, a) + t + input.value.slice(z);
        if (next.length > input.maxLength) return;
        input.value = next;
        input.focus();
        input.setSelectionRange(a + t.length, a + t.length);
        input.dispatchEvent(new Event('input', { bubbles: true }));
      });
    }
    var keypad = null;
    if (keysEl && window.MaffsKeypad) {
      keypad = MaffsKeypad.mount(keysEl, { targets: [input], keys: { minus: true, algebra: true }, maxLength: 40, keepInView: wrap, plain: null });
    }
    function refresh() {
      var parsed = parse(input.value, v);
      if (parsed.ok) {
        read.className = 'mex-read';
        var t = tex(parsed);
        if (root.katex) {
          try { read.innerHTML = root.katex.renderToString(t, { throwOnError: false }); }
          catch (e) { read.textContent = plain(parsed); }
        } else read.textContent = plain(parsed);
        read.setAttribute('aria-label', 'Read back: ' + plain(parsed));
      } else if (parsed.empty) {
        read.className = 'mex-read hint';
        read.textContent = 'What you type shows here, as it will be read.';
        read.removeAttribute('aria-label');
      } else {
        read.className = 'mex-read bad';
        read.textContent = parsed.why;
        read.removeAttribute('aria-label');
      }
      if (go) go.disabled = !parsed.ok || input.disabled;
      return parsed;
    }
    if (go) go.addEventListener('click', function () { if (opts.onSubmit) opts.onSubmit(parse(input.value, v)); });
    input.addEventListener('input', function () { var p = refresh(); if (opts.onChange) opts.onChange(p); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && opts.onSubmit) { e.preventDefault(); opts.onSubmit(parse(input.value, v)); }
    });
    refresh();
    return {
      input: input, read: read, keypad: keypad, button: go, tip: tip, keys: qkeys,
      setTarget: function (poly, form) {
        var deg = 0;
        if (poly) for (var i = 0; i < poly.length; i++) if (poly[i]) { deg = poly.length - 1 - i; break; }
        var show = deg >= 2 && form !== 'factorised' && form !== 'fully-factorised';
        tip.hidden = !show;
        tip.textContent = show ? 'For ' + v + ' squared, press ' + v + '² or type ' + v + '^2.' : '';
      },
      value: function () { return input.value; },
      parse: function () { return parse(input.value, v); },
      clear: function () { input.value = ''; refresh(); if (opts.onChange) opts.onChange(parse('', v)); },
      focus: function () { if (!(keypad && keypad.enabled())) input.focus(); else if (keypad) keypad.select(0); },
      disable: function () { input.disabled = true; wrap.classList.add('off'); refresh(); },
      enable: function () { input.disabled = false; wrap.classList.remove('off'); refresh(); }
    };
  }

  root.MaffsExpr = { mount: mount, parse: parse, mark: mark, tex: tex, plain: plain, WHY: WHY, FORM_WHY: FORM_WHY, fromHigh: fromHigh };
})(typeof window !== 'undefined' ? window : globalThis);
