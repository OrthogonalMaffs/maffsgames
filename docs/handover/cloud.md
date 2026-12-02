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

## 2026-12-02 (cloud): Y-SO-STEEP-REDESIGN (Y So Steep? teaches the line: after every marked answer the correct line, its intercept, a rise-over-run triangle and the given points or line, drawn by the shared plotter, which gains points and segments; two columns on a large screen; Jon's start picture; `docs/handover/contracts/2026-12-02-y-so-steep-redesign.md`)

Claude Code (cloud), branch `claude/gallant-pascal-6l58ft` from main 6c9fd2f. Medium tier (merge on green; the game stays unlisted).
- **Close-out, VENN-LIST:** [#975](https://github.com/OrthogonalMaffs/maffsgames/pull/975) (head eb1f1a3) squash-merged 2 Dec 20:30 UTC as 58e9615 by merge-pr.py: "MERGED #975 (squash, 58e9615). main head 58e9615. Judged: run 46954265946", its last line "main 58e9615 run 46964186573: GREEN" (both the contract's quotations). Read by `gh api` this session, main on 58e9615: check-site 46964186573, phone-fit-full 46964186483 and pages 46964182857, each success, first attempt. Its contract moved to `docs/history/contracts/`.
- **Next:** plot.js's points and segments with their tests, then the page, the picture, the layer and the verifier.

## 2026-12-02 (cloud): VENN-LIST (Venn Diagrams AGAIN? listed in the Resit Fluency Strand: portal KS3 and GCSE, Essentials, sitemap, spec map, hub, The 6 P's HCF and LCM, /updates/; `docs/handover/contracts/2026-12-02-venn-list.md`)

Claude Code (cloud), branch `claude/zealous-noether-ck2xie` from main d4300f3 (b438df5 plus the timings commit). Small tier (merge on green). Jon approved listing 2 Dec 2026, 19:42 ("yes this is much better and more playable. I'm happy to list this game now"), and 19:43 ("just launch as is please, we can take a look at humour later").
- **Close-out, VENN-DIAGRAMS-AGAIN-REBUILD:** [#972](https://github.com/OrthogonalMaffs/maffsgames/pull/972) (head 839873e) squash-merged 2 Dec 19:38 UTC as b438df5 by merge-pr.py: "MERGED #972 (squash, b438df5). main head b438df5. Judged: run 46947103671" (the contract's quotation). Read by `gh api` this session, main on b438df5: check-site 46954265946, phone-fit-full 46954266195 and pages 46954262950, each success, first attempt. The watch's last line is not in this session's context; the contract was sent on it printing GREEN, and by the script's format it reads "main b438df5 run 46954265946: GREEN", which the run's result agrees with. Its contract moved to `docs/history/contracts/`.
- **Listing (Base 60's form):** portal cards last in KS3 and GCSE (both sections in listing order, newest last), New badge 2026-12-02, the description and keywords from `data/games.json`, the hook the start screen's subtitle; /essentials/ in Number after Prime Sprint (both N4), "One level", `data-calc="both"` as Take a Walk (a by-stage game); spec map N4 row; sitemap after Base 60; hub row stage-1..stage-7 after Base 60, with a LEVEL_OVERRIDES entry; roster row 119 to Resit Fluency Strand (9), Unlisted (10), the Listed note; notes in audit-register.py and check-theme.py, REGISTER.md regenerated; /updates/ and todo VENN-LINES verbatim.
- **The 6 P's:** hcf-lcm's route is venn-diagrams-again at `ks3` (its fallback) with modes stage-2 and stage-4; the regenerated JSON differs only in that route; `gen-exam-topics.py --check` passes.
- **Jon's exception, in the session (2 Dec):** `schools/assets/firebase-leaderboard.js` gains `'stage-6':'Stage 6','stage-7':'Stage 7'` (the coverage check failed: the game already submits those boards, unnamed), and `scripts/check-resit-page.py`'s SUITE gains the slug (the check requires the suite and the page to change together). Both were outside the contract's DO NOT TOUCH; asked before editing.
- **Decided for you:** the roster Description reads "Rebuilt 2 Dec 2026 (#972). Look signed off by Jon, 2026-12-02.", not the contract's "signed off by Jon, 2 Dec 2026.", because check-look-signoff.py reads only "Look signed off by Jon, YYYY-MM-DD."; the 6 P's level `ks3`; the Essentials card line is the /updates/ wording.
- **Local checks:** check-leaderboard-coverage, check-resit-page --static, check-spec-mapping, check-look-signoff, check-theme, check-levels, check-updates-months, check-todo-trim, check-context-size, audit-register: pass. The game's page is unchanged.
- **Next:** PR, Gate, merge-pr.py, main's runs.

## 2026-12-02 (cloud): VENN-DIAGRAMS-AGAIN-REBUILD (Venn Diagrams AGAIN? rebuilt to spec v6: seven stages, region buttons, student-made pairs, a calculator by stage; `docs/handover/contracts/2026-12-02-venn-diagrams-again-rebuild.md`)

Claude Code (cloud), branch `claude/modest-mccarthy-y48cw5` from main 52397d6. Large tier (merge on green; the game stays unlisted).
- **Close-out, LARGE-SCREEN-AA-REFRESH:** [#970](https://github.com/OrthogonalMaffs/maffsgames/pull/970) (head c9c68ce) squash-merged 2 Dec 14:07 UTC as cc0b857 by merge-pr.py. Read by `gh api` this session, main on cc0b857: check-site 46899053781, phone-fit-full 46899054074 and pages 46899050467, each success, first attempt. merge-pr.py's last line is not quoted: this session's context no longer holds the watch's output and the contract does not quote it; by the script's format it reads "main cc0b857 run 46899053781: GREEN", which the run's result above agrees with. Its contract moved to `docs/history/contracts/`.
- **Bank:** `venn(1..7)`, 48 each; pairs at different powers 32, 34, 16, 30, 16, 40 of 48 (stages 1 to 6; all 48 in stage 7); HCF 1: four in stage 3, none elsewhere. `bank()` output hashed before and after: identical; `gen-six-ps.py --check --only hcf-lcm` passes (the whole `--check` cannot run in this container, before or after).
- **Page:** the diagram is one fixed shape scaled in CSS (six places a side, four in the middle), so the script measures nothing; HCF then LCM are typed one box at a time; the calculator is by stage.
- **Decided for you:** no number has more than five prime factors (v5's cap: 64 and 96 are never picked), so a part never needs more than its places; a full part refuses a tile with a message; Stage 5's ladder also offers 11; stage 5 has no HCF-1 pair; a lone `shared_left_out` line for an HCF pick that misses a shared prime; the lines are placeholders for Jon; on a short phone, and a phone in Aa, Stages 6 and 7 put the picture below Next (canon 7.6.1).
- **Verifier:** 51 units (bank, rules, play, 42 fit: 375x667, 1366x768 and 1280x720, normal and Aa), six plants caught. **Layer:** need 655, 692 in Aa; zoom 1.3 at 1920x955, 1.6 at 2560x1310 (Chromium here; CI runs the other engines).
- **Not fitted, reported:** at 320x568 Stages 4 to 7 put the keypad or the feedback past the fold (the gate measures Stage 1, which fits).
- **Local, not mine:** check-teacher-invite (factor-theorem, log-laws) and phone-fit's footer pre-check fail here with and without this change.
- **Stop, 2 Dec (Jon's option 2, in the session):** [#972](https://github.com/OrthogonalMaffs/maffsgames/pull/972)'s Gate was green on 535925b (check-site 46928460202, phone-fit-full 46928460307) but GitHub's filtered run listing showed neither, so merge-pr.py waited; this note is pushed and merge-pr.py run on the new head.
- **Next:** PR, Gate, merge-pr.py, main's runs.

