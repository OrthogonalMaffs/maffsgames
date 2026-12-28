#!/usr/bin/env python3
# ci-line: Analytics report (docs/apps-script-endpoint.js: each kind of game by its own measure, hardest questions by question_id, rooms by escapes, shot games left out, games.json fallback, pre-29-Sep blanks, doPost's column order with detail then elapsed_s last; B2's fresh and resumed starts and time to quit; planted faults caught) |
# ci-deps: docs/apps-script-endpoint.js data/games.json
"""Does the daily email and Dashboard (docs/apps-script-endpoint.js) report each kind of game by a measure that means
something for it? Contract DASHBOARD-METRICS (Jon, 3 Nov 2026; Amendment 2: games.json is read from GitHub).

The script cannot run in CI (it needs Google's services), so, as scripts/test-apps-script-counts.py does, this loads the
file's own source into Chromium behind small fakes of what it calls (UrlFetchApp, SpreadsheetApp, DriveApp, MailApp,
Utilities, Charts) with a fixed clock, and drives the real functions on fixture rows:

  - a question game well over the minimum, one at exactly 30 and one at 29, one with no question_id (an older game),
    an escape room escaped and one never escaped, a shot game (Trig Wars), Prisoner's Dilemma's unmarked blanks, and a
    game whose rows are from before 29 Sep 2026 20:00 UTC with blank wrong answers;
  - a. accuracy by game: question games only, at least 30 marked answers, lowest first; overall accuracy from
    question games only;
  - b. hardest questions: question games only, keyed game + level + question_id, at least 10 attempts, no row without
    a question_id, and the heading counts the games that send one;
  - c. rooms: started, escaped, escape rate, attempts per lock opened (marked / correct), lowest escape rate first;
    a room's game_completed is an escape only when every lock opened (questions_correct = questions_answered > 0):
    a win (3/3), a timeout (1/3) and a timeout with no lock open (0/3) are 1 escaped, 2 timed out (ROOM-ESCAPED);
  - d. shot games: one line naming them, never in accuracy;
  - e. a blank `correct` before 2026-09-29T20:00Z counts as wrong; after it, it is not marked;
  - games.json is fetched once per run; a failed fetch counts every game as a question game and says so in one line
    of the email and of the Dashboard; the real data/games.json uses only "question" and "shot";
  - end to end: sendDailyReport sends one email and builds the Dashboard from the same model (--sample prints both).
Then planted faults, each a small change to the script that must make a check fail: a room counted in accuracy, a row
with no question_id in hardest questions, a minimum below 30, a pre-29-Sep blank ignored instead of counted wrong, every
room game_completed counted as escaped, doPost leaving detail out of the row, doPost writing detail before question_id.
  - f. doPost (ROOM-TIMES): EXPECTED_HEADERS is the 18 earlier columns in order then detail; each posted field lands
    under its own header, detail last; an old 18-header row 1 gains "detail" in S1; no detail leaves it blank.
    QUIT-TIME (21 Nov 2026): elapsed_s is appended after detail; an 18-header row 1 gains it in T1 and the live
    19-header row 1 gains it in T1 with every other header in place; no elapsed_s leaves it blank, 0 is written as 0.
    B2 (in j.): Starts (fresh) and Starts (resumed) (detail "resumed"), % abandoned over both, Median time to quit (s)
    and Quit within 30 s (30 included) over the quits that carry elapsed_s; blank ones (before the redeploy) are left
    out of both, never 0. AA-USAGE (22 Nov 2026): aa is appended after elapsed_s; the live 20-header row 1 gains it in
    U1 with every other header in place; false is written as false, no aa leaves it blank.
    Plants: elapsed_s left out of the row, written before detail, aa left out or written before elapsed_s, a blank read as 0, resumed
    starts counted as fresh, a quit at exactly 30 s not counted.
  - g. safe tallies (COUNTS-SAFE-TALLY, 14 Nov 2026): four games whose game_slug and level are "constructor",
    "__proto__", "toString" and "hasOwnProperty" are reported like any other game, in the model, the email and the
    Dashboard (figures written by hand), every other line is unchanged, and no tally lands on a built-in object.
    Its planted fault: the tally maps given a prototype again.
  - h. posted values are data, never formulas (SHEET-FORMULA-CELLS, 14 Nov 2026): doPost hands the Sheet a leading
    apostrophe before any string beginning =, +, @, a tab, a carriage return, or "-" that is not a plain number
    (detail "=1+1", game_slug =IMAGE("x"), level "+1", question_id "@a", detail "-x"); -3, "-3", "2026-11-14",
    "true", false, 0 and a whole ordinary event are written exactly as sent; the Dashboard, which writes slugs,
    levels and question ids read back from the Sheet, does the same and writes no cell that could be a formula.
    What Sheets does with the apostrophe is modelled here (it is not part of the value read back), not run.
    Two planted faults: cellValue passing the string through, and a Dashboard row written without it.
  - i. daily activity (DAILY-ANSWERS, Jon 17 Nov 2026; DASHBOARD-TREND, Jon 4 Dec 2026): the Dashboard's last table is
    Date | Games Started | Started (7-day avg) | Questions Answered | Answered (7-day avg) for the last 30 days, and the
    "Trend data" tab holds the same for 90 days with 28-day averages. Two fixtures through sendDailyReport (one spanning
    the 117 days the 90-day averages read, one starting on 20 Oct); Python (daily_checks) recomputes every date, count
    and average from the fixture rows: London days, no gaps, 0 on an empty day, questions answered from question games
    only, averages blank where their window reaches before the first row. Four single-axis LINE charts (two series each,
    count thin and light, average bold) in a two-by-two grid at the top of the Charts tab; no level pie; the level table
    as it was. Plants: room or shot answers counted, a gap in the dates, a 6-day or 27-day window, an average over missing
    days, a dual axis, the pie put back, curveType back.
  - j. the Dashboard at a glance (DASHBOARD-GLANCE, Jon 18 Nov 2026), sections A to H on hand-written Sheet rows and
    hand-written GA4 tab rows, through sendDailyReport (so its weekRows, monthRows and prevWeekRows): A the week
    against the previous 7 ("new" from 0, % correct in points and always grey); B1 questions under 10% right on 10+
    marked answers (9% of 11 in, 10% of 10 and 0 of 9 out, a room's lock never); B2 where students quit (9 quits
    out); C1 a probable class (10 starts 29 minutes apart in, a 31-minute gap splits, 9 out); C2 when it is used
    (15:29 Tuesday school day, 15:30 not, Saturday 10:00 Sat-Sun); C3 portal filters; D GA4 channels (lnkd.in,
    m.facebook.com, google / organic, bing / organic, (direct)) and landing pages; E the UK share, top countries and
    devices; a missing GA4 tab giving one line in A, D and E, never an error; F new games (13 and 14 days in, 15
    out, a failed launch-dates fetch giving its line); G hints and time by lock; H Misunderstood Maths; the order of
    every section, Daily Activity last; the chart's series named from its header row, with straight lines.
    Plants: the 10% threshold made <=, the class gap made 60 minutes, % correct coloured green or red, lnkd.in falling
    into Other, a missing GA4 tab throwing, a room counted in check-these, curveType back.
  - DASHBOARD-PERCENT-CELLS (19 Nov 2026): the stub keeps number formats through clear(), as real Sheets does; a
    stale "0%" planted on a count cell is gone after a rebuild, and every number in a percent-formatted cell is 0 to 1
    (text, which Sheets shows unchanged, is left out). Plant: the rebuild's format reset removed.
  - DASHBOARD-FIXES (18 Nov 2026): every chart (Top Games, Accuracy and, from DASHBOARD-TREND, the four trend charts) is
    built by one helper, each with setNumHeaders(1), so a header row is never drawn as data; newChart() appears once.
    Plant: the line charts built without it.
  - FIRST-ANSWER (Jon, 4 Dec 2026): first_answer is the last Sheet column; Tried (question_answered rows with
    first_answer TRUE or "true", never blank) beside Starts in the email's OVERVIEW and TOP GAMES, the rooms (email and
    Dashboard), the quit table (quits after an answer over runs tried) and the new-games table, each "from <date>" when
    its window begins before the first flagged row and "not yet" when no row has it; a Sheet with no first_answer
    column gives the same Dashboard as blank cells, and the email less the lines FIRST-ANSWER adds is the old text byte
    for byte (EMAIL_SHA). Plants: Tried from question_index 1, from blank cells, a rate across a window that begins
    before the first flagged row, first_answer left out of doPost's row.
  - CHARTS-TAB (4 Dec 2026): every chart is drawn on the "Charts" tab and none on the Dashboard: the trend grid at rows 3
    and 18, columns 1 and 6, Top Games and Accuracy by Game side by side below it (row 33, columns 1 and 7), A1 saying
    what the tab is; the chart data stays on the Dashboard and Trend data tabs. The Dashboard's sections sit one blank row
    apart (no padding for charts). The fake records the tab each chart is drawn on and the index a tab is made at: a
    missing Charts tab is made directly after the Dashboard, an existing one is never moved, and an overlapping run still
    completes. Plants: a chart drawn on the Dashboard again, the Charts tab made at the end, the Charts tab deleted and
    recreated. Amendment 1: the email's empty-state lines and decode line come from one function each (rptGamesEmptyLine,
    rptHardestEmptyLine, rptRoomsEmptyLine, rptDecodeLine), which the Dashboard writes too: a week with no question
    ids, question games or rooms shows each line and no decode line, and the email bodies of the main fixture and of
    that week are byte-identical to the code before the change (their SHA-256 digests, EMAIL_SHA). Plants: the decode
    line written with no rows, Hardest Questions' empty line left out, the rooms line reworded.
  - PUZZLE-KIND (Jon, 5 Dec 2026): a fourth kind, "puzzle" (guess until solved: Equatle). Its guesses count in every
    Questions answered figure (the week headline, the class table, the new-games table, the daily trend) and never in
    % correct, accuracy by game or hardest questions; one line names it, only when one was played; a Puzzles section
    (email: yesterday, after the rooms; Dashboard: the week, directly after Escape Rooms) gives tried (the rooms' gap
    rule: "not yet", "from <date>"), solved and not solved (game_completed's score), solved of tried and average
    guesses per solve (solved completions only, one decimal, "n/a" if none), each against hand-computed fixtures. With no
    puzzle played the email less its "None played." section is the old text byte for byte (EMAIL_SHA), and the real
    games.json's one puzzle is equatle. Plants: a puzzle counted in accuracy, its answers dropped from the headline,
    solved taken from correct, average guesses over every completion.

    python scripts/test-apps-script-report.py [--sample]
"""
import datetime
import fractions
import json
import math
import pathlib
import re
import sys
import zoneinfo

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plant_common as pc  # noqa: E402

BASE = HERE.parent
SRC = BASE / "docs" / "apps-script-endpoint.js"
GAMES = BASE / "data" / "games.json"
LONDON = zoneinfo.ZoneInfo("Europe/London")

