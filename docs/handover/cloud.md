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

## 2027-01-02 (cloud): SCREEN-READER batch 13, eight games announce right or wrong
Agent Claude Code; branch claude/fervent-babbage-hr203i. Small: merges on green.
- Done: Characteristic Quest, Eigenvalue Extractor, Eigenvector Engine, Formula Forge, Formula Unlocked, Normal Navigator, Scale Factor Scaling, Angle Ace call MaffsSay; warn list 16 to 8. Driven in Chromium; no listening test on a real screen reader.
- #1480 (FEEDBACK-TEACHES and GROUPS-SELFTEST) merged as 5dd1b2e. NUMBER-TOPUPS was already complete.
- Next: the other 8 screen-reader pages; Tax Theft's verifier needs work units (over its CI budget).

## 2027-01-02 (cloud): FEEDBACK-TEACHES, five games say why after every answer
Agent Claude Code; branch claude/fervent-babbage-hr203i. Medium: merges on green.
- Done: Trig Identity Duel, Moments Master, Force Resolver, Proportion Blaster, Chart Interrogator. Estimation Golf already passed.
- Known: Chart Interrogator's phone fit fails on main already; this changes nothing there.
- Next: CHECK-DIET follow-ups, then NUMBER-TOPUPS and EXIT-CONTROL.
## 2027-01-02 (cloud): CHECK-DIET PR 2, plants run when their script changes
Agent Claude Code; branch claude/fervent-babbage-hr203i; contract docs/handover/contracts/2027-01-02-check-diet.md. Shared: merges on "#N approved".
- #1475 (PR 1) merged as d182417 after "#1475 approved" (18:20).
- Done: plant switch (ci-groups.py, ci_shards.py), roster rows select their games, seven verifiers replay fewer sizes (about 16 minutes, far less than hoped). Nightly estimate 504 to about 330 machine-minutes.
- Also: tier 3 shards folded into the tier 1 jobs (about 29 jobs on a one-game PR), and a laptop's zoom of 1 read again (#1475's approval).
- Found: 3-gon Line-up fails the fold at 360x640 in Aa (todo THREE-GON-AA-360).
- Next: the held FEEDBACK-TEACHES batch.

## 2027-01-02 (cloud): CHECK-DIET PR 1, the play checks play what changed
Agent Claude Code; branch claude/fervent-babbage-hr203i; contract docs/handover/contracts/2027-01-02-check-diet.md. Shared: merges on "#N approved" in decisions.md.
- Done: selection in ci-deps.py, filter in ci_shards.py, partial pack in ci-groups.py, large-screen units cut, self-test proofs. #1466's files: 135 content groups and about 344 machine-minutes before, 8 and 29 after.
- Next: PR 2 (plants only when their script changes; two screen sizes; roster rows). Also fold tier 3's empty shards: a one-game PR is about 33 jobs, the aim is 30.
- Held, unpushed: a five-game FEEDBACK-TEACHES batch (Trig Identity Duel, Moments Master, Force Resolver, Proportion Blaster, Chart Interrogator), to follow CHECK-DIET.
- #1472 merged (1601236b2).

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Trig Wars and four more

FEEDBACK-TEACHES claim 2027-01-02 15:30: trig-wars, expectation-station, standard-form-blitz, growth-and-decay, binomial-blaster.

