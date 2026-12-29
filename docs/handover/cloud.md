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

## 2026-12-29 (cloud): OVERNIGHT run (scheduled, 00:41), FEEDBACK-TEACHES batches 1 and 2

Agent Claude Code (cloud, scheduled overnight session). OVERNIGHT item 1, FEEDBACK-TEACHES (SR-36), in rank order from the survey.
Merged by merge-pr.py:
- #1336 (batch 1: factor-race, like-terms-collector, negative-number-line), squash 350a87b; main run 52429625718 GREEN. Also fixed in it: check-resit-fixes.py read NNL's mark from the bar's class, not its whole text.
- #1339 (batch 2: free-daily-pizza, four-quadrant-explorer, sequence-solver, circle-theorem-spotter): this PR; its merge and main run are the next cloud task's close-out.
Every right answer in these seven games now waits for Next (600 ms floor), as canon 7.6 asks of a right answer that shows something new; each verifier recomputes the new lines on every item, right and wrong, with plants.
Stopped, decisions.md 29 Dec 2026: split-it (its retry loop: working on screen gives the retry away, dropping the retry changes the score) and six-sevens-bruv (a Next on every right answer conflicts with the page's keypad note of 30 Sep 2026). Both wait for a ruling; next.md's item says so.
Found, not changed: check-burst for circle-theorem-spotter fails locally on main as well (no bar after answer 5); CI is the authority.
Next for the item: unit-converter, tax-theft, percentage-flip, seven-bridges.
Record: agent Claude Code; wall 2:50; review cycles 0; amendments 0; usage n/a.

## 2026-12-29 (cloud): TASK STAT-ATTACK-GCSE closed; SCREEN-READER batch 11

- STAT-ATTACK-GCSE: Merged: #1333, squash b0a36ae, by merge-pr.py, 29 Dec 2026; main run on b0a36ae pending when this was written.
- SCREEN-READER batch 11: the four Core Maths papers, Truth Buster and Wrong on the Internet announce marks. Sequence Solver is left out: the overnight run's FEEDBACK-TEACHES batch 2 has it open.
- Next: CLOUD-RULED (EXPECTATION-EXACT built in its own branch). The overnight run holds FEEDBACK-TEACHES.

## 2026-12-28 (cloud): STAT-ATTACK-GCSE, the GCSE level stops at the estimated mean

STAT-ATTACK-40 is finished. Merged: #1330, squash 1bdf40a, by merge-pr.py, 28 Dec 2026.

GCSE is five steps from one step list per level; Core and Level 4 are unchanged. The verifier walks all 120 tables through
the real flow. Rows added: STAT-ATTACK-TABLE-320, and CHECK-BANKS-WAIT for home.
Next: SCREEN-READER batch 11 (commit 0ebc9a9cb on local/sr-announce-1), then CLOUD-RULED and FEEDBACK-TEACHES.

## 2026-12-28 (cloud): STAT-ATTACK-40, 40 tables at each of GCSE, Core and Level 4

ESTIMATION-GOLF-40 is finished. PR 2 merged: #1329, squash 8d6236f, by merge-pr.py, 28 Dec 2026 (it re-ran one job that
died in checkout).

84 tables inserted by script from the queue's bank; verifier floors (40 a level, differing modal/median classes, 320 px);
tighter cell padding below 360 px. A 320 px note is in decisions.md.
Next: STAT-ATTACK-GCSE; SCREEN-READER batch 11 (commit 0ebc9a9cb on local/sr-announce-1).

## 2026-12-28 (cloud): ESTIMATION-GOLF-40 PR 2, 40 estimates each at Starter, Foundation and GCSE

PR 1 merged: #1327, squash e9a937f, by merge-pr.py, 28 Dec 2026; main run 52360665223 GREEN (merge-pr.py re-ran one job that
died in checkout). Main's run 52354803385 on 11143c0 (#1326) was cancelled in a slow checkout; this lane re-ran it once
(NIGHT-FLAKE), green.

PR 2: the 82 items copied by script from the queue's bank; the verifier recomputes each new key; check-gravity classifies the
two 9.8s that are not g; the result's error and strokes now follow Next on a small phone, and the fairway is shorter there.
Next: SCREEN-READER batch 11 (commit 0ebc9a9cb on local/sr-announce-1), then STAT-ATTACK-40.

## 2026-12-28 (cloud): ESTIMATION-GOLF-40 PR 1, a reason after every swing

Merged: #1323 (SCREEN-READER batch 10), squash 5379852, by merge-pr.py, 28 Dec; main run 52343164618 GREEN.