HARNESS = r"""
([src, fixtureGames]) => {
  const out = [];
  const ok = (name, cond, detail) => out.push([name, !!cond, cond ? '' : String(detail === undefined ? '' : detail)]);
  const NOW = Date.parse('2026-11-04T07:00:00Z');
  const RealDate = Date;
  class FakeDate extends RealDate { constructor(...a) { if (a.length === 0) super(NOW); else super(...a); } static now() { return NOW; } }

  const HEAD = ['timestamp', 'event', 'game_slug', 'level', 'mode', 'question_index', 'correct', 'attempts', 'score',
    'questions_answered', 'questions_correct', 'previous_score', 'difficulty', 'filter_type', 'filter_value',
    'client_ts', 'seq', 'question_id', 'detail', 'elapsed_s', 'aa', 'first_answer'];
  const col = {}; HEAD.forEach((h, i) => col[h] = i);
  const row = (ts, event, slug, level, correct, qid) => {
    const r = HEAD.map(() => ''); r[0] = ts; r[1] = event; r[2] = slug; r[3] = level;
    r[6] = correct === undefined ? '' : correct; r[17] = qid || ''; return r;
  };
  const completed = (slug, answered, correct) => { const r = row(Y, 'game_completed', slug, 'all'); r[9] = answered; r[10] = correct; return r; };
  const Y = '2026-11-03T10:00:00.000Z', OLD = '2026-09-28T10:00:00.000Z';
  const rows = [];
  const answers = (slug, n, right, qid, ts, level) => { for (let i = 0; i < n; i++) rows.push(row(ts || Y, 'question_answered', slug, level || 'gcse', i < right, typeof qid === 'function' ? qid(i) : qid)); };
  // question games
  answers('alpha-q', 12, 3, 'h00000001');                 // the hardest question: 25% over 12 attempts
  answers('alpha-q', 20, 18, 'h00000002');                // 90% over 20
  answers('alpha-q', 9, 0, 'h00000003');                  // 0% but only 9 attempts: below the minimum
  answers('beta-q', 35, 14);                              // no question_id (not migrated yet): 40%
  answers('thirty-q', 30, 21);                            // exactly 30: in
  answers('twentynine-q', 29, 1);                         // 29: out, however low
  rows.push(row(Y, 'question_answered', 'prisoners-dilemma', 'all', '', ''));   // no right answer: not marked
  rows.push(row(Y, 'question_answered', 'prisoners-dilemma', 'all', '', ''));
  // a shot game: hits, not answers
  answers('trig-wars', 40, 4);
  // escape rooms
  ['game_started', 'game_started', 'game_started', 'game_started'].forEach(e => rows.push(row(Y, e, 'escape-alpha', 'all')));
  rows.push(completed('escape-alpha', 3, 3));             // escaped: every lock open
  rows.push(completed('escape-alpha', 3, 1));             // the clock ran out with one lock open
  rows.push(completed('escape-alpha', 3, 0));             // the clock ran out with none open
  answers('escape-alpha', 36, 9, 'h0000000a', Y, 'all');  // 36 tries, 9 locks opened: 4.0 a lock
  ['game_started', 'game_started'].forEach(e => rows.push(row(Y, e, 'escape-beta', 'all')));
  answers('escape-beta', 5, 1, '', Y, 'all');
  // before the falsy fix: 30 blank (wrong) and 10 right, all before 29 Sep 20:00 UTC
  answers('delta-q', 10, 10, '', OLD);
  for (let i = 0; i < 30; i++) rows.push(row(OLD, 'question_answered', 'delta-q', 'gcse', '', ''));
  rows.push(row('2026-09-29T19:59:00.000Z', 'question_answered', 'delta-q', 'gcse', '', ''));    // a minute before: wrong
  rows.push(row('2026-09-29T20:01:00.000Z', 'question_answered', 'delta-q', 'gcse', '', ''));    // after: not marked

  function load(fetchMode, eventsHead, dataRows, opts) {
    opts = opts || {};
    // fmt counts Utilities.formatDate calls; order is the tabs' order, left to right (TREND-SPEED)
    // insertIdx: the index each tab was made at (CHARTS-TAB), undefined when insertSheet was given none
    const env = { fetches: 0, mails: [], cells: {}, sheets: {}, charts: [], fmt: 0, order: [], raceHit: [], insertIdx: {} };
    const UrlFetchApp = { fetch(url) {
      env.fetches++; env.url = url;
      if (fetchMode === 'throw') throw new Error('DNS error');
      if (fetchMode === '404') return { getResponseCode: () => 404, getContentText: () => 'Not Found' };
      if (/launch-dates\.json$/.test(url)) return opts.launch === 'fail' ? { getResponseCode: () => 404, getContentText: () => 'Not Found' }
        : { getResponseCode: () => 200, getContentText: () => JSON.stringify(opts.launch || {}) };
      return { getResponseCode: () => 200, getContentText: () => JSON.stringify(fixtureGames) };
    } };
    const chain = new Proxy({}, { get: (t, k) => k === 'build' ? () => ({}) : (...a) => { env.charts[env.charts.length - 1].push([k, a]); return chain; } });
    function sheetFake(name, data) {
      // numFmt is each cell's number format. Real Sheets keeps it through clear() (Jon's checkPercentCells, 19 Nov
      // 2026), so clear() here leaves it too; fmt (backgrounds, font colours) is wiped as before.
      const sh = { name, cells: {}, fmt: {}, numFmt: {},
        clear() { sh.cells = {}; sh.fmt = {}; },
        getMaxRows: () => 1000, getMaxColumns: () => 26, getCharts: () => [], removeChart() {}, insertChart() {}, setColumnWidth() {},
        setTabColor() {}, setFrozenRows() {}, newChart: () => { env.charts.push([['onSheet', [name]]]); return chain; },
        getIndex: () => env.order.indexOf(name) + 1,
        getDataRange: () => ({ getValues: () => data }),
        getLastRow: () => data.length,
        appendRow(r) { data.push(r); },
        getRange(r, c, nr, nc) {
          const rg = { dims: [r, c, nr || 1, nc || 1], sheet: name, setValue(v) { sh.cells[r + ',' + c] = v; return rg; },
            setValues(vs) { vs.forEach((line, i) => line.forEach((v, j) => sh.cells[(r + i) + ',' + (c + j)] = v)); return rg; },
            getValues: () => [data[r - 1].slice(c - 1, c - 1 + (nc || 1))] };
          ['setFontSize', 'setFontWeight', 'setFontStyle'].forEach(m => rg[m] = () => rg);
          rg.setNumberFormat = f => {
            for (let i = 0; i < (nr || 1); i++) for (let j = 0; j < (nc || 1); j++) sh.numFmt[(r + i) + ',' + (c + j)] = f;
            return rg; };
          ['setBackground', 'setFontColor'].forEach(m => rg[m] = v => {
            for (let i = 0; i < (nr || 1); i++) for (let j = 0; j < (nc || 1); j++) {
              const k = (r + i) + ',' + (c + j); sh.fmt[k] = Object.assign(sh.fmt[k] || {}, { [m]: v }); }
            return rg; });
          return rg;
        } };
      return sh;
    }
    const events = sheetFake('events', [opts.head || eventsHead || HEAD].concat(eventsHead ? [] : (dataRows || rows)));
    env.order.push('events');
    Object.keys(opts.ga4 || {}).forEach(n => { env.sheets[n] = sheetFake(n, opts.ga4[n]); env.order.push(n); });
    // opts.tabs: tabs already there, in this order (TREND-SPEED). opts.race: tabs another run is making at the same
    // moment: the first lookup of each misses, so the code's insertSheet meets the tab and throws, as Sheets does.
    (opts.tabs || []).forEach(n => { env.sheets[n] = sheetFake(n, []); env.order.push(n); });
    const racing = new Set(opts.race || []);
    env.events = events;
    const ss = { getActiveSheet: () => events,
      getSheetByName: n => { if (racing.has(n)) { racing.delete(n); return null; } return env.sheets[n] || null; },
      insertSheet: (n, idx) => {
        if (env.sheets[n]) { env.raceHit.push(n); throw new Error("A sheet with the name '" + n + "' already exists. Please enter another name."); }
        env.insertIdx[n] = idx;
        if (typeof idx === 'number') env.order.splice(idx, 0, n); else env.order.push(n);   // 0-based, as Sheets
        return (env.sheets[n] = sheetFake(n, [])); },
      deleteSheet: sh => { delete env.sheets[sh.name]; env.order = env.order.filter(n => n !== sh.name); } };
    const DriveApp = { getFilesByName: () => ({ hasNext: () => true, next: () => ({}) }) };
    const SpreadsheetApp = { open: () => ss, create: () => ss };
    const MailApp = { sendEmail: (to, subject, body) => env.mails.push({ to, subject, body }) };
    // formatDate in the zone it is given, as Apps Script's does (a day key at midnight in BST is that day, not the
    // UTC day before). 'u' is the day of the week, Monday 1.
    const zoned = (d, tz, o) => new Intl.DateTimeFormat('en-GB', Object.assign({ timeZone: tz }, o)).formatToParts(d)
      .reduce((a, p) => (a[p.type] = p.value, a), {});
    const Utilities = { formatDate: (d, tz, f) => {
      env.fmt++;
      if (f === 'yyyy-MM-dd') { const z = zoned(d, tz, { year: 'numeric', month: '2-digit', day: '2-digit' }); return z.year + '-' + z.month + '-' + z.day; }
      if (f === 'HH:mm') { const z = zoned(d, tz, { hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }); return z.hour + ':' + z.minute; }
      if (f === 'u') return String(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(zoned(d, tz, { weekday: 'short' }).weekday) + 1);
      return d.toISOString().slice(0, 16);
    } };
    const Charts = { ChartType: { BAR: 'BAR', PIE: 'PIE', LINE: 'LINE' } };
    const ContentService = { MimeType: { JSON: 'JSON' }, createTextOutput: t => ({ setMimeType: () => JSON.parse(t) }) };
    const api = new Function('UrlFetchApp', 'DriveApp', 'SpreadsheetApp', 'MailApp', 'Utilities', 'Charts', 'Date', 'ContentService', 'ScriptApp',
      src + '\n;return {rptBuild, rptLoadKinds, rptMarked, rptKind, rptEmailText, rptDailyTrend, sendDailyReport, rebuildDashboard,' +
      ' RPT_MIN_GAME_ANSWERS, RPT_MIN_QUESTION_ATTEMPTS, GAMES_JSON_URL, doPost, EXPECTED_HEADERS};')(
      UrlFetchApp, DriveApp, SpreadsheetApp, MailApp, Utilities, Charts, FakeDate, ContentService, {});
    return { api, env };
  }
  const allCharts = [];   // every chart built by the main run and section i's (DASHBOARD-FIXES)
  const dashText = sh => {
    const keys = Object.keys(sh.cells).map(k => k.split(',').map(Number));
    const maxR = Math.max(0, ...keys.map(k => k[0]));
    const lines = [];
    for (let r = 1; r <= maxR; r++) {
      const cells = keys.filter(k => k[0] === r).sort((a, b) => a[1] - b[1]).map(k => {
        const v = sh.cells[k[0] + ',' + k[1]]; return typeof v === 'number' && v > 0 && v < 1 ? Math.round(v * 100) + '%' : String(v); });
      lines.push(cells.join(' | '));
    }
    return lines.join('\n');
  };

  try {
    // ---- the model, games.json read
    let { api, env } = load('ok');
    const kinds = api.rptLoadKinds(); api.rptLoadKinds();
    ok('games.json is fetched once per run, from GitHub (Amendment 2)', env.fetches === 1 && env.url === 'https://raw.githubusercontent.com/OrthogonalMaffs/maffsgames/main/data/games.json', env.fetches + ' fetches of ' + env.url);
    ok('minimums are 30 answers and 10 attempts', api.RPT_MIN_GAME_ANSWERS === 30 && api.RPT_MIN_QUESTION_ATTEMPTS === 10, api.RPT_MIN_GAME_ANSWERS + ', ' + api.RPT_MIN_QUESTION_ATTEMPTS);
    ok('kinds: escape- is a room, answer_kind shot is a shot, anything else a question',
      api.rptKind('escape-alpha', kinds) === 'room' && api.rptKind('trig-wars', kinds) === 'shot' && api.rptKind('alpha-q', kinds) === 'question' && api.rptKind('unknown-game', kinds) === 'question');
    const rep = api.rptBuild(rows, col, kinds);
    const slugs = rep.games.map(g => g.slug);
    ok('a. accuracy: question games at 30 or more marked answers, lowest first',
      JSON.stringify(slugs) === JSON.stringify(['delta-q', 'beta-q', 'alpha-q', 'thirty-q']), JSON.stringify(rep.games));
    ok('a. a room is never in accuracy', !slugs.some(s => s.indexOf('escape-') === 0), slugs);
    ok('a. a shot game is never in accuracy', slugs.indexOf('trig-wars') < 0, slugs);
    ok('a. 29 answers are below the minimum, however low the score', slugs.indexOf('twentynine-q') < 0, slugs);
    // overall: alpha 41 (21 right), beta 35 (14), thirty 30 (21), twentynine 29 (1), delta 41 marked (10 right)
    ok('a. overall accuracy counts question games only', rep.overall.total === 176 && rep.overall.correct === 67, JSON.stringify(rep.overall));
    const hk = rep.hardest.map(q => q.slug + '|' + q.level + '|' + q.qid);
    ok('b. hardest: game + level + question_id, 10 or more attempts, lowest first',
      JSON.stringify(hk) === JSON.stringify(['alpha-q|gcse|h00000001', 'alpha-q|gcse|h00000002']), JSON.stringify(rep.hardest));
    ok('b. no hardest row without a question_id', rep.hardest.every(q => q.qid), JSON.stringify(rep.hardest));
    ok('b. a room\'s question_id never reaches hardest questions', !rep.hardest.some(q => q.slug.indexOf('escape-') === 0));
    ok('b. the count of games sending question_id', rep.idGames === 1, rep.idGames);
    const ra = rep.rooms.map(r => [r.slug, r.starts, r.escaped, r.timedOut, r.rate, r.perLock]);
    ok('c. rooms: started, escaped, timed out, rate, attempts per lock, lowest escape rate first',
      JSON.stringify(ra) === JSON.stringify([['escape-beta', 2, 0, 0, 0, 5], ['escape-alpha', 4, 1, 2, 0.25, 4]]), JSON.stringify(ra));
    const ea = rep.rooms.find(r => r.slug === 'escape-alpha') || {};
    ok('c. a win (3/3) is escaped; a timeout (1/3) and a timeout with no lock open (0/3) are timed out',
      ea.escaped === 1 && ea.timedOut === 2, JSON.stringify(ea));
    ok('d. shot games named', JSON.stringify(rep.shots) === '["trig-wars"]', rep.shots);
    const d = rep.games.find(g => g.slug === 'delta-q') || {};
    ok('e. a blank before 29 Sep 20:00 UTC is a wrong answer; after it, not marked', d.total === 41 && d.correct === 10, JSON.stringify(d));
    ok('e. Prisoner\'s Dilemma\'s blanks are not marked', !rep.games.some(g => g.slug === 'prisoners-dilemma') && rep.overall.total === 176);

    // ---- end to end, email and Dashboard
    api.sendDailyReport();
    const mail = env.mails[0] || { body: '' }, dash = env.sheets['Dashboard'];
    ok('one email sent', env.mails.length === 1, env.mails.length);
    ok('the email: overall accuracy from question games', /Overall accuracy: +42% \(question games, 135 marked answers\)/.test(mail.body), mail.body.match(/Overall accuracy.*/));
    ok('the email: accuracy, hardest, rooms and the shot line', ['ACCURACY BY GAME', 'HARDEST QUESTIONS', 'ESCAPE ROOMS', 'alpha-q · gcse · h00000001 — 25% correct (12 attempts)',
      'escape-alpha — 4 started, 1 escaped (25%), 2 timed out, 4.0 attempts per lock opened', 'Left out of accuracy (a correct answer there is a hit, not a right answer): trig-wars.'].every(t => mail.body.indexOf(t) >= 0), mail.body);
    ok('the email has no fetch-failure line when games.json is read', mail.body.indexOf('could not be read') < 0);
    const dt = dash ? dashText(dash) : '';
    ok('the Dashboard: question-game accuracy, hardest by question_id, rooms, the shot line',
      dt.indexOf('Accuracy by Game — Last 7 Days (question games, min 30') >= 0 && dt.indexOf('alpha-q | gcse | h00000001 | 12 | 3') >= 0 &&
      dt.indexOf('Room | Started | Tried | Escaped | Escape % | Escape % (of tried) | Timed out | Attempts per lock') >= 0 && dt.indexOf('escape-alpha | 4 | not yet | 1 | 25% | not yet | 2 | 4') >= 0 && dt.indexOf('Left out of accuracy') >= 0 && dt.indexOf('1 game sends question_id so far') >= 0, dt);
    {
      // DASHBOARD-TREND: the level table as it was (the week's starts: escape-alpha 4 and escape-beta 2, level "all"),
      // its pie gone, and the next section starting one blank row below the table
      const dl = dt.split('\n'), lb = dl.indexOf('Level Breakdown — Last 7 Days');
      ok('the Dashboard: the level table unchanged, no level pie, Daily Activity one blank row below it',
         lb > 0 && JSON.stringify(dl.slice(lb + 1, lb + 4)) === JSON.stringify(['Level | Starts', 'all | 6', '']) &&
         dl[lb + 4] === 'Daily Activity — Last 30 Days' &&
         !env.charts.some(c => c.some(([k, a]) => (k === 'setChartType' && a[0] === 'PIE') || (k === 'setOption' && a[0] === 'title' && /Level/.test(a[1])))),
         JSON.stringify(dl.slice(lb, lb + 5)));
    }
    {
      // CHARTS-TAB: no padding for charts: Accuracy by Game and Hardest Questions each start one blank row below the
      // table before them
      const dl = dt.split('\n'), ia = dl.findIndex(l => l.indexOf('Accuracy by Game — Last 7 Days') === 0),
        ih = dl.findIndex(l => /^Hardest Questions/.test(l));
      ok('CHARTS-TAB: the Dashboard\'s sections sit one blank row apart (Top Games, Accuracy, Hardest)',
         ia > 2 && ih > ia && dl[ia - 1] === '' && dl[ia - 2] !== '' && dl[ih - 1] === '' && dl[ih - 2] !== '',
         JSON.stringify([dl.slice(Math.max(0, ia - 3), ia + 1), dl.slice(Math.max(0, ih - 3), ih + 1)]));
      const ct = env.sheets['Charts'];
      ok('CHARTS-TAB: A1 of the Charts tab says what it is', ct && ct.cells['1,1'] ===
         'Charts — rebuilt daily from the Dashboard and Trend data tabs. Tables and exact figures are on those tabs.', ct && ct.cells['1,1']);
    }
    out.push(['__sample_email', true, mail.body]); out.push(['__sample_dash', true, dt]);
    out.push(['__charts', true, JSON.stringify(env.charts)]);
    allCharts.push(...env.charts);   // Top Games and Accuracy; section i adds the four trend charts

    // ---- doPost: the column-order rule (ROOM-TIMES). The 18 columns before 7 Nov 2026 keep their order and
    // detail is appended last; each posted field lands under its own header; a Sheet whose row 1 has only the old
    // 18 headers gets "detail" written into S1 by the first post, as question_id's R1 was.
    {
      const OLD = HEAD.slice(0, 18);
      ({ api, env } = load('ok', OLD.slice()));
      ok('doPost: EXPECTED_HEADERS is the 18 earlier columns in order, then detail, elapsed_s (QUIT-TIME), aa (AA-USAGE), first_answer (FIRST-ANSWER)',
         JSON.stringify(api.EXPECTED_HEADERS) === JSON.stringify(OLD.concat(['detail', 'elapsed_s', 'aa', 'first_answer'])), JSON.stringify(api.EXPECTED_HEADERS));
      const D = HEAD.indexOf('detail'), T = HEAD.indexOf('elapsed_s'), A = HEAD.indexOf('aa'), F = HEAD.indexOf('first_answer');
      const sent = {};
      api.EXPECTED_HEADERS.forEach(h => { if (h !== 'timestamp') sent[h] = 'v_' + h; });
      sent.detail = 'escaped wrongs:1 hints:2 used:612 played:567 locks:182,431,567';
      sent.elapsed_s = 247;
      sent.aa = true;
      sent.first_answer = true;
      const res = api.doPost({ postData: { contents: JSON.stringify(sent) } });
      const got = env.events.getDataRange().getValues().slice(-1)[0];
      const misplaced = api.EXPECTED_HEADERS.filter((h, i) => h !== 'timestamp' && got[i] !== sent[h]);
      ok('doPost: every field is written under its own header, detail, elapsed_s, aa then first_answer in the last four columns',
         res && res.ok && got.length === api.EXPECTED_HEADERS.length && !misplaced.length && F === got.length - 1 && A === F - 1 &&
         T === A - 1 && D === T - 1 && got[D] === sent.detail && got[T] === 247 && got[A] === true && got[F] === true,
         JSON.stringify({ res, misplaced, got }));
      ok('doPost: an old row 1 gains "detail" in S1, "elapsed_s" in T1, "aa" in U1 and "first_answer" in V1 on the first post',
         env.events.cells['1,19'] === 'detail' && env.events.cells['1,18'] === 'question_id' && env.events.cells['1,20'] === 'elapsed_s' &&
         env.events.cells['1,21'] === 'aa' && env.events.cells['1,22'] === 'first_answer',
         JSON.stringify(env.events.cells));
      const bare = Object.assign({}, sent); delete bare.detail;
      api.doPost({ postData: { contents: JSON.stringify(bare) } });
      const g2 = env.events.getDataRange().getValues().slice(-1)[0];
      ok('doPost: an event with no detail leaves its column blank', g2.length === api.EXPECTED_HEADERS.length && g2[D] === '' &&
         g2[T] === 247, JSON.stringify(g2));
      const noTime = Object.assign({}, sent); delete noTime.elapsed_s;
      api.doPost({ postData: { contents: JSON.stringify(noTime) } });
      const g3 = env.events.getDataRange().getValues().slice(-1)[0];
      const zero = Object.assign({}, sent, { elapsed_s: 0 });
      api.doPost({ postData: { contents: JSON.stringify(zero) } });
      const g4 = env.events.getDataRange().getValues().slice(-1)[0];
      ok('doPost: no elapsed_s leaves its column blank; elapsed_s 0 is written as 0',
         g3.length === api.EXPECTED_HEADERS.length && g3[T] === '' && g3[D] === sent.detail && g4[T] === 0,
         JSON.stringify([g3, g4]));
      const noAa = Object.assign({}, sent); delete noAa.aa;
      api.doPost({ postData: { contents: JSON.stringify(noAa) } });
      const g5 = env.events.getDataRange().getValues().slice(-1)[0];
      api.doPost({ postData: { contents: JSON.stringify(Object.assign({}, sent, { aa: false })) } });
      const g6 = env.events.getDataRange().getValues().slice(-1)[0];
      ok('doPost (AA-USAGE): no aa leaves its column blank; aa false is written as false, not blank',
         g5.length === api.EXPECTED_HEADERS.length && g5[A] === '' && g5[T] === 247 && g6[A] === false, JSON.stringify([g5, g6]));
      const noFirst = Object.assign({}, sent); delete noFirst.first_answer;
      api.doPost({ postData: { contents: JSON.stringify(noFirst) } });
      const g7 = env.events.getDataRange().getValues().slice(-1)[0];
      ok('doPost (FIRST-ANSWER): no first_answer leaves the last column blank; true is written as true',
         g7.length === api.EXPECTED_HEADERS.length && g7[F] === '' && g7[A] === true && got[F] === true, JSON.stringify(g7));
    }
    // ---- doPost (QUIT-TIME): the live Sheet's 19-header row 1 gains "elapsed_s" in T1; every other header stays put.
    {
      const LIVE = HEAD.slice(0, 19);
      ({ api, env } = load('ok', LIVE.slice()));
      const sent = { event: 'game_abandoned', game_slug: 'quiz-g', level: 'gcse', question_index: 0, elapsed_s: 5 };
      api.doPost({ postData: { contents: JSON.stringify(sent) } });
      const got = env.events.getDataRange().getValues().slice(-1)[0];
      ok('doPost: a 19-header row 1 gains "elapsed_s" in T1, the other 19 unchanged, and the value lands under it',
         LIVE.every((h, i) => env.events.cells['1,' + (i + 1)] === h) && env.events.cells['1,20'] === 'elapsed_s' &&
         got[HEAD.indexOf('elapsed_s')] === 5 && got[HEAD.indexOf('question_index')] === 0, JSON.stringify([env.events.cells, got]));
    }

    // ---- doPost (AA-USAGE): the live Sheet's 20-header row 1 gains "aa" in U1; every other header stays put.
    {
      const LIVE = HEAD.slice(0, 20);
      ({ api, env } = load('ok', LIVE.slice()));
      api.doPost({ postData: { contents: JSON.stringify({ event: 'game_started', game_slug: 'quiz-g', level: 'gcse', aa: false }) } });
      const got = env.events.getDataRange().getValues().slice(-1)[0];
      ok('doPost: a 20-header row 1 gains "aa" in U1, the other 20 unchanged, and false lands under it',
         LIVE.every((h, i) => env.events.cells['1,' + (i + 1)] === h) && env.events.cells['1,21'] === 'aa' &&
         got[HEAD.indexOf('aa')] === false && got[HEAD.indexOf('elapsed_s')] === '', JSON.stringify([env.events.cells, got]));
    }

    // ---- games.json unreadable: every game a question game, one line saying so
    for (const mode of ['throw', '404']) {
      ({ api, env } = load(mode));
      const k2 = api.rptLoadKinds(), r2 = api.rptBuild(rows, col, k2);
      ok('fetch ' + mode + ': trig-wars is counted as a question game', !k2.ok && r2.games.some(g => g.slug === 'trig-wars') && r2.shots.length === 0, JSON.stringify(r2.games.map(g => g.slug)));
      ok('fetch ' + mode + ': rooms still by slug', r2.rooms.length === 2);
      api.sendDailyReport();
      const m2 = (env.mails[0] || { body: '' }).body, d2 = env.sheets['Dashboard'] ? dashText(env.sheets['Dashboard']) : '';
      const line = 'games.json could not be read, so every game is counted as a question game today.';
      ok('fetch ' + mode + ': one line in the email and one on the Dashboard', m2.split(line).length === 2 && d2.split(line).length === 2, m2.slice(0, 300));
    }

    // ---- h. a posted value is data, never a formula (SHEET-FORMULA-CELLS, 14 Nov 2026). appendRow and setValues
    // read a string as if it were typed, so "=..." became a formula. What these checks read is the value the script
    // HANDS to the Sheet (the fake stores it as given): a leading apostrophe there is what makes Sheets keep text.
    {
      ({ api, env } = load('ok', HEAD.slice()));          // an events tab holding only its header row
      const at = h => HEAD.indexOf(h);
      const post = fields => {
        api.doPost({ postData: { contents: JSON.stringify(Object.assign({ event: 'question_answered' }, fields)) } });
        return env.events.getDataRange().getValues().slice(-1)[0];
      };
      const wrote = (name, fields, header, want) => {
        const row = post(fields), got = row[at(header)];
        ok('h. doPost: ' + name, got === want && row.length === HEAD.length, typeof got + ' ' + JSON.stringify(got));
      };
      wrote('detail "=1+1" is written behind an apostrophe', { detail: '=1+1' }, 'detail', "'=1+1");
      wrote('game_slug =IMAGE("x") is written behind an apostrophe', { game_slug: '=IMAGE("x")' }, 'game_slug', '\'=IMAGE("x")');
      wrote('level "+1" is written behind an apostrophe', { level: '+1' }, 'level', "'+1");
      wrote('question_id "@a" is written behind an apostrophe', { question_id: '@a' }, 'question_id', "'@a");
      wrote('detail "-x" is written behind an apostrophe', { detail: '-x' }, 'detail', "'-x");
      wrote('a leading tab or carriage return is written behind an apostrophe',
            { detail: '\t=1+1', mode: '\r=1+1' }, 'detail', "'\t=1+1");
      ok('h. doPost: the carriage return too', env.events.getDataRange().getValues().slice(-1)[0][at('mode')] === "'\r=1+1");
      wrote('"-" alone and "-3x" are not plain numbers: behind an apostrophe', { detail: '-3x', mode: '-' }, 'detail', "'-3x");
      wrote('an array is written as its JSON text, not left to the Sheet', { detail: ['=1+1'] }, 'detail', '["=1+1"]');
      // controls: none of these may change
      wrote('question_index -3 (a number) is unchanged', { question_index: -3 }, 'question_index', -3);
      wrote('"-3" (a string) is unchanged', { question_index: '-3' }, 'question_index', '-3');
      wrote('"-3.5" (a string) is unchanged', { score: '-3.5' }, 'score', '-3.5');
      wrote('"2026-11-14" is unchanged', { detail: '2026-11-14' }, 'detail', '2026-11-14');
      wrote('"true" (a string) is unchanged', { correct: 'true' }, 'correct', 'true');
      wrote('false and 0 are still written, not blanked', { correct: false, score: 0 }, 'correct', false);
      const real = { event: 'game_completed', game_slug: 'six-sevens-bruv', level: 'ks3', mode: 'practice-q20', question_index: 7,
        correct: true, attempts: 2, score: 1480, questions_answered: 20, questions_correct: 17, previous_score: 1210,
        difficulty: 'mixed', filter_type: 'search', filter_value: 'v1|level=gcse;topic=all;fresh=0;su=1;sl=5;q=ratio;n=12',
        client_ts: '2026-11-14T11:00:00.000Z', seq: 41, question_id: 'h1a2b3c4d',
        detail: 'escaped wrongs:1 hints:2 used:612 played:567 locks:182,431,567', elapsed_s: 247, aa: true, first_answer: true };
      const realRow = post(real);
      ok('h. doPost: an ordinary event is written exactly as it was sent, field for field',
         HEAD.every((h, i) => h === 'timestamp' || realRow[i] === real[h]), JSON.stringify(realRow));

      // the Dashboard writes slugs, levels and question ids read back from the Sheet: the same rule there.
      // asRead models what Sheets hands back (the apostrophe is not part of a cell's value); it is a model, not Google.
      const asRead = v => typeof v === 'string' && v.charAt(0) === "'" ? v.slice(1) : v;
      const evil = { game_slug: '=IMAGE("x")', level: '+1', question_id: '@a' }, back = [];
      const keep = row => { const r = row.map(asRead); r[0] = Y; back.push(r); };
      for (let k = 0; k < 30; k++) keep(post(Object.assign({ correct: k < 12 }, evil)));
      keep(post(Object.assign({}, evil, { event: 'game_started' }))); keep(post(Object.assign({}, evil, { event: 'game_started' })));
      keep(post(Object.assign({}, evil, { event: 'game_completed' })));
      ok('h. read back (model): the cell is the posted text, without the apostrophe',
         back[0][at('game_slug')] === '=IMAGE("x")' && back[0][at('level')] === '+1' && back[0][at('question_id')] === '@a', JSON.stringify(back[0]));
      ({ api, env } = load('ok', null, rows.concat(back)));
      const rh = api.rptBuild(rows.concat(back), col, api.rptLoadKinds());
      const gh = rh.games.find(g => g.slug === '=IMAGE("x")') || {}, qh = rh.hardest.find(q => q.qid === '@a') || {};
      ok('h. the report reads it as an ordinary game: 12 of 30, keyed by its own level and question_id',
         gh.total === 30 && gh.correct === 12 && qh.slug === '=IMAGE("x")' && qh.level === '+1' && qh.total === 30, JSON.stringify([gh, qh]));
      api.sendDailyReport();
      const dh = env.sheets['Dashboard'], th = dh ? dashText(dh) : '';
      ok('h. the Dashboard writes the slug, level and question id behind an apostrophe',
         th.indexOf('\'=IMAGE("x") | 2 | 1 | 50%') >= 0 && th.indexOf("\n'+1 | 2\n") >= 0 && th.indexOf('\'=IMAGE("x") | 30 | 12 | 40%') >= 0 &&
         th.indexOf('\'=IMAGE("x") | \'+1 | \'@a | 30 | 12 | 40%') >= 0, th);
      const formulas = dh ? Object.keys(dh.cells).filter(k => { const v = dh.cells[k];
        return typeof v === 'string' && (/^[=+@\t\r]/.test(v) || (v.charAt(0) === '-' && !/^-\d+(\.\d+)?$/.test(v))); }) : ['no Dashboard'];
      ok('h. no cell the Dashboard writes could be read as a formula', formulas.length === 0, formulas.map(k => k + ' ' + dh.cells[k]).join('; '));
      ok('h. the email names the game by its text (plain text: nothing to run)',
         (env.mails[0] || { body: '' }).body.indexOf('=IMAGE("x") — 2 starts, 1 completed (50%)') >= 0, (env.mails[0] || { body: '' }).body);
    }

    // ---- g. safe tallies (COUNTS-SAFE-TALLY, 14 Nov 2026). A game_slug, level or question_id is whatever anyone
    // posted. Four games whose slug and level are each the name of a built-in object member, added to the rows
    // above: each must be reported like any other game, and nothing already reported may move. Kept last, and on
    // its own rows, so every check above reads the same fixture as before.
    {
      const NAMES = ['constructor', '__proto__', 'toString', 'hasOwnProperty'];
      const extra = [];
      NAMES.forEach((n, i) => {
        for (let k = 0; k < 30; k++) extra.push(row(Y, 'question_answered', n, n, k < 6 + i, 'h0000000b'));   // 6, 7, 8, 9 right of 30
        extra.push(row(Y, 'game_started', n, n), row(Y, 'game_started', n, n), row(Y, 'game_completed', n, n));
      });
      const named = rows.concat(extra);
      ({ api, env } = load('ok', null, named));
      const kn = api.rptLoadKinds();
      ok('g. kinds: a slug named like a built-in member is a question game',
         NAMES.every(n => api.rptKind(n, kn) === 'question') && api.rptKind('trig-wars', kn) === 'shot', NAMES.map(n => api.rptKind(n, kn)));
      const base = api.rptBuild(rows, col, kn), rn = api.rptBuild(named, col, kn);
      const line = g => g.slug + ' ' + g.correct + '/' + g.total;
      ok('g. accuracy: each is listed with its own figures, lowest first',
         JSON.stringify(rn.games.map(line)) === JSON.stringify(['constructor 6/30', '__proto__ 7/30', 'delta-q 10/41', 'toString 8/30',
           'hasOwnProperty 9/30', 'beta-q 14/35', 'alpha-q 21/41', 'thirty-q 21/30']), JSON.stringify(rn.games.map(line)));
      ok('g. overall: 120 more marked answers, 30 more right, both numbers',
         rn.overall.total === 296 && rn.overall.correct === 97, JSON.stringify(rn.overall));
      ok('g. hardest: keyed game + level + question_id as for any game',
         JSON.stringify(rn.hardest.map(q => q.slug + '|' + q.level + '|' + q.qid + ' ' + q.correct + '/' + q.total)) === JSON.stringify([
           'constructor|constructor|h0000000b 6/30', '__proto__|__proto__|h0000000b 7/30', 'alpha-q|gcse|h00000001 3/12',
           'toString|toString|h0000000b 8/30', 'hasOwnProperty|hasOwnProperty|h0000000b 9/30', 'alpha-q|gcse|h00000002 18/20']), JSON.stringify(rn.hardest));
      ok('g. the count of games sending question_id is 5', rn.idGames === 5, rn.idGames);
      const others = r => JSON.stringify([r.games.filter(g => NAMES.indexOf(g.slug) < 0), r.hardest.filter(q => NAMES.indexOf(q.slug) < 0), r.rooms, r.shots]);
      ok('g. every other game, question, room and shot line is unchanged by them', others(rn) === others(base), others(rn));
      api.sendDailyReport();
      const mn = (env.mails[0] || { body: '' }).body, dn = env.sheets['Dashboard'] ? dashText(env.sheets['Dashboard']) : '';
      const clean = t => !/function|native code|\[object|NaN|undefined/.test(t);
      ok('g. the email: each is in top games and the level breakdown, with numbers',
         env.mails.length === 1 && NAMES.every(n => mn.indexOf('. ' + n + ' — 2 starts, 1 completed (50%)') >= 0 && mn.indexOf('\n  ' + n + ': 2 starts\n') >= 0) &&
         /Games started: +14\n/.test(mn) && /Overall accuracy: +34% \(question games, 255 marked answers\)/.test(mn) && clean(mn), mn);
      ok('g. the Dashboard: each is in top games, the level breakdown and accuracy, with numbers',
         NAMES.every((n, i) => dn.indexOf(n + ' | 2 | 1 | 50%') >= 0 && dn.indexOf('\n' + n + ' | 2\n') >= 0 && dn.indexOf(n + ' | 30 | ' + (6 + i) + ' | ') >= 0) &&
         dn.indexOf('2026-11-03 | 14') >= 0 && clean(dn), dn);
      // RUN-START (23 Dec 2026): a rate is never over 100%. One start and three completions is a data fault, said as one, in the
      // overall line and the game's line; a game whose completions do not pass its starts reads as before (checked above, byte for byte).
      const runs = named.concat([row(Y, 'game_started', 'fault-q', 'fault-q'), row(Y, 'game_completed', 'fault-q', 'fault-q'),
                                 row(Y, 'game_completed', 'fault-q', 'fault-q'), row(Y, 'game_completed', 'fault-q', 'fault-q')]);
      const LR = load('ok', null, runs);
      LR.api.sendDailyReport();
      const mf = (LR.env.mails[0] || { body: '' }).body;
      ok('RUN-START: the email: more completions than starts is a data fault, not a rate over 100%',
         mf.indexOf('fault-q — 1 starts, 3 completed (DATA FAULT: 3 completed, more than the 1 started)') >= 0 &&
         !/\d{3,}%/.test(mf) && /Completion rate: +\d{1,3}%\n/.test(mf), mf);
      // EMAIL-ANSWERS-SPLIT (Jon, 18 Dec 2026): the email's "Questions answered" is the Dashboard's Daily Activity figure for the same
      // day (question and puzzle games only); a room's tries and a shot game's shots have lines of their own, counted by kind.
      const LS = load('ok', null, rows);
      LS.api.sendDailyReport();
      const ms = (LS.env.mails[0] || { body: '' }).body;
      const lineN = re => { const m = re.exec(ms); return m ? Number(m[1]) : null; };
      const trend = LS.api.rptDailyTrend(rows, col, LS.api.rptLoadKinds(), [[30, 7]])[0].find(r => r[0] === '2026-11-03');
      const kindOf = s2 => LS.api.rptKind(s2, LS.api.rptLoadKinds());
      const yRows = rows.filter(r => r[0] === Y && r[1] === 'question_answered');
      const want = k => yRows.filter(r => kindOf(r[2]) === k).length;
      ok('EMAIL-ANSWERS-SPLIT: the email: Questions answered is the Dashboard figure for the day; room tries and shots on lines of their own',
         trend && lineN(/Questions answered: +(\d+)\n/) === trend[3] && lineN(/Questions answered: +(\d+)\n/) === want('question') + want('puzzle') &&
         lineN(/Escape-room attempts: +(\d+)\n/) === want('room') && lineN(/Trig Wars shots: +(\d+)\n/) === want('shot') &&
         want('room') > 0 && want('shot') > 0, ms.split('\n').filter(l => /Questions answered|Escape-room|Trig Wars shots/.test(l)).join(' | ') + ' trend ' + JSON.stringify(trend));
      const LS0 = load('ok', null, rows.filter(r => r[2] !== 'trig-wars'));
      LS0.api.sendDailyReport();
      const ms0 = (LS0.env.mails[0] || { body: '' }).body;
      ok('EMAIL-ANSWERS-SPLIT: the email: a day with no shots has no Trig Wars line, and still the room line',
         ms0.indexOf('Trig Wars shots') < 0 && /Escape-room attempts: +\d+\n/.test(ms0), ms0.split('\n').filter(l => /Escape-room|Trig Wars/.test(l)).join(' | '));
      // before the fix a tally for "__proto__", "constructor" or "toString" was kept ON the built-in it named
      const builtins = { 'Object.prototype': Object.prototype, 'Object': Object, 'toString': Object.prototype.toString, 'hasOwnProperty': Object.prototype.hasOwnProperty };
      const stray = Object.keys(builtins).filter(b => ['total', 'correct', 'starts'].some(k => Object.prototype.hasOwnProperty.call(builtins[b], k)));
      ok('g. no tally was written onto a built-in object', stray.length === 0, stray.join(', '));
    }

    // ---- i. daily activity and the trend charts (DAILY-ANSWERS, Jon 17 Nov 2026; DASHBOARD-TREND, Jon 4 Dec 2026).
    // Two fixtures through sendDailyReport (so its real allRows): fx spans 117 days, 11 Jul to 4 Nov 2026, the most
    // the 90-day table's 28-day averages read, with empty days, a run of empty days, rows near London's midnight on
    // both sides of the clock change (25 Oct), and room and shot answers that never count; short starts on 20 Oct, so
    // every average reaching before it must be blank. The tables are read from the cells and handed to Python
    // (daily_checks), which recomputes every count and average from the fixture rows itself.
    {
      const fixture = (first, last, seed) => {
        const out = []; let x = seed;
        const rnd = k => { x = (x * 1103515245 + 12345) % 2147483648; return x % k; };
        for (let t = Date.parse(first + 'T00:00:00Z'); t <= Date.parse(last + 'T00:00:00Z'); t += 86400000) {
          const d = new Date(t).toISOString().slice(0, 10), n = Math.round((t - Date.parse(first + 'T00:00:00Z')) / 86400000);
          if (d === first) { out.push(row(d + 'T09:00:00.000Z', 'game_started', 'alpha-q', 'gcse')); continue; }
          if (n % 6 === 3 || (d >= '2026-09-01' && d <= '2026-09-04')) continue;   // empty days, and a run of four
          // 23:30Z is the next day in London in summer (BST) and the same day after 25 Oct (GMT); 06:50Z on the last
          // day is before NOW (07:00Z), so today is included
          const hours = d === last ? ['06:50'] : ['09:00', '13:15', '23:30'];
          hours.forEach(h => {
            const ts = d + 'T' + h + ':00.000Z';
            for (let i = rnd(4); i > 0; i--) out.push(row(ts, 'game_started', ['alpha-q', 'escape-alpha', 'trig-wars'][rnd(3)], 'gcse'));
            for (let i = rnd(9); i > 0; i--) out.push(row(ts, 'question_answered', 'alpha-q', 'gcse', rnd(2) === 0, ''));
            for (let i = rnd(3); i > 0; i--) out.push(row(ts, 'question_answered', 'escape-alpha', 'all', true, ''));
            for (let i = rnd(3); i > 0; i--) out.push(row(ts, 'question_answered', 'trig-wars', 'gcse', false, ''));
          });
          if (rnd(5) === 0) out.push(row(ts0(d), 'game_abandoned', 'alpha-q', 'gcse'));   // other events never count
        }
        return out;
      };
      const ts0 = d => d + 'T12:00:00.000Z';
      const fx = fixture('2026-07-11', '2026-11-04', 7), short = fixture('2026-10-20', '2026-11-04', 11);
      const cellsAt = (sh, r0, n) => { const t = []; for (let r = r0; r < r0 + n; r++) t.push([1, 2, 3, 4, 5].map(c => sh.cells[r + ',' + c])); return t; };
      const headRow = (sh, text) => { const k = Object.keys(sh.cells).find(k => sh.cells[k] === text && k.split(',')[1] === '1'); return k ? Number(k.split(',')[0]) : -1; };
      const daily = {};
      [['fx', fx], ['short', short]].forEach(([name, rs]) => {
        ({ api, env } = load('ok', null, rs));
        api.sendDailyReport();
        const sh = env.sheets['Dashboard'], tab = env.sheets['Trend data'];
        const h30 = sh ? headRow(sh, 'Daily Activity — Last 30 Days') : -1, h90 = tab ? headRow(tab, 'Daily Activity — Last 90 Days') : -1;
        daily[name] = {
          rows: rs.map(r => [r[0], r[1], r[2]]),
          head30: h30 > 0 ? cellsAt(sh, h30 + 1, 1)[0] : null, t30: h30 > 0 ? cellsAt(sh, h30 + 2, 30) : null,
          head90: h90 > 0 ? cellsAt(tab, h90 + 1, 1)[0] : null, t90: h90 > 0 ? cellsAt(tab, h90 + 2, 90) : null, h90,
          fmt30: h30 > 0 ? [3, 5].map(c => sh.numFmt[(h30 + 2) + ',' + c]) : null };
        if (name !== 'fx') return;
        // ---- the four trend charts
        const di = dashText(sh).split('\n');
        const titleOf = c => (c.find(([k, a]) => k === 'setOption' && a[0] === 'title') || [null, [0, '?']])[1][1];
        const T = ['Games Started — Last 30 Days (bold: 7-day average)', 'Games Started — Last 90 Days (bold: 28-day average)',
          'Questions Answered — Last 30 Days (bold: 7-day average)', 'Questions Answered — Last 90 Days (bold: 28-day average)'];
        const lines = env.charts.filter(c => (c.find(([k]) => k === 'setChartType') || [0, []])[1][0] === 'LINE');
        ok('i. exactly four trend charts, titled as the contract says, and no other LINE chart',
           lines.length === 4 && JSON.stringify(lines.map(titleOf)) === JSON.stringify(T), JSON.stringify(lines.map(titleOf)));
        const spec = c => {
          const opt = {}; c.forEach(([k, a]) => { if (k === 'setOption') opt[a[0]] = a[1]; });
          const rg = c.filter(([k]) => k === 'addRange').map(([, a]) => ({ sheet: a[0].sheet, dims: a[0].dims }));
          return { opt, rg, pos: (c.find(([k]) => k === 'setPosition') || [0, []])[1], heads: c.filter(([k]) => k === 'setNumHeaders').map(([, a]) => a[0]) };
        };
        const S = T.map(t => spec(lines.find(c => titleOf(c) === t) || []));
        const single = o => !o.vAxes && !Object.keys(o.series || {}).some(k => (o.series[k].targetAxisIndex || 0) !== 0);
        ok('i. each trend chart has one vertical axis (no vAxes, no series on axis 1)', S.every(x => single(x.opt)), JSON.stringify(S.map(x => x.opt)));
        // two series: the ranges' columns, less the date column, at the header row's height plus one row a day
        const cols = x => x.rg.reduce((n, g) => n + g.dims[3], 0) - 1;
        const want = [['Dashboard', h30 + 1, 31, [[1, 3]]], ['Trend data', 2, 91, [[1, 3]]], ['Dashboard', h30 + 1, 31, [[1, 1], [4, 2]]], ['Trend data', 2, 91, [[1, 1], [4, 2]]]];
        ok('i. each trend chart: two series, from the date, count and average columns of its own table, header row first',
           S.every((x, i) => cols(x) === 2 && JSON.stringify(x.rg.map(g => [g.dims[1], g.dims[3]])) === JSON.stringify(want[i][3]) &&
             x.rg.every(g => g.sheet === want[i][0] && g.dims[0] === want[i][1] && g.dims[2] === want[i][2]) && JSON.stringify(x.heads) === '[1]'),
           JSON.stringify(S.map(x => x.rg)));
        ok('i. each trend chart: daily count thin and light, average bold in the same hue, legend at the bottom, straight lines',
           S.every((x, i) => x.opt.series && x.opt.series[0].lineWidth === 1 && x.opt.series[1].lineWidth === 3 &&
             JSON.stringify(x.opt.colors) === JSON.stringify(i < 2 ? ['#7dd3fc', '#0ea5e9'] : ['#5eead4', '#0d9488']) &&
             JSON.stringify(x.opt.legend) === '{"position":"bottom"}' && !('curveType' in x.opt)), JSON.stringify(S.map(x => x.opt)));
        const below = 3 + Math.ceil(280 / 21) + 1;
        ok('i. a two-by-two grid at the top of the Charts tab (CHARTS-TAB): one size, the bottom pair directly below the top pair',
           S.every(x => x.opt.width === 480 && x.opt.height === 280) && S[0].pos[0] === 3 && S[1].pos[0] === 3 &&
           S[2].pos[0] === below && S[3].pos[0] === below && S[0].pos[1] === 1 && S[2].pos[1] === 1 && S[1].pos[1] === 6 && S[3].pos[1] === 6 &&
           S.every(x => x.pos[2] === 0 && x.pos[3] === 0), JSON.stringify(S.map(x => x.pos)));
        ok('i. the 30-day table is the Dashboard\'s last section', h30 + 31 === di.length, di.length + ' rows, table at ' + h30);
        // CHARTS-TAB: Top Games and Accuracy by Game side by side directly below the grid, as they were sized
        const bar = t => spec(allCharts.concat(env.charts).find(c => titleOf(c) === t) || []);   // the main run's bar charts
        const tg = bar('Top Games — Last 7 Days'), ac = bar('Accuracy by Game (sorted lowest first)'), low = below + Math.ceil(280 / 21) + 1;
        ok('CHARTS-TAB: Top Games and Accuracy by Game below the grid, side by side, 500 x 300, data from the Dashboard',
           JSON.stringify(tg.pos) === JSON.stringify([low, 1, 0, 0]) && JSON.stringify(ac.pos) === JSON.stringify([low, 7, 0, 0]) &&
           [tg, ac].every(x => x.opt.width === 500 && x.opt.height === 300 && x.rg.length > 0 && x.rg.every(g => g.sheet === 'Dashboard')),
           JSON.stringify([tg.pos, ac.pos, tg.rg, ac.rg]));
        out.push(['__charts_i', true, JSON.stringify(env.charts)]);
        allCharts.push(...env.charts);
      });
      out.push(['__daily', true, JSON.stringify(daily)]);
      // DASHBOARD-FIXES: every chart takes its names from its header row; without setNumHeaders(1) Sheets may draw
      // the header as data (a "Game" bar). All are built by one helper, so none can be built another way.
      const titleOf = c => (c.find(([k, a]) => k === 'setOption' && a[0] === 'title') || [null, [0, '?']])[1][1];
      const heads = c => c.filter(([k]) => k === 'setNumHeaders').map(([, a]) => JSON.stringify(a)).join();
      const built = [...new Set(allCharts.map(titleOf))].sort();
      ok('i. the Dashboard charts are Top Games, Accuracy and the four trend charts (no level pie), each with setNumHeaders(1)',
         JSON.stringify(built) === JSON.stringify(['Accuracy by Game (sorted lowest first)',
           'Games Started — Last 30 Days (bold: 7-day average)', 'Games Started — Last 90 Days (bold: 28-day average)',
           'Questions Answered — Last 30 Days (bold: 7-day average)', 'Questions Answered — Last 90 Days (bold: 28-day average)',
           'Top Games — Last 7 Days']) &&
         !allCharts.some(c => c.some(([k, a]) => k === 'setChartType' && a[0] === 'PIE')) && allCharts.every(c => heads(c) === '[1]'),
         JSON.stringify(allCharts.map(c => [titleOf(c), heads(c)])));
      const onSheet = c => (c.find(([k]) => k === 'onSheet') || [0, ['?']])[1][0];
      ok('CHARTS-TAB: all six charts are drawn on the Charts tab and none on the Dashboard',
         allCharts.length >= 6 && allCharts.every(c => onSheet(c) === 'Charts'), JSON.stringify(allCharts.map(c => [titleOf(c), onSheet(c)])));
      ok('i. one chart builder: newChart() appears once in the endpoint', (src.match(/newChart\(/g) || []).length === 1,
         (src.match(/newChart\(/g) || []).length + ' newChart( calls');
    }

    // ---- j. DASHBOARD-GLANCE (Jon, 18 Nov 2026): sections A to H on rows of their own, every figure worked out by
    // hand. NOW is Wed 4 Nov 2026 07:00 UTC (London is on UTC in November, as the fake formatDate assumes): this week
    // is from Wed 28 Oct, the previous week from Wed 21 Oct, GA4's last complete day is 3 Nov, and the launch cut-off
    // (14 days) is 21 Oct. Each run goes through sendDailyReport, so its real weekRows, monthRows and prevWeekRows.
    {
      const at = (d, hm) => d + 'T' + hm + ':00.000Z';
      const QI = 5, COR = 6, QA = 9, QC = 10, FT = 13, FV = 14, QID = 17, DET = 18, EL = 19;
      const ev = (ts, event, slug, f) => Object.assign(row(ts, event, slug, 'gcse'), f || {});
      const lines = sh => sh ? dashText(sh).split('\n') : [];
      const block = (ls, title) => {
        const i = ls.findIndex(l => l.indexOf(title) === 0);
        if (i < 0) return null;
        const out = [];
        for (let k = i + 1; k < ls.length && ls[k] !== ''; k++) out.push(ls[k]);
        return out;
      };
      const same = (got, want) => JSON.stringify(got) === JSON.stringify(want);
      const fmtOf = (sh, ls, line, c) => { const r = ls.indexOf(line) + 1; return r > 0 ? (sh.fmt[r + ',' + c] || {}) : {}; };
      const runDash = (rowsIn, opts) => {
        ({ api, env } = load('ok', null, rowsIn, opts));
        api.sendDailyReport();
        const sh = env.sheets['Dashboard'];
        return { sh, ls: lines(sh) };
      };
      const GA4D_HEAD = ['date', 'country', 'activeUsers', 'sessions', 'engagedSessions', 'eventCount'];
      const GA4S_HEAD = ['date', 'sessionSource', 'sessionMedium', 'deviceCategory', 'landingPage', 'sessions', 'engagedSessions', 'activeUsers'];
      const MISSING = 'GA4 figures not available yet.';

      // ---- A. Is it growing? This week (2 Nov): 5 starts of 3 games; quiz-a answers right, right, wrong and one
      // unmarked (4 answers, 2 of 3 marked right = 67%); shot and room answers left out. Previous week (22 Oct): 4
      // starts of 1 game, 2 answers both right (100%). GA4: 10 + 5 engaged sessions this week; today's row and a row
      // before the previous week are outside both, so the previous week is 0: "new".
      const W = '2026-11-02', P = '2026-10-22';
      const ra = [];
      ['quiz-a', 'quiz-a', 'quiz-a', 'quiz-b', 'escape-gamma'].forEach(s => ra.push(ev(at(W, '10:00'), 'game_started', s)));
      [true, true, false].forEach(c => ra.push(ev(at(W, '10:05'), 'question_answered', 'quiz-a', { [COR]: c })));
      ra.push(ev(at(W, '10:06'), 'question_answered', 'quiz-a', { [COR]: '' }));
      ra.push(ev(at(W, '10:07'), 'question_answered', 'trig-wars', { [COR]: true }), ev(at(W, '10:07'), 'question_answered', 'trig-wars', { [COR]: false }));
      for (let i = 0; i < 3; i++) ra.push(ev(at(W, '10:08'), 'question_answered', 'escape-gamma', { [COR]: i === 0 }));
      for (let i = 0; i < 4; i++) ra.push(ev(at(P, '10:00'), 'game_started', 'quiz-a'));
      ra.push(ev(at(P, '10:05'), 'question_answered', 'quiz-a', { [COR]: true }), ev(at(P, '10:05'), 'question_answered', 'quiz-a', { [COR]: true }));
      const ga4dA = [GA4D_HEAD, ['2026-10-30', 'United Kingdom', 5, 10, 10, 99], ['2026-11-03', 'United States', 1, 5, 5, 9],
        ['2026-11-04', 'United Kingdom', 1, 100, 100, 1], ['2026-10-20', 'United Kingdom', 1, 50, 50, 1]];
      let d = runDash(ra, { ga4: { 'GA4 country daily': ga4dA } });
      const headA = 'Games started | Questions answered | % correct | Different games played | Engaged sessions';
      const chA = '▲ 25% | ▲ 100% | ▼ 33 pts | ▲ 200% | ▲ new';
      ok('j. A: this week against the previous 7, % correct in points, "new" when the earlier week is 0',
         same(block(d.ls, 'Is it growing?'), [headA, '5 | 4 | 67% | 3 | 15', chA]), JSON.stringify(block(d.ls, 'Is it growing?')));
      ok('j. A: up is green; % correct is grey though it fell',
         fmtOf(d.sh, d.ls, chA, 1).setFontColor === '#15803d' && fmtOf(d.sh, d.ls, chA, 5).setFontColor === '#15803d' &&
         fmtOf(d.sh, d.ls, chA, 3).setFontColor === '#6b7280', JSON.stringify([1, 2, 3, 4, 5].map(c => fmtOf(d.sh, d.ls, chA, c))));
      // ---- DASHBOARD-PERCENT-CELLS (Jon, 19 Nov 2026): a "0%" left on a cell from an earlier build survives
      // Sheet.clear(); the rebuild must reset it. A count cell is found from this build's output, given a stale "0%",
      // and the same data rebuilt on the same sheet; then every percent-formatted cell must hold a fraction or nothing.
      {
        const sh = d.sh, key = Object.keys(sh.cells).map(k => k.split(',').map(Number)).sort((a, b) => a[0] - b[0] || a[1] - b[1])
          .map(k => k.join(',')).find(k => Number.isInteger(sh.cells[k]) && sh.cells[k] >= 2);
        if (key) sh.numFmt[key] = '0%';
        const was = key ? sh.cells[key] : undefined;
        api.sendDailyReport();
        const sh2 = env.sheets['Dashboard'];
        ok('percent cells: a stale "0%" on a count cell is reset by the rebuild',
           key && sh2 === sh && sh2.cells[key] === was && sh2.numFmt[key] !== '0%',
           key ? key + ' = ' + sh2.cells[key] + ', format ' + JSON.stringify(sh2.numFmt[key]) : 'no count cell >= 2 found');
        const bad = Object.keys(sh2.numFmt).filter(k => String(sh2.numFmt[k]).indexOf('%') >= 0).filter(k => {
          // Text is left out: Sheets shows text unchanged under any number format. Two sections format "n/a" (:735,
          // :872); reported to Jon in DASHBOARD-PERCENT-CELLS, not changed here.
          const v = sh2.cells[k]; return !(v === undefined || v === '' || typeof v === 'string' || (typeof v === 'number' && v >= 0 && v <= 1)); });
        ok('percent cells: every number under a percent format is from 0 to 1 (text and empty cells left out)',
           Object.keys(sh2.cells).length > 0 && bad.length === 0, bad.slice(0, 8).map(k => k + ' = ' + JSON.stringify(sh2.cells[k]) + ' (' + sh2.numFmt[k] + ')').join('; '));
      }
      // ---- no GA4 tabs at all: one line in A, D and E, and the rest of the Dashboard is still built
      d = runDash(ra, {});
      ok('j. a missing GA4 tab gives the line in A, D and E, never an error',
         same(block(d.ls, 'Is it growing?'), [headA, '5 | 4 | 67% | 3 | –', '▲ 25% | ▲ 100% | ▼ 33 pts | ▲ 200% | –', MISSING]) &&
         same(block(d.ls, 'Did my posts bring visitors?'), [MISSING]) && same(block(d.ls, 'Who uses it?'), [MISSING]) &&
         d.ls.filter(l => l === MISSING).length === 3 && d.ls.indexOf('Daily Activity — Last 30 Days') > 0, d.ls.join(' / '));

      // ---- B and C1
      const rb = [];
      const D2 = '2026-11-02', D3 = '2026-11-03';
      const answersOf = (slug, n, right, qid) => { for (let i = 0; i < n; i++) rb.push(ev(at(D2, '10:00'), 'question_answered', slug, { [COR]: i < right, [QID]: qid })); };
      answersOf('quiz-c', 11, 1, 'q1');          // 1 of 11 = 9%: listed
      answersOf('quiz-c', 10, 1, 'q2');          // 1 of 10 = 10%: not under 10%
      answersOf('quiz-c', 9, 0, 'q3');           // 0 of 9: too few answers
      answersOf('quiz-c', 12, 0, 'q4');          // 0 of 12: listed first
      for (let i = 0; i < 3; i++) rb.push(ev(at(D2, '10:00'), 'question_answered', 'quiz-c', { [COR]: '', [QID]: 'q4' }));   // unmarked
      answersOf('escape-gamma', 12, 0, 'lock-1');   // a room's lock, 0 of 12: never listed
      // B2: starts an hour apart (never a class); quits by question_index
      const hourly = (slug, n, day) => { for (let i = 0; i < n; i++) rb.push(ev(at(day, String(8 + i).padStart(2, '0') + ':00'), 'game_started', slug)); };
      const quits = (slug, day, positions) => positions.forEach(q => rb.push(ev(at(day, '20:00'), 'game_abandoned', slug, { [QI]: q })));
      hourly('quiz-d', 12, '2026-10-29'); quits('quiz-d', '2026-10-29', [3, 3, 3, 3, 3, 3, 5, 5, 5, 5]);   // 10 of 12, most at 3 (6)
      hourly('quiz-f', 10, '2026-10-30'); quits('quiz-f', '2026-10-30', [2, 2, 2, 2, 2, 4, 4, 4, 4, 4]);   // 10 of 10, a tie: 2 (5)
      hourly('quiz-e', 9, '2026-10-31'); quits('quiz-e', '2026-10-31', [1, 1, 1, 1, 1, 1, 1, 1, 1]);       // 9 quits: left out
      // QUIT-TIME: quiz-g, 10 fresh starts (detail "fresh" on 5, none on 5) and 5 resumed; 10 quits at position 0, 7 timed
      // (0, 5, 12, 30, 31, 240, 600: median 30, 4 within 30 s, the 0 counted) and 3 from before the redeploy (blank:
      // left out, never 0). quiz-d and quiz-f quit before the redeploy too: both time columns blank.
      hourly('quiz-g', 10, '2026-11-01');
      for (let i = 0; i < 5; i++) rb[rb.length - 1 - i][DET] = 'fresh';
      for (let i = 0; i < 5; i++) rb.push(ev(at('2026-11-01', '19:0' + i), 'game_started', 'quiz-g', { [DET]: 'resumed' }));
      [0, 5, 12, 30, 31, 240, 600, '', '', ''].forEach(t => rb.push(ev(at('2026-11-01', '20:00'), 'game_abandoned', 'quiz-g', { [QI]: 0, [EL]: t })));
      // C1: class-a, 10 starts 29 minutes apart from 09:00 (last 13:21); answers at 09:05 x5 and 13:50 x2 are in, 13:52
      // (31 minutes after the last) and 08:59 (before the first) are out: 7. class-b, 6 + 6 starts with a 31-minute gap
      // between: two runs of 6, none counted. class-c, 9 starts 10 minutes apart: not counted.
      const stepped = (slug, day, first, n, step) => { const t0 = Date.parse(at(day, first)); for (let i = 0; i < n; i++) rb.push(ev(new Date(t0 + i * step * 60000).toISOString(), 'game_started', slug)); };
      stepped('class-a', D2, '09:00', 10, 29);
      [['09:05', 5], ['13:50', 2], ['13:52', 1], ['08:59', 1]].forEach(([hm, n]) => { for (let i = 0; i < n; i++) rb.push(ev(at(D2, hm), 'question_answered', 'class-a', { [COR]: true })); });
      stepped('class-b', D3, '09:00', 6, 29); stepped('class-b', D3, '11:56', 6, 29);
      stepped('class-c', D3, '14:00', 9, 10);
      d = runDash(rb, {});
      const b1 = block(d.ls, 'Check these questions');
      ok('j. B1: under 10% right on 10+ marked answers, lowest first; 10% of 10, 0 of 9 and a room\'s lock not listed',
         same(b1, ['Game | Level | Question id | Marked answers | % right', 'quiz-c | gcse | q4 | 12 | 0', 'quiz-c | gcse | q1 | 11 | 9%',
           'Decode an id: python scripts/decode-question-ids.py <game> --id <id>']), JSON.stringify(b1));
      ok('j. B1: each flagged row on a red background',
         fmtOf(d.sh, d.ls, 'quiz-c | gcse | q4 | 12 | 0', 1).setBackground === '#fee2e2' && fmtOf(d.sh, d.ls, 'quiz-c | gcse | q1 | 11 | 9%', 5).setBackground === '#fee2e2');
      const b2 = block(d.ls, 'Where students quit');
      ok('j. B2: 10+ quits, highest % first, the position most quit at; 9 quits left out; fresh and resumed starts apart; ' +
         'median time to quit and quits within 30 s over timed quits only (blank rows left out, never 0)',
         same(b2, ['Game | Starts (fresh) | Starts (resumed) | Tried | Abandoned | % abandoned | % abandoned (of tried) | ' +
           'Most quit at position | Quit there | Median time to quit (s) | Quit within 30 s',
           'quiz-f | 10 | 0 | not yet | 10 | 1 | not yet | 2 | 5 |  | ',
           'quiz-d | 12 | 0 | not yet | 10 | 83% | not yet | 3 | 6 |  | ', 'quiz-g | 10 | 5 | not yet | 10 | 67% | not yet | 0 | 10 | 30 | 4',
           "Position is the last question answered (0 = none). Times count from this visit's Start; older quits carry no time and are left out of the two time columns."]),
         JSON.stringify(b2));
      const c1 = block(d.ls, 'Probably a class');
      ok('j. C1: 10 starts 29 minutes apart counted; a 31-minute gap splits a run; 9 starts not counted',
         same(c1, ['Game | Date | First start | Last start | Starts | Questions answered', 'class-a | 2026-11-02 | 09:00 | 13:21 | 10 | 7']), JSON.stringify(c1));

      // ---- C2, C3 and H
      const rm = [];
      [at('2026-11-03', '15:29'), at('2026-11-03', '15:30'), at('2026-10-31', '10:00'), at('2026-11-02', '08:59'), at('2026-11-01', '22:00'),
        at('2026-10-28', '18:00')].forEach(t => rm.push(ev(t, 'game_started', 'quiz-w')));
      for (let i = 0; i < 3; i++) rm.push(ev(at(W, '11:00'), 'filter_applied', '', { [FT]: 'search', [FV]: 'v1|page=games;q=ratio' }));
      rm.push(ev(at(W, '11:00'), 'filter_applied', '', { [FT]: 'chip', [FV]: 'v1|page=games;level=gcse' }));
      rm.push(ev(at(P, '11:00'), 'filter_applied', '', { [FT]: 'search', [FV]: 'v1|page=games;q=ratio' }));   // the week before: out
      [['fact_viewed', 8], ['fact_expanded', 3], ['fact_game_clicked', 2], ['fact_shared', 1]].forEach(([e, n]) => {
        for (let i = 0; i < n; i++) rm.push(ev(at(W, '12:00'), e, 'misunderstood-maths')); });
      rm.push(ev(at(P, '12:00'), 'fact_viewed', 'misunderstood-maths'));   // the week before: out
      d = runDash(rm, {});
      const c2 = block(d.ls, 'When it is used');
      ok('j. C2: Tue 15:29 is the school day, 15:30 is not; Saturday 10:00 is Sat-Sun',
         same(c2, ['Days | Before 09:00 | 09:00-15:30 | 15:30-18:00 | 18:00-22:00 | After 22:00', 'Mon-Fri | 1 | 1 | 1 | 1 | 0',
           'Sat-Sun | 0 | 1 | 0 | 0 | 1', 'School day = 09:00-15:30, Mon-Fri. Term dates not applied.']), JSON.stringify(c2));
      const c3 = block(d.ls, 'What people look for on the portal');
      ok('j. C3: filters by type and value, most first, this week only',
         same(c3, ['Filter | Value | Times', 'search | v1|page=games;q=ratio | 3', 'chip | v1|page=games;level=gcse | 1']), JSON.stringify(c3));
      const h = block(d.ls, 'Misunderstood Maths');
      ok('j. H: facts viewed, expanded, game links, shared, clicks as % of views',
         same(h, ['Facts viewed | Expanded | Game links clicked | Shared | Game clicks % of views', '8 | 3 | 2 | 1 | 25%']), JSON.stringify(h));

      // ---- D and E (GA4). Sources this week: lnkd.in (LinkedIn), m.facebook.com (Facebook), google / organic (Google
      // search), bing / organic (Other search), (direct) (Direct), www.tes.com (Tes), duckduckgo / referral (Other);
      // today's row is out. The week before: LinkedIn 2 and Google 20 engaged. Countries this week: UK 30 + 20 of 72.
      const ga4s = [GA4S_HEAD,
        ['2026-10-30', 'lnkd.in', 'referral', 'mobile', '/games/a/', 10, 6, 9],
        ['2026-11-02', 'm.facebook.com', 'referral', 'mobile', '/', 4, 1, 4],
        ['2026-11-02', 'google', 'organic', 'desktop', '/', 20, 15, 18],
        ['2026-11-02', 'bing', 'organic', 'desktop', '/games/b/', 5, 4, 5],
        ['2026-11-02', '(direct)', '(none)', 'tablet', '/', 8, 2, 8],
        ['2026-11-03', 'www.tes.com', 'referral', 'desktop', '/games/a/', 3, 3, 3],
        ['2026-11-03', 'duckduckgo', 'referral', 'mobile', '/games/c/', 2, 1, 2],
        ['2026-11-04', 'google', 'organic', 'desktop', '/', 99, 99, 99],
        ['2026-10-22', 'lnkd.in', 'referral', 'mobile', '/', 4, 2, 4],
        ['2026-10-22', 'google', 'organic', 'desktop', '/', 30, 20, 25]];
      const ga4d = [GA4D_HEAD, ['2026-10-30', 'United Kingdom', 5, 10, 30, 99], ['2026-11-02', 'United Kingdom', 5, 10, 20, 99],
        ['2026-11-02', 'United States', 1, 5, 10, 9], ['2026-11-03', 'India', 1, 9, 6, 9], ['2026-11-03', 'Ireland', 1, 2, 3, 9],
        ['2026-11-03', 'Germany', 1, 2, 2, 9], ['2026-11-03', 'France', 1, 1, 1, 9], ['2026-10-22', 'United Kingdom', 1, 1, 40, 1],
        ['2026-11-04', 'France', 1, 500, 500, 1]];
      d = runDash([], { ga4: { 'GA4 country daily': ga4d, 'GA4 sources daily': ga4s } });
      const d1 = block(d.ls, 'Visitors by channel');
      ok('j. D1: lnkd.in is LinkedIn, m.facebook.com Facebook, google/organic Google search, bing/organic Other search, (direct) Direct',
         same(d1, ['Channel | Sessions | Engaged sessions | % engaged | Change in engaged sessions', 'Google search | 20 | 15 | 75% | ▼ 25%',
           'Other search | 5 | 4 | 80% | ▲ new', 'LinkedIn | 10 | 6 | 60% | ▲ 200%', 'Facebook | 4 | 1 | 25% | ▲ new', 'Tes | 3 | 3 | 1 | ▲ new',
           'Direct | 8 | 2 | 25% | ▲ new', 'Other | 2 | 1 | 50% | ▲ new']), JSON.stringify(d1));
      ok('j. D1: a fall is red, a rise green', fmtOf(d.sh, d.ls, 'Google search | 20 | 15 | 75% | ▼ 25%', 5).setFontColor === '#b91c1c' &&
         fmtOf(d.sh, d.ls, 'LinkedIn | 10 | 6 | 60% | ▲ 200%', 5).setFontColor === '#15803d');
      const d2 = block(d.ls, 'Top landing pages');
      ok('j. D2: landing pages by engaged sessions, this week only',
         same(d2, ['Landing page | Engaged sessions | Sessions', '/ | 18 | 32', '/games/a/ | 9 | 13', '/games/b/ | 4 | 5', '/games/c/ | 1 | 2']), JSON.stringify(d2));
      ok('j. E: the UK share of engaged sessions', same(block(d.ls, 'Who uses it?'), ['UK share of engaged sessions | 69% | 50 of 72']),
         JSON.stringify(block(d.ls, 'Who uses it?')));
      const e5 = block(d.ls, 'Top 5 countries'), dv = block(d.ls, 'Devices');
      ok('j. E: top 5 countries and the device split, by engaged sessions',
         same(e5, ['Country | Engaged sessions | Share', 'United Kingdom | 50 | 69%', 'United States | 10 | 14%', 'India | 6 | 8%',
           'Ireland | 3 | 4%', 'Germany | 2 | 3%']) &&
         same(dv, ['Device | Engaged sessions | Share', 'mobile | 8 | 25%', 'desktop | 22 | 69%', 'tablet | 2 | 6%']), JSON.stringify([e5, dv]));
      ok('j. A: engaged sessions summed from GA4 country daily, 72 against 40',
         same((block(d.ls, 'Is it growing?') || []).slice(1), ['0 | 0 | n/a | 0 | 72', '▬ 0% | ▬ 0% | n/a | ▬ 0% | ▲ 80%']), JSON.stringify(block(d.ls, 'Is it growing?')));

      // ---- F and G. Launches: 13 days ago in, 15 days ago out, exactly 14 in, a future date out.
      const launch = { 'quiz-new': '2026-10-22', 'old-game': '2026-10-20', 'gamma': '2026-10-25', 'trig-wars': '2026-11-01',
        'edge-game': '2026-10-21', 'future-game': '2026-11-20' };
      const rf = [];
      ['2026-10-21', '2026-10-23', '2026-10-30', W].forEach(day => rf.push(ev(at(day, '10:00'), 'game_started', 'quiz-new')));   // 21 Oct is before its launch
      [true, true, true, false, ''].forEach(c => rf.push(ev(at(W, '10:05'), 'question_answered', 'quiz-new', { [COR]: c })));
      rf.push(ev(at(W, '10:30'), 'game_completed', 'quiz-new'), ev(at(W, '10:31'), 'game_completed', 'quiz-new'));
      rf.push(ev(at(W, '10:00'), 'game_started', 'old-game'));
      for (let i = 0; i < 4; i++) rf.push(ev(at(W, String(10 + i) + ':00'), 'game_started', 'escape-gamma'));
      rf.push(ev(at(W, '11:00'), 'game_completed', 'escape-gamma', { [QA]: 3, [QC]: 3, [DET]: 'escaped wrongs:0 hints:1 used:600 played:580 locks:100,250,400' }));
      rf.push(ev(at(W, '12:00'), 'game_completed', 'escape-gamma', { [QA]: 3, [QC]: 2, [DET]: 'timeout wrongs:2 hints:0 used:900 played:900 locks:300,-,120' }));
      for (let i = 0; i < 6; i++) rf.push(ev(at(W, '11:30'), 'question_answered', 'escape-gamma', { [COR]: i < 2 }));
      for (let i = 0; i < 2; i++) rf.push(ev(at(W, String(14 + i) + ':00'), 'game_started', 'trig-wars'));
      for (let i = 0; i < 3; i++) rf.push(ev(at(W, '14:05'), 'question_answered', 'trig-wars', { [COR]: true }));
      rf.push(ev(at(W, '14:30'), 'game_completed', 'trig-wars'));
      ['lock-a:1', 'lock-a:2', 'lock-b:1'].forEach(x => rf.push(ev(at(W, '11:10'), 'hint_used', 'escape-gamma', { [DET]: x })));
      rf.push(ev(at(W, '11:10'), 'hint_used', 'escape-delta', { [DET]: 'lock-z:1' }));
      d = runDash(rf, { launch });
      const f = block(d.ls, 'New games');
      ok('j. F: launched 13 and 14 days ago in, 15 days ago out; rooms by escapes, shot games "–", newest first',
         same(f, ['Game | Launched | Starts | Tried | Questions answered | % correct | Completed | Completed (of tried)',
           'trig-wars | 2026-11-01 | 2 | not yet | – | – | 1 | not yet', 'gamma | 2026-10-25 | 4 | not yet | – | 1 escaped (25%) | 2 | not yet',
           'quiz-new | 2026-10-22 | 3 | not yet | 5 | 75% | 2 | not yet', 'edge-game | 2026-10-21 | 0 | not yet | 0 | n/a | 0 | not yet']),
         JSON.stringify(f));
      const gh = block(d.ls, 'Hints by lock');
      ok('j. G: hints by room and lock (the lock id before ":"), most first',
         same(gh, ['Room | Lock | Hints', 'escape-gamma | lock-a | 2', 'escape-delta | lock-z | 1', 'escape-gamma | lock-b | 1']), JSON.stringify(gh));
      const gt = block(d.ls, 'Time per lock');
      ok('j. G: time per lock from "locks:" (seconds since the previous lock opened), averaged over the runs that opened it',
         same(gt, ['Room | Lock | Runs that opened it | Average time', 'escape-gamma | lock 1 | 2 | 2 min 20 s', 'escape-gamma | lock 2 | 1 | 2 min 30 s',
           'escape-gamma | lock 3 | 2 | 2 min 15 s']), JSON.stringify(gt));
      ok('j. G: Table 4b first, then hints and time per lock; the older tables follow and Daily Activity is last',
         ['Escape Rooms — Last 7 Days', 'Hints by lock', 'Time per lock', 'Misunderstood Maths', 'Top Games — Last 7 Days', 'Accuracy by Game',
           'Hardest Questions', 'Level Breakdown', 'Daily Activity — Last 30 Days'].map(t => d.ls.findIndex(l => l.indexOf(t) === 0))
           .every((v, i, a) => v > 0 && (i === 0 || v > a[i - 1])), d.ls.join(' / '));
      d = runDash(rf, { launch: 'fail' });
      ok('j. F: a failed launch-dates fetch gives the line and the Dashboard carries on',
         same(block(d.ls, 'New games'), ['Launch dates could not be read today.']) && d.ls.indexOf('Daily Activity — Last 30 Days') > 0,
         JSON.stringify(block(d.ls, 'New games')));
    }

    // ---- k. TREND-SPEED (4 Dec 2026). The trend tables from one pass, each row's London day formatted once per UTC
    // hour: big is 117 days of rows (11 Jul to NOW, 4 Nov 07:00Z), 18 in every hour, so every hour of the day on both
    // sides of the 25 Oct clock change, 22:xx UTC in summer (23:xx London, the same day) among them. Through
    // rebuildDashboard with no week or month rows, so no other section formats a row; its tables go to Python
    // (daily_checks, as "big"). Then the tabs: kept in place, never deleted or recreated, and an overlapping run's
    // "already exists" survived.
    {
      const big = [], ev = ['game_started', 'question_answered', 'question_answered'], sl = ['alpha-q', 'escape-alpha', 'trig-wars', 'alpha-q'];
      for (let h = Date.parse('2026-07-11T00:00:00Z'); h < NOW; h += 3600000) {
        for (let i = 0; i < 18; i++) {
          const ts = new RealDate(h + (i * 3 + (h / 3600000) % 3) * 60000).toISOString();
          big.push(row(ts, ev[i % 3], sl[(i + h / 3600000) % 4], 'gcse', i % 2 === 0, ''));
        }
      }
      const hours = new Set(big.map(r => Math.floor(Date.parse(r[0]) / 3600000))).size;
      ({ api, env } = load('ok', null, big, { tabs: ['Trend data', 'Dashboard', 'Notes'] }));
      const kb = api.rptLoadKinds();
      env.fmt = 0;
      let err = '';
      try { api.rebuildDashboard([], [], col, kb, [], big); } catch (e) { err = e.stack || String(e); }
      const calls = env.fmt;
      ok('k. the big fixture: at least 50,000 rows, more than one an hour, 117 days', big.length >= 50000 && big.length > 2 * hours && hours >= 116 * 24,
         big.length + ' rows, ' + hours + ' hours');
      ok('k. the trend build formats a date at most once per UTC hour holding a row, plus a few (one pass, one hour cache)',
         !err && calls > 0 && calls <= hours + 10, err || calls + ' formatDate calls for ' + hours + ' hours');
      ok('k. existing tabs are cleared in place, never deleted or recreated: their order is unchanged, and the missing Charts tab is made directly after the Dashboard (CHARTS-TAB)',
         JSON.stringify(env.order) === JSON.stringify(['events', 'Trend data', 'Dashboard', 'Charts', 'Notes']) && env.insertIdx['Charts'] === 3,
         JSON.stringify([env.order, env.insertIdx]));
      const sh = env.sheets['Dashboard'], tab = env.sheets['Trend data'];
      const cellsAt = (sh, r0, n) => { const t = []; for (let r = r0; r < r0 + n; r++) t.push([1, 2, 3, 4, 5].map(c => sh.cells[r + ',' + c])); return t; };
      const headRow = (sh, text) => { const k = sh && Object.keys(sh.cells).find(k => sh.cells[k] === text && k.split(',')[1] === '1'); return k ? Number(k.split(',')[0]) : -1; };
      const h30 = headRow(sh, 'Daily Activity — Last 30 Days'), h90 = headRow(tab, 'Daily Activity — Last 90 Days');
      out.push(['__daily_big', true, JSON.stringify({ big: {
        rows: big.map(r => [r[0], r[1], r[2]]),
        head30: h30 > 0 ? cellsAt(sh, h30 + 1, 1)[0] : null, t30: h30 > 0 ? cellsAt(sh, h30 + 2, 30) : null,
        head90: h90 > 0 ? cellsAt(tab, h90 + 1, 1)[0] : null, t90: h90 > 0 ? cellsAt(tab, h90 + 2, 90) : null, h90,
        fmt30: h30 > 0 ? [3, 5].map(c => sh.numFmt[(h30 + 2) + ',' + c]) : null } })]);

      // CHARTS-TAB: a Charts tab that already exists, anywhere, is used where it is (Jon's order stands)
      ({ api, env } = load('ok', null, rows, { tabs: ['Charts', 'Trend data', 'Dashboard'] }));
      err = '';
      try { api.rebuildDashboard([], [], col, api.rptLoadKinds(), [], rows); } catch (e) { err = e.stack || String(e); }
      ok('CHARTS-TAB: an existing Charts tab is not moved, and the charts are drawn on it',
         !err && JSON.stringify(env.order) === '["events","Charts","Trend data","Dashboard"]' && !('Charts' in env.insertIdx) &&
         env.charts.length > 0 && env.charts.every(c => c[0][1][0] === 'Charts'), err || JSON.stringify([env.order, env.insertIdx]));

      // an overlapping run: the tabs exist, but this run's first look misses them (the other run was making them)
      ({ api, env } = load('ok', null, rows, { tabs: ['Trend data', 'Dashboard', 'Charts'], race: ['Trend data', 'Dashboard', 'Charts'] }));
      err = '';
      try { api.rebuildDashboard([], [], col, api.rptLoadKinds(), [], rows); } catch (e) { err = e.stack || String(e); }
      ok('k. an overlapping run: insertSheet says "already exists" after a miss, and the run completes on the existing tabs, in place',
         !err && JSON.stringify(env.raceHit.slice().sort()) === '["Charts","Dashboard","Trend data"]' &&
         JSON.stringify(env.order) === '["events","Trend data","Dashboard","Charts"]' &&
         env.sheets['Trend data'].cells['1,1'] === 'Daily Activity — Last 90 Days' && headRow(env.sheets['Dashboard'], 'Daily Activity — Last 30 Days') > 0,
         err || JSON.stringify([env.raceHit, env.order]));
    }

    // ---- CHARTS-TAB Amendment 1 (4 Dec 2026): a week with no question ids, no question games and no rooms (a shot
    // game only). The Dashboard says so in each 7-day answer table, in the email's words, and writes no decode line;
    // the email's body is handed to Python, which holds it to the code before the change (email_checks).
    {
      const er = [];
      for (let i = 0; i < 5; i++) er.push(row(Y, 'question_answered', 'trig-wars', 'gcse', i < 2, ''));
      er.push(row(Y, 'game_started', 'trig-wars', 'gcse'));
      ({ api, env } = load('ok', null, er));
      let err = '';
      try { api.sendDailyReport(); } catch (e) { err = e.stack || String(e); }
      out.push(['__email_empty', true, (env.mails[0] || { body: '' }).body]);
      const dl = env.sheets['Dashboard'] ? dashText(env.sheets['Dashboard']).split('\n') : [];
      const after = head => { const i = dl.indexOf(head); return i < 0 ? null : dl.slice(i + 1, i + 3); };
      const hh = dl.findIndex(l => /^Hardest Questions/.test(l)), ah = dl.findIndex(l => l.indexOf('Accuracy by Game — Last 7 Days') === 0);
      const eh = dl.findIndex(l => l.indexOf('Escape Rooms — Last 7 Days') === 0);
      ok('CHARTS-TAB: an empty week: each 7-day answer table says so in the email\'s words, and no decode line',
         !err && ah > 0 && hh > 0 && eh > 0 &&
         JSON.stringify(dl.slice(ah + 1, ah + 4)) === JSON.stringify(['Game | Answers | Correct | Accuracy %', 'None reached 30 answers.', '']) &&
         JSON.stringify(dl.slice(hh + 1, hh + 4)) === JSON.stringify(['Game | Level | Question id | Attempts | Correct | Accuracy %', 'None reached 10 attempts.', '']) &&
         JSON.stringify(dl.slice(eh + 1, eh + 3)) === JSON.stringify(['Room | Started | Tried | Escaped | Escape % | Escape % (of tried) | Timed out | Attempts per lock', 'None played.']) &&
         !dl.some(l => l.indexOf('Decode an id') === 0),
         err || JSON.stringify([dl.slice(ah, ah + 4), dl.slice(hh, hh + 4), dl.slice(eh, eh + 3)]));
    }

    // ---- FIRST-ANSWER (Jon, 4 Dec 2026). Tried = question_answered rows with first_answer TRUE or "true", never blank.
    // The fixture: the first flagged row on 22 Oct (before the week, 28 Oct, and yesterday, 3 Nov). Yesterday: tq 3
    // starts, 2 runs tried (one flag the boolean, one the string "true"), 4 answers, 1 completed; escape-tr 2 starts,
    // each run's first lock attempt flagged, 4 attempts all numbered 1 (rooms number attempts per lock), 3 right, 1
    // escape. 30 Oct: qq 12 starts, 8 tried, 10 quits, 6 after an answer (position 2), 4 before any (0). Launch dates:
    // tq 25 Oct (after the first flag: shown), fq 22 Oct (the first flag's day: "from 2026-10-22").
    {
      const FA = HEAD.indexOf('first_answer'), QIX = HEAD.indexOf('question_index');
      const ans = (ts, slug, level, qi, correct, flag) => { const r = row(ts, 'question_answered', slug, level, correct, ''); r[QIX] = qi; r[FA] = flag === undefined ? '' : flag; return r; };
      const base = () => {
        const tr = [];
        ['game_started', 'game_started', 'game_started'].forEach(e => tr.push(row(Y, e, 'tq', 'gcse')));
        tr.push(ans(Y, 'tq', 'gcse', 1, true, true), ans(Y, 'tq', 'gcse', 2, false), ans(Y, 'tq', 'gcse', 3, true), ans(Y, 'tq', 'gcse', 1, true, 'true'));
        tr.push(completed('tq', 3, 2));
        ['game_started', 'game_started'].forEach(e => tr.push(row(Y, e, 'escape-tr', 'all')));
        tr.push(ans(Y, 'escape-tr', 'all', 1, false, true), ans(Y, 'escape-tr', 'all', 1, true), ans(Y, 'escape-tr', 'all', 1, true, true), ans(Y, 'escape-tr', 'all', 1, true));
        tr.push(completed('escape-tr', 3, 3));
        const Q = '2026-10-30T10:00:00.000Z';
        for (let i = 0; i < 12; i++) tr.push(row(Q, 'game_started', 'qq', 'gcse'));
        for (let i = 0; i < 8; i++) tr.push(ans(Q, 'qq', 'gcse', 1, true, true));
        for (let i = 0; i < 10; i++) { const r = row(Q, 'game_abandoned', 'qq', 'gcse'); r[QIX] = i < 6 ? 2 : 0; tr.push(r); }
        tr.push(row('2026-10-23T10:00:00.000Z', 'game_started', 'fq', 'gcse'), ans('2026-10-23T10:00:00.000Z', 'fq', 'gcse', 1, true, true));
        return tr;
      };
      const launch = { tq: '2026-10-25', fq: '2026-10-22' };
      const blockOf = (ls, title) => { const i = ls.findIndex(l => l.indexOf(title) === 0); if (i < 0) return null; const o = []; for (let k = i + 1; k < ls.length && ls[k] !== ''; k++) o.push(ls[k]); return o; };
      const runT = rowsIn => {
        ({ api, env } = load('ok', null, rowsIn, { launch }));
        let err = '';
        try { api.sendDailyReport(); } catch (e) { err = e.stack || String(e); }
        const ls = env.sheets['Dashboard'] ? dashText(env.sheets['Dashboard']).split('\n') : [];
        return { err, mail: (env.mails[0] || { body: '' }).body, ls };
      };
      // flagged from 22 Oct: every window has the flag
      const first = ans('2026-10-22T09:00:00.000Z', 'old-q', 'gcse', 1, true, true);
      let d = runT([first].concat(base()));
      const mail = d.mail.split('\n');
      ok('FIRST-ANSWER: the email: Games tried under Games started, and the completion rate of tried under the existing one',
         !d.err && mail.indexOf('  Games started:      5') >= 0 && mail[mail.indexOf('  Games started:      5') + 1] === '  Games tried:        4' &&
         mail[mail.findIndex(l => l.indexOf('  Completion rate:    ') === 0) + 1] === '  Completion rate (of tried): 50%',
         d.err || JSON.stringify(mail.slice(0, 16)));
      ok('FIRST-ANSWER: the email\'s top games: each line adds its tried runs and the completed % of tried',
         mail.indexOf('  1. tq — 3 starts, 1 completed (33%), 2 tried (50% completed)') >= 0 &&
         mail.indexOf('  2. escape-tr — 2 starts, 1 completed (50%), 2 tried (50% completed)') >= 0, JSON.stringify(mail.slice(10, 16)));
      ok('FIRST-ANSWER: the email\'s rooms: the escape rate of tried after the existing line',
         mail.indexOf('  1. escape-tr — 2 started, 1 escaped (50%), 0 timed out, 1.3 attempts per lock opened; escape rate of tried: 50% of 2') >= 0,
         JSON.stringify(mail.filter(l => l.indexOf('escape-tr') >= 0)));
      ok('FIRST-ANSWER: the Dashboard\'s rooms: Tried after Started, the escape rate of tried after Escape %',
         (blockOf(d.ls, 'Escape Rooms — Last 7 Days') || []).indexOf('escape-tr | 2 | 2 | 1 | 50% | 50% | 0 | 1.3') >= 0,
         JSON.stringify(blockOf(d.ls, 'Escape Rooms — Last 7 Days')));
      ok('FIRST-ANSWER: the quit table: Tried after the starts, % abandoned (of tried) = quits after an answer over runs tried',
         (blockOf(d.ls, 'Where students quit') || []).indexOf('qq | 12 | 0 | 8 | 10 | 83% | 75% | 2 | 6 |  | ') >= 0,
         JSON.stringify(blockOf(d.ls, 'Where students quit')));
      ok('FIRST-ANSWER: new games: Tried after Starts and Completed (of tried) after Completed; a game launched on the first flag\'s day reads "from"',
         JSON.stringify(blockOf(d.ls, 'New games')) === JSON.stringify(['Game | Launched | Starts | Tried | Questions answered | % correct | Completed | Completed (of tried)',
           'tq | 2026-10-25 | 3 | 2 | 4 | 75% | 1 | 50%', 'fq | 2026-10-22 | 1 | from 2026-10-22 | 1 | 1 | 0 | from 2026-10-22']),
         JSON.stringify(blockOf(d.ls, 'New games')));
      // flagged only from yesterday 10:00: every window here began before it
      d = runT(base().filter(r => r[2] !== 'qq' && r[2] !== 'fq'));
      const m2 = d.mail.split('\n');
      ok('FIRST-ANSWER: a window that begins before the first flagged row reads "from <date>", never a partial count',
         !d.err && m2.indexOf('  Games tried:        from 2026-11-03') >= 0 && m2.indexOf('  Completion rate (of tried): from 2026-11-03') >= 0 &&
         m2.indexOf('  1. tq — 3 starts, 1 completed (33%), tried: from 2026-11-03') >= 0 &&
         m2.some(l => /escape-tr .*; escape rate of tried: from 2026-11-03$/.test(l)) &&
         (blockOf(d.ls, 'Escape Rooms — Last 7 Days') || []).indexOf('escape-tr | 2 | from 2026-11-03 | 1 | 50% | from 2026-11-03 | 0 | 1.3') >= 0,
         d.err || JSON.stringify([m2.slice(0, 16), blockOf(d.ls, 'Escape Rooms — Last 7 Days')]));
      // no first_answer column at all (a Sheet before the redeploy): "not yet", and every other figure as with blank cells
      const noCol = rows.map(r => r.slice(0, FA));
      ({ api, env } = load('ok', null, noCol, { head: HEAD.slice(0, FA) }));
      let err = '';
      try { api.sendDailyReport(); } catch (e) { err = e.stack || String(e); }
      out.push(['__email_nocol', true, (env.mails[0] || { body: '' }).body]);
      const dNo = env.sheets['Dashboard'] ? dashText(env.sheets['Dashboard']).replace(/Last updated: [^|\n]*/, '') : '';
      ({ api, env } = load('ok', null, rows));
      api.sendDailyReport();
      const dBlank = env.sheets['Dashboard'] ? dashText(env.sheets['Dashboard']).replace(/Last updated: [^|\n]*/, '') : '';
      ok('FIRST-ANSWER: a Sheet with no first_answer column reads "not yet" and gives the same Dashboard as blank cells',
         !err && dNo === dBlank && dNo.indexOf('not yet') >= 0, err || 'the Dashboards differ');
    }

    // ---- PUZZLE-KIND (Jon, 5 Dec 2026). guess-p is a puzzle (FIXTURE_GAMES): every guess a question_answered, correct only
    // on the solving guess, the first of each run flagged, every guess carrying one question_id (so hardest questions
    // would show it if a puzzle reached them). Yesterday (3 Nov), 5 runs and 13 guesses: solved in 3 and in 2 (game_completed
    // score 3 and 2), lost after 6 (score 0), quit after 1, and a solving guess whose game_completed never came (the tab
    // closed): tried 5, solved 2, not solved 1, 2.5 guesses per solve, 40% solved of tried; 3 guesses are correct, so
    // solved read from correct would be 3, and guesses over every completion 11 (5.5 a solve). 30 Oct: 10 runs started at
    // 10:00, each solved on its 4th guess at 10:05 (a probable class). The week: starts 15, tried 15, solved 12, not
    // solved 1, 53 guesses, 45 of them in solves: 3.75, so 3.8; 80%. quiz-p, a question game, yesterday: 2 starts, 30
    // answers, 12 right. old-q's flagged answer on 22 Oct is the first flag, so every window has Tried. guess-p launched
    // on 29 Oct.
    {
      const FA = HEAD.indexOf('first_answer'), SC = HEAD.indexOf('score'), QA = HEAD.indexOf('questions_answered');
      const P = 'guess-p', D30 = '2026-10-30T10:00:00.000Z', D30b = '2026-10-30T10:05:00.000Z';
      const guess = (ts, correct, flag) => { const r = row(ts, 'question_answered', P, 'all', correct, 'hpuzzle01'); r[FA] = flag ? true : ''; return r; };
      const done = (ts, score, n) => { const r = row(ts, 'game_completed', P, 'all'); r[SC] = score; r[QA] = n; return r; };
      const run = (ts, results, end) => {
        const o = [row(ts, 'game_started', P, 'all')];
        results.forEach((c, i) => o.push(guess(ts, c, i === 0)));
        if (end) o.push(end);
        return o;
      };
      const pz = [];
      pz.push(...run(Y, [false, false, true], done(Y, 3, 3)));
      pz.push(...run(Y, [false, true], done(Y, 2, 2)));
      pz.push(...run(Y, [false, false, false, false, false, false], done(Y, 0, 6)));
      pz.push(...run(Y, [false], row(Y, 'game_abandoned', P, 'all')));
      pz.push(...run(Y, [true]));
      for (let i = 0; i < 10; i++) {
        pz.push(row(D30, 'game_started', P, 'all'));
        [false, false, false, true].forEach((c, k) => pz.push(guess(D30b, c, k === 0)));
        pz.push(done(D30b, 4, 4));
      }
      const qp = [row(Y, 'game_started', 'quiz-p', 'gcse'), row(Y, 'game_started', 'quiz-p', 'gcse')];
      for (let i = 0; i < 30; i++) qp.push(row(Y, 'question_answered', 'quiz-p', 'gcse', i < 12, ''));
      const firstFlag = row('2026-10-22T09:00:00.000Z', 'question_answered', 'old-q', 'gcse', true, ''); firstFlag[FA] = true;
      const all = [firstFlag].concat(pz, qp);
      const launch = { 'guess-p': '2026-10-29' };
      const blockOf = (ls, title) => { const i = ls.findIndex(l => l.indexOf(title) === 0); if (i < 0) return null; const o = []; for (let k = i + 1; k < ls.length && ls[k] !== ''; k++) o.push(ls[k]); return o; };
      const same = (got, want) => JSON.stringify(got) === JSON.stringify(want);
      const runP = rowsIn => {
        ({ api, env } = load('ok', null, rowsIn, { launch }));
        let err = '';
        try { api.sendDailyReport(); } catch (e) { err = e.stack || String(e); }
        const ls = env.sheets['Dashboard'] ? dashText(env.sheets['Dashboard']).split('\n') : [];
        return { err, mail: (env.mails[0] || { body: '' }).body, ml: (env.mails[0] || { body: '' }).body.split('\n'), ls };
      };
      const LINE = 'Left out of accuracy (a puzzle: every guess counts as an answer, only the solving guess is correct; see Puzzles): guess-p.';
      const PHEAD = 'Puzzle | Tried | Solved | Solved % (of tried) | Not solved | Average guesses per solve';

      ({ api, env } = load('ok', null, all, { launch }));
      const kp = api.rptLoadKinds();
      ok('PUZZLE-KIND: rptKind: answer_kind "puzzle" is a puzzle; a room, a shot, a question game and an unknown game unchanged',
         api.rptKind(P, kp) === 'puzzle' && api.rptKind('escape-alpha', kp) === 'room' && api.rptKind('trig-wars', kp) === 'shot' &&
         api.rptKind('alpha-q', kp) === 'question' && api.rptKind('unknown-game', kp) === 'question', api.rptKind(P, kp));
      const rp = api.rptBuild(all.filter(r => r[0].indexOf('2026-11-03') === 0), col, kp);
      ok('PUZZLE-KIND: the model: a puzzle is never in accuracy, overall or hardest, and sends no question_id count',
         same(rp.games.map(g => g.slug), ['quiz-p']) && rp.overall.total === 30 && rp.overall.correct === 12 && rp.hardest.length === 0 &&
         rp.idGames === 0 && rp.shots.length === 0, JSON.stringify([rp.games, rp.overall, rp.hardest, rp.idGames]));
      ok('PUZZLE-KIND: the model: tried 5, solved 2 (from game_completed score), not solved 1, 2.5 guesses per solve',
         same(rp.puzzles.map(p => [p.slug, p.tried, p.solved, p.notSolved, p.perSolve]), [[P, 5, 2, 1, 2.5]]), JSON.stringify(rp.puzzles));

      let d = runP(all);
      ok('PUZZLE-KIND: the email: Questions answered counts every guess; overall accuracy and accuracy by game leave the puzzle out',
         !d.err && d.ml.indexOf('  Questions answered: 43') >= 0 && d.ml.indexOf('  Overall accuracy:   40% (question games, 30 marked answers)') >= 0 &&
         d.ml.indexOf('  1. quiz-p — 40% correct (30 answers)') >= 0 && !d.ml.some(l => /guess-p — \d+% correct/.test(l)) &&
         !d.ml.some(l => l.indexOf('guess-p · ') >= 0), d.err || d.mail);
      const pi = d.ml.findIndex(l => l.indexOf('PUZZLES (') === 0), ri = d.ml.findIndex(l => l.indexOf('ESCAPE ROOMS') === 0);
      ok('PUZZLE-KIND: the email: a PUZZLES section after the rooms, one line per puzzle, yesterday\'s figures',
         ri > 0 && pi > ri && d.ml[pi] === 'PUZZLES (guess until solved: tried, solved of tried, guesses per solve)' &&
         d.ml[pi + 1] === '  1. guess-p — 5 tried, 2 solved, 1 not solved; solved of tried: 40%; average guesses per solve: 2.5' &&
         d.ml[pi + 2] === '', JSON.stringify(d.ml.slice(ri, pi + 4)));
      ok('PUZZLE-KIND: the puzzle line in the email and on the Dashboard, once each', d.ml.filter(l => l === LINE).length === 1 &&
         d.ls.filter(l => l === LINE).length === 1, JSON.stringify([d.ml.filter(l => /^Left out/.test(l)), d.ls.filter(l => /^Left out/.test(l))]));
      ok('PUZZLE-KIND: the Dashboard: a Puzzles table directly after Escape Rooms, the week\'s figures',
         same(blockOf(d.ls, 'Puzzles — Last 7 Days'), [PHEAD, 'guess-p | 15 | 12 | 80% | 1 | 3.8']) &&
         (() => { const e = d.ls.findIndex(l => l.indexOf('Escape Rooms — Last 7 Days') === 0), p = d.ls.findIndex(l => l.indexOf('Puzzles — Last 7 Days') === 0),
           h = d.ls.findIndex(l => l.indexOf('Hints by lock') === 0); const eEnd = e + 1 + (blockOf(d.ls, 'Escape Rooms — Last 7 Days') || []).length;
           return e > 0 && p > eEnd && h > p && d.ls.slice(eEnd, p).every(l => l === ''); })(),
         JSON.stringify(d.ls.slice(Math.max(0, d.ls.findIndex(l => l.indexOf('Escape Rooms') === 0)), d.ls.findIndex(l => l.indexOf('Hints by lock') === 0) + 1)));
      ok('PUZZLE-KIND: the week headline counts every guess (83 answers), % correct from question games only (40%)',
         (blockOf(d.ls, 'Is it growing?') || [])[1] === '17 | 83 | 40% | 2 | –', JSON.stringify(blockOf(d.ls, 'Is it growing?')));
      ok('PUZZLE-KIND: the Dashboard\'s accuracy by game and hardest questions leave the puzzle out',
         same(blockOf(d.ls, 'Accuracy by Game — Last 7 Days'), ['Game | Answers | Correct | Accuracy %', 'quiz-p | 30 | 12 | 40%']) &&
         d.ls.some(l => l.indexOf('Accuracy by Game — Last 7 Days') === 0 && l.indexOf('overall 40% of 30') >= 0) &&
         same(blockOf(d.ls, 'Hardest Questions'), ['Game | Level | Question id | Attempts | Correct | Accuracy %', 'None reached 10 attempts.']),
         JSON.stringify([blockOf(d.ls, 'Accuracy by Game'), blockOf(d.ls, 'Hardest Questions')]));
      ok('PUZZLE-KIND: the class table counts a puzzle\'s guesses (10 starts at 10:00, 40 guesses at 10:05)',
         same(blockOf(d.ls, 'Probably a class'), ['Game | Date | First start | Last start | Starts | Questions answered', 'guess-p | 2026-10-30 | 10:00 | 10:00 | 10 | 40']),
         JSON.stringify(blockOf(d.ls, 'Probably a class')));
      ok('PUZZLE-KIND: the new-games table counts a puzzle\'s guesses; its % correct is "–"',
         same(blockOf(d.ls, 'New games'), ['Game | Launched | Starts | Tried | Questions answered | % correct | Completed | Completed (of tried)',
           'guess-p | 2026-10-29 | 15 | 15 | 53 | – | 13 | 87%']), JSON.stringify(blockOf(d.ls, 'New games')));
      const day = k => (d.ls.find(l => l.indexOf(k + ' | ') === 0) || '').split(' | ');
      ok('PUZZLE-KIND: the daily trend counts a puzzle\'s guesses (3 Nov: 7 starts, 43 answers; 30 Oct: 10 and 40)',
         day('2026-11-03')[1] === '7' && day('2026-11-03')[3] === '43' && day('2026-10-30')[1] === '10' && day('2026-10-30')[3] === '40',
         JSON.stringify([day('2026-11-03'), day('2026-10-30')]));

      // the Tried gap rule, as rooms: no flag anywhere reads "not yet"; a first flag on 30 Oct is inside the week (from)
      // but before yesterday (so the email has Tried)
      d = runP(all.map(r => { const c = r.slice(); c[FA] = ''; return c; }));
      ok('PUZZLE-KIND: no flagged row: Tried and solved of tried read "not yet" in the email and on the Dashboard; the rest shown',
         !d.err && d.ml.indexOf('  1. guess-p — tried: not yet, 2 solved, 1 not solved; solved of tried: not yet; average guesses per solve: 2.5') >= 0 &&
         same(blockOf(d.ls, 'Puzzles — Last 7 Days'), [PHEAD, 'guess-p | not yet | 12 | not yet | 1 | 3.8']),
         d.err || JSON.stringify([d.ml.filter(l => l.indexOf('guess-p') >= 0), blockOf(d.ls, 'Puzzles — Last 7 Days')]));
      d = runP(pz.concat(qp));
      ok('PUZZLE-KIND: the first flag inside the week: the Dashboard reads "from 2026-10-30"; yesterday\'s email has Tried',
         !d.err && d.ml.indexOf('  1. guess-p — 5 tried, 2 solved, 1 not solved; solved of tried: 40%; average guesses per solve: 2.5') >= 0 &&
         same(blockOf(d.ls, 'Puzzles — Last 7 Days'), [PHEAD, 'guess-p | from 2026-10-30 | 12 | from 2026-10-30 | 1 | 3.8']),
         d.err || JSON.stringify([d.ml.filter(l => l.indexOf('guess-p') >= 0), blockOf(d.ls, 'Puzzles — Last 7 Days')]));
      // none solved: n/a guesses per solve
      d = runP([firstFlag].concat(run(Y, [false, false], done(Y, 0, 2))));
      ok('PUZZLE-KIND: a puzzle never solved: 0 solved, average guesses per solve "n/a"',
         !d.err && d.ml.indexOf('  1. guess-p — 1 tried, 0 solved, 1 not solved; solved of tried: 0%; average guesses per solve: n/a') >= 0 &&
         same(blockOf(d.ls, 'Puzzles — Last 7 Days'), [PHEAD, 'guess-p | 1 | 0 | 0 | 1 | n/a']),
         d.err || JSON.stringify([d.ml.filter(l => l.indexOf('guess-p') >= 0), blockOf(d.ls, 'Puzzles — Last 7 Days')]));
      // no puzzle played (the main fixture): the section says so, and no puzzle line
      d = runP(rows);
      const pn = d.ml.findIndex(l => l.indexOf('PUZZLES (') === 0);
      ok('PUZZLE-KIND: no puzzle played: "None played." in the email and on the Dashboard, and no puzzle line',
         !d.err && pn > 0 && d.ml[pn + 1] === '  None played.' && same(blockOf(d.ls, 'Puzzles — Last 7 Days'), [PHEAD, 'None played.']) &&
         !d.mail.includes('a puzzle:') && !d.ls.some(l => l.indexOf('a puzzle:') >= 0),
         d.err || JSON.stringify([d.ml.slice(pn, pn + 2), blockOf(d.ls, 'Puzzles — Last 7 Days')]));
    }
  } catch (e) {
    ok('the harness ran', false, e.stack || e);
  }
  return out;
}
"""

