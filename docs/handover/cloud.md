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

## 2026-12-01 (cloud): HIGHER-POWER-PAIRS (Higher Power: Pairs fits one screen with every card readable, and long descriptions wrap on laptops; `docs/handover/contracts/2026-12-01-higher-power-pairs.md`)

Claude Code (cloud), branch `claude/dazzling-lovelace-tmr8wr` from main a869370. Small tier (merge on green).
- **Close-out, UPDATES-MONTHS:** [#958](https://github.com/OrthogonalMaffs/maffsgames/pull/958) (head 5795b41) squash-merged 1 Dec as c1b0a51 by merge-pr.py; its last line: "main c1b0a51 run 46651042849: GREEN". Confirmed by `gh api`: main on c1b0a51 check-site 46651042849, phone-fit-full 46651042753 and pages 46651039280, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **Wrap (games/higher-power/index.html):** the `.katex .base` wrap rule is out of the phone block and covers Pairs faces; `renderPairsGrid()` calls `letTextWrap()`; `overflow:hidden` is off the Pairs face. Higher or Lower at rest against main (sha256): at 1280x720, 1366x768 and 768x1024 only ks3_31 and gcse_34 changed (both spilled on main; gcse_05 too in Aa); phones identical.
- **Pairs layout:** square cards (were 3:4); the HUD's margin .5rem and none above the grid. Phones: 4 columns, gap .25rem, face padding 3 px. Aa on phones: 3 columns of 62 px rows (the longest number, 635,013,559,600, is 86 px wide in Aa); Aa under 360 px wide: 2 columns of 50 px rows. No text smaller. Last card / fold: normal 503/528, 571/627, 590/804, 620/680 (1280x720), 620/728; Aa 614/627, 614/804, 634/680, and 692/528 at 320x568 (the exception: the grid starts at 156).
- **scripts/verify-higher-power.py:** Pairs fit (240 faces a size, 9 sizes) and card fit at the two laptop sizes; three new plants caught. Local: PASS, 92 s (was 58 s).
- **Phone fit (scratch --out, footer precheck skipped as before):** normal 518 at each size; Aa 568; laptop 492 / 680 and 492 / 728. No known-failures entry.
- **Decided for you:** (1) Aa under 360 px gets 2 columns (10 rows): 3 columns leave 0.5 px to spare for the longest number. (2) Aa at 601 px wide: ks3_33, ks3_35, ks3_36 and al_15 also changed; on main their text ran into the face's padding, now it wraps. (3) Pairs fit also runs at Aa 1280x720.
- **Found, not fixed:** on a matched Pairs card the green tick (top right) can sit over the end of a long first line (ks3_31 at 320 px).
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task's close-out.

## 2026-12-01 (cloud): UPDATES-MONTHS (/updates/ gets December 2026, and a check that a dated entry sits under its month; `docs/handover/contracts/2026-12-01-updates-months.md`)

Claude Code (cloud), branch `claude/dazzling-lovelace-tmr8wr` from main c0f408c. Small tier (merge on green).
- **Close-out, HIGHER-POWER-REVEAL:** [#957](https://github.com/OrthogonalMaffs/maffsgames/pull/957) (head 13ff4fc) squash-merged 1 Dec as 0312873 by merge-pr.py; its last line: "main 0312873 run 46638431904: GREEN". Confirmed by `gh api`: main on 0312873 check-site 46638431904, phone-fit-full 46638431930 and pages 46638430391, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **The page:** `<section class="month" id="2026-12">` above November's, one New list holding the two 1 Dec Higher Power lines, wording unchanged, no intro (Jon's). November now starts at 30 Nov.
- **scripts/check-updates-months.py** (new; one line in the workflow's Site-wide checks, after Links): rules (a)-(d) in its docstring. The real page passes (4 sections, 129 dated entries, 74 undated); main's page fails on both 1 Dec lines. Self-test: the contract's five plants and two more (an id used twice, a date written another way), each caught, on a small page inside the script through plant_common.py.
- **Decided for you:** the plants use a fixture, not the real page, so they cannot go stale as the page grows; an entry that starts like a date the check cannot read ("1 December 2026:", "31 Nov 2026:") fails and is never guessed; AGENTS.md:81 and the canon §12 entry as the contract words them.
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task's close-out.

## 2026-12-01 (cloud): HIGHER-POWER-REVEAL (Higher Power's hidden card turns over to show its number; `docs/handover/contracts/2026-12-01-higher-power-reveal.md`)

Claude Code (cloud), branch `claude/dazzling-lovelace-tmr8wr` from main d56f394. Small tier (merge on green).
- **Close-out, HIGHER-POWER-PHONE:** [#956](https://github.com/OrthogonalMaffs/maffsgames/pull/956) (head a925360) squash-merged 1 Dec 10:19 UTC as d743c67. merge-pr.py's last line is not recoverable here (a fresh container; the merging session's output is not on GitHub). Read by `gh api` this session: PR head check-site 46622442085 and phone-fit-full 46622441700, success; main on d743c67 check-site 46625365141, phone-fit-full 46625365313 and pages 46625363113, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **The card (games/higher-power/index.html):** the "?"-only face is gone. The right card's second face (`.hol-card-reveal`, styled as the front) is the pre-rotated one; `revealRightCard()`, called by `holAnswer()`, draws the expression and value on it and adds `.flipped`. Timing, the 1800 ms and 2000 ms waits and the phone heights are unchanged. At rest 125 cards at 1280, 768, 601 and 390 px wide, normal and Aa, are pixel-identical to main (sha256).
- **scripts/verify-higher-power.py:** the reveal check (in the docstring); card fit now measures the face turned to the viewer. On main's page the reveal check fails ("it shows ?"). Local: PASS, 58 s (was 15 s).
- **Decided for you:** (1) the revealed face's label is empty, as the at-rest face's is (renderHOLCards blanks "Hidden"); a word there is Jon's. (2) Every card is turned with reduced motion (instant), and the first card of each level with motion (waiting out 0.6 s): all 125 with motion would add about 5 minutes. (3) When the next pair is drawn the card turns back with the old value still on the face turning away.
- **Phone fit (this container, scratch --out):** normal 518 / 528, 518 / 627, 518 / 804; Aa 568 at each size (WARN at 320, the recorded exception): as #956. No known-failures entry. The footer precheck fails here on main too; the normal run used a scratch wrapper skipping only that.
- **Found, not fixed:** `scripts/check-answer-lock.py:1041` cites this page's lines 604-607 for the game-over timer; it is at 625-629 now (622-626 on main).
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task's close-out.

