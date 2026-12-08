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

## 2026-12-08 (cloud): D-BY-DX-INTEGRATE (d by dx? Why?: Phase 2, integration, stages 6-9 with the check step; `docs/handover/contracts/2026-12-08-d-by-dx-integrate.md`)

Claude Code (cloud), branch `claude/clever-bardeen-epzx24` from main 0a84209. Medium tier: merges on Gate green; Project Claude reviews after merge.
- **Close-out, MERGE-PR-JSON (#1013):** in this branch's first commit (its entry below; its contract moved; AGENTS.md's phrase).
- **Bank:** the patch applied by `git apply`; generator sha256 47742bc3...6a91, output 108 items, sha256 3c698f52...5eb54, both the contract's; the first 60 lines byte-identical (cmp).
- **Page:** nine stages, 18 boards, "Differentiate" and "Integrate" halves; the Integrals table; the answer drawn with C = 0; the check card (three options by dataset.val, never scored, no event); eight placeholder LINES lines; the sub.
- **Verifier:** 108 items; stages 6-9 integrated in sympy, every decoy and check option recomputed, + C read by the TeX reader; play, graph and fit units cover the check card; 22 planted faults, the four new ones caught.
- **STOP IF hit, parked (step 2g, title and meta description):** they are generated from `data/games.json` by `scripts/apply-meta.py` (check-meta.py fails a page that differs), a shared file outside the contract. Left as on main. Needed there: `search_phrase` "Differentiation and Integration", a description that names integration, and keywords.
- **Not changed, for Project Claude:** the large-screen need (617, Aa 682) is measured on stages 1-5 only (ROUTES in `scripts/check-large-screen.py`, a shared script; its walk has no way through the check step). The verifier's fit units pass at 1920x1080 and 2560x1440 as it stands. The verifier's `# ci-shards` line still reads "60-item" and 4 parts (a Gate registration line).
- **Decided for you:** (1) After a wrong answer the check card comes closed, as a "Check the answer" button under the working; opening it folds the line and the working behind "Show the working" (canon §7.6.1: card under open working put Next 150-300 px below the fold). After a right answer it is open at once. (2) Under 1024 px and in Aa, an integration wrong screen hides the marked options and puts the table rows under the button. (3) Graph: the question's curve is labelled dy/dx, the answer's with the dependent letter and "(C = 0)"; the button reads "See the integral". (4) A wrong check pick is marked and locked; the others stay. (5) Next's floor after the check runs from when the answer was marked. (6) From 1024 px the start screen has the two halves side by side and the badge, Pro switch and its line on one row (nine buttons did not fit otherwise). (7) The fold-out is labelled "Integrals". (8) The pasted patch lacked its last hunk's two trailing blank context lines; restored for `git apply` only, the saved contract is as received. (9) c_missing is the one decoy the verifier lets be a true integral without + C.
- **Checks by hand:** the verifier in full (log kept), check-meta, check-theme, check-level-logged, check-calculator, check-look-signoff, check-leaderboard-coverage, personal-details scan, skip-CI word check, check-context-size.py.
- **Next:** Gate green, then merge with merge-pr.py; Jon plays stages 6-9, Pro off and on.

## 2026-12-08 (cloud): MERGE-PR-JSON (merge-pr.py: a malformed `gh api` reply is transient; `docs/handover/contracts/2026-12-08-merge-pr-json.md`)

Claude Code (cloud), branch `claude/clever-bardeen-epzx24` from main 1f95327. Shared tier: stops at Gate green for Project Claude's review; merge only on Jon's "merge".
- **Close-out, Y-SO-STEEP-TIDY (#1011):** in this branch's first commit (its entry below; its contract moved). Main's runs since 88af5fc all passed on attempt 1: no flake to record.
- **Change:** `parse_reply(method, path, text)` beside `classify()`: a blank reply is {}, JSON is parsed, anything else raises Transient with status "malformed reply"; `gh_raw` returns through it. `with_retry()` unchanged: a GET is read again, a PUT or POST is refused, never re-sent.
- **Selftest:** before the change 152 PASS, exit 0; after it 157 PASS, exit 0: four `[json]` cases and the plant `plain_parse` (gh_raw before), caught by 3 of 3.
- **Not changed, for Project Claude:** AGENTS.md:61 says "GitHub's 5xx reads are retried"; a malformed reply is now retried as well. Canon does not describe the retries.
- **Decided for you:** (1) the four cases are named `[json]`, inside `robust_cases()` before the `classify()` loop. (2) Cases (b) and (c) call `with_retry` itself, not the `retry` parameter, so only the "json" plant moves them. (3) The message reads "gh api GET <path> gave a malformed reply: <first 300 characters>".
- **Checks by hand:** selftest, personal-details scan, skip-CI word check, check-context-size.py; no page changed.
- **Done (close-out by D-BY-DX-INTEGRATE, 8 Dec):** [#1013](https://github.com/OrthogonalMaffs/maffsgames/pull/1013) squash-merged as ab6c7d3 by merge-pr.py on Jon's "merge", exit 0, its last line "main ab6c7d3 run 48051984031: GREEN". Main's runs on ab6c7d3, each confirmed with gh api, attempt 1: check-site 48051984031, phone-fit-full 48051984054, pages 48051982439, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-07 (cloud): Y-SO-STEEP-TIDY (close-out of Y-SO-STEEP-LIST; two stale docs lines on Y So Steep? and the straight-line bank; `docs/handover/contracts/2026-12-07-y-so-steep-tidy.md`)

Claude Code (cloud), branch `claude/fervent-knuth-j7wv39` from main 068825e. Small tier: merge on green. Docs only; no code, no /updates/ line.
- **Close-out, Y-SO-STEEP-LIST (#1008):** in this branch's first commit (its entry below; its contract moved). Main's runs on c7bf1a9 and on 0a78502 (#1010) all passed on attempt 1: no distinctly-average flake to record.
- **Roster row 104:** "one board per stage 1-5 (stage 6 has none yet)" (found exactly once) is now "one board per stage, stage-1..stage-6"; nothing else in the file changed.
- **`docs/todo.md` SIX-PS-THREE-BANKS (TODO-TRIM):** the row names the two banks still owed, `venn-two-way` and `constructions-loci`; the row as it stood, with straight-line-graphs done by STRAIGHT-LINE-BANK (#1010, 0a78502), is in `docs/history/todo-done.md` under "Moved by Y-SO-STEEP-TIDY, 7 Dec 2026".
- **For the home lane, STRAIGHT-LINE-BANK's follow-up (4) needs no change:** `python scripts/ci-deps.py --files schools/assets/y-so-steep-gen.js` and `python scripts/ci-deps.py --files games/y-so-steep/index.html` (run on 068825e, each exit 0, 24 verifiers) both select `scripts/gen-six-ps.py`: its literal "y-so-steep" at `scripts/gen-six-ps.py:4571` names the game, and ci-deps.py follows the files the game's page loads. Do not add the game to its `# ci-deps:` header.
- **Decided for you:** (1) the row's ID stays SIX-PS-THREE-BANKS (its contract files and other documents cite it); only the bold title says two. (2) Y-SO-STEEP-LIST's entry gains its Record line with its Done line, as AGENTS.md's task-record rule asks of a finished entry.
- **Checks by hand:** personal-details scan of the added lines and commits, skip-CI word check, check-context-size.py; no script touched, so no selftest and no worst-case test.
- **Done (close-out by MERGE-PR-JSON, 8 Dec):** [#1011](https://github.com/OrthogonalMaffs/maffsgames/pull/1011) squash-merged as 88af5fc by merge-pr.py. Main's runs on 88af5fc, each confirmed with gh api, attempt 1: check-site 47782301388, phone-fit-full 47782301275, pages 47782299814, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-06 (cloud): Y-SO-STEEP-LIST (Y So Steep? listed; `docs/handover/contracts/2026-12-06-y-so-steep-list.md`)

Claude Code (cloud), branch `claude/upbeat-hamilton-ru4j7n` from main 22a163b. Small tier: merge on green.
- **Close-out, STM-WORDING (#1006):** in this branch's first commit (its entry below; its contract moved).
- **Listed:** portal GCSE card (appended after as-you-can-see: the section's newest listings go last, by listing date); /essentials/ algebra card after four-quadrant-explorer (data-topic="algebra", non-calc, "One level", GCSE spec A9–A10); sitemap; spec map, a new GCSE row A9–A10 after A8 linking only Y So Steep?; leaderboard hub row stage-1..stage-6 after as-you-can-see; roster row 104 to the Resit Fluency Strand after who-ate-all-the-pies (11 and 9), its Stage 3 clause and sign-offs; the Listed note; audit-register.py and check-theme.py notes; /updates/ line; `when-will-i-use-this/gradients/` regenerated by build-uses.py (the listed game joins its list; check-uses.py failed without it).
- **Jon's answers in session (6 Dec):** (1) `scripts/check-resit-page.py` SUITE gains y-so-steep after four-quadrant-explorer (the check fails any /essentials/ card not in SUITE; DO NOT TOUCH excluded it). (2) Look signed off: the row carries both "Signed off by Jon, 6 Dec 2026." and "Look signed off by Jon, 2026-12-06." (check-look-signoff.py needs the latter). (3) Step 6 skipped: the straight-line-graphs topic has no `schools/assets/six-ps/` bank, so the generator would keep it coming soon with no link whatever the row says; The 6 P's does not route to the game until a bank of 30+ exists.
- **Not changed, for Project Claude:** row 104 still says "one board per stage 1-5 (stage 6 has none yet)", but check-leaderboard-coverage.js declares stage-6 (Y-SO-STEEP-FRACTIONS, 3 Dec); outside the contract's wording for the row.
- **Checks by hand:** check-resit-page --static, check-leaderboard-coverage.js, check-look-signoff, check-meta, check-updates-months, check-context-size, gen-exam-topics --check (unchanged), check-uses --static, check-levels, audit-register --check, check-site-nav, check-theme, check-answer-logging: all pass. The game's page unchanged.
- **Gate fix (first fix):** #1008's Gate on 835a0eb failed only Content verifiers 69, the Essentials filter: "y-so-steep: the roster Calculator field is untagged" (an /essentials/ card's data-calc must be the roster's Calculator value). Row 104's Calculator becomes `not allowed`, as the contract's own non-calc card and the page (:186, keypad only) say; no page change (check-calculator.py asks a `not allowed` game only not to load calculator.js; six-sevens-bruv carries no badge either). verify-card-filter.py OK and check-calculator.py PASS locally.
- **Done (close-out by Y-SO-STEEP-TIDY, 7 Dec):** [#1008](https://github.com/OrthogonalMaffs/maffsgames/pull/1008) squash-merged as c7bf1a9 by merge-pr.py. Main's runs on c7bf1a9, each confirmed with gh api, attempt 1: check-site 47684123600, phone-fit-full 47684123647, pages 47684122650, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-05 (cloud): STM-WORDING (two Spot the Muppet items say exactly which angle or side they mean; `docs/history/contracts/2026-12-05-stm-wording.md`)

Claude Code (cloud), branch `claude/lucid-fermat-sez9l9` from main 99a4343. Small tier: merge on green.
- **Close-out, IPAD-LINE (#1003):** in this branch's first commit (its entry below; its contract moved).
- **`games/spot-the-muppet/index.html`:** stm_gcse_040's advice and explanation and stm_gcse_014's advice, the contract's wording verbatim in the file's own escaping (decoded and checked); options, keys, topics and characters unchanged.
- **`updates/index.html`:** a 5 Dec 2026 line at the top of December's Fixed, the contract's wording verbatim.
- **Checks by hand:** verify-spot-the-muppet.py PASS, unchanged (it held neither old advice string); check-updates-months.py PASS.
- **Done (close-out by Y-SO-STEEP-LIST, 6 Dec):** [#1006](https://github.com/OrthogonalMaffs/maffsgames/pull/1006) squash-merged as 35ba7fc by merge-pr.py, exit 0. Main's runs on 35ba7fc, each confirmed with gh api: check-site 47571603837, phone-fit-full 47571603887, pages 47571602491, all success. Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-05 (cloud): IPAD-LINE (the /updates/ line on WebKit testing; Think of a Number's "Sort by difficulty" comment corrected; `docs/history/contracts/2026-12-05-ipad-line.md`)

Claude Code (cloud, lane A), branch `claude/charming-goodall-tnh3j0` from main ed25308. Small tier: merge on green.
- **Close-out, EQUATLE-LZ-RATE (#1002):** in this branch's first commit (its entry below; its contract moved).
- **`updates/index.html`:** a 5 Dec 2026 line at the top of December's New, Jon's wording verbatim.
- **`games/think-of-a-number/index.html`:** the comment in `buildQuestionSet` now says the picks are already easiest first (no sort); no code changed.
- **Done (close-out by STM-WORDING, 5 Dec):** [#1003](https://github.com/OrthogonalMaffs/maffsgames/pull/1003) squash-merged as 9c4009e by merge-pr.py, exit 0. Main's runs on 9c4009e, each confirmed with gh api, attempt 1: check-site 47507173927, phone-fit-full 47507173920, pages 47507172378, all success. Contract moved to `docs/history/contracts/`.

