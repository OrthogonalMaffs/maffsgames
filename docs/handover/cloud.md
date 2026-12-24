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

**Queue** (finished contracts moved to `docs/history/handover-cloud-archive.md`, 19 Oct 2026; on 8 Nov, BRANCH-CLEANUP, every DONE item with an entry below or a history file was taken out and unfinished work became `docs/todo.md` rows, listed in that PR): **Flake (10 Dec, 277d3df):** main run 48621957010 on 277d3df (#1032) ended cancelled: nine jobs cancelled at the 16-minute job limit (Content verifiers 83, 96, 138, 140, 147, 166, 173 in "Initialize containers", the container image pull; Content verifiers 144 after a pull of nearly all its time, cancelled in its first check; Answer lock L3 in checkout), no test failed, and the Gate job red on them; failed jobs rerun once, attempt 2 GREEN. **Flake (10 Dec):** #1029's Gate, check-site 48579297085 on ae9202f, red only in Content verifiers 55: Just Pythag It, Bruv, part 3 of 3, "the figure is 602px wide, the SVG 602px, its viewBox 654" (the PR changed neither that game nor its verifier); failed jobs rerun once, attempt 2 GREEN. **Flake (25 Nov):** main run 45574813288 on 8840795 (#906) red only in Content verifiers 26: unit-converter t4-003 (?level=level4, 'e': False); failed jobs rerun once, attempt 2 GREEN. **Flake (14 Nov):** main run 43590939932 on 6f37c69 (#760) red only in Answer lock L7: trig-identity-duel, `Page.goto: Timeout 20000ms exceeded` loading the page from the runner's own server (the merge touched no game, shared asset or checker; the job passed on the PR head); failed jobs rerun once, attempt 2 GREEN. **Flake (5 Nov):** main run 42049027958 on e32608f (#668) red only in Content verifiers 53: the Playwright image pull from mcr.microsoft.com timed out three times, no test ran; failed jobs rerun once (attempt 2). **take-a-walk's random phone-fit reds (375x667 Aa, 320x568 normal) are fixed by TAKE-A-WALK-SEED** (no seed reads the clock; the Gate's clock-seed scan); its layout is todo row TAKE-A-WALK-PHONE-LAYOUT. **Parked (Jon, 3 Nov, Amendment 1 above): every older item in this queue; start none of them.** **Unfinished work, as `docs/todo.md` rows:** WHOSE-SIDE-LISTING (the subtitle, Jon 6 Nov), FOLD-COMPONENTS, HOW-MANY-PARTS-FRACTION (the FRACTION-STACK follow-up), SIX-PS-LOOK-REDS, PRIME-SPRINT-LOOK-REDS, ESTIMATION-GOLF-ART, HIGHER-POWER-PHONE, SCREENING-ROOM-PANELS and ANSWER-CONTROL-TALL-INPUT (§3); GATE-STEP-4, GATE-STEP-6, PHONE-FIT-DRIVER-RULINGS, SIX-PS-PHONE-FIT, MODE-DIMENSION and START-SCREEN-RULE (§4); BURST-CLEANUP (§7). **burst.js (Jon, 25 Oct):** Do NOT remove `burst.js` or its hooks (a cleanup contract after launch). **Standing rulings from SWEEP-1 (Jon, 13 Oct; the block moved to the archive 4 Nov, copied here unchanged):** **SR-32 (recorded in canon §0.3, 9 Nov) (Jon, 13 Oct; the home lane records it in canon): a CRITICAL level whose fix a standing ruling decides is fixed the same day in its own PR, no unlist, reported to Jon after; stop and ask only for a new stem, context or convention, or if it cannot merge the same day.** **From now on (Jon, 13 Oct):** a verifier that does not check worked steps or hints is a finding; report every typed answer that can be negative behind inputmode="decimal" (so far: log-laws, suvat; listed in the report's batch 6). **Jon, 13 Oct, from now:** an 'Estimate' stem states a method (SR-12) or says 'use the model to estimate' (brief checks g, h).

**Queue, LANE-FLOW:** Read docs/queue/next.md and decisions.md at the start of every task (LANE-FLOW trial, 14 Dec 2026).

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

## 2026-12-24 (cloud): phone-fit report restored; a duplicate EXIT-CONTROL batch abandoned (Small tier, docs only; branch claude/phone-fit-report-restore; worktree /root/mg-pfr)
Two things. (1) **My mistake:** `scripts/measure-phone-fit.py --only` rewrites `docs/phone-fit-report.md` by default, and my `git add -A` committed that partial report in #1253 and #1255 (it is not read by any checker: `NOT_CHECKER_DEPS` in scripts/ci-deps.py; the file was already a stale one-game snapshot from 14 Dec, so nothing real was lost). This PR puts it back to that snapshot; from now on I pass `--out` to the scratchpad. Worth a line in `docs/rules/scripts.md` (home's): a verifier that rewrites a tracked file by default invites this. (2) **A duplicate batch:** I built truth-buster, maths-court, spot-the-muppet, terrible-advice and wrong-on-the-internet (the nine-page `#gameHeader` shape) and found on merging main that another session had merged exactly those five as #1258 (and Seven Bridges and Expectation Station as #1259). I dropped mine unpushed. Same finding from both: in Aa on a phone the header cannot hold Exit game beside Games; mine kept Exit game only and tightened truth-buster's and spot-the-muppet's headers, theirs is in the pages now. Two sessions are taking this queue item one after the other; Jon, if that is not intended, one of them should stand down. todo IN-PLAY-EXIT-GAP says 29 games.
CLOSE-OUTS: #1255 EXIT-CONTROL twelfth batch merged 68f984f (squash; main run 51493368836 GREEN).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-24 (cloud): OVERNIGHT run (scheduled 03:41 UK; worktrees /root/mg-aac, /root/mg-exit14, /root/mg-exit15)
Merged: #1257 AA-COMPACT (better-value and expected-damage fit Aa at 375x667 after a wrong answer; both "375x667 next" entries off; the AA-PHONE-FOLD-ADOPT todo row now owes only option B), merge-pr.py, cf15694; main check-site 51508306103 and phone-fit-full 51508306016 GREEN. One review cycle: CI measured better-value at 634 against the first push's local 613 (CI renders OpenDyslexic about 20 px taller), so the spacing was trimmed further (local 594). #1258 EXIT-CONTROL thirteenth batch (spot-the-muppet, terrible-advice, wrong-on-the-internet, maths-court, truth-buster), merge-pr.py, 08c60fc; main check-site 51514036324 and phone-fit-full 51514036339 GREEN. The fourteenth batch (seven-bridges, expectation-station) is this entry's PR, merged by this run with merge-pr.py --watch; its close-out rides on the next cloud task.
Not taken: ANALYTICS-FIELDS (its three games, fermi-lab, higher-power and glorious-gantt, wait on rulings) and QUESTION-ID-BUILD (the three sites left have no question to name; the todo row asks for a ruling), as the 00:41 run found. EXIT-CONTROL left after batch 14: the 29 games remaining each have their own in-play structure (a `#game` screen, a display-styled screen such as four-quadrant-explorer's, several stage screens such as probability-pioneer's, or no header at all), so each later batch needs its own look; given-that and expected-damage need their own header design (todo row).
For Project Claude: the OVERNIGHT order now holds only EXIT-CONTROL that a night run can take.
Record: agent Claude Code; wall 2:25 (03:41 to 06:06 UK, to this PR's push); review cycles 1; amendments 0; usage n/a.

## 2026-12-24 (cloud): EXIT-CONTROL fourteenth batch (Small tier; branch claude/exit-control-15; worktree /root/mg-exit15; overnight run 03:41, OVERNIGHT item 1)
Root cause: these two give no in-play route back to their own start (todo IN-PLAY-EXIT-GAP). Class check: the same template as batch 13 (`#gameHeader` shown in play, `#gameScreen` with no `.hud`), so the same shared control and header rule unchanged. `exitGame()`: MaffsLock.newSession(), then seven-bridges as its Play Again from the game screen, expectation-station its worked-example overlay closed and `resetToStart()`. Headers in play shorter at every phone size (seven-bridges Aa 96, was 136; expectation-station Aa 100-107, was 137-144). Exit test at 320, 375, 390 and 1366, normal and Aa: 0 failures of 16. Phone fit (pinned local browser, "matches"): no new failure, no stale entry, in Aa, normal and laptop. check-site-nav, check-asset-styles, check-theme, check-large-screen --static, apply-start-art --check, verify-seven-bridges and verify-expectation-station pass. Left aside: four-quadrant-explorer (its game screen is shown by style, not `.active`, so stage-exit.js would never show the button) and probability-pioneer (three stage screens).
CLOSE-OUTS: #1258 EXIT-CONTROL thirteenth batch merged 08c60fc (squash, merge-pr.py; main check-site 51514036324 GREEN, phone-fit-full 51514036339 GREEN).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-24 (cloud): EXIT-CONTROL thirteenth batch (Small tier; branch claude/exit-control-14; worktree /root/mg-exit14; overnight run 03:41, OVERNIGHT item 1)
Root cause: these five give no in-play route back to their own start (todo IN-PLAY-EXIT-GAP; Jon, 14 Dec). Class check: one shared template (better-value's family: `#gameHeader` shown in play, `#gameScreen` with no `.hud`), so the shared control with `data-game="#gameScreen"` and one identical header rule; stage-exit.js untouched. `exitGame()` per page beside its own return to the start, MaffsLock.newSession() first (it clears MaffsLock timers): spot-the-muppet as its Play Again; terrible-advice through `resetGame()`; wrong-on-the-internet and maths-court through `resetToStart()`; truth-buster also clears its tier card. Leaving is not finishing: nothing is sent. Header in play on a phone: title and divider hidden (equation-builder's rule), so the header is shorter at every phone size (Aa 92-96 px, was 97-112) and none of the five scrolls sideways in Aa any more: their Aa sideways entries are off phone-fit-state.json, with normal-mode spot-the-muppet 375x667 (last option 620/627) and wrong-on-the-internet 390x844 (800/804), which now pass locally (real fonts, footer check skipped: it fails here on three untouched pages, as on main). Exit test at 320, 375, 390 and 1366, normal and Aa: one tap arms, two return to the start, header hidden, no game_completed, no page errors: 0 failures. check-site-nav, check-asset-styles, check-theme, check-large-screen --static, apply-start-art --check and the five verifiers pass.
CLOSE-OUTS: #1257 AA-COMPACT merged cf15694 (squash, merge-pr.py; main check-site 51508306103 GREEN, phone-fit-full 51508306016 GREEN). No contract file (a next.md brief).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

