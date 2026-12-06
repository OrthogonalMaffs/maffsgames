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

## 2026-12-06 (cloud): Y-SO-STEEP-LIST (Y So Steep? listed; `docs/handover/contracts/2026-12-06-y-so-steep-list.md`)

Claude Code (cloud), branch `claude/upbeat-hamilton-ru4j7n` from main 22a163b. Small tier: merge on green.
- **Close-out, STM-WORDING (#1006):** in this branch's first commit (its entry below; its contract moved).
- **Listed:** portal GCSE card (appended after as-you-can-see: the section's newest listings go last, by listing date); /essentials/ algebra card after four-quadrant-explorer (data-topic="algebra", non-calc, "One level", GCSE spec A9–A10); sitemap; spec map, a new GCSE row A9–A10 after A8 linking only Y So Steep?; leaderboard hub row stage-1..stage-6 after as-you-can-see; roster row 104 to the Resit Fluency Strand after who-ate-all-the-pies (11 and 9), its Stage 3 clause and sign-offs; the Listed note; audit-register.py and check-theme.py notes; /updates/ line; `when-will-i-use-this/gradients/` regenerated by build-uses.py (the listed game joins its list; check-uses.py failed without it).
- **Jon's answers in session (6 Dec):** (1) `scripts/check-resit-page.py` SUITE gains y-so-steep after four-quadrant-explorer (the check fails any /essentials/ card not in SUITE; DO NOT TOUCH excluded it). (2) Look signed off: the row carries both "Signed off by Jon, 6 Dec 2026." and "Look signed off by Jon, 2026-12-06." (check-look-signoff.py needs the latter). (3) Step 6 skipped: the straight-line-graphs topic has no `schools/assets/six-ps/` bank, so the generator would keep it coming soon with no link whatever the row says; The 6 P's does not route to the game until a bank of 30+ exists.
- **Not changed, for Project Claude:** row 104 still says "one board per stage 1-5 (stage 6 has none yet)", but check-leaderboard-coverage.js declares stage-6 (Y-SO-STEEP-FRACTIONS, 3 Dec); outside the contract's wording for the row.
- **Checks by hand:** check-resit-page --static, check-leaderboard-coverage.js, check-look-signoff, check-meta, check-updates-months, check-context-size, gen-exam-topics --check (unchanged), check-uses --static, check-levels, audit-register --check, check-site-nav, check-theme, check-answer-logging: all pass. The game's page unchanged.
- **Gate fix (first fix):** #1008's Gate on 835a0eb failed only Content verifiers 69, the Essentials filter: "y-so-steep: the roster Calculator field is untagged" (an /essentials/ card's data-calc must be the roster's Calculator value). Row 104's Calculator becomes `not allowed`, as the contract's own non-calc card and the page (:186, keypad only) say; no page change (check-calculator.py asks a `not allowed` game only not to load calculator.js; six-sevens-bruv carries no badge either). verify-card-filter.py OK and check-calculator.py PASS locally.
- **Next:** the PR ([#1008](https://github.com/OrthogonalMaffs/maffsgames/pull/1008)); merge on green with merge-pr.py.

## 2026-12-05 (cloud): STM-WORDING (two Spot the Muppet items say exactly which angle or side they mean; `docs/history/contracts/2026-12-05-stm-wording.md`)

Claude Code (cloud), branch `claude/lucid-fermat-sez9l9` from main 99a4343. Small tier: merge on green.
- **Close-out, IPAD-LINE (#1003):** in this branch's first commit (its entry below; its contract moved).
- **`games/spot-the-muppet/index.html`:** stm_gcse_040's advice and explanation and stm_gcse_014's advice, the contract's wording verbatim in the file's own escaping (decoded and checked); options, keys, topics and characters unchanged.
- **`updates/index.html`:** a 5 Dec 2026 line at the top of December's Fixed, the contract's wording verbatim.
- **Checks by hand:** verify-spot-the-muppet.py PASS, unchanged (it held neither old advice string); check-updates-months.py PASS.
- **Done (close-out by Y-SO-STEEP-LIST, 6 Dec):** [#1006](https://github.com/OrthogonalMaffs/maffsgames/pull/1006) squash-merged as 35ba7fc by merge-pr.py, exit 0. Main's runs on 35ba7fc, each confirmed with gh api: check-site 47571603837, phone-fit-full 47571603887, pages 47571602491, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-05 (cloud): IPAD-LINE (the /updates/ line on WebKit testing; Think of a Number's "Sort by difficulty" comment corrected; `docs/history/contracts/2026-12-05-ipad-line.md`)

Claude Code (cloud, lane A), branch `claude/charming-goodall-tnh3j0` from main ed25308. Small tier: merge on green.
- **Close-out, EQUATLE-LZ-RATE (#1002):** in this branch's first commit (its entry below; its contract moved).
- **`updates/index.html`:** a 5 Dec 2026 line at the top of December's New, Jon's wording verbatim.
- **`games/think-of-a-number/index.html`:** the comment in `buildQuestionSet` now says the picks are already easiest first (no sort); no code changed.
- **Done (close-out by STM-WORDING, 5 Dec):** [#1003](https://github.com/OrthogonalMaffs/maffsgames/pull/1003) squash-merged as 9c4009e by merge-pr.py, exit 0. Main's runs on 9c4009e, each confirmed with gh api, attempt 1: check-site 47507173927, phone-fit-full 47507173920, pages 47507172378, all success. Contract moved to `docs/history/contracts/`.

## 2026-12-04 (cloud): EQUATLE-LZ-RATE (a leading-zero target 1 time in 10, daily and Free Play, no equation removed; Amendment 1; `docs/history/contracts/2026-12-04-equatle-lz-rate.md`)

Claude Code (cloud, lane A), branch `claude/ecstatic-tesla-6owp8h` from main 165483e. Small tier: merge on green.
- **Close-out, WEBKIT-SMOKE (#1000):** in this branch's first commit (its entry below; its contract moved).
- **`games/equatle/index.html`:** `LZ_RATE = 0.1` under CONFIG; `hasLZ()` (a run of two or more digits starting 0) and `lzSplit()`, the bank split once in bank order and cached: 9,630 of 23,399 have a leading zero. `freeTarget()` chooses the pool with Math.random, then its history rule within that pool. `dailyTarget()`: same seed and srng; the first draw discarded, the second picks the pool, the third the entry (clamped to the pool).
- **Stop, then Amendment 1:** step 1c as written (pool from the first draw) gave leading-zero dailies a whole month at a time: all of January 2026, all of February to April 2027 (89 of 365), because the first draw from consecutive yyyymmdd seeds rises by about 0.0004 a day. Jon chose draw 2 for the pool, draw 3 for the entry, and a spread check.
- **`scripts/verify-equatle.py`:** the pools partition the bank and equal the page's split; the daily reference recomputed (three draws) over the 34 dates; Free Play 5,000 picks on a seeded Math.random, 8-12%; the daily spread over 2026-2029, 25-50 a year and at most 4 in a row. Three plants (the daily pick uniform again, LZ_RATE 0.4, the pool from the first draw), each caught. Every earlier check unchanged and passing.
- **Measured (local run, Chromium):** Free Play 9.82% of 5,000; 2027's dailies 37 of 365; 2026-2029: 36, 37, 36, 36, longest run 2. Every bank equation is still a possible target (both pools are drawn from).
- **Done (close-out by IPAD-LINE, 5 Dec):** [#1002](https://github.com/OrthogonalMaffs/maffsgames/pull/1002) squash-merged as 927ff66 by merge-pr.py, exit 0. Main's runs on 927ff66, each confirmed with gh api, attempt 1: check-site 47428477545, phone-fit-full 47428477618, pages 47428475635, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 1; usage n/a.

## 2026-12-04 (cloud): WEBKIT-SMOKE (every game with a maffs-lock-hint played to its first answer in WebKit at 1280x720 and 820x1180, in the Gate; `docs/history/contracts/2026-12-04-webkit-smoke.md`)

Claude Code (cloud, lane A), branch `claude/ecstatic-tesla-6owp8h` from main c7b09e5. Medium tier: merge on green.
- **Close-out, TREND-SPEED (#998) and UNLIST-CURLING-FRICTION (#996):** in this branch's first commit (their entries below; contracts moved).
- **`scripts/check-answer-lock.py`:** its page setup is one function, `open_page()` (was a closure in `play()`); `play()` and `play_all()` take the engine, Chromium by default. Chromium results unchanged: main's file and this one on six games, seed 1, `-v`, identical output, both exit 0; `--selftest --static` passes.
- **`scripts/check-webkit.py` (new, lock tier, 2 parts until timed, plus a `--selftest` line):** every hinted game (115), at both sizes: start, raw TeX at the first question on a KaTeX page, the first answer marks, no page error, no console error from the stub server. On a PR it plays only the games whose folder or loaded files the PR changes (`ci-deps.py` `page_deps`); CI, this check or what it loads changed: every game. `scripts/webkit-state.json`: shrink-only, against the frozen `NOT_YET_AT_START`.
- **WebKit is not installable in this container** (the network policy blocks Playwright's CDN; not changed, AGENTS.md). Run here in Chromium (`--engine chromium`): 115 played, 0 failed, 79 s; the self-test: 3 plants caught, the WebKit-only one rightly not caught in Chromium. WebKit's own results come from the PR's Gate.
- **WebKit, #1000's Gate on 5a32600 (every game, since the check itself changed):** 115 played, 0 failed (parts of 58 and 57 games, 74 s and 75 s); the self-test 81 s, all four plants caught, the WebKit-only one as "undefined is not an object (evaluating 'navigator.userAgentData.brands')" at both sizes. `scripts/webkit-state.json` stays empty; `NOT_YET_AT_START` is empty, so a game that fails in WebKit from now fails the Gate.
- **Not played (todo WEBKIT-NOT-YET, §4):** constructions-lab and maffscards (listed, no maffs-lock-hint), glorious-gantt, regression-rumble, the-perfect-prank (no hint), and every escape room (none declares one).
- **Done (close-out by EQUATLE-LZ-RATE, 4 Dec):** [#1000](https://github.com/OrthogonalMaffs/maffsgames/pull/1000) squash-merged as ad391d1 by merge-pr.py, exit 0 ("main ad391d1 run 47402242555: GREEN"). Main's runs on ad391d1, each confirmed with gh api, attempt 1: check-site 47402242555, phone-fit-full 47402242580, pages 47402239989, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-04 (cloud): TREND-SPEED (the Dashboard's trend tables built in one pass, each row's London day from a per-UTC-hour cache; the tabs' create-or-reuse safe when two runs overlap; Amendment 1; `docs/history/contracts/2026-12-04-trend-speed.md`)

Claude Code (cloud, lane A), branch `claude/funny-babbage-4n8mgj` from main 0789b03. Medium tier: merge on green; then Jon re-pastes the script and runs testDashboard.
- **Close-out, DASHBOARD-TREND (#995):** in this branch's first commit (its entry below; its contract moved).
- **`docs/apps-script-endpoint.js`:** `rptDailyTrend(allRows, col, kinds, windows)` builds both tables from one pass over the rows (117 days, 90 + 28 - 1); rebuildDashboard calls it once. A row is compared by milliseconds before any date work; its London day comes from `rptHourDay`, one `formatDate` per UTC hour (exact: London's offsets are whole hours). Both tabs come from one helper, `rptSheetNamed`: a failed insertSheet looks the tab up again (an overlapping run made it); tabs are cleared in place, never deleted. The Dashboard tab had the same lookup-then-insert shape, so it uses the helper too (the amended CLASS CHECK). `SCRIPT_VERSION` `2026-12-04-b`.
- **Output identical to #995's:** the test's Python recomputation, and a scratchpad differential (#995's builder against this one, 1,800 random inputs, now at both 2026 clock changes; 0 differing).
- **`scripts/test-apps-script-report.py`:** the fake counts formatDate calls, keeps tab order, and can make insertSheet meet a tab after a missed lookup (opt-in, `opts.race`). Section k: 50,544 rows over 117 days, at most one call an hour plus 10; tab order kept; an overlapping run completes. Five plants, each caught by its own check.
- **Measured (Node, not Apps Script):** on 120,000 rows (56,308 starts and answers in 117 days), #995 made 74,338 formatDate calls; this makes 2,835.
- **Done (close-out by WEBKIT-SMOKE, 4 Dec):** [#998](https://github.com/OrthogonalMaffs/maffsgames/pull/998) squash-merged as fc97810 by merge-pr.py (17:05 UTC). Main's runs on fc97810, each confirmed with gh api, attempt 1: check-site 47383237502, phone-fit-full 47383237491, pages 47383235023, all success. Contract moved to `docs/history/contracts/`.
- **Live:** Jon pasted it into Apps Script as `2026-12-04-b` (17:36); testDashboard finished in 30 s.

Record: agent Claude Code; wall n/a; review cycles 1; amendments 1; usage n/a.

