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

## 2026-12-15 (home): ANSWER-AUDIT-WIDEN batch 1 (differentiation-duel, index-laws, integration-duel; branch claude/answer-audit-widen-1, Medium tier, from docs/queue/next.md)

- scripts/audit-answers.py FIELD_MAP gained the three games. Run on Jon's key file: 233 questions, pass 1 claude-sonnet-5-5 agreed with the game's key on all 233; $0.24 for pass 1 (about $0.50 over both runs); no pass 2 needed. Report: docs/audits/answer-audit-2026-12-15.md. Nothing in any bank changed.
- The first run flagged index-laws gcse #22 ((5^2)^3, options 25^3 and 5^6 both equal 15625). It was my omission, not the game's: the page shows an "ask" line, "Write (5²)³ as a single power of 5", under which 25^3 is wrong, and the mapping had left it out. Fixed (text now includes `ask`) and the three games re-run, so the report is the corrected run.
- differentiation-duel's 8 RULES_BASE rows are rule templates, not questions: listed in the report as "unexpected shape", as intended.
- Still owed for ANSWER-AUDIT-WIDEN: the other listed games with banks, a few a PR. Next candidates need their FIELD_MAP entries read from the page first (matrix-crunch, sequence-solver, formula-unlocked, formula-forge and others have their own shapes).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): FREE-TEXT (MaffsExpr, the typed-algebra answer, with The HC Factor rebuilt on it; branch claude/free-text, Shared tier)
Contract `docs/handover/contracts/2026-12-15-free-text.md`. `schools/assets/expr-input.js` (MaffsExpr: parse, mark by value and form, KaTeX read-back from the tree, box and Check button); `keypad.js` `{algebra: true}`; The HC Factor's boxes steps are one typed box (Stage 5's sign grid stays buttons), Stage 6 has its leaderboard, the game is on the large-screen layer; `test-expr-input.py` new, `check-keypad.py` and `verify-hc-factor.py` extended, each with plants. Stops at Gate green for Project Claude's review and Jon's "merge"; then Jon plays all six stages before any listing.

## 2026-12-15 (home): QUESTION-ID-BUILD batch 1 (a question id on the 12 busiest pages; branch claude/question-id-build, Medium tier, from docs/queue/next.md)

- Jon approved 14 Dec. 11 pages moved off scripts/question-id-warn.json (now 91 pages); Four Quadrant Explorer already named its questions (FQE-PANEL).
- Own id at the call site: factor-race (`12v18`, the pair whichever side), prime-or-composite (`n47`), negative-number-line (`place:-5`, `order:-3,7,-8,2`, `calc:-3,add,5`), think-of-a-number and formula-plug-in (the bank's `id`), fraction-equivalence (`1/2v2/4`), six-sevens-bruv (the fact's key). `question_text` (hashed by analytics.js, never sent) where the page holds the stem: like-terms-collector (`prompt` / `expr`), estimation-golf (`q`), differentiation-duel (`rule: q`), circle-theorem-spotter (`ctx` plus the figure's data).
- Deviation from the brief, on purpose: no `data-maffs-stem` reader was built. Every one of the 11 holds its question as data at the call site, so passing it there gives the same hash with none of §5.4's risk 1 (a DOM stem that changes before mfg is called). The reader stays for a page that needs it.
- No new field beyond question_id; nothing typed is read.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): FERMI-RESULTS-FOLD (Fermi Lab's results Next above the phone fold; branch claude/fermi-results-fold, Small tier, taken from the cloud list at Jon's direction)

- games/fermi-lab: the results screen now reads estimate, accepted answer and "within factor" rating, then Next, then the chain calculation and the comparison table (nothing removed; the cascade still animates, the rating no longer waits for it). Next ends at 452, 392, 392 px (worst item) at 320x568, 375x667, 390x844; it was 1070-1256, 970-1144, 921-1109.
- verify-fermi-lab.py: results_fold() checks Next above the fold for all 100 items at the three sizes, and the estimate and rating present; a plant (a spacer before Next) is caught (selftest 13/13).
- DAILY-FERMI builds on this screen next.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): CALC-CLEAR-ON-RIGHT (a right answer clears the shared calculator, except between parts of one question; branch claude/calc-clear-on-right, Medium tier, from docs/queue/next.md)

