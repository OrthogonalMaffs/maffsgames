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
  var MODELS = [{ id: 'cw', name: 'fx-83GT CW and fx-85GT CW', guide: GUIDE, topics: ['setup', 'table', 'stats'] }];
  var TOPICS = {
    setup: { title: 'Set-up check', blurb: 'Before any calculator paper: fractions as fractions, degrees not radians, and clearing what a previous user left.' },
    table: { title: 'Table mode', blurb: 'A table of values for f(x) from a start, an end and a step, and f(x) beside g(x).' },
    stats: { title: 'Statistics mode', blurb: 'Mean and standard deviation of a list, then from a frequency table.' }
  };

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


  // ---- Table and Statistics (PR 2). Keys are assumed as above; each says what it assumes. ----
  function sc(bar, lines) { return { bar: bar, lines: lines }; }
  var HOME_APPS = ['Calculate', 'Statistics', 'Table', '...'];
  function homeLines(sel) { return HOME_APPS.map(function (a, n) { return (n === sel ? '>' : '') + a; }); }
  var TOOLS_T = function (sel) { return ['Table Type', 'Define f(x)/g(x)', 'Table Range', 'Edit'].map(function (a, n) { return (n === sel ? '>' : '') + a; }); };
  var SRC_TABLE = 'Casio fx-83GT CW / fx-85GT CW guide: Creating a Number Table (Table app: Table Type, Define f(x)/g(x), Table Range)';
  var ASSUME_APP = 'The HOME key, the order of the app icons, the TOOLS key and the cursor keys and EXE moving through the menus are assumed; the menu item names and the Table Range entries come from the guide.';
  WALKTHROUGHS['cw-table-f'] = {
    id: 'cw-table-f', model: 'cw', topic: 'table', title: 'A table of values for f(x)', source: SRC_TABLE, verified: false,
    assumes: ASSUME_APP + ' How the Start, End and Step boxes are laid out on screen is assumed.',
    start: sc('Math  D', ['', '', '', '']),
    steps: [
      { say: 'Go to the HOME screen.', key: 'home', screen: sc('HOME', homeLines(0)), why: 'The apps are chosen from the HOME screen.' },
      { say: 'Move down to Statistics.', key: 'down', screen: sc('HOME', homeLines(1)), why: 'The highlight moves one app.' },
      { say: 'Move down to Table.', key: 'down', screen: sc('HOME', homeLines(2)), why: 'Table is the one we want.' },
      { say: 'Open the Table app.', key: 'exe', screen: sc('Table', ['x      f(x)', '', '', '']), why: 'It starts with f(x) only, which is what we want.' },
      { say: 'Open the TOOLS menu.', key: 'tools', screen: sc('TOOLS', TOOLS_T(0)), why: 'Everything in Table mode is set from here.' },
      { say: 'Move down to Define f(x)/g(x).', key: 'down', screen: sc('TOOLS', TOOLS_T(1)), why: 'First we tell it the rule.' },
      { say: 'Open it.', key: 'exe', screen: sc('Define', ['>Define f(x)', 'Define g(x)', '', '']), why: 'We are defining f(x) first.' },
      { say: 'Choose Define f(x).', key: 'exe', screen: sc('Define f(x)', ['f(x)=', '', '', '']), why: 'Now type the rule: f(x) = x\u00B2 + 1.' },
      { say: 'Type x.', key: 'x', screen: sc('Define f(x)', ['f(x)=x', '', '', '']), why: 'The x key puts the variable in.' },
      { say: 'Square it.', key: 'square', screen: sc('Define f(x)', ['f(x)=x\u00B2', '', '', '']), why: 'x\u00B2.' },
      { say: 'Add.', key: 'plus', screen: sc('Define f(x)', ['f(x)=x\u00B2+', '', '', '']), why: 'x\u00B2 +' },
      { say: 'Type 1.', key: '1', screen: sc('Define f(x)', ['f(x)=x\u00B2+1', '', '', '']), why: 'The rule is complete.' },
      { say: 'Press EXE to save it.', key: 'exe', screen: sc('Table', ['x      f(x)', '', '', '']), why: 'f(x) is saved. Next, which x values.' },
      { say: 'Open the TOOLS menu again.', key: 'tools', screen: sc('TOOLS', TOOLS_T(0)), why: 'The x values are set from here too.' },
      { say: 'Move down to Define f(x)/g(x).', key: 'down', screen: sc('TOOLS', TOOLS_T(1)), why: 'One more to go.' },
      { say: 'Move down to Table Range.', key: 'down', screen: sc('TOOLS', TOOLS_T(2)), why: 'Table Range holds Start, End and Step.' },
      { say: 'Open Table Range.', key: 'exe', screen: sc('Table Range', ['Start:', 'End:', 'Step:', '']), why: 'Three boxes: where the table starts, where it stops and how far it goes each time.' },
      { say: 'Type the Start: 1.', key: '1', screen: sc('Table Range', ['Start:1', 'End:', 'Step:', '']), why: 'The first x value.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Table Range', ['Start:1', 'End:', 'Step:', '']), why: 'EXE moves to the next box.' },
      { say: 'Type the End: 5.', key: '5', screen: sc('Table Range', ['Start:1', 'End:5', 'Step:', '']), why: 'The last x value.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Table Range', ['Start:1', 'End:5', 'Step:', '']), why: 'On to the Step.' },
      { say: 'Type the Step: 1.', key: '1', screen: sc('Table Range', ['Start:1', 'End:5', 'Step:1', '']), why: 'x goes up by 1 each row.' },
      { say: 'Press EXE to see the table.', key: 'exe', screen: sc('Table', ['x      f(x)', '1      2', '2      5', '3      10', '4      17', '5      26']), why: 'Each row is x and then x\u00B2 + 1. Read your answer along the row.' }
    ]
  };
  WALKTHROUGHS['cw-table-fg'] = {
    id: 'cw-table-fg', model: 'cw', topic: 'table', title: 'f(x) and g(x) together', source: SRC_TABLE, verified: false,
    assumes: ASSUME_APP + ' The guide says the Table Type menu offers f(x)/g(x), f(x) and g(x); where the highlight starts and the order are assumed, and Jon checks what this calculator shows.',
    start: sc('Table', ['x      f(x)', '1      2', '2      5', '3      10']),
    steps: [
      { say: 'Open the TOOLS menu.', key: 'tools', screen: sc('TOOLS', TOOLS_T(0)), why: 'We start with f(x) = x\u00B2 + 1 already in the table.' },
      { say: 'Open Table Type.', key: 'exe', screen: sc('Table Type', ['f(x)/g(x)', '>f(x)', 'g(x)', '']), why: 'It is on f(x) only at the moment.' },
      { say: 'Move up to f(x)/g(x).', key: 'up', screen: sc('Table Type', ['>f(x)/g(x)', 'f(x)', 'g(x)', '']), why: 'f(x)/g(x) shows both columns.' },
      { say: 'Choose it.', key: 'exe', screen: sc('Table', ['x      f(x)    g(x)', '', '', '']), why: 'A g(x) column has appeared, but g(x) is not defined yet.' },
      { say: 'Open the TOOLS menu.', key: 'tools', screen: sc('TOOLS', TOOLS_T(0)), why: 'Now give g(x) its rule.' },
      { say: 'Move down to Define f(x)/g(x).', key: 'down', screen: sc('TOOLS', TOOLS_T(1)), why: 'The same place as before.' },
      { say: 'Open it.', key: 'exe', screen: sc('Define', ['>Define f(x)', 'Define g(x)', '', '']), why: 'This time we want g(x).' },
      { say: 'Move down to Define g(x).', key: 'down', screen: sc('Define', ['Define f(x)', '>Define g(x)', '', '']), why: 'The second one.' },
      { say: 'Choose Define g(x).', key: 'exe', screen: sc('Define g(x)', ['g(x)=', '', '', '']), why: 'Type g(x) = x + 3.' },
      { say: 'Type x.', key: 'x', screen: sc('Define g(x)', ['g(x)=x', '', '', '']), why: 'The variable.' },
      { say: 'Add.', key: 'plus', screen: sc('Define g(x)', ['g(x)=x+', '', '', '']), why: 'x +' },
      { say: 'Type 3.', key: '3', screen: sc('Define g(x)', ['g(x)=x+3', '', '', '']), why: 'The rule is complete.' },
      { say: 'Press EXE to see both columns.', key: 'exe', screen: sc('Table', ['x   f(x)   g(x)', '1   2      4', '2   5      5', '3   10     6', '4   17     7']), why: 'Look along the rows: at x = 2 both columns say 5, so f(x) = g(x) there.' }
    ]
  };
  var SRC_STATS = 'Casio fx-83GT CW / fx-85GT CW guide: Statistical Calculations (Statistics app: 1-Variable, the Statistics Editor, Frequency on the TOOLS menu, 1-Var Results)';
  var ASSUME_STATS = 'The HOME key, the order of the app icons, the TOOLS and OPTN keys, EXE moving down the editor and the key places are assumed; the item names (1-Variable, Frequency > On, 1-Var Results) and the result names (mean, population and sample standard deviation, n, sum of x) come from the guide. How the 1-Var Results screen is laid out is assumed.';
  WALKTHROUGHS['cw-stats-list'] = {
    id: 'cw-stats-list', model: 'cw', topic: 'stats', title: 'Mean and standard deviation of a list', source: SRC_STATS, verified: false,
    assumes: ASSUME_STATS,
    start: sc('Math  D', ['', '', '', '']),
    steps: [
      { say: 'Go to the HOME screen.', key: 'home', screen: sc('HOME', homeLines(0)), why: 'Choose the app here.' },
      { say: 'Move down to Statistics.', key: 'down', screen: sc('HOME', homeLines(1)), why: 'Statistics is the second app.' },
      { say: 'Open the Statistics app.', key: 'exe', screen: sc('Statistics', ['>1-Variable', '2-Variable', '', '']), why: '1-Variable is for one list of numbers.' },
      { say: 'Choose 1-Variable.', key: 'exe', screen: sc('Stat Editor', ['x', '', '', '']), why: 'The editor is a column to type the data into. Our data: 2, 4, 4, 6, 9.' },
      { say: 'Type 2, then EXE.', key: '2', screen: sc('Stat Editor', ['x', '2', '', '']), why: 'Type the number first.' },
      { say: 'Press EXE to store it.', key: 'exe', screen: sc('Stat Editor', ['x', '2', '', '']), why: 'EXE stores it and moves to the next row.' },
      { say: 'Type 4.', key: '4', screen: sc('Stat Editor', ['x', '2', '4', '']), why: 'The second value.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x', '2', '4', '']), why: 'Stored.' },
      { say: 'Type 4 again.', key: '4', screen: sc('Stat Editor', ['x', '2', '4', '4']), why: 'A repeated value is typed again.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x', '2', '4', '4']), why: 'Stored.' },
      { say: 'Type 6.', key: '6', screen: sc('Stat Editor', ['x', '2', '4', '4', '6']), why: 'The fourth value.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x', '2', '4', '4', '6']), why: 'Stored.' },
      { say: 'Type 9.', key: '9', screen: sc('Stat Editor', ['x', '2', '4', '4', '6', '9']), why: 'The last value.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x', '2', '4', '4', '6', '9']), why: 'All five are stored. Check the column against your list before going on.' },
      { say: 'Open the OPTN menu.', key: 'optn', screen: sc('OPTN', ['>1-Var Results', 'Statistics Calc', '', '']), why: 'The results are under OPTN.' },
      { say: 'Choose 1-Var Results.', key: 'exe', screen: sc('1-Var Results', ['mean = 5', 'pop. sd (\u03C3x) = 2.3664', 'sample sd (sx) = 2.6458', 'n = 5', 'sum x = 25']), why: 'Pick the one the question asks for. \u03C3x divides by n; sx divides by n \u2212 1. If the question just says "standard deviation", look at which your exam board uses.' }
    ]
  };
  WALKTHROUGHS['cw-stats-freq'] = {
    id: 'cw-stats-freq', model: 'cw', topic: 'stats', title: 'From a frequency table', source: SRC_STATS, verified: false,
    assumes: ASSUME_STATS + ' How the cursor gets to the Freq column after the x values is assumed.',
    start: sc('Math  D', ['', '', '', '']),
    steps: [
      { say: 'Go to the HOME screen.', key: 'home', screen: sc('HOME', homeLines(0)), why: 'Choose the app here.' },
      { say: 'Move down to Statistics.', key: 'down', screen: sc('HOME', homeLines(1)), why: 'Statistics is the second app.' },
      { say: 'Open the Statistics app.', key: 'exe', screen: sc('Statistics', ['>1-Variable', '2-Variable', '', '']), why: 'Our table: x = 1, 2, 3 with frequencies 2, 5, 3.' },
      { say: 'Choose 1-Variable.', key: 'exe', screen: sc('Stat Editor', ['x', '', '', '']), why: 'There is only an x column so far.' },
      { say: 'Open the TOOLS menu.', key: 'tools', screen: sc('TOOLS', ['>Frequency', '...', '', '']), why: 'The frequency column is switched on from here, and before you type any data.' },
      { say: 'Choose Frequency.', key: 'exe', screen: sc('Frequency', ['>On', 'Off', '', '']), why: 'Changing it clears anything already typed, which is why it comes first.' },
      { say: 'Choose On.', key: 'exe', screen: sc('Stat Editor', ['x     Freq', '', '', '']), why: 'A Freq column has appeared beside x.' },
      { say: 'Type 1, then EXE.', key: '1', screen: sc('Stat Editor', ['x     Freq', '1', '', '']), why: 'The first x value.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x     Freq', '1', '', '']), why: 'Stored.' },
      { say: 'Type 2.', key: '2', screen: sc('Stat Editor', ['x     Freq', '1', '2', '']), why: 'The second.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x     Freq', '1', '2', '']), why: 'Stored.' },
      { say: 'Type 3.', key: '3', screen: sc('Stat Editor', ['x     Freq', '1', '2', '3']), why: 'The third.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x     Freq', '1', '2', '3']), why: 'All the x values are in.' },
      { say: 'Move right to the Freq column.', key: 'right', screen: sc('Stat Editor', ['x     Freq', '1      >', '2', '3']), why: 'Now the frequencies, in the same order.' },
      { say: 'Type 2.', key: '2', screen: sc('Stat Editor', ['x     Freq', '1      2', '2', '3']), why: 'x = 1 happens 2 times.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x     Freq', '1      2', '2', '3']), why: 'Stored.' },
      { say: 'Type 5.', key: '5', screen: sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3']), why: 'x = 2 happens 5 times.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3']), why: 'Stored.' },
      { say: 'Type 3.', key: '3', screen: sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3      3']), why: 'x = 3 happens 3 times.' },
      { say: 'Press EXE.', key: 'exe', screen: sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3      3']), why: 'The table is in. Check it against the question.' },
      { say: 'Open the OPTN menu.', key: 'optn', screen: sc('OPTN', ['>1-Var Results', 'Statistics Calc', '', '']), why: 'Same place as before.' },
      { say: 'Choose 1-Var Results.', key: 'exe', screen: sc('1-Var Results', ['mean = 2.1', 'pop. sd (\u03C3x) = 0.7', 'sample sd (sx) = 0.7379', 'n = 10', 'sum x = 21']), why: 'n is the total frequency (10), and sum x counts each value as often as it happens (2 + 10 + 9).' }
    ]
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

  // ---- Table bank: f(x) and g(x) are printed as words and read back by the verifier ----
  function rng(seed) { var a = seed; return function () { a = (a + 0x6D2B79F5) | 0; var t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function poly(a2, a1, a0) {
    var out = '', parts = [[a2, 'x\u00B2'], [a1, 'x'], [a0, '']];
    parts.forEach(function (p) {
      var c = p[0], v = p[1]; if (c === 0) return;
      var mag = Math.abs(c), body = (v && mag === 1) ? v : String(mag) + v;
      if (out === '') out = (c < 0 ? '\u2212' : '') + body; else out += (c < 0 ? ' \u2212 ' : ' + ') + body;
    });
    return out;
  }
  function pv(c, x) { return c[0] * x * x + c[1] * x + c[2]; }
  function xs(s, e, d) { var out = [], n = Math.round((e - s) / d); for (var i = 0; i <= n; i++) out.push(s + i * d); return out; }
  function tableBank() {
    var R = rng(2112), out = [];
    var rangesList = [[1, 6, 1], [0, 5, 1], [-3, 3, 1], [0, 10, 2], [1, 4, 0.5], [-2, 2, 0.5], [2, 12, 2], [0, 3, 0.5]];
    var fs = [[1, 0, 1], [2, 0, -3], [1, 2, 0], [1, -3, 2], [0, 3, 2], [0, -2, 9], [3, 0, 1], [1, 0, -4]];
    var gs = [[0, 1, 3], [0, 2, 1], [0, 1, 0], [0, 3, -2]];
    var n = 0;
    fs.forEach(function (f, fi) {
      rangesList.forEach(function (rg, ri) {
        if ((fi * 3 + ri) % 2) return;
        var s = rg[0], e = rg[1], d = rg[2], list = xs(s, e, d);
        var fx = 'f(x) = ' + poly(f[0], f[1], f[2]);
        var tbl = 'The table starts at x = ' + s + ', ends at x = ' + e + ' and goes up in steps of ' + d + '.';
        var k = list[1 + Math.floor(R() * (list.length - 2))];
        out.push({ id: 'tb-R-' + (n++), type: 'num', q: fx + '. ' + tbl + ' What is f(x) when x = ' + k + '?', answer: pv(f, k),
          explain: 'Put x = ' + k + ' into ' + poly(f[0], f[1], f[2]) + ' and you get ' + pv(f, k) + '. It is the same number the table shows in that row.' });
        out.push({ id: 'tb-N-' + (n++), type: 'num', q: fx + '. ' + tbl + ' How many rows does the table have?', answer: list.length,
          explain: 'From ' + s + ' to ' + e + ' in steps of ' + d + ' is ' + list.length + ' values of x (count the first one too).' });
        gs.forEach(function (g) {
          var hit = list.filter(function (x) { return pv(f, x) === pv(g, x); });
          if (hit.length !== 1) return;
          out.push({ id: 'tb-G-' + (n++), type: 'num', q: fx + ' and g(x) = ' + poly(g[0], g[1], g[2]) + '. ' + tbl + ' For which value of x in the table do f(x) and g(x) give the same value?', answer: hit[0],
            explain: 'Look along the rows of the f(x)/g(x) table for the row where both columns match: x = ' + hit[0] + ', where both are ' + pv(f, hit[0]) + '.' });
        });
      });
    });
    return out;
  }
  // ---- Statistics bank ----
  function sdOf(vals, freqs, sample) {
    var n = 0, sx = 0, i; for (i = 0; i < vals.length; i++) { n += freqs[i]; sx += vals[i] * freqs[i]; }
    var m = sx / n, ss = 0; for (i = 0; i < vals.length; i++) ss += freqs[i] * (vals[i] - m) * (vals[i] - m);
    return Math.sqrt(ss / (sample ? n - 1 : n));
  }
  function statsBank() {
    var R = rng(4711), out = [], sets = [], i, j;
    for (i = 0; i < 8; i++) { var len = 5 + Math.floor(R() * 4), v = []; for (j = 0; j < len; j++) v.push(1 + Math.floor(R() * 20)); sets.push({ kind: 'L', v: v, f: v.map(function () { return 1; }) }); }
    for (i = 0; i < 8; i++) { var k = 3 + Math.floor(R() * 3), start = 1 + Math.floor(R() * 5), step = 1 + Math.floor(R() * 3), v2 = [], f2 = []; for (j = 0; j < k; j++) { v2.push(start + j * step); f2.push(1 + Math.floor(R() * 6)); } sets.push({ kind: 'F', v: v2, f: f2 }); }
    var QS = [['mean', 'the mean (x\u0304)'], ['n', 'n'], ['sum', 'the sum \u03A3x'], ['pop', 'the population standard deviation \u03C3x'], ['samp', 'the sample standard deviation sx']];
    sets.forEach(function (st, si) {
      var n = st.f.reduce(function (a, b) { return a + b; }, 0), sum = st.v.reduce(function (a, x, q) { return a + x * st.f[q]; }, 0);
      var data = st.kind === 'L' ? 'Data: ' + st.v.join(', ') + '.' : 'Frequency table: x = ' + st.v.join(', ') + ' with Freq = ' + st.f.join(', ') + '.';
      QS.forEach(function (qq) {
        var ans, dp = null;
        if (qq[0] === 'n') ans = n; else if (qq[0] === 'sum') ans = sum;
        else { var raw = qq[0] === 'mean' ? sum / n : sdOf(st.v, st.f, qq[0] === 'samp'); var x4 = Math.abs(raw) * 10000; if (Math.abs(x4 - Math.floor(x4) - 0.5) < 1e-6) return; ans = Math.round(raw * 10000) / 10000; dp = 4; }
        var it = { id: 'st-' + si + '-' + qq[0], type: 'num', q: data + ' Use 1-Variable statistics. What is ' + qq[1] + '?' + (dp ? ' Give your answer to 4 decimal places.' : ''), answer: ans,
          explain: 'The calculator\u2019s 1-Var Results screen gives ' + qq[1] + ' = ' + ans + (dp ? ' (to 4 d.p.)' : '') + '.' };
        if (dp) it.dp = dp;
        out.push(it);
      });
    });
    return out;
  }
  var BANKS = { setup: setupBank, table: tableBank, stats: statsBank };
  window.MaffsCalcData = {
    GUIDE: GUIDE, MODELS: MODELS, TOPICS: TOPICS, WALKTHROUGHS: WALKTHROUGHS,
    bank: function (topic) { return BANKS[topic](); }
  };
})();