FIXTURE_GAMES = {"games": [{"slug": "alpha-q"}, {"slug": "beta-q", "answer_kind": "question"}, {"slug": "thirty-q"},
                           {"slug": "twentynine-q"}, {"slug": "delta-q"}, {"slug": "prisoners-dilemma"},
                           {"slug": "trig-wars", "answer_kind": "shot"}, {"slug": "guess-p", "answer_kind": "puzzle"}]}

PLANTS = [
    ("a room counted in accuracy", "  if (String(slug).indexOf('escape-') === 0) return 'room';\n", ""),
    ("a row with no question_id in hardest questions", "    if (!qid) return;\n", ""),
    ("a minimum below 30", "const RPT_MIN_GAME_ANSWERS = 30;", "const RPT_MIN_GAME_ANSWERS = 20;"),
    ("a pre-29-Sep blank ignored, not counted wrong",
     "  if (c === '' && new Date(x[col['timestamp']]) < RPT_BLANK_WAS_WRONG_UNTIL) return false;\n", ""),
    ("every room game_completed counted as escaped",
     "{ if (rptEscaped(x, col)) rm.escaped++; else rm.timedOut++; }", "rm.escaped++;"),
    ("doPost leaves detail out of the row", "      cellValue(data.question_id), cellValue(data.detail),\n",
     "      cellValue(data.question_id),\n"),
    ("doPost writes detail before question_id", "      cellValue(data.question_id), cellValue(data.detail),\n",
     "      cellValue(data.detail), cellValue(data.question_id),\n"),
    ("doPost leaves elapsed_s out of the row (QUIT-TIME)", "cellValue(data.detail),\n      cellValue(data.elapsed_s),\n",
     "cellValue(data.detail),\n"),
    ("doPost writes elapsed_s before detail", "cellValue(data.detail),\n      cellValue(data.elapsed_s),\n",
     "cellValue(data.elapsed_s),\n      cellValue(data.detail),\n"),
    ("doPost leaves aa out of the row (AA-USAGE)", "      cellValue(data.elapsed_s),\n      cellValue(data.aa),\n",
     "      cellValue(data.elapsed_s),\n"),
    ("doPost writes aa before elapsed_s", "      cellValue(data.elapsed_s),\n      cellValue(data.aa),\n",
     "      cellValue(data.aa),\n      cellValue(data.elapsed_s),\n"),
    ("FIRST-ANSWER: doPost leaves first_answer out of the row", "      cellValue(data.aa),\n      cellValue(data.first_answer)\n",
     "      cellValue(data.aa)\n"),
    ("B2: a quit with no elapsed_s read as 0", "    if (v === '' || v === null || v === undefined) return null;\n",
     "    if (v === null || v === undefined) return null;\n"),
    ("B2: resumed starts counted as fresh", "String(x[col['detail']]) === 'resumed' ? qResumed : qFresh", "qFresh"),
    ("B2: a quit at exactly 30 s not within 30 s", "return t <= 30;", "return t < 30;"),
    ("cellValue writes a posted formula as it came", "))) return \"'\" + v;\n", "))) return v;\n"),
    ("the Dashboard writes a posted slug without cellValue", "setValues([[slug, gc[slug], comp, frac].map(cellValue)]);",
     "setValues([[slug, gc[slug], comp, frac]]);"),
    ("Daily Activity counts room answers", "rptCountsAnswers(rptKind(String(x[col['game_slug']]), kinds))) rptAdd(answers, day);",
     "rptKind(String(x[col['game_slug']]), kinds) !== 'shot') rptAdd(answers, day);"),
    ("Daily Activity counts shot answers", "rptCountsAnswers(rptKind(String(x[col['game_slug']]), kinds))) rptAdd(answers, day);",
     "rptKind(String(x[col['game_slug']]), kinds) !== 'room') rptAdd(answers, day);"),
    ("DASHBOARD-TREND: a gap left in the dates (a day with no events dropped)",
     "    for (var j = keys.length - days; j < keys.length; j++) {\n",
     "    for (var j = keys.length - days; j < keys.length; j++) {\n      if (s[j] + a[j] === 0) continue;\n"),
    ("DASHBOARD-TREND: a 6-day window", "rptDailyTrend(allRows, col, dayKinds, [[30, 7], [90, 28]])", "rptDailyTrend(allRows, col, dayKinds, [[30, 6], [90, 28]])"),
    ("DASHBOARD-TREND: a 27-day window", "rptDailyTrend(allRows, col, dayKinds, [[30, 7], [90, 28]])", "rptDailyTrend(allRows, col, dayKinds, [[30, 7], [90, 27]])"),
    ("DASHBOARD-TREND: an average over missing days instead of blank",
     "var whole = firstDay !== null && keys[j - avgDays + 1] >= firstDay;", "var whole = true;"),
    ("DASHBOARD-TREND: a dual axis put back", "series: {0: {lineWidth: 1}, 1: {lineWidth: 3}}}});",
     "series: {0: {lineWidth: 1}, 1: {lineWidth: 3, targetAxisIndex: 1}}, vAxes: {0: {}, 1: {}}}});"),
    ("DASHBOARD-TREND: the level pie put back",
     "  // No chart: the level pie was retired (DASHBOARD-TREND, Jon 4 Dec 2026: it repeated this table in a dozen slices).\n",
     "  if (levels.length > 0) {\n    dashChart(chartsTab, {type: Charts.ChartType.PIE, ranges: [dash.getRange(t2Start+1, 1, levels.length+1, 2)],\n"
     "      row: CHARTS_BAR_ROW + CHARTS_GRID_ROWS, col: 1, options: {title: 'Level Split — Last 7 Days', width: 400, height: 280}});\n  }\n"),
    ("check-these: the 10% threshold made <=", "q.correct / q.total < RPT_CHECK_PCT;", "q.correct / q.total <= RPT_CHECK_PCT;"),
    ("a class: the gap made 60 minutes", "const RPT_CLASS_GAP_MIN = 30;", "const RPT_CLASS_GAP_MIN = 60;"),
    ("the headline's % correct coloured green or red", "RPT_GREY /* % correct: neutral whichever way it moves */",
     "rptDirColour(ch[2].dir)"),
    ("lnkd.in falling into Other", "const RPT_CH_LINKEDIN = ['linkedin', 'lnkd'];", "const RPT_CH_LINKEDIN = ['linkedin'];"),
    ("a missing GA4 tab throwing", "  if (!tab) return null;\n  var v = tab.getDataRange", "  if (!tab) throw new Error('no GA4 tab ' + name);\n  var v = tab.getDataRange"),
    ("a room counted in check-these", "    if (rptKind(slug, kinds) !== 'question') return;   // B1: question games only, never a room's lock\n",
     "    if (rptKind(slug, kinds) === 'shot') return;   // B1\n"),
    ("Daily Activity's curveType back", "colors: [c.light, c.colour],", "colors: [c.light, c.colour], curveType: 'function',"),
    ("the line charts built without setNumHeaders(1)", "  b = b.setNumHeaders(1);\n",
     "  if (spec.type !== Charts.ChartType.LINE) b = b.setNumHeaders(1);\n"),
    ("the Dashboard rebuilt without resetting number formats",
     "  dash.getRange(1, 1, dash.getMaxRows(), dash.getMaxColumns()).setNumberFormat('General');\n", ""),
    ("TREND-SPEED: per-row formatDate restored", "    var day = dayOf(ms);\n",
     "    var day = Utilities.formatDate(new Date(ms), TIMEZONE, 'yyyy-MM-dd');\n"),
    ("TREND-SPEED: the two windows built by two passes",
     "  var tables = rptDailyTrend(allRows, col, dayKinds, [[30, 7], [90, 28]]);",
     "  var tables = [rptDailyTrend(allRows, col, dayKinds, [[30, 7]])[0], rptDailyTrend(allRows, col, dayKinds, [[90, 28]])[0]];"),
    ("TREND-SPEED: the hour cache keyed by London hours, not UTC hours (wrong in summer, right after 25 Oct)",
     "    var h = Math.floor(ms / 3600000);\n",
     "    var h = Math.floor((ms - new Date(ms).getTimezoneOffset() * 60000) / 3600000);\n"),
    ("TREND-SPEED: rptTrendTab without the overlapping-run recovery", "  var tab = rptSheetNamed(ss, TREND_TAB);\n",
     "  var tab = ss.getSheetByName(TREND_TAB) || ss.insertSheet(TREND_TAB);\n"),
    ("TREND-SPEED: the Trend data tab deleted and recreated (its position lost)", "  var tab = rptSheetNamed(ss, TREND_TAB);\n",
     "  var gone = ss.getSheetByName(TREND_TAB);\n  if (gone) ss.deleteSheet(gone);\n  var tab = rptSheetNamed(ss, TREND_TAB);\n"),
    ("CHARTS-TAB: a chart drawn on the Dashboard again", "    dashChart(chartsTab, {type: Charts.ChartType.BAR, ranges: [dash.getRange(t1Start+1",
     "    dashChart(dash, {type: Charts.ChartType.BAR, ranges: [dash.getRange(t1Start+1"),
    ("CHARTS-TAB: the Charts tab made at the end, not after the Dashboard", "  var tab = rptSheetNamed(ss, CHARTS_TAB, dash.getIndex());\n",
     "  var tab = rptSheetNamed(ss, CHARTS_TAB);\n"),
    ("CHARTS-TAB: the Charts tab deleted and recreated (its position lost)", "  var tab = rptSheetNamed(ss, CHARTS_TAB, dash.getIndex());\n",
     "  var gone = ss.getSheetByName(CHARTS_TAB);\n  if (gone) ss.deleteSheet(gone);\n  var tab = rptSheetNamed(ss, CHARTS_TAB, dash.getIndex());\n"),
    ("CHARTS-TAB: the Dashboard's decode line written with no rows again",
     "  if (rptDecodeLine(rep)) r = rptLine(dash, r, rptDecodeLine(rep));\n",
     "  r = rptLine(dash, r, 'Decode an id: python scripts/decode-question-ids.py <game> --id <id>');\n"),
    ("CHARTS-TAB: the Dashboard's empty Hardest Questions table left without its line",
     "  if (rptHardestEmptyLine(rep)) r = rptLine(dash, r, rptHardestEmptyLine(rep));\n", ""),
    ("EMAIL-ANSWERS-SPLIT: the email counting every question_answered row as a question again",
     "  body += '  Questions answered: ' + answerKinds.answered + '\\n';\n",
     "  body += '  Questions answered: ' + answers.length + '\\n';\n"),
    ("EMAIL-ANSWERS-SPLIT: the shots line written on a day with no shots",
     "  if (answerKinds.shot > 0) body += ", "  body += "),
    ("RUN-START: the email's game line printing completions over starts as a percentage again",
     "      rptRate(comp, gameCounts[slug])+')'+",
     "      (gameCounts[slug]>0?Math.round(100*comp/gameCounts[slug]):0)+'%)'+"),
    ("CHARTS-TAB: the email's empty rooms line reworded", "function rptRoomsEmptyLine(rep) { return rep.rooms.length ? '' : 'None played.'; }",
     "function rptRoomsEmptyLine(rep) { return rep.rooms.length ? '' : 'No rooms played.'; }"),
    ("FIRST-ANSWER: Tried counted from question_index 1",
     "  var v = x[col['first_answer']];\n  return v === true || v === 'true' || v === 'TRUE';\n",
     "  return String(x[col['question_index']]) === '1';\n"),
    ("FIRST-ANSWER: Tried counted from blank cells too",
     "  return v === true || v === 'true' || v === 'TRUE';\n", "  return v === true || v === 'true' || v === 'TRUE' || v === '';\n"),
    ("FIRST-ANSWER: a rate divided by Tried across a window that begins before the first flagged row",
     "  return fromMs >= since.ms ? '' : 'from ' + since.day;\n", "  return '';\n"),
    ("PUZZLE-KIND: a puzzle counted in accuracy",
     "    if (kind === 'puzzle') {\n      // PUZZLE-KIND: solved",
     "    if (kind === 'puzzle' && ev !== 'question_answered') {\n      // PUZZLE-KIND: solved"),
    ("PUZZLE-KIND: a puzzle's answers dropped from the headline count",
     "    if (ev !== 'question_answered' || !rptCountsAnswers(kind)) return;\n    f.answers++;\n",
     "    if (ev !== 'question_answered' || kind !== 'question') return;\n    f.answers++;\n"),
    ("PUZZLE-KIND: solved taken from correct on question_answered instead of game_completed's score",
     "      if (ev === 'question_answered') { if (rptFirst(x, col)) pz.tried++; }\n"
     "      else if (ev === 'game_completed') {\n"
     "        if (Number(x[col['score']]) > 0) { pz.solved++; pz.guesses += Number(x[col['questions_answered']]) || 0; }\n",
     "      if (ev === 'question_answered') { if (rptFirst(x, col)) pz.tried++; if (String(x[col['correct']]) === 'true') pz.solved++; }\n"
     "      else if (ev === 'game_completed') {\n"
     "        if (Number(x[col['score']]) > 0) { pz.guesses += Number(x[col['questions_answered']]) || 0; }\n"),
    ("PUZZLE-KIND: average guesses taken over all completions (a lost puzzle's guesses counted) instead of solved ones",
     "        if (Number(x[col['score']]) > 0) { pz.solved++; pz.guesses += Number(x[col['questions_answered']]) || 0; }\n",
     "        pz.guesses += Number(x[col['questions_answered']]) || 0;\n        if (Number(x[col['score']]) > 0) { pz.solved++; }\n"),
    # Kept last. The tally maps given a prototype again: a "__proto__" slug is then lost from every tally (section g).
    ("the report's tally maps have a prototype", "function rptMap() { return Object.create(null); }",
     "function rptMap() { return {}; }"),
]


