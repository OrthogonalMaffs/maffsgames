#!/usr/bin/env node
/**
 * Coverage check: every live game must call MaffsLeaderboard.submitScore(),
 * except games explicitly excluded below (non-scored / exploratory format).
 *
 * It also reports games whose call is present but deliberately gated off, and
 * fails if a gate exists that nothing here declares. A leaderboard that quietly
 * drops scores is the bug this project has already fixed once: the old
 * ten-question gate rejected thirteen games in silence for months.
 *
 * It also checks the leaderboard hub's registry (the GAMES array in
 * leaderboards/index.html): every game that calls submitScore() must be listed
 * there, with exactly the levels it submits under. A game missing from the
 * registry ranks on boards nobody can open from the hub; a level the registry
 * does not list is a board the hub never shows. Both happened: on 30 Sep 2026
 * the audit that added this check found linear-equation-solver and
 * distinctly-average absent, and three games (quadratic-factoriser,
 * chart-interrogator, binomial-blaster) submitting under level keys the
 * registry did not list.
 *
 * The registry's rows are exactly the games in the roster's listed sections
 * that call submitScore() (contract LEADERBOARD-PAGE, 27 Nov 2026): an unlisted
 * or withdrawn game is never on the hub, and which games those are is read from
 * the roster's "## Unlisted" and "## Withdrawn" sections, never kept here. The
 * hub's count badge is the list's own length at run time; a number typed into
 * the page ("91 scoring games" while the list held 106) fails. hubCheck() is the
 * rule; its self-test plants a listed game dropped, a withdrawn game added, a
 * typed count and a row whose boards differ from the page's, each caught.
 *
 * It also checks that every level a game submits has a name. It loads
 * schools/assets/firebase-leaderboard.js (it runs without Firebase) and asks
 * MaffsLeaderboard.levelLabel(), the single source for naming a level, to name
 * each one. A level with no name is shown on the portal ticker as its raw key;
 * on 30 Sep 2026 six submitted keys had none (q20, q40, higher, formula,
 * alevel2, l4).
 *
 * It also checks every key a game writes to score history
 * (MaffsScoreHistory.record()), which the leaderboard hub's "Your Scores" panel
 * names with the same levelLabel(). A game that records under the level it
 * submits is already covered above; any other history key must be declared in
 * HISTORY_ONLY_KEYS and be nameable. On 30 Sep 2026 Free Daily Pizza's
 * single-stage keys (stage-s1-q20 ...) were recorded, never submitted, and so
 * never checked: "Your Scores" showed them raw.
 *
 * Run: node scripts/check-leaderboard-coverage.js
 * Exit code 1 if any live game is missing the call, if a gate is undeclared,
 * if the hub registry and the games disagree, or if a submitted or history
 * level has no name.
 */

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.join(__dirname, '..');
const GAMES_DIR = path.join(ROOT, 'games');
const HUB_PATH = path.join(ROOT, 'leaderboards', 'index.html');
const LEADERBOARD_JS = path.join(ROOT, 'schools', 'assets', 'firebase-leaderboard.js');
const ROSTER_PATH = path.join(ROOT, 'docs', 'rules', 'game-roster.md');   // RULES-MOVE: keep in step with ROSTER_REL in scripts/bank_common.py

// Games deliberately excluded — no numeric score to submit.
// Keep this list in sync with docs/canon.md §9 "Coverage".
// lend-me-a-fiver: no score board by contract (LEND-ME-A-FIVER, 18 Dec 2026): a run of five questions for Reception to Year 2, stars only.
const EXCLUDED = ['constructions-lab', 'given-that', 'lend-me-a-fiver'];

// Games that DO have a score and DO call submitScore(), but whose call is gated
// off at the call site. Two are lower-is-better and the boards rank high score
// first, so publishing would rank them backwards; log-laws holds only its Solve
// mode, whose scores would otherwise mix into the Laws drill's board;
// distinctly-average offers 10/20/30-question sessions that would otherwise
// share one board (session length becomes a mode). Each gate
// lifts when scoring modes land — docs/next-contract-leaderboard-modes.md,
// to-do item 0. Not the same thing as EXCLUDED. Keep in sync with docs/canon.md §9.
const HELD = {
  'estimation-golf': 'lower-is-better (stroke total)',
  'equatle': 'lower-is-better (guesses used)',
  'log-laws': 'Solve mode only; the Laws drill still submits (modes would mix on one board)',
  'distinctly-average': '10, 20 and 30-question sessions would rank together on one board per level (session length is not part of the board key)'
};
const HELD_FLAG = 'LEADERBOARD_MODE_READY';

