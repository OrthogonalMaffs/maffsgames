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

## 2026-12-24 (cloud): EXIT-CONTROL eighteenth batch, factor-race, percentage-flip, prime-factorisation, modular-battle and fraction-equivalence (Small tier; claimed in #1280; branch claude/exit-batch-18; worktree /root/mg-exit18)
Root cause: five more games had no way back to their start while playing; they were free to take the shared stage-exit control once BACK-LINK-CLASS (#1275) gave them `a.back-link`. Class check: shared control, local wiring per page (each page's own play element and clock). Each toggles `.active` on its play element (`#questionArea`, `#mainGame`) beside its own `.visible`; `exitGame()` clears the page's clock, `MaffsLock.newSession()`, `_ggAbandoned=false`, and shows the start screen, recording nothing. In play on a phone (max-width 480px) the header title is hidden, so the exit row keeps the header at main's height: measured against main at 320/375/390, normal and Aa, every header is equal or shorter (the long-label wrap of 47 to 85 px without the rule is gone; modular-battle's Aa header, which scrolled sideways by 80px, does not). Chromium exit test at 320x568, 375x667 and 1366x768, normal and Aa: no button before play, exactly one in play, a second tap returns to the start, a fresh start works, 0 fails. factor-race is the only migrated page (data/large-screen.json refreshed, need unchanged). verify-factor-race, -percentage-flip, -prime-factorisation, -modular-battle, -fraction-equivalence, check-site-nav, check-asset-styles, check-theme, check-start-back-link and check-large-screen --static pass. todo 24 to 19 games; nine of the back-link pages remain.
CLOSE-OUTS: #1275 (BACK-LINK-CLASS) merged 0ff0a96 (main run 51660563406 GREEN); #1274 closed unmerged, its claim superseded by #1277's own work; #1280 (claim) merged.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-24 (cloud): BACK-LINK-CLASS, 14 `a.back` links also carry `back-link` (Small tier; branch claude/back-link-class; worktree /root/mg-blc2)
Root cause: the site has two markups for the page's back link, and site-nav.js and stage-exit.js read only `a.back-link`, so these 14 games missed the hub-return rule and could not take the exit control. Class check: architectural, fixed at the one definition of "the back link" (the class), after home's SITE-NAV-BARE-BACK (#1271) made site-nav keep a bare "← Back" text; the pages' own `.back` look is kept. Canon 7.5.8's sentence "No game's header or back-link markup is edited" now names this exception. **Re-measured as ruled** (320x568, the hub remembered, against main): from /op/ and from / each of the 14 headers is identical to main (link and row heights unchanged, no sideways scroll); the link goes to the hub with `aria-label` "Back to OP for Secondary" and keeps "← Back". Earlier STOP IF (13 of 14 wrapped) is cleared by #1271. site-nav, asset-styles, theme and start-back-link checks pass; the Gate's phone-fit decides the rest. These 14 pages now take EXIT-CONTROL batches.
CLOSE-OUTS: #1273 merged 1614940 (main run 51638715030 GREEN).
Record: agent Claude Code; wall n/a; review cycles 1 (the STOP IF and its ruling); amendments 0; usage n/a.

## 2026-12-24 (cloud): EXIT-CONTROL sixteenth batch, chart-interrogator and maffscards (Small tier; claimed in #1270; branch claude/exit-control-17; worktree /root/mg-exit17)
Root cause: neither page gives an in-play route back to its start (todo IN-PLAY-EXIT-GAP). Class check: the single-selector path again (page toggles `.active` on its play element; `exitGame()` clears the clock and leaves without recording). maffscards has a shared-layer cause too: stage-exit.css line 7 hides the inline row whenever `#game` is active, so on a page with its HUD outside `#game` the button never showed; local override on the page and a decisions.md entry (EXIT-CONTROL-INLINE-ID) proposing the shared fix. maffscards is large-screen migrated: `measure-large-screen.py --only maffscards` and `apply-large-screen.py` refreshed its entry (need 535 to 524, need_aa 540 to 557); its verifier first failed (art cards 6 to 9 px above the page at 1280 and 1920) because the inline row's negative margins shortened the top bar, so the page keeps the bar's own height and the verifier passes. Exit test at 320, 375, 1366, normal and Aa, 0 failures; headers compared with main on a local http server (no new overflow, maffscards' top bar the same height); both verifiers, site-nav, asset-styles, theme, large-screen and apply-start-art pass; phone-fit Aa and laptop pass or are the page's known failures.
**Left out:** higher-power (two in-play screens: waits for STAGE-EXIT-MULTI); the BACK-LINK-CLASS 14 wait for SITE-NAV-BARE-BACK (then push eebe4d25 and re-measure from /op/ at 320, per the ruling).
CLOSE-OUTS: #1269 (fifteenth batch) merged e210002 (main run 51615457032 GREEN); #1270 (claim) merged.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-24 (cloud): EXIT-CONTROL fifteenth batch, prime-or-composite and tax-theft; BACK-LINK-CLASS stopped (Small tier; claimed in #1268; branch claude/exit-control-16; worktree /root/mg-exit16)
Root cause: neither page gives an in-play route back to its start (todo IN-PLAY-EXIT-GAP). Class check: the single-selector path Project Claude ruled (decisions.md, 24 Dec): neither page has `.screen`s, so each toggles `.active` on its play element (prime-or-composite `#arena`, tax-theft `#gameContainer`) beside its own show/hide code and `exitGame()` returns to the start with timers cleared (MaffsLock.clearTimers, cancelAnimationFrame), a new MaffsLock session and no event or score. prime-or-composite is large-screen migrated: linking stage-exit.css adds the 360 and 420 px breakpoints to its page, so data/large-screen.json is refreshed by `measure-large-screen.py --only prime-or-composite` (the height needs, 644 and 751, are unchanged; its question counts there now read 636 where the old entry read 792, so the entry was stale, not changed by this batch). In Aa on a phone prime-or-composite's header overflowed (88, 33 and 18 px at 320, 375 and 390) and now keeps Exit game only in play; tax-theft's header is unchanged at every size. Exit test at 320, 375 and 1366, normal and Aa, 0 failures, with a fresh start after Exit; both verifiers, site-nav, asset-styles, theme, large-screen and apply-start-art pass; phone-fit Aa and laptop pass for both; normal-mode header widths checked against main on a local http server.
**BACK-LINK-CLASS stopped** at its STOP IF: with the hub label, 13 of the 14 headers wrap from a hub at 320; the figures and a recommendation are in decisions.md. Nothing for it was pushed. I deleted the answered EXIT-CONTROL-SHELL entries as asked.
CLOSE-OUTS: #1267 (fourteenth batch) merged 90476b6 (main run 51601329059 GREEN); #1268 (the claims) is open, and this PR merges after it.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

