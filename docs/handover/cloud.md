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

**Queue** (finished contracts moved to `docs/history/handover-cloud-archive.md`, 19 Oct 2026; on 8 Nov, BRANCH-CLEANUP, every DONE item with an entry below or a history file was taken out and unfinished work became `docs/todo.md` rows, listed in that PR): **Flake (25 Nov):** main run 45574813288 on 8840795 (#906) red only in Content verifiers 26: unit-converter t4-003 (?level=level4, 'e': False); failed jobs rerun once, attempt 2 GREEN. **Flake (14 Nov):** main run 43590939932 on 6f37c69 (#760) red only in Answer lock L7: trig-identity-duel, `Page.goto: Timeout 20000ms exceeded` loading the page from the runner's own server (the merge touched no game, shared asset or checker; the job passed on the PR head); failed jobs rerun once, attempt 2 GREEN. **Flake (5 Nov):** main run 42049027958 on e32608f (#668) red only in Content verifiers 53: the Playwright image pull from mcr.microsoft.com timed out three times, no test ran; failed jobs rerun once (attempt 2). **take-a-walk's random phone-fit reds (375x667 Aa, 320x568 normal) are fixed by TAKE-A-WALK-SEED** (no seed reads the clock; the Gate's clock-seed scan); its layout is todo row TAKE-A-WALK-PHONE-LAYOUT. **Parked (Jon, 3 Nov, Amendment 1 above): every older item in this queue; start none of them.** **Unfinished work, as `docs/todo.md` rows:** WHOSE-SIDE-LISTING (the subtitle, Jon 6 Nov), FOLD-COMPONENTS, KEYPAD-FRACTION, HOW-MANY-PARTS-FRACTION (the FRACTION-STACK follow-up), SIX-PS-LOOK-REDS, PRIME-SPRINT-LOOK-REDS, ESTIMATION-GOLF-ART, HIGHER-POWER-PHONE, SCREENING-ROOM-PANELS and ANSWER-CONTROL-TALL-INPUT (§3); GATE-STEP-4, GATE-STEP-6, PHONE-FIT-DRIVER-RULINGS, SIX-PS-PHONE-FIT, MODE-DIMENSION and START-SCREEN-RULE (§4); BURST-CLEANUP (§7). **burst.js (Jon, 25 Oct):** Do NOT remove `burst.js` or its hooks (a cleanup contract after launch). **Standing rulings from SWEEP-1 (Jon, 13 Oct; the block moved to the archive 4 Nov, copied here unchanged):** **SR-32 (recorded in canon §0.3, 9 Nov) (Jon, 13 Oct; the home lane records it in canon): a CRITICAL level whose fix a standing ruling decides is fixed the same day in its own PR, no unlist, reported to Jon after; stop and ask only for a new stem, context or convention, or if it cannot merge the same day.** **From now on (Jon, 13 Oct):** a verifier that does not check worked steps or hints is a finding; report every typed answer that can be negative behind inputmode="decimal" (so far: log-laws, suvat; listed in the report's batch 6). **Jon, 13 Oct, from now:** an 'Estimate' stem states a method (SR-12) or says 'use the model to estimate' (brief checks g, h).

**Live pointers (kept out of dated entries, Jon 2 Nov; the first four from the 27 Oct entry):**
- **Step 4:** `docs/todo.md` row GATE-STEP-4 (§4).
- **Step 6:** `docs/todo.md` row GATE-STEP-6 (§4).
- **Queue after the freeze:** `docs/todo.md` rows FOLD-COMPONENTS and KEYPAD-FRACTION (§3); measure-phone-fit on `wait_settled` is in GATE-STEP-4 (§4).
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

## 2026-11-29 (cloud): VENN-DIAGRAMS-AGAIN-BUILD (Venn Diagrams AGAIN?, HCF and LCM by prime-factor Venn diagrams in five stages, merged unlisted; `docs/handover/contracts/2026-11-29-venn-diagrams-again-build.md`)

Claude Code (cloud), branch `claude/dazzling-allen-psfotz` from main 0ba121d (4732e35 plus one [skip ci] bot commit). Medium tier (merge on green).
- **Close-out, 3-GON-START-ART:** [#950](https://github.com/OrthogonalMaffs/maffsgames/pull/950) (head b973bf3) squash-merged as faa4304 by merge-pr.py, the only route; its last line, as the contract records it, "main faa4304 run 46286108686: GREEN" (exit 0; not in this session, a fresh container). Main's runs on faa4304, read by `gh api` this session: check-site 46286108686, phone-fit-full 46286108671, pages 46286108341, each success, first attempt. The contract moved to `docs/history/contracts/`.
- **Main before starting:** 4732e35 (#951, home lane) check-site 46288309063, phone-fit-full 46288309050, pages 46288308736, each success.
- **The bank:** the contract's block inserted verbatim before the export line, which gains VENN_STAGES and venn. File sha256 6f9ab852…dcef01d8 (the contract's step 2 figure; its SUCCESS CONDITION abbreviates it as "6f9ab852…c0f361", a typo), block 549c9572…4761fd, venn(1..5) 240 lines c7299efc…dfb407, STAGES.map(bank) unchanged (5bc603ff…8ff5). `gen-six-ps.py --check --only hcf-lcm` PASS; the full `--check` cannot run here (index-laws loads KaTeX from cdn.jsdelivr.net, which this container's proxy refuses): CI runs it.
- **The page:** games/venn-diagrams-again/, on Base 60's structure; every item from MaffsHcfLcm.venn. The diagram's size, circles and tile slots are worked out from the room on screen (two circles: centre distance r first; three circles: a library of layouts searched in order, a second family with unequal pair circles for 320 px phones), never so small that a region cannot hold its tiles at 36 px; a marked diagram is redrawn inert; after marking, the empty tray, Check rows, keypad and the instruction half of the prompt step aside, and as a last resort (SR-35) the student's own marked diagram or Stage 2's question diagram, never the right diagram drawn after a wrong one.
- **The verifier:** scripts/verify-venn-diagrams-again.py, units bank, play 375x667 and fit at the four sizes normal and Aa; --selftest 8 of 8 plants caught.
- **STOP IF hit, first (29 Nov, feedback fit):** at 375x667 in Aa only, 84 Stage 4 wrong-answer screens ended 14 to 67 px below the fold, and s5-04 and s5-10's right diagram after a wrong one 39 px. Ruled by Amendment 1.
- **Amendment 1 (Project Claude, 29 Nov 20:40; saved as `docs/handover/contracts/2026-11-29-venn-diagrams-again-build-amendment-1.md`), applied 30 Nov at ac32f98 and 5364277, main merged in (63e564a):** VENN_CONTEXTS replaced verbatim: file e48c7de2…43da02, block f7478354…381ee5, venn(1..5) 240 lines 70c18fda…493d73, STAGES.map(bank) 5bc603ff…8ff5, each as the amendment states. The right answer's own line is dropped wherever the working states it (the typed HCF and LCM in Stages 2, 3 and 5's three numbers, Stage 4's button and typed answer, the other number); missing powers keeps its line, because its working gives the HCF and LCM, not A and B. The verifier fails if no line shows and the working does not state the answer. Stage 4's choice buttons are 68 px wide (from 74), so "hot dogs" shares their row: the six hot dogs items were still 17 px over without it.
- **Measured after it (local, Chromium 1.63.0):** bank, play and --selftest (8 of 8) PASS; fit 375x667 normal (1430 screens, least room 23 px), 390x844 normal 153 and Aa 45, 1280x720 normal 15 and Aa 4, 1366x768 normal 63 and Aa 6: 0 faults. Stage 4 passes everywhere.
- **STOP IF hit, second (Amendment 1, change 5), ruled:** at 375x667 Aa, s5-04 and s5-10's right diagram after a wrong one still ended 39 px below the fold (666 against 627): that screen never had an answer line. **Jon, 30 Nov 2026:** "(a) for s5-04 and s5-10; and end Stage 4's working with the item's unit". Applied at 2a121f4: after a wrong three-circle diagram the rest of the prompt steps aside, only when the right diagram would otherwise cost the fold (the numbers are labelled on it); Stage 4's working ends "So N unit." (those three words are Claude Code's, for Jon to change). The verifier fails if the prompt is hidden on any other screen, or Stage 4's working does not end on the answer with its unit.
- **Measured after it (local):** the whole verifier PASS, 8 of 8 plants; least room under Next: 375x667 normal 23 px, Aa 2 px (s1-01, a wrong diagram); 390x844 153 and 45; 1280x720 15 and 4; 1366x768 63 and 6.
- **Next:** Gate green on the PR head, then merge-pr.py; the merge commit, its last line and main's runs are recorded by the lane's next task (close-out rule). For Jon to play: https://maffsgames.co.uk/games/venn-diagrams-again/ (each stage, some wrong, a repeated prime in Stage 1's second half, the three-number items).

Record: agent Claude Code; wall n/a (three sessions: contract to the first STOP, Amendment 1 to the second STOP, the ruling to Gate); review cycles 0; amendments 1; usage n/a.


## 2026-11-29 (cloud): 3-GON-START-ART (Jon's line-up picture on 3-gon Line-up's start screen, the game still unlisted; `docs/handover/contracts/2026-11-29-3-gon-start-art.md`)

Claude Code (cloud), branch `claude/ecstatic-wozniak-32d3s1` from main 1806521 (a75cbbe plus three [skip ci] bot commits). Small tier (merge on green).
- **Close-out, INITIALS-STANDARD:** [#947](https://github.com/OrthogonalMaffs/maffsgames/pull/947) squash-merged as 9761c0f (PR head aa2d042) by merge-pr.py, the only route; its last line is not in this session (a fresh container). Main's runs on 9761c0f, read by `gh api` this session: check-site 46184639233, phone-fit-full 46184639261, pages 46184638798, each success, first attempt. The contract moved to `docs/history/contracts/`.
- **Main before starting:** a75cbbe (#949, home lane) check-site 46247121678, phone-fit-full 46247121717, pages 46247121221, each success.
- **The picture:** `origin/art/3-gon-line-up-start` (e43774c) holds `docs/art/3-gon-line-up-start.webp`, sha256 d45f9b1157f29b88cb496149f64c16e2f29d420f4d392fdaacfddd3fbb80096c as the contract states.
- **The picture:** copied byte for byte (`git show`) to `games/3-gon-line-up/assets/start.webp`, sha256 as above, a VP8 WebP of 1672 x 941; nothing under `docs/art/`; the art branch left as it is.
- **The page:** Ice Cream's `.start-art` rule and its `max-height:600px` cap (120 px, cropped from the centre), copied unchanged, at the end of the style block; the contract's img directly after the header div. Nothing else on the page changed.
- **The verifier:** `check_start` in the "bank" unit: the file exists and is a WebP, the img right after the header with src `assets/start.webp`, its width and height equal to the size read from the file's own header, a non-empty alt. Tenth plant, the img's width 1600: caught ("the img is 1600 x 941, the file is 1672 x 941").
- **Ran here:** `--selftest` PASS (10 of 10 caught); the "bank" and "play 375x667" units on the real page, no findings; check-content-safety, check-context-size, check-look-signoff and ci-groups --check PASS. Phone fit is the PR's own run (AGENTS.md); not measured here.
- **Roster:** row 118's description gains "Jon's start picture."; still unlisted. No /updates/ line (unlisted).
- **Report only:** `webp_size` is now copied in five verifiers (Ice Cream, It's a SINE!!, Base 60, Sums in Disguise, 3-gon); one helper in `bank_common.py` would replace them, but that is a shared module outside this contract.
- **Next:** push, the PR, the Gate, merge-pr.py on green.

## 2026-11-28 (cloud): INITIALS-STANDARD (three-letter initials the only way a student names anything: Equatle, 52-dle and Prime or Composite onto MaffsInitials, a guard, the privacy page; `docs/handover/contracts/2026-11-28-initials-standard.md`)

Claude Code (cloud), branch `claude/nice-cerf-3xo0hb` from main 43aa4d4 (87ee5bf plus three [skip ci] bot commits). Medium tier (merge on green).
- **Close-out, ESTIMATION-FOUNDATION (as the contract states it):** [#946](https://github.com/OrthogonalMaffs/maffsgames/pull/946) squash-merged as 87ee5bf by merge-pr.py. Its last line is not in this session (a fresh container); the contract's expected form is "main 87ee5bf run 46134262712: GREEN". Main's runs on 87ee5bf, read by `gh api` this session: check-site 46134262712, phone-fit-full 46134262730, pages 46134261843, each success, first attempt. The contract and Amendment 1 moved to `docs/history/contracts/`.
- **The three pages** (`games/equatle/`, `games/52dle/`, `games/prime-or-composite/`): each name box is an initials box (maxlength 3, autocapitalize characters, letters only as typed, placeholder "Your initials"), checked by the page's `iniCheck`: MaffsInitials.normaliseInitials, three letters, isBlocked with the pop-up's "Those initials are not allowed."; saved to and pre-filled from mfg_initials as the pop-up does; blank is still "Anonymous". `cleanLists()` on load removes the page's own past days' keys and shows a stored name as "---", score kept.
- **The guard:** `scripts/check-name-inputs.py`, two ci-lines. `--selftest && --check` (static): every text input named as a name (placeholder, aria-label, label, id) is maxlength 3, its file calls normaliseInitials and isBlocked (or MaffsProgress.validate), and every read of its value by id goes through them; the site has 4 (the three games and Six Sevens). Three plants on the real pages, each caught. `--pages` (Chromium): a 20-character name, a blocked combination and past days' keys seeded, the page loaded: past days gone, names shown as ---, scores kept, other keys untouched; typing keeps three letters, a blocked one refused, saved initials pre-filled. With equatle's clean-up removed it fails five ways.
- **Ran here:** both lines PASS; verify-equatle, verify-prime-or-composite, verify-52dle PASS; every static check whose ci-deps take games/ PASS; ci-groups.py --check PASS (the two new lines estimated at the default 120 s).
- **Decided for you:** 1-2 letters are refused ("Type three letters, or leave it blank."), as the pop-up never submits under three; a stored three-letter entry on the blocked list is also shown as ---; "Anonymous" and "---" are left as they are. The privacy page also lists game settings and progress (the site stores them, so "everything" needs it), and the GDPR and PECR paragraph's sentence "The only data stored on your device is two local storage preferences" now points to Local Storage, since it would otherwise contradict it; the PECR sentence itself is unchanged.
- **STOP IF checked:** no other page stores or sends something a student types about themselves (the feedback form's optional email aside; /class/'s class name stays in the URL, never sent or stored). No verifier depended on the name.
- **Report only:** `docs/todo.md` §2 ("Local leaderboard wording", equatle's "Submit Score to Leaderboard" for a device-only list) is still owed; this PR changes the name, not the wording, and the contract keeps todo.md out.
- **Next:** push, the PR, the Gate, merge-pr.py on green.

## 2026-11-28 (cloud): ESTIMATION-FOUNDATION (Estimation Engine: every estimate that divides by a decimal is Foundation-paper standard, with the method shown; `docs/handover/contracts/2026-11-28-estimation-foundation.md`)

Claude Code (cloud), branch `claude/estimation-engine-decimal-division-5f5smt` from main 3d370fa. Small tier (merge on green).
- **Close-out, 3-GON-LINE-UP-BUILD (as the contract states it):** [#943](https://github.com/OrthogonalMaffs/maffsgames/pull/943) squash-merged as c5d9d70 by merge-pr.py, its last line "main c5d9d70 run 46125518930: GREEN". Main's runs on c5d9d70: check-site 46125518930, phone-fit-full 46125518849, pages 46125518642, each success, first attempt. end-task.py refused (branch checked out in the primary checkout, the known cloud case; nothing deleted). The contract and its two amendments moved to `docs/history/contracts/`.
- **Claim:** estimation-engine added to `scripts/answer-lock-state.json` in its own commit (9cc5f3f); taken off in this PR.
- **The bank:** C07 and D09 are the contract's two lines, nothing else changed. The verifier's own recomputation agrees with both (0.8 ÷ 0.2 = 4, 3.952; 200 × 0.6 ÷ 0.5 = 240, 234.9). Seven items now divide by a number under 1: B06, D01, D05, D09 by 0.5; B07, C07, D03 by 0.2.
- **The method line (`EE.divisor`, `EE.methodLine`):** the shape's denominator on the rounded numbers, multiplied as exact digits; a `fb-line` directly under the working, on right and wrong answers alike.
- **The verifier:** `divisor()` takes the denominator from the shape (SymPy) on roundings it computes itself; under 1 and not 0.5 or 0.2 fails. On the old bank it fails exactly C07 (0.002) and D09 (0.3). Fifth plant caught on the divisor rule alone. In Chromium: D01 right and wrong show the 0.5 line directly under the working, A01 none, and all 45 items show exactly the line the verifier works out.
- **Decided for you:** the plant also moves D01's first number (21.3 to 29.4), because 20 × 4 ÷ 0.3 does not terminate and the estimate rule would catch it first; as planted (30 × 4 ÷ 0.3 = 400) only the divisor rule fires, and the self-test fails if any other rule does. The /updates/ line names the game as a link, as its neighbours do.
- **Fit, by hand (the PR's phone-fit run is the check):** the seven items, right and wrong, at 320x568, 375x667 and 390x844, normal and Aa: Next above the footer every time (10 px clear at the tightest), the feedback's top never above the window (76 px at 320x568 Aa).
- **Report only, estimation-golf:** three items divide by a number under 1, none at Year 6, KS3 or GCSE: A-Level :684 (÷ h, h = 0.001) and :688 (3 ÷ (1 − 0.5)); Level 4 :696 (340 ÷ 0.5).
- **STOP, ruled (Amendment 1, Project Claude, 28 Nov 2026 09:58; `docs/handover/contracts/2026-11-28-estimation-foundation-amendment-1.md`):** PR [#946](https://github.com/OrthogonalMaffs/maffsgames/pull/946), Content verifiers 85 failed on "estimation.json is not what the game's questions generate": the 6 P's bank is generated from this game. Step 4e: `gen-six-ps.py --write --only estimation`; `schools/assets/six-ps/estimation.json` changes only in BANK:C07 and BANK:D09 (stem, value, two worked lines each; 8 lines). Phone-fit run 46131125422 on f2fcfb2: success.
- **Next:** main merged in, the Gate, merge-pr.py on green.

