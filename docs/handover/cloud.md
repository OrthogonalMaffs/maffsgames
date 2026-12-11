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

**Queue** (finished contracts moved to `docs/history/handover-cloud-archive.md`, 19 Oct 2026; on 8 Nov, BRANCH-CLEANUP, every DONE item with an entry below or a history file was taken out and unfinished work became `docs/todo.md` rows, listed in that PR): **Flake (10 Dec):** #1029's Gate, check-site 48579297085 on ae9202f, red only in Content verifiers 55: Just Pythag It, Bruv, part 3 of 3, "the figure is 602px wide, the SVG 602px, its viewBox 654" (the PR changed neither that game nor its verifier); failed jobs rerun once, attempt 2 GREEN. **Flake (25 Nov):** main run 45574813288 on 8840795 (#906) red only in Content verifiers 26: unit-converter t4-003 (?level=level4, 'e': False); failed jobs rerun once, attempt 2 GREEN. **Flake (14 Nov):** main run 43590939932 on 6f37c69 (#760) red only in Answer lock L7: trig-identity-duel, `Page.goto: Timeout 20000ms exceeded` loading the page from the runner's own server (the merge touched no game, shared asset or checker; the job passed on the PR head); failed jobs rerun once, attempt 2 GREEN. **Flake (5 Nov):** main run 42049027958 on e32608f (#668) red only in Content verifiers 53: the Playwright image pull from mcr.microsoft.com timed out three times, no test ran; failed jobs rerun once (attempt 2). **take-a-walk's random phone-fit reds (375x667 Aa, 320x568 normal) are fixed by TAKE-A-WALK-SEED** (no seed reads the clock; the Gate's clock-seed scan); its layout is todo row TAKE-A-WALK-PHONE-LAYOUT. **Parked (Jon, 3 Nov, Amendment 1 above): every older item in this queue; start none of them.** **Unfinished work, as `docs/todo.md` rows:** WHOSE-SIDE-LISTING (the subtitle, Jon 6 Nov), FOLD-COMPONENTS, HOW-MANY-PARTS-FRACTION (the FRACTION-STACK follow-up), SIX-PS-LOOK-REDS, PRIME-SPRINT-LOOK-REDS, ESTIMATION-GOLF-ART, HIGHER-POWER-PHONE, SCREENING-ROOM-PANELS and ANSWER-CONTROL-TALL-INPUT (§3); GATE-STEP-4, GATE-STEP-6, PHONE-FIT-DRIVER-RULINGS, SIX-PS-PHONE-FIT, MODE-DIMENSION and START-SCREEN-RULE (§4); BURST-CLEANUP (§7). **burst.js (Jon, 25 Oct):** Do NOT remove `burst.js` or its hooks (a cleanup contract after launch). **Standing rulings from SWEEP-1 (Jon, 13 Oct; the block moved to the archive 4 Nov, copied here unchanged):** **SR-32 (recorded in canon §0.3, 9 Nov) (Jon, 13 Oct; the home lane records it in canon): a CRITICAL level whose fix a standing ruling decides is fixed the same day in its own PR, no unlist, reported to Jon after; stop and ask only for a new stem, context or convention, or if it cannot merge the same day.** **From now on (Jon, 13 Oct):** a verifier that does not check worked steps or hints is a finding; report every typed answer that can be negative behind inputmode="decimal" (so far: log-laws, suvat; listed in the report's batch 6). **Jon, 13 Oct, from now:** an 'Estimate' stem states a method (SR-12) or says 'use the model to estimate' (brief checks g, h).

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

Screenshots: 36 start screens at 360×780, WebP, on branch `new-look-shots` under `c1/<slug>.webp`, linked from the PR #1034 comment.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-10 (cloud): THREE-GON-LIST (3-gon Line-up listed under GCSE; DI Polly Gon's lines; the witness pair reworded; Art (Chat) #1028 and #1031; `docs/handover/contracts/2026-12-10-three-gon-list.md`)

