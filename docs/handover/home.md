# Handover: home lane

**Queue (cross-lane facts; never archived)**

- PHONE-SCROLL (Small; Project Claude, 10 Nov 05:55, Amendments 1-3): merged as a594c8f (#721) under Jon's one-off ruling of 10 Nov 07:05; main run 42772678182 GREEN (89/89 jobs; phone-fit-full 42772678203 green). Entry below.

- DOCS-BUNDLE (Docs; Project Claude, 9 Nov 19:10, Amendments 1-2): merged as 10d3167.

- WHOSE-SIDE: the cloud lane owns the game until stage 5; timer-policy.md's line is `docs/todo.md` row WHOSE-SIDE-TIMER-LINE. DONE lines moved to docs/history/handover-home-archive.md, 8 Nov.

- One lane at a time: AGENTS.md, Lane ownership (rule e, BACKLOG-ONE).

- DONE queue: docs/history/handover-home-archive.md

- how-many-parts: `docs/todo.md` row HOW-MANY-PARTS-FRACTION (§3)

- Cloud owns Gate files and docs/handover/cloud.md; home does not edit them. GATE-FIX #634 merged as 16c40530; incorporated here by merge dd370c69. GATE-RESUME #630–#632 and root-image removal #633 are merged.

## 2026-12-02 (home): MERGE-RUNS-DIRECT (merge-pr.py finds runs through each commit's check runs, and refuses a PR that conflicts with main at once)

Claude Code (home lane), worktree `~/mg-merge-runs-direct`, branch `claude/merge-runs-direct`. The contract is at `docs/handover/contracts/2026-12-02-merge-runs-direct.md` (verbatim). Medium tier: merge on green with merge-pr.py, which merges its own PR (the change under test). merge-pr.py is a cloud Gate file (AGENTS.md); this contract gives it to the home lane.

- **Close-out of AS-YOU-CAN-SEE-FIX-LIST (#974):** its entry below now carries the merge line, main's run IDs (each confirmed with gh) and its Record line; its contract moved to `docs/history/contracts/`.
- **Reads now:** every run lookup (phone-fit, the freshness judge, the Gate's run, main's runs and the watch) reads the commit's check runs (all pages, filter=all), each Actions check run's run id from its details_url, and each run's own record; the workflow-run listing only when a check run carries no run id, said on stderr.
- **Refuses now:** a PR with no Gate check on its head whose record reads `mergeable` false, on the first pass, naming mergeable_state ("conflicts with main ... Merge origin/main into the branch"); null is waited on; --override never waives it.
- **Checked before building:** check runs on cce42ea (192, 2 pages) each carry `/actions/runs/<id>/` in details_url (check-site 46978598282, phone-fit-full 46978598134, pages 46978594340); PR records carry `mergeable` and `mergeable_state` (#976: true, "unstable"). Read-only against live GitHub, the new route finds #972's heads 535925b and a52992f's runs (the ones the listing hid on 2 Dec).
- **Self-test:** 21 new units and 2 plants (a run on another commit; the conflict check removed), all caught; the 129 existing units pass unchanged. `ci-groups.py --worst-case`: PASS (168 verifiers selected).
- **Decided for you:** (1) (b) used to refuse while any check-site run on main among the last 50 was queued or running; it now reads the runs on main's newest merge only (the commit (b') judges), so a run still going on an older main commit no longer holds a merge. (2) Step 2's "or its check suite" is not used: a check suite names no run id except through the listing, so a check run with no id in its details_url takes the fallback. (3) Check runs from apps other than GitHub Actions are passed over (no workflow run is behind them), so they never trigger the fallback. (4) The GATE-FIX plant is re-expressed on the new route (`newest_run_commit()`), and the robust unit "a 502, then a red main" puts its 502 on main's check-runs read instead of the listing; both mean what they meant. (5) #974's merge line is recorded without saying which checkout ran it: the earlier session's record does not say.
- **Next:** Gate green, then merge-pr.py on this PR from this worktree, main's runs, end-task.
- **/updates/:** none (no change a visitor sees).

## 2026-12-02 (home): AS-YOU-CAN-SEE-FIX-LIST (As You Can See: part symbols that show the fraction they claim, clearer wording, Jon's start picture, the large-screen layer, and listed)

Claude Code (home lane), worktree `~/mg-aycs`, branch `claude/as-you-can-see-fix-list`. The contract is at `docs/handover/contracts/2026-12-02-as-you-can-see-fix-list.md` (verbatim). Medium tier: merge on green with merge-pr.py.

- **Close-out of DOCS-RULINGS-1-2-DEC (#973):** its entry below now carries the merge line, main's run IDs (each confirmed from GitHub Actions) and its Record line; its contract moved to `docs/history/contracts/2026-12-02-docs-rulings.md`.
- **Part symbols:** `symbol()` cuts a part symbol through the shape's centre: a half is the left half, a quarter the top-left quadrant. In the bank a quarter chart whose context has a triangle or a star is drawn in diamonds or circles instead (`QUARTER_SHAPE`); no draw from rng is added or dropped, so over 18,000 questions compared with main's bank no answer, value or slip value changed, and 175 charts changed shape. The key shows a half, and a quarter where the chart has one, each named.
- **Wording:** the symbols bracket is built from the key; the outlier question has an `ask` on each of the eight scatter contexts; "up axis" (5) and "bottom axis" (5) became "vertical axis" and "horizontal axis" in every visible string; the worked-example label is joined by " · ".
- **Start screen:** `assets/start.webp` (1600 x 873, 165,808 bytes, sha256 b36f69dcb78230f6c82338bf5e43acd8d038a1622ea8ecbfc1c49cd9f433850b) from the art branch's PNG (sha256 checked), with the overlay's words in % of the picture, aria-hidden; the tagline "Oooh, it's got pictures."
- **Large screens:** on MIGRATED, need 675 px, 821 px in Aa; all five stages measured; its route names the answer controls (the walk's own reading found none on a choice question).
- **Listed 2 Dec 2026** (Jon approved, 2 Dec 2026, 18:50): KS3 and GCSE cards, an Essentials card, the sitemap, spec map rows S1–S4 and S6, the leaderboard hub, roster row 107 in the Resit Fluency Strand, /updates/. Todo row AS-YOU-CAN-SEE-MORE.
- **Verifier:** a new unit, "fix list", and 4 new plants (15 in all), all caught; `verify-chart-drawings.py` reads a part symbol by the share of it that is painted.
- **Decided for you:** quarter charts keep their context and change shape, not context; the key's part symbols go on a line of their own where there is no room beside the key; the roster row carries the contract's sentence and "Look signed off by Jon, 2026-12-02.", the form `check-look-signoff.py` reads; `check-resit-page.py`'s SUITE gained the game (the Essentials card needs it).
- **Found, not fixed (SR-9):** in Aa on a phone a pictogram's row labels are wider than their column, so the last character ("Class 7A"'s A) sits under the first symbol; on main before this task. `check-site-nav.py`'s opt-out reason for this page still names the drawn logo, which is gone.
- **Merged (recorded by MERGE-RUNS-DIRECT's first commit; each run confirmed from GitHub Actions):** 2 Dec, 21:50 UTC, as cce42ea (squash, #974) by merge-pr.py with `--head 3c78cbc6`. Its merge line: "MERGED #974 (squash, cce42ea). main head cce42ea. Judged: run 46964186573 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/46964186573)." Its last line: "main cce42ea run 46978598282: GREEN". PR head 3c78cbc6: check-site 46973675980 and phone-fit-full 46973675981, both success. Main on cce42ea: check-site 46978598282, phone-fit-full 46978598134 and the pages build 46978594340, each success, first attempt. The PR conflicted with main when it was opened, so GitHub started no Gate for about 45 minutes; origin/main was merged into the branch twice (1b06333, 3c78cbc) before the Gate ran green. end-task removed the worktree and branch and printed no "kept" lines; its contract moved to `docs/history/contracts/2026-12-02-as-you-can-see-fix-list.md`.
- **/updates/:** one line, 2 Dec, in December's New list (the contract's).

Record: agent Claude Code; wall 3:20 to main green, including the wait for a Gate on the conflicted PR; review cycles 0; amendments 0; usage n/a.

## 2026-12-02 (home): DOCS-RULINGS-1-2-DEC (Jon's rulings of 1-2 Dec recorded: SR-36, "Feedback teaches", in canon; the todo rows they change or add)

Claude Code (home lane), worktree `~/mg-docs-rulings`, branch `claude/docs-rulings`. The contract is at `docs/handover/contracts/2026-12-02-docs-rulings.md` (verbatim). Small tier: merge on green with merge-pr.py. Docs only.

- **Close-out of EQUATLE-ENTER-NEXT (#965):** its entry below now carries the merge line, main's run IDs (each confirmed from GitHub Actions; check-site green on its re-run) and its Record line; its contract moved to `docs/history/contracts/2026-12-01-equatle-enter-next.md`.
- **Canon:** SR-36, "Feedback teaches", after SR-35 in §0.3's table, the ruling's text verbatim. Canon holds no other list or count of the rulings by number.
- **Todo:** HIGHER-POWER-PHONE moved to history (Higher Power is in no list of `scripts/phone-fit-state.json`); PRIME-SPRINT-LOOK-REDS moved to history and named as a case in START-SIDEWAYS-GATE's START-SCREEN-RULE sentence; GRAPH-SKETCHER-REDESIGN carries Jon's "not before September 2027"; new rows MAFFS-IT-PLOT-IT, INEQUALITIES-GAME and FEEDBACK-TEACHES-SURVEY, after START-SIDEWAYS-GATE. check-todo-trim.py passes.
- **Decided for you:** (1) the contract's SR-36 row has three cells and canon's table has four (#, Ruling, Date, Source): the row carries "1 Dec 2026" in Date, as SR-35 carries its date, and the contract's source cell in Source. (2) 3-GON-HOOK is not added: the fault is already fixed on main by LARGE-SCREEN-ZOOM-HELPER (#967, 2 Dec): `games/3-gon-line-up/index.html` :778 takes the Stage 3 branch before :779 calls wrongPair(), and `scripts/verify-3-gon-line-up.py` calls the hook, right and wrong, on the first item of each stage, with a plant. A row for it would record a fault that is gone.
- **Merged (recorded by AS-YOU-CAN-SEE-FIX-LIST's first commit; each run confirmed from GitHub Actions):** 2 Dec, 18:46 UTC, as 267b40f (squash, #973) by merge-pr.py from the primary checkout with `--head e7ae499e`, which ended "main 267b40f run 46947103671: GREEN". PR head e7ae499e: check-site 46937572149 and phone-fit-full 46937572163, both success. Main on 267b40f: check-site 46947103671, phone-fit-full 46947103558 and the pages build 46943815685, each success, first attempt. Main's two push runs did not start until 19:04 UTC, 18 minutes after the merge: GitHub's status page showed an Actions outage ("Incident with Webhooks and Actions"), and merge-pr.py waited it out ("no check-site run on main for this commit yet", then "queued"); nothing was dispatched by hand. end-task removed the worktree and branch and printed no "kept" lines.
- **/updates/:** none (no change a visitor sees).

Record: agent Claude Code; wall 1:00 to the merge, 1:45 to main green (the outage); review cycles 0; amendments 0; usage n/a.

## 2026-12-01 (home): EQUATLE-ENTER-NEXT (Equatle: Enter after clicking an on-screen key enters the guess only; Free Play's results carry their own "Next puzzle")

Claude Code (home lane), worktree `~/mg-equatle-enter-next`, branch `claude/equatle-enter-next`. The contract is at `docs/handover/contracts/2026-12-01-equatle-enter-next.md` (verbatim). Small tier: merge on green with merge-pr.py.

- **Close-out of EQUATLE-LOOK-MODES (#963):** its entry below now carries the merge line, main's run IDs (each confirmed from GitHub Actions) and its Record line; its contract moved to `docs/history/contracts/2026-12-01-equatle-look-modes.md`.
- **Enter:** the document keydown handler prevents Enter's default on `.mode,#kbd button`, so Enter after a clicked key enters the guess only. Reproduced first: with the fix planted out, '8' clicked, the rest typed and Enter pressed leaves '8' in the next row. Space still presses the key in focus; Enter on other buttons is unchanged.
- **Next puzzle:** `#nextfree` in `#m-end`, in a row of its own where "Play free" sits after a daily result (one of the two shows, never both); the line reads "Free Play: tap Next puzzle for another."; the page's `#nxtbtn` is unchanged.
- **Decided for you:** its own row, not the "See Board" row (three buttons side by side would be about 76 px each on a 320 px phone). `nextFree()` lets go of the focus first: a hidden button can keep it, and the next guess's Enter then pressed Next puzzle again and threw the new puzzle away (found by the verifier; planted, caught).
- **Verifier:** 24 units: "enter after an on-screen key" is new; the modes units check Next puzzle at the three sizes, normal and Aa; 3 new plants (19 in all), all caught in WSL, three runs.
- **Local:** phone fit for equatle passes in normal and Aa before and after, no known-failure entry; check-answer-lock, check-contrast, check-theme, check-updates-months pass.
- **Merged (recorded by DOCS-RULINGS-1-2-DEC's first commit; each run confirmed from GitHub Actions):** 1 Dec as 0d0fb9f (squash, #965) by merge-pr.py from the primary checkout with `--head 7ca55566`, which ended "main 0d0fb9f run 46754803519: RED: Content verifiers 54, Gate (every job passed)". PR head 7ca55566: check-site 46751532328 and phone-fit-full 46751532224, both success. The red was a runner flake: in Content verifiers 54 (job 143030776648) the runner received a shutdown signal while pulling the Playwright image, and no test ran. The home lane's token cannot re-run jobs (HTTP 403), so Jon re-ran the failed jobs once: attempt 2 of 46754803519 succeeded (1 Dec, 23:02 to 23:06 UTC). Main on 0d0fb9f: check-site 46754803519 success on attempt 2; phone-fit-full 46754803415 and the pages build 46754801335 success, first attempt. end-task removed the worktree and branch and printed no "kept" lines.
- **/updates/:** one line, 1 Dec, in a new Fixed list in December.

Record: agent Claude Code; wall 1:05; review cycles 0; amendments 0; usage n/a.

## 2026-12-01 (home): EQUATLE-LOOK-MODES (Equatle on the shared theme and the site logo, no text under 12 px, and its two modes as two buttons on its front screen)

Claude Code (home lane), worktree `~/mg-equatle-look-modes`, branch `claude/equatle-look-modes`. The contract is at `docs/handover/contracts/2026-12-01-equatle-look-modes.md` (verbatim). Medium tier: merge on green with merge-pr.py.

- **Close-out of SURD-SIMPLIFY-FULLY (#954), each confirmed from GitHub Actions:** merged 30 Nov as 1a113ea (squash) by merge-pr.py, which ended "main 1a113ea run 46525282533: GREEN". Main on 1a113ea: check-site 46525282533, phone-fit-full 46525282831 and the pages build 46525278324, each success, first attempt. Its end-task printed no "kept" lines. Its contract moved to `docs/history/contracts/2026-11-29-surd-simplify-fully.md`.
- **Also owed from 30 Nov:** the remote branch art/3-gon-line-up-start (tip e43774c6) was deleted on Jon's approval of 30 Nov 12:23, after main's games/3-gon-line-up/assets/start.webp was confirmed to be the #950 picture.
- **The page:** theme.css linked, `data-theme="light"`, its fonts link and base tokens gone, no hex outside :root; its own tokens are a teal accent and the three tile states with an ink each (ratios in the PR). The text logo, the mode pill and `data-site-logo="off"` are gone: a top row holds the standard a.back-link (its arrow alone at 480 px and under) and the four buttons. Smallest text 12 px. Two buttons, "Daily puzzle" and "Free play", under the title; `setFree()` now goes through `initGame()`, so the daily comes back from its saved state; both confirm() calls and the Settings row are gone; the results offer "Play free" after a daily result.
- **Decided for you:** Free play picks up this visit's unfinished free puzzle (as a reload always did) instead of drawing a new one each switch. Aa is saved as 'true'/'false', the site's value (the page wrote '1'/'0', so phone-fit's Aa run never put it in Aa, and Aa chosen elsewhere did not hold here); a saved '1' is still read. Enter with a mode button in focus enters the guess and does not press the button. A key not yet tried is white, so a grey key is one ruled out. On a phone in Aa the stats bar runs into the margins at 340 px and under (five 12 px labels need the width).
- **Verifier:** now `# ci-shards` (20 units): the base run, the modes at 320x568, 375x667 and 1280x720 (normal and Aa each), 12 old plants and 4 new, all caught in WSL.
- **Local:** check-theme, check-site-nav (static and self-test), check-contrast, check-answer-lock, check-name-inputs, check-teacher-invite pass; phone fit for equatle passes in normal, Aa and laptop before and after, with no known-failure entry either side.
- **Found, not fixed (outside the contract):** a physical Enter with an on-screen key in focus also presses that key; in Free Play the "Next Puzzle" button sits under the keyboard, behind the results; the drivers of phone-fit and check-contrast cannot get an Equatle answer marked, so they judge its first screen only.
- **Merged (recorded by EQUATLE-ENTER-NEXT's first commit; each run confirmed from GitHub Actions):** 1 Dec as a52885f (squash, #963) by merge-pr.py from the primary checkout with `--head dd96eb7b`, which ended "main a52885f run 46737094705: GREEN". PR head dd96eb7b: check-site 46733524775 and phone-fit-full 46733524754, both success. Main on a52885f: check-site 46737094705, phone-fit-full 46737094448 and the pages build 46737092623, each success, first attempt. end-task removed the worktree and branch and printed no "kept" lines.
- **/updates/:** one line, 1 Dec (the contract's).

Record: agent Claude Code; wall 1:45; review cycles 0; amendments 0; usage n/a.

## 2026-11-30 (home): SURD-SIMPLIFY-FULLY (Surd Simplifier's asks say "fully" wherever they mean the simplest form; its verifier fails an equal-value wrong option under an ask that names no form)

Claude Code (home lane), worktree `~/mg-surd-simplify-fully`, branch `claude/surd-simplify-fully`. The contract is at `docs/handover/contracts/2026-11-29-surd-simplify-fully.md` (verbatim). Medium tier: merge on green with merge-pr.py.

- **Close-out of END-TASK-KEEP (#952), each confirmed from GitHub Actions:** merged 29 Nov as f425be9 (squash) on Jon's "merge", by merge-pr.py from the primary checkout with `--head 5f5b05d8`, which ended "main f425be9 run 46305003216: GREEN". Main on f425be9: check-site 46305003216, phone-fit-full 46305003209 and the pages build 46305002639, each success, first attempt. Its end-task, run from main's new copy, printed no "kept" lines (the worktree held nothing under data/audit/ or dist-packs/; none expected). Its contract moved to `docs/history/contracts/2026-11-29-end-task-keep.md`.
- **Asks (69):** 'Simplify' 33, 'Rationalise and simplify' 23, 'Expand and simplify' 12, 'Simplify, rationalising the denominator' 1 (the contract's counts) each gain "fully". Checked: the QUESTIONS object before and after with every ask masked is identical; no other ask changed.
- **Decided for you (not in the contract):** `surdTemplate()` builds the working of 19 questions (GCSE 1-16, A-Level 1-3) only when `q.ask==='Simplify'`, so the new asks alone would have left them with no working on a wrong answer. Its test now reads `'Simplify fully'` (and its comment); no existing "Simplify fully" stem matches the template, so no other question's working changes. The verifier's working checks pass on all 100.
- **Verifier:** FORM_WORDS = ('fully', 'simplest form', 'in the form'); a wrong option equal in value to the key and not in simplest form now fails unless the ask holds one of them. Self-test (it runs by default; the script has no --selftest flag): a made-up item, sqrt(48) with 2 sqrt(12) offered, asked "Simplify" is caught, asked "Simplify fully" passes. Real bank: PASS in WSL, all 14 self-test lines.
- **Allowlist:** surd-simplifier B11 entries 81 before, 81 after; 43 re-keyed in place (20 "Simplify", 17 "Rationalise and simplify", 3 "Expand and simplify", 3 "Simplify, rationalising the denominator": one question, three pairs), same "where" and "pair", the reason's quoted ask changed. `check-banks.py --ci --only surd-simplifier`: before the re-key 43 new and 43 unused, after it "matches the ledger exactly".
- **Docs:** SR-4's sentence (the row's other cells unchanged); /updates/ line dated 30 Nov.
- **Next:** Gate green, then merge-pr.py, main's runs, end-task.
- **/updates/:** one line (above).

Record: agent Claude Code; wall 0:45; review cycles 0; amendments 0; usage n/a.

## 2026-11-29 (home): END-TASK-KEEP (end-task.py copies a worktree's costly ignored outputs, data/audit/ and dist-packs/, out before it removes the worktree)

Claude Code (home lane), worktree `~/mg-end-task-keep`, branch `claude/end-task-keep`. The contract is at `docs/handover/contracts/2026-11-29-end-task-keep.md` (verbatim). Shared tier: stops at Gate green for Project Claude's review and Jon's "merge".

- **Close-out of ANSWER-AUDIT-RUN (#951), each confirmed from GitHub Actions:** merged 29 Nov as 4732e35 (squash) by merge-pr.py, which ended "main 4732e35 run 46288309063: GREEN" (the first attempt was refused: main had gained faa4304, so main was merged in and the Gate re-run). PR head cdbfa6d9: check-site 46286175918 and phone-fit-full 46286175928, both success. Main on 4732e35: check-site 46288309063, phone-fit-full 46288309050 and the pages build 46288308736, each success, first attempt. Its contract moved to `docs/history/contracts/2026-11-29-answer-audit-run.md`. Its end-task deleted the run's raw results with the worktree (`data/audit/` is ignored): the fault this task fixes.
- **`scripts/end-task.py`:** KEEP = ("data/audit/", "dist-packs/") and `keep_outputs(wt, branch, keep_root)`: it lists the worktree's ignored files with `git ls-files --others --ignored --exclude-standard -z`, copies those under a KEEP entry to `~/maffs-kept/<date>-<branch, "/" as "-">/` at their own paths ("-2", "-3" if the folder exists), and checks each copy's size. `end_task()` calls it after the registered processes are stopped and before the first removal step; a failure prints "REFUSED: could not keep <path>: <reason>" and "Nothing was deleted." and returns 1. `plan()` and the removal steps are unchanged.
- **Self-test:** the four cases of the contract, plus the premise that the planted files leave the worktree "clean" and the folder's name and "-2" suffix: 25 checks, all pass in WSL and on Windows (Python and git from Git Bash), so `git ls-files` lists the planted ignored files on both. `scripts/bg.py --selftest` passes.
- **Docs:** the contract's sentence in AGENTS.md's end-task bullet (AGENTS.md 13,269 to 13,413 bytes) and after canon §4's refusal paragraph.
- **Decided, for review:** `keep_outputs()` returns a third value, the count per KEEP entry, so that `end_task()` can print one "kept" line per entry as 2b asks; each line names the entry's folder inside the kept folder. Nothing is made under `~/maffs-kept` when there is nothing to keep.
- **Next:** Gate green, then Project Claude's review and Jon's "merge"; then merge-pr.py from the primary, and end-task from origin/main's new copy (its "kept" lines reported; none expected).
- **/updates/:** none (internal).

Record: agent Claude Code; wall 0:30; review cycles 0; amendments 0; usage n/a.

