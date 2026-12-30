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

Close-out: #1374 (NUMBER-TOPUPS: Matrix Crunch) merged as 50b4b64 (Project Claude approved at b241d184c4, 30 Dec 17:30), merge-pr.py; main's run 52815159741.

## 2026-12-30 (cloud): NUMBER-TOPUPS, Eigenvalue Extractor reaches 40

15 new equations from `scripts/gen-eigenvalue-extractor.py` (fixed seed): the bank's shapes, each wrong option one of its slips. One bank serves Further and Level 4. The B7 debt on older worked lines is untouched: LEDGER-B7-EIGENVALUE-EXTRACTOR.

Close-out: #1373 (RTFQ-PAPER) merged as adbe725 (Project Claude approved at ddef0142ae, 30 Dec 15:30), merge-pr.py; main's run 52782103674 green.

## 2026-12-30 (cloud): NUMBER-TOPUPS, Matrix Crunch reaches 40 a level

27 new questions from `scripts/gen-matrix-crunch.py` (fixed seed): existing shapes and contexts, each wrong option a named slip, prose in worked steps inside `\text{}`. The verifier now fails a section that asks the same matrix or system twice (the shared B3 rule does not see it: it passed a generated repeat). The B7 debt on the older steps (30 strings lose their spaces on screen) is untouched: LEDGER-B7-MATRIX-CRUNCH.

## 2026-12-30 (cloud): RTFQ-PAPER, the student's working looks like an exam answer

Close-out: #1372 (RTFQ-PICTURE, RTFQ-FRIDAY) merged by merge-pr.py as 6f30c5a; main run 52752789621 green.