def london_day(ts):
    return datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(LONDON).date()


def daily_checks(results):
    """DASHBOARD-TREND: every date, count and average in the 30-day table and the Trend data tab, recomputed here from
    the fixture rows the harness used, independently of the script: London days, today (4 Nov 2026) last, no gaps;
    games started for every game, questions answered for question games only (not escape- rooms, not trig-wars); a
    trailing mean over that day and the N - 1 before it, half up to 1 d.p., blank when that window starts before the
    first fixture row's day."""
    got = {n: d for n, _, d in results if n in ("__daily", "__daily_big")}
    if set(got) != {"__daily", "__daily_big"}:
        return [("i. (Python) the harness handed over the daily tables", False, "only " + ", ".join(sorted(got)))]
    daily = json.loads(got["__daily"])
    daily.update(json.loads(got["__daily_big"]))   # k. TREND-SPEED's big fixture, checked the same way
    checks = []
    today = datetime.date(2026, 11, 4)
    for name, d in sorted(daily.items()):
        starts, answers = {}, {}
        first = min(london_day(r[0]) for r in d["rows"])
        for ts, event, slug in d["rows"]:
            day = london_day(ts)
            if event == "game_started":
                starts[day] = starts.get(day, 0) + 1
            elif event == "question_answered" and not slug.startswith("escape-") and slug != "trig-wars":
                answers[day] = answers.get(day, 0) + 1

        def mean(counts, day, n):
            from_day = day - datetime.timedelta(days=n - 1)
            if from_day < first:
                return ""
            total = sum(counts.get(from_day + datetime.timedelta(days=k), 0) for k in range(n))
            return float(math.floor(fractions.Fraction(total * 10, n) + fractions.Fraction(1, 2))) / 10

        for days, n, table, head in ((30, 7, d["t30"], d["head30"]), (90, 28, d["t90"], d["head90"])):
            label = "i. (Python) %s: the %d-day table" % (name, days)
            want_head = ["Date", "Games Started", "Started (%d-day avg)" % n, "Questions Answered", "Answered (%d-day avg)" % n]
            if table is None or head != want_head:
                checks.append((label + " is there, headed " + " | ".join(want_head), False, json.dumps(head)))
                continue
            want = []
            for k in range(days - 1, -1, -1):
                day = today - datetime.timedelta(days=k)
                want.append([day.isoformat(), starts.get(day, 0), mean(starts, day, n), answers.get(day, 0), mean(answers, day, n)])
            bad = [(w, g) for w, g in zip(want, table) if w != g]
            checks.append((label + ": %d consecutive dates to today, every count and %d-day average as recomputed" % (days, n),
                           not bad and len(table) == len(want), json.dumps(bad[:3])))
            if name == "big":
                continue   # every hour holds rows: no empty day to check
            empty = [w for w in want if w[1] == 0 and w[3] == 0]
            checks.append((label + ": an empty day is a row of 0s, not left out", bool(empty) and all(w in table for w in empty),
                           json.dumps(empty[:2])))
        if name == "fx":
            checks.append(("i. (Python) fx: the fixture spans 117 days, so the 90-day table has a whole 28-day average on every day",
                           (today - first).days == 116 and all(r[2] != "" and r[4] != "" for r in (d["t90"] or [[""] * 5])),
                           str(first)))
            checks.append(("i. (Python) fx: the averages are shown to 1 d.p.", d["fmt30"] == ["0.0", "0.0"], json.dumps(d["fmt30"])))
        elif name == "short":
            blank30 = [r for r in (d["t30"] or []) if r[2] == ""]
            checks.append(("i. (Python) short: averages reaching before the first row (20 Oct) are blank, the rest shown",
                           d["t90"] is not None and all(r[2] == "" and r[4] == "" for r in d["t90"]) and len(blank30) == 20 and
                           (d["t30"] or [[""] * 5])[-1][2] != "", json.dumps([r[0] for r in blank30][-2:])))
        if d["h90"] != 1:
            checks.append(("i. (Python) %s: the Trend data tab is headed \"Daily Activity — Last 90 Days\" in A1" % name, False, d["h90"]))
    return checks


