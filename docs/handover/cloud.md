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

## 2026-12-14 (cloud): MERGE-GUARD-QUEUE (merge-pr.py passes over a person's docs/queue/-only skip-marker commit, Shared tier; branch claude/merge-guard-queue)
Root cause: LANE-FLOW lets either lane commit docs/queue/ to main with `[skip ci]`; merge-pr.py's `newest_merge()` passed over only the bot's skip-marker commits, so a person's queue commit read as an unrun merge: (b') refused and (a'') made every open Gate stale. Fix in the one shared function both guards and the watch use: a skip-marker commit whose files (commits/<sha>) are all under docs/queue/ is passed over; unreadable, no files, 300 files or more, or any other path is not. Selftest: queue-only, queue plus another path, unreadable, a file moved in from another path, and (a'') cases, with two planted faults. State: Gate pending; stops at green for review. Queue claims go in PR bodies until it merges (Project Claude).
Record: agent Claude Code; wall 1:00 to hand-off; review cycles 0; amendments 0; usage n/a.

## 2026-12-14 (cloud): NEW-LOOK-REST-CLOUD (the rest of the games onto the cream theme, one PR each; branches claude/new-look-rest-<slug>, Small tier)
Claude Code. Taken over from the home lane at game 14, Jon 14 Dec; order as in `docs/handover/home.md`'s NEW-LOOK-REST entry ("Order"), from bearing-blitz. Contracts: `docs/handover/contracts/2026-12-14-new-look-rest-cloud.md` (this lane's) and `2026-12-12-new-look-rest.md` (the method). Excepted: graph-sketcher, curling-friction. A fresh session reads **Progress** and carries on from the next game; main's run on ab6a260 was green before any work.
- **Progress:** 7 of 50 merged (bearing-blitz #1057 (89a9dd1), integration-duel #1058 (52a2ce4), differentiation-duel #1059 (0abc8b3), shape-shifter #1060 (598c8d1), word-problem-decoder #1061 (55573dd), spot-the-muppet #1062 (c3212d6), spot-the-error #1063 (789eff8)). **Paused at game 21 (probability-pioneer) for CI-IMAGE, Jon, 14 Dec 17:56.** The batch script is stopped; the cream migration resumes from probability-pioneer after CI-IMAGE. Pushed to origin as branches claude/new-look-rest-<slug>, no PR yet, in this order: probability-pioneer, proof-builder, expected-damage, fermi-lab, growth-and-decay, core-maths-paper2a, eigenvector-engine, angle-ace, modular-battle. Not yet built: the rest of the order in `docs/handover/home.md`, after the last of these.
- Close-out: #1062 merged c3212d6, main's run 49299173213 green only on its rerun (3 Content-verifier jobs cancelled in "Initialize containers"). #1063 merged 789eff8 by merge-pr.py after three Gate attempts (run 49305943833; two cancelled in "Initialize containers" while pulling the image's last layer, Jon's extra rerun passed); main's run 49346811869 (check-site) was red on 789eff8, three jobs cancelled in "Initialize containers", and still red after its one rerun (Content verifiers 50, cancelled in "Initialize containers", pull stalled 17:55 to 18:11); phone-fit-full 49346811961 success. Told Jon.
- Skipped: none yet.

## 2026-12-13 (cloud): FERMI-ARROW, the follow-up's Continue button showed a raw escape (contract `docs/handover/contracts/2026-12-13-fermi-arrow.md`)
Claude Code, branch `claude/fermi-arrow-179719371621137` from main 5f63456. Root cause as the contract says: `Continue \u2192` typed in HTML markup (index.html:332) shows the six characters; fixed to the real arrow, the four JavaScript-string arrows untouched. `verify-fermi-lab.py` now scans each screen it plays (game, results, follow-up steps 1 and 2, end) for a raw `\uXXXX`; selftest 12/12 with a planted `Go \u2192`. No other raw escape found. Live: https://maffsgames.co.uk/games/fermi-lab/?level=core (**Jon: please check the follow-up's Continue button shows an arrow**).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.
Close-out of #1055 (carried, first commit of NEW-LOOK-REST-CLOUD): FERMI-ARROW squash-merged as ab6a260 by `merge-pr.py`; main on ab6a260: check-site 49171123797 and phone-fit-full 49171123800, both success (212 of 212 check runs success, confirmed with gh api). Its contract moved to `docs/history/contracts/`.
Close-out of #1046 (carried, first commit): FERMI-CORE squash-merged as 78a748d by `merge-pr.py` (exit 0); Gate 49108829293; main on 78a748d check-site 49112036502, success. Its five contract files moved to `docs/history/contracts/`.

## 2026-12-13 (cloud): FERMI-CORE, Fermi Lab's Core tier to 50 questions with a two-part follow-up (contract `docs/handover/contracts/2026-12-13-fermi-core.md`)
Claude Code, branch `claude/wizardly-einstein-0kkmxp` from main 5b8baff. Two stops, three contracts (`2026-12-13-fermi-core.md`, `-a1`, `-a2`): the one-view follow-up was too tall, so Jon chose two steps (A1); Step 2 still missed the fold at 320x568, so Jon ruled both measured folds (A2: score bar hidden, spare explanations hidden after the tap, 600 px and under). Core is 50 items with a follow-up; `verify-fermi-lab.py` has FOLD (worst bottoms, fold 528/627/804: step 1 358/358/358, step 2 486/452/433). Fourth stop (A4): the Gate failed on "Yes." (now "Correct."), the word "wait" in eq_red_lights (now "stop") and the stale fermi-lab::core ledger entry (cleared). Third stop: todo.md over its cap, so Jon had FEEDBACK-TEACHES-SURVEY's finished-survey sentence moved to todo-done (A3). Results-screen Next still below the fold: todo FERMI-RESULTS-FOLD. Live: https://maffsgames.co.uk/games/fermi-lab/ (**Jon: please play Core Maths and try one follow-up wrong on purpose**).
Close-out of #1045 (carried, first commit): HOME-PHONE-HEADER squash-merged as 6874d55 by `merge-pr.py` (exit 0); Gate 49032138140 after one rerun of a failed job (escape-library-jam timing check, one second out on a fake clock: a flake); main on 6874d55: check-site 49034472352, phone-fit-full 49034472369, pages 49034471166, all success (confirmed with gh api). Its contract moved to `docs/history/contracts/`.

