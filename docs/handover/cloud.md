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

## 2026-12-10 (cloud): D-BY-DX-SR38 (SR-38, personality by level; d by dx's look and LINES settled; Art (Chat) #1025; `docs/handover/contracts/2026-12-10-d-by-dx-sr38.md`)

Claude Code (cloud), branch `claude/d-by-dx-sr38-179690771127659` from main 93f0a53 (a new branch: #1022's branch is merged and the contract forbids force-push). Small tier: merge on green.
- **Step 0:** close-out of AA-PHONE-FOLD in the first commit (its entry below).
- **Step 0a, STOP IF hit:** #1025 (Art (Chat), Geometry and Trigonometry covers, head 60536d1) changes 93 files against main, all under `docs/art/covers/` (with #1023 and #1024, which it is built on); its Gate (check-site 48548907146, phone-fit-full 48548907142) was green. Marked ready and its base set from codex/art-cover-statistics to main (no branch changed). merge-pr.py refused, exit 1: "REFUSED #1025: main gained 93f0a53 ... after this PR's Gate started ...: merge main into the branch and let the checks re-run". That needs a push to `codex/art-cover-geometry`, not this lane's branch, so not done; #1023 and #1024 left open. Jon, 10 Dec: leave #1025 alone (no merge of main into its branch, no merge): it stops here, unmerged, superseded by [#1026](https://github.com/OrthogonalMaffs/maffsgames/pull/1026), which holds all four art batches (merging #1025 first would make #1026 conflict in covers.json, as Project Claude tested); the art merge moves to the next contract, via #1026. #1025 is left ready for review with its base on main, as this task set it.
- **Steps 1-4:** SR-38 after SR-37 in canon §0.3, word for word; d by dx's two comments (:29 and the LINES comment) replaced, the page otherwise unchanged; roster row 117 signed off 2026-12-10; todo D-BY-DX rewritten to the listing and D-BY-DX-GROW added after it, the finished part in `docs/history/todo-done.md`.
- **Step 5:** check-look-signoff, check-warn-lists, check-todo-trim, check-context-size, check-canon-rooms, check-canonical-links; verify-d-by-dx-why.py in full: PASS (every plant caught). Gate on 4d59e3c: check-site 48555868952, phone-fit-full 48555868863, both success.
- **Done (close-out by LIST-TWO-DEC, 10 Dec):** [#1027](https://github.com/OrthogonalMaffs/maffsgames/pull/1027) squash-merged as d712d44 by `merge-pr.py 1027 --watch --wait 3600`, exit 0, its last line "main d712d44 run 48561613097: GREEN". Main's runs on d712d44, each confirmed with gh api, attempt 1: check-site 48561613097, phone-fit-full 48561613126, pages 48561612007, all success. #1025 left unmerged (merge-pr.py's refusal; Jon: superseded by #1026). Contract moved to `docs/history/contracts/`.

## 2026-12-10 (cloud): AA-PHONE-FOLD (fold.css's phone fold: Aa on a phone folds the feedback as a short screen does; Base 60 first; `docs/handover/contracts/2026-12-10-aa-phone-fold.md`)

Claude Code (cloud), branch `claude/tender-hamilton-59u9o2` from main f525b18. Shared tier: Gate green, then "Ready for architect review"; no merge until Project Claude has reviewed and Jon says merge.
- **Step 0:** #1021 merged and #1020 closed (WARN-LISTS entry below); close-out of WARN-LISTS (#1018) in this branch's first commit.
- **PR:** [#1022](https://github.com/OrthogonalMaffs/maffsgames/pull/1022). The component (fold.css, fold.js's new block), Base 60's adoption, six "fold" verifier units and two fold.css plants are in; canon §7.6.1, todo AA-PHONE-FOLD-ADOPT, roster row 116 and /updates/ done. Non-adopters (venn-diagrams-again, whose-side-are-you-on) byte-identical at 375x667 normal and Aa (12 screenshots).
- **CI's figures, run 48524773713 (head d7e8394):** Aa at 375x667, 24 items over before, 0 after; at 320x568, 76 before (49-156 px), 70 after (25-79 px), but 16 items (s1a-255 and others at 74) ended 75 px, 1 px lower than listed (STOP IF; within the verifier's 2 px). Cause: in a preview Next reads "See results →", so "Working" wraps to its own line, 57 px with its top margin. Fixed in fold.css: the row bottom-aligned, the control's top margin dropped (46 px on its own line; still level with Next beside it). Locally those items rose 11 px. The list is re-taken from the next run.
- **STOP IF, resolved by Jon (10 Dec, "a please": fix (a)):** fold.css's max-height:600px is a new breakpoint for four MIGRATED pages that import it (maffscards, surd-simplifier, equatle, some-thingies), so check-large-screen.py --static read their data/large-screen.json entries as not current (run 48524773713, Content verifiers 128 and 129). The four entries regenerated with measure-large-screen.py --only (93ba43f): each gains `["height","le",600.0]` in thresholds; need and need_aa unchanged (535/540, 816/830, 691/686, 691/735); no page tags changed. --static PASS. Fix (b), the check comparing only thresholds inside its grid, stays the class fix for later (not in this PR).
- **CI's figures after the fix, run 48529153304 (head b0272a4):** Aa at 375x667, 24 items over before, 0 after (the key removed from KNOWN_AA_OVER); at 320x568, 76 before (49-156 px), 70 after (14-68 px), none higher than listed; six now fit (s2a-1230pm, s2a-1245pm, s3a-0825-0910, s3a-0955-1040, s3a-1135-1220, s3a-1525-1610). KNOWN_AA_OVER rewritten from that run (2898927); todo BASE60-AA-FOLD rewritten to the 320x568 remainder.
- **Step 5:** measure-phone-fit --aa for Base 60 PASS locally (Next 496/528 at 320x568, 595/627 at 375x667); normal mode's footer pre-check fails on index.html, prime-or-composite and parents/fractions at 810 px identically on main in this container (pre-existing, local; CI is the authority). check-large-screen --only its-just-base-60-bruv PASS (Chromium; Firefox and WebKit not installed here). Gate on 93ba43f: check-site 48535976598, phone-fit-full 48535976558 (aa, laptop, normal, contrast both), all success.
- **Review:** Ready for architect review at 0d9b072 (Gate: check-site 48540545129, phone-fit-full 48540545125, both success); Project Claude approved 0d9b072 and Jon said merge, 10 Dec.
- **Done (close-out by D-BY-DX-SR38, 10 Dec):** [#1022](https://github.com/OrthogonalMaffs/maffsgames/pull/1022) squash-merged as 93f0a53 by `merge-pr.py 1022 --watch --wait 3600`, exit 0, its last line "main 93f0a53 run 48549248463: GREEN". Main's runs on 93f0a53, each confirmed with gh api, attempt 1: check-site 48549248463, phone-fit-full 48549248459, pages 48549246187, all success. Contract moved to `docs/history/contracts/`.
- **Decided for you:** (1) #1021's base was #1020's branch; merge-pr.py refuses a PR not on main, so its base was set to main (no branch changed). (2) "Working" sits beside Next on one line (.maffs-fb-row, the .maffs-ref-row pattern), with aria-controls naming the working; above Next it saved about 7 px. (3) Base 60 keeps its own short-screen hide of the picture; the component moves it after Next in Aa on taller phones. (4) fitCuckoo's reach() and pick() share one markOpt(); reach()'s Next footprint carries Next's label and box and is appended after the control, so the clone wraps as the screen does. (5) The ci-shards description names the fold units and plants; its other fields unchanged. (6) The control's label is "Working" (fits beside "Next →" at 320 px in Aa; "Show the working" did not). (7) The 75-vs-74 items: the row bottom-aligned and the control's top margin dropped, rather than raising the listed figures.

