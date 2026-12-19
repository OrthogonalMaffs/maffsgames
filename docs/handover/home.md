# Handover: home lane

**Queue (cross-lane facts; never archived)**

- Read docs/queue/next.md and decisions.md at the start of every task (LANE-FLOW trial, 14 Dec 2026).

- PHONE-SCROLL (Small; Project Claude, 10 Nov 05:55, Amendments 1-3): merged as a594c8f (#721) under Jon's one-off ruling of 10 Nov 07:05; main run 42772678182 GREEN (89/89 jobs; phone-fit-full 42772678203 green). Entry below.

- DOCS-BUNDLE (Docs; Project Claude, 9 Nov 19:10, Amendments 1-2): merged as 10d3167.

- WHOSE-SIDE: the cloud lane owns the game until stage 5; timer-policy.md's line is `docs/todo.md` row WHOSE-SIDE-TIMER-LINE. DONE lines moved to docs/history/handover-home-archive.md, 8 Nov.

- One lane at a time: AGENTS.md, Lane ownership (rule e, BACKLOG-ONE).

- DONE queue: docs/history/handover-home-archive.md

- how-many-parts: `docs/todo.md` row HOW-MANY-PARTS-FRACTION (§3)

- Cloud owns Gate files and docs/handover/cloud.md; home does not edit them. GATE-FIX #634 merged as 16c40530; incorporated here by merge dd370c69. GATE-RESUME #630–#632 and root-image removal #633 are merged.

## 2026-12-18 (home): GAME-WIDTH PR 1, the rule and The HC Factor as the pilot (branch claude/game-width-1, Shared tier)

- Contract saved verbatim: docs/handover/contracts/2026-12-18-game-width.md. PR 1 of the contract's PRs; it stops at Gate green for Project Claude's "#N approved", and Jon looks at The HC Factor before PR 2.
- schools/assets/theme.css gains the one game column behind `<html data-game-width>`: `--game-width` min(1100px, 100%), the container and panel rules, reading text capped at `--reading-measure` (70ch) on the left edge. The HC Factor opts in and loses its `.container` 720px and `.panel` 600px. scripts/check-game-width.py (CI; four page plants and a theme.css plant) holds theme.css to the rule and every opted-in page to setting no width of its own. Canon 7.5.10 and 12 GAME-WIDTH.
- Choice the contract left open, for review: the rule is opt-in per page (an attribute), not on every `.container`, because a rule on every `.container` would have widened 118 pages at once with their phone fits and large-screen needs unmeasured (canon 7.5.1: migration is per game). The cost: the last migration PR must make "every MIGRATED page opts in or is a listed exception" a check; that is not in PR 1.
- Reading text is left-aligned, not centred: centred paragraphs under the left-aligned "How it goes" label looked like two columns (seen in screenshots at 1366x768, 1920x1080 and 375x667 before and after).
- data/large-screen.json: scripts/measure-large-screen.py --only bracket-factor after the rename (local browser matches the pin): need 445, need_aa 530 (re-measured on the merged page; was 422/469 before the rename) (the wider column wraps less); apply-large-screen.py wrote the tag. Run locally: check-game-width --check and --selftest, check-theme, check-large-screen --static, check-publish-scope. The per-game verifiers and phone-fit are left to the Gate.
- No /updates/ line (the contract puts it on PR 2 only).

## 2026-12-17 (home): MN-CORE PR 4, MAFFSREKENREK (branch claude/mn-core-4, Shared tier)

- schools/assets/rekenrek.js and rekenrek.css: MaffsRekenrek as the contract's i to l (tap rule, API, 44 px tap areas, 220 ms slide, none under reduced motion). scripts/fixtures/rekenrek.html and scripts/verify-rekenrek.py (m; ci-line `--selftest && --check`) with five plants. Canon section 12 MAFFSREKENREK.
- Choices the contract left open, for review: onChange fires for a person's taps and drags, not for set() (so a game can call set() from its own handler); flash() clears to 0 when it ends and is locked meanwhile; cover(row, from, to) covers beads from..to at their current positions and follows them when the row moves; the colours are --tomato and --white on --ink (4.94:1 and 16.62:1 from site.css's table).
- I ran verify-rekenrek.py --check and --selftest locally, once each (one new component's own verifier, not a verifier set); both pass.
- No /updates/ line: no game uses it yet.

## 2026-12-17 (home): MN-CORE PR 3, MAFFSSPEAK (branch claude/mn-core-3, Shared tier)

- schools/assets/speak.js: MaffsSpeak (init({button}), available, onChange, say, hush), extracted from the two identical copies in Sums in Disguise and Some Thingies with the rules unchanged. Both games load it, call init, and keep their own toRead(); their local hush()/speak() now call MaffsSpeak, so every call site is as before.
- Checked with a node stub of speechSynthesis (12 cases: remote-only voice hides the button and says nothing; en-GB, then English, then any local; re-pick on voiceschanged; onChange only on a change; say cancels first; pagehide hushes; no speechSynthesis at all). Not a CI check: the contract names none for this PR.
- No /updates/ line: what students see and hear is unchanged.
- Per Jon, no verifiers run locally.


## 2026-12-18 (home): QUESTION-ID-BUILD batch 4 (branch claude/question-id-build-4, Medium tier)

- 6 more pages off `scripts/question-id-warn.json` (now 67): formula-forge, formula-unlocked, maths-court, terrible-advice, word-problem-decoder (each `question_answered` carries `question_text` built from what the page shows for that question, read from the question held before marking, so a right and a wrong answer give the same id) and correlation-or-coincidence (a call-site `question_id: q.id`: every scenario already has its own id, A1, A2 and so on, the stable mechanism the survey prefers). terrible-advice's two calls and maths-court's two both carry it; word-problem-decoder holds the passage and phrase before `phraseIndex` moves on.
- Left on the list on purpose: complex-converter (the cloud lane's CALC-ELEVEN is changing it, and it has a sketch mode with a different question); wrong-on-the-internet (two stages per question).
- Checks run: check-question-id (53 sites name their question; selftest 12/12), check-warn-lists, and `node --check` on every inline script of the six pages. The per-game verifiers are left to the Gate.

## 2026-12-17 (home): QUESTION-ID-BUILD batch 3 (branch claude/question-id-build-3, Medium tier)

- 6 pages of the one menu-and-options template off `scripts/question-id-warn.json` (now 73): characteristic-quest, dimension-checker, eigenvalue-extractor, eigenvector-engine, scale-factor-scaling, unit-converter. Each `question_answered` now carries `question_text` built from the fields the page shows for that question (the prompt and its context or section, or the matrix and lambda for the two eigen games), read from the question held before marking, so a right and a wrong answer give the same id. analytics.js hashes it; the text is never sent. Nothing a student sees changes.
- Checks run: check-question-id (46 sites name their question; selftest 12/12), check-warn-lists. The per-game verifiers are left to the Gate.

## 2026-12-18 (home): QUESTION-ID-BUILD batch 5 (branch claude/question-id-build-5, Medium tier)

- 4 more pages off `scripts/question-id-warn.json` (now 69 on this branch's base): spot-the-muppet (who gives the advice | the advice, both calls), boolean-blitz (the expression), better-value (the scenario | the two options' labels) send `question_text`; equation-builder sends `question_id: currentQ.id` (every question has its own id; the stable mechanism).
- Checks run: check-question-id, check-warn-lists, `node --check` on each page's inline scripts. The per-game verifiers are left to the Gate.

## 2026-12-17 (home): MN-CORE PR 2, THREE LEVELS (branch claude/mn-core-2, Shared tier)

- reception, year1, year2 added to the one table of levels (youngest first; older orders +3), to the roster labels, to firebase-leaderboard.js LEVEL_NAMES and (as not-shown pills, with the reason) to check-level-table.py. Colours measured: --rec #be185d (white 6.04, on paper 5.65), --yr1 #0f766e (5.47, 5.13), --yr2 #a16207 (4.92, 4.61); canon section 3.1 and site.css carry them; section 4.5 names the levels; section 12 THREE-LEVELS.
- No filter chip, no game, no /updates/ line (nothing a student sees changes). Read from the table, so check-theme, check-level-logged and audit-register took the new levels with no edit.
- Per Jon, only check-level-table, check-theme and check-level-logged run locally.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-17 (home): ANALYTICS-FIELDS batch 6 (branch claude/analytics-fields-6, Small tier, from docs/queue/next.md)

- Six more games' `game_completed` send `questions_correct` in place of `accuracy`: graph-sketcher (G.correctIQs), growth-and-decay (G.correctSQs), suvat, tax-theft, trig-worms (their own correct counters) and percentage-flip (`correct`). NOT_YET 15 to 9: fermi-lab, glorious-gantt, higher-power, prime-factorisation, quadratic-factoriser, regression-rumble, stat-attack, test-the-claim, trig-wars (each needs a rule or a look: stat-attack and trig-wars count scenarios or shots, not questions).
- Fault of mine, fixed here: my #1120 merge left conflict markers in this file (HC-FACTOR-SIGNS and batch 5 entries); removed, both entries kept.
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.

## 2026-12-16 (home): MN-CORE PR 1, LEVELS-ONE-TABLE (branch claude/mn-core-1, Shared tier, from docs/queue/next.md)

- Contract saved verbatim: docs/handover/contracts/2026-12-16-mn-core.md. This is PR 1 of 4 (LEVELS-ONE-TABLE, THREE LEVELS, MAFFSSPEAK, MAFFSREKENREK); each stops at Gate green for Project Claude's "#N approved".
- scripts/roster-levels.json gains the one table `levels` (key, label, order, palette; l4 an alias of level4). check-level-logged.py, check-theme.py and audit-register.py read it. New scripts/check-level-table.py (CI, selftest with a planted missing key, a planted wrong label and a planted level in no copy) checks firebase-leaderboard.js LEVEL_NAMES and the hub's allLevels. Canon §12 LEVELS-ONE-TABLE lists the copies found and which stay (check-meta.py's teacher words, check-resit-page.py, check-ugh-stats.py, LEVEL_LABELS history).
- Two departures to look at: (1) the hub's pill list has no alevel2, level3 or l4 pill today; adding them would change what a student sees, so the check carries a PILLS_NOT_SHOWN list with the reason instead of failing (the contract says fail when a copy lacks a table level). (2) audit-register.py's LEVEL_RANK now also ranks L3 (7, after Further) where it ranked unknown (9): an ordering of the audit's own lists only.
- Per Jon (16 Dec), no verifiers run locally beyond check-level-table (--check and --selftest), check-level-logged (--check and --selftest) and check-theme.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): HC-FACTOR-SIGNS (branch claude/hc-factor-signs, Medium tier, from docs/queue/next.md)