- analytics.js mfg(): `question_answered` announces the window event `maffs:answered` {correct, more} before the production gate; `more` is read there and never sent. calculator.js: every mounted calculator clears on correct and not `more`. scripts/serve-stubbed.py's stub dispatches the same event, so every game verifier sees what the student sees.
- growth-and-decay: `more` on each right sub-question but the last (`sqMore`), and part 4, which logs no answer of its own, announces itself. CM2 keeps its k until the last part.
- Tests: test-calculator-js.py (two calculators, wrong/more/right cases, `more` not sent to gtag, 4 plants); verify-growth-and-decay.py plays every scenario (parts keep, last clears, wrong never) with 2 plants. canon §4.4 and /updates/ line.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): YEAR6-KS3-TAGS (five Year 6 games also tagged KS3; branch claude/year6-ks3-tags, Small tier, from docs/queue/next.md)

- Roster Levels "Year 6, KS3" for decimal-detective, like-terms-collector, new-shapes, probability-pioneer, shape-shifter (Jon, 14 Dec). Each page declares levels ['year6','ks3'], fallback year6; the scores and personal bests of the three that used LEVEL are now written under 'year6', so there is still one board. Analytics `level` says ks3 for a ks3 visit. check-levels.py lists them in AUDIENCE_LISTINGS (SR-29). apply-meta.py rewrote the five pages' titles and descriptions ("KS3 Maths"); the portal cards already carried both tags.
- Seven Bridges and Truth Buster are not part of this ruling (todo row 3.14 keeps them).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): MOST-PLAYED-28D (Most played ranks by the last 28 days; branch claude/most-played-28d, Medium tier, from docs/queue/next.md)

- docs/apps-script-counts.js: per-date, per-slug answer tallies (`a:<date>` properties, 35 dates) and an optional `recent` {days, from, to, games} in the payload; version 2026-12-15-a. The all-time counts are untouched. scripts/fetch-answer-counts.py accepts and validates `recent`.
- index.html: Most played uses `recent.games` when any game has an answer in it, else all-time. verify-finder.py has the two cases and a plant; test-apps-script-counts.py has five new checks.
- Owed by Jon: redeploy the counts Apps Script, then `backfill()` (docs/apps-script-counts.md, "15 Dec 2026"); entry in docs/queue/decisions.md. Until then the page shows the all-time list.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): MODULAR-BATTLE-PRESS-ALL (verify-modular-battle.py presses every option by value; branch claude/modular-press-all, Small tier, an "either" item from docs/queue/next.md)

Done: the todo row moved to todo-done; the press is by the option's value, redealing until it is offered, so every option of the deal read is pressed once, the right one included; full verifier and its plants PASS. verify-matrix-crunch.py and verify-boolean-blitz.py read their options once and press within the same deal, so they do not have the shape: unchanged. Owed: delete the item from docs/queue/next.md once #1072 has merged.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): LOCAL-BROWSER-PIN (scripts/local_browser.py says whether local Playwright is CI's pin; branch claude/local-browser-pin, Small tier, from docs/queue/next.md)

Done: helper with selftest (matches, differs, browser missing, no Playwright, no pin); measure-phone-fit.py and measure-large-screen.py print its line at start; one AGENTS.md line; canon §12 entry. The todo row LOCAL-BROWSER-PIN is left for the cloud lane's half only if Jon wants it (the row names both lanes): see PR. Owed: delete the item from docs/queue/next.md once #1072 has merged.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): ANALYTICS-RETRY-RULE (the logging rulings written into .claude/rules/analytics.md; branch claude/analytics-retry-rule, Small tier, from docs/queue/next.md)

Done: a section stating one question_answered per question (correct = first try, attempts = tries), a multi-part step marked as a whole is one question, "Completed" means ended not won, and the Dashboard counts question_answered events; the todo row moved to todo-done. Docs only. Owed: delete the item from docs/queue/next.md once #1072 has merged (Jon: no queue commits until then).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-14 (home): END-TASK-CLOSED (end-task.py cleans up a closed PR that a merged PR replaced; branch claude/end-task-closed, Small tier, from docs/queue/next.md)

Done: a CLOSED PR now passes when a line of its body or a comment with "superseded"/"replaced" (etc.) names a merged PR; otherwise it refuses as before; audit-copy and tip checks unchanged; selftest has the three cases and the text rules; the real lookup finds #1068 for claude/lane-flow. Owed: end-task for claude/lane-flow after merge; delete the item from docs/queue/next.md once cloud's MERGE-GUARD-QUEUE fix has merged (Jon: no queue commits until then).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

