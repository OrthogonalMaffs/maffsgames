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

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Probability Pioneer (and Spot the Muppet ticked off)

FEEDBACK-TEACHES claim 2027-01-02 02:50: wrong-on-the-internet, equatle, spot-the-muppet, probability-pioneer.

- Probability Pioneer: each Stage 1 label now gives the count ("6 of the 6 faces are below 7"); its verifier holds the count to the item's `p`, with a plant. Stages 2 and 3 already gave reasons.
- Spot the Muppet already passes: the working shows after marking, right or wrong, and Next waits.
- Wrong on the Internet and Equatle: asked in decisions.md, not changed.
- Close-out: #1453 (Tax Theft, Quadratic Factoriser) merged as f5a2a00, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Tax Theft and Quadratic Factoriser

FEEDBACK-TEACHES claim 2027-01-02 00:45: tax-theft, quadratic-factoriser.

Close-out: #1451 (POSSIBLY-DAFT) merged as d17a099, route merge-pr, judged main run 53230521057.

- Tax Theft: a right step shows its sum and waits on Next; a wrong step shows the hint, then the sum without its result, brought on screen. Its verifier recomputes both on all 20 salaries, with a wrong-figure plant.
- Quadratic Factoriser: a right answer in all three levels (and the last guided step) shows its check or working and waits on Next; "1x" is now "x" in its brackets. Its verifier recomputes the line on every pooled item, with three plants.
- #1366 already covered Unit Converter, Percentage Flip and Seven Bridges. Still set aside: trig-wars, standard-form-blitz, its-just-base-60-bruv.
- Noticed, not changed: Tax Theft sends one `question_answered` per try, not one per step (ruling of 13-14 Nov 2026); a wrong guided step in Higher Quadratic Factoriser names no mistake.

## 2027-01-02 (cloud): POSSIBLY-DAFT, sillier questions and more of them in Possibly, Maybe (Medium; unlisted)

Close-out: #1449 (BIGGER-BIT-LOOK) merged as 86e8432, route merge-pr, judged main run 53218625949.

The thirteen questions verbatim (one box: fraction, decimal or %), Pythagoras's three lines after their own questions only, the next-baby event replaced, a pool of at least 40 a stage with no round repeating the last, an unnamed wrong answer told the answer and that question's reason, drawings for dice, coin, card, bag and wheel, and the cage look. The keypad has no % key (shared file; the brief is Medium): a percentage can be typed on a keyboard, and 0 or 0/8 on the pad. `verify-chart-drawings.py` plant anchor updated with the wedge class. Owed: Project Claude plays all five stages.

## 2027-01-01 (cloud): BIGGER-BIT-LOOK, the party table (Medium)

Close-out: #1448 (PROCESS-JAN 4) merged as dbeea08, route merge-pr --await-approval (approved at f0e0bbb).

Gingham, bunting, a napkin for the question and working, and the student's number line iced on a cake (page CSS and inline SVG only; MaffsInequalityLine is unchanged, so no Shared part). Filled end: a cherry with a stalk; not included: a ring of icing. After a marked cake line, right or wrong, the plain exam line is drawn under it. Worked examples and Stages 5 and 6 keep the ordinary line and graph. Aa is plain. Bunting is left off screens 760 px tall or less. Owed: Project Claude plays all six stages.


## 2027-01-01 (cloud): PROCESS-JAN 4, times warn and never turn a run red (Shared: Gate files)

