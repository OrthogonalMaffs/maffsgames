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

## 2026-12-12 (cloud): START-LAPTOP, covers below Start (contracts `docs/handover/contracts/2026-12-12-start-laptop.md`, `...-start-laptop-2.md`; the third, START-LAPTOP-3, is Jon's 09:09 ruling)
Claude Code, worktree /home/user/maffsgames, branch `new-look-startpic` into `new-look` (PR #1034, not merged). Three contracts, each replacing the last. START-LAPTOP gated "Start above the fold on every game with a picture": 61 games failed at 1280x720 (local Chromium 158) and, with the picture hidden, 5 of 8 re-measured still failed, so the gate was wrong, not the games. START-LAPTOP-2 made the gate a two-measurement test (Start as served and with the picture hidden: `<size> start` fails only where the picture pushes Start below the fold; both below is a tall start screen, reported, `tall_sizes`; selectors from `apply-start-art.py`: `start_picture_selector`, `OWN_ART_SELECTOR`): 46 games failed (42 covers), because Start without a picture ends at 450 to 670px against a 680px fold and a 235px picture cannot fit above it. Jon's ruling, 09:09: covers go below Start. START-LAPTOP-3: `apply-start-art.py` writes each cover immediately before its start-note mount (checked by `--check`, three new planted cases); `prime-or-composite` parked (its mount is in `#intro-box`, Start Game after it; todo PRIME-OR-COMPOSITE-START); all 54 `CAPS` entries removed. Measured with every tier cleared and the covers below (draft, Chromium 158; Aa with real fonts, normal with fallback fonts because the local footer check fails): at 320x568, 375x667, 390x844 and 360x780 every game with Start or a picker below the fold had it there with no picture (a tall start screen), and no start screen scrolled sideways except the games on the sideways lists. Laptop draft with covers below: no cover game fails `<size> start`; the four own-art games factor-race, like-terms-collector, formula-forge and free-daily-pizza are on `known-failures.laptop` (todo rows LAPTOP-START-*); 19 games are tall start screens (SLIM-START); option and Next measurements identical to the run before the move. MATHS-COURT-BACK and START-GHOST-GLYPH are fixed by the move (todo-done). Also: /updates/ line, canon §7.5.4 and §7.6.1, `.claude/rules/analytics.md`, prime-or-composite's large-screen entry restored (page back to its old state).
Waiver (Jon, 12 Dec 2026): the one /updates/ line of 12 Dec 2026 names his family and his daughter's room; he waived the no-family-details rule for that line only. The personal-details scan still applies to everything else.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): START-PICTURES, every listed game opens with its picture (contract `docs/handover/contracts/2026-12-11-start-pictures.md`)
Claude Code, worktree /home/user/maffsgames, branch `new-look-startpic`, merged into `new-look` (PR #1034). `scripts/apply-start-art.py` (write, --check, --selftest; in the Gate) writes each cover as the first child of the start container and links `schools/assets/start-art.css` before the large-screen tag. 87 games gained a picture, 20 keep their own (17 with an image, plus maffscards' and some-thingies' art drawn in the page and who-ate-all-the-pies' stall.webp, found when their verifiers failed), 5 parked (no picture): equatle, estimation-golf, factor-theorem (no start screen; golf's unwired start.webp is GOLF-HEADER), how-many-parts (its verifier forbids an image file) and d-by-dx-why (its large-screen measurement cannot finish: pro-stage-9 in Aa at 1280x801, "the answer was not marked"; owed a todo row). Hand-mapped containers: chart-interrogator `#selector`, tax-theft `#diffScreen`, prime-or-composite `#intro-box`, trig-wars `.briefing`. CAPS (footer-aware): most games hide the picture under 600 px wide because Start sat within 45 px of the fold; tiers short, none, none-short, hide in start-art.css. Large-screen entries re-measured for 7 pages (the picture's breakpoints made them stale); maffscards and some-thingies went back to their b2b11b16 entries, copied verbatim, their pages being byte-identical again. Canon §7.5 line for Project Claude: "A listed game without its own start art opens with its cover, written by scripts/apply-start-art.py and held by its check; a phone cap or hide is a data-start-art in the script's CAPS, never the game's CSS."
Added 12 Dec 2026 (START-LAPTOP): `games/surd-simplifier/index.html` gained, after its `body.accessible .question-text` rule, `@media (max-width:759px){body.accessible .q-card{padding:1rem}}` (Aa on a phone): the Gate failed `layout aa 320x980 alevel[16]: Next ends at 944px, past the 940px fold` twice, identically. A diagnostic commit on `new-look-startpic` (run 48912496463, reverted) showed the question prompt wrapping to 4 lines in CI's Chromium 153 and 3 in the local 158, so the fold sat at 944px against 940px; the padding keeps three lines. Locally only Chromium 158 is available (cdn.playwright.dev is refused), hence todo LOCAL-BROWSER-PIN.
Record: agent Claude Code; wall 2:10; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-SWITCH, canon and todo for the switch-over (contract `docs/handover/contracts/2026-12-11-new-look-switch.md`)

Agent Claude Code, worktree `/home/user/maffsgames`, branch `new-look-switch` (from `origin/new-look` b70fa9c), PR #1034. Steps 0 to 5 done: canon §3.1, §7.5, §7.5.1 and §7.5.2 describe the cream look, and 11 todo rows are in. Step 6: `origin/main` (ed2040f) was already in `new-look`, so no merge and no conflicts. Step 7: D3 reached `new-look` (c6d77e8, five more games); `origin/new-look` merged into the branch with no conflicts, NOT_YET is now 70 (MIGRATED 49), `new-look` fast-forwarded to the branch. PR #1034's description updated for Jon, who merges. **Gate on 0283aae red: one finding, not from this task: `verify-circle-theorem-spotter.py` Aa phone fit (`layout aa 430x1300 item 9`, Next ends at 1270px past the 1260px fold), from D3's Circle Theorem Spotter migration (5fa49b35; D3's head c6d77e8 was red too). Games are outside this contract; home lane to fix, then re-run the Gate.** SR-38's last clause now goes by levels (Jon, 11 Dec). The stale "The levels are the palette rule's (§7.5):" clause before it in canon line 100 is left for the home lane.

## 2026-12-11 (cloud): NEW-LOOK-D2, Six Sevens Bruv, Prime or Composite, Negative Number Line, Free Daily Pizza and Four Quadrant Explorer in cream (contract `docs/handover/contracts/2026-12-11-new-look-d2.md`)

Agent Claude Code, branch `new-look-d2`, merged into `new-look` (PR #1034), not merged to main. One commit per game (f6c46d2, b350c3d, 7645d3d, 5a63549 plus a one-line fix, acd8cb1), each moved NOT_YET to MIGRATED; old to new maps with ratios are in the commit messages. Local runs: `check-theme.py`, each game's verifier, `check-contrast.py --only` (all five pass; it caught Free Daily Pizza's `--on-accent` set to itself, fixed), `measure-phone-fit.py` normal and `--aa` against the untouched page, `measure-large-screen.py --only` for the four large-screen games (`data/large-screen.json`: Six Sevens need_aa 848 to 884; Prime or Composite 683 to 751; Negative Number Line 609/639 to 529/538, the stored figures were stale since NNL-PHONE-NEXT, the untouched page measures 529/530; Free Daily Pizza 757 to 764; tags by `apply-large-screen.py`). Aa-only phone rules: Six Sevens (keys, question and HUD line height), Prime or Composite (buttons and status bar, nothing scrolls sideways now), Negative Number Line (Confirm, Check and Reset line height). `scripts/phone-fit-state.json`: Prime or Composite's aa sideways entry (320x568) removed, as the check calls it stale (lists only shrink). Four Quadrant Explorer: its canvas colours are now `--cv-*` tokens read by one `cv()` helper; no drawing logic changed; the point stays `#6366f1` (4.40 on the canvas) because `verify-four-quadrant-explorer.py` reads that exact pixel. One comment's "#453" became "PR 453" (the theme check read it as a hex colour). Not run here: `check-large-screen.py` (over 30 minutes), the Gate is its proof. Screenshots on `new-look-shots` under `d2/`, with real fonts and KaTeX from `scripts/fonts/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-D1, Like Terms Collector, Estimation Golf and Sequence Solver in cream (contract `docs/handover/contracts/2026-12-11-new-look-d1.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. Three commits (d915827, c86357f, 292ed41), one game each, each moved NOT_YET to MIGRATED; `scripts/check-theme.py` passes with all three enforced (list moves only). Each game keeps its own hues deepened for cream; old to new maps with ratios are in the commit messages and the PR comment. Estimation Golf's one script colour (the result grade) now sets `var(--x)` strings, same branches. Its serif and typewriter faces are gone (allowed stacks only). Nothing else in the three games changed. Screenshots (18 WebP) on `new-look-shots` under `d1/`, made with KaTeX and the two fonts served from npm through the browser router, so maths and type are real. Results shots are forced end states (scores are made up). Gate fixes after the first push (all green on 59d47b0): `check-teacher-invite.py`'s selftest plants its fault by the literal `var(--ink)` to `var(--cream)` on Golf's invite line, so Golf keeps `--ink`/`--cream` as aliases (13af718); linking theme.css brings fold.css's `max-width:600px` breakpoint, so Like Terms Collector's `data/large-screen.json` entry was re-measured with `measure-large-screen.py` (need_aa 612 to 637, measured here in fallback type, Outfit unreachable) (2b5fd2a); Golf's header was wider in Aa once its headings followed Aa's font, so Aa-only rules in its 820px block tighten the header (59d47b0). Not mine, left as found: Estimation Golf's scorecard footer rows have 5 cells under a 4-column header, so a narrow blank strip shows at the table's right edge.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NNL-SHARD, Negative Number Line's verifier under SHARD (contract `docs/handover/contracts/2026-12-11-nnl-shard.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. Answers B1's stop (PR budget, Content verifiers 172: 185 s of a 270 s line). `scripts/verify-negative-number-line.py` is `# ci-shards: ... | | 2` with 22 named units (bank keys, Calculate options, moving on, helper and Place It at 1000px, arrow keys, 3 phones, 6 wrong-answer screens, 8 plants); no assertion changed, a full local run printed the same output as before (200 s whole, 99 s and 102 s as two parts). `ci_shards.py`, `ci-groups.py`, the pack and timings are untouched: the two new lines are WARN (no main time yet) until main's timings job records them. B1 counts as done when this Gate is green.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-B1, the shared page stylesheets in cream (contract `docs/handover/contracts/2026-12-11-new-look-b1.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged; C3's Gate was green first (214 checks). Cream set in `site-footer.css` (ink band, paper links, still 40 px), `page-bar.css` (paper, ink edge as an inset shadow so 48 px holds), `parents/guide.css`, `ugh-stats.css`, `featured.css` (ink band, yellow flag and button: teal on ink is 2.2:1) and `card-filter.css`; `uses.css` is generated, so its source `scripts/build-uses.py` changed and was rerun. No page file changed. For B2: `/essentials/`' own CSS (pale-blue body, navy heading), `NO_ROUTE` `#1a2744` in the generated uses pages, the Ugh, stats chart colours in `ugh-stats.js`. `check-uses.py --check` and `--selftest` need Python Playwright (absent here): the Gate is their proof.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-C3, the finder together and the rooms' ink edge (contract `docs/handover/contracts/2026-12-11-new-look-c3.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. `index.html`: level bar, topic bar, tiles, tabs, results bar, the Ugh, stats card (moved inside `#finderBody`), New and updated and the grid now sit together; the three strips (When will I use this?, Parent guides, Misunderstood Maths) follow `#noResults`; markup moved only, plus `.finder-body{margin-bottom:32px}`. `engine.css`: ink edge (`--text`) on `.btn` (inset 2px shadow, so no size change; `.btn.ghost` resets it), `.a11y-toggle.active` (2px border) and both slider thumbs (border `--accent-ink` to `--text`); the dial hub `.boss` is a drawing, left alone. `verify-finder.py` gained `block_faults` (no feature panel between the level bar and `#gameGrid`; strips below, in order) and one plant. Python Playwright is missing here, so the four verifiers ran only as far as the static unit; the Gate is the proof. No check asserted the old order. Screenshots on `new-look-shots` under `c3/`.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-C2, the escape rooms in cream (contract `docs/handover/contracts/2026-12-11-new-look-c2.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. `escape-rooms/assets/engine.css` carries the cream set; `--accent` is split into fill (`--accent`, 5 uses) and ink (`--accent-ink`, 21 uses), with `--on-accent` and `--on-red`. `engine.js` :653's wedge is now `class="wedge"` (CSS). Deviations from step 3, each a measured failure: slider-thumb borders and the dial hub are `--accent-ink` (a `--surface` border is 1.4:1 on the thumb); the wedge has an ink edge; the low-clock pulse dips to 0.8, not 0.45; "searched, nothing" objects are dashed and muted, not half-opaque. Pair ratios and 19 screenshots (`new-look-shots`, `c2/`) are in the PR #1034 comment. The allowlist's PHONE-SCROLL entry still describes engine.css truly. Local browser checks not run (no Python Playwright here); the Gate is the proof.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-C1c, Unit Converter onto the shared theme (contract `docs/handover/contracts/2026-12-11-new-look-c1c.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. `games/unit-converter/` only, plus its move from NOT_YET to MIGRATED in `check-theme.py` (no rule changed): exact theme link, `data-theme="light"`, no own fonts, own tokens `--primary #155e75` and `--accent #92400e`, `--on-primary`, three tints from the theme's tokens, no hex outside `:root`. Every pair measured, none darkened (ratios in the #1034 comment). 6 screenshots on `new-look-shots` under `c1c/`. Nothing open.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-C1b, one cream palette (contract `docs/handover/contracts/2026-12-11-new-look-c1b.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. The dark palette is retired (Jon, 11 Dec): `check-theme.py` `palette()` gives light for every known level (unknown still raises; `palette_unit()` runs on every run of the check, so no Gate line changed), `theme.css` has no dark block, and `cast-away` and `d-by-dx-why` carry `data-theme="light"` with the contract's colour sets. Every pair measured and passing with no darkening (comment on #1034 lists the ratios); C1's accent table moved to `docs/history/new-look-c1-accents.md`. 12 screenshots on `new-look-shots` under `c1b/`. Open: the tapped quadrant in Cast Away is a fill only (1.19:1), as before; reported. Canon §7.5's palette rule still says dark until the switch-over.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (cloud): NEW-LOOK-C1, the new look in theme.css (contract `docs/handover/contracts/2026-12-11-new-look-c1.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. `schools/assets/theme.css` only: the light and dark base tokens now carry the new look and its header holds the measured contrast table. Every base text pair is at least 4.5:1 (lowest: dark `--wrong` on `--surface-alt`, 4.61) and both borders clear 3:1 (lowest 3.83). Dark `--surface-alt` chosen: `#273450`. `check-theme.py` passes; no game page edited.

**Accent report** (every `--accent` as text on its palette's new `--bg` and `--surface`; the palette is the page's `data-theme`; `--accent-dim` is a tint used as a fill, never as text, so its ratio is shown for the record and not judged; a value that is not a plain hex is `n/a`). **Open accent failures: 1, `unit-converter`** (`#f59e0b`, 2.01 / 2.12): its page has no `data-theme`, so theme.css's tokens never apply to it and its accent sits on its own background; it is task D's, not a theme.css change. All other 35 games' `--accent` clear 4.5:1 on both backgrounds (lowest `estimation-engine` 4.70, `split-it` 4.70).

The accent table (36 games): `docs/history/new-look-c1-accents.md`.

Screenshots: 36 start screens at 360×780, WebP, on branch `new-look-shots` under `c1/<slug>.webp`, linked from the PR #1034 comment.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-10 (cloud): ART-1033 (Art (Chat) #1033, four extra covers; THREE-GON-LIST's close-out; `docs/handover/contracts/2026-12-10-art-1033.md`)

Claude Code (cloud), branch `claude/art-1033-179693144622157` from main 345e2ea (main's a24a51d and d574099 merged in by an ordinary merge). Small tier: merge on green.
- **Step 0:** the close-out of THREE-GON-LIST (#1032, 277d3df) in the first commit (333408a): both contract files to docs/history/contracts/; main's runs on 277d3df recorded in its entry; the cancelled first attempt in the Queue as a flake.
- **Step 1:** #1033 (codex/art-four-extra-covers) changes 9 files against main, all under `docs/art/covers/` (8 WebPs and covers.json), not touched. Taken out of draft (REST ready_for_review). Its head 3a4cacf sits on 277d3df, main's newest merge, so no merge of main was needed. Merged by `merge-pr.py 1033 --head 3a4cacf --watch --wait 3600`, exit 0, squash a24a51d; its last line "main a24a51d run 48632854274: GREEN". Main's runs on a24a51d, attempt 1: check-site 48632854274, phone-fit-full 48632854479, pages 48632850725, all success.
- **Step 2:** the close-out goes in its own small PR (this branch), not on #1033's branch, so that an art PR stays limited to `docs/art/covers/`. Its own merge is recorded by the lane's next task (the close-out rule).
- Done: #1033 merged and live. Review state: none asked (Small).

Record: agent Claude Code; wall 0:45 (from the contract's arrival, about 19:25, to hand-off); review cycles 0; amendments 0; usage n/a.