Built on RTFQ-PICTURE/FRIDAY (#1372). 48 Stage 3 items rewritten (new ids `s3b-...`); paper layout for Stages 2 to 4; red circle; Stage 4 `scientific`; six circle questions use 3 for pi (`diameter-3`); Patrick Hand vendored; `check-theme.py` allows that face on this page only. Shared tier: the PR prints all 48 and waits for "#N approved".
Found: `scripts/fonts/fetch-fonts.py` run today drops 12 stylesheets from the manifest (no page asks for them now) but leaves their files, and `test-real-fonts.py` then fails. I kept the old manifest entries and added one; the script needs a todo row.

## 2026-12-30 (cloud): RTFQ-PICTURE and RTFQ-FRIDAY

Close-out, #1370 (NUMBER-TOPUPS 4, growth-and-decay): merged as 5f7af2851 by merge-pr.py --await-approval; main run 52733022067 green.

Art from `art/rtfq-cover` (e591cb3f), unchanged; Jon's eighteen lines word for word in `rtfq-gen.js` (one copy for the checks, in `verify-rtfq.py`). Picture beside the text from 900px, the riddle under it; on a phone the how-it-works text follows the stages in Aa and on screens 600px tall or less. Measured: picture and Stage 1 on the first screen at 2545x1273, 1366x650, 1190x1086, and Stage 1 at 390x844, Aa too. The start line is dropped where it would push Stage 1 off (rule 5). Rule 3 is read as: after step 1 on odd questions, after the last step on even ones.

**Before RTFQ is listed:** `apply-start-art.py --check` wants a cover immediately before the start-note mount, which this placement is not; a shared rule for a picture beside the text is owed (Bigger Bit wants the same, BIGGER-BIT-LAST 3).

## 2026-12-30 (cloud): NUMBER-TOPUPS 4, growth-and-decay to 40 scenarios a level

75 new scenarios from `scripts/gen-growth-and-decay.py`, each repeating a reviewed one whose words hold for any numbers; the verifier recomputes each answer from the printed model and prompt, and now reads a restated cooling model from the prompt itself instead of a per-item override. Tier Shared (bank review).

NUMBER-TOPUPS 3 close-out: #1367 approved at the 07:30 review, squash-merged as b19d376; main's check-site run 52708991370 green.

## 2026-12-30 (cloud): NUMBER-TOPUPS 3, component-crusher to 40 scenarios a level

75 new scenarios from `scripts/gen-component-crusher.py`, each repeating a reviewed one with new numbers; the verifier finds the reviewed one by its title and recomputes every key from what is shown. Tier Shared (bank review). After its first Gate (05:30 review): generated items carry `gen:true` and `gen-six-ps.py` skips them (packs unchanged); no arrow is drawn twice under one title; a short-phone layout (all 283 sub-questions end above the fold at 320, 375, 390, both modes; Aa 320 by the start-above rule). Phone-fit had passed while many reviewed items were below the fold: it measures one seeded question (todo PHONE-FIT-WORST-CASE).

FEEDBACK-TEACHES batch 3 close-out: #1366 squash-merged as a978642; main's check-site run 52681084676 green.

## 2026-12-30 (cloud): TASK FEEDBACK-TEACHES batch 3 (eight games)

- SR-36 in Unit Converter, Surd Simplifier, Formula Forge, Distinctly Average, How Many Parts, Percentage Flip and Seven Bridges: a right answer shows why and waits on Next. Each verifier checks it on every item, with a plant.
- Decimal Detective too: every case, right or wrong, says why and waits on Next Case.
- The survey file now lists the games that move on by themselves after a right answer (38 confirmed, 22 the probe could not settle).
- Skipped, for their own PRs: It's Just Base 60 (a timed right-answer screen fitted round the cuckoo), Standard Form Blitz (no working at all at A-Level: content), tax-theft, trig-wars, quadratic-factoriser (several flows).

NUMBER-TOPUPS 2 close-out: #1364 squash-merged as 87b8c03 after "#1364 approved"; main's check-site run 52668490550 green.

## 2026-12-30 (cloud): NUMBER-TOPUPS 2, force-resolver Level 4 to 40

NUMBER-TOPUPS 1 close-out: #1361 squash-merged as 110dc77 after "#1361 approved"; main's check-site run 52652044508 green.

20 new items from `scripts/gen-force-resolver.py`; the verifier recomputes each key and wrong option from the item's text and requires 40 a level. Tier Shared (bank review).

## 2026-12-29 (cloud): NUMBER-TOPUPS 1, moments-master Level 4 to 40

ITS-ALL-GREEK close-out: PR 2 #1359 squash-merged as 5659206 on green (Medium); main's check-site run 52626424958 green. Contract moved to docs/history/contracts/.

Twenty new items from `scripts/gen-moments-master.py`, recomputed from their text by the verifier. Shared tier for the bank review: needs "#N approved". Noted, not changed: some older items begin "Same beam" and the game shuffles, so one can appear before the beam it refers to.

## 2026-12-29 (cloud): ITS-ALL-GREEK PR 2, the /greek-letters/ page

PR 1 close-out: #1356 squash-merged as de42257 on green (Medium); main's check-site run 52601395207 green.

Acted on Project Claude's 20:30 answers: light theme kept; A-Level's pressure questions now worked at g = 9.8 (SR-37), held in their own block of the page. `greek-letters` added to ci-deps KNOWN_TOP (the first Gate failed on it). Static page from `tools/its-all-greek-to-me/glossary.py`, 54 formulas held to the verifier's own list, linked both ways; classified as a site section in check-publish-scope.py; not in the sitemap or menus. When merged: move the contract to docs/history/contracts/ and remove the ITS-ALL-GREEK section of next.md.

## 2026-12-29 (cloud): ITS-ALL-GREEK PR 1, It's All Greek to Me, unlisted

The game, its bank generator and verifier. Built light, not dark: canon §7.5 and theme.css retired the dark palette (11 Dec 2026), so the spec's "Dark theme" line was not followed (noted in decisions.md). Next: PR 2, the /greek-letters/ page and the links from the letter panels, then the ready line in decisions.md.

## 2026-12-29 (cloud): TASK ICE-CREAM-GCSE: I Dropped My Ice Cream stages 5-8

GCSE gains cylinders, sectors, spheres and hemispheres, and the whole ice cream (48 items from `tools/i-dropped-my-ice-cream/bank.py`; the spec's worked values come out). Level 3 and stages 1-4 unchanged; unlisted, so no /updates/ line. No Firebase rules change (its board keys are the shape already allowed); four labels added in `firebase-leaderboard.js`. Next: Jon plays it.

Close-out: #1354 squash-merged as 7227cf8 on green (Medium); main's check-site run 52576435418 green.

## 2026-12-29 (cloud): TASK RTFQ PR 2, the game (unlisted)

- #1352 (GATE-CHECKOUT-TIMEOUT): merged, squash 8c0f6f1, under "#1352 approved"; main run 52536335371 GREEN.
- `games/rtfq/`: four stages from PR 1's bank, two steps a question, one question_answered each; `scripts/verify-rtfq-game.py` plays it.
- Project Claude's two wording fixes from the #1347 review are in the bank (a fall asks for the decrease; a working ends on the answer as stored), each checked and planted; its MERGE-TURN line is deleted.
- Choices the spec left open: after a wrong step 1 the right words or line are shown and the working waits for step 2 (it gives the answer away); no worked example (the spec asks for none); "in terms of π" has a π key beside the box, so leaving π out stays a mistake that can be made.
- Merged: #1353 squash 87ec580 under "#1353 approved" (16:30), approval carried to the merge-in head; main run 52569150625. The spec is now `docs/history/contracts/2026-12-29-rtfq.md`.
- Next: Jon plays it (todo RTFQ-LIST).

## 2026-12-29 (cloud): TASK GATE-CHECKOUT-TIMEOUT; #1349 and RTFQ PR 1 closed

- #1349 (Free Daily Pizza verifier, main red): merged, squash 0c5ce27, under Jon's override of 29 Dec; main run 52509466891 GREEN.
- RTFQ PR 1: Merged: #1347, squash 63636a6, by merge-pr.py under "#1347 approved". Main run 52517767299: a checkout took 18 minutes and Tiers 1 + 2 shard 4/4 hit its limit; re-run once (NIGHT-FLAKE).
- GATE-CHECKOUT-TIMEOUT: Shared (Gate files). Waits for "#N approved".
- Next: RTFQ PR 2 (built, local), then FEEDBACK-TEACHES batch 3.

Also: after a wrong answer Next sat below a 320px phone's fold on many items; the page now adopts the shared fold components (fold.css, fold.js), and every item fits, normal and Aa.

Also: after a wrong answer Next sat below a 320px phone's fold on 79 of 80 items; the page now uses the shared fold components, and all 80 fit, normal and Aa.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-29 (cloud): TASK Free Daily Pizza's right-answer plant, main red (run 52494098072)

- Not a flake (re-run once, same failure). `needs_bank()` listed the units that load the bank and left out the "right" plant #1339 added; it passed while another unit in its shard loaded the bank, and failed once a repack dealt it a shard alone. A shard without the static unit now always loads the bank; the list is gone. All three shards pass.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-29 (cloud): TASK RTFQ PR 1 (the bank); SCREEN-READER batch 12 closed

- SCREEN-READER batch 12: Merged: #1345, squash 7ed467a, by merge-pr.py, 29 Dec 2026. Screen-reader work now waits for January (CLOUD ORDER).
- RTFQ PR 1: `schools/assets/rtfq-gen.js` (192 items) and `scripts/verify-rtfq.py`. Shared: waits for "#N approved" and for MERGE-TURN to clear.
- GATE-CHECKOUT-TIMEOUT: built and held in the local branch `local/checkout-pr` (bddbc43). #1346 was opened before MERGE-TURN was read, and is closed unmerged; it goes up again once #1343 is in.

## 2026-12-29 (cloud): TASK BOOLEAN-BLITZ-LENGTH closed; SCREEN-READER batch 12

- BOOLEAN-BLITZ-LENGTH: Merged: #1344, squash 714f902, by merge-pr.py, 29 Dec 2026, under "#1344 approved". One checkout stall on the way, re-run by merge-pr.py. Main run on 714f902 pending when this was written.
- SCREEN-READER batch 12: dimension-checker, coordinate-geometry-dash, bearing-blitz, equatle, the-perfect-prank announce through MaffsSay; 16 pages left on the warn list.
- Next: GATE-CHECKOUT-TIMEOUT (built in a local branch, goes up when this merges).