Also fixed: merge-pr.py named the oldest green run it looked at as the one judged (seen on #1446); the decision was right.
Close-out: #1446 (BIGGER-BIT-REPLAY item 6) merged as b19baa7, route merge-pr --await-approval (approved at cf7329b).

ci-groups.py: a line over the per-line limit and a group over budget (past 100% included) warn in --check,
--check-measured, --worst-case and the timings job, which writes the pack and lists them; only the job timeout and the
matrix cap fail; the setup-only exit 2 is gone. Pinned KaTeX and fonts changed upstream warn on every run; whoever sees
the warning adds one ASSET-DRIFT todo row (the workflow writes none). Owed to home: canon §7.8.1 still says these fail.
Close-out: #1442 (PROCESS-JAN 1-3) merged as 6d8299d, route merge-pr --await-approval (approved at 9f2fd50).


## 2027-01-01 (cloud): CHECK-ROOM, the full check set down from 256 jobs to 232 (Shared: Gate files)

Main 6d8299d went red in "CI timings and pack": the pack came to 258 groups, past GitHub's 256. check-large-screen.py was
46% of all check time; its whole sessions at 1366x650 and 390x844, where the layer must do nothing, are gone (the engine
units still hold zoom 1 there on the start screen, a question and Next). Their unit times are pruned from ci-timings.json,
the pack rewritten, and ci-groups.py --check warns from 241 groups. No maths, answer, privacy or details check changed.

## 2027-01-01 (cloud): PROCESS-JAN items 1-3 (Gate files, Shared)

Agent Claude Code; worktree /root/mg-pj, branch local/procjan (pushed as claude/fervent-babbage-hr203i once #1411 has merged).
Done: (1) the guard passes over a skip-marker commit under docs/ that no check reads, and an unrun merge's refusal says to push
an unmarked commit; (2) a main run still going no longer holds the next merge (green run behind it, green Gates, at most 3
unjudged; a red run still stops all); (3) scripts/ci-retry.py: a failed browser line runs once more, noted as "retried"; a verify-* line only when the
browser itself failed and no check said FAIL (Project Claude, 18:10).
Noted: 6e4755c touched a handover, which the size check reads, so rule 1 does not pass over it; the message is what clears it.
Close-outs: #1411 (BUS-REPLAY) merged as 7dabae5, route merge-pr, its main run follows it. #1441 (main's two red checks)
merged as 832da08, route merge-pr --override on Jon's yes in chat, main run 53172192239 success.
Next: item 4 (warnings, not reds) in a second PR. Owed: the first week's figures (second tries, merges that did not wait).

## 2027-01-01 (cloud): OVERNIGHT run

Stopped before building (decisions.md, 2027-01-01 cloud OVERNIGHT 03:41). No cloud session was already working (no Claude commit in the last 2 hours on any open PR, no merge in the last 2 hours, no In progress line), so the run claimed (0fe0f0db) and read the queue. Main's merge guard is still red: the push run on main's newest merge (53055058465, e779fe6b, #1410) failed, and merge-pr.py refuses every PR until Jon reruns it or rules `--override` for #1417. Merged: nothing. Waits: #1411 (BUS-REPLAY, after #1414, behind the guard). Stopped: FEEDBACK-TEACHES batch 3 not started (unit-converter, tax-theft, percentage-flip, seven-bridges), as any PR would be held. Claim line removed.

Record: agent Claude Code; wall 0:15 (STOP); review cycles 0; amendments 0; usage n/a.

## 2026-12-31 (cloud): BUS-REPLAY, items 1 to 8 and 10 to 12 (Medium; game unlisted)

- Nothing is outlined while answering; the chosen or pending box is the answer box (keypad types into it on a phone); Stages 1 and 4 start with the cursor in the answer box on a computer; the Stage 3 wrong number says what to do, then the sum; the picked-at-random reason quotes the question; one width for every number column.
- New: `scripts/verify-walked-game.py` (four plants); `verify-two-way.py` checks every quoted `says` is in its own question (plant).
- A wrong step now costs its mark only: its box is filled and Next carries on. Stage 4 writes no fraction twice; the what-ifs (Jon's, verbatim) show once a question ends, doubling the hold on a right answer so they can be read.
- Item 12, the station: wall, band, platform and the departures board, question on a ticket, the what-if as a speech bubble; none of it in Aa; page CSS only. The mock-up's clock and green outline are left out (right and wrong stay a symbol and a word, never a colour).
- Item 9, the start picture: the cover (#1405, merged e870ccf) below the stage list with its covers.json alt text, as bigger-bit carries its own. At listing, `apply-start-art.py` will write `alt=""` over it, as for any listed cover.
- Owed: Project Claude plays all four stages.

- #1409 close-out: merged as e0ee5cb15 on 31 Dec by merge-pr.py; main's run 53046134427. #1405 and #1407 (art) merged as e870ccf54 and 1cbf485ba (user's ask).

## 2026-12-31 (cloud): BIGGER-BIT-REPLAY item 6, drag to draw (Shared: inequality-line.js)

Close-out: #1445 (CHECK-ROOM, 256 jobs to 232) merged as 15f4735, route merge-pr --override on Jon's yes of 1 Jan (main red,
run 53184893329). #1444 was closed for it; the drawing check is now 2 parts.

Close-out: #1442 (PROCESS-JAN 1-3) merged as 6d8299d, route merge-pr --await-approval (approved at 9f2fd50).

## 2026-12-31 (cloud): BIGGER-BIT-REPLAY items 1 to 5

Brief: next.md, BIGGER-BIT-REPLAY. Solid or dashed shows the drawn line and its name only, asked once; a new question empties the graph's screen-reader line; Stage 5 is dealt as the brief's five-level ramp (`level5`, `RAMP5` in inequality-gen.js); a line with y whole for only some x says how to pick x; Stage 6 numbers x in 1s or 2s (`grid: [1, gy]`, two units either side of the roots). verify-bigger-bit.py: the ramp over 500 seeds, and no rule on a choice, once-only question, silence, hint and x-axis checks, each with a plant. The game is unlisted: no /updates/ line. **Owed: item 6** (drag to draw on number lines and in Stage 6, with its fourth step), its own Shared PR.

- #1400 close-out: approval carried; merged as af4d49d63 on 31 Dec by merge-pr.py --await-approval; main's run 53030884590. main's run 53024517547 (after #1406) failed once on eigenvector-engine's large-screen check and passed on one re-run (user's yes, 31 Dec): a flake.

## 2026-12-31 (cloud): KEYPAD-LAST, first pair: like-terms-collector and percentage-flip

Both take MaffsKeypad for their typed answers on touch screens; marking is unchanged (MaffsAnswer). Both now load scroll.js, which the keypad needs to keep itself on screen. `check-site.py`'s typing helper now types into the keypad's read-only boxes (shared check: without it the lock check cannot reach an answer by touch on any keypad game that has no hint). Left on row 3.21: 52dle, chart-interrogator, factor-theorem, fermi-lab, given-that, screening-room, estimation-golf, tax-theft, glorious-gantt.
- #1396 close-out: approval carried to its head; merged as 3c866515a on 31 Dec by merge-pr.py; main's run 52981655948. #1395 close-out, addendum: main's runs at 82ee6c6 (52945786532, 52946461223) passed.

