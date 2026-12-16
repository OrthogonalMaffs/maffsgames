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

<<<<<<< HEAD
## 2026-12-16 (home): HC-FACTOR-SIGNS (branch claude/hc-factor-signs, Medium tier, from docs/queue/next.md)

- Rounds 5 and 6 of The HC Factor: the sign case is now the kind (`pos`, `neg`, `mix`), so a game of six has exactly two of each (the first three used to be all c < 0 in 17% of games). The sign options and every reason say "positive" and "negative" instead of + and -, and the words lead on each sign button (bold, 1.2rem), the brackets follow smaller and muted.
- Every round's bank is now the whole set of distinct questions its generator can make, enumerated by key with a fixed seed: 144, 306, 300 (round 3 has more than 500), 171, 162, 162 (45 both positive, 45 both negative, 72 one of each). Board keys and marks unchanged.
- The one-apart line (round 6), for the 34 questions with a 1 or -1 among their numbers, states the true rule (Project Claude's answer, 16 Dec): c < 0 and b one less than c: "Spot it: c is negative and b is one less than c (8 and 9, ignoring the signs), so the numbers are 1 and 9."; c > 0 and b one more than c: "Spot it: b is one more than c (10 and 9), so the numbers are 1 and 9." It is the first worked line and leads the final feedback. The two x² ± 5x + 6 questions (numbers 2 and 3) show Jon's warning instead, first: "Careful: 5 and 6 are one apart, but here the numbers are 2 and 3, not 1 and 6. Check: ..." (negatives in the check for x² - 5x + 6). My first reading of the brief's rule was wrong for those two; the decisions entry is answered and deleted.
- scripts/verify-hc-factor.py: bank sizes (and each size printed), sign cases from the printed roots (45/45/72), two of each in every session, the words, the trick and the warning in both directions with the exact lines; five new plants (a sign case named with + and -, the trick on the 5, 6 case, the warning on every |b| = 5 question, the line's direction reversed, an unbalanced round).
- Fault of mine, fixed in the PR: the verifier's old "a session of one kind only" check reads a question's kind from its key prefix, and rounds 5 and 6 keys all start "fac", so the Gate's Content verifiers failed it; rounds 5 and 6 are now judged by the sign-case check (two of each per session) alone. Per Jon (16 Dec) I did not run the verifier; I ran only its per-question checks over all 1,245 bank questions from a node dump (0 findings), the case counts and sessions (45/45/72, two of each), and the three new plants (all caught). The Gate runs the rest; the larger banks make the verifier's marking probes about 8 times more numerous, so its time per shard is the thing to watch.
- Unlisted game: no /updates/ line.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.
=======
## 2026-12-16 (home): ANALYTICS-FIELDS batch 5 (branch claude/analytics-fields-5, Small tier, from docs/queue/next.md)

- Eleven more games' `game_completed` send `questions_correct` in place of `accuracy`: matrix-crunch, partial-fractions-duel, proof-builder, proportion-blaster, sequence-solver, standard-form-blitz, surd-simplifier and trig-identity-duel (correctCount); normal-navigator, scale-factor-scaling and unit-converter (correctN). NOT_YET 26 to 15.
- Left on NOT_YET: fermi-lab (green steps, not questions), higher-power (streak mode, no count), prime-factorisation (its `accuracy` is questions reached over total, not right answers: needs a look at which variable counts right ones), and the games with bigger or unlisted pages (glorious-gantt, graph-sketcher, growth-and-decay, quadratic-factoriser, regression-rumble, stat-attack, suvat, tax-theft, test-the-claim, trig-wars, trig-worms, percentage-flip).
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.
>>>>>>> origin/main

## 2026-12-16 (home): OP-CLAIM (branch claude/op-claim, Small tier, from docs/queue/next.md)

- /op/: the "Why OP for Secondary?" card no longer says what "the biggest predictor" of struggling in Year 7 is; it now says Year 7 builds on a few things from Year 6 (negative numbers, the first steps of algebra, substituting into formulae, decimals) and that the games practise those. The summer banner's "30 minutes a week ... will make a genuine difference on day one" was a second unsourced claim, so it now only says the games cover topics Year 7 builds on and can be played as often as you like. The calendar emoji is removed (the only emoji on the page; grep for emoji characters and numeric entities found no other). One /updates/ line.
- Left as written: "built to be safe for school networks" (a design statement the site's own checks back: no sign-up, no third-party scripts); the card subtitles that describe each game.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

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

## 2026-12-16 (home): QUESTION-ID-BUILD batch 2 (branch claude/question-id-build-2, Medium tier)

- 12 more pages off `scripts/question-id-warn.json` (now 79): binomial-blaster, curling-friction, force-resolver, moments-master, proportion-blaster, standard-form-blitz, surd-simplifier, trig-identity-duel, partial-fractions-duel, index-laws, integration-duel, coordinate-geometry-dash. Each sends `question_text` built from the fields the page shows (ctx, rule, q, ask joined with " | ", as Sequence Solver does); analytics.js hashes it, so the text is never sent.
- Checks per game: answer-lock and its own verifier PASS (all 12); check-question-id --check (40 sites now name their question), check-warn-lists PASS.
- EXIT-CONTROL attempted and not shipped (finding for the next try): stage-exit.js on the menu-and-timer template (binomial-blaster, curling-friction, force-resolver, circle-theorem-spotter) passes verify-stage-exit once KaTeX is served from the pinned copy and a `startGame` start is allowed, but its two extra HUD controls make every one of them scroll sideways in Aa at 320-390 px (phone-fit HARD FAIL; circle-theorem-spotter also leaves stale known-failure entries). It needs the HUD laid out for the extra controls first, or the header-row mode; nothing was changed. end-task refused the empty branch (no PR), so claude/exit-control-1 and ~/mg-ec are left in place for Jon or Project Claude.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): ANSWER-AUDIT-WIDEN batch 2 (sequence-solver, scale-factor-scaling, unit-converter; branch claude/answer-audit-widen-2, Medium tier)

- `scripts/audit-answers.py` FIELD_MAP gained the three (the section heading is sent for the two that show it; hints and workings are stripped). Run on Jon's key file: 272 questions, Sonnet agreed on 271 and Opus resolved the other 1 in the game's favour: 0 disagreements. Cost $0.23 + under $0.05. Report: docs/audits/answer-audit-2026-12-15-run2.md. Nothing in any bank changed; no decisions.md entry.
- Fault of mine fixed: the audit script named its report by date only, so a second run on 15 Dec overwrote batch 1's file in my working tree (caught before commit, restored). It now writes `-run2`, `-run3` rather than overwrite.
- Still owed: the other listed games (matrix-crunch needs its matrix shown, formula-forge/formula-unlocked need their wording read, percentage-flip is typed).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 4 (branch claude/analytics-fields-4, Small tier, from docs/queue/next.md)

- Seven more games' `game_completed` send `questions_correct` in place of `accuracy`: graph-transformer (solved), index-laws, integration-duel, log-laws and modular-battle (_ggCorrectCount), linear-equation-solver (cleanN), moments-master (correctCount). NOT_YET 33 to 26.
- Left on NOT_YET: higher-power. Its higher-or-lower mode scores a streak and sends no question count at all, so it needs a rule for what questions_answered and questions_correct mean there (Project Claude).
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 3 (branch claude/analytics-fields-3, Small tier, from docs/queue/next.md)

- Seven more games' `game_completed` send `questions_correct` in place of `accuracy`: eigenvector-engine, formula-forge and formula-unlocked (correctN), equatle (1 if won, else 0), estimation-golf (holes at or under 3), factor-race (`_frCorrect`), fraction-equivalence (`_feCorrect`). NOT_YET 40 to 33.
- Left on NOT_YET: fermi-lab. Its `accuracy` is the green-step percentage; a question-level count of right answers needs a rule (a question counts when its final estimate is inside the green band?). For Project Claude to say.
- Per Jon (16 Dec), the per-game verifiers were not run locally; the Gate runs them. check-analytics-fields --check and --selftest pass.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 2 (branch claude/analytics-fields-2, Small tier, from docs/queue/next.md)

- Eight more games' `game_completed` send `questions_correct` in place of `accuracy`: bearing-blitz (sunkCount), characteristic-quest, dimension-checker, eigenvalue-extractor and correlation-or-coincidence (correctN), chart-interrogator (qFirstTry, right first time), complex-converter (its three modes: rCorrect, rounds x 5 less wrong, hits), differentiation-duel (_ddCorrect). `scripts/check-analytics-fields.py` NOT_YET shrinks from 48 to 40; the todo row says so.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): ANALYTICS-FIELDS batch 1 (branch claude/analytics-fields-1, Small tier, from docs/queue/next.md)

- Six games' `game_completed` now send `questions_correct` (the count of right answers the page already held) in place of `accuracy`: angle-ace (fullMarks), binomial-blaster, circle-theorem-spotter, curling-friction, force-resolver (correctCount), coordinate-geometry-dash (correctN). Nothing a student sees changes.
- New `scripts/check-analytics-fields.py` (CI line, selftest with a plant): every game_completed call (mfg or a page's ev wrapper) must carry `questions_correct`; the 48 games not yet fixed are its shrink-only NOT_YET list, so new games cannot omit it and each later batch takes games off it.
- Verifiers and answer-lock for all six games PASS; check-answer-logging PASS. 48 games remain (batches of six, in the todo row).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): LEVEL-VALUES (branch claude/level-values, Small tier, from docs/queue/next.md)

- Survey (all MaffsLevel declarations, then every mfg/ev level): the values outside the site's levels came from two games. Maffscards logged its board ('main-easy', 'main-hard', ...) as `level` (through `ev(`, which the level check does not read); Quadratic Factoriser logged its own tiers 'higher' and 'formula'. 'all' is left where R10 allows it.
- Fixed: Maffscards logs `level: level` ('ks3', the resolved level) and `mode: <mode>:<board>` (e.g. `first-to-10:main-easy`, `daily:main-hard`), so its existing modes keep their prefix; Quadratic Factoriser's nine mfg calls log `level: GA_LEVEL` ('gcse') and `mode: currentLevel`. Leaderboard keys are untouched. The GA4 modes of Maffscards therefore change shape: a dashboard filter on `mode = daily` becomes a prefix match.
- `scripts/check-level-logged.py`: a page whose resolver declares levels outside the site set (SITE_LEVELS) fails if an mfg call logs the resolved variable; two selftest cases (plant + pass). `.claude/rules/analytics.md` states the rule.
- verify-maffscards updated to the new level/mode values (PASS); verify-quadratic-factoriser, check-answer-lock for both games, check-answer-logging, check-levels PASS.

## 2026-12-15 (home): SHARED-APPROVAL + UPDATES-LINES (1) (branch claude/docs-rules-1215, Small tier, docs only, from docs/queue/next.md)

- AGENTS.md: the Shared-tier line (now 278 bytes) and "Jon's merge is the gate" wording replaced by the approval rule: Project Claude's "#N approved" in docs/queue/decisions.md, then merge; listing/unlisting, new data collection, deleting data and money still need Jon. docs/agent-workflow.md §2-3 matched; reason in canon (SHARED-APPROVAL). The brief says "canon §12": §12 is the Engineering reference, so it is a new ## section at the end of canon, as LOCAL-BROWSER-PIN's is.
- /updates/ 15 Dec lines: YEAR6-KS3-TAGS (the brief's line 1), and, under Jon's new rule, three my own earlier PRs had not added: Daily Fermi (#1086), HC Factor typed answers (#1079), the Fermi Lab results screen fitting a phone (#1083). My faults, fixed here.
- UPDATES-LINES stays in next.md for line (2) (waits on Jon redeploying the counts Apps Script).
- Record: PR (this branch).

## 2026-12-15 (home): DAILY-FERMI (branch claude/daily-fermi, Medium tier, from docs/queue/next.md)

- **Plan approved by Jon (15 Dec)** with two conditions, both met: the daily number is never shown raw (the game says "within ×1.4 · follow-up 8/10"; the ticker, the initials overlay and the "best" figure decode it through `MaffsLeaderboard.shownScore`), and the daily boards stay off the hub (`OFF_HUB_LEVEL_PATTERNS['fermi-lab']`, as Free Daily Pizza's daily).
- Fermi Lab `?daily=1` (`startDaily`): one Core question a day, `QUESTIONS.core[daysBetween('2026-01-01', today) mod 50]`, with its follow-up. First attempt per device per day only: the attempt is claimed in localStorage when it starts, a later play says "not ranked" and submits nothing.
- Board: slug `fermi-lab`, level `day-YYYY-MM-DD` (declared with `boardPatterns`), score `1,000,000 − (factor in tenths × 10 + 10 − follow-up marks)`, so higher is better like every board; a closer estimate wins, then more follow-up marks, then the earlier timestamp. I first tried a separate `daily-fermi` slug with lower-is-better; the leaderboard-coverage check ties a slug to its page, so I kept `fermi-lab`.
- Home page: a "Daily Fermi" card (`#dailyFermiCard`, not a `.game-card`, like the Ugh, stats card) shows only in the Daily view, linking to `games/fermi-lab/?daily=1`.
- No Firebase rules change (any `^[a-z0-9_]{1,80}$` board with a numeric score is allowed already).
- Checks: verify-fermi-lab (new `check_daily`: pick stable and 50 distinct Core days, ranking order, first attempt submits `fermi-lab / day-<today> / 999900`, second submits nothing) PASS, selftest 15/15 with 2 new plants; verify-finder PASS (+ the card shows only on Daily), selftest OK; check-leaderboard-coverage, check-meta, check-levels, check-theme, check-answer-logging PASS. Phone-fit unchanged (fermi-lab stays a known failure in normal mode).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