- Trig Wars (Project Claude's three conditions): a line says where the shell came down, then Next. Its entry in check-answer-lock.py's WRONG_PAUSE_EXEMPT is now stale (a shared file, not edited).
- Expectation Station: the Stage 1 table waits on Next, and a revealed table shows its working. Its 1 s reset after a wrong first try is unchanged.
- Standard Form Blitz: A-Level working, authored per item. Binomial Blaster: working for all 100, authored per item; the shared phone fold drops the unused options on a short screen.
- Growth and Decay: working computed from each model. The verifier caught two misreads before this merged (values written 10,000 or 5×10⁶).
- Spot the Muppet and Expected Damage already show why after a right answer: ticked, unchanged.
- Each verifier recomputes the new lines, with plants. No question, option, key, score or event changed.
- Close-out: #1471 (FEEDBACK-TEACHES, five games) merged as 9b63429f2, route merge-pr; main GREEN, run 53313416397.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, five games

FEEDBACK-TEACHES claim 2027-01-02 12:00: its-just-base-60-bruv, partial-fractions-duel, truth-will-set-you-free, gradient-hunter, factor-theorem.

- Base 60 and Partial Fractions: a right answer shows the working and waits on Next. Partial Fractions' working is new (50 items), in a panel that opens where it fits; large-screen re-measured.
- Truth Table: after the expression, a row where a wrong option fails. Gradient Hunter: which way and how much for each step. Factor Theorem: working for the 19 single-answer items and 10 test questions.
- Each verifier checks the new text, with a planted fault. Trig Wars is answered (decisions.md, 2 Jan 14:30, three conditions) and is in the next batch.
- Close-out: #1469 (KEYPAD-LAST, five games) merged as bfa7461, route merge-pr; main GREEN, run 53303096442.

## 2027-01-02 (cloud): KEYPAD-LAST, Fermi Lab's keyboard; train in

- Project Claude 12:30: Fermi Lab and Factor Theorem come off row 3.21 as exceptions. Fermi Lab's step box was `inputmode="decimal"`, so its own suffixes could not be typed on a phone; now `text`. #1469 carries five games.

## 2027-01-02 (cloud): KEYPAD-LAST, Chart Interrogator and Estimation Golf; merges held

- Both mount MaffsKeypad and were driven by touch at 390x844 and 320x568; no new phone-fit entry. They ride in #1469 (four games, one merge).
- Main is held (Project Claude, 2 Jan 11:35): #1469 waits until home writes that #1447 is in. From then, five or six games a PR.

## 2027-01-02 (cloud): KEYPAD-LAST, Given That and Tax Theft

- Close-out: #1468 (52-dle and Screening Room keypads) merged as 08f98b0, route merge-pr.
- Given That mounts MaffsKeypad with its fraction key; Tax Theft connects the calculator's answer mode (it loaded keypad.js and never used it). Both driven by touch at 390x844 and 320x568, and measured normal and Aa: no new phone-fit entry.

## 2027-01-02 (cloud): KEYPAD-LAST, 52-dle and Screening Room

- Both mount MaffsKeypad (touch screens only); driven by touch at 390x844 and 320x568, and measured normal and Aa: no new phone-fit entry. Screening Room puts the keys away once marked.
- Found, not changed (shared keypad.js): it types into a disabled box, and it has no option to leave out the point key on a whole-number box (52-dle).
- Fermi Lab takes `k`, `m` and `6e23`, which the keypad cannot type: it keeps its box unless Project Claude rules otherwise.
- Close-out: #1467 (Linear Equation Solver) merged as 687cc76, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Linear Equation Solver

FEEDBACK-TEACHES claim 2027-01-02 09:50: linear-equation-solver.

- A question solved without a slip shows the worked solution and waits on Next; the verifier plays it and catches the old 0.8 s move-on.
- Close-out: #1466 (Angle Ace) merged as 31376bc, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Angle Ace

FEEDBACK-TEACHES claim 2027-01-02 08:50: angle-ace.

- A right reason (or right recognition) shows the working and reason and waits on Next; the verifier checks every item, with a patched-page plant.
- Close-out: #1464 (New Shapes) merged as 9ead9d0, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, New Shapes

FEEDBACK-TEACHES claim 2027-01-02 08:05: new-shapes.

- A right answer shows the working and waits on Next; the verifier checks it on every item, with a plant.
- Close-out: #1463 (Standard Form Blitz) merged as c636a14, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Standard Form Blitz

FEEDBACK-TEACHES claim 2027-01-02 07:45: standard-form-blitz.

- GCSE: a right answer shows the working and waits on Next; the verifier checks it, with a plant. A-Level holds no working, so it is unchanged and a reason line is owed.
- Close-out: #1462 (Whose Side Are You On?) merged as 75e8c99, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Whose Side Are You On?

FEEDBACK-TEACHES claim 2027-01-02 07:20: whose-side-are-you-on.

- A right answer waits on Next (600 ms floor) instead of the 2.0 s hold (Jon, 6 Nov): the brief of 4 Dec says right answers wait.
- The verifier's hold check now checks the wait; its hold plants are replaced by one that restores an advance by itself; the second-tap check now presses every side still drawn as a target.
- Close-out: #1461 (Take a Walk, Trig Worms, Prime Sprint) merged as 21969c1, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Take a Walk, Trig Worms, Prime Sprint

FEEDBACK-TEACHES claim 2027-01-02 08:00: take-a-walk, trig-worms, prime-factorisation.

- A right answer keeps its working (Take a Walk now shows it after a right answer too) until Next; each verifier checks it, with a plant.
- Shape Shifter, Higher Power and I Found a Mark already wait on Next with a reason: ticked off.
- Close-out: #1460 (Log Laws, Matrix Crunch, Scale Factor Scaling) merged as 6656066, route merge-pr, main run 53263986973 green.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Log Laws, Matrix Crunch, Scale Factor Scaling

FEEDBACK-TEACHES claim 2027-01-02 07:40: log-laws, matrix-crunch, scale-factor-scaling, proportion-blaster, partial-fractions-duel.

- A right answer (and in Matrix Crunch a right singular flag) keeps its working up until Next; each verifier checks it, with a plant.
- Set aside: proportion-blaster and partial-fractions-duel (no working held; new reason lines are content, their own PR).
- Close-out: #1459 (Formula Plug-In, Formula Unlocked, Integration Duel, Index Laws) merged as a3b7bf3, route merge-pr.

## 2027-01-02 (cloud): FEEDBACK-TEACHES, Formula Plug-In, Formula Unlocked, Integration Duel, Index Laws

FEEDBACK-TEACHES claim 2027-01-02 06:55: force-resolver, moments-master, formula-plug-in, formula-unlocked, integration-duel, index-laws.

- A right answer shows the same working as a wrong one and waits on Next; each verifier checks it, with a plant.
- Close-out: #1458 (Differentiation Duel, Dimension Checker, Complex Converter) merged as 7945f0f, route merge-pr.
- Equatle ticked off and Wrong on the Internet left for its bank of lines (Project Claude's ruling, 2 Jan 04:30).
- Set aside: force-resolver and moments-master (many items hold no working beyond the answer; new reason lines are content, their own PR).