// Games withdrawn behind a noindex holding page while they are rebuilt (canon §11.5): the URL
// stays, the full game is kept as _withdrawn.html, and its boards are kept; its hub row came off
// (LEADERBOARD-PAGE, 27 Nov 2026: a withdrawn game is not listed, so it is not on the hub, and comes
// back with its relisting). The declaration is checked, not trusted: index.html must be
// a noindex page that submits nothing, _withdrawn.html must exist and still call submitScore(),
// and a declared game that submits from index.html again is a stale declaration.
const WITHDRAWN = {
  'regression-rumble': 'data rebuild, 30 Sep 2026: 37 of 40 scenarios failed their verifier (todo §1.26)'
};
const withdrawnProblems = [];
for (const slug of Object.keys(WITHDRAWN)) {
  const idx = path.join(GAMES_DIR, slug, 'index.html');
  const kept = path.join(GAMES_DIR, slug, '_withdrawn.html');
  const html = fs.existsSync(idx) ? fs.readFileSync(idx, 'utf8') : '';
  if (!/<meta name="robots" content="noindex/.test(html)) withdrawnProblems.push(`${slug}: declared WITHDRAWN but index.html is not a noindex holding page`);
  if (html.includes('MaffsLeaderboard.submitScore(')) withdrawnProblems.push(`${slug}: declared WITHDRAWN but index.html submits scores (stale: drop it from WITHDRAWN)`);
  if (!fs.existsSync(kept) || !fs.readFileSync(kept, 'utf8').includes('MaffsLeaderboard.submitScore(')) {
    withdrawnProblems.push(`${slug}: declared WITHDRAWN but the full game is not kept as _withdrawn.html`);
  }
}


// Games renamed: the old URL is a noindex forwarding page (BRACKET-FACTOR, Jon 18 Dec 2026), old slug -> new slug. The declaration is
// checked, not trusted: the old index.html must be a noindex page that submits nothing and forwards to the new slug's page, which exists.
const FORWARDED = {
  'hc-factor': 'bracket-factor'
};
for (const slug of Object.keys(FORWARDED)) {
  const html = fs.existsSync(path.join(GAMES_DIR, slug, 'index.html')) ? fs.readFileSync(path.join(GAMES_DIR, slug, 'index.html'), 'utf8') : '';
  const to = FORWARDED[slug];
  if (!/<meta name="robots" content="noindex/.test(html)) withdrawnProblems.push(`${slug}: declared FORWARDED but index.html is not a noindex page`);
  if (html.includes('MaffsLeaderboard.submitScore(')) withdrawnProblems.push(`${slug}: declared FORWARDED but index.html submits scores`);
  if (!html.includes('url=/games/' + to + '/')) withdrawnProblems.push(`${slug}: declared FORWARDED but index.html does not forward to /games/${to}/`);
  if (!fs.existsSync(path.join(GAMES_DIR, to, 'index.html'))) withdrawnProblems.push(`${slug}: declared FORWARDED to ${to}, which has no page`);
}

const gameDirs = fs.readdirSync(GAMES_DIR, { withFileTypes: true })
  .filter(d => d.isDirectory())
  .map(d => d.name)
  .sort();

const missing = [];
const heldWithoutGate = [];
const gatedButUndeclared = [];

for (const slug of gameDirs) {
  if (EXCLUDED.includes(slug) || WITHDRAWN[slug] || FORWARDED[slug]) continue;

  const indexPath = path.join(GAMES_DIR, slug, 'index.html');
  if (!fs.existsSync(indexPath)) continue;

  const html = fs.readFileSync(indexPath, 'utf8');
  if (!html.includes('MaffsLeaderboard.submitScore(')) {
    missing.push(slug);
    continue;
  }

  const hasGate = html.includes(HELD_FLAG);
  if (HELD[slug] && !hasGate) heldWithoutGate.push(slug);
  if (hasGate && !HELD[slug]) gatedButUndeclared.push(slug);
}

const heldCount = Object.keys(HELD).length;
console.log(`Checked ${gameDirs.length} game directories (${EXCLUDED.length} excluded, ${heldCount} held, ${Object.keys(WITHDRAWN).length} withdrawn).`);

let failed = false;

if (withdrawnProblems.length) {
  console.log(`\nWithdrawn games (WITHDRAWN) not withdrawn as declared, in ${withdrawnProblems.length} place(s):`);
  withdrawnProblems.forEach(p => console.log('  - ' + p));
  failed = true;
}

if (missing.length) {
  console.log(`\nMissing MaffsLeaderboard.submitScore() call in ${missing.length} game(s):`);
  missing.forEach(slug => console.log(`  - ${slug}`));
  console.log('\nEither add the submitScore() call (see games/factor-race/index.html for the reference pattern),');
  console.log('or add the slug to EXCLUDED in this script if it is a deliberate non-scored format.');
  failed = true;
}

if (heldWithoutGate.length) {
  console.log(`\nDeclared HELD but no ${HELD_FLAG} gate found in ${heldWithoutGate.length} game(s):`);
  heldWithoutGate.forEach(slug => console.log(`  - ${slug}`));
  console.log('\nEither the gate was removed (drop the slug from HELD — the game now ranks),');
  console.log('or it was never added and the game is publishing backwards right now.');
  failed = true;
}

if (gatedButUndeclared.length) {
  console.log(`\nFound a ${HELD_FLAG} gate that HELD does not declare, in ${gatedButUndeclared.length} game(s):`);
  gatedButUndeclared.forEach(slug => console.log(`  - ${slug}`));
  console.log('\nA game that silently submits nothing is the failure mode this check exists to prevent.');
  console.log('Add it to HELD with a reason, or remove the gate.');
  failed = true;
}

// ---------------------------------------------------------------------------
// Hub registry: every submitting game listed, with exactly the levels it submits.
// ---------------------------------------------------------------------------

// Games that submit but are not on the hub: every game outside the roster's listed sections (its Unlisted and
// Withdrawn sections, and games with no roster row, such as the-perfect-prank, an escape-room prototype). DERIVED
// from the roster by readListed() below, never hand-kept (LEADERBOARD-PAGE, 27 Nov 2026): until then this was a
// second, hand-kept list of the unlisted games, and listing or relisting a game meant editing it too (canon SR-21).
// It is filled in below, once the roster has been read.
const NOT_ON_HUB = {};

// The levels a game submits under are read from its source by submittedLevels() below
// (string literals, and the values a level variable is assigned). Where the level is a
// variable whose values that rule cannot read and that are NOT the roster's tier keys,
// the true set was read from the game by hand and is declared here, with where it comes
// from. An override that the default rule would already produce is stale and fails the check.
const LEVEL_OVERRIDES = {
  'prime-or-composite':   [['ks3', 'all'], "board = boardKey(): Foundation (ks3) has its own board; the GCSE full set keeps 'all' (contract PRIME-OR-COMPOSITE-FOUNDATION, 17 Dec 2026)"],
  'truth-buster':         [['foundation', 'alevel', 'beyond', 'all'], "board = S.board: one board per pick, named by the pick, not the logged level (contract TRUTH-BUSTER-LEVELS, 17 Dec 2026)"],
  'six-sevens-bruv':      [['q20', 'q40'], "board = 'q' + session length; clear-the-grid submits nothing (Jon, 30 Sep 2026)"],
  'free-daily-pizza':     [['practice-q20', 'practice-q40'], "FDP.boardFor(): mixed practice is 'practice-q' + session length (single-stage practice submits nothing); the daily pizza's keys are in OFF_HUB_LEVEL_PATTERNS"],
  'quadratic-factoriser': [['gcse', 'higher', 'formula'], 'IMPLEMENTED_LEVELS'],
  'prisoners-dilemma':    [['ks3-tournament', 'gcse-tournament', 'alevel-tournament', 'core-tournament'], "submitScore level is currentLevel + '-tournament': only a completed tournament's total is submitted (SR-22, prisoners-dilemma-t4-001)"],
  'chart-interrogator':   [['gcse', 'alevel', 'core', 'l4'], "selectedLevel = the level button's data-level; the L4 button says 'l4'"],
  'simultaneous-solver':  [['foundation-s1', 'foundation-s2', 'foundation-s3', 'foundation-s4', 'foundation-s5', 'alevel'], "BOARD = board(): STAGES[stage].board for Foundation (one board per stage, never the old 'gcse' board), 'alevel' kept (Jon, 6 Oct 2026)"],
  'how-many-parts':       [['foundation-s1', 'foundation-s2', 'foundation-s3', 'foundation-s4', 'foundation-s5', 'gcse'], "boardKey(): H.FSTAGES[mode].board for Foundation (one board per stage, the level staying ks3), the level 'gcse' for Advanced (one board; contract HMP-LEVELS, 22 Oct 2026)"],
  'take-a-walk':          [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = mode: one board per stage, stage-1..stage-4 (contract TAKE-A-WALK, 23 Oct 2026)"],
  'squared-squirrel':     [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'], "board = mode: one board per stage, stage-1..stage-5 (contract FOOTBALL-PITCHES, 23 Oct 2026)"],
  'bracket-factor':            [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'], "board = boardOf(stage): one board per round, stage-1..stage-5; round 6 submits nothing (its key needs a label in firebase-leaderboard.js; contract HC-FACTOR, 27 Oct 2026)"],
  'bigger-bit': [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5', 'stage-6'], "board = 'stage-' + stage: one board per stage, stage-1..stage-6 (contract BIGGER-BIT, 29 Dec 2026)"],
  'rtfq': [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = 'stage-' + stage: one board per stage, stage-1..stage-4 (contract RTFQ, 29 Dec 2026)"],
  'walked-on-the-bus': [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = 'stage-' + stage: one board per stage, stage-1..stage-4 (contract WALKED-ON-THE-BUS, 29 Dec 2026)"],
  'its-all-greek-to-me': [['stage-1', 'stage-2', 'stage-3'], "board = 'stage-' + stage: one board per stage, stage-1..stage-3 (contract ITS-ALL-GREEK, 29 Dec 2026)"],
  'whose-side-are-you-on': [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = 'stage-' + stage: one board per stage, stage-1..stage-4 (contract WHOSE-SIDE, 5 Nov 2026)"],
  'maffs-it-then-plot-it-bruv': [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = boardOf(stage): one board per stage, stage-1..stage-4 (contract MAFFS-IT-PLOT-IT, 22 Dec 2026)"],
  'y-so-steep':           [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5', 'stage-6'], "board = boardOf(stage): one board per stage, stage-1..stage-6 (contract Y-SO-STEEP, 27 Oct 2026; stage-6 added by Y-SO-STEEP-FRACTIONS, 3 Dec 2026)"],
  'who-ate-all-the-pies': [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'], "board = boardOf(stage): one board a stage, stage-1..stage-5 (the stage-5 label already exists in firebase-leaderboard.js; contract WHO-ATE-ALL-THE-PIES, 27 Oct 2026)"],
  'its-on-sale':          [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'], "board = 'stage-' + stage: one board per stage, stage-1..stage-5 (every key already has a label; contract ITS-ON-SALE, 27 Oct 2026)"],
  'as-you-can-see':       [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'], "board = boardOf(stage): one board a stage, stage-1..stage-5 (contract AS-YOU-CAN-SEE, 27 Oct 2026; listed by AS-YOU-CAN-SEE-FIX-LIST, 2 Dec 2026)"],
  'possibly-maybe':       [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'], "board = 'stage-' + stage: one board a stage, stage-1..stage-5 (every key already has a label; contract POSSIBLY-MAYBE, 27 Oct 2026)"],
  'cast-away':            [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = 'stage-' + stage: one board per stage, stage-1..stage-4 (every key already has a label; contract CAST-AWAY-BUILD, 10 Nov 2026)"],
  '3-gon-line-up':        [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = mode: one board per stage, stage-1..stage-4 (every key already has a label; contract 3-GON-LINE-UP-BUILD, 28 Nov 2026; listed by THREE-GON-LIST, 10 Dec 2026)"],
  'd-by-dx-why':          [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5', 'stage-6', 'stage-7', 'stage-8', 'stage-9', 'pro-stage-1', 'pro-stage-2', 'pro-stage-3', 'pro-stage-4', 'pro-stage-5', 'pro-stage-6', 'pro-stage-7', 'pro-stage-8', 'pro-stage-9'], "board(n, p) = (p ? 'pro-' : '') + 'stage-' + n: one board per mode and stage, stage-1..stage-9 and pro-stage-1..pro-stage-9 (every key already has a label; contracts D-BY-DX-BUILD, 26 Nov 2026, and D-BY-DX-INTEGRATE, 8 Dec 2026; listed by LIST-TWO-DEC, 10 Dec 2026)"],
  'boolean-blitz':        [['q10', 'q20', 'level4'], "LENGTH_BOARDS: a board per run length, all 42 keeping 'level4' (SR-22, BOOLEAN-BLITZ-LENGTH)"],
  'its-a-sine':           [['gcse-stage-1', 'gcse-stage-2', 'gcse-stage-3', 'gcse-all-three', 'level3-stage-1', 'level3-stage-2', 'level3-stage-3', 'level3-all-three', 'level4-stage-1', 'level4-stage-2', 'level4-stage-3', 'level4-all-three'], "board = level + '-' + mode: one board per level and mode (Jon's ruling, 17 Nov 2026; every key already has a label; contract SINE-NOT-SINE)"],
  'maffscards':           [['main-easy', 'main-hard', 'all48-easy', 'all48-hard'], "board(): '<deck>-<marvin>', first-to-10 wins only, the rounds taken, fewest best (LOWER_IS_BETTER); the entire-deck game submits nothing (contract MAFFSCARDS-GAME, 20 Nov 2026)"],
  'sums-in-disguise':     [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'], "board() = mode: one board a stage, stage-1..stage-5 (contract SUMS-IN-DISGUISE, 18 Nov 2026; listed by THREE-GAMES-LIST, 24 Nov 2026)"],
  'some-thingies':        [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'pro-stage-1', 'pro-stage-2', 'pro-stage-3', 'pro-stage-4'], "board(): 'stage-' + stage for Main, 'pro-stage-' + stage for Pro: one board per mode and stage (contract SOME-THINGIES, 21 Nov 2026; listed by THREE-GAMES-LIST, 24 Nov 2026)"],
  'its-just-base-60-bruv': [['stage-1', 'stage-2', 'stage-3', 'stage-4'], "board = 'stage-' + stage: one board a stage, stage-1..stage-4 (contract BASE-60, 24 Nov 2026; listed by BASE-60-LIST, 26 Nov 2026)"],
  'venn-diagrams-again':  [['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5', 'stage-6', 'stage-7'], "submitScore(SLUG, mode, ...): one board a stage, stage-1..stage-7 (contract VENN-DIAGRAMS-AGAIN-REBUILD, 2 Dec 2026; listed by VENN-LIST, 2 Dec 2026)"]
};

// Games that may submit only under keys ending '-tournament' (SR-22): the level argument of every submitScore()
// call must be exactly the expression given, so a single-match submit (a bare currentLevel) fails the check.
const TOURNAMENT_ONLY = { 'prisoners-dilemma': "currentLevel+'-tournament'" };

// Level keys a game submits that follow a pattern rather than a fixed list, and that the hub
// deliberately does not list (one board per UK day would be a new hub row every day). They are
// not compared with the registry; a sample key is still checked against levelLabel(), so the
// ticker can always name them. [pattern, sample key, why]
const OFF_HUB_LEVEL_PATTERNS = {
  'free-daily-pizza': [/^daily-\d{4}-\d{2}-\d{2}$/, 'daily-2026-10-01',
    "the daily pizza: one board per UK day, submitted as 'daily-YYYY-MM-DD'; not on the hub (Jon, 30 Sep 2026)"],
  'fermi-lab': [/^day-\d{4}-\d{2}-\d{2}$/, 'day-2026-12-15',
    "the daily Fermi, a mode of Fermi Lab: one board per UK day, submitted as 'day-YYYY-MM-DD'; not on the hub (DAILY-FERMI)"]
};

// Keys a game writes to score history (MaffsScoreHistory.record) that it never submits to a
// board, so the submitted-level checks never see them. "Your Scores" on the leaderboard hub names
// them with levelLabel(). [sample keys, pattern every key follows, why]; each sample must match
// the pattern and be named.
const HISTORY_ONLY_KEYS = {
  'free-daily-pizza': [['stage-s1-q20', 'stage-s1-q40', 'stage-s4-q20', 'stage-s4-q40', 'stage-s2-q3'],
    /^stage-s\d+-q\d+$/,
    "histKey = board || FDP.modeFor(): single-stage practice ranks nowhere, so history and personal best " +
    "go under 'stage-s' + stage + '-q' + questions played (a missed-questions replay can be any length)"],
  'prisoners-dilemma': [['ks3', 'gcse', 'alevel', 'core'], /^(ks3|gcse|alevel|core)$/,
    "each single match records its score history under the level (currentLevel); only the tournament total is submitted, under currentLevel + '-tournament' (SR-22)"]
};

// The roster's level labels -> level keys. One table, shared with check-site.py and
// extract-banks.py (through scripts/bank_common.py): scripts/roster-levels.json. It is
// JSON because this script cannot import Python. Do not keep a copy here.
const ROSTER_LEVEL_KEYS = JSON.parse(
  fs.readFileSync(path.join(__dirname, 'roster-levels.json'), 'utf8')).labels;

function readRoster() {
  const out = {};
  for (const line of fs.readFileSync(ROSTER_PATH, 'utf8').split('\n')) {
    const cells = line.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(c => c.trim());
    if (cells.length < 4 || !/^\d+$/.test(cells[0])) continue;
    const m = /^`([a-z0-9-]+)`$/.exec(cells[2]);
    if (!m) continue;
    // An unlisted label is an error, as in bank_common.roster_levels(); it is never dropped.
    out[m[1]] = cells[3].split(',').map(p => {
      const key = ROSTER_LEVEL_KEYS[p.trim().toLowerCase()];
      if (!key) throw new Error(`${m[1]}: roster level '${p.trim()}' is not in scripts/roster-levels.json`);
      return key;
    });
  }
  return out;
}

// The slugs of every numbered roster row in a listed section: every "## " section but Unlisted and Withdrawn.
function readListed(text) {
  const listed = new Set();
  let off = false;
  for (const line of text.split('\n')) {
    const h = /^##\s+(.*)$/.exec(line);
    if (h) { off = /^(Unlisted|Withdrawn)\b/i.test(h[1].trim()); continue; }
    if (off) continue;
    const m = /^\|\s*\d+\s*\|[^|]*\|\s*`([a-z0-9-]+)`\s*\|/.exec(line);
    if (m) listed.add(m[1]);
  }
  return listed;
}

// One registry row per line: ['slug','Name',['lvl',...]],  (the name may be "double-quoted").
function readRegistry(html) {
  if (html === undefined) html = fs.readFileSync(HUB_PATH, 'utf8');
  const start = html.indexOf('var GAMES = [');
  if (start < 0) return null;
  const end = html.indexOf('\n]', start);   // the array closes with "].map(...)"
  const out = {}, names = {};
  const row = /^\s*\[\s*'([a-z0-9-]+)'\s*,\s*('(?:[^'\\]|\\.)*'|"[^"]*")\s*,\s*\[([^\]]*)\]\s*\],?\s*$/;
  const bad = [];
  for (const line of html.slice(start, end).split('\n').slice(1)) {
    if (!line.trim() || /^\s*\/\//.test(line)) continue;
    const m = row.exec(line);
    if (!m) { bad.push(line.trim()); continue; }
    if (out[m[1]]) bad.push('duplicate row for ' + m[1]);
    names[m[1]] = m[2].slice(1, -1);
    out[m[1]] = m[3].split(',').map(x => x.trim().replace(/^'|'$/g, '')).filter(Boolean);
  }
  return { levels: out, names: names, bad: bad };
}

// Inline <script> bodies only: an attribute such as data-level="gcse" is markup, not an assignment.
function scriptText(html) {
  const out = [];
  const re = /<script\b(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi;
  let m;
  while ((m = re.exec(html))) out.push(m[1]);
  return out.join('\n;\n');
}

// Index of the first depth-0 occurrence of ch in s at or after from; strings and brackets are skipped.
// With ch null, the end of the expression starting at from: the first depth-0 ; , or newline, or an
// unmatched closing bracket.
function topIndex(s, ch, from) {
  let depth = 0;
  for (let j = from; j < s.length; j++) {
    const c = s[j];
    if (c === "'" || c === '"' || c === '`') {
      for (j++; j < s.length && s[j] !== c; j++) if (s[j] === '\\') j++;
      continue;
    }
    if (c === '(' || c === '[' || c === '{') depth++;
    else if (c === ')' || c === ']' || c === '}') { if (depth === 0 && ch === null) return j; depth--; }
    else if (depth === 0 && (ch === null ? (c === ';' || c === ',' || c === '\n') : c === ch)) return j;
  }
  return ch === null ? s.length : -1;
}

// The values an expression can take, when every one is a string literal: a literal, or a ternary
// whose branches are. The condition, and any literal compared in it, is ignored. Anything else
// (a call, a concatenation, an identifier) returns null: its values cannot be read here.
function literalValues(expr) {
  const e = expr.trim();
  if (/^'[^'\\]*'$|^"[^"\\]*"$/.test(e)) return [e.slice(1, -1)];
  const q = topIndex(e, '?', 0);
  if (q < 0) return e.startsWith('(') && topIndex(e, null, 1) === e.length - 1 ? literalValues(e.slice(1, -1)) : null;
  let nested = 0, colon = -1;          // the ':' that closes this '?', past any nested ternary
  for (let j = q + 1; j < e.length;) {
    const nq = topIndex(e, '?', j), nc = topIndex(e, ':', j);
    if (nc < 0) break;
    if (nq >= 0 && nq < nc) { nested++; j = nq + 1; continue; }
    if (nested === 0) { colon = nc; break; }
    nested--; j = nc + 1;
  }
  if (colon < 0) return null;
  const a = literalValues(e.slice(q + 1, colon)), b = literalValues(e.slice(colon + 1));
  return a && b ? a.concat(b) : null;
}

// The level argument of every submitScore() call in a page.
function levelArguments(html) {
  return [...html.matchAll(/MaffsLeaderboard\.submitScore\(\s*[^,]+,\s*([^,]+),/g)].map(x => x[1].trim());
}

// The levels a game submits under (HUB-ALL-BOARDS, 10 Nov 2026). A string-literal argument is its own
// level. A variable argument (name or name.prop) takes the values of its assignments in the page's
// inline scripts: each assignment that is a literal, or a ternary of literals, gives those literals
// (`lv = u === 'year6' ? 'year6' : 'all'` gives year6 and all; the compared 'year6' counts only as a
// branch). An assignment the rule cannot read (a call, input, concatenation), or a variable with no
// assignment found, adds the roster's tiers, as the rule did for every variable before.
// Before this rule a variable always meant the roster's tiers, so the hub listed year6/ks3/gcse for
// Fraction Snap, Percentage Flip and Prime Sprint, which submit year6 or 'all', and the check passed it.
// correlation-or-coincidence: one 'gcse' board (const LEVEL = 'gcse', since the 4 Oct 2026 rebuild);
// the roster's A-Level and Core tiers play the same bank.
function submittedLevels(slug, html, roster) {
  const src = scriptText(html);
  const out = [];
  let useRoster = false;
  for (const a of levelArguments(html)) {
    if (/^'[^']*'$|^"[^"]*"$/.test(a)) { out.push(a.slice(1, -1)); continue; }
    if (!/^[A-Za-z_$][\w$]*(\.[A-Za-z_$][\w$]*)?$/.test(a)) { useRoster = true; continue; }
    const re = new RegExp('(?<![\\w$.])' + a.replace(/[.$]/g, '\\$&') + '\\s*=(?![=>])', 'g');
    let m, found = 0;
    while ((m = re.exec(src))) {
      found++;
      const start = m.index + m[0].length;
      const vals = literalValues(src.slice(start, topIndex(src, null, start)));
      if (vals) out.push(...vals); else useRoster = true;
    }
    if (!found) useRoster = true;
  }
  if (useRoster) out.push(...(roster[slug] || []));
  return [...new Set(out)].sort();
}

// The registry comparison: null when the hub row lists exactly the levels the game submits.
function registryMismatch(slug, have, want) {
  const got = [...new Set(have)].sort();
  return got.join() === want.join() ? null
    : `${slug}: hub registry lists [${got.join(', ')}], but the game submits under [${want.join(', ')}]`;
}

// Selftest of the rule, run on every invocation. The plant is the fault this rule was written for: a
// page submitting through a year6/'all' variable while the hub lists the roster's tiers.
function selftest() {
  const problems = [];
  const roster = { 'plant-game': ['year6', 'ks3', 'gcse'] };
  const page = `<button data-level="gcse">GCSE</button><script>
var lv = urlLevel === 'year6' ? 'year6' : 'all';
MaffsLeaderboard.submitScore('plant-game', lv, score, 10);
</script>`;
  const want = submittedLevels('plant-game', page, roster);
  if (want.join() !== 'all,year6') problems.push(`year6/'all' variable read as [${want.join(', ')}], expected [all, year6]`);
  if (!registryMismatch('plant-game', ['year6', 'ks3', 'gcse'], want)) problems.push('the planted hub row (roster tiers) was not caught');
  if (registryMismatch('plant-game', ['year6', 'all'], want)) problems.push('the fixed hub row [year6, all] was refused');
  const cases = [
    ["var L = 'ks3'; MaffsLeaderboard.submitScore('g', L, s, n);", 'ks3'],
    ["let L = 'gcse', BASE = 100; MaffsLeaderboard.submitScore('g', L, s, n);", 'gcse'],
    ["let L = 'gcse'; function f(b){ L = b.dataset.level; } MaffsLeaderboard.submitScore('g', L, s, n);", 'gcse,ks3,year6'],
    ["var B = 'stage-' + st; MaffsLeaderboard.submitScore('g', B, s, n);", 'gcse,ks3,year6'],
    ["var L = MaffsLevel.resolve({slug:'g',levels:['ks3'],fallback:'ks3'}); MaffsLeaderboard.submitScore('g', L, s, n);", 'gcse,ks3,year6'],
    ["var L = a ? 'x' : (b === 'q' ? 'y' : 'z'); MaffsLeaderboard.submitScore('g', L, s, n);", 'x,y,z'],
    ["MaffsLeaderboard.submitScore('g', 'all', s, n);", 'all']
  ];
  for (const [js, expect] of cases) {
    const got = submittedLevels('plant-game', '<script>' + js + '</script>', roster).join();
    if (got !== expect) problems.push(`${js.slice(0, 60)}...: read as [${got}], expected [${expect}]`);
  }
  return problems;
}

const selftestProblems = selftest();
if (selftestProblems.length) {
  console.log(`\nSelftest of the level rule (submittedLevels) failed in ${selftestProblems.length} place(s):`);
  selftestProblems.forEach(p => console.log('  - ' + p));
  failed = true;
} else {
  console.log('Selftest: the level rule reads a variable\'s assigned values; the planted hub (roster tiers for a year6/all game) is caught.');
}

const roster = readRoster();
const LISTED = readListed(fs.readFileSync(ROSTER_PATH, 'utf8'));
const submittingPages = {};   // slug -> its page, for every game whose page calls submitScore()
for (const slug of gameDirs) {
  const indexPath = path.join(GAMES_DIR, slug, 'index.html');
  if (!fs.existsSync(indexPath)) continue;
  const html = fs.readFileSync(indexPath, 'utf8');
  if (html.includes('MaffsLeaderboard.submitScore(')) submittingPages[slug] = html;
}
for (const slug of Object.keys(submittingPages)) {
  if (!LISTED.has(slug)) NOT_ON_HUB[slug] = 'not in a listed section of the roster (unlisted, withdrawn or off the roster)';
}

// The hub rule (LEADERBOARD-PAGE): the registry's rows are exactly the listed games in `pages` (slug -> page, every
// game that calls submitScore()), each with exactly the levels it submits; the count badge is computed, never typed.
function hubCheck(hubHtml, listed, pages) {
  const problems = [];
  const submitted = {};   // slug -> the levels it submits under, for the naming check
  const registry = readRegistry(hubHtml);
  if (!registry) return { problems: ['could not find "var GAMES = [" in leaderboards/index.html'], submitted, registry };
  registry.bad.forEach(l => problems.push('unreadable registry row: ' + l));
  for (const slug of Object.keys(pages).sort()) {
    const html = pages[slug];
    const derived = submittedLevels(slug, html, roster);
    let want = derived;
    if (LEVEL_OVERRIDES[slug]) {
      want = [...LEVEL_OVERRIDES[slug][0]].sort();
      if (want.join() === derived.join()) problems.push(`${slug}: LEVEL_OVERRIDES entry is stale (the default rule already gives ${derived.join(', ')})`);
    }
    submitted[slug] = want;
    if (TOURNAMENT_ONLY[slug]) {
      const bad = [...html.matchAll(/MaffsLeaderboard\.submitScore\(\s*[^,]+,\s*([^,]+),/g)]
        .map(x => x[1].replace(/\s+/g, '')).filter(a => a !== TOURNAMENT_ONLY[slug]);
      if (bad.length) problems.push(`${slug}: submits under ${bad.join(', ')}, but may submit only under ${TOURNAMENT_ONLY[slug]} (SR-22: tournament totals only)`);
    }
    if (!listed.has(slug)) continue;
    const have = registry.levels[slug];
    if (!have) { problems.push(`${slug}: a listed game that calls submitScore() but is not in the hub registry (submits under: ${want.join(', ')})`); continue; }
    const mismatch = registryMismatch(slug, have, want);
    if (mismatch) problems.push(mismatch);
  }
  for (const slug of Object.keys(registry.levels)) {
    if (!listed.has(slug)) {
      problems.push(`${slug}: on the hub but not in a listed section of the roster (${WITHDRAWN[slug] ? 'withdrawn' : 'unlisted or off the roster'}): take its row off; it goes back on when the game is listed`);
      continue;
    }
    if (!pages[slug]) problems.push(`${slug}: in the hub registry but no game of that name calls submitScore()`);
  }
  for (const slug of Object.keys(LEVEL_OVERRIDES)) {
    if (!pages[slug]) problems.push(`${slug}: LEVEL_OVERRIDES names a game that does not submit`);
  }
  for (const slug of Object.keys(OFF_HUB_LEVEL_PATTERNS)) {
    if (!pages[slug]) problems.push(`${slug}: OFF_HUB_LEVEL_PATTERNS names a game that does not submit`);
  }
  // The count badge: an empty #lbCount in the markup, filled from GAMES.length by the page's script; no count typed.
  const markup = hubHtml.replace(/<script\b[\s\S]*?<\/script>/gi, '');
  const typed = /\b\d+\s+scoring\s+games\b/i.exec(markup);
  if (typed) problems.push(`the hub's count is typed ("${typed[0]}"): it must be the list's own length, set at run time`);
  if (!/<span\b[^>]*\bid="lbCount"[^>]*><\/span>/.test(hubHtml)) problems.push('the hub has no empty count badge (<span ... id="lbCount" ...></span>) for its script to fill');
  if (!/countEl\.textContent\s*=\s*GAMES\.length\s*\+\s*' scoring games'/.test(hubHtml)) problems.push('the hub\'s count badge is not set from GAMES.length');
  return { problems, submitted, registry };
}

// The hub rule's plants (LEADERBOARD-PAGE), on the real hub, roster and pages: each must be caught.
function hubSelftest(hubHtml) {
  const out = [];
  const rowOf = slug => (hubHtml.match(new RegExp("^\\s*\\['" + slug + "',.*$", 'm')) || [null])[0];
  const fr = rowOf('factor-race');
  if (!fr) return ['hub selftest: no factor-race row to plant on'];
  const plants = [
    ['a listed game with a leaderboard removed from the hub', hubHtml.replace(fr + '\n', ''),
      'factor-race: a listed game that calls submitScore() but is not in the hub registry'],
    ['a withdrawn game added', hubHtml.replace(fr, fr + "\n  ['regression-rumble','Regression Rumble',['core','alevel','level4']],"),
      'regression-rumble: on the hub but not in a listed section of the roster (withdrawn)'],
    ['an unlisted game added', hubHtml.replace(fr, fr + "\n  ['possibly-maybe','Possibly, Maybe',['stage-1','stage-2','stage-3','stage-4','stage-5']],"),
      'possibly-maybe: on the hub but not in a listed section of the roster'],
    ['a typed count in the badge', hubHtml.replace(/<span class="hbadge" id="lbCount" hidden><\/span>/, '<span class="hbadge" id="lbCount">105 scoring games</span>'),
      "the hub's count is typed"],
    ["a hub row whose boards differ from the page's", hubHtml.replace(fr, fr.replace(/\[[^\[\]]*\]\],?\s*$/, "['year6']],")),
      'factor-race: hub registry lists [year6]'],
  ];
  if (hubCheck(hubHtml, LISTED, submittingPages).problems.length) out.push('hub selftest: the unplanted hub already fails');
  for (const [name, planted, expect] of plants) {
    if (planted === hubHtml) { out.push(`hub selftest: plant "${name}" changed nothing`); continue; }
    const got = hubCheck(planted, LISTED, submittingPages).problems;
    if (!got.some(p => p.includes(expect))) out.push(`hub selftest: plant "${name}" was not caught (got: ${got.join(' | ') || 'nothing'})`);
  }
  return out;
}

const HUB_HTML = fs.readFileSync(HUB_PATH, 'utf8');
const hub = hubCheck(HUB_HTML, LISTED, submittingPages);
const registry = hub.registry;
const hubProblems = hub.problems;
const submittedBySlug = hub.submitted;
const hubSelftestProblems = hubSelftest(HUB_HTML);
if (hubSelftestProblems.length) {
  console.log(`\nSelftest of the hub rule (hubCheck) failed in ${hubSelftestProblems.length} place(s):`);
  hubSelftestProblems.forEach(p => console.log('  - ' + p));
  failed = true;
} else {
  console.log('Selftest: the hub rule catches a listed game dropped, a withdrawn and an unlisted game added, a typed count, and a row whose boards differ.');
}

// ---------------------------------------------------------------------------
// Score-history keys: every key a game records under, for the naming check below.
// ---------------------------------------------------------------------------
// A record() whose level argument is a string literal records under that key. One whose argument
// is the same expression a submitScore() call in the game uses records under the game's submitted
// levels, already named above. Anything else records under keys this script cannot read, so they
// must be declared in HISTORY_ONLY_KEYS.
function levelArgs(html, re) {
  const out = [];
  let m;
  while ((m = re.exec(html))) out.push(m[1].trim());
  return out;
}
const isLiteral = a => /^'[^']*'$|^"[^"]*"$/.test(a);
const historyBySlug = {};     // slug -> literal and declared history keys (the rest are submitted levels)
const historyProblems = [];
for (const slug of gameDirs) {
  const indexPath = path.join(GAMES_DIR, slug, 'index.html');
  if (!fs.existsSync(indexPath)) continue;
  const html = fs.readFileSync(indexPath, 'utf8');
  const rec = levelArgs(html, /MaffsScoreHistory\.record\(\s*[^,]+,\s*([^,]+),/g);
  if (!rec.length) continue;
  const sub = new Set(levelArgs(html, /MaffsLeaderboard\.submitScore\(\s*[^,]+,\s*([^,]+),/g));
  const keys = new Set(rec.filter(isLiteral).map(a => a.slice(1, -1)));
  const unseen = [...new Set(rec.filter(a => !isLiteral(a) && !sub.has(a)))];
  const decl = HISTORY_ONLY_KEYS[slug];
  if (unseen.length && !decl) {
    historyProblems.push(`${slug}: records score history under ${unseen.join(', ')}, which is not a level it ` +
      'submits; declare the keys it can take in HISTORY_ONLY_KEYS');
  }
  if (decl && !unseen.length) historyProblems.push(`${slug}: HISTORY_ONLY_KEYS entry is stale (every history key is a submitted level or a literal)`);
  if (decl) {
    for (const k of decl[0]) {
      if (!decl[1].test(k)) historyProblems.push(`${slug}: HISTORY_ONLY_KEYS sample '${k}' does not match its own pattern`);
      keys.add(k);
    }
  }
  historyBySlug[slug] = [...keys].sort();
}
for (const slug of Object.keys(HISTORY_ONLY_KEYS)) {
  if (!historyBySlug[slug]) historyProblems.push(`${slug}: HISTORY_ONLY_KEYS names a game that records no score history`);
}

if (hubProblems.length) {
  console.log(`\nLeaderboard hub registry (leaderboards/index.html GAMES) disagrees with the games in ${hubProblems.length} place(s):`);
  hubProblems.forEach(p => console.log('  - ' + p));
  console.log('\nA board the registry does not list is one nobody can open from the hub. Fix the registry row,');
  console.log('or, if a game submits under keys that are not its roster tiers, declare them in LEVEL_OVERRIDES.');
  failed = true;
} else {
  console.log(`\nHub registry: ${Object.keys(registry.levels).length} games listed: every listed game that submits, each with exactly the levels it submits (${Object.keys(NOT_ON_HUB).length} unlisted, withdrawn or off-roster games that submit are not on the hub). Its count badge is computed.`);
}

// ---------------------------------------------------------------------------
// Level names: levelLabel() must name every level a game submits.
// ---------------------------------------------------------------------------

const unnamed = [];
let levelLabel = null;
try {
  const sandbox = { window: {} };
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(LEADERBOARD_JS, 'utf8'), sandbox, { filename: LEADERBOARD_JS });
  levelLabel = sandbox.window.MaffsLeaderboard && sandbox.window.MaffsLeaderboard.levelLabel;
} catch (e) {
  unnamed.push('could not load firebase-leaderboard.js: ' + e.message);
}
if (!unnamed.length && typeof levelLabel !== 'function') {
  unnamed.push('firebase-leaderboard.js does not export MaffsLeaderboard.levelLabel()');
}
if (!unnamed.length) {
  for (const slug of Object.keys(submittedBySlug).sort()) {
    if (!submittedBySlug[slug].length) unnamed.push(`${slug}: calls submitScore() but its levels cannot be read; declare them in LEVEL_OVERRIDES`);
    const off = OFF_HUB_LEVEL_PATTERNS[slug];
    if (off && !off[0].test(off[1])) unnamed.push(`${slug}: OFF_HUB_LEVEL_PATTERNS sample '${off[1]}' does not match its own pattern`);
    if (off && levelLabel(off[1]) === null) unnamed.push(`${slug}: submits pattern keys like '${off[1]}', which levelLabel() cannot name`);
    for (const lv of submittedBySlug[slug]) {
      if (levelLabel(lv) === null) unnamed.push(`${slug}: submits level '${lv}', which levelLabel() cannot name`);
    }
  }
  historyProblems.forEach(p => unnamed.push(p));
  for (const slug of Object.keys(historyBySlug).sort()) {
    for (const lv of historyBySlug[slug]) {
      if (levelLabel(lv) === null) unnamed.push(`${slug}: records score history under '${lv}', which levelLabel() cannot name ("Your Scores" shows it raw)`);
    }
  }
}

if (unnamed.length) {
  console.log(`\nLevel names (schools/assets/firebase-leaderboard.js levelLabel()) missing in ${unnamed.length} place(s):`);
  unnamed.forEach(p => console.log('  - ' + p));
  console.log('\nThe ticker would show the raw key. Add the key to LEVEL_NAMES, or a pattern to');
  console.log('LEVEL_NAME_PATTERNS. Never extend the frozen legacy LEVEL_LABELS / LABEL_TO_LEVEL.');
  failed = true;
} else {
  const n = new Set([].concat(...Object.values(submittedBySlug))).size;
  const h = new Set([].concat(...Object.values(historyBySlug))).size;
  console.log(`\nLevel names: all ${n} submitted level keys, and ${h} literal or declared score-history keys, are named by levelLabel().`);
}

// ---------------------------------------------------------------------------
// The level tag on a one-board card (LB-LEVELS, 17 Dec 2026): the hub's cardLevelTag() is run over every registry row. A game
// with one board shows that board's level name; a game whose one board is 'all' shows none; a game with several shows pills, not a tag.
// ---------------------------------------------------------------------------

function tagProblems(hubHtml, registryLevels, nameOf) {
  const m = /function cardLevelTag\(levels, nameOf\)\{[\s\S]*?\n\}/.exec(hubHtml);
  if (!m) return ['the hub has no cardLevelTag(levels, nameOf): a one-board game shows no level'];
  let fn;
  try { fn = vm.runInNewContext('(' + m[0].replace(/^function cardLevelTag/, 'function') + ')'); } catch (e) { return ['cardLevelTag() does not load: ' + e.message]; }
  if (!/cardLevelTag\(game\.levels, levelName\)/.test(hubHtml)) return ['buildCard() does not call cardLevelTag(game.levels, levelName)'];
  const out = [];
  for (const slug of Object.keys(registryLevels).sort()) {
    const lv = registryLevels[slug];
    const got = fn(lv, nameOf);
    const want = lv.length === 1 ? (nameOf(lv[0]) || '') : '';
    if (got !== want) out.push(`${slug}: its card shows the level tag "${got}", not "${want}" (boards: ${lv.join(', ')})`);
  }
  if (!out.length && !Object.keys(registryLevels).some(slug => registryLevels[slug].length === 1 && nameOf(registryLevels[slug][0]))) {
    out.push('no one-board game on the hub has a named level: the tag rule is not exercised');
  }
  return out;
}

const tagFails = [];
if (!unnamed.length) {
  const nameOf = k => { const n = levelLabel(k); return n === null ? k : n; };
  tagProblems(HUB_HTML, registry.levels, nameOf).forEach(p => tagFails.push(p));
  const fnSrc = /function cardLevelTag\(levels, nameOf\)\{[\s\S]*?\n\}/.exec(HUB_HTML);
  const planted = [
    ['a tag never shown', fnSrc && HUB_HTML.replace(fnSrc[0], 'function cardLevelTag(levels, nameOf){\n  return "";\n}'), 'probability-paradox: its card shows the level tag ""'],
    ['a tag on a game with several boards', fnSrc && HUB_HTML.replace(fnSrc[0], 'function cardLevelTag(levels, nameOf){\n  return nameOf(levels[0]) || "";\n}'), 'its card shows the level tag'],
    ['buildCard() not using it', HUB_HTML.split('cardLevelTag(game.levels, levelName)').join('levelName(game.levels[0])'), 'buildCard() does not call cardLevelTag'],
  ];
  for (const [name, html, expect] of planted) {
    if (!html || html === HUB_HTML) { tagFails.push(`tag selftest: plant "${name}" changed nothing`); continue; }
    const got = tagProblems(html, registry.levels, nameOf);
    if (!got.some(p => p.includes(expect))) tagFails.push(`tag selftest: plant "${name}" was not caught (got: ${got.join(' | ') || 'nothing'})`);
  }
}
if (tagFails.length) {
  console.log(`\nLevel tag on a one-board hub card failed in ${tagFails.length} place(s):`);
  tagFails.forEach(p => console.log('  - ' + p));
  failed = true;
} else if (!unnamed.length) {
  console.log('\nLevel tag: every one-board hub card shows its board\'s level name, none for \'all\'; three plants caught.');
}

if (failed) process.exit(1);

if (heldCount) {
  console.log(`\nHeld back deliberately (call present, gate closed) — see docs/next-contract-leaderboard-modes.md:`);
  Object.keys(HELD).sort().forEach(slug => console.log(`  - ${slug}: ${HELD[slug]}`));
}

console.log('\nAll live games call MaffsLeaderboard.submitScore(). Coverage OK.');
