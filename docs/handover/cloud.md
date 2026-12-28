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

## 2026-12-28 (cloud): PLOT-SCALE, graphs with a real scale

Merged: #1309 (ANALYTICS-FIELDS batch 8), squash 2b604b6, by merge-pr.py, 28 Dec; main run 52205244830.

PLOT-SCALE built (Shared: plot.js takes `grid: [gx, gy]`; contract in docs/handover/contracts/): 51 new items in stages 3 and 4, today's 532 and their ids unchanged; Y So Steep and d by dx draw identically (nine plotter cases compared with main). A tall graph no longer cuts off its up-axis letter. LIGHT-RECHECK closed by Project Claude on its stop condition (decisions.md, 28 Dec 02:30), taken out of next.md; still asked of cloud when free: what check-question-id, test-offline-routes, check-ugh-stats, merge-pr's selftest and check-context-size really open. The first Gate run failed on three things, fixed: the verifier's wrong read-off, a 9.8 used as an order number, and the 6 P's generator fetching KaTeX from the CDN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-28 (cloud): OVERNIGHT run (scheduled, 00:41)

Agent Claude Code (cloud, scheduled overnight session); worktrees removed by end-task.py; no branch left open.
Merged: #1308 (EXIT-CONTROL batch 22: boolean-blitz, truth-will-set-you-free), squash 337d0e9, by merge-pr.py, 28 Dec; main run 52209597800 GREEN (phone-fit-full 52209597942 green).
Stopped once and resumed: both pages' back links were `<a class="home-btn">`, which canon §7.5.8 did not allow editing, so I asked in decisions.md (EXIT-CONTROL-HOME-BTN, 00:50) and built the branch meanwhile; Project Claude answered yes at 01:20. Both links now carry `back-link`; canon §7.5.8 names them; the class is closed (no page lacks `a.back-link`). check-site-nav.py's self-test planted on boolean-blitz as the one page without one, so its plant now removes the class itself (fixed in the PR).
Not taken: SCREEN-READER (#1304, the daytime session's batch, held the warn list until it merged at about 01:20; after #1308 there was too little time left for a batch through the Gate queue; the 03:41 run is directed to it, pages needing no announcer until announce.js, #1305, merges). EXIT-CONTROL has nothing more a night run can build (angle-ace and scale-factor-scaling are check fixtures; expected-damage and given-that wait for a header design; the rest are unlisted). LIGHT-RECHECK and PLOT-SCALE are Shared.
Record: agent Claude Code; wall 2:15; review cycles 1; amendments 0; usage n/a.


## 2026-12-28 (cloud): ANALYTICS-FIELDS batch 8, fermi-lab and higher-power

Merged: #1304 (SCREEN-READER batch 6), squash 109d3b4, by merge-pr.py, 28 Dec; main run 52200574193 GREEN.

Fermi Lab's `game_completed` sends `questions_correct` (rated within a factor of 5) in place of the field the Sheet dropped; Higher Power's Higher or Lower sends `questions_answered` and `questions_correct`. Only Gantt is still owed. Both events played in a browser. PLOT-SCALE (Shared) is built and not pushed, next on this branch.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-28 (cloud): SCREEN-READER batch 6, three pages

Merged: #1302 (CHECKOUT-STALL), squash 3fd05ef, by merge-pr.py, 28 Dec, approved by Project Claude; main run 52190068999 GREEN.

split-it, proof-builder, fraction-equivalence: cards and sorter lines are native buttons, Split It's boxes named and its fraction on the shared MaffsFractionInput, marks announced; warn list 50 to 47. Four more pages were in the PR and came out by Project Claude's SR-ANNOUNCE ruling (no new inline announcer; they return loading home's announce.js). Proof Builder declares `start` in its lock hint, and check-site.py's menu step now leaves level controls out of its groups (its locked card is disabled, which had made a tie with the level row). Keyboard drive and screenshots match main. Not heard with a real screen reader. Built and not pushed: ANALYTICS-FIELDS batch 8 and PLOT-SCALE (Shared), in that order.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): CHECKOUT-STALL, merge-pr.py re-runs a checkout that hung

Merged: #1301 (SCREEN-READER batch 5), squash 6d385f3, by merge-pr.py, 27 Dec; main run 52176687809 GREEN.

scripts/merge-pr.py treats a cancelled actions/checkout step as a start-up failure and re-runs it once, as it does an image pull; a checkout that failed any other way still stops. Selftest passes with its planted faults; the real hung run 52152755336 read back as a re-run. The AGENTS.md line naming start-up steps (home's) does not mention checkout yet.

## 2026-12-27 (cloud): SCREEN-READER batch 5, complex-converter, higher-power
Cards are native buttons, results announced, maths named by math-names.js; warn list 52 to 50. Not heard with a real screen reader.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): MATH-NAMES, controls holding maths get a spoken name (Shared; contract in docs/history/contracts/)
schools/assets/math-names.js writes an aria-label from KaTeX's MathML; all 89 pages that load KaTeX load it, and check-screen-reader.py (b) requires that. scripts/check-math-names.py: 67 readings, 11 controls, 6 plants. Project Claude stopped 66c50f36 (thousands, recurring digits, evaluation limits read wrongly); all three fixed by one number reader and a limits test, and a sweep confirms every number in 7,750 bank strings is spoken as written. For approval: readings beyond the brief (matrices, vectors, sums, integrals, subscripts, "the fraction" opening a compound one, "and" in a mixed number). Not heard with a real screen reader; the sweep reached maths controls on 22 of the 89 pages. Merged: #1298, squash ac5301a, by merge-pr.py, 27 Dec, approved by Project Claude at 0848efc6; main run 52171243731 GREEN.
Record: agent Claude Code; wall n/a; review cycles 1; amendments 0; usage n/a.

## 2026-12-27 (cloud): SCREEN-READER batch 4, shape-shifter, probability-paradox, maths-court, expected-damage, prisoners-dilemma
Cards are native buttons, results announced; warn list 57 to 52. complex-converter and higher-power held back: Chromium names a button holding only KaTeX as empty, and #1293 did that to test-the-claim's dropdown. Question in decisions.md. Not yet heard with a real screen reader.
Merged: #1296, squash deb72bb, by merge-pr.py, 27 Dec; main run 52153688724 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): APPROVAL-CARRY, an approval carries over a merge of main (Shared tier; contract in docs/history/contracts/)
merge-pr.py `approval_carries()`, one condition beyond the brief (main must not have changed the PR's files). #1291's real pair carries; #1287's does not (its c359b8c6 is the lane's own commit), for Project Claude to rule on: not widened. Merged: #1295, squash 6f8168c, by merge-pr.py, 27 Dec, approved by Project Claude; main run 52146370977 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): SCREEN-READER batch 3, factor-race, percentage-flip, better-value, spot-the-error, truth-will-set-you-free, negative-number-line, equation-builder
Click-only controls are buttons (inline phrases and draggable tiles stay as elements with a button role), marking announced. Warn list 64 to 57. Two gaps in check-screen-reader.py are in the todo row. Not yet heard with a real screen reader.
Merged: #1294, squash 32b906a, by merge-pr.py, 27 Dec; main run 52139775468 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): SCREEN-READER batch 2, suvat, trig-wars, factor-theorem, quadratic-factoriser, test-the-claim
Answer boxes named, marking announced, click-only spans and divs made native buttons; verify-test-the-claim.py's plant anchor follows the named box. Warn list 69 to 64. Not yet heard with a real screen reader.
Merged: #1293, squash 212b945, by merge-pr.py, 27 Dec; main run 52129273044 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): EXIT-CONTROL 21st batch, probability-pioneer, complex-converter, higher-power (PR #1292)
higher-power's bars are `.hp-hud` (the shared script fills only the first `.hud`, so Pairs had no button); complex-converter's top row is 8px taller. todo IN-PLAY-EXIT-GAP 14 to 7 over today. Merged: #1292, squash 299c0bf, by merge-pr.py, 27 Dec; main run 52119136589 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): MERGE-GUARD-NIGHT (Shared tier; contract in docs/history/contracts/)
merge-pr.py's check_main() judges main's newest merge by its push run (a manual run only when there is none); check_nightly() also reads that merge's manual runs directly, because the filtered listing lags and a red one there would otherwise pass. Merged: #1290, squash 869bbd5, by merge-pr.py, 27 Dec, approved by Project Claude; main run 52114276545 GREEN. Next: EXIT-CONTROL batch 21 (probability-pioneer, complex-converter, higher-power), built and tested in a worktree, pushed once this branch is free.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): SCREEN-READER batch 1, seven games (Small tier; rides in PR #1288 because this session may push one branch)
fermi-lab, estimation-golf, tax-theft, chart-interrogator, growth-and-decay, component-crusher, stat-attack off the warn list (76 to 69). Each driven in Chromium: the marking text is announced. verify-component-crusher.py's plant anchor follows the named box.
Merged: #1288, squash e0b3601, by merge-pr.py, 27 Dec; main run 52100054673 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-27 (cloud): EXIT-CONTROL 20th batch, distinctly-average, split-it, suvat, trig-worms (PR #1288, with its claim; branch claude/fervent-babbage-hr203i)
split-it's `.hud` is now `.split-hud` (in the HUD the two buttons made four labels overlap at 320px in Aa). trig-worms' shot steps on `MaffsLock.timer`, so an exit cancels it. suvat's practice round no longer also logs as abandoned. /updates/ lines added for this batch and batches 15, 16, 18, 19. todo 14 to 10.
Merged: #1288, squash e0b3601, by merge-pr.py, 27 Dec; main run 52100054673 GREEN.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