Claude Code (cloud), branch `claude/ecstatic-bardeen-h3p8wg` from main a0107a7 (main's 76c8a40, a handover archive, merged in by an ordinary merge). Small tier: merge on green.
- **Step 0:** close-out of LIST-TWO-DEC in the first commit (its entry below; the Gate flake in the Queue).
- **Step 0a:** #1028 (codex/art-3-gon-lineup-retouch) changes only games/3-gon-line-up/assets/start.webp (1672 x 941, the img's size unchanged); #1031 (codex/art-essentials-cover) against main changes 81 files, all under `docs/art/covers/` (3 against its old base, #1030's branch). Both taken out of draft; #1031's base set to main. Both were behind main: origin/main merged into each by an ordinary merge commit (#1028 76f9ac8, #1031 ab271e7; no conflict; the picture and every covers file byte-identical to the branch's own), pushed. **#1031** merged by `merge-pr.py 1031 --head ab271e7 --watch --wait 3600`, exit 0, squash 034b163, its last line "main 034b163 run 48598368830: GREEN"; main's runs on 034b163, attempt 1: check-site 48598368830, phone-fit-full 48598367924 and 48599656297, pages 48598365228, all success. **#1030** closed unmerged with "Included in #1031, merged as 034b163; Jon approved both." **#1028**: origin/main merged into its branch again after #1031 (03edd79; still only start.webp against main, byte-identical), merged by `merge-pr.py 1028 --head 03edd79 --watch --wait 3600`, exit 0, squash 9d4e366, its last line "main 9d4e366 run 48606706051: GREEN"; main's runs on 9d4e366, attempt 1: check-site 48606706051, phone-fit-full 48606706075, pages 48606703874, all success. This branch then merged main (8d9b5b1) for its own Gate.
- **Step 1:** LINES witness_believed and witness_doubted as the contract; the comment says final (Jon, 10 Dec 2026); LINES_WANT's two strings, its comment naming this contract.
- **Step 2 (as Amendment 1 placed the openings):** POLLY next to LINES, six strings verbatim. `start` in `<p class="polly" id="pollyStart">` directly after the start picture; `full`, `through`, `low` in `#pollyResult` under the score ("out of 8"), by score; `stage3` and `stage4` in `#pollyNext`, on Stage 2's and Stage 3's results screens, between the band line and "Next: Stage 3" or "Next: Stage 4"; none on any question screen. All by textContent; one class `.polly` in the page's text colour and size. Verifier unit "polly 375x667": the six strings; the start line; no Polly line on any question of any stage; runs of 8, 4, 3 and 8 right in Stages 1-4: the band under the score, and the next stage's line above Next after Stages 2 and 3 only. Six local plants (a string changed, the band boundary, the Stage 3 line after Stage 1 too, the opening line moved under the buttons, a line on question 1, the start line moved) all caught; not added to PLANTS (the contract allows one unit).
- **Fold (SR-35), first placement:** measured locally on main and the branch, every Stage 3 and 4 item through `G3.ui.preview` (a one-item run, so always question 1), step 1 and step 2. With the opening line kept through step 2, five Stage 4 items whose witness is right put step 2's rule buttons 27 px under the fold at 320x568 Aa (124 px clear on main): fixed then by the line giving way once the witness was judged.
- **Amendment 1 (`docs/handover/contracts/2026-12-10-three-gon-list-a1.md`), measured the same way at 320x568, 375x667, 390x844 and 1280x720, normal and Aa:** with the opening line on question 1, every answer control sat lower than on main at all eight, by 23 to 152 px (the line is in the flow above the question on both layouts; the board is width-capped, so it does not shrink to give the room back), so no size was left to show it. Px from the fold, main -> with the line: Stage 3 "Not enough evidence" 320x568 67 above -> 0 (on the fold); 320x568 Aa 49 below -> 152 below; 375x667 183 above -> 137 above; 375x667 Aa 125 -> 47 above; 390x844 352 -> 306 above; 390x844 Aa 294 -> 216 above; 1280x720 431 -> 384 above; 1280x720 Aa 390 -> 311 above. Stage 4 Confirm on question 1 (laid out, hidden until the witness is judged) 232 -> 299 below, Aa 278 -> 429 below, 168 -> 235 below, Aa 224 -> 327 below, 6 above -> 58 below, Aa 47 -> 150 below, 54 -> 8 above, Aa 30 -> 7 above; Stage 4 Confirm after doubting the witness unchanged by the give-way (253, 320, 189, 266 below; 15 -> 12 below, 89 below; 54 above; 30 -> 86 above). Jon chose the results screen (his answer above, saved with the amendment); the Stage 4 give-way went with the line. **After the move every Stage 3 and 4 answer control, question 1 and step 2, is at main's exact position at all eight sizes and modes.** The results screens gain one line after Stages 2 and 3: "Next: Stage N" stays above the fold everywhere (closest: 12 px above at 320x568 Aa after Stage 3); at 320x568 Aa "Play this stage again" and "All stages" end 23 and 82 px below after Stage 2, 47 and 107 px after Stage 3 (on main 146 and 87 px above); every other measured size keeps all three above. Navigation, not answer controls: reported, not changed.
- **For Project Claude (Amendment 1: recorded, not fixed here): two fold faults already on main, and a gap in the check.** (1) Stage 3's "Not enough evidence" ends 49 px below the fold at 320x568 Aa on every Stage 3 item (the drawings at CELL.MIN). (2) Stage 4's Confirm, after the student doubts the witness, is below the fold at every phone size (253 / 320 px at 320x568 normal / Aa, 189 / 266 at 375x667, 15 / 89 at 390x844), the line-up scrolling at CELL.MIN. (3) phone-fit plays only Stage 1 of this game (its lock-hint start, `G3.ui.start('stage-1')`), so neither fault is caught by any check; the large-screen check plays all four stages but only at 390x844 among phone sizes, and only normal mode there.
- **Step 3:** GCSE card after It's on Sale! (the section's order: newest last); hook "Trust the marks, not the pictures." (Stage 2's own line), tag Geometry, description and keywords games.json's. Sitemap after its-on-sale; spec map G5 after G1-G3; hub row after its-a-sine (the end of the GCSE group) and the coverage declaration after cast-away's; audit-register and check-theme notes; roster row 118 at the end of GCSE Games (32), Unlisted (6), its Listed note; /updates/; todo 3-GON-LINE-UP moved whole to todo-done.
- **Gate red, fixed (first fix):** check-site on a3c2d7d (48597438045) and f9be132 (48610437861) failed only Stage exit (Content verifiers 25 and 54): at 320x568 and 360x640 the stage button and back link sat 9-14 px above the viewport on the game screen. Cause: Polly's start line makes the start screen taller, so reaching Stage 1 scrolls the page, and the page's `show()` never reset the scroll, so the game screen opened scrolled. Local to this page (each game switches its own screens; hc-factor and as-you-can-see reset theirs the same way): `show()` now ends with `window.scrollTo(0, 0)`. verify-stage-exit.py locally: exit 1 without the line (the CI failures reproduced), OK with it.
- **Checks (local):** verify-3-gon-line-up.py in full PASS after Amendment 1 (11 plants caught); check-large-screen --static and --only 3-gon-line-up (Chromium) PASS; check-look-signoff (112 listed), check-unlisted-tracked (6), check-levels, check-leaderboard-coverage, check-todo-trim, check-context-size, check-updates-months, check-theme, check-warn-lists, check-canonical-links, test-ticker-links, check-meta, check-spec-mapping, check-uses (--static, --check), gen-exam-topics --check, ci-groups --check, verify-card-filter, verify-new-and-updated: PASS. Phone-fit runs on the PR (not measured locally, AGENTS.md).
- **Decided for you:** (1) the page's own `<!-- Unlisted (contract 3-GON-LINE-UP-BUILD ...) -->` comment (:6) is left: not in EXACT CHANGE, and Venn Diagrams AGAIN? kept its own after listing; (2) the opening line sits under the band line, so the score's verdict reads first, then the next stage's; (3) the coverage declaration says "board = mode" (the page submits `mode`, stage-1..stage-4).

