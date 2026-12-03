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

## 2026-12-03 (cloud): Y-SO-STEEP-BOXES (m and c in the shared fraction boxes with ±, the equation steps of Stages 4-6 removed; `docs/handover/contracts/2026-12-03-y-so-steep-boxes.md`)

Claude Code (cloud), branch `claude/gifted-thompson-eydq9z` from main 8706c7f. Medium tier (merge on green).
- **Close-out, Y-SO-STEEP-FRACTIONS:** [#984](https://github.com/OrthogonalMaffs/maffsgames/pull/984) squash-merged as 843c62f by merge-pr.py: "MERGED #984 (squash, 843c62f). main head 843c62f. Judged: run 47167397648", its last line "main 843c62f run 47180205645: GREEN" (both the contract's quotations). Read by `gh api` this session, main on 843c62f: check-site 47180205645, phone-fit-full 47180205551 and pages 47180200039, each completed, success, on its first attempt. Its contract moved to `docs/history/contracts/`.
- **Next:** fraction-input.js's bottomOptional, the page's boxes, the generator's steps, the verifiers.

## 2026-12-03 (cloud): Y-SO-STEEP-FRACTIONS (fractions on in Y So Steep?, Stage 3 open, Stage 6's board, the "So far" line; `docs/handover/contracts/2026-12-03-y-so-steep-fractions.md`)

Claude Code (cloud), branch `claude/modest-shannon-v3fh02` from main 9ba8d8c. Small tier (merge on green).
- **Close-out, KEYPAD-FRACTION:** [#982](https://github.com/OrthogonalMaffs/maffsgames/pull/982) squash-merged as 472ebe5 by merge-pr.py: "MERGED #982 (squash, 472ebe5). main head 472ebe5. Judged: run 47107686149", its last line "main 472ebe5 run 47134185915: GREEN" (both the contract's quotations). Read by `gh api` this session, main on 472ebe5: check-site 47134185915, phone-fit-full 47134185842 and pages 47134177276, each completed, success, on its first attempt. PR-head flake: check-site 47127867133 on 84206d9, attempt 1 red only in "PR budget (measured times)", cancelled at its limit (14:44:56 to 14:50:10, the lane reported 3 min 22 s of set-up) and so the Gate; attempt 2 GREEN. Its contract moved to `docs/history/contracts/`.
- **Changed (games/y-so-steep/index.html):** FRACTIONS = true (Stage 3 open with its own blurb; sessions from the with-fractions banks; the keypad mounted with its "/" key); boards stage-1..stage-6, boardOf() 'stage-' + n for 1-6 (check-leaderboard-coverage.js's line gains stage-6); a "So far: m = -5/2, c = 6." line (#soFar, KaTeX) under the instruction while step k > 1 is asked: each earlier step's key, once each, never the student's answer or a later step's; hidden on a first step and once the feedback opens.
- **verify-y-so-steep.py:** SHIPPED all six stages; every stage open and fractions on; every item from the with-fractions bank; a full touch round types every right answer on the keys; check_so_far at every later step asked (after a right and a wrong earlier answer) and in the sweep, which now plays the with-fractions banks; four new units, "fractions stage N 390x844" (N = 3-6; one unit was 230 s in CI, over the per-line limit, so it is split by stage), play all 106 fraction items of Stages 3-6 on the keypad ("3/0" never marked; the key in lowest terms and unreduced marked right; mark() on the key, its unreduced form, "3/0" and every named slip); Stage 6 submits to stage-6; five plants. A verifier fix: after the last step it expected exactly 3 worked lines (Stage 3 items can have 4; never played before).
- **Phone fit (Aa, measure-phone-fit.py --only y-so-steep --aa, branch against main):** asking 299/528, 281/627, 281/804 on both; the picker 1607 against 1590 at 320 x 568 (Stage 3's blurb replaces "Coming soon"; it scrolled on main too), 375 and 390 unchanged. Normal mode stops at the footer check in this container, as on main (KEYPAD-FRACTION's entry): the PR's phone-fit job is the measure. The verifier's play holds keypad, boxes, Next and the first feedback line above the fold at 390/375/360/320 normal with the "So far" line shown.
- **Gate fixes:** the page comment said "#982", which check-theme reads as a hex colour (now "PR 982"); the fraction unit split by stage (above).
- **Next:** the Gate, then merge-pr.py.

## 2026-12-03 (cloud): KEYPAD-FRACTION (the shared keypad's opt-in "/" key, {keys: {fraction: true}}, with its check and plants; `docs/handover/contracts/2026-12-03-keypad-fraction.md`)

Claude Code (cloud), branch `claude/serene-maxwell-3to49d` from main 3210370. Small tier (merge on green).
- **Close-out, Y-SO-STEEP-STEPS:** [#981](https://github.com/OrthogonalMaffs/maffsgames/pull/981) squash-merged as 4cc6e37 by merge-pr.py: "MERGED #981 (squash, 4cc6e37). main head 4cc6e37. Judged: run 47083139757", its last line "main 4cc6e37 run 47107686149: GREEN" (both the contract's quotations). Read by `gh api` this session, main on 4cc6e37: check-site 47107686149, phone-fit-full 47107686148 and pages 47107683985, each completed, success, on its first attempt. Its contract moved to `docs/history/contracts/`.
- **Changed ([#982](https://github.com/OrthogonalMaffs/maffsgames/pull/982)):** `schools/assets/keypad.js`: `{keys: {fraction: true}}` draws a "/" key in the fifth place of the bottom row, the zero one key wide beside it. It types once, after a digit, into a box with no "/" and no point, never first (nor straight after a minus); no point after it. Ported by hand from 799dbfd9; the old branches untouched. `scripts/check-keypad.py`: `fraction_check` (the typing rules, DEL and C, `MaffsAnswer.fraction()` reading "3/4", "-3/4", "12/5" and "3/0" as null, the key's place with and without the minus key, the handle) and `fraction_fit` (sizes, normal and Aa); four plants (12 in all), each caught.
- **No other page changed:** without the option the key is not drawn, the handle types no slash and neither rule applies (one step stricter than 799dbfd9, which refused a point after any "/"). Main's keypad.js against the branch's, 90 mounts without the option (320x568, 375x667, 390x844; normal and Aa; five key options; 1, 2 and 4 boxes): markup, every key's and box's position and size, and a 27-key typing trace, 0 differ. measure-phone-fit.py --aa on the 36 game pages that load keypad.js, branch and main: 108 measurements each, identical but for the wait timings. Normal mode cannot be measured in this container (the tool stops at its footer check at 810 px, on main too): the PR's own phone-fit job is the measure.
- **The fraction keypad, with its minus key (15 keys), from the check's fixture:** 375x667, normal and Aa: every key 59.3 x 48.0 px, the minus key's size, keys end at x=346 of 375, y=329 (normal) and 387 (Aa) of 667. 320x568, normal and Aa: every key 48.3 x 48.0 px, x=291 of 320, y=349 and 387 of 568. No sideways scroll.
- **Decided for you:** (1) the slash is refused straight after a bare minus ("-/": no digit yet). (2) The two rules apply only to a mount that asked for the key, so a page without it behaves exactly as on main. (3) The fit figures are a standing part of check-keypad.py, not a one-off demo. (4) This file's header no longer points at the todo row KEYPAD-FRACTION (two mentions removed; the row is closed).
- **Todo:** the row KEYPAD-FRACTION moved to `docs/history/todo-done.md`. No /updates/ line (no page asks for the key yet). Y So Steep? turns fractions on in Y-SO-STEEP-FRACTIONS (cloud lane, next); until that contract is saved no todo row points at it.
- **Local checks:** check-keypad.py PASS (12 plants caught); check-asset-styles, ci-groups --check, check-context-size PASS; test-calculator-js.py stops only at "WebKit would not start" (not in this container; the same on main).
- **Next:** the Gate, then merge-pr.py; the merge is recorded by the lane's next task (close-out rule).

