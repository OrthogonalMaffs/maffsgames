# Handover: cloud lane

The cloud lane's running handover (canon §7.8.2). Only cloud-lane sessions edit this file; the home lane's is
`docs/handover/home.md`. Newest first. Keep it current on the branch as you go (CLAUDE.md, checkpoint discipline).

**Cloud lane scope (Jon, 20 Nov 2026):** the cloud lane edits what its contract names. Without a contract naming them, it never edits `schools/assets/`, the shared modules in `scripts/`, the workflow, canon, the roster's listed section or `docs/todo.md`. AGENTS.md's TODO-TRIM rule applies to every cloud PR.

**Standing rule (Jon, 7 Oct 2026):** after each game's PR merges and main's full run is green, start the
next game on the contract's list without asking. Stop only for a STOP IF or an empty list.

**Remaining list (contract LH, 7 Oct 2026; added by the home lane, kept by the cloud lane):** it lives in
`scripts/answer-lock-state.json`, not in this file (contract ANSWER-LOCK-STATE, 19 Oct 2026); `scripts/check-answer-lock.py`
reads it. Take a game off it in the PR that finishes it. While a game is on it **and unlisted**, a failure of that game
in the check is reported, not failed; a listed game on it is judged as if unclaimed (`exempt()`: claimed AND unlisted;
corrected 2 Nov, Codex's catch). Off it, a failure fails CI.

**Lane rule, listed games (Jon, 8 Oct 2026; contract "listed-game CRITICAL/HIGH"; the home lane records it in
canon §7.8 in its next docs PR):** the cloud lane now also fixes listed games. Before starting one, add it to the
remaining list (`scripts/answer-lock-state.json`) and push that commit on its own, so the home lane's F1 batches skip it; take it off
in the PR that fixes it. One game claimed at a time; never claim a game already in an open home-lane F1 batch branch
(check `docs/handover/home.md` and the open PRs first; if it is, skip to the next and note it).

**Resume rule, MaffsLock (Jon, contract LH):** adopting MaffsLock includes the game's lock-hint declaration
(`<!-- maffs-lock-hint ... -->`, canon §7.6.0), and the game passes `check-answer-lock.py`. Hints live in the
game's page, never in the shared script.
A two-option game declares an `answer` that picks the option differing from its key for `i >= 1` (canon
§7.6.0, contract DET, 8 Oct; prime-or-composite is the pattern).

**Contracts (Jon, 8 Oct 2026, corrected 20:00):** each contract is saved verbatim as
`docs/handover/contracts/<yyyy-mm-dd>-<name>.md` in its claim commit (or the PR's first commit), pointed to by a `docs/todo.md`
row, not a Queue line (AGENTS.md). Read it when the item starts, not at session start (the folder stays out of the
start-up load). When the work merges, move the file to `docs/history/contracts/`.

**Queue** (finished contracts moved to `docs/history/handover-cloud-archive.md`, 19 Oct 2026; on 8 Nov, BRANCH-CLEANUP, every DONE item with an entry below or a history file was taken out and unfinished work became `docs/todo.md` rows, listed in that PR): **Flake (25 Nov):** main run 45574813288 on 8840795 (#906) red only in Content verifiers 26: unit-converter t4-003 (?level=level4, 'e': False); failed jobs rerun once, attempt 2 GREEN. **Flake (14 Nov):** main run 43590939932 on 6f37c69 (#760) red only in Answer lock L7: trig-identity-duel, `Page.goto: Timeout 20000ms exceeded` loading the page from the runner's own server (the merge touched no game, shared asset or checker; the job passed on the PR head); failed jobs rerun once, attempt 2 GREEN. **Flake (5 Nov):** main run 42049027958 on e32608f (#668) red only in Content verifiers 53: the Playwright image pull from mcr.microsoft.com timed out three times, no test ran; failed jobs rerun once (attempt 2). **take-a-walk's random phone-fit reds (375x667 Aa, 320x568 normal) are fixed by TAKE-A-WALK-SEED** (no seed reads the clock; the Gate's clock-seed scan); its layout is todo row TAKE-A-WALK-PHONE-LAYOUT. **Parked (Jon, 3 Nov, Amendment 1 above): every older item in this queue; start none of them.** **Unfinished work, as `docs/todo.md` rows:** WHOSE-SIDE-LISTING (the subtitle, Jon 6 Nov), FOLD-COMPONENTS, HOW-MANY-PARTS-FRACTION (the FRACTION-STACK follow-up), SIX-PS-LOOK-REDS, PRIME-SPRINT-LOOK-REDS, ESTIMATION-GOLF-ART, HIGHER-POWER-PHONE, SCREENING-ROOM-PANELS and ANSWER-CONTROL-TALL-INPUT (§3); GATE-STEP-4, GATE-STEP-6, PHONE-FIT-DRIVER-RULINGS, SIX-PS-PHONE-FIT, MODE-DIMENSION and START-SCREEN-RULE (§4); BURST-CLEANUP (§7). **burst.js (Jon, 25 Oct):** Do NOT remove `burst.js` or its hooks (a cleanup contract after launch). **Standing rulings from SWEEP-1 (Jon, 13 Oct; the block moved to the archive 4 Nov, copied here unchanged):** **SR-32 (recorded in canon §0.3, 9 Nov) (Jon, 13 Oct; the home lane records it in canon): a CRITICAL level whose fix a standing ruling decides is fixed the same day in its own PR, no unlist, reported to Jon after; stop and ask only for a new stem, context or convention, or if it cannot merge the same day.** **From now on (Jon, 13 Oct):** a verifier that does not check worked steps or hints is a finding; report every typed answer that can be negative behind inputmode="decimal" (so far: log-laws, suvat; listed in the report's batch 6). **Jon, 13 Oct, from now:** an 'Estimate' stem states a method (SR-12) or says 'use the model to estimate' (brief checks g, h).

**Live pointers (kept out of dated entries, Jon 2 Nov; the first four from the 27 Oct entry):**
- **Step 4:** `docs/todo.md` row GATE-STEP-4 (§4).
- **Step 6:** `docs/todo.md` row GATE-STEP-6 (§4).
- **Queue after the freeze:** `docs/todo.md` row FOLD-COMPONENTS (§3); measure-phone-fit on `wait_settled` is in GATE-STEP-4 (§4).
- **Old worktrees and their branches:** `docs/todo.md` row BRANCH-CLEANUP (§7).
- **merge-pr.py grace period:** `docs/todo.md` row MERGE-PR-GRACE (§4).
- **check-banks.py escape:** `docs/todo.md` row CHECK-BANKS-ESCAPE (§4).
- **Flake (4 Nov):** main run 41811116888 red only in the timings job (GitHub push: Internal Server Error x3); one rerun GREEN.
- **LOOK-REFRESH-1 palette triage:** `docs/todo.md` row LOOK-REFRESH-PALETTE (§3).
- **ci-deps.py and tools/:** `docs/todo.md` row CI-DEPS-TOOLS (§4).
- **SEARCH-KEYWORDS triage:** `docs/todo.md` row SPEC-MAP-SHORT-BANKS (§3).
- **Search rule in canon:** `docs/todo.md` row CANON-SEARCH-RULE (§7).
- **Room escapes in canon:** `docs/todo.md` row CANON-ROOM-ESCAPED (§7). Jon redeployed the endpoint at 09:02 on 4 Nov; /exec reports `2026-11-04-a`: done.
- **For the rulebook queue (Jon, 3 Nov; no change now):** end-task.py always refuses in cloud sessions, which work in the primary checkout ("is checked out in the primary checkout", after #643); cloud cleanup is nothing to do (the container ends, GitHub deletes the merged branch).

**START HERE (next session; written 19 Oct, 18:10 BST).**
- **Done lists and main-run history to 24 Oct:** moved to `docs/history/handover-cloud-archive.md` (27 Oct, size limit).
- **Waiting on Jon, the list of 20 Oct (fact cards, Monty Hall card, PYTHAG-REPORT, phone header stacking):** in `docs/history/handover-cloud-archive.md`, moved 27 Oct.
- **Container setup (every fresh session):** `pip install playwright==<the version in /opt/node-tools/node_modules/playwright-core/package.json> sympy mpmath pyyaml` (1.63.0, browser revision 1243, on 25 Oct; a pinned 1.56.0 looks for a browser the container does not have and fails every Chromium check); `pip download --no-deps esprima==4.0.1`, untar into the scratchpad, `PYTHONPATH=<that>/esprima-4.0.1` for what imports it (`bank_common.py` and some verifiers). **No check-changed.py before a push (AGENTS.md, CLOUD-LEAN):** before the first push only the worst-case test where canon §7.8.4 requires it by hand, and the selftest of any script changed; the PR's Gate is the check. Remote branches are deleted on merge: after a squash merge, `git checkout -B claude/brave-allen-reghhq origin/main` and push without `--force-with-lease`.

**Standing authorisation (Jon, 10 Oct):** the cloud lane merges any PR of its own once its Gate is green and main's last full run is green, without asking each time; it still watches main's run after each merge. The 10 Oct queue (RIGHTFUL-KING, LIBRARY-JAM, FONT-FIT) is DONE and moved to `docs/history/handover-cloud-archive.md`, with Jon's rulings for the two room builds and FONT-FIT's known problems.
**Holds and self-scheduled tasks (Jon, 16 Oct 2026):** a hold the cloud lane states on a PR is released only by Jon. Stating a hold cancels, or rewrites to report-only, any pending task this lane scheduled for that PR. A task this lane schedules for itself carries no authority beyond the standing rules at the time it fires, and its report names it as the lane's own follow-up, not a request. Self-scheduled tasks may read CI status and report; they never merge, push or edit while a hold stands. (Contract GS-L4-5-ENDPOINT; canon §7.8 records it via the home lane.)

**STOP IF defaults (Jon, 27 Oct, every contract):** `docs/history/contracts/2026-10-27-standing-stop-rules.md`; report each under "Decided for you".
**Every PR:** no `check-changed.py` in the cloud (AGENTS.md, CLOUD-LEAN); merge only via `python scripts/merge-pr.py <n>
--watch --wait 3600` (needs a green Gate and main, §7.8.3) and report its last line.

**Merge route:** merge-pr.py only (the 10 Nov ruling was retired by Jon, 16 Nov 2026; canon MERGE-ROUTE). If it cannot reach GitHub, stop and report; the PR waits.

**Standing rule, close-outs (Jon, 10 Nov 2026, 13:13; recorded verbatim, CUMFREQ-CURVE's preamble):**
> STANDING RULE (Jon, Tue 10 Nov 2026, 13:13): cloud close-outs ride on the lane's next task.
> A PR cannot record its own merge, because main's run on the merge commit exists only after the merge, so there is no separate close-out PR. The first commit of each cloud task (straight after the claim commit, where the task claims a listed game) closes out every cloud PR merged since the last close-out: (1) its contract file moves from docs/handover/contracts/ to docs/history/contracts/; (2) its handover entry records the merge commit, the merge route (merge-pr.py, or the standing merge-route ruling with the gh auth output), and main's run IDs on the merge commit with their results. If main's run on any of those merge commits is red, or neither the session nor the contract can confirm it, STOP and report before the task's own work. The task's PR body lists the close-outs it carries. Close-outs left when the lane has no next task go in the home lane's next docs PR. The home lane records this rule in AGENTS.md in its next docs PR.

## 2026-12-04 (cloud): TREND-SPEED (the Dashboard's trend tables built in one pass, each row's London day from a per-UTC-hour cache; the tabs' create-or-reuse safe when two runs overlap; Amendment 1; `docs/handover/contracts/2026-12-04-trend-speed.md`)

Claude Code (cloud, lane A), branch `claude/funny-babbage-4n8mgj` from main 0789b03. Medium tier: merge on green; then Jon re-pastes the script and runs testDashboard.
- **Close-out, DASHBOARD-TREND (#995):** in this branch's first commit (its entry below; its contract moved).
- **`docs/apps-script-endpoint.js`:** `rptDailyTrend(allRows, col, kinds, windows)` builds both tables from one pass over the rows (117 days, 90 + 28 - 1); rebuildDashboard calls it once. A row is compared by milliseconds before any date work; its London day comes from `rptHourDay`, one `formatDate` per UTC hour (exact: London's offsets are whole hours). Both tabs come from one helper, `rptSheetNamed`: a failed insertSheet looks the tab up again (an overlapping run made it); tabs are cleared in place, never deleted. The Dashboard tab had the same lookup-then-insert shape, so it uses the helper too (the amended CLASS CHECK). `SCRIPT_VERSION` `2026-12-04-b`.
- **Output identical to #995's:** the test's Python recomputation, and a scratchpad differential (#995's builder against this one, 1,800 random inputs, now at both 2026 clock changes; 0 differing).
- **`scripts/test-apps-script-report.py`:** the fake counts formatDate calls, keeps tab order, and can make insertSheet meet a tab after a missed lookup (opt-in, `opts.race`). Section k: 50,544 rows over 117 days, at most one call an hour plus 10; tab order kept; an overlapping run completes. Five plants, each caught by its own check.
- **Measured (Node, not Apps Script):** on 120,000 rows (56,308 starts and answers in 117 days), #995 made 74,338 formatDate calls; this makes 2,835.
- **Next:** the PR; merge on green with merge-pr.py; Jon's steps in the PR body.

## 2026-12-04 (cloud): UNLIST-CURLING-FRICTION (Curling Friction off every list, its page live and indexed with a correction notice; lane B; `docs/handover/contracts/2026-12-04-unlist-curling-friction.md`)

Claude Code (cloud lane B), branch `claude/youthful-dirac-ghqkib` from main 7e6299b. Medium tier: merge on green.
- **Close-out, QUESTION-ID-SURVEY (#992):** in this branch's first commit (its entry below; its contract moved).
- **Taken off:** the portal card (`index.html`); `sitemap.xml`; its link in spec-map's R1–R5 row (Force Resolver's stays); the leaderboard hub row (`leaderboards/index.html`; NOT_ON_HUB is built from the roster, so the roster move puts it there). No weekly-fact, /resit/, /essentials/ or parent-guide link existed. `data/games.json` keeps its record unmarked, as graph-sketcher's and glorious-gantt's are (the repo marks unlisted games in the roster only).
- **Roster:** row 77 under Unlisted with its note and a dated bullet; A-Level 17 → 16, Unlisted 9 → 10.
- **Page:** the correction notice, verbatim, after Start in Graph Sketcher's pattern (its rule, same variable names). Start unmoved: 375x667 419–462 px, 1280x720 398–441 px, main and branch alike; the notice 469–601 and 448–537; no sideways scroll.
- **Check retargeted:** `scripts/verify-search.py` pinned 'coefficient of friction' to curling-friction's card; it now expects force-resolver, whose card carries that keyword. Same query, same strictness.
- **todo:** row CURLING-FRICTION-REBUILD (§3, after GRAPH-SKETCHER-REDESIGN). **/updates/:** the line under December's New, verbatim.
- **Deviation:** the contract's "6 rounded-answer prompts" is Level 4 alone; 18 items ask for 3 s.f. (A-Level 12, Level 4 6), and the row says 18.
- **Next:** the PR; merge on green with merge-pr.py.

## 2026-12-04 (cloud): DASHBOARD-TREND (the Dashboard's level pie retired; the daily chart replaced by four single-axis trend charts, 30 days with a 7-day average and 90 days with a 28-day average; `docs/handover/contracts/2026-12-04-dashboard-trend.md`)

Claude Code (cloud, lane A), branch `claude/sweet-knuth-zumx30` from main 7e6299b. Medium tier: merge on green; then Jon redeploys the Apps Script.
- **Close-out, GRAVITY-TIDY (#993):** in this branch's first commit (its entry below; its contract moved).
- **`docs/apps-script-endpoint.js`:** the level pie removed, its table unchanged. One builder, `rptDailyTrend(allRows, col, kinds, days, avgDays)`, makes both daily tables: every London day, oldest first, today included, 0 on an empty day, a trailing mean to 1 d.p., blank where its window starts before the Sheet's first row. The 30-day table (7-day averages) stays last on the Dashboard; the 90-day one (28-day averages) is on a new "Trend data" tab, cleared and rebuilt each run. Four LINE charts through `dashChart` (unchanged), one axis each, count light and lineWidth 1, average lineWidth 3, 480 x 280, two by two beside the 30-day table. `allRows` is passed to `rebuildDashboard` as a new last argument, read only by the trend tables; every other section's rows are unchanged. `SCRIPT_VERSION` `2026-12-04-a`.
- **`scripts/test-apps-script-report.py`:** section i rewritten: two fixtures through sendDailyReport (117 days with empty days and the clock change; one starting 20 Oct), every date, count and average recomputed in Python; the four charts' titles, axes, series, ranges (the 90-day ones from the Trend data tab) and grid; no pie, the level table unchanged. The fake range now records its sheet's name (an added property; no other check reads it). Plants: a gap, a 6-day and a 27-day window, an average over missing days, a dual axis, the pie put back (all caught), and the earlier daily plants moved to the new code.
- **Not provable here:** that Sheets honours per-series `lineWidth` and draws a Dashboard chart from another tab's range. Both are documented chart behaviour, but only Jon's `testDashboard` run proves them. If the widths are ignored, the light and dark colours still tell the lines apart, which is the contract's fallback.
- **Done (close-out by TREND-SPEED, 4 Dec):** [#995](https://github.com/OrthogonalMaffs/maffsgames/pull/995) squash-merged as 9d5a016 by merge-pr.py on the second attempt (the first refused: main moved). Main's runs on 9d5a016, each confirmed with gh api, attempt 1: check-site 47372503904, phone-fit-full 47372503679, pages 47372502065, scheduled-watch 47375875259, all success. Contract moved to `docs/history/contracts/`.
- **Live run too slow (Jon, 4 Dec, 16:32):** testDashboard on the pasted code had not finished after 5 minutes, then 2 more; the log showed 1 min 55 s to build the tables, then "A sheet with the name 'Trend data' already exists" from rptTrendTab (two runs overlapping); both fixed by TREND-SPEED (entry above). The email and event logging were unaffected.

Record: agent Claude Code; wall n/a; review cycles 1; amendments 0; usage n/a.

## 2026-12-04 (cloud): GRAVITY-TIDY (SUVAT Selector's unused g constant removed; check-gravity.py classifies Integration Duel's `∫ 9.81 dt` as Level 4 gravity; `docs/history/contracts/2026-12-04-gravity-tidy.md`)

Claude Code (cloud, lane A), branch `claude/gravity-tidy-179639362430874` from main badb0b0. Small tier: merge on green.
- **Stop, then Amendment 1:** the first contract (14:12) took the Integration Duel item as A-Level; the lane stopped before any edit (it is in the Level 4 bank). Amendment 1 replaced the contract.
- **Close-out, GRAVITY-RULE (#991):** in this branch's first commit (its entry below; its contract moved).
- **SUVAT Selector:** `const g = 9.8` deleted (nothing read it).
- **`scripts/check-gravity.py`:** the Integration Duel entry is `gravity:level4` with a corrected reason; the SUVAT constant's entry removed; a plant added (the item at 9.8, caught as LEVEL).
- **Done (close-out by DASHBOARD-TREND, 4 Dec):** [#993](https://github.com/OrthogonalMaffs/maffsgames/pull/993) squash-merged as a73cbb3 by merge-pr.py, first attempt, exit 0. Main's runs on a73cbb3, each confirmed with gh api, attempt 1: check-site 47356483683, phone-fit-full 47356484120, pages 47356481427, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 1; amendments 1 (Amendment 1, 14:19: the Integration Duel item was Level 4, not A-Level); usage n/a.

## 2026-12-04 (cloud): QUESTION-ID-SURVEY (how far per-question analytics reaches, and the shared design to extend it; lane B; `docs/handover/contracts/2026-12-04-question-id-survey.md`)

Claude Code (cloud lane B), branch `claude/dreamy-allen-e3e2g1` from main 541bab9. Small tier: merge on green. Report only.
- **Close-out, PB-LEVEL-TICK (#990):** in this branch's first commit (its entry below; its contract moved).
- **Written:** `docs/audits/question-id-survey-2026-12-04.md`: 182 `question_answered` calls in 118 files, all classified; 16 pages name their question (3,788 of 37,827 answers, 10.0%); of the 97 question games that send neither, 85 have the stem on screen as text (42 different selectors) and 11 do not; 41 already hold an item id; only 11 static-bank games average 10 answers an item in three months. Design: `question_id` where an id exists, a marked stem elsewhere, decode on demand. Aa share: yes, from column `aa`, an Apps Script change.
- **Decided for you:** no line in `docs/audits/REGISTER.md` (generated; "No PR edits REGISTER.md", `scripts/audit-register.py:25`); unlisted games are in the table.
- **Method note:** stems were sampled in Chromium with check-answer-lock.py's Driver from a scratchpad harness (not in the repo); `extract-banks.py` run for the bank column (`data/banks/` is ignored).
- **Done (close-out by UNLIST-CURLING-FRICTION, 4 Dec):** [#992](https://github.com/OrthogonalMaffs/maffsgames/pull/992) squash-merged as 6f650c7 (14:16:46 UTC). Route: a squash merge through the API against the PR head with no override comment on the PR, the shape merge-pr.py makes; this session did not run it, so that is read from GitHub, not from the lane's report. Main's runs on 6f650c7, each confirmed with gh api, attempt 1: check-site 47352246580, phone-fit-full 47352246438, pages 47352244646, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a (#992's body carries no Record line; the PR opened 13:51 UTC and merged 14:16 UTC); review cycles n/a (not reported); amendments 0; usage n/a.

## 2026-12-04 (cloud): GRAVITY-RULE (SR-37: g = 9.8 at A-Level, 9.81 at every other level, never 10; the four mechanics banks and a site check; `docs/handover/contracts/2026-12-04-gravity-rule.md`)

Claude Code (cloud, lane A), branch `claude/friendly-franklin-fmt59x` from main 541bab9. Medium tier: merge on green.
- **Close-out, KEYPAD-BOXES-PAGES (#989):** in this branch's first commit (its entry below; its contract moved).
- **Canon:** SR-37 in §0.3, verbatim.
- **Banks (items changed):** Force Resolver A-Level 21 (20 from g = 10, and the string item that quotes one's answer); Curling Friction A-Level 16, Level 4 4; Moments Master A-Level 1 (g cancels: 40 kg still); SUVAT Selector Level 4 2 (11.47 m and 44.15 m, to 2 d.p.), A-Level 4 that used 9.8 without saying so now say it (no number changed). Every key, g-dependent wrong option, quoted figure and working line recomputed; a precision stated where the answer is no longer exact.
- **Verifiers (the four):** every figure that depends on g is a function of the g the item states; an item that uses g must state it, at its level's value. Plants: a key worked with the other level's g, an item stating it, g = 10 put back (Moments Master: the statement only, g cancels). Plants now go through plant_common.
- **`scripts/check-gravity.py`** (Site-wide checks, one workflow line): a g of 10 anywhere; a stated g that is not its level's in the four banks; every other 9.8 or 9.81 classified (CLASSIFIED, with reasons); stale entries.
- **For Jon (left as they are, in the PR):** Integration Duel's A-Level `∫ 9.81 dt` (never says it is g); Higher Power's constants card "g ≈ 9.81" (a pair every level can meet); SUVAT's unused `const g = 9.8`; three Curling Friction wrong options with no model to recompute.
- **Done:** #991 squash-merged as 734dedf by merge-pr.py, first attempt, exit 0; main runs on 734dedf: check-site 47347978281, phone-fit-full 47347978170, pages 47347975084, each success on attempt 1. Contract moved to `docs/history/contracts/`.
- **Correction:** #991 called Integration Duel's `∫ 9.81 dt` an A-Level item. It is in the Level 4 bank and conforms at 9.81; corrected in GRAVITY-TIDY (above).

Record: agent Claude Code; wall n/a; review cycles 1; amendments 0; usage n/a.

## 2026-12-04 (cloud): PB-LEVEL-TICK (Proportion Blaster: the selected level shown by a tick and aria-pressed; lane B; `docs/history/contracts/2026-12-04-pb-level-tick.md`)

Claude Code (cloud lane B), branch `claude/sleepy-feynman-exiiwy` from main d205afe (#989's merge). Small tier: merge on green.
- **Close-out, PROPORTION-TOPIC (#988):** in this branch's first commit (its entry below; its contract moved).
- **Changed:** `games/proportion-blaster/index.html`: the tick rule covers `.level-btn.active`; both level buttons carry `aria-pressed`; one `setLevel()` sets the level, the class and `aria-pressed` for a click and for `?level=` alike (it replaces the two inline copies). `scripts/verify-proportion-blaster.py`: on each of the 7 URL cases and after each level click, the selected level alone is pressed, active and ticked (the tick read from `::before`); two plants (no level tick; `aria-pressed` not updated), both caught. `docs/todo.md`: row SELECTED-NOT-COLOUR. No /updates/ line (contract).
- **Untouched:** the bank, tags, draw, `?topic=`, `?level=` resolution, boards, labels, spacing rules and description. The ticked level button is one tick wider, as the ticked topic button is.
- **Local:** the verifier passes, all 12 plants caught.
- **Done (close-out by QUESTION-ID-SURVEY, 4 Dec):** [#990](https://github.com/OrthogonalMaffs/maffsgames/pull/990) squash-merged as a31e35b by merge-pr.py (12:00 UTC). Main's runs on a31e35b, each confirmed with gh api, attempt 1: check-site 47330278739, phone-fit-full 47330278566, pages 47330276186, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall about 0:50 at most (the contract's latest time, Jon's 10:53, to the PR opening, 11:43 UTC as GitHub shows it; #990's body and comments carry no Record line, so this is read from those two times, not the lane's own report); review cycles n/a (not reported); amendments 0; usage n/a.

