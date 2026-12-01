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

## 2026-12-01 (cloud): ITS-ON-SALE-GAME (It's on Sale! rebuilt as Mr Dealz's shop: four prices a question, every plausible named mistake kept; `docs/handover/contracts/2026-12-01-its-on-sale-game.md`)

Claude Code (cloud), a fresh session, branch `claude/pensive-mayer-evhu0l` from main 53df4b1. Medium tier (merge on green).
- **Close-out, ITS-ON-SALE-BANK:** [#962](https://github.com/OrthogonalMaffs/maffsgames/pull/962) squash-merged as eb36a1e by merge-pr.py; no last line (its watch was stopped at a 10-minute limit while check-site was queued, the lane's report of 1 Dec 19:28). Read by `gh api` this session: main on eb36a1e check-site 46707378780 (152 jobs, every one success; the contract said 100), phone-fit-full 46707378878 and pages 46707376404, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **The generator:** `keepSlips()` keeps every candidate that passes, at least three, with rule (iv): a stage 1 amount off is under the price, a stage 3 slip on a sale under 100%. Stage 3's re-pick runs on (i)-(iv). Over 200 seeds a slot no slot falls short; only stage 3 slot 2 changes (67 of 200 re-picked). The 6 P's bank: 60 questions, slips 180 to 238 (by stage 36/36/36/36/36 to 50/46/37/57/48); 3:1 loses pounds_as_percent 160% (£160 off £800), 3:2 moves from £400 (100% off) to £240. Both #962 findings fixed.
- **The picture:** b84a307's PNG (sha256 4458…be9d, checked) cropped to 1697 x 926, Lanczos to 1600 x 873, WebP q80: `games/its-on-sale/assets/start.webp`, 337,090 bytes, sha256 f41352c1…f0b3. Corner looked at: no mark.
- **Next:** play checks, phone fit (normal, Aa), the Gate, merge.

## 2026-12-01 (cloud): ITS-ON-SALE-BANK (the percentages-and-money generator: three named slips a question, Stage 5 on the Vegas fund and the van; `docs/handover/contracts/2026-12-01-its-on-sale-bank.md`)

Claude Code (cloud), a fresh session, branch `claude/zealous-davinci-aweoyo` from main 44ae753. Medium tier (merge on green).
- **Close-out, THINGY-MEDAL:** [#961](https://github.com/OrthogonalMaffs/maffsgames/pull/961) (head 26955b2) squash-merged 1 Dec 16:52 UTC as da88f8d by merge-pr.py; its last line, from the contract: "main da88f8d run 46696526564: GREEN" (exit 0). Read by `gh api` this session: main on da88f8d check-site 46696526564, phone-fit-full 46696526577 and pages 46696523611, each success, first attempt. **Flake (1 Dec, from the contract):** its PR Gate run 46690655707 was red on attempt 1 only in Tier 3 shard 2/4 (curling-friction and equation-builder, page-load timeouts); failed jobs rerun once, attempt 2 GREEN. Its contract moved to `docs/history/contracts/`.
- **The generator (`schools/assets/percentages-money-generator.js`):** `keepSlips()` keeps the first three candidates that are positive, exact and distinct; every stage lists its candidates in the contract's order (header comment). Stage 3 picks its price again when fewer than three pass (25% off £300; 8 of 480 sweep questions, none in the bank). Stage 5's stems are the Vegas fund and the van. Answers, params and worked lines are unchanged against main over 2,460 questions, those 8 apart.
- **Recomputed twice:** `pm_expected`/`pm_kept` (gen-six-ps.py, 7 new plants) and `expected`/`first_three` (verify-its-on-sale.py, 5 new plants, 15 in all, each caught; PASS, 149 s). The bank: 60 questions as before, slips 50 to 180 (three each). verify-feedback-teaches-money-pies.py PASS unchanged; sweep-six-ps-wrong.py for this bank: no new finding at the four phone sizes.
- **Not run here:** gen-six-ps.py --check over every bank (this container blocks the KaTeX CDN, so index-laws' page does not load); `--check --only percentages-money` PASS; the Gate runs the whole of it.
- **Decided for you:** stage 3's pounds_as_percent line says "on" for a rise ("£8 on isn't 8% on"), as stage 2's does.
- **For Jon or Project Claude:** (1) pounds_as_percent often gives 100% or more "knocked off" (£160 off £800: 160%), an easy option to rule out in multiple choice. (2) Never kept in the sweep: stage 2 place_value, stage 4 gave_sale_price, compound's interest_total_swap and one_year_only.
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task's close-out.

## 2026-12-01 (cloud): THINGY-MEDAL (Some Thingies: in Pro the medal sits on the body, clear of every eye, mouth and accessory; `docs/handover/contracts/2026-12-01-thingy-medal.md`)

Claude Code (cloud), the HIGHER-POWER-PAIRS-BIG session, branch `claude/clever-noether-dksqd3` restarted from main a9529ad. Small tier (merge on green).
- **Close-out, HIGHER-POWER-PAIRS-BIG:** [#960](https://github.com/OrthogonalMaffs/maffsgames/pull/960) (head 4a375fa) squash-merged 1 Dec 15:07 UTC as a9529ad by merge-pr.py (this session, with --watch). merge-pr.py's last line: "main a9529ad run 46675358989: GREEN". Confirmed by `gh api`: main on a9529ad check-site 46675358989, phone-fit-full 46675358797 and pages 46675354832, each success, first attempt (check-site sat queued for about 40 minutes, so this task's first commit was made while it ran and this line was completed in a later one). Its contract moved to `docs/history/contracts/`.
- **The medal (games/some-thingies/index.html, MEDAL only):** ribbon (5.4, 19) to (6.8, 20.4) to (8.2, 19), disc at (6.8, 20.9) r 1.5 (was r 2). Its box, strokes included: x 4.85 to 8.75, y 18.45 to 22.70. Nearest boxes: the moustache ends at y 18.23 (0.22 clear), the happy mouth starts at x 9.00 (0.25 clear). The disc's centre is 0.3 inside the body's edge; the disc overhangs it by 1.2. No CSS change.
- **scripts/verify-some-thingies.py:** medal-clear, inside check_thingies (so at every place it already looks: plates, conga, array, crowds), and all ten colours required in a Pro crowd of 55 and 125. Plant caught: main's MEDAL ("crowd grown 1280x720 (1 in the crowd): medal-clear: a thingy of colour 1 (bow): the medal ..."). Local: the first full run (52 min) caught all 29 plants and failed only on my check measuring undrawn thingies (hidden copies of the Stage 4 character: empty boxes); fixed (an undrawn thingy is skipped), then both marking units, scenes, the six crowd units and the plant re-run: 0 fails, 1,476 plays marked, 505 s.
- **Phone fit (scratch --out, the footer precheck skipped for the normal run as before):** normal PASS, Aa WARN at 320 (the recorded exception), laptop PASS; no known-failures entry.
- **For Jon:** the medal is low on the body's left, nearer the hip than the chest, and smaller. The box rule leaves only that corner (left of the mouths' boxes at x 9.0, below the moustache's at y 18.2); /updates/ says "on their chests", the contract's words.
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task's close-out.

## 2026-12-01 (cloud): HIGHER-POWER-PAIRS-BIG (Higher Power: Pairs is a big-screen game with big, readable cards; on a phone it is greyed out and says why; `docs/handover/contracts/2026-12-01-higher-power-pairs-big.md`)

Claude Code (cloud), a fresh session, branch `claude/clever-noether-dksqd3` from main e3aa521. Small tier (merge on green).
- **Close-out, HIGHER-POWER-PAIRS:** [#959](https://github.com/OrthogonalMaffs/maffsgames/pull/959) (head b38534c) squash-merged 1 Dec 13:51 UTC as 735cade. merge-pr.py's last line is not recoverable (a fresh container). Read by `gh api` this session: main on 735cade check-site 46660898945 success on attempt 2, phone-fit-full 46660898883 success (first attempt) and pages 46660892863 success. **Flake (1 Dec):** check-site 46660898945 attempt 1 was red only in Content verifiers 27: pip's download of esprima's build dependencies was cut off ("Connection broken: IncompleteRead"), no test ran; rerun, attempt 2 GREEN. Its contract moved to `docs/history/contracts/`.
- **The gate (games/higher-power/index.html):** `pairsOffered()` is true at 600 px wide and 500 px tall or more. Below it `syncPairsOffer()` disables the Pairs button (the attribute and aria-disabled), puts the contract's line in #modeDesc and selects Higher or Lower; `startGame()` with Pairs selected returns to the menu. Run when the menu shows and on a resize while the menu shows; a resize in a Pairs game only re-sizes the grid.
- **The grid:** `sizePairsGrid()` sizes the cards from the window (up to 1400 px wide, the last row above the fold, at most 220 px each way), and the Pairs screen is as wide as its cards. #959's phone rules and the 359 px block are out.
- **The text:** `fitPairText()` gives each card the largest size it holds, 24 px down to 14 px. A card that is only `\text{...}` is plain text in the page font (21 cards); the rest stay KaTeX. Words wrap at spaces; maths breaks only after = or the approximately-equals sign, or after + where two lines give larger text (al_40's four-term sum). The tick is a 16 px badge centred on the card's corner, outside the text's box.
- **Figures (verifier, 240 faces a size; card w x h, smallest text):** normal 768x1024 176 x 168, 23 px; 1024x768 190 x 149, 23 px; 1280x720 183 x 137, 22 px; 1366x768 199 x 149, 24 px; 1920x1080 220 x 220, 24 px. Aa 768x1024 176 x 165, 14 px; 1024x768 190 x 145, 15 px; 1280x720 177 x 133, 14 px; 1366x768 193 x 145, 15 px; 1920x1080 220 x 220, 19 px. The last card ends 2 to 30 px above the fold at every size.
- **scripts/verify-higher-power.py:** Pairs fit is replaced by Pairs gate and Pairs big (in the docstring); three new plants caught (main's 8.4 px text, the 600 px cap, the threshold removed), 13 in all. Local: PASS, 128 s (was 92 s).
- **Phone fit (scratch --out, the footer precheck skipped for the normal run as before):** normal 518 at each size; Aa 568 (WARN at 320, the recorded exception); laptop 492 / 680 and 492 / 728. No known-failures entry.
- **Decided for you:** (1) at 768x1024 the grid is 4 columns of 5 rows: in Aa "MISSISSIPPI" needs 153 px at 14 px, and five cards across a 768 px window leave 123 px, so 5 x 4 cannot hold gcse_05 at the floor there; the page picks whichever of 5 x 4 and 4 x 5 gives the larger card. (2) Cards are up to a third longer one way than the other where the window has room that way (183 x 137 at 1280x720): square cards there cannot hold gcse_05 or ks3_31 at 14 px in Aa. (3) On the Pairs screen the back link's margin and the HUD's padding are smaller, for 10 px more a row. (4) A window too short for 110 px rows scrolls instead of squashing the cards.
- **For Jon or Project Claude:** (1) on a phone #modeDesc now holds only the Pairs line, as the contract words it, so Higher or Lower's own description, with "If the two are equal, either answer is right" (s1-008), is not on a phone's start screen. Keeping both lines puts Play 3 px below the fold at 375x667 in Aa (630 / 627; with the contract's wording 505). (2) Between the threshold and the sizes checked, Pairs is offered but not proved: at 600 px wide a card's text box is 89 px and the longest number needs 96 px at 14 px, so it runs over its card's edge (in Aa more cards do, up to about 890 px wide in landscape).
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task's close-out.

