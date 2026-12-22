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

## 2026-12-22 (cloud): CLOSE-OUTS carried by MAFFS-IT-PLOT-IT's first commit
FLAKE-CONN-CLOSED (#1210) merged by merge-pr.py as 4921b34; main's run 50876800823 GREEN. No contract file to move.

## 2026-12-21 (cloud): FLAKE-CONN-CLOSED (Tier 3's net::ERR_CONNECTION_CLOSED, the rekenrek plant miss, the Just Pythag It width miss; Small tier, Gate files and one game page; branch claude/flake-conn-closed)
Claude Code, worktree ~/mg-flake. (a) Rekenrek plant "a nudge that outlives a press": NOT reproduced and no race found. Read end to end, the only ways the planted run can report MISSED are the planted rekenrek.js never reaching the page or the nudge going away without a press; nothing in the page or the check does the second (no timer, no other stopNudge caller on a tap), so it was the first or an unknown. 32 planted runs, 12 of them with all four cores burning and 20 more alongside other work, all caught, each for the right reason ("a tap with a nudge showing gave [10, 8]"). Fix at the check: verify-rekenrek.py counts how many times its route served the planted file and raises (an error about the run, never a catch or a miss) if a planted run was never served it, so a recurrence says which. If MISSED reads again with that guard silent, the cause is in the page's input path and the line to read is the tap step. (b) Just Pythag It width miss: a real layout fault, not a measuring race. The figure is drawn at the width #fig has when drawn, and the page redrew only on a window resize; MaffsCalc's makeRoom narrows the game column (654 to 602 px at 1200 wide) a frame or more after the first draw, with no resize, so the triangle sat 8% small in its box. Reproduced 12 of 12 with the page's own fonts blocked; the CI fonts change the order, which is why it was intermittent. Fix in the game: a ResizeObserver on #fig redraws when its width moves (the window handler kept). Same shape elsewhere: no other game draws from a measured width with the calculator mounted (grep). The verifier's own q1 check raced the same redraw (it read the drawing the frame before it followed), so it now waits for the calculator to dock, then for the drawing to match its box; a new check narrows the box with no window resize and needs the drawing to follow, and a plant (JPIB.ui.unwatchFigure) proves it catches the old behaviour (1366x768, box 594, viewBox 654). (c) Tier 3 ERR_CONNECTION_CLOSED: four hits in 1,215 check-site runs since 20 Nov (list in canon, FLAKE-CONN-CLOSED), three different games, always question 1, one resource each; the message names no URL. Not the stub server (400 loads, 8 workers, zero failed local requests). Tier 1 already warns on a failed external resource, naming it; Tier 3 failed the run on it. play_one now classifies by the console message's location: a failed resource from outside the machine is a WARN naming the URL; a local one fails as before, now naming the URL. Not a retry. NOT proven that the cause was a CDN: if the next hit is a local URL it now says so. Done-when "20 consecutive runs of the shard" cannot be shown from here (CI only); the cause is shown to the extent above. Self-test: --tier3-lock-selftest gained two planted images. Departures: the brief asked for Gate files only; (b) edits games/just-pythag-it-bruv/index.html and /updates/ (a visible fix, so a dated line). Local limits: WebKit is not installed here (shard 6 of the Just Pythag verifier cannot run), and the sandbox blocks the CDNs, so Tier 3 here warns on every game and --tier3-katex-selftest fails on main too.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-21 (cloud): CLOSE-OUTS carried by FLAKE-CONN-CLOSED's first commit
SHARD-LEND-ME-A-FIVER (#1209) merged by merge-pr.py as 681269a; main's run 50852461438 GREEN. No contract file to move.

## 2026-12-21 (cloud): SHARD-LEND-ME-A-FIVER (done inside BEAD-LOOK #1205; Small tier, Gate file; branch claude/shard-lend-me-a-fiver, docs only)
Claude Code, worktree ~/mg-shard-lend. Root cause: since #1199's timing plays, verify-lend-me-a-fiver.py was one 183 s unit (198 s with setup, 73% of the 270 s budget), so any PR that selected it (the roster, a Gate file, rekenrek.js) failed the Plan job's per-line limit (189 s). Class check: the same shape as SHARD-SOME-THINGIES (a verifier line grown past what one line may take), fixed the same way, at the verifier's work units in ci_shards.py, not by lifting a limit. BEAD-LOOK's own Gate hit it first, so #1205 carried the fix (departure noted there): the verifier now has units bank, play reception, play year1, play year2, extras, nudge, recorded and, in --selftest, one per plant, in 2 parts; nothing it checks was dropped (17 plants caught across both halves). Measured on main's run 50841284143 after #1205: part 1 68 s, part 2 134 s (50% of the budget, under the 60% asked); the worst-case limit is 189 s, the dearest line 149 s with setup. No code change left, so this PR only closes the item and tells home. The two lines have no recorded main time until the timings job records them (the tier default, 120 s, stands in until then).
Two one-off CI misses seen on the way, neither reproduced: verify-rekenrek.py's plant "a nudge that outlives a press" read MISSED once on #1205's head 44da638 (green on re-run; 0 in 12 local loops; no source change between the green and red heads), and Just Pythag It part 3 failed once on the hand-run full run 50819534440 (8cfe73c): "UI q1 (desktop): the figure is 602px wide, the SVG 602px, its viewBox 654" (a fresh full run on dd3956a, 50834504516, passed; no change to that game or its assets in between). Both are timing-sensitive layout reads; worth a todo row if either strikes again.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-21 (cloud): CLOSE-OUTS carried by SHARD-LEND-ME-A-FIVER's first commit
BEAD-LOOK (#1205) merged by merge-pr.py as 950c4bc; main's run 50841284143 GREEN (its first attempt was refused: main's newest full run, hand-dispatched 50819534440, was red on the Just Pythag It miss above; I dispatched a fresh full run, 50834504516, green). No contract file to move.

