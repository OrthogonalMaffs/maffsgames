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

## 2026-12-04 (cloud): GRAVITY-TIDY (SUVAT Selector's unused g constant removed; check-gravity.py classifies Integration Duel's `∫ 9.81 dt` as Level 4 gravity; `docs/handover/contracts/2026-12-04-gravity-tidy.md`)

Claude Code (cloud, lane A), branch `claude/gravity-tidy-179639362430874` from main badb0b0. Small tier: merge on green.
- **Stop, then Amendment 1:** the first contract (14:12) took the Integration Duel item as A-Level; the lane stopped before any edit (it is in the Level 4 bank). Amendment 1 replaced the contract.
- **Close-out, GRAVITY-RULE (#991):** in this branch's first commit (its entry below; its contract moved).
- **SUVAT Selector:** `const g = 9.8` deleted (nothing read it).
- **`scripts/check-gravity.py`:** the Integration Duel entry is `gravity:level4` with a corrected reason; the SUVAT constant's entry removed; a plant added (the item at 9.8, caught as LEVEL).
- **Next:** the PR; merge on green with merge-pr.py.

## 2026-12-04 (cloud): QUESTION-ID-SURVEY (how far per-question analytics reaches, and the shared design to extend it; lane B; `docs/handover/contracts/2026-12-04-question-id-survey.md`)

Claude Code (cloud lane B), branch `claude/dreamy-allen-e3e2g1` from main 541bab9. Small tier: merge on green. Report only.
- **Close-out, PB-LEVEL-TICK (#990):** in this branch's first commit (its entry below; its contract moved).
- **Written:** `docs/audits/question-id-survey-2026-12-04.md`: 182 `question_answered` calls in 118 files, all classified; 16 pages name their question (3,788 of 37,827 answers, 10.0%); of the 97 question games that send neither, 85 have the stem on screen as text (42 different selectors) and 11 do not; 41 already hold an item id; only 11 static-bank games average 10 answers an item in three months. Design: `question_id` where an id exists, a marked stem elsewhere, decode on demand. Aa share: yes, from column `aa`, an Apps Script change.
- **Decided for you:** no line in `docs/audits/REGISTER.md` (generated; "No PR edits REGISTER.md", `scripts/audit-register.py:25`); unlisted games are in the table.
- **Method note:** stems were sampled in Chromium with check-answer-lock.py's Driver from a scratchpad harness (not in the repo); `extract-banks.py` run for the bank column (`data/banks/` is ignored).
- **Next:** [#992](https://github.com/OrthogonalMaffs/maffsgames/pull/992); merge on green with merge-pr.py.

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

## 2026-12-04 (cloud): KEYPAD-BOXES-PAGES (Who Ate All the Pies? and The 6 P's ask the fraction input's filled() before Check or Enter can mark; `docs/handover/contracts/2026-12-04-keypad-boxes-pages.md`)

Claude Code (cloud, lane A), branch `claude/lucid-goldberg-hr46i0` from main 08501ca. Medium tier (merge on green). Lane B (PROPORTION-TOPIC, #988) runs alongside.
- **Close-out, KEYPAD-BOXES (+ HOLD):** in this branch's first commit (the entry below; its contract moved).
- **Changed:** `games/who-ate-all-the-pies/index.html` refresh(): a fraction question's Check is on only when `fi.filled()`. `the-6-ps/index.html` readInput(): a fraction not `filled()` is read as empty boxes, which judge() never marks ("Type a fraction..."), for Check and Enter alike. Canon §7.6.1: the standing line. No shared asset, bank or marking rule changed.
- **Checks:** `verify-who-ate-all-the-pies.py` (its engine unit, 1280 px, a real keyboard) and `verify-the-6-ps.py` (its "chosen" unit, fixture fx-2): 0 then "." in the top box, 5 in the bottom: Check off (Pies) or marks nothing (6 P's), Enter marks nothing, the line shows; Backspace, the right answer, marked right. A plant each (the readiness test taken out), caught. Y So Steep? and Possibly, Maybe already ask filled() (#987's cases).
- **For Jon (a consequence, The 6 P's):** filled() is also false for a number in the top box alone, so that is now asked for again ("Type a fraction or a whole number, e.g. 3/7") where main marked it wrong as a whole number. No bank answer is a whole number (134 fraction questions read), so no right answer is lost; but that message's "or a whole number" no longer matches the boxes. Not changed (the message is MaffsAnswer's).
- **Local:** both new cases and both plants pass; the 6 P's marking, fraction phones, resume and both play units and Pies' quick play at 390 x 844 and 320 x 568: see the PR's report.
- **Done (close-out by GRAVITY-RULE, 4 Dec):** [#989](https://github.com/OrthogonalMaffs/maffsgames/pull/989) squash-merged as d205afe by merge-pr.py on attempt 3 (attempt 1 refused: main moved; attempt 2 refused: Gate red in The 6 P's verifier, run 47319145210, a test fault fixed once). Main's runs on d205afe, each confirmed with gh api, attempt 1: check-site 47325431465, phone-fit-full 47325431406, pages 47325430592, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-04 (cloud): PROPORTION-TOPIC (Proportion Blaster: a topic choice, Proportion or Mix, at both levels; lane B; `docs/handover/contracts/2026-12-04-proportion-topic.md`)

Claude Code (cloud lane B, Jon 09:11), branch `claude/sweet-shannon-mcqqza` from main 4f90393 (#987's merge). Medium tier: merge on green. No close-out here (lane A carries #987's).
- **STOP IF met, ruled by Jon (4 Dec, 10:15, in session):** the hub and ticker name a board key only through `LEVEL_NAMES` in `schools/assets/firebase-leaderboard.js`; Jon gave the lane exception for two labels there ('GCSE · Proportion', 'A-Level · Proportion'). Nothing else in that file changed.
- **Changed:** the page: every item tagged (gcse 42 proportion, 12 ratio, 4 other; alevel 43, 4, 8), the 13 new items (gcse[34..41], alevel[50..54]), a Proportion/Mix row (Mix the default, `aria-pressed` and a tick), `?topic=`, the draw, boards `gcse-proportion` and `alevel-proportion` (declared in its `MaffsLevel.resolve` boards; Mix on `gcse` and `alevel` as before); the hub row; the verifier (topic rule, rounds, URL, boards, five new plants, on plant_common); roster row 42; /updates/; todo row URL-OPTION-READER.
- **Decided for you:** (1) alevel[40] and [41] ("If y = kxⁿ, and doubling x...") are tagged 'proportion': y = kxⁿ is the proportional law written out, and Project Claude's count of 38 includes them; (2) score history and the personal-best key follow the board, so a Proportion best never overwrites a Mix best; (3) inserting eight GCSE items moved gcse[34..49] to [42..57] in the verifier's tables.
- **For Jon:** at 320x568 the Start button's bottom edge is now at 593 px, below the fold (the new row is 53 px; the start-screen fold is report-only).
- **Done (close-out by PB-LEVEL-TICK, 4 Dec):** [#988](https://github.com/OrthogonalMaffs/maffsgames/pull/988) squash-merged as e1b963e by merge-pr.py, exit 0 (its last line: "main e1b963e run 47319026736: GREEN"). Main's runs on e1b963e, each confirmed with gh api, attempt 1: check-site 47319026736, phone-fit-full 47319026648, pages 47319025952, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall 1:15 (Jon's 09:11 start to the PR opening, 10:26 UTC as GitHub shows it; #988's body and comments carry no Record line, so this is read from those two times, not the lane's own report); review cycles 1; amendments 0; usage n/a.

