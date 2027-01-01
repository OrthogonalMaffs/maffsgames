/* MaffsKeypad — the phone keypad for typed answers (canon §4.4). One copy, for every game: a game
 * without a calculator mounts it on its own; MaffsCalc (calculator.js) composes it for its answer mode,
 * so there is one phone keypad on the site.
 *
 * On a touch screen the keypad types the answer, so the system keyboard (about 40% of a phone screen)
 * never opens: every target is read-only with inputmode="none" and is never focused (pointerdown and
 * mousedown are cancelled, focus is dropped, the tap's ghost click is cancelled). Tapping a target makes
 * it the active one, marked by a heavier border and a "typing here" tag, never colour alone; the keys
 * type into the active target only. With a mouse, or no touch, nothing is drawn and the targets are
 * ordinary text inputs (inputmode="decimal" unless the page set its own). And with a mouse the cursor is already in the
 * first target once the step is on screen (TYPE-READY): see focusFirst in mount; handle.focus() asks again for a step shown later.
 *
 *   MaffsKeypad.mount(el, {targets, keys, maxLength, keepInView, foldInset, focus})
 *       el          where the keys are drawn (shown on touch screens only)
 *       targets     one or more <input> elements, in order; the first is active to begin with
 *       keys        {minus: true} adds a minus key (off by default): it types "-" into an empty target.
 *                   {algebra: true} (FREE-TEXT, MaffsExpr's keys; off by default) adds a row of x, x², a power key, ( and ), puts + beside the 0, makes the minus
 *                   key type "-" anywhere, draws no "." key (the minus takes its place), and lets a target hold letters,
 *                   brackets and signs: for an expression box. x² types the two characters "x²". Without it nothing
 *                   changes: no key, and every rule below stands.
 *                   {fraction: true} adds a "/" key (off by default, the fraction variant): it types "/" once, into
 *                   a target that already holds a digit, no "/" and no point, never first; no point is typed after
 *                   it; the zero is then one key wide (the slash takes the fifth place of the bottom row). Read the
 *                   answer with MaffsAnswer.fraction(); a game never parses a slash itself. Without it nothing
 *                   changes: no key, and neither rule applies. Over a bottomOptional group of fraction boxes the
 *                   "/" key splits the group instead (below); over other fraction boxes it is not drawn.
 *       maxLength   the most characters a target takes (default 12)
 *       focus       false: do not put the cursor in the first target (TYPE-READY, below). On by default.
 *       keepInView  an element (say the answer row) to keep in the window with the keys when a target
 *                   is tapped. foldInset is no longer used: MaffsScroll measures the site footer itself (pinned: its height; in the flow: 0)
 *     Fraction boxes (MaffsFractionInput's, known by the maffsFraction property it puts on each of its inputs; KEYPAD-BOXES,
 *     4 Dec 2026): when every target is one, no "." key is drawn (the boxes refuse a decimal point): with a minus key, the
 *     minus is two keys wide in its place; without one, the zero is two keys tall, over its own place and the point's.
 *     On a signed fraction box the minus key toggles that group's sign whatever the box holds, as "-" typed in it does (the
 *     boxes have no sign button: FRACTION-SPLIT, 5 Dec 2026). Over a box whose maffsFraction.split is set (a bottomOptional
 *     group, which starts as one box) the "/" key calls split instead of typing a slash: the group becomes a stacked
 *     fraction and the keys move to its bottom box; DEL in an empty bottom box joins the group back, and the keys move to
 *     the box before it. When every target is a fraction box and none can split, no "/" key is drawn, whatever keys says.
 *     The "typing here" tag of a bottom box sits on the box's bottom edge, clear of the fraction line. Any other target: as ever.
 *     Returns a handle: active(), target(), select(i), type(act, val), press(label), apply(), together().
 *     Each typed key fires an "input" event on its target, as typing would.
 *
 * Composition (MaffsCalc only): el is null, so no keys are drawn; the composer presses them through
 * type(), and passes config (its own live switches), enabled (when keypad mode applies), onTap (what a
 * tap on a target does), prefix (its class names) and plain: null (leave inputmode alone with a mouse).
 *
 * MaffsKeypad.CONFIG is read live, so a test can switch each part off. Nothing is sent anywhere: no
 * analytics event, no storage. Self-tests: scripts/check-keypad.py (CI); scripts/test-calculator-js.py
 * covers the composed keypad.
 */