Eight general-knowledge Starter questions swapped, 48 reasons added, shown after every swing; the verifier checks each method and plants three faults. Fold as Project Claude ruled, 15:30: every size is at or better than before; what is still below is todo GOLF-FOLD-REST. SCREEN-READER batch 11 is committed on local/sr-announce-1 (commit 0ebc9a9cb) and goes next.
Done at merge; next: batch 11, then ESTIMATION-GOLF-40 PR 2.
Record: agent Claude Code; wall n/a; review cycles 1; amendments 0; usage n/a.

## 2026-12-28 (cloud): SCREEN-READER batch 10, eight pages announce their marks

Merged: #1317 (TEST-ASSETS-CDN-GAP), squash 54ca2d1, by merge-pr.py, 28 Dec, approved by Project Claude; main run 52319979609 GREEN; contract moved to docs/history/contracts/.

decimal-detective, think-of-a-number, formula-plug-in, four-quadrant-explorer, new-shapes, prime-or-composite, unit-converter and proportion-blaster call MaffsSay (announce.js, #1305), each driven in Chromium and the announcement read; 27 pages left on the warn list. decisions.md has the Estimation Golf fold question and a flake log; todo row 57 is new. ESTIMATION-GOLF-40 PR 1 is built and committed on local/golf-why, not pushed until that ruling.
Done at merge; next: ESTIMATION-GOLF-40 on its ruling, else SCREEN-READER.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-28 (cloud): TEST-ASSETS-CDN-GAP, no check depends on the KaTeX CDN (Shared)

Merged: #1313 (LIGHT-RECHECK question 4 report), squash e1acd13, by merge-pr.py, 28 Dec; main run 52228877195 GREEN.

The pin now sits in bank_common and applies on import: every new browser context answers cdn.jsdelivr.net from scripts/fonts/, and Chromium is started unable to resolve that host, so a route that passes a CDN request on fails on every run (through an HTTP proxy the proxy resolves it instead; CI has none). 33 scripts gained the import; test-offline-routes.py refuses one without it and plants both faults. Checked with the CDN blocked: check-teacher-invite.py exit 0 (exit 1 on unchanged main, the #1313 failures), extract-banks.py 0 parse errors. The rest is the Gate's to show.
Done at merge; next: SCREEN-READER, pages that need no announcer until #1305.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-28 (cloud): OVERNIGHT run (scheduled, 03:41)

Agent Claude Code (cloud, scheduled overnight session); batch 7 and 8 worktrees removed by end-task.py; batch 9's is removed after its main run.
Merged, each by merge-pr.py, 28 Dec:
- #1312 (SCREEN-READER batch 7: seven-bridges, expectation-station, differentiation-duel, integration-duel, index-laws; constructions-lab partly), squash 4179c2c; main run 52223567358 GREEN.
- #1314 (batch 8: modular-battle, trig-worms, distinctly-average, graph-transformer), squash 196d4e6; main run 52226394630 GREEN.
- #1315 (batch 9: prime-factorisation, like-terms-collector, probability-pioneer), squash 3269080; main run 52231630757 in progress at writing.
Warn list 47 to 35. Seven Bridges' vertices and Expectation Station's cells, slots and cards work from the keyboard; the others' existing feedback elements are polite live regions (a display:none panel sits in an always-rendered wrapper). verify-expectation-station.py's two Stage 2 plant anchors carry the new slot.tabIndex line. Each page driven by keyboard and its live text read back; start screens pixel-identical to main. No listening test.
Not done, and why: constructions-lab stays listed for (a), reason rewritten: its canvas writes no text to announce, and the construction still needs a pointer. new-shapes waits for announce.js: a wrapper would break its short-screen `display:contents` layout. The other 33 pages mark only through classes, so they need announce.js (#1305, home); bearing-blitz, equatle and gradient-hunter would pass rule (a) without being playable by keyboard (canvas aiming, colour tiles, canvas points), so I left them. Nothing stopped; no decisions.md entry. EXIT-CONTROL had nothing a night run can build.
Record: agent Claude Code; wall 2:05; review cycles 0; amendments 0; usage n/a.

## 2026-12-28 (cloud): LIGHT-RECHECK question 4, what the blocking checks open

Merged: #1310 (PLOT-SCALE), squash df76f87, by merge-pr.py, 28 Dec, approved by Project Claude; main run 52220390922 GREEN.

Traced and written up in decisions.md: narrowing the ci-deps map would free 2 of 56 stale pairs, so no map change is proposed. Nothing else of cloud's is waiting on a PR.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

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


