/* Calculator Skills: the models, the walkthroughs and the practice banks (contract CALC-SKILLS, 21 Dec 2026).
 * Casio's model names are plain text. Nothing here is copied from Casio's guide: each walkthrough names the
 * guide page it follows (source) and says what it ASSUMES. verified:false until Jon has checked every key
 * sequence on a real fx-85GT CW (January 2027); the page shows nothing about this, and the verifier fails a
 * page that is listed while any walkthrough is unverified.
 *
 * Read from the guide by the build (21 Dec 2026): the CW is app-based (HOME screen, SETTINGS menu with Calc
 * Settings / System Settings / Reset / Get Started; Calc Settings > Input/Output and Angle Unit; Reset >
 * Settings & Data, Variable Memory, Initialize All > Yes). The guide's key names are pictures, so which key
 * opens SETTINGS, what the angle indicator looks like and where each key sits are ASSUMED here.
 */
(function () {
  'use strict';
  var GUIDE = 'https://support.casio.com/global/en/calc/manual/fx-83GTCW_85GTCW_en/';
  var MODELS = [{ id: 'cw', name: 'fx-83GT CW and fx-85GT CW', guide: GUIDE, topics: ['setup'] }];
  var TOPICS = { setup: { title: 'Set-up check', blurb: 'Before any calculator paper: fractions as fractions, degrees not radians, and clearing what a previous user left.' } };

  var CALC = { bar: 'Math  D', lines: ['', '', '', ''] };
  var WALKTHROUGHS = {
    'cw-setup-check': {
      id: 'cw-setup-check', model: 'cw', topic: 'setup', title: 'Check the set-up',
      source: 'Casio fx-83GT CW / fx-85GT CW guide: Using the SETTINGS Menu (Calc Settings: Input/Output, Angle Unit)',
      verified: false,
      assumes: 'The SETTINGS key, the EXE and cursor keys moving through the menu, AC leaving it, the "D" indicator at the top and the key places are assumed; the item names come from the guide.',
      start: { bar: 'Math  D', lines: ['', '', '', ''] },
      steps: [
        { say: 'Open the settings menu.', key: 'settings', screen: { bar: 'SETTINGS', lines: ['>Calc Settings', 'System Settings', 'Reset', 'Get Started'] }, why: 'A previous user may have changed these, so look before you start.' },
        { say: 'Choose Calc Settings.', key: 'exe', screen: { bar: 'Calc Settings', lines: ['>Input/Output', 'Angle Unit', '...', ''] }, why: 'Both settings you need are in this list.' },
        { say: 'Open Input/Output.', key: 'exe', screen: { bar: 'Input/Output', lines: ['>MathI/MathO', 'MathI/DecimalO', 'LineI/LineO', 'LineI/DecimalO'] }, why: 'MathI/MathO writes fractions, roots and pi the way a textbook does.' },
        { say: 'Choose MathI/MathO (the first one).', key: 'exe', screen: { bar: 'Calc Settings', lines: ['Input/Output', '>Angle Unit', '...', ''] }, why: 'Now fractions appear as fractions, and you can type them that way.' },
        { say: 'Open Angle Unit.', key: 'exe', screen: { bar: 'Angle Unit', lines: ['>Degree', 'Radian', 'Gradian'] }, why: 'GCSE trigonometry is in degrees, so Degree must be chosen.' },
        { say: 'Choose Degree (the first one).', key: 'exe', screen: { bar: 'Calc Settings', lines: ['Input/Output', '>Angle Unit', '...', ''] }, why: 'Done: degrees are on.' },
        { say: 'Leave the menu and clear the screen.', key: 'ac', screen: { bar: 'Math  D', lines: ['', '', '', ''] }, why: 'The top of the screen now shows the setting you chose.' },
        { say: 'Test it: press sin.', key: 'sin', screen: { bar: 'Math  D', lines: ['sin(', '', '', ''] }, why: 'A quick test beats trusting the screen.' },
        { say: 'Type 3.', key: '3', screen: { bar: 'Math  D', lines: ['sin(3', '', '', ''] }, why: 'We will test sin 30.' },
        { say: 'Type 0.', key: '0', screen: { bar: 'Math  D', lines: ['sin(30', '', '', ''] }, why: 'sin 30 is exactly 0.5 in degrees.' },
        { say: 'Press EXE for the answer.', key: 'exe', screen: { bar: 'Math  D', lines: ['sin(30)', '', '', '            1/2'] }, why: 'In degrees you see 1/2 (0.5). If you saw -0.988 the calculator was in radians.' }
      ]
    },
    'cw-reset': {
      id: 'cw-reset', model: 'cw', topic: 'setup', title: 'Clear what a previous user left',
      source: 'Casio fx-83GT CW / fx-85GT CW guide: Initializing the Calculator (Reset: Settings & Data, Initialize All)',
      verified: false,
      assumes: 'The key that opens the SETTINGS menu, the cursor keys and EXE moving through Reset and Yes, and the place of each key are assumed; the item names and what each reset clears come from the guide.',
      start: { bar: 'Math  D', lines: ['', '', '', ''] },
      steps: [
        { say: 'Open the settings menu.', key: 'settings', screen: { bar: 'SETTINGS', lines: ['>Calc Settings', 'System Settings', 'Reset', 'Get Started'] }, why: 'Reset is in the same menu as the other settings.' },
        { say: 'Move down to System Settings.', key: 'down', screen: { bar: 'SETTINGS', lines: ['Calc Settings', '>System Settings', 'Reset', 'Get Started'] }, why: 'The highlight shows where you are.' },
        { say: 'Move down to Reset.', key: 'down', screen: { bar: 'SETTINGS', lines: ['Calc Settings', 'System Settings', '>Reset', 'Get Started'] }, why: 'Reset is the third item.' },
        { say: 'Open Reset.', key: 'exe', screen: { bar: 'Reset', lines: ['>Settings & Data', 'Variable Memory', 'Initialize All'] }, why: 'Settings & Data puts the settings back and clears stored data; Initialize All also clears the variable memory.' },
        { say: 'Choose Settings & Data.', key: 'exe', screen: { bar: 'Reset', lines: ['Reset settings and data?', '', '>Yes', 'No'] }, why: 'It asks first, because it cannot be undone.' },
        { say: 'Confirm with Yes.', key: 'exe', screen: { bar: 'Math  D', lines: ['', '', '', ''] }, why: 'Back to the starting set-up. Check Input/Output and Angle Unit again if the paper needs something else.' }
      ]
    }
  };

  // ---- practice banks: every answer computed, ids from the content so they are stable ----
  var FUNCS = { sin: Math.sin, cos: Math.cos, tan: Math.tan };
  var ANGLES = [30, 45, 60, 120, 150, 210, 225, 300];
  function val(fn, deg, mode) { return FUNCS[fn](mode === 'Degree' ? deg * Math.PI / 180 : deg); }
  function r4(v) { return Math.round(v * 10000) / 10000; }
  function fmt4(v) { return String(r4(v)); }
  function tie(v) { var x = Math.abs(v) * 10000; return Math.abs(x - Math.floor(x) - 0.5) < 1e-6; }
  function setupBank() {
    var out = [];
    ['sin', 'cos', 'tan'].forEach(function (fn) {
      ANGLES.forEach(function (a) {
        var d = val(fn, a, 'Degree'), rd = val(fn, a, 'Radian');
        if (!isFinite(d) || !isFinite(rd) || Math.abs(d) > 50 || Math.abs(rd) > 50 || tie(d) || tie(rd) || r4(d) === r4(rd)) return;
        ['Degree', 'Radian'].forEach(function (mode) {
          var v = mode === 'Degree' ? d : rd;
          out.push({
            id: 'su-A-' + fn + '-' + a + '-' + mode.toLowerCase(), type: 'mc',
            q: 'You press ' + fn + '(' + a + ') and the screen shows ' + fmt4(v) + '. Which angle unit is the calculator using?',
            opts: ['Degree', 'Radian'], answer: mode,
            explain: 'In degrees ' + fn + '(' + a + ') is ' + fmt4(d) + '; in radians it is ' + fmt4(rd) + '. Yours matches ' + mode.toLowerCase() + 's.'
          });
          out.push({
            id: 'su-B-' + fn + '-' + a + '-' + mode.toLowerCase(), type: 'num',
            q: 'The angle unit is ' + mode + '. You press ' + fn + '(' + a + ') and EXE. What does the screen show? Give your answer to 4 decimal places.',
            answer: r4(v), dp: 4,
            explain: 'With ' + mode.toLowerCase() + 's on, ' + fn + '(' + a + ') = ' + fmt4(v) + ' (the other unit would give ' + fmt4(mode === 'Degree' ? rd : d) + ').'
          });
        });
      });
    });
    return out;
  }
  var BANKS = { setup: setupBank };
  window.MaffsCalcData = {
    GUIDE: GUIDE, MODELS: MODELS, TOPICS: TOPICS, WALKTHROUGHS: WALKTHROUGHS,
    bank: function (topic) { return BANKS[topic](); }
  };
})();
