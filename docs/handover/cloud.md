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

**Queue** (finished contracts moved to `docs/history/handover-cloud-archive.md`, 19 Oct 2026; on 8 Nov, BRANCH-CLEANUP, every DONE item with an entry below or a history file was taken out and unfinished work became `docs/todo.md` rows, listed in that PR): **Flake (10 Dec):** #1029's Gate, check-site 48579297085 on ae9202f, red only in Content verifiers 55: Just Pythag It, Bruv, part 3 of 3, "the figure is 602px wide, the SVG 602px, its viewBox 654" (the PR changed neither that game nor its verifier); failed jobs rerun once, attempt 2 GREEN. **Flake (25 Nov):** main run 45574813288 on 8840795 (#906) red only in Content verifiers 26: unit-converter t4-003 (?level=level4, 'e': False); failed jobs rerun once, attempt 2 GREEN. **Flake (14 Nov):** main run 43590939932 on 6f37c69 (#760) red only in Answer lock L7: trig-identity-duel, `Page.goto: Timeout 20000ms exceeded` loading the page from the runner's own server (the merge touched no game, shared asset or checker; the job passed on the PR head); failed jobs rerun once, attempt 2 GREEN. **Flake (5 Nov):** main run 42049027958 on e32608f (#668) red only in Content verifiers 53: the Playwright image pull from mcr.microsoft.com timed out three times, no test ran; failed jobs rerun once (attempt 2). **take-a-walk's random phone-fit reds (375x667 Aa, 320x568 normal) are fixed by TAKE-A-WALK-SEED** (no seed reads the clock; the Gate's clock-seed scan); its layout is todo row TAKE-A-WALK-PHONE-LAYOUT. **Parked (Jon, 3 Nov, Amendment 1 above): every older item in this queue; start none of them.** **Unfinished work, as `docs/todo.md` rows:** WHOSE-SIDE-LISTING (the subtitle, Jon 6 Nov), FOLD-COMPONENTS, HOW-MANY-PARTS-FRACTION (the FRACTION-STACK follow-up), SIX-PS-LOOK-REDS, PRIME-SPRINT-LOOK-REDS, ESTIMATION-GOLF-ART, HIGHER-POWER-PHONE, SCREENING-ROOM-PANELS and ANSWER-CONTROL-TALL-INPUT (§3); GATE-STEP-4, GATE-STEP-6, PHONE-FIT-DRIVER-RULINGS, SIX-PS-PHONE-FIT, MODE-DIMENSION and START-SCREEN-RULE (§4); BURST-CLEANUP (§7). **burst.js (Jon, 25 Oct):** Do NOT remove `burst.js` or its hooks (a cleanup contract after launch). **Standing rulings from SWEEP-1 (Jon, 13 Oct; the block moved to the archive 4 Nov, copied here unchanged):** **SR-32 (recorded in canon §0.3, 9 Nov) (Jon, 13 Oct; the home lane records it in canon): a CRITICAL level whose fix a standing ruling decides is fixed the same day in its own PR, no unlist, reported to Jon after; stop and ask only for a new stem, context or convention, or if it cannot merge the same day.** **From now on (Jon, 13 Oct):** a verifier that does not check worked steps or hints is a finding; report every typed answer that can be negative behind inputmode="decimal" (so far: log-laws, suvat; listed in the report's batch 6). **Jon, 13 Oct, from now:** an 'Estimate' stem states a method (SR-12) or says 'use the model to estimate' (brief checks g, h).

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

## 2026-12-10 (cloud): LIST-TWO-DEC (d by dx? Why? under A-Level, It's on Sale! in the Resit Fluency Strand; Art (Chat) #1026; check-unlisted-tracked.py; `docs/handover/contracts/2026-12-10-list-two-dec.md`)

