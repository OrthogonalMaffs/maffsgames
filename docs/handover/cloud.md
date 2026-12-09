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

## 2026-12-09 (cloud): HOW-MANY-PARTS-FRACTION (How Many Parts?'s typed answers on the shared MaffsFractionInput; `docs/handover/contracts/2026-12-09-how-many-parts-fraction.md`)

Claude Code (cloud), branch `claude/lucid-ramanujan-s24wtr` from main c31b62a. Medium tier: merges on Gate green; Project Claude reviews after merge.
- **Close-out, NNL-PHONE-NEXT (#1016):** in this branch's first commit (its entry below, with the flake; its contract moved).
- **Page:** the page's own boxes and their CSS gone; form#typedForm holds #fracHost and the help line. askTyped() mounts a fresh MaffsFractionInput per question: stage 6 `{ whole: true }` ("Your answer as a mixed number"), stages 1, 4 and 5 `{ bottomOptional: true }` ("Your answer"), its boxes given the ids tWhole/tNum/tDen and handed to MaffsKeypad (with its "/" key in one-box mode). Help line "Type a whole number, or press / for a fraction." under the one box. Check off until filled(), re-checked on every input in the group; submit, Check and 'fraction-submit' go to submitTyped(), which returns unless filled() and reads raw(); typedRaw() removed; marking after that unchanged. Nothing in schools/assets/ changed.
- **Marking unchanged:** every typed pool entry (1,071) written into the shared input as the key, the key doubled (unsimplified) and each listed error (4,493 entries): raw() equals the old typedRaw() and fractionForm gives the same result for all 4,493; all 1,071 keys right.
- **Inline layout** (sum's fraction-bar middle / "=" middle / the answer's middle, px from the top): one box 1280x800 196.5 / 196.8 / box 196.9; after "/" 213.3 / 213.6 / bar 213.5. 375x667: one box 182.9 / 183.3 / box 182.9; after "/" 194.1 / 194.4 / bar 194.3. Before (main, the old boxes): 1280x800 215.7 / 221.6 / bar 220.4; 375x667 202.1 / 208.0 / bar 206.8.
- **Warn list:** `scripts/fraction-input-warn.json` is `{"pages": {}}`; check-fraction-input.py --check: 123 pages, 5 use MaffsFractionInput, 0 warnings, 0 failures; --selftest 10/10.
- **Verifier:** the full local run (all units and plants) is in progress; its result goes here in the next commit.
- **Checks:** check-answer-lock.py --game how-many-parts PASS; check-burst.py --no-plants --game how-many-parts PASS; check-large-screen.py --only how-many-parts PASS (the page is on its NOT_YET list: no browser unit) and --static PASS. measure-phone-fit.py --only how-many-parts --aa PASS (3 sizes); normal mode stopped at its footer pre-check on index.html, prime-or-composite and parents/fractions at 810px (footer 811 in 810), pages this PR does not touch, as for NNL-PHONE-NEXT: the PR's phone-fit is the authority. The run's rewrite of docs/phone-fit-report.md was not kept.
- **Decided for you:** (1) The help line keeps "press" and "/" together with a no-break space (at 1280px "/" otherwise began the second line); the words are the contract's. (2) The inline sum and "=" move when "/" splits the box (level with the box's middle, then with the bar), chosen by `:has(.mfi-bar:not([hidden]))`; margins in rem, separate values at 700px tall or less, where the shared boxes are 40px. (3) The verifier holds the shared boxes to the shared input's own height (44px; 40px at 700px tall or less) and Check to 44px; it held the page's own boxes to 44px everywhere. See OPEN. (4) The boxes unit is one unit, `boxes 1280x800 and 390x844` (Y So Steep's name and sizes), five keys each: a stage 5 (e) whole number, stage 1 and stage 4 fractions, a stage 6 mixed number and a stage 6 whole number; play still writes the answers into the boxes (with an input event, as the keypad does), as the contract's 3a says. (5) The roster clause starts with a capital, as a sentence. (6) The verifier's ci-deps line not changed (fraction-input.js is not on it, as keypad.js is not).
- **OPEN (for Jon):** canon §7.6.1 says "Never shrink a tap target below 44px to make room"; fraction-input.js makes its boxes 40px at 700px tall or less, on every page that uses it (five now). On a touch screen the boxes are read-only and the keypad's keys are the targets; with a mouse on a short screen they are 40px. A Shared-tier question, not changed here.
- **Next:** Gate green, then merge with merge-pr.py.

## 2026-12-09 (cloud): NNL-PHONE-NEXT (Negative Number Line: a wrong answer in Order Them and Calculate hides the spent controls so Next fits a phone; `docs/handover/contracts/2026-12-09-nnl-phone-next.md`)

Claude Code (cloud), branch `claude/lucid-ramanujan-s24wtr` from main 6291442. Medium tier: merges on Gate green; Project Claude reviews after merge.
- **Close-out, D-BY-DX-CHECK-FIX (#1015):** in this branch's first commit (its entry below; its contract moved; todo D-BY-DX keeps what is still owed).
- **Page:** class `answered-wrong` on #orderArea (checkOrder, a wrong order) and #calcArea (selectCalcOption, a wrong pick), removed by showOrderThem/showCalculate; CSS hides #sourceZone and .check-row, and #calcOptions, with display:none, no media query. Calculate's wrong feedback: "You chose X; S + V = A." (− for subtract). Right answers and Place It unchanged.
- **Verifier:** `spent_pass` (hidden after wrong, shown after right; the feedback form for one add and one subtract item) and `wrong_fit_pass` (page coordinates: MaffsNext scrolls Next into view) at the three phones, Aa at 375x667 and 390x844, Aa 320x568 printed only; every page-plant run plays them too. Two plants added; 8 of 8 caught; PASS.
- **Next's bottom after a wrong answer, Order Them / Calculate (fold):** 320x568 475 / 463 (528); 375x667 384 / 463 (627); 390x844 384 / 463 (804); Aa 375x667 496 / 544 (627); Aa 390x844 465 / 544 (804); Aa 320x568 583 / 571 (528), the known Aa gap. Before (each hide planted away, same run): 630 / 585, 539 / 585, 539 / 585, Aa 651 / 666, Aa 620 / 666, Aa 738 / 693.
- **Phone fit:** `--aa`: 375x667 and 390x844 pass; 320x568 still KNOWN FAIL on the asking screen (Place It's options start 569 / 528), so the phone-fit-state.json entry stays. Normal mode could not run locally: its footer pre-check fails at 810px on index.html, prime-or-composite and parents/fractions (footer 811 in 810), pages this PR does not touch; the PR's phone-fit is the authority (AGENTS.md).
- **Large screen:** check-large-screen.py --only negative-number-line (chromium) PASS; --static PASS; data-need unchanged.
- **Decided for you:** (1) S and X in the feedback use formatNum as the contract says, so a negative start reads "-3" (hyphen-minus, as Place It's "You placed" line does), not "−3" as the contract's example; the operator is U+2212. (2) The class name is `answered-wrong`, the contract's example. (3) The fit is measured in page coordinates (scrollY added), because MaffsNext scrolls Next into view and a viewport reading would pass a screen that only fits by scrolling. (4) The verifier's ci-line kept: it still fits.
- **Next:** Gate green, then merge with merge-pr.py.
- **Done (close-out by HOW-MANY-PARTS-FRACTION, 9 Dec):** [#1016](https://github.com/OrthogonalMaffs/maffsgames/pull/1016) squash-merged as 66d4c75 by merge-pr.py, exit 1, its last line "main 66d4c75 run 48272958413: RED: Tier 3 (play-through) shard 3/4, Gate (every job passed)". Main's runs on 66d4c75, each confirmed with gh api: check-site 48272958413 attempt 1 failure, attempt 2 success; phone-fit-full 48272958562 success; pages 48272956030 success. Contract moved to `docs/history/contracts/`.
- **Flake:** check-site run 48272958413, attempt 1: Tier 3 (play-through) shard 3/4, `game:expected-damage question 1 threw: Failed to load resource: net::ERR_CONNECTION_CLOSED` (a file failed to load; expected-damage untouched by #1016); failed jobs rerun once (AGENTS.md), attempt 2 passed.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-08 (cloud): D-BY-DX-CHECK-FIX (d by dx? Why?: a real check step, the metadata names integration, the large-screen check plays stages 1-9; `docs/handover/contracts/2026-12-08-d-by-dx-check-fix.md`)

Claude Code (cloud), branch `claude/lucid-ramanujan-s24wtr` from main b08b90b. Medium tier: merges on Gate green; Project Claude reviews after merge.
- **Close-out, D-BY-DX-INTEGRATE (#1014):** in this branch's first commit (its entry below; its contract moved).
- **Page:** while the check card is open (at once after a right answer; on "Check the answer" after a wrong one) and after a wrong check pick: #ask hidden, the graph reset on the item's window with the integral (C = 0) alone and aria text "The graph of the integral, taking C as 0.", the working's fold shut and inert. The right pick: the question back, its curve drawn in over the integral (reveal, REVEAL_MS), the fold openable. Before the check opens after a wrong answer, the line, the working and the rows as before (the graph already the integral alone, per 1b). Stages 1-5 unchanged. plot.js untouched (reset, add, describe).
- **Verifier:** `check_veil` in every play run (right and wrong, table and Pro): #ask not shown; no on-screen KaTeX outside the check's options reads the question's TeX; the plot, its paths and labels exactly [F]; the aria text; the fold shut, not opened by a real mouse click, not focusable. After the right pick: #ask shown, [F, f], the fold opens, Next. Graph units read f back over F after the check; fit measures the question per check screen. Three plants added, all caught.
- **Metadata:** games.json's entry; apply-meta.py wrote d-by-dx-why's page only (1 of 168); check-meta.py OK.
- **Large screen:** `range(1, 10)`; check-large-screen.py --only d-by-dx (chromium) PASS.
- **Decided for you:** (1) The contract's description is 136 characters; check-meta adds " For Level 3. Free, no sign-up." and caps the total at 155, so apply-meta.py refused it (167). ", + C and all" dropped: "The power rule, roots and fractions, sin and cos, e and ln, then integrate them back. Every wrong answer names the mistake." (154 in the page). (2) #ask is hidden with the `hidden` attribute (display none), so the card moves up while the check is open and the question pushes it back down on the right pick. (3) The working's "Show the working" button stays in sight while the check is open, greyed (opacity .45), inert. (4) The check's right option is the question's TeX by design, and its c_kept option holds it; the verifier's "question's TeX absent" skips the check's own three options. (5) The question's TeX, for that test: its integrand, the prompt's maths that holds it and the working's integral; equality, not substring (an e-power's answer holds its question).
- **Next:** Gate green, then merge with merge-pr.py; Jon plays stages 6-9, Pro off and on.
- **Done (close-out by NNL-PHONE-NEXT, 9 Dec):** [#1015](https://github.com/OrthogonalMaffs/maffsgames/pull/1015) squash-merged as a15894c by merge-pr.py, exit 0, its last line "main a15894c run 48095294984: GREEN". Main's runs on a15894c, each confirmed with gh api, attempt 1: check-site 48095294984, phone-fit-full 48095295035, pages 48095292811, all success. Contract moved to `docs/history/contracts/`. Jon played stages 6-9, Pro off and on (9 Dec, 08:53: "d by dx is fine"); todo D-BY-DX rewritten to what is still owed.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