(function () {
  'use strict';

  var CONFIG = { query: '(pointer: coarse)', readOnly: true, inputmode: true, blur: true, cue: true };
  var MAX = 12;
  // The ghost-click window is timed on a clock that never jumps (performance.now()), never the wall clock, which
  // the device can correct mid-game (MONOTONIC-CLOCK). Date only where performance is missing.
  var clock = (typeof performance !== 'undefined' && performance && typeof performance.now === 'function') ? performance : Date;
  // Five columns, the calculator's, so a key is the same size as MaffsCalc's on a phone. The point
  // spans two columns when there is no minus key. The slash is drawn only for {keys: {fraction: true}}.
  var KEYS = [
    ['7', 'in', '7'], ['8', 'in', '8'], ['9', 'in', '9'], ['DEL', 'del', '', 'Delete', 'op'], ['C', 'clear', '', 'Clear', 'op'],
    ['4', 'in', '4'], ['5', 'in', '5'], ['6', 'in', '6'], ['.', 'in', '.', 'Decimal point'], ['−', 'minus', '-', 'Minus', 'op'],
    ['1', 'in', '1'], ['2', 'in', '2'], ['3', 'in', '3'], ['0', 'in', '0', null, 'wide'], ['/', 'frac', '/', 'Fraction slash', 'op']
  ];

  // The algebra row (keys {algebra: true}): the key's label, its type, what it types, its spoken name.
  // Every algebra key looks like a Casio's (.maffs-casio, calculator.css); the power key types ^.
  var ALG = [
    ['x', 'alg', 'x', 'Letter x', 'maffs-casio'], ['x\u00b2', 'alg', 'x\u00b2', 'x squared', 'maffs-casio'],
    ['x<sup class="maffs-casio-box" aria-hidden="true"></sup>', 'alg', '^', 'Power', 'maffs-casio'],
    ['(', 'alg', '(', 'Open bracket', 'maffs-casio'], [')', 'alg', ')', 'Close bracket', 'maffs-casio']
  ];
  var PLUS = ['+', 'alg', '+', 'Plus', 'maffs-casio'];   // beside the zero, so every key stays the size of a digit
  // Type one key into an input: digits and the point up to the length limit, DEL, C, and a minus into
  // an empty box. With frac (the fraction variant): a slash once, after a digit, into a box with no slash
  // and no point; and no point after a slash. Returns whether anything changed.
  function typeInto(t, act, val, max, frac, alg) {
    var v = t.value;
    if (alg && act === 'alg') { if (v.length + val.length > max) return false; v += val; }
    else if (alg && act === 'minus') { if (v.length >= max) return false; v += '-'; }
    else if (alg && act === 'in' && /^[0-9]$/.test(val)) { if (v.length >= max) return false; v += val; }
    else if (act === 'clear') v = '';
    else if (act === 'del') v = v.slice(0, -1);
    else if (act === 'minus' && t.maffsFraction && t.maffsFraction.toggleSign) t.maffsFraction.toggleSign();
    else if (act === 'minus') { if (v !== '') return false; v = '-'; }
    else if (act === 'frac') { if (!frac || !/\d/.test(v) || v.indexOf('/') !== -1 || v.indexOf('.') !== -1 || v.length >= max) return false; v += '/'; }
    else if (frac && act === 'in' && val === '.' && v.indexOf('/') !== -1) return false;
    else if (act === 'in' && /^[0-9.]$/.test(val) && v.length < max) v += val;
    else return false;
    t.value = v;
    t.dispatchEvent(new Event('input', { bubbles: true }));
    return true;
  }

  // Scroll so that keep (the answer row) and the keys are in the window together, keep's top first.
  function together(keep, keys, foldInset) {
    if (!keep || !keys) return;
    if (window.MaffsScroll) MaffsScroll.reveal(keys, { keep: keep });   // scroll.js: again once fonts load
  }

  function mount(el, opts) {
    opts = opts || {};
    var targets = [].concat(opts.targets || []).filter(Boolean);
    var cfg = typeof opts.config === 'function' ? opts.config : function () { return window.MaffsKeypad.CONFIG; };
    var enabled = typeof opts.enabled === 'function' ? opts.enabled : function () {
      return !!(window.matchMedia && window.matchMedia(cfg().query).matches);
    };
    var prefix = opts.prefix || 'maffs-keypad';
    var max = opts.maxLength || MAX;
    var frac = !!(opts.keys && opts.keys.fraction);
    var alg = !!(opts.keys && opts.keys.algebra);
    var noPoint = targets.length > 0 && targets.every(function (t) { return !!t.maffsFraction; });
    // The "/" key is drawn for {fraction: true}, but never over fraction boxes alone when none of them can split.
    var slash = frac && !(noPoint && !targets.some(function (t) { return !!t.maffsFraction.split; }));
    var plain = 'plain' in opts ? opts.plain : 'decimal';
    var initial = 'initial' in opts ? opts.initial : (el ? 0 : -1);
    var active = -1;
    var orig = targets.map(function (t) { return { readOnly: t.readOnly, inputmode: t.getAttribute('inputmode') }; });
    var cues = targets.map(function (t) {
      var c = document.createElement('span');
      c.className = prefix + '-cue ' + prefix + '-cue-answer';
      c.setAttribute('aria-hidden', 'true');
      c.textContent = 'typing here';
      t.insertAdjacentElement('afterend', c);
      t.parentElement.classList.add(prefix + '-answer-host');
      return c;
    });

    var panel = null;
    if (el) {
      var minus = alg || !!(opts.keys && opts.keys.minus);
      var h = '<div class="maffs-keypad-panel" role="group" aria-label="Keypad"><div class="maffs-keypad-keys">';
      (alg ? KEYS.concat([PLUS], ALG) : KEYS).forEach(function (k) {
        if (k[1] === 'minus' && !minus) return;
        if (k[1] === 'frac' && !slash) return;          // slash: {fraction: true}, and not over boxes that cannot split
        if (k[0] === '.' && (noPoint || alg)) return;
        var cls = (k[4] ? ' ' + k[4] : '') + (k[0] === '.' && !minus ? ' wide' : ''), place = '';
        if (k[0] === '0' && (slash || alg)) cls = ''; // the slash, or the algebra keys' plus, takes the fifth place
        // No point key: the minus takes its place too; without a minus, the zero (and the slash) reach up into it.
        if ((noPoint || alg) && minus && k[1] === 'minus') cls += ' wide';
        if (noPoint && !minus && k[0] === '0') place = slash ? '2/4/4/5' : '2/4/4/6';
        if (noPoint && !minus && k[1] === 'frac') place = '2/5/4/6';
        h += '<button type="button" class="maffs-keypad-key' + cls + '"' + (place ? ' style="grid-area:' + place + '"' : '') + ' data-act="' + k[1] + '" data-val="' + k[2] + '"' +
          (k[3] ? ' aria-label="' + k[3] + '"' : '') + '>' + k[0] + '</button>';
      });
      el.classList.add('maffs-keypad');
      el.innerHTML = h + '</div></div>';
      panel = el.querySelector('.maffs-keypad-panel');
      el.addEventListener('click', function (e) {
        var b = e.target.closest ? e.target.closest('.maffs-keypad-key') : null;
        if (b && !b.disabled) type(b.getAttribute('data-act'), b.getAttribute('data-val'));
      });
    }

    function type(act, val) {
      if (active < 0) return false;
      var t = targets[active], mf = t.maffsFraction;
      // A box that can split (a bottomOptional group's): "/" makes it a stacked fraction, and the keys go to the bottom box.
      if (act === 'frac' && mf && mf.split) {
        var to = mf.split();
        if (to && targets.indexOf(to) >= 0) select(targets.indexOf(to));
        return !!to;
      }
      var done = typeInto(t, act, val, max, frac, alg);
      // DEL (or C) in an empty bottom box joined its group back into one box: the keys go to the box before it.
      if (mf && t.hidden && active > 0) select(active - 1);
      return done;
    }
    // The targets' attributes, and whether the keys show: keypad mode on a touch screen, plain inputs otherwise.
    function attrs() {
      var C = cfg(), on = enabled();
      targets.forEach(function (t, i) {
        t.readOnly = on && C.readOnly ? true : orig[i].readOnly;
        var im = orig[i].inputmode !== null ? orig[i].inputmode : plain;
        if (on && C.inputmode) t.setAttribute('inputmode', 'none');
        else if (im === null) t.removeAttribute('inputmode');
        else t.setAttribute('inputmode', im);
      });
      if (el) el.hidden = !on;
      return on;
    }
    // Which target the keys type into (-1: none). The active one has a heavier border and a "typing here" tag.
    function select(i) {
      var C = cfg(), on = enabled();
      active = on && i >= 0 && i < targets.length ? i : -1;
      var cue = on && C.cue;
      targets.forEach(function (t, k) {
        t.classList.toggle(prefix + '-selected', cue && k === active);
        cues[k].hidden = !(cue && k === active);
        // On the box's top edge, 6px in. A narrow box (one of several in a row on a phone) gets the tag
        // centred on it, its text shrunk to at most 6px wider than the box each side, so it never lies over
        // the next box, in any font (OpenDyslexic included).
        var c = cues[k], tw = t.offsetWidth;
        if (c.style.fontSize) c.style.fontSize = '';
        var w = c.offsetWidth;
        var spill = t.maffsFraction ? 0 : 12;   // a fraction box has its other boxes close by: its tag is no wider than it
        if (w > tw + spill) {
          c.style.fontSize = Math.max(8, parseFloat(getComputedStyle(c).fontSize) * (tw + spill) / w) + 'px';
          w = c.offsetWidth;
        }
        // A mixed number's whole-number box has the fraction on its right: a tag still wider than it (the 8px floor, a wide
        // font) ends at the box's right edge, so it spills left, over the sign's place, never over the top box.
        if (t.maffsFraction && t.maffsFraction.part === 'whole' && w > tw) c.style.left = (t.offsetLeft + tw - w) + 'px';
        else c.style.left = (w && w > tw - 12 ? t.offsetLeft + (tw - w) / 2 : t.offsetLeft + 6) + 'px';
        // A fraction's bottom box has the fraction line above it: its tag goes on the bottom edge instead.
        var under = !!t.maffsFraction && t.maffsFraction.part === 'bottom';
        c.style.top = (under ? t.offsetTop + t.offsetHeight - c.offsetHeight + 7 : t.offsetTop - 7) + 'px';
      });
    }
    function apply() {
      var on = attrs();
      select(on ? (active >= 0 ? active : initial) : -1);
    }
    function keepTogether() { together(opts.keepInView || targets[active] || targets[0], panel, opts.foldInset); }

    targets.forEach(function (t, i) {
      // A tap makes the target active; the box itself is never focused (no system keyboard).
      var noFocus = function (e) { if (enabled() && cfg().blur) e.preventDefault(); };
      t.addEventListener('pointerdown', noFocus);
      t.addEventListener('mousedown', noFocus);
      t.addEventListener('focus', function () { if (enabled() && cfg().blur) t.blur(); });
      // Activate on pointerup: WebKit sends no click after a touch whose pointerdown was cancelled (which is
      // what keeps focus, and so the keyboard, away). click stays for anything without pointer events.
      var lastUp = -Infinity;
      var activate = function () {
        if (opts.onTap) { opts.onTap(i); return; }
        select(i);
        keepTogether();
      };
      t.addEventListener('pointerup', function () { if (!enabled()) return; lastUp = clock.now(); activate(); });
      // Activating may move the page, so the tap's own click could land on whatever is now under the
      // finger, a key: cancel it.
      t.addEventListener('touchend', function (e) { if (enabled() && cfg().blur) e.preventDefault(); }, { passive: false });
      t.addEventListener('click', function () { if (enabled() && clock.now() - lastUp > 600) activate(); });
    });

    // TYPE-READY (31 Dec 2026): with a mouse or trackpad, the cursor is already in the first box once the step is on
    // screen, so the student types without clicking. Never on a touch screen (keypad mode: the boxes are read-only and
    // never focused), never in a box that is hidden, disabled, read-only or already holding an answer, and never taken
    // from a box the student is typing in. preventScroll: the page does not jump. It waits two frames, so the Enter or
    // click that opened the step has finished and cannot mark it, and tries again for about a second while the box is
    // not yet shown (a step revealed a moment after it was built).
    function eligible(t) {
      if (t.disabled || orig[targets.indexOf(t)].readOnly || t.value !== '' || t.hidden) return false;
      if (!t.getClientRects().length || getComputedStyle(t).visibility === 'hidden') return false;
      return !t.closest('[hidden], [inert]');
    }
    function typingElsewhere() {
      var a = document.activeElement;
      if (!a || a === document.body || a === document.documentElement || targets.indexOf(a) >= 0) return false;
      return a.tagName === 'INPUT' || a.tagName === 'TEXTAREA' || a.tagName === 'SELECT' || a.isContentEditable;
    }
    function focusFirst() {
      if (opts.focus === false || enabled() || document.hidden) return false;
      var t = targets.filter(eligible)[0];
      if (!t) return false;
      if (typingElsewhere() || targets.indexOf(document.activeElement) >= 0) return false;
      try { t.focus({ preventScroll: true }); } catch (e) { t.focus(); }
      return document.activeElement === t;
    }
    function focusSoon() {
      if (opts.focus === false || !targets.length) return;
      var left = 60;
      var wait = function () {
        if (targets.some(eligible)) { focusFirst(); return; }
        if (--left > 0) requestAnimationFrame(wait);
      };
      requestAnimationFrame(function () { requestAnimationFrame(wait); });
    }

    // A box that is shown later (its step revealed, its screen opened) gets the cursor then too: watched, and acted on when
    // a box goes from not drawn to drawn, never on a scroll.
    if (opts.focus !== false && window.IntersectionObserver && targets.length) {
      var drawn = targets.map(function (t) { return t.getClientRects().length > 0; });
      var io = new IntersectionObserver(function () {
        var now = targets.map(function (t) { return t.getClientRects().length > 0; });
        var appeared = now.some(function (d, i) { return d && !drawn[i]; });
        drawn = now;
        if (appeared) focusSoon();
      });
      targets.forEach(function (t) { io.observe(t); });
    }

    if (el) {
      apply();
      if (!opts.enabled && window.matchMedia) {
        var mq = window.matchMedia(cfg().query);
        if (mq.addEventListener) mq.addEventListener('change', apply);
      }
    }
    focusSoon();

    return {
      el: el,
      targets: targets,
      active: function () { return active; },
      target: function () { return active >= 0 ? targets[active] : null; },
      enabled: enabled,
      select: select,
      type: type,
      attrs: attrs,
      apply: apply,
      together: keepTogether,
      focus: function () { return focusFirst(); },   // for a page that shows a mounted step later (the same rules)
      // For tests: press a key by its label ('7', '.', 'DEL', 'C', '−', '/').
      press: function (label) {
        var k = (alg ? KEYS.concat(ALG) : KEYS).filter(function (x) { return x[0] === label; })[0];
        return k ? type(k[1], k[2]) : false;
      }
    };
  }

  // For a page that builds its own boxes and does not mount a keypad on them: the same rules as mount's focus (TYPE-READY).
  function focusBox(t) {
    if (!t) return;
    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        if (!t.isConnected || t.disabled || t.readOnly || t.value !== '' || document.hidden || !t.getClientRects().length) return;
        if (window.matchMedia && window.matchMedia(CONFIG.query).matches) return;
        var a = document.activeElement;
        if (a && a !== t && a !== document.body && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)) return;
        try { t.focus({ preventScroll: true }); } catch (e) { t.focus(); }
      });
    });
  }
  window.MaffsKeypad = { focusBox: focusBox, mount: mount, together: together, CONFIG: CONFIG, KEYS: KEYS, ALG: ALG, MAX: MAX };
})();
