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

## 2026-12-23 (cloud): OVERNIGHT run (03:41 firing)
Claude Code, primary checkout (no worktree: nothing built). Merged: nothing. Stopped at START step 4: main's newest full run, check-site 51221843428 (5f95c17, nightly dispatch), is still red (Content verifiers 171: `verify-rekenrek.py --selftest`, "plant missed: a nudge that outlives a press"; Content verifiers 12 and Answer lock L3 died in start-up). `merge-pr.py 1233` (dry, no --watch) prints REFUSED for that run, not `needs Jon:`, so AGENTS.md lets no lane re-run it by hand, and no PR can merge until it is green: no OVERNIGHT item was started. #1233 (EXIT-CONTROL sixth batch) is still Gate green on f053d18, waiting. A possible cause, read from the code and not proved, is added to decisions.md's 23 Dec OVERNIGHT entry for home: the nudge-enders check leaves `rk.flash(2, 2, 1)` running, and its timer ends with `set(0, 0)`, which ends the nudge.
Record: agent Claude Code; wall 0:20 to STOP; review cycles 0; amendments 0; usage n/a.

## 2026-12-23 (cloud): OVERNIGHT run (scheduled, 00:41 UK)
Merged: #1232 AA-PHONE-FOLD-ADOPT fourth batch (prime-or-composite, six-sevens-bruv, free-daily-pizza), merge-pr.py, 7f52d60; main check-site 51216732950 and phone-fit-full 51216732791 GREEN. Not merged: #1233 EXIT-CONTROL sixth batch (five games; Gate green on f053d18 after one fix for STALE phone-fit entries). merge-pr.py refused it because main's nightly full run 51221843428 (01:48 UTC) is red: two start-up deaths plus verify-rekenrek.py's "plant missed: a nudge that outlives a press". That run passes locally 6/6 and the code is unchanged since the last green full run; written to decisions.md (23 Dec) for Jon or home; no hand rerun (AGENTS.md). Skipped: PERCENTAGE-FLIP-ART (art; /updates/ shows it changed on 22 Dec, so it may already be done: Project Claude to take it off the list). Not started: ANALYTICS-FIELDS (left on NOT_YET: trig-wars, which is a clean fix next; fermi-lab and higher-power wait on rulings; glorious-gantt is unlisted), EMAIL-ANSWERS-SPLIT, TEST-ASSETS-LOCAL, QUESTION-ID-BUILD, all because of the red main. Next: when main has a green full run, `merge-pr.py 1233 --watch`, then ANALYTICS-FIELDS (trig-wars: questions_correct = hits, accuracy dropped).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-23 (cloud): EXIT-CONTROL sixth batch (Small tier, five games; branch claude/exit-control-6; overnight run)
Claude Code, worktree ~/mg-exit6. eigenvalue-extractor, eigenvector-engine, force-resolver, matrix-crunch, partial-fractions-duel: the batch-4 wiring (`data-leave="exitGame"`, `exitGame()` = MaffsLock.newSession() then showMenu(), the Aa HUD rule). Root cause and class check as batch 4; no shared file changes; 8 pages of that shape remain (angle-ace and scale-factor-scaling wait on check-site-nav.py's fixtures, curling-friction is unlisted). The first Gate was red only on STALE entries (the lists only shrink). Fix: on a phone the HUD of eigenvector-engine and matrix-crunch keeps one row (`.hud{flex-wrap:nowrap}`, hud-item min-width 42px at 420px and under), so the exit and home links wrap inside their cells instead of making a second row. Off the lists: partial-fractions-duel's Aa entries and its normal 375x667; eigenvector-engine's and matrix-crunch's Aa "375x667 next"; matrix-crunch's laptop "1280x720 next" (measured locally with the footer check bypassed, as it fails here on unrelated pages). Checked in Chromium at 375x667: one exit button, two taps back to the menu, no page errors beyond KaTeX blocked; the five verifiers pass; check-site-nav, check-asset-styles, check-large-screen --static, apply-start-art --check, check-updates-months pass; measure-phone-fit --aa --only: no gate failure (normal mode stops locally at the unrelated footer check, so CI decides). /updates/ line dated 23 Dec.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-23 (cloud): CLOSE-OUTS carried by EXIT-CONTROL sixth batch's first commit
AA-PHONE-FOLD-ADOPT fourth batch (#1232) merged by merge-pr.py as 7f52d60; main's check-site run 51216732950 and phone-fit-full 51216732791 GREEN.

## 2026-12-23 (cloud): AA-PHONE-FOLD-ADOPT, fourth batch (Medium tier, three games; branch claude/aa-fold-adopt-5; overnight run)
Claude Code, worktree ~/mg-aa5. Root cause: in Aa on a 375x667 phone, after a wrong answer, a feedback picture or the page's spacing pushed Next below the fold. Class check: the picture move is fold.css's shared .maffs-fb-pic (adopted, no shared file changed); the spacing is per page, Jon's ruling (1) of 18 Dec ("compact Aa question screens page by page, as Estimation Golf's header"). prime-or-composite: page gap 10 px, number card min-height 150 px, Aa phone only (Next 639 to 583). six-sevens-bruv: the dot array .maffs-fb-pic, #feedback a flex column in Aa on a phone (654 to 590). free-daily-pizza: the pictures .maffs-fb-pic and the in-play title on one line in Aa on a phone (794 to 599). Their page-own short-screen `order:1` lines went (fold.css does it). All three "375x667 next" entries off the list. Probed and left: modular-battle (the picture is the question; one row of options), correlation-or-coincidence (explanation). expected-damage measures STALE locally but main's full run keeps it: left for CI. Checks: measure-phone-fit --aa --only (Playwright pin matches CI); verify-prime-or-composite, verify-six-sevens, verify-free-daily-pizza pass. /updates/ line dated 23 Dec.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-23 (cloud): CLOSE-OUTS carried by AA-PHONE-FOLD-ADOPT fourth batch's first commit
EXIT-CONTROL fifth batch (#1231) merged by merge-pr.py as 3e0c3dd; main's check-site run 51200342029 and phone-fit-full 51200342061 GREEN. NUDGE-PHONE (#1225) is still open, waiting for "#1225 approved".

## 2026-12-22 (cloud): EXIT-CONTROL fifth batch (Small tier, five games; branch claude/exit-control-5)
Claude Code, worktree ~/mg-exit5. formula-forge, formula-unlocked, proportion-blaster, trig-identity-duel, moments-master: the batch-4 wiring (`data-leave="exitGame"`, `exitGame()` = MaffsLock.newSession() then showMenu(), the Aa HUD rule). Root cause and class check as batch 4; no shared file changes. Left out on purpose: scale-factor-scaling (check-site-nav.py's TITLE_GOES fixture), angle-ace and factor-race (its plain-header fixtures; decisions.md, 22 Dec). None is on the large-screen layer. Side effect: moments-master's Aa "375x667 next" entry came off (the exit control moves the back link into the HUD row and frees the 2 px it was over). Checked in Chromium at 320, 375, 390 and 1366, normal and Aa (one exit button, two taps leave, no sideways scroll, no page errors); verifiers for four pass (formula-unlocked's needs esprima: CI); check-site-nav, check-asset-styles, check-large-screen --static, apply-start-art --check pass; measure-phone-fit --aa --only: no gate failure. /updates/ line added (22 Dec; set to the merge date before merge-pr). Close-outs: #1229 (9e3dec8) and #1230 (41e02a5) merged; main's runs 51184721755 and 51192441262 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-22 (cloud): AA-PHONE-FOLD-ADOPT, third batch (Medium tier, one game; branch claude/aa-fold-adopt-4)
Claude Code, worktree ~/mg-aa4. partial-fractions-duel folds its spare options (its 390x844 "next" entry off; 375x667 still over). Tried and not kept: boolean-blitz (Next 914 unchanged: what is above Next is the walkthrough) and curling-friction (936 unchanged: the stone picture and solution). circle-theorem-spotter was read and left: its diagram is the question, not a feedback picture, and spare options alone cannot clear its 169 px, so moving the diagram after Next is option B's question. Close-outs: #1229 (9e3dec8) merged; main's run 51184721755 GREEN. Check: measure-phone-fit --aa --only; verify-partial-fractions-duel passes. /updates/ line added (22 Dec; set to the merge date before merge-pr).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-22 (cloud): AA-PHONE-FOLD-ADOPT, second batch (Medium tier; branch claude/aa-fold-adopt-3)
Claude Code, worktree ~/mg-aa3. Same change as the first batch, one game a commit: differentiation-duel (entry off the list), log-laws (its other options also keep `reveal`; 701 to 641), moments-master (694 to 629), eigenvector-engine (745 to 672), matrix-crunch (765 to 700). The last four keep their entry, with a lower figure: what is left above Next is the HUD, the question card, the matrix or the explanation, which the component's three pieces do not cover (Sequence Solver compacts those with its own CSS; that is per-game design, not adoption, and the same fold.css rule would have to reach them: noted on the todo row). Local checks: measure-phone-fit --aa --only per game; the five verifiers pass. /updates/ line added (22 Dec; set to the merge date before merge-pr).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-22 (cloud): CLOSE-OUTS carried by AA-PHONE-FOLD-ADOPT second batch's first commit
AA-PHONE-FOLD-ADOPT first batch (#1226) merged by merge-pr.py as d2b9eeb; main's run 51161225409 GREEN. EXIT-CONTROL fourth batch (#1227) merged as d7036dd; main's run 51172441530 GREEN. NUDGE-PHONE (#1225) is open, Gate green, waiting for "#1225 approved".