# CHARTS-TAB Amendment 1 (4 Dec 2026): the email's text must not change. These are the SHA-256 digests of the email
# bodies the code before the change (main 1eb3dc7) sent for the main fixture and for the empty week.
EMAIL_SHA = {"__sample_email": "c136100e9f5af1403555963af5aaf01d3e4eb8cae9da63d906423096e327f6f0",
             "__email_empty": "fee49608ff68e30481d5d0c6ba20dd4d3ee9796285dae8cb97428ae21ddd36c2",
             "__email_nocol": "c136100e9f5af1403555963af5aaf01d3e4eb8cae9da63d906423096e327f6f0"}
# FIRST-ANSWER (4 Dec 2026) adds, and only adds: two OVERVIEW lines, a Tried part at the end of each top-games line and
# a Tried part at the end of each room line. These patterns take out exactly that text (whole lines, or the end of a
# line), so what is left is held to the digests above: every existing line, byte for byte.
_TRIED = r"(?:not yet|from \d{4}-\d\d-\d\d)"
FIRST_ANSWER_ADDED = [
    re.compile(r"^  Games tried:        (?:\d+|" + _TRIED + r")\n", re.M),
    re.compile(r"^  Completion rate \(of tried\): (?:\d+%|n/a|" + _TRIED + r")\n", re.M),
    re.compile(r", (?:tried: " + _TRIED + r"|\d+ tried \((?:\d+%|n/a) completed\))$", re.M),
    re.compile(r"; escape rate of tried: (?:" + _TRIED + r"|(?:\d+%|n/a) of \d+)$", re.M),
]
# PUZZLE-KIND (5 Dec 2026) adds, and only adds, the PUZZLES section after the rooms; with no puzzle played (every fixture
# held to the digests) it is exactly this text, and no puzzle line.
PUZZLE_KIND_ADDED = [
    re.compile(re.escape("\nPUZZLES (guess until solved: tried, solved of tried, guesses per solve)\n  None played.\n")),
]


