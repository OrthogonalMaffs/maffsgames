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

## 2026-12-10 (cloud): AA-PHONE-FOLD (fold.css's phone fold: Aa on a phone folds the feedback as a short screen does; Base 60 first; `docs/handover/contracts/2026-12-10-aa-phone-fold.md`)

Claude Code (cloud), branch `claude/tender-hamilton-59u9o2` from main f525b18. Shared tier: Gate green, then "Ready for architect review"; no merge until Project Claude has reviewed and Jon says merge.
- **Step 0:** #1021 merged and #1020 closed (WARN-LISTS entry below); close-out of WARN-LISTS (#1018) in this branch's first commit.
- **Next:** the component, Base 60's adoption and the verifier; CI's figures for KNOWN_AA_OVER from this PR's own check-site run.

## 2026-12-09 (cloud): WARN-LISTS (an empty warn list is removed, with its check's warn code; check-warn-lists.py fails one; `docs/handover/contracts/2026-12-09-warn-lists.md`)

Claude Code (cloud), branch `claude/lucid-ramanujan-s24wtr` from main 8624901. Shared tier: Gate green, then "Ready for architect review"; no merge until Project Claude has reviewed and Jon says merge.
- **Close-out, HOW-MANY-PARTS-FRACTION (#1017):** in this branch's first commit (its entry below; its contract and Amendment 1 moved).
- **Fraction input:** `scripts/fraction-input-warn.json` deleted; check-fraction-input.py loses WARN, INITIAL_WARN, read_warn, base_warn, the warn and stale-entry branches, the warnings and the five warn selftest cases, and json/os/subprocess. --check before and after: 123 pages, 5 use MaffsFractionInput, 0 failures (identical, the "0 warnings" count aside); --selftest 5/5 (the five non-warn cases, unchanged).
- **Look sign-off:** `scripts/look-signoff-warn.json` deleted; check-look-signoff.py loses WARN, INITIAL_WARN, base_warn, the warn branches (stale, no longer listed, duplicates, shrink-only), the warn cases and the git-clone base test, and json/os/subprocess/tempfile. --check before and after: 109 listed games, 0 failures; --selftest 3/3 (signed off passes, listed without fails, unlisted needs none).
- **check-warn-lists.py:** reads every `scripts/*warn*.json` (3 today: ci-warn-list 0 entries, exempt; escape-minus-warn 1; question-id-warn 103) and fails an empty one, an unknown shape (closed) or a stale exemption; EXEMPT holds ci-warn-list.json only, shrink-only against the PR's base (EXEMPT read from the base's copy of the script; before it existed there, that one entry). --check PASS; with main's two empty lists put back it FAILS both (exit 1). --selftest 9/9: an empty list, an empty "pages", an unknown key, broken JSON, the exempt file gone, the exempt file holding entries again and a new exemption caught; good lists and the empty exempt file pass; EXEMPT read from the source is the one entry. Registered by its own `# ci-line` and `# ci-deps: scripts/*warn*.json`; nothing in .github/ or scripts/ci-*. `ci-groups.py --check` PASS (the two renamed lines and the new one estimated at 120 s until main times them: warnings, by design).
- **Canon and AGENTS.md:** §7.8.4's new bullet; one clause each in LOOK-STAGE and FRACTION-STACK (history kept); §12 WARN-LISTS (the reason). AGENTS.md entry 200 bytes under "Checks, merge and cleanup"; AGENTS.md 13,720 bytes.
- **Records:** todo row WARN-LIST-CI (§4, before GATE-PR-BUDGET). No roster change, no /updates/ line.
- **Decided for you:** (1) Shape rule: an object's entry key is exactly one of "pages", "entries", "per-line", holding a list or object; any other key must be a string (ci-warn-list.json's "about" and "seeded-from"), else fail closed. (2) Broken JSON fails closed as an unknown shape (a plant beyond the contract's list). (3) "Holds entries again" is a plant of its own, beside "file gone". (4) The new exemption plant is planted into the script's own source and read back by the same parser as the base, so the shrink-only path is tested through it. (5) The todo row's first clause is bolded, as other rows. (6) Main's commit history in this clone is shallow, so the look list's emptying date is the roster's sign-off date for Pies (2026-11-03).
- **Roster line 7 (was OPEN; done by Amendment 1, step 7):** `.claude/rules/game-roster.md` :6-7's sentence naming `scripts/look-signoff-warn.json` and "Remove a warning when recording approval." is now "`scripts/check-look-signoff.py` checks every listed section."; nothing else in the roster changed. Project Claude's error: the contract put the roster on DO NOT TOUCH without checking it named the list.
- **Review:** Ready for architect review at a54c0ec (Gate: check-site 48381620876, phone-fit-full 48381620752, both success); Project Claude approved a54c0ec (Amendment 1, 9 Dec, 20:15), and Jon's "merge" is given by the amendment once step 7's Gate is green.
- **Done (close-out by AA-PHONE-FOLD, 10 Dec):** [#1018](https://github.com/OrthogonalMaffs/maffsgames/pull/1018) squash-merged as 83cde8b by merge-pr.py (merged 9 Dec, 20:54 UTC, by the merging session; its output is not in this session's record, so main's verdict is `merge-pr.py --watch-main 83cde8b` read on 10 Dec, exit 0: "main 83cde8b run 48403118054: GREEN"). Main's runs on 83cde8b, each confirmed with gh api, attempt 1: check-site 48403118054, phone-fit-full 48403117361, pages 48403112905, all success. Contract and Amendment 1 moved to `docs/history/contracts/`.
- **Also merged by AA-PHONE-FOLD's step 0a, 10 Dec:** [#1021](https://github.com/OrthogonalMaffs/maffsgames/pull/1021) (Art (Chat): ten-game cover pilot; 21 files, all under `docs/art/covers/`) squash-merged as f525b18 by merge-pr.py, exit 0, its last line "main f525b18 run 48520587501: GREEN". Main's runs on f525b18, each confirmed with gh api, attempt 1: check-site 48520587501, phone-fit-full 48520587451, pages 48520585159, all success. [#1020](https://github.com/OrthogonalMaffs/maffsgames/pull/1020) closed with the comment "Included in #1021, merged as f525b18."; neither branch changed.

