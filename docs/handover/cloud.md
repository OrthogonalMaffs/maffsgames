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

## 2026-12-21 (cloud): BEAD-LOOK (the rekenrek on a light wooden frame, beads shaded so both colours read; Shared tier, unlisted; branch claude/bead-look)
Claude Code, worktree ~/mg-bead-look. Root cause (Jon, 21 Dec, 08:23): the bead's drop shadow was black on the near-black frame, so it never showed; the white gradient had no midtone, so the bead was flat and its shine vanished; the end bands read as pegs. Class check: one shared component (rekenrek.js/css), one page using it (Lend Me a Fiver), so the shared layer is the fix. Change as the brief (option B): wood frame and edge, brown wire, four-stop gradients, brown shadow, highlight .7/full, bands removed, ring in the wire's brown so it shows on the wood; the frame inset by half its edge so the viewBox does not clip it. verify-rekenrek.py: colour checks moved to the new values (white middle stop a visible step from its lightest, rim darker, shadow a visible step from the frame), contrast reported not failed, five new plants all caught. Reported: white bead against the wood 1.77:1 at the rim, 1.65:1 middle; red 1.84:1 middle, 5.51:1 rim (Jon's choice; the rim and shadow carry them). Screenshots docs/screenshots/bead-look/. Phone-fit and the Gate run in CI only.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-21 (cloud): CLOSE-OUTS carried by BEAD-LOOK's first commit
SHARD-SOME-THINGIES (#1202) merged by merge-pr.py as c56acb0; main's run 50802105198 GREEN. No contract file to move.

## 2026-12-21 (cloud): SHARD-SOME-THINGIES (the medal plant's unit no longer replays the crowd run; Small tier, Gate file; branch claude/shard-some-thingies)
Claude Code, worktree ~/mg-shard-some-thingies. Root cause: the plant "main's medal, hanging from the eye (THINGY-MEDAL)" was run against the unit `crowd grown 1280x720`, the 135-answer crowd run (83 s median, 107 s locally, 184 s on #1198's runner), though check_thingies finds the medal on the first thingy drawn; one plant line cannot be dealt across parts, so any roster change (which selects this verifier) put it past the PR budget. Class check: a plant aimed at a unit far dearer than the check it needs is local to this plant; the other plants aimed at crowd units test the crowd's own behaviour (cap, floor, cheer), so they need that run. Change: the plant's unit is `marking grown` (24 s locally); same check, same regex, nothing the verifier checks changed. Verified: the plant is caught on `marking grown`, `scenes` and the crowd unit alike; full `--selftest` passes. Phone-fit and the Gate run in CI only.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-21 (cloud): CLOSE-OUTS carried by SHARD-SOME-THINGIES's first commit
BEAD-NUDGE-TIMING (#1199) merged by merge-pr.py as f110fa6; main's run 50794258738 GREEN (its first merge attempt was refused: main's run 50788235666 had a Tier 3 net::ERR_CONNECTION_CLOSED flake on expected-damage, green on attempt 2). No contract file to move.

## 2026-12-21 (cloud): BEAD-NUDGE-TIMING (the nudge waits 5 s from when the speech stops, whatever the engine reports; Shared tier, unlisted; branch claude/bead-nudge-timing)
Claude Code, worktree ~/mg-bead-nudge-timing. Root cause (reproduced with a fake voice, not on a device): #1193 started the 5 s timer from the device voice's `onend`/`onerror`, which some engines (Android Chrome among them) report before the voice has finished or begun, so the timer ran out with the instruction still to come. Class: any page that waits after speech by onEnd plus a timer; fixed in the shared layer. `speak.js`: `speaking()` (recording playing or loading, a queued line, `synth.speaking`/`pending`, 300 ms grace after a hand-over) and `whenQuiet(ms, fn)` (polls every 100 ms; any speech restarts the count; returns a cancel). The device voice's end is also not taken at its word while the engine still says it is speaking with nothing queued behind (15 s cap). The game's `armNudge` uses `whenQuiet(IDLE_MS)`; the nudge's look and every other rule are unchanged. `verify-lend-me-a-fiver.py`: a fake engine that reports speaking and, with `__early`, each line's end at once; a held-audio stand-in; a `timing` test of a first and a later question with the device voice, with the end reported early, and with recordings (nothing shows while speech is under way; nothing less than 5 s after it stops; shown at 5 s); `adv` is now `run_for` because the wait polls. Plants: both layers believing an early end, and the count started before the speech stopped, both caught. Two older plants (arming the nudge before the speech has ended, and the old 5 s timer from the end event) no longer fail, because the shared layer now covers what they planted; both removed. Departure to name: the brief put the speaking() check in the game's armNudge; the wait itself is in `speak.js` (whenQuiet), so the next game that needs it does not copy it. Sums in Disguise's selftest passes unchanged. Not confirmed: the cause on a real Android device. Next: Gate green, "#N approved" in decisions.md (Shared tier).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-21 (cloud): CLOSE-OUTS carried by BEAD-NUDGE-TIMING's first commit
CALC-ELEVEN (#1197) merged by merge-pr.py as 72068b1; main's run 50701719966 GREEN. BEAD-NUDGE (#1193, ead6cb4): main's runs check-site 50692664807 and phone-fit-full 50692664740 success. No contract files were left to move (CALC-ELEVEN's was a plain-English brief).

## 2026-12-20 (cloud): CALC-ELEVEN (complex-converter gets the scientific calculator; Small tier, listed; branch claude/calc-eleven)
Claude Code, worktree ~/mg-calc-eleven. Jon's ruling (decisions.md, 19 Dec), option (a): the game is tagged `scientific` (roster row 91, the badge on the menu, keypad.js and calculator.js loaded, a `MaffsCalc` with scientific keys mounted in Form Roulette, Matching Triples and Argand Sniper). The penalised "Calculator (-25 pts)" hint is removed end to end: `CALC_HINTS`, its button, panel, CSS, `rUsedCalc`/`rCalcUses` and the "Calc Used" end stat; a first-try Roulette answer scores the full 100 base. Keyed answers and the Why card are untouched. Departure to note: the three screens were full width, so there was no centred pixel-max-width column for the dock to make room in; each screen's content now has `max-width:1100px;margin:0 auto` (a laptop layout change, nothing at phone width). `check-calc-dock.py` passes at 1366 and 1440; I also opened all three screens' calculators by hand at both sizes: docked, no sideways scroll. `verify-complex-converter.py`: the hint-figure checks are replaced by badge, three-mounts, no-hint and no-penalty checks, with 4 new plants (14 self-tests pass). Gate fault fixed: the new Calculator button was open to a second click on Play again's screen (Answer lock L8), because the game's one `showScreen` was a bare screen change; it now calls `MaffsLock.screen` (the shared layer, so every screen change is covered). Phone fit is the PR's Gate.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-20 (cloud): CLOSE-OUTS carried by CALC-ELEVEN's first commit
BEAD-NUDGE (#1193) merged by merge-pr.py as ead6cb4 (its merge PUT answered 502 after the merge had gone through; the PR showed merged, so merge-pr.py's REFUSED line was false). Main's runs on ead6cb4: check-site 50692664807 and phone-fit-full 50692664740 not finished at this entry. #1166 BEAD-SHADING's check-site 50674411513 finished success. Contract moved to docs/history/contracts/.

