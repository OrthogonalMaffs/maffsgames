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

## 2026-12-31 (cloud): BUS-REPLAY, items 1 to 8 and 10 to 12 (Medium; game unlisted)

- Nothing is outlined while answering; the chosen or pending box is the answer box (keypad types into it on a phone); Stages 1 and 4 start with the cursor in the answer box on a computer; the Stage 3 wrong number says what to do, then the sum; the picked-at-random reason quotes the question; one width for every number column.
- New: `scripts/verify-walked-game.py` (four plants); `verify-two-way.py` checks every quoted `says` is in its own question (plant).
- A wrong step now costs its mark only: its box is filled and Next carries on. Stage 4 writes no fraction twice; the what-ifs (Jon's, verbatim) show once a question ends, doubling the hold on a right answer so they can be read.
- Item 12, the station: wall, band, platform and the departures board, question on a ticket, the what-if as a speech bubble; none of it in Aa; page CSS only. The mock-up's clock and green outline are left out (right and wrong stay a symbol and a word, never a colour).
- Item 9, the start picture: the cover (#1405, merged e870ccf) below the stage list with its covers.json alt text, as bigger-bit carries its own. At listing, `apply-start-art.py` will write `alt=""` over it, as for any listed cover.
- Owed: Project Claude plays all four stages.

- #1409 close-out: merged as e0ee5cb15 on 31 Dec by merge-pr.py; main's run 53046134427. #1405 and #1407 (art) merged as e870ccf54 and 1cbf485ba (user's ask).

## 2026-12-31 (cloud): BIGGER-BIT-REPLAY items 1 to 5

Brief: next.md, BIGGER-BIT-REPLAY. Solid or dashed shows the drawn line and its name only, asked once; a new question empties the graph's screen-reader line; Stage 5 is dealt as the brief's five-level ramp (`level5`, `RAMP5` in inequality-gen.js); a line with y whole for only some x says how to pick x; Stage 6 numbers x in 1s or 2s (`grid: [1, gy]`, two units either side of the roots). verify-bigger-bit.py: the ramp over 500 seeds, and no rule on a choice, once-only question, silence, hint and x-axis checks, each with a plant. The game is unlisted: no /updates/ line. **Owed: item 6** (drag to draw on number lines and in Stage 6, with its fourth step), its own Shared PR.

- #1400 close-out: approval carried; merged as af4d49d63 on 31 Dec by merge-pr.py --await-approval; main's run 53030884590. main's run 53024517547 (after #1406) failed once on eigenvector-engine's large-screen check and passed on one re-run (user's yes, 31 Dec): a flake.

## 2026-12-31 (cloud): KEYPAD-LAST, first pair: like-terms-collector and percentage-flip

Both take MaffsKeypad for their typed answers on touch screens; marking is unchanged (MaffsAnswer). Both now load scroll.js, which the keypad needs to keep itself on screen. `check-site.py`'s typing helper now types into the keypad's read-only boxes (shared check: without it the lock check cannot reach an answer by touch on any keypad game that has no hint). Left on row 3.21: 52dle, chart-interrogator, factor-theorem, fermi-lab, given-that, screening-room, estimation-golf, tax-theft, glorious-gantt.
- #1396 close-out: approval carried to its head; merged as 3c866515a on 31 Dec by merge-pr.py; main's run 52981655948. #1395 close-out, addendum: main's runs at 82ee6c6 (52945786532, 52946461223) passed.

## 2026-12-31 (cloud): CI matrix cap (in #1395)

Ruling of 08:30, 31 Dec: the pack had drifted to 284 jobs, past GitHub's 256, so today's full run (52932524037) failed on the Gate with every real job green. Cause: `pack()` starts from the previous pack and only opens groups, never merges. Now a pack over 240 jobs is dealt afresh, at higher targets if needed (never past 80%); `--check` fails past 256; plants in the selftest. Repacked: 237 jobs at the 70% target. Added to #1395 (the lane's one pushable branch). Because main's newest full run is red, merge-pr.py refuses every merge: this one needs the owner's `--override`.
- #1395 close-out: approved at 24710addd0; merged as 82ee6c6 on 31 Dec by merge-pr.py with the owner's --override (main's red full run was the cap it fixes); full run 52946461223 dispatched on main.

## 2026-12-30 (cloud): NUMBER-TOPUPS, characteristic-quest to 40

14 new matrices from `scripts/gen-characteristic-quest.py` (seed 20261230, `gen:true`), one bank for both levels; the verifier requires 40. LEDGER-B4 closed. Also fixed: after a wrong answer Next sat below a 320px phone's fold on 29 items (mostly original ones); all 40 now fit, normal and Aa. Shared tier: the PR prints the 14 and waits for "#N approved".

## 2026-12-30 (cloud): NUMBER-TOPUPS Eigenvector Engine

- #1391 (FEEDBACK batch 5) close-out: approved at bb7d6e9262; merged as bb7eca7 on 31 Dec, merge-pr.py route, on the owner's go-ahead after auto mode blocked the first attempt; main's check-site run 52926941597.

15 generated items (`scripts/gen-eigenvector-engine.py`, seed 20261230) take the bank to 40; the verifier requires 40; LEDGER-B4 closed. Also fixed: after a wrong answer Next sat below a 320px phone's fold on every item; the page now adopts the shared fold components, and all 40 fit, normal and Aa. Shared tier: the PR prints the new items and waits for approval.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-30 (cloud): RTFQ-PICTURE and RTFQ-FRIDAY

## 2026-12-30 (cloud): FEEDBACK-TEACHES batch 4, part: given-that and higher-power

- #1385 (RTFQ-LIST) close-out: "#1385 approved" at 00:45 on 31 Dec; merged as ab5ac34, merge-pr.py route; RTFQ is listed.

SR-36. Given That: a right Phase 1 answer shows the item's own verified working (the step moves on after 3 s, was 1.2 s); the expected-frequency round waits on Next after a right answer. Higher Power (Higher or Lower): every call gives the two values and which way they compare, then waits on Next; the run is recorded at the wrong call, so leaving before "See results" still counts it. Both verifiers check this, with plants. I Found a Mark is in too: a right tap says what the step gives, with a verifier check and plant.
Wrong on the Internet needs a ruling first: it gives a wrong try nothing but "try again", and showing the answer there would end the retry and change its scoring.
Still to do from rank order: wrong-on-the-internet (and the ones set aside for their own PRs: tax-theft, trig-wars, standard-form-blitz, quadratic-factoriser, its-just-base-60-bruv). Pairs mode in Higher Power is unchanged.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

Close-out: #1373 (RTFQ-PAPER) merged as adbe725 (Project Claude approved at ddef0142ae, 30 Dec 15:30), merge-pr.py; main's run 52782103674 green.

## 2026-12-31 (cloud): FEEDBACK-TEACHES batch 5, part: shape-shifter and bearing-blitz

- #1388 (batch 4) close-out: "#1388 approved" at 02:30 on 31 Dec; merged as df3d4f6, merge-pr.py route; main's check-site run 52887194290.
- Added todo row WOTI-ONE-EVENT (asked for in that review).

FEEDBACK-TEACHES claim 2026-12-31 01:30: shape-shifter, bearing-blitz

SR-36. Every answer, right or wrong, shows a reason and waits on Next, which works at once after a right one: Shape Shifter gives the move's rule and one worked vertex (and names the slip on a wrong rotation option); Bearing Blitz gives the bearing as a turn clockwise from the compass point before it. Both verifiers check this, with plants.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-30 (cloud): RTFQ-LIST: RTFQ: Read The Full Question listed (Shared, waits for "approved")

- Portal card (KS3 and GCSE, New), /essentials/ card under Exam technique, sitemap, leaderboard hub, spec map, roster (#123, `by stage`, as the page already declared), updates line, todo.
- Spec map, from the bank's own item types: N2, N12, N13, N14-N16, R6, R9, A4, A17, A18, A19, G16, S1-S4, P6/P9, AO3. For Project Claude to check.
- `apply-start-art.py` gained `LAID_OUT` (a page that places its one cover itself; rtfq only) with two plants, so the layout Jon played is unchanged.
- #1382 (BIGGER-BIT-LAST) close-out: merged as 83f0d60, merge-pr.py route, refused twice for main moving.

## 2026-12-30 (cloud): BIGGER-BIT-LAST: five fixes before Jon plays it (Medium, `games/bigger-bit/index.html`)

- A wrong step now says its right answer (and a solving step shows its working); the next step's heading says what the student has, after a right step too.
- Stage 6 shows its finished inequality, with the parts and ends still marked (a right parts step now draws them itself).
- Start screen: picture beside the text from 900px; under the title on a phone tall enough (660px) to keep Stage 1 visible; otherwise below, with Colin's line under it.
- A formula stays whole with its comma or full stop; Carry on and Next are scrolled into view.
- `verify-bigger-bit.py`: `check_carried` walks every item of Stages 3 to 6, wrong and right, with three plants.
- #1379 (RTFQ-SUMS) close-out: merged as 779d3030, merge-pr.py route.

## 2026-12-30 (cloud): RTFQ-SUMS, no hard sums in the non-calculator stages

The eight items in the brief's table have new numbers and new keys (a `b` suffix); `verify-rtfq.py` now refuses a hard multiplication or division on any line of Stages 1 to 3, with a plant. It caught nothing outside the table.
Close-out: #1378 (NUMBER-TOPUPS: Eigenvalue Extractor) merged as 545cc1b (approved for the merge-in head, 30 Dec 19:30); main run 52829345585 green after merge-pr's one re-run of Content verifiers 11 (died saving timings; a flake).

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-30 (cloud): NUMBER-TOPUPS, Eigenvalue Extractor reaches 40 a level

15 new questions from `scripts/gen-eigenvalue-extractor.py` (fixed seed). After a wrong answer Next sat below a 320px phone's fold on many items; the page now adopts the shared fold components (fold.css, fold.js), and all fit, normal and Aa.
Close-out: #1374 (Matrix Crunch) merged as 50b4b64 (approved at b241d184c4), main run 52815159741 green. #1373 (RTFQ-PAPER) merged as adbe725 (approved at ddef0142ae), main run 52782103674 green.

## 2026-12-30 (cloud): NUMBER-TOPUPS, Matrix Crunch reaches 40 a level

27 new questions from `scripts/gen-matrix-crunch.py` (fixed seed): existing shapes and contexts, each wrong option a named slip, prose in worked steps inside `\text{}`. The verifier now fails a section that asks the same matrix or system twice (the shared B3 rule does not see it: it passed a generated repeat). The B7 debt on the older steps (30 strings lose their spaces on screen) is untouched: LEDGER-B7-MATRIX-CRUNCH.

## 2026-12-30 (cloud): RTFQ-PAPER, the student's working looks like an exam answer

Close-out: #1372 (RTFQ-PICTURE, RTFQ-FRIDAY) merged by merge-pr.py as 6f30c5a; main run 52752789621 green.

Built on RTFQ-PICTURE/FRIDAY (#1372). 48 Stage 3 items rewritten (new ids `s3b-...`); paper layout for Stages 2 to 4; red circle; Stage 4 `scientific`; six circle questions use 3 for pi (`diameter-3`); Patrick Hand vendored; `check-theme.py` allows that face on this page only. Shared tier: the PR prints all 48 and waits for "#N approved".
Found: `scripts/fonts/fetch-fonts.py` run today drops 12 stylesheets from the manifest (no page asks for them now) but leaves their files, and `test-real-fonts.py` then fails. I kept the old manifest entries and added one; the script needs a todo row.
