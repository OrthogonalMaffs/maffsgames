/* MaffsCalcSim: our own simplified on-screen scientific calculator for the Calculator Skills section
 * (contract CALC-SKILLS, 21 Dec 2026). It is NOT an emulator: it answers only the presses a walkthrough
 * names. Everything here is drawn by us: key labels and their places in the grid so a student can find
 * them on the real calculator, with no logo, no product photo and nothing copied from Casio's casing or
 * guide. Casio's model names appear as plain text on the page only.
 *
 * A walkthrough is data (calc-skills-data.js):
 *   { id, title, start:{bar, lines}, source, verified, assumes,
 *     steps:[ { say: 'what to do, in plain words', key: 'id of the key to press',
 *               screen:{bar, lines}   // what the screen shows after that press
 *               why: 'one plain line' } ] }
 * A wrong key says "Not that one: look for ..." and highlights the right key. Nothing is scored here.
 *
 * LAYOUT (CW) and LAYOUT_X (fx-83GT X / 85GT X) are ASSUMED (ClassWiz-style grids), not read from the calculator:
 * every walkthrough carries verified:false until Jon has checked it on the real calculator. Key NAMES follow Casio's
 * guide; their PLACES are ours. Change a key's place here and every walkthrough of that model follows.
 */
(function () {
  'use strict';
  function k(id, label, cls) { return { id: id, label: label, cls: cls || '' }; }
  var LAYOUT = [
    [k('shift', 'SHIFT', 'f'), k('optn', 'OPTN', 'f'), k('left', '\u25C0', 'f'), k('up', '\u25B2', 'f'), k('right', '\u25B6', 'f'), k('home', 'HOME', 'f')],
    [k('alpha', 'ALPHA', 'f'), k('settings', 'SETTINGS', 'f'), k('tools', 'TOOLS', 'f'), k('down', '\u25BC', 'f'), k('square', 'x\u00B2', 'f'), k('power', '^', 'f')],
    [k('lpar', '(', 'f'), k('rpar', ')', 'f'), k('sin', 'sin', 'f'), k('cos', 'cos', 'f'), k('tan', 'tan', 'f'), k('x', 'x', 'f')],
    [k('7', '7', 'n'), k('8', '8', 'n'), k('9', '9', 'n'), k('del', 'DEL', 'o'), k('ac', 'AC', 'o')],
    [k('4', '4', 'n'), k('5', '5', 'n'), k('6', '6', 'n'), k('times', '\u00D7', 'f'), k('divide', '\u00F7', 'f')],
    [k('1', '1', 'n'), k('2', '2', 'n'), k('3', '3', 'n'), k('plus', '+', 'f'), k('minus', '\u2212', 'f')],
    [k('0', '0', 'n'), k('dot', '.', 'n'), k('exp', '\u00D710\u02E3', 'f'), k('ans', 'Ans', 'f'), k('exe', 'EXE', 'o')]
  ];
  // The fx-83GT X / 85GT X (ClassWiz, MENU / SETUP / OPTN): key NAMES are the guide's; their PLACES are assumed, as for the CW.
  var LAYOUT_X = [
    [k('shift', 'SHIFT', 'f'), k('alpha', 'ALPHA', 'f'), k('left', '\u25C0', 'f'), k('up', '\u25B2', 'f'), k('right', '\u25B6', 'f'), k('on', 'ON', 'f')],
    [k('optn', 'OPTN', 'f'), k('menu', 'MENU', 'f'), k('down', '\u25BC', 'f'), k('frac', '\u25AB/\u25AA', 'f'), k('square', 'x\u00B2', 'f'), k('sto', 'STO', 'f')],
    [k('lpar', '(', 'f'), k('rpar', ')', 'f'), k('sin', 'sin', 'f'), k('sd', 'S\u21D4D', 'f'), k('neg', '(\u2212)', 'f')],
    [k('7', '7', 'n'), k('8', '8', 'n'), k('9', '9', 'n'), k('del', 'DEL', 'o'), k('ac', 'AC', 'o')],
    [k('4', '4', 'n'), k('5', '5', 'n'), k('6', '6', 'n'), k('times', '\u00D7', 'f'), k('divide', '\u00F7', 'f')],
    [k('1', '1', 'n'), k('2', '2', 'n'), k('3', '3', 'n'), k('plus', '+', 'f'), k('minus', '\u2212', 'f')],
    [k('0', '0', 'n'), k('dot', '.', 'n'), k('exp', '\u00D710\u02E3', 'f'), k('ans', 'Ans', 'f'), k('exe', '=', 'o')]
  ];
  var LAYOUTS = { cw: LAYOUT, x: LAYOUT_X };
  function layoutOf(model) { return LAYOUTS[model] || LAYOUT; }
  function labelOf(id, model) {
    var L = layoutOf(model);
    for (var r = 0; r < L.length; r++) for (var c = 0; c < L[r].length; c++) if (L[r][c].id === id) return L[r][c].label;
    return null;
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  function mount(root, opts) {
    opts = opts || {};
    root.textContent = '';
    var wrap = el('div', 'cs-sim');
    var screen = el('div', 'cs-screen'); screen.setAttribute('aria-live', 'polite');
    var bar = el('div', 'cs-bar'); var lines = el('div', 'cs-lines');
    screen.appendChild(bar); screen.appendChild(lines);
    var say = el('p', 'cs-say'); var why = el('p', 'cs-why'); var warn = el('p', 'cs-warn'); warn.setAttribute('role', 'status');
    var pad = el('div', 'cs-pad'); var btns = {}; var padModel = null;
    // One simulator, one pad drawn per model (never a second copy of the simulator).
    function drawPad(model) {
      if (padModel === (model || 'cw')) return;
      padModel = model || 'cw'; pad.textContent = ''; btns = {};
      layoutOf(padModel).forEach(function (row) {
        var r = el('div', 'cs-row cs-row' + row.length);
        row.forEach(function (key) {
          var b = el('button', 'cs-key cs-' + key.cls, key.label);
          b.type = 'button'; b.setAttribute('data-key', key.id);
          b.addEventListener('click', function () { inst.press(key.id); });
          btns[key.id] = b; r.appendChild(b);
        });
        pad.appendChild(r);
      });
    }
    drawPad('cw');
    var tools = el('div', 'cs-tools');
    var showBtn = el('button', 'cs-btn', 'Show me the key'); showBtn.type = 'button';
    var againBtn = el('button', 'cs-btn', 'Start again'); againBtn.type = 'button';
    tools.appendChild(showBtn); tools.appendChild(againBtn);
    wrap.appendChild(screen); wrap.appendChild(say); wrap.appendChild(why); wrap.appendChild(warn); wrap.appendChild(pad); wrap.appendChild(tools);
    root.appendChild(wrap);

    var W = null, i = 0, done = false;
    function paint(s) {
      bar.textContent = s.bar || '';
      lines.textContent = '';
      (s.lines || []).forEach(function (t) { var d = el('div', 'cs-line' + (t.charAt(0) === '>' ? ' sel' : ''), t.charAt(0) === '>' ? t.slice(1) : t); lines.appendChild(d); });
    }
    function clearHint() { Object.keys(btns).forEach(function (id) { btns[id].classList.remove('hint'); }); }
    function show() {
      clearHint(); warn.textContent = '';
      if (done) { say.textContent = 'Done: that is the whole walkthrough.'; return; }
      var s = W.steps[i];
      say.textContent = 'Step ' + (i + 1) + ' of ' + W.steps.length + ': ' + s.say;
    }
    var inst = {
      load: function (w) { W = w; drawPad(w.model); i = 0; done = false; why.textContent = ''; paint(w.start); show(); if (opts.onLoad) opts.onLoad(w); },
      press: function (id) {
        if (!W || done) return;
        var s = W.steps[i];
        if (id !== s.key) {
          clearHint(); btns[s.key].classList.add('hint');
          warn.textContent = 'Not that one: look for the key marked "' + labelOf(s.key, W.model) + '".';
          if (opts.onWrong) opts.onWrong(id, s);
          return;
        }
        paint(s.screen); why.textContent = s.why; i++;
        if (i >= W.steps.length) { done = true; show(); if (opts.onDone) opts.onDone(W); } else show();
      },
      state: function () { return { index: i, done: done, total: W ? W.steps.length : 0, expected: (W && !done) ? W.steps[i].key : null }; }
    };
    showBtn.addEventListener('click', function () { if (!W || done) return; clearHint(); btns[W.steps[i].key].classList.add('hint'); warn.textContent = 'Look for the key marked "' + labelOf(W.steps[i].key, W.model) + '".'; });
    againBtn.addEventListener('click', function () { if (W) inst.load(W); });
    return inst;
  }
  window.MaffsCalcSim = { LAYOUT: LAYOUT, LAYOUTS: LAYOUTS, labelOf: labelOf, mount: mount };
})();