Claude Code (cloud), branch `claude/list-two-dec-179691223331089` from main 41db37c (d712d44 plus timings). Medium tier: merge on green.
- **Step 0:** close-out of D-BY-DX-SR38 in the first commit (its entry below).
- **Step 0a:** #1026 (codex/art-cover-algebra) changed 123 files, all under `docs/art/covers/`. Taken out of draft; base set from codex/art-cover-geometry to main; origin/main merged into its branch by an ordinary merge commit (6a782d8; no art file changed, no force-push); its Gate green (check-site 48566246642, phone-fit-full 48566246652). `merge-pr.py 1026 --watch --wait 3600`, exit 0: "main 9db84b5 run 48569834794: GREEN"; main's runs on 9db84b5 (check-site 48569834794, phone-fit-full 48569834550, pages 48569830259) success. #1025, #1024 and #1023 closed with "Included in #1026, merged as 9db84b5; Jon approved every batch."
- **d by dx? Why?:** levels ['level3', 'alevel'] (fallback level3) and its two comments; an A-Level card at the end of the section, after CAST Away (the order every recent listing used: newest last); spec map G1-G4 after Differentiation Duel; hub row after cast-away with stage-1..9 and pro-stage-1..9, and its declaration in check-leaderboard-coverage.js; sitemap; roster row 117 under A-Level (L3, A-Level); /updates/.
- **It's on Sale!:** a GCSE card at the end of the section, after Y So Steep?; /essentials/ after Percentage Flip (data-calc "both", as verify-card-filter derives `by stage` non-calculator then scientific; spec line "GCSE spec: N12", as check-resit-page requires it to match the spec map); SUITE; spec map N12; hub row after y-so-steep; The 6 P's percentages-money routed to stage-3..5 (only that topic's output changed); sitemap; roster row 106 under the Resit Fluency Strand, calculator text corrected; /updates/; /when-will-i-use-this/percentages/ regenerated by build-uses.py (it now lists the game).
- **check-unlisted-tracked.py:** its own ci-line and ci-deps; --selftest 3/3; --check 7 unlisted games, 0 failures; ci-groups.py --check PASS (estimated at 120 s until main times it).
- **Tests:** test-ticker-links' unlisted example is hc-factor (The HC Factor); check-uses' plants use glorious-gantt (keyword "critical path analysis", only that unlisted game has it), 98/98 caught.
- **Todo:** D-BY-DX moved whole to todo-done; L3-SECTION, FREE-TEXT and POSSIBLY-MAYBE-LIST after D-BY-DX-GROW. Counts: A-Level 17, Resit Fluency Strand 12, Unlisted 7.
- **Checks:** check-levels, check-leaderboard-coverage, check-look-signoff (111 listed), check-resit-page, gen-exam-topics --check, check-todo-trim, check-context-size, check-updates-months, check-uses (--static, --selftest, --check), check-theme, check-warn-lists, check-canonical-links, test-ticker-links, verify-card-filter, verify-its-on-sale, verify-d-by-dx-why: PASS.
- **STOP, resolved by Amendment 1 (Project Claude, 15:20; `docs/handover/contracts/2026-12-10-list-two-dec-a1.md`):** the Gate on d5d3455 (check-site 48573547354) failed Search titles (d by dx's generated description 166 characters, max 155) and New and updated (cards dated after the verifier's fixed 3 Nov counted as live). (1) d by dx's games.json description is now "Differentiate and integrate powers, roots, sin, cos, e and ln. Every wrong answer names the mistake."; apply-meta.py wrote only games/d-by-dx-why/index.html (its two description tags; 1 of 168 pages); the portal card's text follows it; check-meta OK. (2) One badge rule, `badgeLive()` in index.html, used by applyBadges() and applyStripFlags(): live only when 0 <= age in days < BADGE_DAYS. verify-new-and-updated.py: expected() and the strip-flag model the same (0 <= days < 56; flags also tested the day before their date); a card dated 4 Nov (y-so-steep's, re-dated in the served copy) is neither in New and updated nor badged, and the plant reverting the rule is caught. Its fixed date and pins unchanged; 5 of 5 plants caught (its ci-line still says "four plants": the line is Gate registration, left as it is). No card live on main today moves: main's latest badge date is 6 Dec.
- **Decided for you:** (1) card hooks are each game's own start-screen line ("Mr Dealz has done the sums. Probably."; "The table is there; Pro takes it away."); the d by dx card's text is games.json's description; (2) topic tags Calculus, Differentiation, Integration and Number, Percentages (all already on the portal); (3) no "The 6 P's" /updates/ line (the contract gives two lines; Y So Steep?'s listing had a third).
- **Done (close-out by THREE-GON-LIST, 10 Dec):** [#1029](https://github.com/OrthogonalMaffs/maffsgames/pull/1029) squash-merged as a0107a7 (head ae9202f, 16:03 UTC) by merge-pr.py, as THREE-GON-LIST records ("#1029 merged"); its last line is not in this file. Main's runs on a0107a7, each confirmed with gh api, attempt 1: check-site 48587942001, phone-fit-full 48587941846, pages 48587941229, all success. Its Gate's flake (check-site 48579297085, attempt 1) is in the Queue. Contract and Amendment 1 moved to `docs/history/contracts/`.

