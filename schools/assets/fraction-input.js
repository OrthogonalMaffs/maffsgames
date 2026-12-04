/* MaffsFractionInput: the two-box typed fraction (numerator over denominator), one copy for any game that asks for a fraction
 * (contract POSSIBLY-MAYBE, Jon's amendment, 27 Oct 2026). Extracted as a NEW shared file from the numerator/denominator input in
 * The 6 P's page (the-6-ps/index.html, case 'fraction'). FRACTION-WHOLE adds optional whole and signed modes (4 Nov 2026).
 *
 *   var f = MaffsFractionInput.mount(host, { label: 'Your answer as a fraction' });
 *     host   an element to draw the two boxes into (its contents are replaced)
 *     f.inputs   [numeratorInput, denominatorInput]  (hand these to MaffsKeypad.mount as its targets)
 *     f.raw()    what was typed, as MaffsAnswer.fractionForm reads it: "3/8", "3/" never; '' when both are empty
 *     f.value()  { num, den } as whole numbers when both boxes hold digits and the denominator is not 0, else null
 *     f.filled() true when both boxes hold something
 *     f.clear()  empty both
 *     f.mark(state)  'right' | 'wrong' | '' puts a class on the boxes (never colour alone: the game also writes words)
 *     whole: true adds a whole-number box before the stack; inputs then starts with that box; value() includes whole.
 *     signed: true adds a sign button; '-' typed in any box toggles it. raw() uses -a/b or -w a/b.
 *     In signed value(), the sign belongs to whole when nonzero, otherwise to num (MaffsAnswer's key convention).
 *     The sign button always reads "±" (Y-SO-STEEP-BOXES, 3 Dec 2026), its name "Make negative" or "Make positive" and
 *     aria-pressed its state; a "−" stands before the fraction while it is negative (its place kept, so nothing moves).
 *     bottomOptional: true (Y-SO-STEEP-BOXES) lets a whole number be typed with the bottom box left empty: the top box's
 *     digits alone are that whole number (raw() "n", or "-n" signed; value() {num: n, den: 1}; filled() true), and the
 *     same as n over 1. A bottom box filled under an empty top is not filled. Without it, both boxes are needed, as before.
 *     It is for a fraction without a whole-number box: with whole: true it is ignored.
 *
 * A decimal point is never read (KEYPAD-BOXES, 4 Dec 2026): a "." or "," arriving in a box, typed, pasted or sent by the
 * keypad, is refused whole: the box keeps the value it had before, the sign is left alone, and DECIMAL_LINE shows under the
 * boxes (and is announced once, politely). The box is then HELD (KEYPAD-BOXES-HOLD): it takes no more digits, only
 * deletions, so the digits either side of the point never join (0 . 5 is never 05); while any box is held the line stays
 * and filled() is false. A held box is released when it is emptied (deleted down to nothing, the keypad's C, a script
 * writing '', clear(); one already empty by Backspace or Delete). The sign and the other boxes work as ever meanwhile.
 * Every box carries el.maffsFraction = { part, toggleSign }: part is 'whole', 'top' or 'bottom'; toggleSign is the sign
 * button's own action in signed mode, null otherwise. MaffsKeypad reads it (no "." key over fraction boxes, its minus
 * key calls toggleSign, its "typing here" tag kept off the fraction line); nothing else about the two files is shared.
 *
 * The boxes take digits only (a probability is never negative) and at most three of them. Enter in the numerator moves to the
 * denominator; Enter in the denominator fires the 'fraction-submit' event on host, which the game listens for.
 * Marking is not here: the game marks with MaffsAnswer (fraction() for the value, fractionForm() when lowest terms are asked).
 * Stdlib only, no hex colours: it takes its colours from the page's theme tokens.
 */
