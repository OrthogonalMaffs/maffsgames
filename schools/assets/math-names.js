/* MaffsMathNames: a spoken name for every control that holds maths (MATH-NAMES, 27 Dec 2026).

   WHY. KaTeX draws a formula twice: the visible copy (aria-hidden) and MathML for screen readers. Chromium does not
   read MathML into the NAME of a button, so a button holding only maths is announced as "button", and one holding
   "Option x²" as "Option". This file writes an aria-label from that MathML. Nothing on screen changes, and KaTeX stays
   on its default output (canon 7.6.3 (d)).

   HOW. A page only loads it: <script src="/schools/assets/math-names.js"></script>. One MutationObserver names every
   button, [role=button], [role=option] and [role=radio] holding .katex, including controls made or redrawn later.
   A control with an aria-label or aria-labelledby of its own is left alone. Maths it cannot read gives NO label (the
   MathML stays, as before) and one console warning: never a guess.

   READINGS. Digits and letters as written; ^2 "squared", ^3 "cubed", otherwise "to the power"; "over"; "the square
   root of". A part that is more than one number or letter is closed: "end power", "end root", "end sub", and a
   fraction with such a part is opened as well, "the fraction ... over ... end fraction", so no two expressions read
   alike. Verified by scripts/check-math-names.py (a table of readings, in Chromium, in CI). */
