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

## 2026-12-20 (cloud): CLOSE-OUTS carried by BEAD-NUDGE's first commit
Contracts moved to docs/history/contracts/: PER-PAGE-DEPS (#1124, merged 3a1e387, main's runs check-site 49954998751 and phone-fit-full 49954998507 success), FLAKE-UPLOAD (#1129, 22c3e42, runs 50269830476 and 50269830480 success), LEND-ME-A-FIVER (#1150, 6eb1656, runs 50297877791 and 50297877937 success); all merged by merge-pr.py. 19-20 Dec merges by merge-pr.py: #1164 BRACKET-JUDGES 7a8b08e (main run 50529714883 success), #1163 EXPR-KEYS afaad1b (run 50531824066 success), #1166 BEAD-SHADING e64d0d0 (main's run on it not yet seen at this entry).

## 2026-12-19 (cloud): EXPR-KEYS (algebra keys under MaffsExpr's box on every device; Shared tier; branch claude/cool-gauss-izs1jx)
Claude Code. `expr-input.js`: a row x, x², (, ) under the box (hidden on `(pointer: coarse)`, where MaffsKeypad's keys are); a key types at the cursor, focus stays, 40-character limit kept. `setTarget(poly, form)` shows "For x squared, press x² or type x^2." Departure for review: the hint is not shown for factorised forms (the answer is brackets, no square typed); the contract said "target has a power of 2 or more". Page change: one line in bracket-factor's buildExpr calling setTarget. `scripts/test-expr-input.py` covers keys and hint, 7 plants (2 new), passes locally; check-keypad not confirmed locally. Next: Gate green, "ready for review" in decisions.md. Merge hold (Jon, 19 Dec 08:27) stands until #1155, #1158, #1159 are on main and home writes "hold lifted"; no merge before.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-19 (cloud): BRACKET-JUDGES (the three judges speak in The Bracket Factor; Small tier, unlisted; branch claude/bracket-judges)
Claude Code. Cards read BRENDA, DAVE, CALC (YES when lit, as before). After each answer one judge speaks in a bubble under the panel (`#bubble`, its own `aria-live`, a hidden "Right."/"Not quite." in front), picked at random, never the same line twice running; the "Correct." opener stays (Jon's CORRECT-OPENER rule, 3 Dec; check-right-opener.py failed the Gate without it), so the bubble adds the judge's voice and does not replace it: the brief's "in place of the plain Correct line" conflicts with that rule, for Project Claude. Results: a verdict line (all right / more than half / otherwise) under a neutral "Round N done" title. Verifier: the bubble's judge and line against Jon's list written again in the script, no repeat, in a live region, above the fold, the verdict against the marks; 2 new plants; whole verifier PASS locally (all five sizes, 13 plants). Choices for review: on a wrong answer the speaker is chosen at random (all three cards stay dark, so "the judge whose card stays dark" had no single answer); exactly half marks gets the "have another go" verdict (the brief says "more than half"), while the old stats line still treats half as through.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-19 (cloud): BEAD-SHADING (MaffsRekenrek's beads drawn lit and shaded; Shared tier; branch claude/bead-shading)
Claude Code. `rekenrek.js`/`.css`: per-instance `<defs>` (ids `mrk<N>-red/-white`, a module counter), a radial gradient per colour lit from the top left (tint, the token itself in the middle, a darker rim), and each bead is shadow, body, two wire bands, highlight, hit rect (last, unchanged); shapes and gradients only, no filters. Contrast is measured at the gradient's middle stop (the token), so 4.94:1 and 16.62:1 stand; the rim is darker, as asked. `verify-rekenrek.py`: the colour check reads each body's gradient (resolves, three stops), the part order, no pointer events on the new shapes, unique ids, no filter; 2 plants (gradients left out, ids shared), both caught. The colour check used to sit below the quick-mode exit, so no plant could reach it: moved above it. Screenshots: `docs/screenshots/bead-shading/` (390 and 1366 px, 2 rows and 1 row). Next: BEAD-NUDGE (contract not yet saved).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-18 (cloud): BRACKET-FACTOR (The HC Factor renamed The Bracket Factor, slug bracket-factor; Medium tier, unlisted)
Claude Code. Jon's rename (18 Dec, 15:05): "HC" read as highest common factor and the game covers more. `games/hc-factor/` moved to `games/bracket-factor/` (git mv); `games/hc-factor/index.html` is now a noindex forwarding page (meta refresh and a link). Every name, `game_slug`, registry and check that named the slug follows (data/games.json, launch-dates, large-screen.json, the check scripts' lists, verify-hc-factor.py now verify-bracket-factor.py, the findings file, the roster row, todo, canon, ci-pack.json, question-id-warn.json). `hc-factor` stays only in the forwarding page's own entries (launch-dates, check-meta NOINDEX, check-levels NO_SCRIPT_EXEMPT, check-start-mount NO_START, check-theme NOT_ROSTER) and in `schools/assets/hc-factor-gen.js`, whose name stays (The 6 P's also uses it; `MaffsHCFactor` is its public name). Title is "The Bracket Factor Game - GCSE Maths | MaffsGames": apply-meta's 60-character rule cannot hold "expanding and factorising brackets" as well, so that phrase leads the description instead. Analytics: rows before the rename stay as `hc-factor` (answer-counts.json keeps its 17 answers under the old slug). Leaderboards: boards are keyed by slug, the new slug starts empty; the old boards' size could not be read (the database refuses unauthenticated reads). Not run locally: verify-stage-exit and check-site (CI).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-18 (cloud): LEND-ME-A-FIVER (the Reception, Year 1 and Year 2 rekenrek game, merged unlisted; Medium tier; branch claude/lend-me-a-fiver; contract `docs/handover/contracts/2026-12-18-lend-me-a-fiver.md`)
Built on MN-CORE (`MaffsRekenrek`, `MaffsSpeak`, merged in #1138). 343 items in 17 stages from `tools/lend-me-a-fiver/bank.py` into `games/lend-me-a-fiver/bank.json`; the page loads it by XMLHttpRequest because serve-stubbed.py stubs `fetch`. Verified by `scripts/verify-lend-me-a-fiver.py` (bank recomputed from a bead model, every stage played right and wrong, planted faults caught). Open for Jon: the Rekencorn's `LINES` (empty, his voice); listing; whether the Reception/Year 1/Year 2 levels get words in check-meta.py's LEVEL_WORDS (I mapped them to none, as Year 6 is, so the title carries no level). Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-17 (cloud): FLAKE-UPLOAD (merge-pr.py re-runs a job whose only failure is an artifact upload, once; Shared tier; branch claude/flake-upload; contract `docs/handover/contracts/2026-12-17-flake-upload.md`)
Root cause: startup_failure() reran only start-up steps; an upload timeout after passing checks was red (#1109). Class check: the one shared rerun rule, widened there. Done: `UPLOAD_STEPS` and `REDO_STEPS` in merge-pr.py, 6 selftest cases and 1 plant (a rule that ignores earlier steps), canon §7.8.3 and §12. Next: Gate green, "ready for review" in decisions.md, poll every 5 minutes.

