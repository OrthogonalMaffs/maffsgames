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

## 2026-12-02 (cloud): LARGE-SCREEN-AA-REFRESH (the large-screen layer follows Aa, a second height need measured in Aa, and tells the page when the zoom changes; `docs/handover/contracts/2026-12-02-large-screen-aa-refresh.md`)

Claude Code (cloud), a fresh session, branch `claude/eloquent-pasteur-6esqxt` from main 720728d. Medium tier (merge on green).
- **Close-out, LARGE-SCREEN-ZOOM-HELPER:** [#967](https://github.com/OrthogonalMaffs/maffsgames/pull/967) (head d04060d) squash-merged 2 Dec 10:30 UTC as 94024de by merge-pr.py; its last line (the contract's quote): "main 94024de run 46861845279: GREEN". Read by `gh api` this session, main on 94024de: check-site 46861845279, phone-fit-full 46861845443 and pages 46861841873, each success, first attempt. Its contract moved to `docs/history/contracts/`. (#968, the other cloud session's, is not closed out here: the contract names #967 only.)
- **Next:** the layer, the measurement in Aa, the check's Aa units.

## 2026-12-02 (cloud): ITS-ON-SALE-FIXES (It's on Sale!: Stage 5 scientific, stages 1-4 non-calculator, the thousands comma, the stickers on the window, plain price tags, one new line; `docs/handover/contracts/2026-12-02-its-on-sale-fixes.md`)

Claude Code (cloud, the second cloud session), branch `claude/busy-archimedes-44d9b2` from main 8155b62. Medium tier (merge on green). No close-out in this task (the contract).
- **Done on the branch (steps 2, 3, 5-10):** stages 1-4 "Non-calculator", no calculator mounted, friendly questions only (read from each question; 9 friendly slots in stages 1-3 and 7 in stage 4, so a run is made up to 10 with a second question from a slot on different numbers); Stage 5 "Scientific calculator required" with the power key; stickers at 57.2/23.6, 42.6/23.5, 47.5/55, 33/59.5 (% left/top); plain tags; the new line. Verifier: 34 plants caught. Large-screen need still 458.
- **STOP IF hit, step 4, then Amendment 1 (Jon, 2 Dec, in the session; in the contract file):** `percentages-money-tex.js` split "£1,250 − £125 = £1,125" at the comma; Jon allowed it and `verify-feedback-teaches-money-pies.py`'s mirror to read grouped thousands. The 6 P's bank: 8 of 60 items' text changed, commas only.
- **Decided for you:** in Aa the header badge is not letter-spaced (12.2 px at 340 px and under), so "Scientific calculator required" stays on one line on a phone.
- **Verifier:** 36 plants caught. **Next:** the Gate; merge-pr.py; main's runs.
## 2026-12-02 (cloud): LARGE-SCREEN-ZOOM-HELPER (one conversion from screen px to page px in the large-screen layer, `MaffsLargeScreen.zoom()` and `toPage()`; rule 8 forbids any other reading of the zoom; `docs/handover/contracts/2026-12-02-large-screen-zoom-helper.md`)

Claude Code (cloud), a fresh session, branch `claude/zen-clarke-l65e6b` from main 8155b62. Medium tier (merge on green).
- **Close-out, LARGE-SCREEN-RULE:** [#966](https://github.com/OrthogonalMaffs/maffsgames/pull/966) (head 2fb7c29) squash-merged 1 Dec 23:55 UTC as 9f4004c by merge-pr.py; its last line, as its watch printed it (the contract's quote): "main 9f4004c run 46774283684: GREEN". Read by `gh api` this session, main on 9f4004c: check-site 46774283684, phone-fit-full 46774283679 and pages 46774281973, each success, first attempt. The merged commit's title says "nine games join" where eight joined (the PR body is right; history is not rewritten). Its contract moved to `docs/history/contracts/`.
- **The layer:** `MaffsLargeScreen.zoom()` (the zoom applied, 1 when none) and `toPage(px)`; nothing else in it changed. Under zoom documentElement.clientWidth and scrollY are in screen px too (measured; the PR has the table).
- **Rule 8** (`check-large-screen.py`, static): a game page or `verify-*.py` that reads the zoom by itself fails (getComputedStyle(...).zoom, the root's style.zoom, currentCSSZoom, `--maffs-large-zoom`). It found the contract's four reads and no other; two plants.
- **Callers moved:** base-60's page and verifier, maffscards' verifier (same value, 192 items the same at seven sizes); Higher Power's `sizePairsGrid()` and `pairsOffered()`; 3-gon's `fitBoard()` (cell 214 px before and after: the column caps it); Some Thingies' verifier (16 px read as 19.2, 96 as 125 before; sizes to the nearest 0.05 page px under zoom, a zoomed box being drawn to 1/64 px).
- **Joined: higher-power** (need 718): Pairs' grid 226 px below the fold at 1920x955 and 367 px at 2560x1310 before; 3 px and 4 px above it after (zoom 1.3, 1.6); unchanged at zoom 1.
- **Left on NOT_YET: some-thingies** (the contract's STOP IF). In Aa at 1920x955 (zoom 1.3, a 1477 x 735 page) its verifier's host units find Next 5 to 24 px below the fold on six Stage 3 items (arrays 10 across, the tallest feedback line); unzoomed there is over 200 px spare, and at 1280x720 in Aa the page already loses it by 9 to 15 px. The need is measured in normal mode only. Its verifier's conversion is kept; 101 on NOT_YET.
- **Found, not fixed:** a page's resize handler runs before the layer applies its new zoom, and nothing tells the page the zoom changed: a window resized during Pairs (1366x650 to 1920x955) leaves the grid 278 px below the fold until the next resize.
- **Amendment 1 (Jon, 2 Dec, in session):** `verify-higher-power.py`, outside the contract's list, is edited: two plants were anchored on the lines 4c converts (the 600 px cap is now 600 px of screen), and its border and tick lengths are multiplied by the zoom where laid against a box. A card's 150 px minimum at 1920x1080 stays a size on screen.
- **3-gon's hook:** `wrongPair()` after the Stage 3 branch; its verifier plays the hook wrong and right on each stage's first item (a plant: the old order, caught).
- **CI:** 121 units to 134, 20 parts both; the longest part 121 s to about 132 s of unit time (17 s setup, 270 s budget); no rebalance.
- **Next:** PR, Gate, merge-pr.py, main's runs.

## 2026-12-01 (cloud): LARGE-SCREEN-RULE (every game page on the large-screen layer or on a NOT_YET list that only shrinks; canon §7.5.9; the first ten games joined; `docs/handover/contracts/2026-12-01-large-screen-rule.md`)

Claude Code (cloud), a fresh session, branch `claude/great-meitner-44vl9l` from main 503adb3. Medium tier (merge on green).
- **Close-out, ITS-ON-SALE-GAME:** [#964](https://github.com/OrthogonalMaffs/maffsgames/pull/964) (head 56720a8) squash-merged 1 Dec 20:51 UTC as 9e6127d by merge-pr.py; its last line, from that session's own report: "main 9e6127d run 46742485362: RED: Tier 3 (play-through) shard 2/4, Gate (every job passed)" (exit 1: it judged attempt 1). Read by `gh api` this session: check-site 46742485362 attempt 1 failed only in Tier 3 (play-through) shard 2/4, proof-builder "question 1 threw: Failed to load resource: net::ERR_CONNECTION_CLOSED" (a page #964 does not touch); failed jobs rerun once, attempt 2 GREEN (154/154 jobs success). phone-fit-full 46742485314 and pages 46742483718, each success, first attempt. **Flake (1 Dec):** that Tier 3 network error. Its contract moved to `docs/history/contracts/`.
- **The rule:** `check-large-screen.py` static rules 6 and 7: every numbered roster game page on exactly one of MIGRATED and NOT_YET (OPT_OUT pages are MIGRATED pages, rule 4, so count as MIGRATED); NOT_YET may not gain a page its base lacks (the PR's base read with git show, fail closed). NOT_YET (110 at first) is one string of slugs: ci-deps reads any literal naming a game as a dependency, which would have put every NOT_YET game on this browser check's selection. The roster joins the ci-deps so a new game's PR runs the check. Plants: a page on neither list, a page added to NOT_YET.
- **Routes:** ROUTES variants (another mode, or a look opened by its URL fragment), played by measure-large-screen.py and given their own check units ("<slug>~<variant>"): Higher Power's Pairs (offered from 600x500), #kids on Sums in Disguise and Some Thingies. Equatle one guess a turn; 3-gon Line-up's Stage 3 through ui.rule (its ui.answer throws there, `games/3-gon-line-up/index.html:774`, reported); Like Terms Collector on through its stage screens; Prime or Composite's 66-question session (max_questions); Sums in Disguise's every item unmasked.
- **Joined, eight:** its-on-sale 458, equatle 691, 3-gon-line-up 666, six-sevens-bruv 707, like-terms-collector 607, prime-or-composite 644, free-daily-pizza 659, sums-in-disguise 534 (need, px). Chromium units pass: zoom 1.3 at 1920x955 (equatle 1.25, its max-height:740px) and 1.6 at 2560x1310. **Left on NOT_YET:** higher-power (Pairs' grid 225 px below the fold at 1920x955, 366 px at 2560x1310: sizePairsGrid() sizes from window.innerHeight and clientWidth); some-thingies (passes this check, but the PR's Gate, run 46764376437, failed verify-some-thingies.py in four groups: it measures Sarge, the thingy in glasses and the crowd in screen px at 1920x955 and 1904x864, so under zoom 96 px reads 125 and 16 px reads 19.2; the verifier is outside the contract); venn-diagrams-again and y-so-steep (the contract); 102 in all.
- **Main (1 Dec):** 0d0fb9f (#965, the home lane's EQUATLE-ENTER-NEXT) merged in; Equatle's tag kept, re-measured (691) and its units re-run. **Flake:** main run 46754803519 on 0d0fb9f red on attempt 1 only in Content verifiers 54 (the runner's shutdown signal during the image pull, no check ran); failed jobs rerun once by this lane, attempt 2 GREEN. The PR's Gate run 46764376437 also missed one verify-equatle.py plant ("the Next puzzle button keeps the focus once hidden", at 320x568, where the layer never zooms); caught in three local runs, on the branch's page and on main's; watched on the next Gate.
- **CI:** 58 units to 121 (the part figures below were worked out at 135, before some-thingies left; they only fall); the next repack chooses 23 parts, longest about 119 s. Until main times the new units the PR and main's first run keep 10 parts, about 217-302 s each locally (a budget warning, not a failure; timeout 360 s).
- **Next:** PR, Gate, merge-pr.py, main's runs.

## 2026-12-01 (cloud): ITS-ON-SALE-GAME (It's on Sale! rebuilt as Mr Dealz's shop: four prices a question, every plausible named mistake kept; `docs/handover/contracts/2026-12-01-its-on-sale-game.md`)

Claude Code (cloud), a fresh session, branch `claude/pensive-mayer-evhu0l` from main 53df4b1. Medium tier (merge on green).
- **Close-out, ITS-ON-SALE-BANK:** [#962](https://github.com/OrthogonalMaffs/maffsgames/pull/962) squash-merged as eb36a1e by merge-pr.py; no last line (its watch was stopped at a 10-minute limit while check-site was queued, the lane's report of 1 Dec 19:28). Read by `gh api` this session: main on eb36a1e check-site 46707378780 (152 jobs, every one success; the contract said 100), phone-fit-full 46707378878 and pages 46707376404, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **The generator:** `keepSlips()` keeps every candidate that passes, at least three, with rule (iv): a stage 1 amount off is under the price, a stage 3 slip on a sale under 100%. Stage 3's re-pick runs on (i)-(iv). Over 200 seeds a slot no slot falls short; only stage 3 slot 2 changes (67 of 200 re-picked). The 6 P's bank: 60 questions, slips 180 to 238 (by stage 36/36/36/36/36 to 50/46/37/57/48); 3:1 loses pounds_as_percent 160% (£160 off £800), 3:2 moves from £400 (100% off) to £240. Both #962 findings fixed.
- **The picture:** b84a307's PNG (sha256 4458…be9d, checked) cropped to 1697 x 926, Lanczos to 1600 x 873, WebP q80: `games/its-on-sale/assets/start.webp`, 337,090 bytes, sha256 f41352c1…f0b3. Corner looked at: no mark.
- **Next:** play checks, phone fit (normal, Aa), the Gate, merge.