(function (root) {
  'use strict';

  var CSS = [
    '.mfi{display:inline-flex;flex-direction:column;align-items:center;gap:.2rem;vertical-align:middle}',
    '.mfi-in{width:4.2rem;height:44px;text-align:center;font:inherit;font-size:1.1rem;border:2px solid var(--border);border-radius:9px;background:var(--surface-alt);color:var(--text)}',
    '.mfi-in:focus{outline:3px solid var(--accent);outline-offset:1px}',
    '.mfi-in.maffs-keypad-selected{border-color:var(--text);outline-color:var(--text)}',
    '.mfi-bar{width:100%;height:2px;background:var(--text)}',
    '.mfi.right .mfi-in{border-color:var(--correct)}',
    '.mfi.wrong .mfi-in{border-color:var(--wrong)}',
    '@media (max-height:700px){.mfi-in{height:40px;width:3.8rem}.mfi{gap:.1rem}}',
    '.mfi.mfi-parts{flex-direction:row;gap:.4rem}',
    '.mfi-sign{cursor:pointer}',
    '.mfi-neg{width:.7rem;text-align:center;font-weight:700;font-size:1.2rem;color:var(--text)}',
    '.mfi-neg.off{visibility:hidden}',
    '@media (max-height:700px){.mfi.mfi-parts{gap:.2rem}}',
    '.mfi-msg{display:block;max-width:min(20rem,calc(100vw - 2rem));margin:.3rem auto 0;font-size:.85rem;line-height:1.35;font-weight:700;color:var(--text);text-align:center}',
    '.mfi-msg[hidden]{display:none}',
    '.mfi-live{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}'
  ].join('\n');

  function ensureCss() {
    if (document.getElementById('mfi-css')) return;
    var st = document.createElement('style');
    st.id = 'mfi-css'; st.textContent = CSS;
    document.head.appendChild(st);
  }

  function digits(v) { return String(v).replace(/[^0-9]/g, '').slice(0, 3); }
  var DECIMAL_LINE = 'Decimal points don\'t go in these boxes: type a fraction, top over bottom.';
  var POINT = /[.,]/;

  function mount(host, opts) {
    opts = opts || {};
    ensureCss();
    var VALUE = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value');
    host.textContent = '';
    var wrap = document.createElement('span');
    wrap.className = 'mfi'; wrap.setAttribute('role', 'group'); wrap.setAttribute('aria-label', opts.label || 'Your answer as a fraction');
    function box(label) {
      var el = document.createElement('input');
      el.type = 'text'; el.className = 'mfi-in'; el.setAttribute('inputmode', 'numeric');
      el.autocomplete = 'off'; el.spellcheck = false; el.setAttribute('maxlength', '3');
      el.setAttribute('aria-label', label);
      return el;
    }
    var top = box('Top of the fraction (numerator)'), bar = document.createElement('span'), bot = box('Bottom of the fraction (denominator)');
    bar.className = 'mfi-bar'; bar.setAttribute('aria-hidden', 'true');
    wrap.appendChild(top); wrap.appendChild(bar); wrap.appendChild(bot);
    var whole = opts.whole ? box('Whole number') : null, sign = null, minus = null, negative = false, bottomOptional = !!opts.bottomOptional && !opts.whole;
    function toggleSign() {
      negative = !negative;
      minus.classList.toggle('off', !negative);
      sign.setAttribute('aria-label', negative ? 'Make positive' : 'Make negative');
      sign.setAttribute('aria-pressed', String(negative));
    }
    if (whole || opts.signed) {
      var stack = wrap;
      wrap = document.createElement('span'); wrap.className = 'mfi mfi-parts';
      wrap.setAttribute('role', 'group'); wrap.setAttribute('aria-label', stack.getAttribute('aria-label'));
      stack.removeAttribute('role'); stack.removeAttribute('aria-label');
      if (opts.signed) {
        sign = document.createElement('button'); sign.type = 'button'; sign.className = 'mfi-in mfi-sign';
        sign.textContent = '±'; sign.setAttribute('aria-label', 'Make negative'); sign.setAttribute('aria-pressed', 'false');
        sign.addEventListener('click', toggleSign); wrap.appendChild(sign);
        minus = document.createElement('span'); minus.className = 'mfi-neg off'; minus.setAttribute('aria-hidden', 'true');
        minus.textContent = '−'; wrap.appendChild(minus);
      }
      if (whole) wrap.appendChild(whole);
      wrap.appendChild(stack);
    }
    host.appendChild(wrap);
    // The line for a refused decimal point: seen under the boxes, and said once by the live region (always in the page, so
    // a screen reader hears the text arrive; the seen line is not live, so it is not said twice).
    var msg = document.createElement('span'), live = document.createElement('span');
    msg.className = 'mfi-msg'; msg.hidden = true;
    live.className = 'mfi-live'; live.setAttribute('role', 'status'); live.setAttribute('aria-live', 'polite');
    host.appendChild(msg); host.appendChild(live);
    function said(t) { if (msg.textContent !== t) { msg.textContent = t; msg.hidden = !t; live.textContent = t; } }
    var inputs = [top, bot], holds = 0;   // holds: how many boxes are held after a refused point
    if (whole) inputs.unshift(whole);
    // Is a what is left of b after only deleting from it?
    function cutFrom(a, b) { for (var i = 0, j = 0; i < a.length; i++, j++) { j = b.indexOf(a.charAt(i), j); if (j < 0) return false; } return a.length < b.length; }
    inputs.forEach(function (el) {
      // good: the box's last value with no decimal point in it. A script's write (the keypad's, a page's) goes through this
      // setter and typing through the input event, so it is always the value the box held before a point arrived.
      // held: this box refused a point and takes only deletions until it is empty; kept is what it holds meanwhile.
      var good = '', held = false, kept = '';
      function put(v) { VALUE.set.call(el, v); good = v; }
      function release() { if (held) { held = false; holds--; if (!holds) said(''); } }
      Object.defineProperty(el, 'value', {
        configurable: true,
        get: function () { return VALUE.get.call(el); },
        set: function (v) { VALUE.set.call(el, v); v = VALUE.get.call(el); if (!POINT.test(v)) good = v; if (v === '') release(); }
      });
      el.maffsFraction = { part: el === top ? 'top' : el === bot ? 'bottom' : 'whole', toggleSign: opts.signed ? toggleSign : null };
      el.addEventListener('input', function () {
        if (POINT.test(el.value)) { put(good); kept = good; if (!held) { held = true; holds++; } said(DECIMAL_LINE); return; }
        if (sign && el.value.indexOf('-') !== -1) toggleSign();
        var typed = el.value, c = digits(typed);
        if (held && c !== '' && !cutFrom(c, kept)) c = kept;   // held: a deletion is taken, anything else is refused
        if (c !== typed) put(c);
        good = kept = c;
        if (typed === '') release();
      });
      // An empty held box has nothing to delete, and Backspace in it sends no input event: the key itself releases it.
      el.addEventListener('keydown', function (e) { if (held && el.value === '' && (e.key === 'Backspace' || e.key === 'Delete')) release(); });
      if (sign) el.addEventListener('keydown', function (e) { if (e.key === '-') { e.preventDefault(); toggleSign(); } });
    });
    if (whole) whole.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); try { top.focus({ preventScroll: true }); } catch (x) {} } });
    top.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); try { bot.focus({ preventScroll: true }); } catch (x) {} } });
    bot.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); host.dispatchEvent(new Event('fraction-submit', { bubbles: true })); } });
    var api = {
      inputs: inputs,
      raw: function () { var n = top.value.trim(), d = bot.value.trim(); return n === '' && d === '' ? '' : n + '/' + d; },
      filled: function () { return top.value.trim() !== '' && bot.value.trim() !== ''; },
      value: function () {
        var n = top.value.trim(), d = bot.value.trim();
        if (!/^\d+$/.test(n) || !/^\d+$/.test(d)) return null;
        n = parseInt(n, 10); d = parseInt(d, 10);
        return d === 0 ? null : { num: n, den: d };
      },
      clear: function () { top.value = ''; bot.value = ''; },
      mark: function (state) { wrap.classList.toggle('right', state === 'right'); wrap.classList.toggle('wrong', state === 'wrong'); }
    };
    // bottomOptional: the top box's digits alone are a whole number (the bottom box read as 1).
    function fracPart(n, d) { return n === '' && d === '' ? '' : bottomOptional && d === '' ? n : n + '/' + d; }
    if (bottomOptional) {
      api.raw = function () { return fracPart(top.value.trim(), bot.value.trim()); };
      api.filled = function () { return top.value.trim() !== ''; };
      var value2 = api.value;
      api.value = function () {
        var n = top.value.trim(), d = bot.value.trim();
        return d === '' && /^\d+$/.test(n) ? { num: parseInt(n, 10), den: 1 } : value2();
      };
    }
    if (whole || sign) {
      var clear = api.clear;
      api.raw = function () {
        var w = whole ? whole.value.trim() : '', n = top.value.trim(), d = bot.value.trim();
        var f = fracPart(n, d);
        var raw = w && f ? w + ' ' + f : w || f;
        return raw && negative ? '-' + raw : raw;
      };
      api.filled = function () { return (top.value.trim() !== '' && (bot.value.trim() !== '' || bottomOptional)) || !!(whole && whole.value.trim() !== '' && top.value.trim() === '' && bot.value.trim() === ''); };
      api.value = function () {
        var w = whole ? whole.value.trim() : '', n = top.value.trim(), d = bot.value.trim();
        if (w !== '' && !/^\d+$/.test(w)) return null;
        if (w !== '' && n === '' && d === '') { n = '0'; d = '1'; }
        if (bottomOptional && d === '' && n !== '') d = '1';
        if (!/^\d+$/.test(n) || !/^\d+$/.test(d) || Number(d) === 0) return null;
        var v = { num: Number(n), den: Number(d) };
        if (whole) v.whole = Number(w);
        if (negative) { if (v.whole) v.whole = -v.whole; else v.num = -v.num; }
        return v;
      };
      api.clear = function () { clear(); if (whole) whole.value = ''; if (negative) toggleSign(); };
    }
    var filled = api.filled;
    api.filled = function () { return !holds && filled(); };   // nothing is filled while a box is held
    return api;
  }

  root.MaffsFractionInput = { mount: mount, DECIMAL_LINE: DECIMAL_LINE };
})(typeof window !== 'undefined' ? window : globalThis);