- Rounds 5 and 6 of The HC Factor: the sign case is now the kind (`pos`, `neg`, `mix`), so a game of six has exactly two of each (the first three used to be all c < 0 in 17% of games). The sign options and every reason say "positive" and "negative" instead of + and -, and the words lead on each sign button (bold, 1.2rem), the brackets follow smaller and muted.
- Every round's bank is now the whole set of distinct questions its generator can make, enumerated by key with a fixed seed: 144, 306, 300 (round 3 has more than 500), 171, 162, 162 (45 both positive, 45 both negative, 72 one of each). Board keys and marks unchanged.
- The one-apart line (round 6), for the 34 questions with a 1 or -1 among their numbers, states the true rule (Project Claude's answer, 16 Dec): c < 0 and b one less than c: "Spot it: c is negative and b is one less than c (8 and 9, ignoring the signs), so the numbers are 1 and 9."; c > 0 and b one more than c: "Spot it: b is one more than c (10 and 9), so the numbers are 1 and 9." It is the first worked line and leads the final feedback. The two x² ± 5x + 6 questions (numbers 2 and 3) show Jon's warning instead, first: "Careful: 5 and 6 are one apart, but here the numbers are 2 and 3, not 1 and 6. Check: ..." (negatives in the check for x² - 5x + 6). My first reading of the brief's rule was wrong for those two; the decisions entry is answered and deleted.
- scripts/verify-hc-factor.py: bank sizes (and each size printed), sign cases from the printed roots (45/45/72), two of each in every session, the words, the trick and the warning in both directions with the exact lines; five new plants (a sign case named with + and -, the trick on the 5, 6 case, the warning on every |b| = 5 question, the line's direction reversed, an unbalanced round).
- Fault of mine, fixed in the PR: the verifier's old "a session of one kind only" check reads a question's kind from its key prefix, and rounds 5 and 6 keys all start "fac", so the Gate's Content verifiers failed it; rounds 5 and 6 are now judged by the sign-case check (two of each per session) alone. Per Jon (16 Dec) I did not run the verifier; I ran only its per-question checks over all 1,245 bank questions from a node dump (0 findings), the case counts and sessions (45/45/72, two of each), and the three new plants (all caught). The Gate runs the rest; the larger banks make the verifier's marking probes about 8 times more numerous, so its time per shard is the thing to watch.
- Unlisted game: no /updates/ line.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 5 (branch claude/analytics-fields-5, Small tier, from docs/queue/next.md)

- Eleven more games' `game_completed` send `questions_correct` in place of `accuracy`: matrix-crunch, partial-fractions-duel, proof-builder, proportion-blaster, sequence-solver, standard-form-blitz, surd-simplifier and trig-identity-duel (correctCount); normal-navigator, scale-factor-scaling and unit-converter (correctN). NOT_YET 26 to 15.
- Left on NOT_YET: fermi-lab (green steps, not questions), higher-power (streak mode, no count), prime-factorisation (its `accuracy` is questions reached over total, not right answers: needs a look at which variable counts right ones), and the games with bigger or unlisted pages (glorious-gantt, graph-sketcher, growth-and-decay, quadratic-factoriser, regression-rumble, stat-attack, suvat, tax-theft, test-the-claim, trig-wars, trig-worms, percentage-flip).
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.

## 2026-12-16 (home): OP-CLAIM (branch claude/op-claim, Small tier, from docs/queue/next.md)

- /op/: the "Why OP for Secondary?" card no longer says what "the biggest predictor" of struggling in Year 7 is; it now says Year 7 builds on a few things from Year 6 (negative numbers, the first steps of algebra, substituting into formulae, decimals) and that the games practise those. The summer banner's "30 minutes a week ... will make a genuine difference on day one" was a second unsourced claim, so it now only says the games cover topics Year 7 builds on and can be played as often as you like. The calendar emoji is removed (the only emoji on the page; grep for emoji characters and numeric entities found no other). One /updates/ line.
- Left as written: "built to be safe for school networks" (a design statement the site's own checks back: no sign-up, no third-party scripts); the card subtitles that describe each game.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-18 (home): ANSWER-AUDIT-WIDEN batch 4 (branch claude/answer-audit-widen-4r, Medium tier)

- `scripts/audit-answers.py` FIELD_MAP gained formula-forge, formula-unlocked and complex-converter (context line, formula or given number, the subject or form asked for; the keys, hints, steps and the bank's re/im/r/arg fields never sent). Run on Jon's replacement key: 312 questions, Sonnet agreed on all 312, no pass 2. Report docs/audits/answer-audit-2026-12-18.md. Cost $0.31 (Sonnet batch, 34,358 output tokens). Spend under the shared $60 cap so far, audits only: about $1.3. Nothing in any bank changes.
- The earlier 401 was the revoked key; Jon replaced it on 18 Dec and nothing else was tried.

## 2026-12-16 (home): ANSWER-AUDIT-WIDEN batch 3 (branch claude/answer-audit-widen-3, Medium tier, from docs/queue/next.md)

- `scripts/audit-answers.py` FIELD_MAP gained five Further Maths games: characteristic-quest, eigenvalue-extractor, eigenvector-engine, dimension-checker, matrix-crunch (the matrix is now shown, as the item asked). New: a "=words" field spec for the game's fixed prompt line, and a list of strings (a system of equations) is sent one to a line. Self-test passes.
- Run on Jon's key file: 157 questions, Sonnet agreed on all 157; no pass 2. Report docs/audits/answer-audit-2026-12-16.md. $0.18 for the report's run. Nothing in any bank changes.
- Fault of mine, fixed: the first run did not send matrix-crunch's Cramer's-rule equations (they sit in the bank's "sys" and "ctx" fields), so 7 came back DISAGREE for a missing system, not a wrong key. I fixed the field list and re-ran all five (the first run cost $0.27; both runs about $0.45 in all). The report is the re-run's.
- Still owed: formula-forge and formula-unlocked need their wording read; percentage-flip is typed; the rest of the listed games with banks (e.g. spot-the-muppet, terrible-advice, wrong-on-the-internet, factor-theorem, suvat, its-a-sine) each need their shape read.

## 2026-12-16 (home): PHONE-OVERFLOW-TWO (branch claude/phone-overflow-two, Small tier, from docs/queue/next.md)

- Trig Wars (todo 1.34): the battlefield canvas scales to its container (`max-width:100%; height:auto`, its drawing size unchanged), the game-ui grid is no wider than the screen and stacks to one column at 700px and under, and the top bar wraps. The title also shrinks on a phone (in Aa mode, with its wider letters, it was 331px at 320; my first normal-mode measurement missed that and the Aa phone-fit failed it, so I re-measured with the Aa preference set). Measured at 320x568, normal and Aa: scrollWidth 320 at load and after the briefing; angle, power and Fire are reachable and the shot area is visible.
- Spec map: at 768px and under the heading and the table cells wrap (`overflow-wrap:anywhere`, the fixed ref and topic widths released); scrollWidth 320.
- Removed the three `tier1_phone_overflow` entries (trig-wars load and start, spec-map load) and trig-wars' two sideways entries in `scripts/phone-fit-state.json` (normal and aa); I missed those first, and the PR's phone-fit failed them as stale (my fault, fixed in the same PR). Todo 1.34 moved word for word to docs/history/todo-done.md. Two /updates/ lines.
- Per Jon (16 Dec), the Gate runs the verifiers; I measured only the two pages' width with one local browser load each.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): TODO-S1-TIDY (branch claude/todo-s1-tidy, Small tier, docs only, from docs/queue/next.md)

- docs/todo.md section 1 now holds only faults a student or teacher can meet on a listed page: 1.26 (rewritten to point at REGRESSION-RUMBLE-DATA, with the wrong-answer note folded in), 1.34, 1.71 (rewritten to point at GANTT-REBUILD), GOLF-HEADER, LB-LEVELS, PERCENTAGE-FLIP-ART and the three remaining LAPTOP-START rows.
- To docs/history/todo-done.md word for word: LAPTOP-START-FREE-DAILY-PIZZA (gone from the laptop known-failures) and LOCAL-BROWSER-PIN (AGENTS.md and local_browser.py exist; the helper already says to rely on the PR's phone-fit when the browser cannot be downloaded), with the earlier 1.26 and 1.71 text (1.71's relist checklist kept for the relist).
- To a table at the end of section 4: ANALYTICS-FIELDS, ANALYTICS-SILENT-QUESTIONS, CI-DEPS-RUNTIME, 1.36, PRIME-OR-COMPOSITE-START, GOLF-START-ART, D-BY-DX-AA-MEASURE, SLIM-START. To section 6 (Content to review): 1.14.
- Docs only; no game or script changes.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): DAILY-GRID (branch claude/daily-grid, Small tier, from docs/queue/next.md)

- `index.html`: Daily Fermi is now `a.daily-tile#dailyFermiCard` inside `#gameGrid`, built like a game card (Fermi Lab's cover, title, one line, Play), still not `a.game-card` so search, counts and badges never see it. The CSS for the tile lives in index.html (site.css is shared). `applyFilters` shows it in the Daily view only and keeps it last.
- The Daily grid is six columns of two-wide tiles: five tiles read as three over two with the last two centred (no gap); a sixth (DAILY-TWO) fills the row with no change. Tablet: four columns, the odd last tile centred; phone: one column. The hidden cards sit in the grid too, so the centring is classed in `applyFilters` (`dg-start2`, `dg-mid`), not by `:nth-child`.
- `verify-finder.py`: the tile is the grid's last child, matches a game card's width, border and shadow, has a cover, title and Play, and is not a `.game-card`; 2 new plants (drawn without the border, left outside the grid), 12 caught.
- Line on /updates/.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): FERMI-GIVENS (branch claude/fermi-givens, Medium tier, from docs/queue/next.md)

- 25 Core items in `games/fermi-lab/index.html` rewritten as the brief set out (Project Claude's wording, Jon reviews by playing): each keeps at most one locked Given row (`given:true`, first in the chain, no hint, no tolerance, no input, no mark) and every other step is an estimate; the NEW steps carry the brief's hints and bands (green 1.5 / amber 2; people per household 1.3 / 1.6). Model answers, notes and follow-ups recomputed; follow-up steps moved where the chain shifted (pizza, window cleaners, cards, bin lorries). Where an item's wording differed from the brief's description I followed the brief.
- Engine: a Given renders as a locked row, counts for no points and not in the green-steps total; the results table shows "Given" in its light column; the answer-lock hint skips it and puts the deliberately wrong value on the first typed step.
- `verify-fermi-lab.py`: `check_givens` (no Core step says "the question tells you", at most one Given and it is first, the Given's value is in the question, every other step has a hint) plus 2 plants (17/17 caught); the page play and Daily play skip the Given.
- Line on /updates/. Jon plays a few (the bin lorries first). DAILY-GRID follows.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