# EMAIL-ANSWERS-SPLIT (18 Dec 2026) changes one figure and adds two lines: "Questions answered" no longer counts a room's tries or a
# shot game's shots, which two lines of their own now give. Put back, they are the old single count (question + rooms + shots).
ANSWERS_SPLIT = re.compile(r"^  Questions answered: (\d+)\n  Escape-room attempts: (\d+)\n(?:  Trig Wars shots:    (\d+)\n)?", re.M)


def _old_answers(m):
    return "  Questions answered: %d\n" % (int(m.group(1)) + int(m.group(2)) + int(m.group(3) or 0))


def without_first_answer(body):
    for pat in FIRST_ANSWER_ADDED + PUZZLE_KIND_ADDED:
        body = pat.sub("", body)
    return ANSWERS_SPLIT.sub(_old_answers, body)


def email_checks(results):
    import hashlib
    got = {name: hashlib.sha256(without_first_answer(detail).encode("utf-8")).hexdigest()
           for name, _, detail in results if name in EMAIL_SHA}
    label = {"__sample_email": "main fixture", "__email_empty": "empty week", "__email_nocol": "no first_answer column"}
    return [("CHARTS-TAB: the email is byte-identical to before the change, less FIRST-ANSWER's and PUZZLE-KIND's additions (%s)" % label[n],
             got.get(n) == want, "sha256 %s, want %s" % (got.get(n), want)) for n, want in EMAIL_SHA.items()]


