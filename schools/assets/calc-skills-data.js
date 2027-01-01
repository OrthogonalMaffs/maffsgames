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
  var GUIDE_X = 'https://support.casio.com/global/en/calc/manual/fx-83GTX_85GTX_en/';
  var MODELS = [
    { id: 'cw', name: 'fx-83GT CW and fx-85GT CW', guide: GUIDE, topics: ['setup', 'table', 'stats'] },
    { id: 'x', name: 'fx-83GT X and fx-85GT X', guide: GUIDE_X, topics: ['setup', 'table', 'stats'] }
  ];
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

  // ---- fx-83GT X / fx-85GT X (CALC-SKILLS-2, 31 Dec 2026). Read from Casio's online guide (GUIDE_X): every key NAME and the
  // order of every key press below is the guide's (its key pictures were read one by one). What the guide does not say, the
  // LCD drawing of each screen and the places of the keys, is ASSUMED, and each walkthrough says so. verified:false until
  // Jon has pressed every key on his calculator. ----
  var XB = 'Math  D', XS = 'S  Math  D';
  function xst(say, key, screen, why) { return { say: say, key: key, screen: screen, why: why }; }
  function blank() { return sc(XB, ['', '', '', '']); }
  var X_MENU = function (sel) { return ['Calculate', 'Statistics', 'Table', 'Ratio'].map(function (a, n) { return (n === sel ? '>' : '') + a; }); };
  var X_SETUP = ['1:Input/Output', '2:Angle Unit', '3:Number Format', '4:Fraction Result'];
  var X_SETUP2 = ['1:Statistics', '2:Table', '3:Recurring Dec', '4:Decimal Mark'];
  var X_RANGE = function (a, b, c) { return sc('Table Range', ['Start:' + a, 'End:' + b, 'Step:' + c, '']); };
  var SRC_X_SETUP = 'Casio fx-83GT X / fx-85GT X guide: Configuring the Calculator Setup (SETUP: Input/Output, Angle Unit)';
  var SRC_X_RESET = 'Casio fx-83GT X / fx-85GT X guide: Initializing the Calculator (SHIFT 9 RESET, Initialize All)';
  var SRC_X_TABLE = 'Casio fx-83GT X / fx-85GT X guide: Creating a Number Table (Table mode, Table Range: Start, End, Step; SETUP Table: f(x) or f(x),g(x))';
  var SRC_X_STATS = 'Casio fx-83GT X / fx-85GT X guide: Statistical Calculations (Statistics mode, 1-Variable, Statistics Editor, Freq column from SETUP, OPTN Variable)';
  var A_X = 'The guide gives every key name and the order of presses. Assumed: the places of the keys on the drawn pad, the drawing of each screen (the real one is shown only as a picture in the guide) and whether the calculator returns to the calculation screen after each setting.';
  WALKTHROUGHS['x-setup-check'] = {
    id: 'x-setup-check', model: 'x', topic: 'setup', title: 'Check the set-up', source: SRC_X_SETUP, verified: false,
    assumes: A_X + ' The SETUP menu is drawn as a list of its first four items (the guide names Input/Output, Angle Unit, Number Format and Fraction Result in that order).',
    start: blank(),
    steps: [
      xst('Press SHIFT.', 'shift', sc(XS, ['', '', '', '']), 'The SETUP menu is the SHIFT function of the MENU key.'),
      xst('Press MENU to open SETUP.', 'menu', sc('SETUP', X_SETUP), 'A previous user may have changed these, so look before you start.'),
      xst('Choose 1 (Input/Output).', '1', sc('Input/Output', ['1:MathI/MathO', '2:MathI/DecimalO', '3:LineI/LineO', '4:LineI/DecimalO']), 'MathI/MathO writes fractions, roots and pi the way a textbook does.'),
      xst('Choose 1 (MathI/MathO).', '1', blank(), 'Now fractions appear as fractions, and you can type them that way.'),
      xst('Press SHIFT again.', 'shift', sc(XS, ['', '', '', '']), 'Back to the SETUP menu for the angle unit.'),
      xst('Press MENU to open SETUP.', 'menu', sc('SETUP', X_SETUP), 'The same menu.'),
      xst('Choose 2 (Angle Unit).', '2', sc('Angle Unit', ['1:Degree', '2:Radian', '3:Gradian', '']), 'GCSE trigonometry is in degrees, so Degree must be chosen.'),
      xst('Choose 1 (Degree).', '1', blank(), 'Degrees are on. The top of the screen shows a D for Degree.'),
      xst('Test it: press sin.', 'sin', sc(XB, ['sin(', '', '', '']), 'A quick test beats trusting the screen.'),
      xst('Type 3.', '3', sc(XB, ['sin(3', '', '', '']), 'We will test sin 30.'),
      xst('Type 0.', '0', sc(XB, ['sin(30', '', '', '']), 'sin 30 is exactly 0.5 in degrees.'),
      xst('Close the bracket.', 'rpar', sc(XB, ['sin(30)', '', '', '']), 'The guide closes the bracket in its own sin examples.'),
      xst('Press = for the answer.', 'exe', sc(XB, ['sin(30)', '', '', '            1/2']), 'In degrees you see 1/2 (0.5). If you saw -0.988 the calculator was in radians.')
    ]
  };
  WALKTHROUGHS['x-reset'] = {
    id: 'x-reset', model: 'x', topic: 'setup', title: 'Clear what a previous user left', source: SRC_X_RESET, verified: false,
    assumes: A_X + ' The RESET menu has Setup Data, Memory and Initialize All; the guide gives Initialize All as key 3 and Setup Data as the first item, and the middle item is assumed to be Memory.',
    start: blank(),
    steps: [
      xst('Press SHIFT.', 'shift', sc(XS, ['', '', '', '']), 'RESET is the SHIFT function of the 9 key.'),
      xst('Press 9 (RESET).', '9', sc('RESET', ['1:Setup Data', '2:Memory', '3:Initialize All', '']), 'Setup Data puts the settings back; Initialize All also clears everything in memory.'),
      xst('Choose 3 (Initialize All).', '3', sc('Initialize All', ['Reset everything?', '', '=:Yes', 'AC:Cancel']), 'It asks first, because it cannot be undone.'),
      xst('Confirm with = (Yes).', 'exe', blank(), 'Back to the starting set-up: MathI/MathO, Degree. Check them again if the paper needs something else.')
    ]
  };
  WALKTHROUGHS['x-table-f'] = {
    id: 'x-table-f', model: 'x', topic: 'table', title: 'A table of values for f(x)', source: SRC_X_TABLE, verified: false,
    assumes: A_X + ' The MENU screen is drawn as a list of the four modes the guide names (Calculate, Statistics, Table, Ratio) and moved with the down key; the real one shows icons. The second page of SETUP is drawn as Statistics, Table, Recurring Dec, Decimal Mark. The guide\u2019s example ends the Step with = and then = once more to show the table.',
    start: blank(),
    steps: [
      xst('Press SHIFT.', 'shift', sc(XS, ['', '', '', '']), 'First choose to show f(x) only.'),
      xst('Press MENU to open SETUP.', 'menu', sc('SETUP', X_SETUP), 'SETUP again.'),
      xst('Scroll down to the next page.', 'down', sc('SETUP', X_SETUP2), 'Table is on the second page.'),
      xst('Choose 2 (Table).', '2', sc('Table', ['1:f(x)', '2:f(x),g(x)', '', '']), 'The calculator starts with both f(x) and g(x).'),
      xst('Choose 1 (f(x)).', '1', blank(), 'Now the table will have one rule only.'),
      xst('Press MENU.', 'menu', sc('MENU', X_MENU(0)), 'Modes are chosen from here.'),
      xst('Move down to Statistics.', 'down', sc('MENU', X_MENU(1)), 'The highlight moves one mode.'),
      xst('Move down to Table.', 'down', sc('MENU', X_MENU(2)), 'Table is the one we want.'),
      xst('Press = to open Table mode.', 'exe', sc('Table', ['f(x)=', '', '', '']), 'Now type the rule: f(x) = x\u00B2 + 1.'),
      xst('Press ALPHA.', 'alpha', sc('A  Table', ['f(x)=', '', '', '']), 'The x is typed with ALPHA and then the ) key.'),
      xst('Press ) to type x.', 'rpar', sc('Table', ['f(x)=x', '', '', '']), 'The guide says to use this x, never another letter.'),
      xst('Square it.', 'square', sc('Table', ['f(x)=x\u00B2', '', '', '']), 'x\u00B2.'),
      xst('Add.', 'plus', sc('Table', ['f(x)=x\u00B2+', '', '', '']), 'x\u00B2 +'),
      xst('Type 1.', '1', sc('Table', ['f(x)=x\u00B2+1', '', '', '']), 'The rule is complete.'),
      xst('Press = to save it.', 'exe', X_RANGE(1, 5, 1), 'The Table Range box appears: where the table starts, where it stops and how far it goes each time. The guide says the starting values are 1, 5 and 1.'),
      xst('Type the Start: 1.', '1', X_RANGE(1, 5, 1), 'The first x value.'),
      xst('Press =.', 'exe', X_RANGE(1, 5, 1), 'Stored; on to the End.'),
      xst('Type the End: 5.', '5', X_RANGE(1, 5, 1), 'The last x value.'),
      xst('Press =.', 'exe', X_RANGE(1, 5, 1), 'Stored; on to the Step.'),
      xst('Type the Step: 1.', '1', X_RANGE(1, 5, 1), 'x goes up by 1 each row.'),
      xst('Press =.', 'exe', X_RANGE(1, 5, 1), 'Stored.'),
      xst('Press = to see the table.', 'exe', sc('Table', ['x      f(x)', '1      2', '2      5', '3      10', '4      17', '5      26']), 'Each row is x and then x\u00B2 + 1. Read your answer along the row. AC takes you back to the rule.')
    ]
  };
  WALKTHROUGHS['x-table-fg'] = {
    id: 'x-table-fg', model: 'x', topic: 'table', title: 'f(x) and g(x) together', source: SRC_X_TABLE, verified: false,
    assumes: A_X + ' This uses the starting Table setting, f(x),g(x); if you have chosen f(x) only, SETUP, Table, 2 puts it back. The MENU screen is drawn as a list moved with the down key. How the calculator asks for g(x) after f(x) is assumed.',
    start: blank(),
    steps: [
      xst('Press MENU.', 'menu', sc('MENU', X_MENU(0)), 'Modes are chosen from here.'),
      xst('Move down to Statistics.', 'down', sc('MENU', X_MENU(1)), 'The highlight moves one mode.'),
      xst('Move down to Table.', 'down', sc('MENU', X_MENU(2)), 'Table is the one we want.'),
      xst('Press = to open Table mode.', 'exe', sc('Table', ['f(x)=', '', '', '']), 'f(x) first: x\u00B2 + 1.'),
      xst('Press ALPHA.', 'alpha', sc('A  Table', ['f(x)=', '', '', '']), 'x is ALPHA then ).'),
      xst('Press ) to type x.', 'rpar', sc('Table', ['f(x)=x', '', '', '']), 'The variable.'),
      xst('Square it.', 'square', sc('Table', ['f(x)=x\u00B2', '', '', '']), 'x\u00B2.'),
      xst('Add.', 'plus', sc('Table', ['f(x)=x\u00B2+', '', '', '']), 'x\u00B2 +'),
      xst('Type 1.', '1', sc('Table', ['f(x)=x\u00B2+1', '', '', '']), 'f(x) is complete.'),
      xst('Press = to save f(x).', 'exe', sc('Table', ['g(x)=', '', '', '']), 'Now g(x) = x + 3.'),
      xst('Press ALPHA.', 'alpha', sc('A  Table', ['g(x)=', '', '', '']), 'x again.'),
      xst('Press ) to type x.', 'rpar', sc('Table', ['g(x)=x', '', '', '']), 'The variable.'),
      xst('Add.', 'plus', sc('Table', ['g(x)=x+', '', '', '']), 'x +'),
      xst('Type 3.', '3', sc('Table', ['g(x)=x+3', '', '', '']), 'g(x) is complete.'),
      xst('Press = to save g(x).', 'exe', X_RANGE(1, 5, 1), 'Table Range: the guide says it starts at 1, 5 and 1.'),
      xst('Type the Start: 1.', '1', X_RANGE(1, 5, 1), 'The first x value.'),
      xst('Press =.', 'exe', X_RANGE(1, 5, 1), 'Stored.'),
      xst('Type the End: 4.', '4', X_RANGE(1, 4, 1), 'The last x value, this time 4.'),
      xst('Press =.', 'exe', X_RANGE(1, 4, 1), 'Stored.'),
      xst('Type the Step: 1.', '1', X_RANGE(1, 4, 1), 'x goes up by 1 each row.'),
      xst('Press =.', 'exe', X_RANGE(1, 4, 1), 'Stored.'),
      xst('Press = to see both columns.', 'exe', sc('Table', ['x   f(x)   g(x)', '1   2      4', '2   5      5', '3   10     6', '4   17     7']), 'Look along the rows: at x = 2 both columns say 5, so f(x) = g(x) there.')
    ]
  };
  var X_STATS_SEL = sc('Select Type', ['1:1-Variable', '2:y=a+bx', '3:y=a+bx+cx\u00B2', '4:y=a+b\u00B7ln(x)']);
  var X_OPTN2 = sc('OPTN', ['1:Summation', '2:Variable', '3:Min/Max', '']);
  var X_VAR = sc('Variable', ['1:x\u0304', '2:\u03C3\u00B2x', '3:\u03C3x', '4:s\u00B2x']);
  var A_XS = A_X + ' The Statistics menu item is reached with the down key on a list drawn from the guide\u2019s four mode names. The OPTN menu is drawn as its second page (Summation, Variable, Min/Max), which the guide names; the first page is only sketched (the guide names Select Type and Data, not the rest).';
  function xstatsGet(key, name, shown, why) {
    return [
      xst('Press OPTN.', 'optn', sc('OPTN', ['1:Select Type', '...', '3:Data', '...']), 'The results are under OPTN. The guide: OPTN, then down, then 2 (Variable).'),
      xst('Scroll down to the next page.', 'down', X_OPTN2, 'Summation, Variable and Min/Max are on the next page.'),
      xst('Choose 2 (Variable).', '2', X_VAR, 'Mean, standard deviations and n are all in here.'),
      xst('Choose ' + key.n + ' (' + name + ').', key.k, sc(XB, [name, '', '', '']), 'Pick the one the question asks for.'),
      xst('Press = for the answer.', 'exe', sc(XB, [name, '', '', '            ' + shown]), why)
    ];
  }
  function xstatsList() {
    var st = [
      xst('Press MENU.', 'menu', sc('MENU', X_MENU(0)), 'Modes are chosen from here.'),
      xst('Move down to Statistics.', 'down', sc('MENU', X_MENU(1)), 'Statistics is the second mode.'),
      xst('Press = to open Statistics.', 'exe', X_STATS_SEL, 'Our data: 2, 4, 4, 6, 9. One list, so choose 1-Variable.'),
      xst('Choose 1 (1-Variable).', '1', sc('Stat Editor', ['x', '', '', '']), 'The editor is a column to type the data into.')
    ];
    [[2, '2'], [4, '4'], [4, '4'], [6, '6'], [9, '9']].forEach(function (d, n) {
      var col = ['x'].concat([2, 4, 4, 6, 9].slice(0, n + 1).map(String));
      st.push(xst('Type ' + d[0] + '.', d[1], sc('Stat Editor', col), n === 2 ? 'A repeated value is typed again.' : 'The next value.'));
      st.push(xst('Press =.', 'exe', sc('Stat Editor', col), 'The guide: after a value, = stores it and the cursor moves down.'));
    });
    st.push(xst('Press AC for the statistical calculation screen.', 'ac', blank(), 'The guide: AC from the editor opens the screen where the results are asked for. Check the column against your list first.'));
    return st;
  }
  WALKTHROUGHS['x-stats-list'] = {
    id: 'x-stats-list', model: 'x', topic: 'stats', title: 'Mean and standard deviation of a list', source: SRC_X_STATS, verified: false,
    assumes: A_XS + ' The calculator shows the results to 10 digits; the screen is drawn that way.',
    start: blank(),
    steps: xstatsList()
      .concat(xstatsGet({ n: 1, k: '1' }, 'x\u0304', '5', 'The mean of 2, 4, 4, 6, 9 is 25 \u00F7 5 = 5.'))
      .concat(xstatsGet({ n: 3, k: '3' }, '\u03C3x', '2.366431913', '\u03C3x is the population standard deviation: it divides by n.'))
      .concat(xstatsGet({ n: 5, k: '5' }, 'sx', '2.645751311', 'sx is the sample standard deviation: it divides by n \u2212 1. If the question just says "standard deviation", look at which your exam board uses.'))
  };
  WALKTHROUGHS['x-stats-freq'] = {
    id: 'x-stats-freq', model: 'x', topic: 'stats', title: 'From a frequency table', source: SRC_X_STATS, verified: false,
    assumes: A_XS + ' The guide says the Freq column is switched on in SETUP (Statistics, On, which is Off to start with) and that changing it clears the editor, so it comes first. The second page of SETUP is drawn as Statistics, Table, Recurring Dec, Decimal Mark.',
    start: blank(),
    steps: [
      xst('Press SHIFT.', 'shift', sc(XS, ['', '', '', '']), 'First switch the frequency column on. Our table: x = 1, 2, 3 with frequencies 2, 5, 3.'),
      xst('Press MENU to open SETUP.', 'menu', sc('SETUP', X_SETUP), 'SETUP.'),
      xst('Scroll down to the next page.', 'down', sc('SETUP', X_SETUP2), 'Statistics is on the second page.'),
      xst('Choose 1 (Statistics).', '1', sc('Statistics', ['1:On', '2:Off', '', '']), 'On shows a Freq column in the editor.'),
      xst('Choose 1 (On).', '1', blank(), 'Changing this clears any data in the editor, which is why it comes before typing anything.'),
      xst('Press MENU.', 'menu', sc('MENU', X_MENU(0)), 'Now into Statistics.'),
      xst('Move down to Statistics.', 'down', sc('MENU', X_MENU(1)), 'The second mode.'),
      xst('Press = to open Statistics.', 'exe', X_STATS_SEL, 'One list of x values with frequencies: 1-Variable.'),
      xst('Choose 1 (1-Variable).', '1', sc('Stat Editor', ['x     Freq', '', '', '']), 'A Freq column has appeared beside x.'),
      xst('Type 1.', '1', sc('Stat Editor', ['x     Freq', '1', '', '']), 'The first x value.'),
      xst('Press =.', 'exe', sc('Stat Editor', ['x     Freq', '1', '', '']), 'Stored; the cursor moves down.'),
      xst('Type 2.', '2', sc('Stat Editor', ['x     Freq', '1', '2', '']), 'The second.'),
      xst('Press =.', 'exe', sc('Stat Editor', ['x     Freq', '1', '2', '']), 'Stored.'),
      xst('Type 3.', '3', sc('Stat Editor', ['x     Freq', '1', '2', '3']), 'The third.'),
      xst('Press =.', 'exe', sc('Stat Editor', ['x     Freq', '1', '2', '3']), 'All the x values are in.'),
      xst('Press the down key.', 'down', sc('Stat Editor', ['x     Freq', '>1', '2', '3']), 'The guide moves back to the top of the column this way before moving across.'),
      xst('Move right to the Freq column.', 'right', sc('Stat Editor', ['x     Freq', '1      >', '2', '3']), 'Now the frequencies, in the same order.'),
      xst('Type 2.', '2', sc('Stat Editor', ['x     Freq', '1      2', '2', '3']), 'x = 1 happens 2 times.'),
      xst('Press =.', 'exe', sc('Stat Editor', ['x     Freq', '1      2', '2', '3']), 'Stored.'),
      xst('Type 5.', '5', sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3']), 'x = 2 happens 5 times.'),
      xst('Press =.', 'exe', sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3']), 'Stored.'),
      xst('Type 3.', '3', sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3      3']), 'x = 3 happens 3 times.'),
      xst('Press =.', 'exe', sc('Stat Editor', ['x     Freq', '1      2', '2      5', '3      3']), 'The table is in. Check it against the question.'),
      xst('Press AC for the statistical calculation screen.', 'ac', blank(), 'Results are asked for here.')
    ]
      .concat(xstatsGet({ n: 1, k: '1' }, 'x\u0304', '2.1', 'The mean: (2 + 10 + 9) \u00F7 10.'))
      .concat(xstatsGet({ n: 3, k: '3' }, '\u03C3x', '0.7', '\u03C3x divides by n, the total frequency (10).'))
      .concat(xstatsGet({ n: 5, k: '5' }, 'sx', '0.7378647874', 'sx divides by n \u2212 1.'))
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
