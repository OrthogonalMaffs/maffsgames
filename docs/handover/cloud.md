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

**Queue** (finished contracts moved to `docs/history/handover-cloud-archive.md`, 19 Oct 2026; on 8 Nov, BRANCH-CLEANUP, every DONE item with an entry below or a history file was taken out and unfinished work became `docs/todo.md` rows, listed in that PR): **Flake (25 Nov):** main run 45574813288 on 8840795 (#906) red only in Content verifiers 26: unit-converter t4-003 (?level=level4, 'e': False); failed jobs rerun once, attempt 2 GREEN. **Flake (14 Nov):** main run 43590939932 on 6f37c69 (#760) red only in Answer lock L7: trig-identity-duel, `Page.goto: Timeout 20000ms exceeded` loading the page from the runner's own server (the merge touched no game, shared asset or checker; the job passed on the PR head); failed jobs rerun once, attempt 2 GREEN. **Flake (5 Nov):** main run 42049027958 on e32608f (#668) red only in Content verifiers 53: the Playwright image pull from mcr.microsoft.com timed out three times, no test ran; failed jobs rerun once (attempt 2). **take-a-walk's random phone-fit reds (375x667 Aa, 320x568 normal) are fixed by TAKE-A-WALK-SEED** (no seed reads the clock; the Gate's clock-seed scan); its layout is todo row TAKE-A-WALK-PHONE-LAYOUT. **Parked (Jon, 3 Nov, Amendment 1 above): every older item in this queue; start none of them.** **Unfinished work, as `docs/todo.md` rows:** WHOSE-SIDE-LISTING (the subtitle, Jon 6 Nov), FOLD-COMPONENTS, KEYPAD-FRACTION, HOW-MANY-PARTS-FRACTION (the FRACTION-STACK follow-up), SIX-PS-LOOK-REDS, PRIME-SPRINT-LOOK-REDS, ESTIMATION-GOLF-ART, HIGHER-POWER-PHONE, SCREENING-ROOM-PANELS and ANSWER-CONTROL-TALL-INPUT (§3); GATE-STEP-4, GATE-STEP-6, PHONE-FIT-DRIVER-RULINGS, SIX-PS-PHONE-FIT, MODE-DIMENSION and START-SCREEN-RULE (§4); BURST-CLEANUP (§7). **burst.js (Jon, 25 Oct):** Do NOT remove `burst.js` or its hooks (a cleanup contract after launch). **Standing rulings from SWEEP-1 (Jon, 13 Oct; the block moved to the archive 4 Nov, copied here unchanged):** **SR-32 (recorded in canon §0.3, 9 Nov) (Jon, 13 Oct; the home lane records it in canon): a CRITICAL level whose fix a standing ruling decides is fixed the same day in its own PR, no unlist, reported to Jon after; stop and ask only for a new stem, context or convention, or if it cannot merge the same day.** **From now on (Jon, 13 Oct):** a verifier that does not check worked steps or hints is a finding; report every typed answer that can be negative behind inputmode="decimal" (so far: log-laws, suvat; listed in the report's batch 6). **Jon, 13 Oct, from now:** an 'Estimate' stem states a method (SR-12) or says 'use the model to estimate' (brief checks g, h).

**Live pointers (kept out of dated entries, Jon 2 Nov; the first four from the 27 Oct entry):**
- **Step 4:** `docs/todo.md` row GATE-STEP-4 (§4).
- **Step 6:** `docs/todo.md` row GATE-STEP-6 (§4).
- **Queue after the freeze:** `docs/todo.md` rows FOLD-COMPONENTS and KEYPAD-FRACTION (§3); measure-phone-fit on `wait_settled` is in GATE-STEP-4 (§4).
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

## 2026-12-03 (cloud): KEYPAD-FRACTION (the shared keypad's opt-in "/" key, {keys: {fraction: true}}, with its check and plants; `docs/handover/contracts/2026-12-03-keypad-fraction.md`)

Claude Code (cloud), branch `claude/serene-maxwell-3to49d` from main 3210370. Small tier (merge on green).
- **Close-out, Y-SO-STEEP-STEPS:** [#981](https://github.com/OrthogonalMaffs/maffsgames/pull/981) squash-merged as 4cc6e37 by merge-pr.py: "MERGED #981 (squash, 4cc6e37). main head 4cc6e37. Judged: run 47083139757", its last line "main 4cc6e37 run 47107686149: GREEN" (both the contract's quotations). Read by `gh api` this session, main on 4cc6e37: check-site 47107686149, phone-fit-full 47107686148 and pages 47107683985, each completed, success, on its first attempt. Its contract moved to `docs/history/contracts/`.
- **Next:** the key in `schools/assets/keypad.js`, its check in `scripts/check-keypad.py`, the phone figures, the todo row, then the Gate and merge-pr.py.

## 2026-12-03 (cloud): Y-SO-STEEP-STEPS (Y So Steep?'s multi-step questions never show a step not yet asked: the working stops at the step just marked and the graph builds step by step; `docs/handover/contracts/2026-12-03-y-so-steep-steps.md`)

Claude Code (cloud), branch `claude/trusting-bohr-8efxl4` from main 9aa57f4. Medium tier (merge on green); the game stays unlisted.
- **Close-out, CORRECT-OPENER:** [#980](https://github.com/OrthogonalMaffs/maffsgames/pull/980) squash-merged as d03c42c by merge-pr.py: "MERGED #980 (squash, d03c42c). main head d03c42c. Judged: run 47060741519", its last line "main d03c42c run 47083139757: GREEN" (both the contract's quotations). Read by `gh api` this session, main on d03c42c: check-site 47083139757, phone-fit-full 47083139735 and pages 47083137149, each completed, success, on its first attempt. Its contract moved to `docs/history/contracts/`.
- **Changed:** `games/y-so-steep/index.html`: after any marked step of a multi-step item, right or wrong, the worked lines up to that step only (all after the last) and `drawFigure(done)`, the picture of what the steps so far have established: the given points (and Stage 6's given line) before the first answer, the triangle from the gradient step (between Stage 4's two points; on Stage 6's given line), the intercept from the c step, the correct line only after the last. Given points solid; the window fitted to the marks on screen; caption "Each step you answer adds to the picture." until the last step is marked. `fitLabels()` chooses every label's place from how it comes out on screen (plot.js unchanged), again on resize and when a font arrives. `scripts/verify-y-so-steep.py`: `check_figure` holds every step to exactly its marks and to nothing of a later step, after a right and a wrong answer, with no label over another or over an axis number; Aa added at 1366 and 1920; a unit that plays every bank item through at 375 x 667 Aa; six new plants (19 in all), planted through plant_common.py.
- **Measured:** the (−3, −14), (−1, −4) item's window after its last step is x −13.3 to 12.1, y −16.3 to 3.3 (was x −20 to 20). Every item of the five shipped banks, every step, at 320, 375, 390, 1280, 1366 and 1920 px wide, normal and Aa at four of them: no label over another, no finding. Triangles started one lattice point further along (a leg would lie on an axis): 8 of 48 in Stage 1, 6 in Stage 5, 10 in Stage 6.
- **Decided for you:** (1) below 1100 px no picture shows while a step is asked (as the empty grid was hidden): it shows under the words after each marked step. (2) On a large screen the picture built so far stays while the next step is asked; the earlier step's worked line does not (asking clears the feedback, as on main). (3) Labels keep clear of the correct line from the first step, drawn or not, so none moves when it is drawn. (4) Stage 6's triangle after its gradient step is not moved off an axis (the contract fixes its start): 11 of 48 have a leg on one. (5) The verifier's plants moved onto plant_common.py (docs/rules/scripts.md: when next edited).
- **For Jon and Project Claude:** on a phone, after a wrong step nothing of that step's correct value is on screen while the next step is asked (a one-line "So far: m = 5" above the boxes would fix it; not built: not in the contract, and the fold is tight). Stage 6's triangle is about 20 px on a phone (one unit in a window that must hold both lines). On main, "(−1, −4)" does sit on the y-axis's −5 and plot.js hides that number; in Jon's screenshot both showed, which fits a label measured before its font arrived (plot.js places labels again only on a resize: for the home lane to look at). Phone fit: Aa measured the same as main (asking 299/528, 281/627, 281/804); normal mode cannot be measured in this container (the tool stops at its footer check at 810 px on three other pages, on main too): the PR's own job is the measure.
- **Local checks:** verify-y-so-steep.py PASS (407 s; 19 plants caught); check-right-opener, check-theme, check-large-screen (Chromium), check-answer-lock (this game), ci-groups --check, check-context-size PASS.
- **Next:** the Gate, then merge-pr.py; the merge is recorded by the lane's next task (close-out rule).

## 2026-12-03 (cloud): CORRECT-OPENER (every game's right-answer feedback opens with "Correct.", never "Yes."; a site check, `scripts/check-right-opener.py`, keeps it so; `docs/handover/contracts/2026-12-03-correct-opener.md`)

Claude Code (cloud), branch `claude/affectionate-lamport-sx0o0t` from main 35c87ef. Small tier (merge on green).
- **Close-out, PLAN-MAP-ONCE:** [#979](https://github.com/OrthogonalMaffs/maffsgames/pull/979) squash-merged as c229dea by merge-pr.py: "MERGED #979 (squash, c229dea). main head c229dea. Judged: run 47055616118", its last line "main c229dea run 47060741519: GREEN" (both read from that session's merge log). Read by `gh api` this session, main on c229dea: check-site 47060741519, phone-fit-full 47060741694 and pages 47060739435, each success on its first attempt. Its contract moved to `docs/history/contracts/`.
- **Changed:** the right-answer line of as-you-can-see, hc-factor, its-on-sale, possibly-maybe, who-ate-all-the-pies and y-so-steep opens "Correct." (the rest of each line unchanged; three page comments reworded to match). The five verifiers that pinned "Yes." assert "Correct." (verify-feedback-teaches, -charts, -money-pies, verify-its-on-sale, verify-y-so-steep), each with a new plant that puts "Yes." back (two in money-pies, one a page). `scripts/check-right-opener.py`: no text on any games/*/index.html opens with "Yes." (an element's text or a string); ALLOW holds prime-or-composite's hint; registered in `.github/workflows/check-site.yml`, Site-wide checks.
- **Decided for you:** (1) hc-factor has no verifier that reads the opener, and none was given one (no assertion added): the site check holds it. (2) The check fails any text opening "Yes." on a game page, not only text beside `fb-line`/`fb done`, because an opener kept in a string of its own cannot be traced; anything else goes on ALLOW with its reason. (3) The three feedback verifiers' CI labels said "shows Yes"; they now say "shows Correct", so those lines are untimed until main's next run (estimated, never failed). (4) It's on Sale!'s RIGHT list has Jon's line "Correct. Don't tell the wife, she thinks I'm good at this.", so that one answer reads "Correct." twice; left as it is (his line).
- **Local checks:** the five verifiers PASS, each new plant caught; `check-right-opener.py` PASS on the branch, 6 faults on main's pages, `--selftest` PASS; `ci-groups.py --check` PASS.
- **Next:** the Gate, then merge-pr.py; the merge is recorded by the lane's next task (close-out rule).

