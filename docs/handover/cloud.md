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

## 2026-12-22 (cloud): LMAF-PHONE (Small tier, one unlisted game page and its verifier; branch claude/lmaf-phone)
Claude Code, worktree ~/mg-lmaf. Jon's phone faults in Lend Me a Fiver (22 Dec, 15:58-16:01, about 390x844), all in `games/lend-me-a-fiver/index.html`, no shared file: (1) the level cards were three columns with a fixed 132 px height, so "Reception" spilled over both edges; on a phone (max 480 px) each card is now a row, the beads then the label, as tall as its content. (2) The playing stage was layers on percentages, so the six tiles could wrap 5 + 1 and sit over the panel's top edge, the question box covered the Rekencorn's head and a gap sat between the Rekencorn and the rekenrek: in portrait the stage is now a grid (stars and Show me; the Rekencorn beside the question box; the rekenrek; the wooden panel round the tiles, speaker and tick or Next), the panel is the floor token's gradient, and the tiles are a grid whose columns `trackCols()` chooses from the panel's measured width (rows of equal count where the number allows, never one alone: 6 is 6 or 3 + 3, 11 is 6 + 5, 21 is 6 a row). Landscape phones and wide screens keep the layers. (3) On the reveal of a hiding item (R2, Year 1 stage 3) the cover lifts and each bead that was under it gets a ring, kept until Next (also after Show me), so the picture shows the hiding ones; the voice is unchanged. (4) Stage R1 is named "Make the number" (the spoken question stays).
Verifier: a layout unit per portrait size (320x568, 360x780, 390x844, 768x1024), every stage of the three levels in normal text and Aa (and without a voice at 320 and 390): no two of the question box, Rekencorn, rekenrek, tiles, panel, speaker and Show me overlap; the tiles, speaker and buttons sit in the panel; no text runs out of its box; no sideways scroll; tile rows never leave one alone or run uneven; at 780 px tall and above the tiles and speaker are above the fold; the start screen's labels stay in their cards and a card is no taller than its content. Nine planted layout faults and two ring plants, all caught (the first gap plant was too small and was enlarged). The ring check rides on every hiding item of the play unit and on Show me. The old lower-two-thirds check now covers the wide screens only: see decisions.md, one departure from the contract for Jon.
Screenshots at 390x844 in docs/art/lend-me-a-fiver/ (the sandbox has no web fonts, so the faces differ from a phone's). No /updates/ line: the game is unlisted.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

's first commit
EXIT-CONTROL third batch (#1221) merged by merge-pr.py as 59acca0; main's run 51111600053 GREEN. AA-PHONE-FOLD-ADOPT's ruling and claim (#1219) merged as 9eabba1, main's run 51096289989 GREEN (recorded earlier); Jon ruled C at 16:07 (A now, then B), so the item stays claimed and is next after LMAF-PHONE and NUDGE-PHONE.

## 2026-12-22 (cloud): EXIT-CONTROL third batch (Small tier, five games; branch claude/exit-control-3)
Claude Code, worktree ~/mg-exit3. Six Sevens, Bruv, Just Pythag It, Bruv, How Many Parts?, Take a Walk and Football Pitches per Squared Squirrel now carry the shared stage-exit control (stage-exit.js with its default leave, the page's own #againBtn handler, data-confirm second-tap, label "← Exit game"; stage-exit.css). The control sits in each game's HUD row, so no new height. In Aa on a phone the HUD scrolled sideways at 320 (three of the five failed phone-fit's sideways gate on the first run; unchanged main passed), so each page gets the Aa rule its-just-base-60-bruv has (the two controls at .72rem) plus a smaller `.hud-item` min-width (42px). Checked in Chromium at 320, 375, 390 and 1366, normal and Aa: one exit button, two taps leave, no sideways scroll, no page errors; measure-phone-fit --aa matches the recorded lists for all five (the normal run stops at an unrelated local footer-width failure on pages I did not touch; the PR's phone-fit decides); check-answer-lock, check-site-nav and check-asset-styles pass. 76 games are left; the todo row IN-PLAY-EXIT-GAP says what is owed and carries the Aa HUD rule, which five-plus pages now repeat: home may move it into stage-exit.css (shared). Left for next batch: the games with a `.hud` and `a.back-link` (angle-ace, bearing-blitz, binomial-blaster, characteristic-quest, circle-theorem-spotter, component-crusher and others), then the ones without that shape.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-22 (cloud): CLOSE-OUTS carried by EXIT-CONTROL third batch's first commit
AA-PHONE-FOLD-ADOPT's claim and ruling request (#1219) merged by merge-pr.py as 9eabba1; main's run 51096289989 GREEN. The item stays under "In progress (cloud)" in docs/queue/next.md, waiting on the ruling in docs/queue/decisions.md.

## 2026-12-22 (cloud): POSSIBLY-MAYBE-PYTHAGORAS (Small tier, one unlisted game page and its verifier; branch claude/possibly-maybe-pythagoras)
Claude Code, worktree ~/mg-pmp. Pythagoras the hamster's lines (Jon's words, 21 Dec) in `games/possibly-maybe/index.html`: the start line on the menu, a stage intro above each worked example, one right or wrong line above the game's own "Correct." or named-slip line (a shuffled deck per run, so none repeats until its pool is used up), a results line by marks (10, 7-9, 4-6, 0-3). Words only; the game's own feedback lines are unchanged and the game stays unlisted. Each line shows after a "Pythagoras:" label so a student knows who is talking (my addition; remove it if Jon would rather not). Root cause: none (new content); class check: the pool-dealing is local to this page, no other game shares it. `scripts/verify-possibly-maybe.py` gains a `lines` unit against its own verbatim copy of Jon's text (menu, five intros above the example, right and wrong pools, above-the-game's-line order, no repeats, the four result bands) and six planted faults, all caught; the existing fold checks at six sizes pass with the extra line. Next: PERCENTAGE-FLIP-ART.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-22 (cloud): PERCENTAGE-FLIP-ART (Small tier, artwork only; branch claude/percentage-flip-art)
Claude Code, worktree ~/mg-pfa. Took the three files from the head of art/percentage-flip (af6b23b4: the cover at 1200 and 600 px wide and its source under docs/art/percentage-flip/), the picture Jon approved on 18 Dec: four separate cards on the table, filled a quarter, a half, three-quarters and full. Updated its `covers.json` entry (alt, idea, made) to describe it; the home, /op/, /essentials/ cards and the game's start picture already point at the same files, so nothing else derives from it. `apply-covers.py --check` OK. No /updates/ line (a picture on a card; the game itself is unchanged). Row PERCENTAGE-FLIP-ART moved word for word to docs/history/todo-done.md. Next: AA-PHONE-FOLD-ADOPT.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-22 (cloud): CLOSE-OUTS carried by AA-PHONE-FOLD-ADOPT's first commit
PERCENTAGE-FLIP-ART (#1218) merged by merge-pr.py as a588ca5; main's run 51082387714 GREEN. No contract file to move.

## 2026-12-22 (cloud): CLOSE-OUTS carried by PERCENTAGE-FLIP-ART's first commit
POSSIBLY-MAYBE-PYTHAGORAS (#1217) merged by merge-pr.py as 6b46145; main's run 51071888363 GREEN. No contract file to move.

## 2026-12-22 (cloud): CLOSE-OUTS carried by POSSIBLY-MAYBE-PYTHAGORAS's first commit
MAFFS-IT-PLOT-IT (#1215) merged by merge-pr.py as 5f433ed; main's run 51057401037 GREEN. No contract file to move.

## 2026-12-22 (cloud): MAFFS-IT-PLOT-IT (Medium tier, new game on shared parts, merged unlisted; branch claude/maffs-it-plot-it)
Claude Code, worktree ~/mg-plot. Built `games/maffs-it-then-plot-it-bruv/`: three steps a question (table typed on MaffsKeypad, points tapped on MaffsPlot and snapped, the curve drawn then one read-off within half a small square), four stages from `schools/assets/plot-it-gen.js` (fixed seed; 240, 106, 120 and 66 items), a mark a step right first time, leaderboard stage-1..stage-4, calculator "not allowed", `LINES` empty. Root cause of nothing to fix: new build; class check: the generator is the one source, the page and the verifier read it separately. Verifier `scripts/verify-maffs-it-then-plot-it-bruv.py` (in CI, 2 parts) recomputes every table value, read-off, interval and named slip from the printed formula with exact fractions, plays each stage at 375 and 1366 px, sweeps all 532 items at 375 px (grid square never under 22 px), and catches 19 planted faults. Registered in the check lists, roster (row 121, Unlisted), help-audit, timer-policy, launch dates, data/games.json, large-screen data. No /updates/ line (unlisted). Deviations from the brief are in decisions.md. Next: Jon plays it; POSSIBLY-MAYBE-PYTHAGORAS.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-22 (cloud): CLOSE-OUTS carried by MAFFS-IT-PLOT-IT's first commit
FLAKE-CONN-CLOSED (#1210) merged by merge-pr.py as 4921b34; main's run 50876800823 GREEN. No contract file to move.