(function () {
  'use strict';

  var CONTROLS = 'button,[role="button"],[role="option"],[role="radio"]';
  var MARK = 'data-math-name';     // the label this file wrote, so it never overwrites a page's own

  var SYMBOLS = {
    '+': 'plus', '−': 'minus', '-': 'minus', '×': 'times', '⋅': 'dot', '·': 'dot', '÷': 'divided by', '/': 'slash',
    '±': 'plus or minus', '∓': 'minus or plus', '=': 'equals', '≠': 'is not equal to', '≈': 'is approximately',
    '≡': 'is identical to', '<': 'is less than', '>': 'is greater than', '≤': 'is less than or equal to',
    '≥': 'is greater than or equal to', '∝': 'is proportional to', '(': 'open bracket', ')': 'close bracket',
    '[': 'open square bracket', ']': 'close square bracket', '{': 'open curly bracket', '}': 'close curly bracket',
    ',': ',', '.': 'point', ':': 'colon', ';': 'semicolon', '!': 'factorial', '%': 'percent', '°': 'degrees',
    '∘': 'composed with', '′': 'prime', '″': 'double prime', '∣': 'vertical bar', '|': 'vertical bar',
    '∥': 'is parallel to', '⊥': 'is perpendicular to', '∠': 'angle', '△': 'triangle', '→': 'to', '⟶': 'to',
    '⇒': 'implies', '⟹': 'implies', '⇔': 'if and only if', '⟺': 'if and only if', '↦': 'maps to', '∞': 'infinity',
    '∴': 'therefore', '∈': 'is in', '∉': 'is not in', '∪': 'union', '∩': 'intersection', '∅': 'the empty set',
    '¬': 'not', '∧': 'and', '∨': 'or', '⊕': 'exclusive or', '…': 'dot dot dot', '⋯': 'dot dot dot', '∼': 'tilde',
    '~': 'tilde', '*': 'star', '∫': 'the integral', '∑': 'the sum', '∂': 'partial d', '∇': 'del', '?': 'question mark',
    '£': 'pounds', '$': 'dollars', '□': 'box', '✓': 'tick'
  };
  var LETTERS = {
    'α': 'alpha', 'β': 'beta', 'γ': 'gamma', 'δ': 'delta', 'ε': 'epsilon', 'ϵ': 'epsilon', 'θ': 'theta', 'λ': 'lambda',
    'μ': 'mu', 'π': 'pi', 'ρ': 'rho', 'σ': 'sigma', 'τ': 'tau', 'φ': 'phi', 'ϕ': 'phi', 'χ': 'chi', 'ψ': 'psi',
    'ω': 'omega', 'ν': 'nu', 'η': 'eta', 'κ': 'kappa', 'Δ': 'capital delta', 'Σ': 'capital sigma',
    'Φ': 'capital phi', 'Ω': 'capital omega', 'Γ': 'capital gamma', 'Λ': 'capital lambda', 'Π': 'capital pi',
    'Θ': 'capital theta'
  };
  // Marks drawn over or under their base.
  var ACCENTS = { '‾': 'bar', 'ˉ': 'bar', '¯': 'bar', '^': 'hat', 'ˆ': 'hat', '→': 'vector', '⃗': 'vector',
    '.': 'dot above', '˙': 'dot above', '~': 'tilde', '˜': 'tilde' };

  function Unreadable(what) { this.what = what; }

  function kids(el) { return Array.prototype.slice.call(el.children); }

  // A wrapper with one child is that child.
  function core(el) {
    while (/^(mrow|mstyle|mpadded|semantics)$/.test(el.localName)) {
      var k = kids(el).filter(function (c) { return !/^(annotation|mspace|mphantom)$/.test(c.localName); });
      if (k.length !== 1) break;
      el = k[0];
    }
    return el;
  }

  // One number or one letter: it needs no closing words.
  function atom(el) { return /^(mn|mi)$/.test(core(el).localName); }

  function symbol(text) {
    if (Object.prototype.hasOwnProperty.call(SYMBOLS, text)) return SYMBOLS[text];
    if (Object.prototype.hasOwnProperty.call(LETTERS, text)) return LETTERS[text];
    if (/^[A-Za-z0-9]+$/.test(text)) return text;       // an operator name KaTeX spells out (lim, mod)
    throw new Unreadable(text);
  }

  // Sums, products, integrals and limits: the operator, then what its limits say.
  var BIG = { '∫': 'the integral', '∑': 'the sum', '∏': 'the product' };
  function big(el) {
    var c = kids(el), op = core(c[0]).textContent.trim();
    if (op === 'lim' && c.length === 2) return 'the limit as ' + read(c[1]) + ' of';
    if (!BIG[op]) return null;
    var under = el.localName !== 'msup' && el.localName !== 'mover';
    if (c.length === 3) return BIG[op] + ' from ' + read(c[1]) + ' to ' + read(c[2]) + ' of';
    if (under) return BIG[op] + ' over ' + read(c[1]) + ' of';
    throw new Unreadable('an upper limit alone on ' + op);
  }

  // A matrix or vector between its brackets; a table with no brackets (aligned working, cases) is not read.
  function matrix(table, bars) {
    var rows = kids(table).map(function (tr) {
      return kids(tr).map(function (td) { return row(kids(td)); });
    });
    var wide = rows[0].length, said;
    if (wide === 1) said = 'column vector, ' + rows.map(function (r) { return r[0]; }).join(', ') + ', end vector';
    else if (rows.length === 1) said = 'row vector, ' + rows[0].join(', ') + ', end vector';
    else said = rows.length + ' by ' + wide + ' matrix, ' +
      rows.map(function (r, i) { return 'row ' + (i + 1) + ', ' + r.join(', '); }).join(', ') + ', end matrix';
    return (bars ? 'the determinant of the ' : '') + said;
  }

  var FENCES = { '()': false, '[]': false, '||': true, '∣∣': true };
  function fenced(els, i) {
    var a = els[i], t = els[i + 1], b = els[i + 2];
    if (!b || a.localName !== 'mo' || b.localName !== 'mo') return null;
    var mid = core(t);
    if (mid.localName === 'mfrac' && /^0(px)?$/.test(mid.getAttribute('linethickness') || '') && a.textContent === '(')
      return read(mid.children[0]) + ' choose ' + read(mid.children[1]);
    if (mid.localName !== 'mtable') return null;
    var pair = a.textContent + b.textContent;
    return Object.prototype.hasOwnProperty.call(FENCES, pair) ? matrix(core(t), FENCES[pair]) : null;
  }

  // KaTeX writes 10^15 as the number 1 followed by "0 to the power 15": the digits are one number again.
  function split(els, i) {
    var a = els[i], b = els[i + 1];
    if (!b || a.localName !== 'mn' || !/^(msup|msub|msubsup)$/.test(b.localName) || b.children[0].localName !== 'mn') return null;
    var said = read(b);
    return a.textContent.trim() + said;
  }

  // A row of siblings. A whole number straight before a number-over-number fraction is a mixed number.
  function row(els) {
    var out = [], prev = null;
    for (var i = 0; i < els.length; i++) {
      var whole = fenced(els, i), c = els[i];
      var digits = whole === null ? split(els, i) : null;
      var said = whole !== null ? whole : digits !== null ? digits : read(c);
      if (whole !== null) i += 2;
      if (digits !== null) c = els[++i];
      if (!said) continue;
      var now = core(c);
      if (prev && prev.localName === 'mn' && now.localName === 'mfrac' &&
          kids(now).every(function (p) { return core(p).localName === 'mn'; })) out.push('and');
      out.push(said);
      prev = now;
    }
    return out.join(' ');
  }

  function power(base, exp) {
    var e = core(exp), text = e.textContent.trim();
    if (text === '∘') return base + ' degrees';
    if (text === '′' || text === '″' || text === '′′') return base + ' ' + SYMBOLS[text];
    if (e.localName === 'mn' && text === '2') return base + ' squared';
    if (e.localName === 'mn' && text === '3') return base + ' cubed';
    return base + ' to the power ' + read(exp) + (atom(exp) ? '' : ' end power');
  }

  function under(base, sub) { return base + ' sub ' + read(sub) + (atom(sub) ? '' : ' end sub'); }

  function read(el) {
    var tag = el.localName, c = kids(el), text = el.textContent.replace(/[⁡-⁤​]/g, '').trim();
    switch (tag) {
      case 'math': case 'mrow': case 'mstyle': case 'mpadded': case 'semantics': return row(c);
      case 'annotation': case 'mspace': case 'mphantom': return '';
      case 'mn': return text;
      case 'mtext': return text;
      case 'mi': return !text ? '' : (LETTERS[text] || (/^[A-Za-z]+$/.test(text) ? text : symbol(text)));
      case 'mo': return !text ? '' : symbol(text);
      case 'munderover': case 'munder':
        var op = big(el);
        if (op === null) throw new Unreadable('<' + tag + '> on ' + c[0].textContent);
        return op;
      case 'msup':
        if (big(el) !== null) return big(el);
        return power(read(c[0]), c[1]);
      case 'msub':
        if (big(el) !== null) return big(el);
        if (c[0].textContent.replace(/[\u2061-\u2064\u200b]/g, '').trim() === 'log') return 'log base ' + read(c[1]) + (atom(c[1]) ? ' of' : ' end base of');
        return under(read(c[0]), c[1]);
      case 'msubsup':
        if (big(el) !== null) return big(el);
        if (core(c[0]).textContent === ']') return read(c[0]) + ' from ' + read(c[1]) + ' to ' + read(c[2]);
        return power(under(read(c[0]), c[1]), c[2]);
      case 'mfrac':
        if (el.getAttribute('linethickness') === '0px' || el.getAttribute('linethickness') === '0') throw new Unreadable('a stack with no line');
        var plain = atom(c[0]) && atom(c[1]);
        return (plain ? '' : 'the fraction ') + read(c[0]) + ' over ' + read(c[1]) + (plain ? '' : ' end fraction');
      case 'msqrt':
        var one = c.length === 1 && atom(c[0]);
        return 'the square root of ' + row(c) + (one ? '' : ' end root');
      case 'mroot':
        var n = core(c[1]).textContent.trim();
        var which = n === '3' ? 'the cube root of ' : 'the root with index ' + read(c[1]) + ' of ';
        return which + read(c[0]) + (atom(c[0]) ? '' : ' end root');
      case 'mover':
        if (big(el) !== null) return big(el);
        var mark = ACCENTS[c[1].textContent.trim()];
        if (!mark) throw new Unreadable('a mark over ' + c[1].textContent);
        if (mark === 'vector') return 'vector ' + read(c[0]) + (atom(c[0]) ? '' : ' end vector');
        return atom(c[0]) ? read(c[0]) + ' ' + mark : 'the quantity ' + read(c[0]) + ' end quantity ' + mark;
      default:
        throw new Unreadable('<' + tag + '>');
    }
  }

  // The name a control would have if its maths were text: its own words and labels, in order.
  function walk(node, out, shown) {
    if (node.nodeType === 3) { if (node.nodeValue.trim()) out.push(node.nodeValue.trim()); return; }
    if (node.nodeType !== 1) return;
    if (node.classList.contains('katex')) {
      var math = node.querySelector('.katex-mathml math');
      if (!math) throw new Unreadable('KaTeX with no MathML');
      out.push(read(math));
      return;
    }
    if (node.getAttribute('aria-hidden') === 'true' || node.hidden || /^(SCRIPT|STYLE)$/.test(node.nodeName)) return;
    var style = window.getComputedStyle(node);
    if (style.display === 'none' || (shown && style.visibility === 'hidden')) return;
    var label = node.getAttribute('aria-label') || (node.nodeName === 'IMG' ? node.getAttribute('alt') : '');
    if (label) { out.push(label); return; }
    for (var i = 0; i < node.childNodes.length; i++) walk(node.childNodes[i], out, shown);
  }

  function nameOf(control) {
    var out = [], shown = window.getComputedStyle(control).visibility !== 'hidden';
    for (var i = 0; i < control.childNodes.length; i++) walk(control.childNodes[i], out, shown);
    return out.join(' ').replace(/\s+/g, ' ').replace(/ ,/g, ',').trim();
  }

  var warned = {};

  function name(control) {
    var mine = control.getAttribute(MARK), now = control.getAttribute('aria-label');
    if (control.hasAttribute('aria-labelledby') || (now !== null && now !== mine)) {
      control.removeAttribute(MARK);     // the page names this one itself
      return;
    }
    var said = '';
    if (control.querySelector('.katex')) {
      try { said = nameOf(control); }
      catch (e) {
        if (!(e instanceof Unreadable)) throw e;
        if (!warned[e.what]) { warned[e.what] = true; console.warn('MaffsMathNames: no spoken name, cannot read ' + e.what); }
      }
    }
    if (said) {
      if (said !== now) { control.setAttribute('aria-label', said); control.setAttribute(MARK, said); }
    } else if (mine !== null) {
      control.removeAttribute('aria-label');
      control.removeAttribute(MARK);
    }
  }

  // Every control a change touches: the one around it and any inside it.
  function touched(node, found) {
    var el = node.nodeType === 1 ? node : node.parentElement;
    if (!el) return;
    var around = el.closest(CONTROLS);
    if (around) found.add(around);
    if (node.nodeType === 1) Array.prototype.forEach.call(node.querySelectorAll(CONTROLS), function (c) { found.add(c); });
  }

  function start() {
    new MutationObserver(function (records) {
      var found = new Set();
      records.forEach(function (r) {
        var t = r.target.nodeType === 1 ? r.target : r.target.parentElement;
        var around = t && t.closest(CONTROLS);     // the changed node's own control; never the whole subtree
        if (around) found.add(around);
        Array.prototype.forEach.call(r.addedNodes, function (n) { touched(n, found); });
      });
      found.forEach(name);
    }).observe(document.documentElement, { childList: true, subtree: true, characterData: true,
      attributes: true, attributeFilter: ['class', 'style', 'hidden', 'aria-hidden'] });
    var all = new Set();
    touched(document.documentElement, all);
    all.forEach(name);
  }

  // The reading of one rendered .katex element ('' with a warning if it cannot be read): what the table test asks.
  window.MaffsMathNames = {
    read: function (katexEl) {
      var math = katexEl.querySelector('.katex-mathml math');
      try { return math ? read(math).replace(/\s+/g, ' ').replace(/ ,/g, ',').trim() : ''; }
      catch (e) { if (!(e instanceof Unreadable)) throw e; return ''; }
    }
  };
  start();
})();