def run(page, src):
    results = page.evaluate(HARNESS, [src, FIXTURE_GAMES])
    return results + daily_checks(results) + email_checks(results)


def real_games_json():
    """The real data/games.json: every answer_kind is "question", "shot" or "puzzle", and the one puzzle is Equatle
    (PUZZLE-KIND, 5 Dec 2026: no other game changes kind)."""
    games = json.loads(GAMES.read_text(encoding="utf-8"))["games"]
    bad = [(g["slug"], g["answer_kind"]) for g in games if "answer_kind" in g and g["answer_kind"] not in ("question", "shot", "puzzle")]
    puzzles = [g["slug"] for g in games if g.get("answer_kind") == "puzzle"]
    if puzzles != ["equatle"]:
        bad.append(("puzzle games", puzzles))
    shots = [g["slug"] for g in games if g.get("answer_kind") == "shot"]
    return bad, shots


def main():
    from playwright.sync_api import sync_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    sys.stdout.reconfigure(encoding="utf-8")
    src = SRC.read_text(encoding="utf-8")
    failed = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_context(timezone_id="Europe/London").new_page()
        results = run(page, src)
        samples = {name: detail for name, _, detail in results if name.startswith("__sample")}
        for name, good, detail in results:
            if name.startswith("__sample"):
                continue
            failed += not good
            print("  %s  %s%s" % ("PASS" if good else "FAIL", name, "" if good else "  <- " + detail[:600]))
        bad, shots = real_games_json()
        failed += bool(bad)
        print("  %s  data/games.json: answer_kind is only \"question\", \"shot\" or \"puzzle\" (puzzle: equatle only)%s (shot: %s)"
              % ("FAIL" if bad else "PASS", "  <- %s" % bad if bad else "", ", ".join(shots) or "none"))
        for what, old, new in PLANTS:
            try:
                planted = pc.apply_plant(src, old, new, what)
            except pc.StalePlant as e:
                failed += 1
                print("  FAIL  plant: %s" % e)
                continue
            fails = [n for n, good, _ in run(page, planted) if not good and not n.startswith("__")]
            caught = pc.is_caught(fails)
            failed += not caught
            print("  %s  plant: %s%s" % ("CAUGHT" if caught else "MISSED", what, " (" + "; ".join(fails) + ")" if fails else ""))
        browser.close()
    if "--sample" in sys.argv:
        print("\n----- sample email (answer sections) -----\n" + samples.get("__sample_email", ""))
        print("----- sample Dashboard (cells by row) -----\n" + samples.get("__sample_dash", ""))
    print("analytics report: %s" % ("FAIL" if failed else "PASS"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
