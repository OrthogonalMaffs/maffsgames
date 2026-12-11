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

## 2026-12-11 (cloud): NEW-LOOK-C1, the new look in theme.css (contract `docs/handover/contracts/2026-12-11-new-look-c1.md`)

Agent Claude Code, branch `new-look` (PR #1034), not merged. `schools/assets/theme.css` only: the light and dark base tokens now carry the new look and its header holds the measured contrast table. Every base text pair is at least 4.5:1 (lowest: dark `--wrong` on `--surface-alt`, 4.61) and both borders clear 3:1 (lowest 3.83). Dark `--surface-alt` chosen: `#273450`. `check-theme.py` passes; no game page edited.

**Accent report** (every `--accent` as text on its palette's new `--bg` and `--surface`; the palette is the page's `data-theme`; `--accent-dim` is a tint used as a fill, never as text, so its ratio is shown for the record and not judged; a value that is not a plain hex is `n/a`). **Open accent failures: 1, `unit-converter`** (`#f59e0b`, 2.01 / 2.12): its page has no `data-theme`, so theme.css's tokens never apply to it and its accent sits on its own background; it is task D's, not a theme.css change. All other 35 games' `--accent` clear 4.5:1 on both backgrounds (lowest `estimation-engine` 4.70, `split-it` 4.70).

| Game | Palette | Token | Colour | on --bg | on --surface |
|---|---|---|---|---|---|
| 3-gon-line-up | light | --accent | `#1e3a8a` | 9.70 | 10.20 |
| 3-gon-line-up | light | --accent-dim (fill) | `#e6ebf7` | 1.12 | 1.18 |
| 52dle | light | --accent | `#6d28d9` | 6.65 | 7.00 |
| 52dle | light | --accent-dim (fill) | `#ede9fe` | 1.11 | 1.17 |
| as-you-can-see | light | --accent | `#0b6666` | 6.33 | 6.66 |
| as-you-can-see | light | --accent-dim (fill) | `#dcf1ef` | 1.10 | 1.16 |
| cast-away | dark | --accent | `#5eead4` | 11.09 | 8.91 |
| cast-away | dark | --accent-dim (fill) | `#123c3a` | 1.35 | 1.09 |
| correlation-or-coincidence | light | --accent | `#0f766e` | 5.13 | 5.39 |
| correlation-or-coincidence | light | --accent-dim (fill) | `#ccfbf1` | 1.06 | 1.11 |
| d-by-dx-why | dark | --accent | `#c4b5fd` | 8.89 | 7.14 |
| d-by-dx-why | dark | --accent-dim (fill) | `#2b2750` | 1.18 | 1.06 |
| distinctly-average | light | --accent | `#5b3fc9` | 6.56 | 6.90 |
| distinctly-average | light | --accent-dim | `rgba(91,63,201,0.12)` | n/a (not a plain hex) | n/a |
| equatle | light | --accent | `#0f766e` | 5.13 | 5.39 |
| equatle | light | --accent-dim (fill) | `#ccfbf1` | 1.06 | 1.11 |
| estimation-engine | light | --accent | `#b45309` | 4.70 | 4.95 |
| estimation-engine | light | --accent-dim (fill) | `#fef3c7` | 1.04 | 1.10 |
| factor-race | light | --accent | `#4338ca` | 7.40 | 7.78 |
| factor-race | light | --accent-dim (fill) | `#e0e7ff` | 1.15 | 1.21 |
| fraction-equivalence | light | --accent | `#1d4ed8` | 6.28 | 6.60 |
| fraction-equivalence | light | --accent-dim (fill) | `#dbeafe` | 1.14 | 1.20 |
| hc-factor | light | --accent | `#7a2a8c` | 7.75 | 8.15 |
| hc-factor | light | --accent-dim (fill) | `#f3e8f7` | 1.11 | 1.17 |
| how-many-parts | light | --accent | `#7b4a26` | 6.90 | 7.26 |
| how-many-parts | light | --accent-dim (fill) | `#f3e5d6` | 1.16 | 1.22 |
| i-dropped-my-ice-cream | light | --accent | `#be185d` | 5.65 | 5.95 |
| i-dropped-my-ice-cream | light | --accent-dim (fill) | `#fce7f3` | 1.10 | 1.16 |
| i-found-a-mark | light | --accent | `#8a4b12` | 6.35 | 6.68 |
| i-found-a-mark | light | --accent-dim (fill) | `#f6ead9` | 1.11 | 1.17 |
| its-a-sine | light | --accent | `#0f766e` | 5.13 | 5.39 |
| its-a-sine | light | --accent-dim (fill) | `#ccfbf1` | 1.06 | 1.11 |
| its-just-base-60-bruv | light | --accent | `#7c3f1d` | 7.61 | 8.00 |
| its-just-base-60-bruv | light | --accent-dim (fill) | `#f5e9e0` | 1.12 | 1.17 |
| its-on-sale | light | --accent | `#b3261e` | 6.12 | 6.44 |
| its-on-sale | light | --accent-dim (fill) | `#fbe9e7` | 1.10 | 1.15 |
| just-pythag-it-bruv | light | --accent | `#6d28d9` | 6.65 | 7.00 |
| just-pythag-it-bruv | light | --accent-dim (fill) | `#ede9fe` | 1.11 | 1.17 |
| maffscards | light | --accent | `#0f766e` | 5.13 | 5.39 |
| maffscards | light | --accent-dim (fill) | `#ccfbf1` | 1.06 | 1.11 |
| percentage-flip | light | --accent | `#be185d` | 5.65 | 5.95 |
| percentage-flip | light | --accent-dim (fill) | `#fce7f3` | 1.10 | 1.16 |
| possibly-maybe | light | --accent | `#6a3fa0` | 6.95 | 7.30 |
| possibly-maybe | light | --accent-dim (fill) | `#ece4f6` | 1.16 | 1.22 |
| prime-factorisation | light | --accent | `#0f766e` | 5.13 | 5.39 |
| prime-factorisation | light | --accent-dim (fill) | `#ccfbf1` | 1.06 | 1.11 |
| scale-factor-scaling | light | --accent | `#0e7490` | 5.02 | 5.28 |
| simultaneous-solver | light | --accent | `#1d4ed8` | 6.28 | 6.60 |
| simultaneous-solver | light | --accent-dim (fill) | `#dbeafe` | 1.14 | 1.20 |
| some-thingies | light | --accent | `#4f46e5` | 5.89 | 6.19 |
| some-thingies | light | --accent-dim (fill) | `#e0e7ff` | 1.15 | 1.21 |
| split-it | light | --accent | `#15803d` | 4.70 | 4.94 |
| split-it | light | --accent-dim (fill) | `#dcfce7` | 1.03 | 1.08 |
| squared-squirrel | light | --accent | `#7a3e12` | 7.79 | 8.19 |
| squared-squirrel | light | --accent-dim (fill) | `#f5e6d8` | 1.14 | 1.20 |
| sums-in-disguise | light | --accent | `#6d28d9` | 6.65 | 7.00 |
| sums-in-disguise | light | --accent-dim (fill) | `#ede9fe` | 1.11 | 1.17 |
| take-a-walk | light | --accent | `#256029` | 7.06 | 7.43 |
| take-a-walk | light | --accent-dim (fill) | `#e3f1df` | 1.10 | 1.15 |
| think-of-a-number | light | --accent | `#4f46e5` | 5.89 | 6.19 |
| think-of-a-number | light | --accent-dim | `color-mix(in srgb,var(--accent) 14%,var(--surface))` | n/a (not a plain hex) | n/a |
| unit-converter | none | --accent | `#f59e0b` | **2.01 ✗** | **2.12 ✗** |
| venn-diagrams-again | light | --accent | `#0f766e` | 5.13 | 5.39 |
| venn-diagrams-again | light | --accent-dim (fill) | `#e3f3f1` | 1.07 | 1.13 |
| who-ate-all-the-pies | light | --accent | `#742a3d` | 9.18 | 9.66 |
| who-ate-all-the-pies | light | --accent-dim (fill) | `#f6e9ec` | 1.11 | 1.16 |
| whose-side-are-you-on | light | --accent | `#4b3f9e` | 7.85 | 8.26 |
| whose-side-are-you-on | light | --accent-dim (fill) | `#ebe9f7` | 1.12 | 1.18 |
| y-so-steep | light | --accent | `#0b6b6b` | 5.91 | 6.21 |
| y-so-steep | light | --accent-dim (fill) | `#e0f2f1` | 1.08 | 1.14 |

**Gate on 37291de: check-site GREEN; phone-fit-full RED, one finding, parked (STOP IF: a check needs a game page edited).** Contrast, normal and Aa modes: `venn-diagrams-again`, `button.reg-btn` ("32 only"), the game's own `#a8530b` text on the new light `--surface-alt` `#f3ead2`: 4.48:1, needs 4.5. Before C1 that button sat on `#f1f5f9` and passed. theme.css cannot fix it without changing the contract's `--surface-alt`; the fixes are the game's (darken `#a8530b` a shade, task D) or an entry in `scripts/contrast-state.json`. Both are outside C1's files, so neither was done. Needs Jon or Project Claude to choose. All other games pass contrast.

Screenshots: 36 start screens at 360×780, WebP, on branch `new-look-shots` under `c1/<slug>.webp`, linked from the PR #1034 comment.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-10 (cloud): ART-1033 (Art (Chat) #1033, four extra covers; THREE-GON-LIST's close-out; `docs/handover/contracts/2026-12-10-art-1033.md`)

Claude Code (cloud), branch `claude/art-1033-179693144622157` from main 345e2ea (main's a24a51d and d574099 merged in by an ordinary merge). Small tier: merge on green.
- **Step 0:** the close-out of THREE-GON-LIST (#1032, 277d3df) in the first commit (333408a): both contract files to docs/history/contracts/; main's runs on 277d3df recorded in its entry; the cancelled first attempt in the Queue as a flake.
- **Step 1:** #1033 (codex/art-four-extra-covers) changes 9 files against main, all under `docs/art/covers/` (8 WebPs and covers.json), not touched. Taken out of draft (REST ready_for_review). Its head 3a4cacf sits on 277d3df, main's newest merge, so no merge of main was needed. Merged by `merge-pr.py 1033 --head 3a4cacf --watch --wait 3600`, exit 0, squash a24a51d; its last line "main a24a51d run 48632854274: GREEN". Main's runs on a24a51d, attempt 1: check-site 48632854274, phone-fit-full 48632854479, pages 48632850725, all success.
- **Step 2:** the close-out goes in its own small PR (this branch), not on #1033's branch, so that an art PR stays limited to `docs/art/covers/`. Its own merge is recorded by the lane's next task (the close-out rule).
- Done: #1033 merged and live. Review state: none asked (Small).

Record: agent Claude Code; wall 0:45 (from the contract's arrival, about 19:25, to hand-off); review cycles 0; amendments 0; usage n/a.

