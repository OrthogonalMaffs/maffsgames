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

## 2026-12-17 (cloud): FLAKE-UPLOAD (merge-pr.py re-runs a job whose only failure is an artifact upload, once; Shared tier; branch claude/flake-upload; contract `docs/handover/contracts/2026-12-17-flake-upload.md`)
Root cause: startup_failure() reran only start-up steps; an upload timeout after passing checks was red (#1109). Class check: the one shared rerun rule, widened there. Done: `UPLOAD_STEPS` and `REDO_STEPS` in merge-pr.py, 6 selftest cases and 1 plant (a rule that ignores earlier steps), canon §7.8.3 and §12. Next: Gate green, "ready for review" in decisions.md, poll every 5 minutes.

## 2026-12-16 (cloud): NEW-LOOK-REST (the rest of NOT_YET onto the cream theme; Medium tier; branches claude/new-look-rest-batch-N)
Done and merged: 21 games to #1077, then #1099-#1111, batches #1114, #1117, #1118, #1119, #1121, #1122. check-asset-styles' fixtures (#1111), check-site-nav's dark case (#1121) and check-aa-everywhere's font plant (#1122) were made synthetic, because each leaned on a game that went cream. NOT_YET holds only graph-sketcher and curling-friction, excepted by the contract (their rebuild rows). Contracts in docs/history/contracts/. verify-normal-navigator needs esprima (CI only here).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (cloud): PER-PAGE-DEPS (a merge to one game stops sending other games' PRs back; Shared tier; branch claude/per-page-deps; contract `docs/handover/contracts/2026-12-16-per-page-deps.md`)
Root cause: ci-deps.py's map said which files a check reads, not whether it judges each page alone. Class check: shared map and guard. Done: `# ci-deps: per-page` token, `per_page` in the map, `overlap_gate()` drops other pages' files for those checks (strict if the PR changes a shared file the check reads), 17 of 23 checks declared after reading them (4 cross-page, 2 doubtful left out), 6 selftest cases and 4 plants, canon §7.8.3 and §12. Next: Gate green, "ready for review" in decisions.md, poll every 5 minutes.

## 2026-12-16 (cloud): PLAN-SPEED (an ordinary PR's Plan job from about 4 minutes to about 40 seconds; Shared tier; branch claude/plan-speed; contract `docs/handover/contracts/2026-12-16-plan-speed.md`)
Root cause: not the self-tests the brief named but ci-deps.py's dependency map, re-parsing every imported module per verifier (3,787 parses) and re-scanning pages (95,230): 190 s. Class check: shared (every PR, push and the worst-case test use that map), so the fix is in the map. Done: `_script_facts` and `_page_ops` cache each file's facts per process, map 190 s to 6 s and identical for all 257 scripts; Plan timeout 10, PR-budget 5; PR-budget variance (VARIANCE 1.35, from 16,617 timed runs) with two self-test plants; PLAN-MAP-ONCE row rewritten; canon §12 entry; CI-SPEED's contract moved to history. Not built: the contract's logic/data split of the proofs (saves about 12 s; PR body asks). Merged 16 Dec as 39b037e (#1095, merge-pr.py); main's run 49745416695 success.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (cloud): SMART-GUARD (merge-pr.py (a'') refuses only when main's merges since the checks began touch what they read; Shared tier; branch claude/smart-guard; contract `docs/handover/contracts/2026-12-16-smart-guard.md`)
Root cause: (a'') compared timestamps only, so any merge, a docs edit included, made a 35-minute phone-fit run stale (#1078 refused five times on 15 Dec). Class check: one shared guard; fixed in `check_fresh`'s caller, not per PR. `check_overlap` reads main's commits since the head (compare), the PR's files and the ci-deps map; anything unreadable is stale. Review (Project Claude): `_own_game` removed, so the always-run checks count any game's files; apply-start-art stays strict; the (a'') rule is in canon 7.8.3. Merged 16 Dec as 10419c0 (#1096, merge-pr.py); main's run 49753409786 success. PER-PAGE-DEPS follows NEW-LOOK-REST.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (cloud): AA-EVERYWHERE (one Aa toggle and OpenDyslexic on every game, escape room and teacher page; Small tier; branch claude/aa-everywhere)
Root cause: the Aa mode was per-page, so some pages had no toggle, two had a second one and the rooms never used OpenDyslexic. Class check: shared layer, so the spacing lives in `schools/assets/opendyslexic.css` (`--aa-lh`) and `scripts/check-aa-everywhere.py` holds it. Done: Complex Converter toggle; rooms and Perfect Prank on OpenDyslexic with their spacing kept; second button removed from Spot the Error and Word Problem Decoder; page-wide spacing; 11 inline line-heights made `var(--aa-lh,..)`; per-page `--aa-lh` on spot-the-muppet, spot-the-error, proof-builder, coordinate-geometry-dash and the three eigen pages; word-problem-decoder's stale sideways entries removed; check-aa-flag.py's no-toggle case is a planted copy. Next: PLAN-SPEED, SMART-GUARD, NEW-LOOK-REST (games touched here may conflict on rebase).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (cloud): CI-SPEED (PRs start only the jobs they select, pushes to main check their own change, the full run is the nightly (schedule 01:47 UTC plus an optional dispatch); Shared tier; branch claude/ci-speed; contract `docs/handover/contracts/2026-12-15-ci-speed.md`)
Root cause: ci-groups.py built the content matrix from every group whatever ci-deps selected, and every push ran everything. Done at Gate: ci-deps `--push`, ci-groups `--run-all/--selected` (empty list, `selected_count`), `scripts/ci-gate.py` (Gate excuses a skipped content job only when selected_count is 0), check-site.yml (schedule kept at 01:47 UTC daily; content `if`; timings on full runs only), merge-pr.py (b'') red full run refuses, 36-hour warning, selftests. Next: Project Claude's review and Jon's "merge", then measure the first docs-only and one-game PRs. Answer lock groups always run (ci-deps cannot derive check-answer-lock's dependency; todo CI-DEPS-RUNTIME). Open: the empty-matrix `if` cannot be exercised on this PR (it changes CI).
Record: agent Claude Code; wall 2:30 to hand-off for review; review cycles 0; amendments 1; usage n/a.

## 2026-12-14 (cloud): MERGE-GUARD-QUEUE (merge-pr.py passes over a person's docs/queue/-only skip-marker commit, Shared tier; branch claude/merge-guard-queue)
Root cause: LANE-FLOW lets either lane commit docs/queue/ to main with `[skip ci]`; merge-pr.py's `newest_merge()` passed over only the bot's skip-marker commits, so a person's queue commit read as an unrun merge: (b') refused and (a'') made every open Gate stale. Fix in the one shared function both guards and the watch use: a skip-marker commit whose files (commits/<sha>) are all under docs/queue/ is passed over; unreadable, no files, 300 files or more, or any other path is not. Selftest: queue-only, queue plus another path, unreadable, a file moved in from another path, and (a'') cases, with two planted faults. State: Gate pending; stops at green for review. Queue claims go in PR bodies until it merges (Project Claude).
Record: agent Claude Code; wall 1:00 to hand-off; review cycles 0; amendments 0; usage n/a.

## 2026-12-14 (cloud): CI-IMAGE (the Playwright image served from ghcr.io by digest; merge-pr.py re-runs a start-up-only failure itself; Shared tier; contract moved to `docs/history/contracts/2026-12-14-ci-image.md`)
Claude Code. Root cause: about 40 pulls a run from mcr.microsoft.com stalled in "Initialize containers" until the hang guard cancelled them, and the one rerun was applied by hand. PR 1 #1065 (4bf247e) added `.github/workflows/ci-image.yml`: it copies `mcr.microsoft.com/playwright/python:v1.63.0-noble` to `ghcr.io/orthogonalmaffs/playwright-python` with `docker buildx imagetools create` (a manifest-list copy, so the digest is unchanged) and fails if the digests differ; its first run on main (49435382154) read back `sha256:72bd171a9ffc2b4b59532aaa6210e21014d07093120dc25528870c0b840da1f0` for both, and the package pulled by digest. PR 2 #1067 (b23b9cd) switched `check-site.yml` (check-site and content jobs) and `phone-fit-full.yml` (measure) to that image by digest, with `GITHUB_TOKEN` credentials and `contents: read, packages: read` (a search of the three jobs' steps found no other token or API use), and gave `merge-pr.py` its one rerun of a run whose every failed job died in a start-up step (it prints `flake: re-ran ...`, or `needs Jon:`), with AGENTS.md and canon §7.8 lines. Main's run 49441370799 on b23b9cd: green, no flake rerun, "Initialize containers" median 27 s, longest 97 s over 199 jobs (main's run 49427794001 on 3a46dec, still on the MCR image, had median 24 s, longest 45 s; that run was one of the good ones, so one run each proves nothing yet: the stalls came in about three runs in four on 14 Dec, up to about 16 minutes before the guard cancelled them). Watch the next runs. Also found: MERGE-GUARD-QUEUE (#1072, 3a46dec), the guard read a person's `docs/queue/` skip-marker commit as an unrun merge.
Record: agent Claude Code; wall n/a (spread over review waits and a container restart); review cycles 1; amendments 0; usage n/a.

