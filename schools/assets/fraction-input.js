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
 *     signed: true makes the answer signed, with no sign button (FRACTION-SPLIT, 5 Dec 2026): "-" typed or pasted in any box
 *     toggles the group's sign, as the keypad's minus key does. raw() uses -a/b or -w a/b.
 *     In signed value(), the sign belongs to whole when nonzero, otherwise to num (MaffsAnswer's key convention).
 *     A "−" stands before the fraction (or before the single box, or the whole-number box) while it is negative, its place
 *     kept, so nothing moves. Each change of sign is said in the polite live region ("Negative." / "Not negative."), and
 *     ", negative" ends the group's name while it is negative.
 *     bottomOptional: true (Y-SO-STEEP-BOXES) lets a whole number be typed with the bottom box left empty: the top box's
 *     digits alone are that whole number (raw() "n", or "-n" signed; value() {num: n, den: 1}; filled() true), and the
 *     same as n over 1. A bottom box filled under an empty top is not filled. Without it, both boxes are needed, as before.
 *     It is for a fraction without a whole-number box: with whole: true it is ignored.
 *     In bottomOptional mode the group starts as ONE box (FRACTION-SPLIT): the top box alone, no bar, no bottom box. A "/"
 *     arriving in it (typed, pasted, or the keypad's "/" key through split) splits it: the top keeps the digits before the
 *     "/", the bar and the bottom box appear, the bottom takes any digits after it ("3/4" pasted is 3 over 4), and focus
 *     moves to the bottom box. A second "/" is refused (no change). Backspace or Delete in an empty bottom box (the keypad's
 *     DEL too) joins it back: bar and bottom hidden, focus to the end of the top box. clear() returns to one box. Enter in
 *     the one box does what Enter in the bottom box does (fraction-submit). A script that writes digits into the hidden
 *     bottom box shows it. The readings are the same in both shapes: the one box is the top box with the bottom empty.
 *
 * decimal: true (BIGGER-BIT-FIXES, 29 Dec 2026) is an opt-in for a page whose answer may also be typed as a decimal (an inequality
 *     solved to x > 1.5). With bottomOptional, while the group is ONE box, the top box takes a decimal point (or comma, read as a
 *     point), one of them, and up to three digits after it; raw() is then "1.5" ("-1.5" signed), filled() is true and value() is
 *     null (the page reads raw() with its own parser). Once split by "/" the boxes are digits only as ever. Without decimal: true
 *     nothing below changes.
 *
 * A decimal point is never read (KEYPAD-BOXES, 4 Dec 2026): a "." or "," arriving in a box, typed, pasted or sent by the
 * keypad, is refused whole: the box keeps the value it had before, the sign is left alone, and DECIMAL_LINE shows under the
 * boxes (and is announced once, politely). The box is then HELD (KEYPAD-BOXES-HOLD): it takes no more digits, only
 * deletions, so the digits either side of the point never join (0 . 5 is never 05); while any box is held the line stays
 * and filled() is false. A held box is released when it is emptied (deleted down to nothing, the keypad's C, a script
 * writing '', clear(); one already empty by Backspace or Delete). The sign and the other boxes work as ever meanwhile.
 * A held top box is not split by "/".
 * Every box carries el.maffsFraction = { part, toggleSign, split }: part is 'whole', 'top' or 'bottom'; toggleSign is the
 * group's sign action in signed mode, null otherwise; split is the group's split action in bottomOptional mode (it returns
 * the bottom box when it split the group, null when it refused), null otherwise. MaffsKeypad reads it (no "." key over
 * fraction boxes, its minus key calls toggleSign, its "/" key calls split, its "typing here" tag kept off the fraction
 * line); nothing else about the two files is shared.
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
    '.mfi .mfi-in[hidden],.mfi .mfi-bar[hidden]{display:none!important}',
    '.mfi.right .mfi-in{border-color:var(--correct)}',
    '.mfi.wrong .mfi-in{border-color:var(--wrong)}',
    '@media (max-height:700px){.mfi-in{height:40px;width:3.8rem}.mfi{gap:.1rem}}',
    '.mfi.mfi-parts{flex-direction:row;gap:.4rem}',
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
  var SIGN_LINES = { on: 'Negative.', off: 'Not negative.' };
  var POINT = /[.,]/;
  var later = typeof queueMicrotask === 'function' ? queueMicrotask : function (f) { Promise.resolve().then(f); };
  var TOP_LABEL = 'Top of the fraction (numerator)', ONE_LABEL = 'Whole number, or type / for a fraction';

  function mount(host, opts) {
    opts = opts || {};
    ensureCss();
    var VALUE = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value');
    host.textContent = '';
    var label = opts.label || 'Your answer as a fraction';
    var wrap = document.createElement('span');
    wrap.className = 'mfi'; wrap.setAttribute('role', 'group'); wrap.setAttribute('aria-label', label);
    function box(name) {
      var el = document.createElement('input');
      el.type = 'text'; el.className = 'mfi-in'; el.setAttribute('inputmode', 'numeric');
      el.autocomplete = 'off'; el.spellcheck = false; el.setAttribute('maxlength', '3');
      el.setAttribute('aria-label', name);
      return el;
    }
    var top = box(TOP_LABEL), bar = document.createElement('span'), bot = box('Bottom of the fraction (denominator)');
    bar.className = 'mfi-bar'; bar.setAttribute('aria-hidden', 'true');
    wrap.appendChild(top); wrap.appendChild(bar); wrap.appendChild(bot);
    var whole = opts.whole ? box('Whole number') : null, signed = !!opts.signed, minus = null, negative = false, bottomOptional = !!opts.bottomOptional && !opts.whole;
    var decimal = !!opts.decimal && bottomOptional;
    var live = null;
    // The sign: the "−" before the boxes, the group's name, and (unless quiet) the polite live region.
    function setSign(v, quiet) {
      negative = v;
      minus.classList.toggle('off', !negative);
      wrap.setAttribute('aria-label', label + (negative ? ', negative' : ''));
      if (!quiet) live.textContent = negative ? SIGN_LINES.on : SIGN_LINES.off;
    }
    function toggleSign() { setSign(!negative); }
    if (whole || signed) {
      var stack = wrap;
      wrap = document.createElement('span'); wrap.className = 'mfi mfi-parts';
      wrap.setAttribute('role', 'group'); wrap.setAttribute('aria-label', stack.getAttribute('aria-label'));
      stack.removeAttribute('role'); stack.removeAttribute('aria-label');
      if (signed) {
        minus = document.createElement('span'); minus.className = 'mfi-neg off'; minus.setAttribute('aria-hidden', 'true');
        minus.textContent = '−'; wrap.appendChild(minus);
      }
      if (whole) wrap.appendChild(whole);
      wrap.appendChild(stack);
    }
    host.appendChild(wrap);
    // The line for a refused decimal point: seen under the boxes, and said once by the live region (always in the page, so
    // a screen reader hears the text arrive; the seen line is not live, so it is not said twice). The sign is said there too.
    var msg = document.createElement('span');
    live = document.createElement('span');
    msg.className = 'mfi-msg'; msg.hidden = true;
    live.className = 'mfi-live'; live.setAttribute('role', 'status'); live.setAttribute('aria-live', 'polite');
    host.appendChild(msg); host.appendChild(live);
    function said(t) { if (msg.textContent !== t) { msg.textContent = t; msg.hidden = !t; live.textContent = t; } }
    var inputs = [top, bot], holds = 0;   // holds: how many boxes are held after a refused point
    if (whole) inputs.unshift(whole);
    // bottomOptional: one box (the top) until a "/" splits it; split is whether the bar and the bottom box show.
    var split = true, heldTop = function () { return false; };
    function inGroup() { var a = document.activeElement; return a === top || a === bot; }
    function go(el) { try { el.focus({ preventScroll: true }); var n = el.value.length; el.setSelectionRange(n, n); } catch (x) {} }
    function shape(on) {
      split = on; bar.hidden = !on; bot.hidden = !on;
      top.setAttribute('aria-label', on ? TOP_LABEL : ONE_LABEL);
      top.setAttribute('maxlength', on ? '3' : '7');   // one box takes a pasted "123/456" whole, to split it
    }
    function join() {
      if (!bottomOptional || !split) return;
      var back = document.activeElement === bot;
      bot.value = ''; shape(false);
      if (back) go(top);
    }
    // The split action (the keypad's "/" key, and a "/" typed or pasted): after is the digits for the bottom box.
    function splitAt(after) {
      if (!bottomOptional || split || heldTop()) return null;
      var focus = inGroup();
      shape(true);
      bot.value = after || '';
      if (focus) go(bot);
      return bot;
    }
    if (bottomOptional) shape(false);
    // Is a what is left of b after only deleting from it?
    function cutFrom(a, b) { for (var i = 0, j = 0; i < a.length; i++, j++) { j = b.indexOf(a.charAt(i), j); if (j < 0) return false; } return a.length < b.length; }
    inputs.forEach(function (el) {
      // good: the box's last value with no decimal point in it. A script's write (the keypad's, a page's) goes through this
      // setter and typing through the input event, so it is always the value the box held before a point arrived.
      // held: this box refused a point and takes only deletions until it is empty; kept is what it holds meanwhile.
      // before: what the box held before a script's write (the keypad writes, then sends "input" at once); forgotten when
      // the task ends, so typing on a keyboard never reads it.
      var good = '', held = false, kept = '', before = null;
      function put(v) { VALUE.set.call(el, v); good = v; }
      function release() { if (held) { held = false; holds--; if (!holds) said(''); } }
      if (el === top) heldTop = function () { return held; };
      Object.defineProperty(el, 'value', {
        configurable: true,
        get: function () { return VALUE.get.call(el); },
        set: function (v) {
          before = VALUE.get.call(el); later(function () { before = null; });
          VALUE.set.call(el, v); v = VALUE.get.call(el); if (!POINT.test(v)) good = v; if (v === '') release();
          if (el === bot && bottomOptional && !split && v !== '') shape(true);   // digits written into the hidden bottom box show it
        }
      });
      el.maffsFraction = { part: el === top ? 'top' : el === bot ? 'bottom' : 'whole', toggleSign: signed ? toggleSign : null,
        split: bottomOptional ? function () { return splitAt(''); } : null };
      el.addEventListener('input', function () {
        if (decimal && el === top && !split && POINT.test(el.value)) {
          if (signed && /-/.test(el.value)) toggleSign();
          // the one box, in decimal mode: digits, then one point, then up to three digits (a comma is a point)
          var dp = el.value.replace(/,/g, '.').replace(/[^0-9.]/g, '').split('.');
          var dv = dp[0].slice(0, 3) + '.' + dp.slice(1).join('').slice(0, 3);
          if (dv !== el.value) put(dv);
          good = kept = dv;
          return;
        }
        if (POINT.test(el.value)) { put(good); kept = good; if (!held) { held = true; holds++; } said(DECIMAL_LINE); return; }
        if (signed && el.value.indexOf('-') !== -1) toggleSign();
        var typed = el.value, was = before;
        before = null;
        if (bottomOptional && typed.indexOf('/') !== -1) {
          // A "/" splits the one box, once: refused (no change) in the bottom box, in a split group, in a held box, or twice.
          var halves = typed.split('/');
          if (el !== top || split || held || halves.length > 2) { put(good); return; }
          put(digits(halves[0])); kept = good;
          splitAt(digits(halves[1]));
          return;
        }
        var c = digits(typed);
        if (held && c !== '' && !cutFrom(c, kept)) c = kept;   // held: a deletion is taken, anything else is refused
        if (c !== typed) put(c);
        good = kept = c;
        if (typed === '') release();
        // The keypad's DEL (or C) in an empty bottom box: nothing to delete, so it joins the group back into one box.
        if (el === bot && bottomOptional && typed === '' && was === '') join();
      });
      // An empty held box has nothing to delete, and Backspace in it sends no input event: the key itself releases it.
      el.addEventListener('keydown', function (e) { if (held && el.value === '' && (e.key === 'Backspace' || e.key === 'Delete')) release(); });
      if (signed) el.addEventListener('keydown', function (e) { if (e.key === '-') { e.preventDefault(); toggleSign(); } });
    });
    // Backspace or Delete in an empty bottom box joins it back into one box.
    if (bottomOptional) bot.addEventListener('keydown', function (e) { if (bot.value === '' && (e.key === 'Backspace' || e.key === 'Delete')) { e.preventDefault(); join(); } });
    if (whole) whole.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); try { top.focus({ preventScroll: true }); } catch (x) {} } });
    top.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter') return;
      e.preventDefault();
      // One box: Enter does what it does in the bottom box (the game's own Enter handling and fraction-submit).
      if (!split) bot.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true, cancelable: true }));
      else try { bot.focus({ preventScroll: true }); } catch (x) {}
    });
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
    if (whole || signed) {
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
      api.clear = function () { clear(); if (whole) whole.value = ''; if (negative) setSign(false, true); };
    }
    var clear1 = api.clear;
    api.clear = function () { clear1(); join(); };   // bottomOptional: back to one box
    var filled = api.filled;
    api.filled = function () { return !holds && filled(); };   // nothing is filled while a box is held
    return api;
  }

  root.MaffsFractionInput = { mount: mount, DECIMAL_LINE: DECIMAL_LINE, SIGN_LINES: SIGN_LINES };
})(typeof window !== 'undefined' ? window : globalThis);
