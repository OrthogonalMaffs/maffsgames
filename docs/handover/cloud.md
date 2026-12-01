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

## 2026-12-01 (cloud): HIGHER-POWER-REVEAL (Higher Power's hidden card turns over to show its number; `docs/handover/contracts/2026-12-01-higher-power-reveal.md`)

Claude Code (cloud), branch `claude/dazzling-lovelace-tmr8wr` from main d56f394. Small tier (merge on green).
- **Close-out, HIGHER-POWER-PHONE:** [#956](https://github.com/OrthogonalMaffs/maffsgames/pull/956) (head a925360) squash-merged 1 Dec 10:19 UTC as d743c67. merge-pr.py's last line is not recoverable here (a fresh container; the merging session's output is not on GitHub). Read by `gh api` this session: PR head check-site 46622442085 and phone-fit-full 46622441700, success; main on d743c67 check-site 46625365141, phone-fit-full 46625365313 and pages 46625363113, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **The card (games/higher-power/index.html):** the "?"-only face is gone. The right card's second face (`.hol-card-reveal`, styled as the front) is the pre-rotated one; `revealRightCard()`, called by `holAnswer()`, draws the expression and value on it and adds `.flipped`. Timing, the 1800 ms and 2000 ms waits and the phone heights are unchanged. At rest 125 cards at 1280, 768, 601 and 390 px wide, normal and Aa, are pixel-identical to main (sha256).
- **scripts/verify-higher-power.py:** the reveal check (in the docstring); card fit now measures the face turned to the viewer. On main's page the reveal check fails ("it shows ?"). Local: PASS, 58 s (was 15 s).
- **Decided for you:** (1) the revealed face's label is empty, as the at-rest face's is (renderHOLCards blanks "Hidden"); a word there is Jon's. (2) Every card is turned with reduced motion (instant), and the first card of each level with motion (waiting out 0.6 s): all 125 with motion would add about 5 minutes. (3) When the next pair is drawn the card turns back with the old value still on the face turning away.
- **Phone fit (this container, scratch --out):** normal 518 / 528, 518 / 627, 518 / 804; Aa 568 at each size (WARN at 320, the recorded exception): as #956. No known-failures entry. The footer precheck fails here on main too; the normal run used a scratch wrapper skipping only that.
- **Found, not fixed:** `scripts/check-answer-lock.py:1041` cites this page's lines 604-607 for the game-over timer; it is at 625-629 now (622-626 on main).
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task's close-out.

## 2026-12-01 (cloud): HIGHER-POWER-PHONE (Higher Power's Higher or Lower cards hold their numbers on phones, and Higher and Lower sit above the fold; `docs/handover/contracts/2026-12-01-higher-power-phone.md`)

Claude Code (cloud), branch `claude/exciting-fermi-nkimyx` from main 387ccbc. Small tier (merge on green).
- **Close-out, DAILY-RECORD:** [#955](https://github.com/OrthogonalMaffs/maffsgames/pull/955) (head abf9efc) squash-merged 30 Nov 22:40 UTC as 36ce612. merge-pr.py's last line is not recoverable here (a fresh container; the merging session's output is not on GitHub). Read by `gh api` this session: PR head check-site 46525398721 and phone-fit-full 46525398846, success; main on 36ce612 check-site 46529431985, phone-fit-full 46529432261 and pages 46529429921, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **The cards (games/higher-power/index.html, the phone block):** a stacked card is `flex:none` with a height of its own, 148 px (Aa 166 px): the tallest face any card needs is 147.6 px (ks3_31 at 320 wide, its description on three lines) and 165.1 px in Aa. Spacing trimmed on phones only: the face's padding 1.2rem to .5rem 1rem and gap .6rem to .4rem, the area's gap .8rem to .6rem and margin 1rem to .6rem. No text or button smaller (Higher: 120 x 46 px before and after).
- **Decided for you (not in the contract's root cause):** a second cause of the spill. Four descriptions are wider than a phone card (ks3_31 530 px in a 252 px face; gcse_34, gcse_05, and ks3_35 in Aa) and ran off both sides, because KaTeX writes the spaces inside `\text{}` as no-break spaces, which no CSS can wrap. `letTextWrap()` (called on the two expressions as they are drawn) makes the spaces between words ordinary ones, and the phone block lets `.card-expr .katex .base` wrap. Desktop is unchanged: 125 cards at 1280, 768 and 601 px wide are pixel-identical to main (sha256 of each screenshot). The values need no wrapping: every one is on one line at 320 (the widest 178 px, Aa 213 px, in 252 px).
- **scripts/verify-higher-power.py, card fit:** 125 cards (the three levels and RAZOR_PAIRS's own five) as the left and the revealed right card, at 320x568, 375x667 and 390x844, normal and Aa, in the real text faces: the face fills its card; label, expression and value (every KaTeX box) inside the face; the face at least as tall as its content; the value on one line; the flip turns the card. Plant (main's phone rule back) caught; without the wrap rule it fails on ks3_31, gcse_34 and gcse_05 (by hand). Local: PASS, 15 s.
- **Phone fit (measure-phone-fit.py --only higher-power, this container):** normal, last option 518 / 528, 518 / 627, 518 / 804 (was 625 at each); Aa 568 / 627 and 568 / 804 (was 639), and at Aa 320x568 the options start above the fold (WARN, the recorded exception). Both higher-power entries are off `scripts/phone-fit-state.json`. Start screen (report only, unchanged): normal, the picker ends at 332 and Play at 434 at each size; Aa 463 and 564 at 320 (Play under the 528 fold), 443 and 545 at 375 and 390. Its footer-width precheck fails in this container on main too (810 px: scroll 811), so the normal run used a scratch wrapper skipping only that; CI's phone-fit run is the proof.
- **Found, not fixed (for Jon and Project Claude):** (1) on main, at every width, answering turns the right card to its "?" back, so the value just revealed is never seen (the front face holds the expression and value; `.flipped` shows the back). The card-fit check measures boxes, not which face shows. (2) On a laptop ks3_31's description is 530 px on a 320 px card and runs under the right card (unchanged here, desktop is out of scope). (3) The back face's `?` has class `card-q`; the CSS styles `.card-pattern`. (4) Pairs, one KS3 deal, not changed: at 320x568 the HUD is 66-131 and the grid 147-617 against a 528 fold (Aa 161-631); at 375x667 the grid is 147-709 against 627 (Aa 161-723); no sideways scroll; 1 to 6 of the 20 cards hold content wider than the card, cut by its `overflow:hidden`. (5) `docs/todo.md` row HIGHER-POWER-PHONE is not rewritten: the contract puts docs/todo.md under DO NOT TOUCH, so the home lane's next docs PR owes that move.
- **Next:** Gate, then merge-pr.py; the merge and main's runs go in this entry.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-11-30 (cloud): DAILY-RECORD (Jon's running record under his Today's deal line on MaffsCards, from a history kept in daily.json; `docs/handover/contracts/2026-11-30-daily-record.md`)

Claude Code (cloud), branch `claude/elegant-cray-tbjbx0` from main 07da94b. Medium tier (merge on green).
- **Close-out, VENN-DIAGRAMS-AGAIN-BUILD:** [#953](https://github.com/OrthogonalMaffs/maffsgames/pull/953) (head d0a6594) squash-merged 30 Nov 13:04 UTC as ae9fa2d. merge-pr.py's last line is not recoverable here (a fresh container; the merging session's output is not on GitHub). Read by `gh api` this session: PR head check-site 46419675900 and phone-fit-full 46419675634, success; main on ae9fa2d check-site 46424770716, phone-fit-full 46424770747 and pages 46424770839, each success, first attempt. Its contract and Amendment 1 moved to `docs/history/contracts/`.
- **art/3-gon-line-up-start NOT deleted (contract step 1):** main's games/3-gon-line-up/assets/start.webp has sha256 d45f9b1157f29b88cb496149f64c16e2f29d420f4d392fdaacfddd3fbb80096c, as STOP IF (0) requires; `git push origin --delete art/3-gon-line-up-start` was refused (HTTP 403) and so was REST `DELETE git/refs/heads/art/3-gon-line-up-start` ("Write access to this GitHub API path is not permitted through this proxy"): this session may push only its own branch. Not retried, no other route. The branch (tip e43774c) is still there for Jon to delete on GitHub (Branches page), approved by him 30 Nov 12:23.
- **The history:** git (unshallowed) gives, last committed version per date, 26 Nov lost 19, 27 Nov won 15, 29 Nov won 10, 30 Nov won 12, and 25 Nov all nulls: exactly the contract's. daily.json gains `history` with those four; today's fields unchanged.
- **scripts/set-maffscards-daily.py:** a good run reads the file's history (missing or not a list: empty; an entry breaking the rules dropped with a NOTE), takes out its own date's entry, adds today's, sorts by date; a refusal writes nothing. `--check`: exactly date, result, rounds, line and history; every entry valid, no date twice, in order; today's entry equal to today's fields when they are not null. Self-test PASS (planted history cases included).
- **The page:** `<p class="dd-record" id="ddRecord">` after #ddRounds, textContent only, shown every day; jonRecord() computes the line (half-up whole percentage; mean of winning rounds; from 20 deals and 4 wins the median, IQR by halves, best and longest streak). fitArt unchanged; the record is part of the no-result panel it measures.
- **The verifier:** py_record() recomputes every figure with Fractions; 16 histories x a played and a not-played day; the art unit gains two states with the longest record (999 deals, 165 characters), its no-result baseline now per state with that state's history; dailyfit two files with it; five plants. Local (CI's full hinting): dailyui, dailyfit and art PASS; dailyplants 12 of 12 caught. With the record at its longest on a no-result day, no control moves under the fold at any size; at 1280x720 and 1920x1080 a 240-character line plus the longest record puts Main deck and All 48 under the fold (reported, never failed: the existing rule for a long line).
- **Next:** Gate, then merge-pr.py; the merge and main's runs are recorded by the lane's next task.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

