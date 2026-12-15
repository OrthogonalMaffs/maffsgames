# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## MERGE HOLD (15 Dec 2026, 18:00, Project Claude): no merge to main by anyone except, in this order, #1088 (the ci-groups part-count fix plus SHARD-TWO's two divided verifiers, approved) and then #1078 (CI-SPEED, approved). #1087 is superseded by #1088. Keep building and opening PRs; do not run merge-pr.py for anything else. The cloud lane lifts the hold when #1078 merges, by deleting this section in a docs-only [skip ci] commit.

## In progress (home)

## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## FREE-TEXT: typed algebra answers, MaffsExpr, with The HC Factor as the test (lane: home; tier: Shared; Jon's top priority, take it first once your open PRs have merged)

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
FREE-TEXT. Home lane, Shared tier: stop at Gate green for Project Claude's review and Jon's "merge". From Project Claude, 15 Dec 2026, against main at 0d69a1e5. Jon approved the spec on 15 Dec 2026, 09:07 (typed answers a near-future priority, 10 Dec; build the shared input now with The HC Factor as the test, unlisted until Jon plays it, 14 Dec 23:56; "expand" accepts uncollected terms, "expand and simplify" does not, 15 Dec 09:04).

TASK: Build MaffsExpr, a shared typed-algebra answer input (one box, read back in KaTeX, marked by value and by form), add algebra keys to MaffsKeypad, and rebuild The HC Factor's typed steps on it; The HC Factor stays unlisted.

ROOT CAUSE: There is no way on the site to type an algebraic answer. The HC Factor fakes it with bracket-shaped number boxes (hc-factor-gen.js LAYOUTS, :76-84; drawn at games/hc-factor/index.html:316-320), which give the answer's shape away; its x and brackets are plain text, not KaTeX (:318, esc(tk.lit)); it loads no keypad; it is on check-large-screen.py's NOT_YET (:168). Every game that should take a typed expression has the same gap.

CLASS CHECK: Architectural: a shared component (schools/assets/expr-input.js) and a shared keypad change (keypad.js), because typed algebra is wanted in many games (The 6 P's, Equation Builder, Simultaneous Solver, d by dx? Why?). The HC Factor is the first adopter, not the place the parser lives.

EXACT CHANGE:
1. schools/assets/expr-input.js, window.MaffsExpr:
   a. mount(host, {variable: 'x', keypad: true, onChange}) draws one text box and a live read-back line under it; returns {value(), parse(), clear(), focus(), disable()}.
   b. parse(text) -> {ok: true, tree, factors, poly} or {ok: false, why}. Integer coefficients; one variable (default x); + and −; times as *, ×, · or implied (2x, 3(…), )(, x(); brackets; powers typed x² or x^2, degree at most 3; unary minus; spaces ignored. Decimals, fractions, division and any other letter are refused with a reason. factors: the product as typed (a number, then each factor's polynomial); poly: all multiplied out. Reasons are short and plain, e.g. "A bracket isn't closed.", "Use x as the letter.", "Something is missing after the +."
   c. The read-back is KaTeX built from the parsed tree (never from the raw text), highest power first; when parse fails the reason shows in its place. An unreadable entry is never marked and never counts as an attempt.
   d. mark(parsed, {target, form, slips, generic, formatWhy}) -> {kind: 'right'|'format'|'slip'|'wrong', why}. Forms:
      - 'expanded': no brackets; any order; like terms may be uncollected.
      - 'expanded-simplified': as expanded, and each power appears once, else format "Nearly: collect the like terms."
      - 'factorised': a product of brackets that multiplies out to the target; brackets in either order; (3 + x) the same as (x + 3).
      - 'fully-factorised': as factorised, and the outside factor is the highest common factor (number and x) with a positive number, nothing common left inside; else format with formatWhy, prefixed "Take out a positive factor." where the sign is the fault.
      A value that is not the target: matched against slips by polynomial, else wrong with generic. An answer in the wrong form for its question (brackets for "expand", an expansion for "factorise") is format with a one-line reason, not wrong.
   e. Theme tokens only; the box, read-back and messages pass contrast; 44 px tap targets.
2. schools/assets/keypad.js: keys {algebra: true} adds x, x², (, ) and + (minus exists), keeping the existing key size; x² types the two characters "x²". check-keypad.py extended: the algebra keys type into the target and nothing else changes without the option.
3. scripts/test-expr-input.py (a new CI line by its ci-line header): every answer in The HC Factor's bank (all six stages) typed at least four equivalent ways (spacing, order, ^2 and ², *, implied times) parses to the same poly and marks right in its form; each form's right, format, slip and wrong cases; every reason message; plants caught: an expansion accepted for "factorise"; a partial factorisation accepted as fully factorised; an unreadable entry marked wrong; x^2 read as 2x; uncollected terms accepted for "expand and simplify".
4. The HC Factor (games/hc-factor/index.html and hc-factor-gen.js):
   - each 'boxes' step becomes one MaffsExpr box. Forms: Stages 1 and 2 'expanded'; Stage 4 'expanded-simplified' (its stem says "Expand and simplify", hc-factor-gen.js:238); Stage 3 'fully-factorised'; Stage 6 'factorised' after its sign-grid step. Stage 5 (the sign grid) stays three buttons.
   - the bank's target, slips, generic and FORMAT_WHY are reused; mark() gains the typed path; LAYOUTS and evalForm may go once nothing uses them. verify-hc-factor.py keeps recomputing every answer through its own path and plays typed answers through the new marking.
   - every x and expression on screen in KaTeX; the keypad with algebra keys on touch screens; the game joins the large-screen layer (off NOT_YET, apply-large-screen.py); Stage 6 gets its leaderboard (firebase-leaderboard.js:137 already has 'stage-6').
   - phone fit at 320x568, 375x667, 390x844 in normal and Aa, and 1280x720, 1366x768: the box, the read-back, the keypad and Next on screen.
5. Canon §7.1 (a short MaffsExpr entry beside MaffsAnswer) and §12 (FREE-TEXT: reason and Jon's rulings above). The todo row FREE-TEXT is rewritten to what is still owed (the later adopters) under TODO-TRIM. No /updates/ line while The HC Factor is unlisted.

DO NOT TOUCH:
- answer.js (MaffsAnswer), fraction-input.js, calculator.js, except what the keypad change needs;
- every other game; The HC Factor's stage order, theme, personality, judges' lines and listing (it stays unlisted);
- analytics: no new field, nothing typed is ever sent; question_answered stays as it is (QUESTION-ID-BUILD is a separate item);
- Gate files (workflow, scripts/ci-*, ci_shards.py, merge-pr.py, check-context-size.py, check-changed.py); docs/queue/ beyond the claim and the deletion.

SUCCESS CONDITION:
- Typing 2x(2x + 3), 2x (3 + 2x) or 2*x*(2x+3) for "Factorise fully 4x² + 6x" marks right; 4x² + 6x marks format (wrong form); 2(2x² + 3x) marks format (not fully factorised); (x+2)(x+3) typed in reverse marks right for Stage 6; x² + 2x + 3x + 6 marks format in Stage 4 and right where the question says "Expand"; "2x(2x + 3" shows "A bracket isn't closed." and marks nothing.
- test-expr-input.py, check-keypad.py and verify-hc-factor.py pass with their plants; phone fit and large-screen pass for hc-factor; the Gate is green.
- Project Claude reviews, Jon says merge; then Jon plays all six stages from https://maffsgames.co.uk/games/hc-factor/ and gives feedback before any listing.

STOP IF:
- a form rule would mark a mathematically equal, correctly formed answer wrong, or the bank holds an answer the parser cannot read: write docs/queue/decisions.md and carry on with the rest;
- the keypad change would alter any existing game's keypad without the algebra option;
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```

## In progress (cloud)

## AA-EVERYWHERE: one Aa that does the same thing on every game and escape room (lane: cloud; tier: Small; take it first, Jon's MEDEA entry)

What (Jon, 15 Dec 2026):
1. Complex Converter is the only listed game with no Aa toggle (scripts/check-aa-flag.py names it at :53 as its no-toggle sample). Give it the shared toggle (#a11yToggle, `accessible` class, as split-it), its Aa layout checked by phone-fit in Aa mode. check-aa-flag.py's no-toggle case then uses a planted copy of a page with the toggle removed, not a real game.
2. Escape rooms: escape-rooms/assets/engine.css:15 makes Aa Outfit/Verdana with wider spacing; switch it to OpenDyslexic (load schools/assets/opendyslexic.css as the games do) and KEEP the wider letter and line spacing. Rooms and their teacher pages alike.
3. Spot the Error and Word Problem Decoder each show two Aa buttons: the shared #a11yToggle (OpenDyslexic) and an older #a11yBtn (`dyslexia` class: bigger text and spacing, no font change). Remove the older button and its `dyslexia` rules so each page has one Aa that does one thing; keep the shared one.
4. A check (in check-aa-flag.py or its own script, in CI) that every listed game, every live escape room and each room's teacher page has exactly one Aa toggle, and that in Chromium switching it on changes the computed font of the page's body text to OpenDyslexic. Boolean Blitz's `accessible-mode` class passes if the font changes.
5. Spacing, the part the research supports: about 106 of 119 games already widen letter spacing across the page in their own Aa rule (most 0.12em letter, 0.16em word, extra line height, as It's on Sale, Six Sevens, Four Quadrant Explorer); the rest (among them 3-gon Line-up, 52-dle, Boolean Blitz, MaffsCards, The Truth Will Set You Free, Some Thingies, d by dx? Why?: list them all from the pages) get the same page-wide letter, word and line spacing. The check in 4 also requires, in Chromium, that body text's computed letter spacing and line height are wider with Aa on than off, on every game and room.
A line on /updates/. Phone-fit in Aa for every page touched; a known-failure entry that now fails worse is a fault to fix, not to list.
## PLAN-SPEED: an ordinary PR's Plan job from ~9 minutes to under 2 (lane: cloud; tier: Shared; take it NEXT, as soon as #1078 has merged, before new-look batches and SMART-GUARD)

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
PLAN-SPEED. Cloud lane, Shared tier (Gate files): stop at Gate green for Project Claude's review and Jon's "merge". Take it next, as soon as #1078 (CI-SPEED) has merged. From Project Claude, 15 Dec 2026. Jon, 16:09: "we need to shorten them then please. we're leaving no wiggle room, and it's slowing all merges down."

TASK: Cut an ordinary pull request's Plan job from about 9 minutes to under 2, by running the checking system's own self-tests only when the checking system changes (and every night), and put its time limit back to 10 minutes.

ROOT CAUSE: Measured by the cloud lane on 15 Dec 2026 (runs 49550775119, 49579700372): every pull request's Plan job runs ci-deps.py --selftest (4.4-4.9 min, building the dependency map and proving the selection rules), the ci-groups.py and ci-gate.py self-tests, and on a gate change ci-groups.py --worst-case (4-4.5 min), before any game check starts. #1078 had to raise timeout-minutes from 10 to 20 because runner variance cancelled it. The proofs test the CI scripts' own logic, which only changes when those scripts change, yet they run on every docs or one-game change.

CLASS CHECK: Architectural by nature: the Plan job (.github/workflows/check-site.yml) and the scripts it runs (scripts/ci-deps.py, ci-groups.py, ci-gate.py) serve every PR and every push from both lanes.

EXACT CHANGE:
1. Measure first, and put the table in the PR: the time of each part of the Plan job on an ordinary one-game PR and on main (checkout and pip; building the dependency map; each self-test; the selection; ci-groups --check; the groups output; the worst-case test). Use the step timings of real runs and a local timed run.
2. Split each script's --selftest into two kinds, by what it proves:
   a. LOGIC proofs (the script's own rules on planted inputs): run on a PR or a push only when the change touches a CI file (ci-groups.py's GATE_PREFIXES: .github/, scripts/ci-*, ci_shards.py, merge-pr.py, bank_common.py and the rest of that list), and always on the nightly full run (workflow_dispatch) and any manual run.
   b. DATA checks (the repository as it is now: every verifier's ci-line header readable, every group within budget (ci-groups --check), every page mapped, the selection itself): run on every PR, push and nightly, as now.
   If a proof cannot be classed cleanly, keep it on every run and list it in the PR.
3. The worst-case test: only when the change touches a CI file (as now) and on the nightly full run.
4. Build the dependency map once per Plan job and pass it to every consumer (selection, data checks, groups, and the worst-case test, which still builds its own: about 4 minutes, found by #1078); if building it is still over 60 seconds after steps 2-3, report its cost in the PR and propose (do not build) a cache keyed on the hash of every file it reads.
5. timeout-minutes back to 10; the comment says what a Plan now takes, with the measured figures.
6. Self-tests of the new split: a docs-only change and a one-game change skip the logic proofs; a change to scripts/ci-deps.py, to .github/workflows/check-site.yml and to bank_common.py each run them; workflow_dispatch runs everything; a plant that marks a CI file as not-CI is caught.
7. Canon §7.8 and §12 (a PLAN-SPEED entry: the measured before and after).

DO NOT TOUCH:
- What any game verifier checks; the selection rules themselves (which verifiers a change selects); ci-gate.py's judgement; merge-pr.py; the nightly task's timing;
- phone-fit-full.yml, ci-image.yml, the container image;
- games, shared assets, canon §0, docs/queue/.

SUCCESS CONDITION:
- On a one-game PR after merge, the Plan job takes under 2 minutes (step timings in the PR's report), and under 1 minute is reported if reached; a CI-file PR still runs every proof and the worst-case test;
- the nightly full run runs every proof;
- timeout-minutes is 10; every self-test passes; the Gate on this PR is green.

STOP IF:
- skipping a proof would let a fault in a non-CI file reach main unchecked (a proof that is really a data check): keep it on every run and say so, then carry on;
- an ordinary PR's Plan cannot get under 3 minutes without a cache: report the table and stop for a decision;
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```


## SMART-GUARD: a merge only sends back the PRs it could affect (lane: cloud; tier: Shared; take it straight after PLAN-SPEED, before new-look batches)

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
SMART-GUARD. Cloud lane, Shared tier (merge-pr.py is a Gate file): stop at Gate green for Project Claude's review and Jon's "merge". Take it straight after PLAN-SPEED. From Project Claude, 15 Dec 2026. Jon, 16:07-16:45: stop merges blocking each other; it jumps the list.

TASK: Make merge-pr.py's freshness rule (a'') refuse a PR only when main's merges since its checks started could change what those checks found, instead of on any new merge.

ROOT CAUSE: check_fresh() (scripts/merge-pr.py:492-535) reads main's newest merge M and refuses when the PR's Gate or phone-fit run started before M's committer date (:530), whatever M changed. With two lanes merging, every merge sends every other open PR back for a full re-run: #1078 was refused five times on 15 Dec 2026 and needed a manual merge hold; a one-game PR and a docs PR reset each other although no check of one reads a file of the other. It also looks only at the newest merge, not at every merge since the run started.

CLASS CHECK: Architectural: one guard in the one merge route both lanes use (merge-pr.py), on every merge.

EXACT CHANGE:
1. The merges to judge: every commit on main that is not in the PR's branch (GET compare/<branch head>...main, or the merge base), skip-marker queue-only commits passed over as now (#1072). Their changed files, unioned. Unreadable (a failed or cut-off read, a list GitHub truncates, more than 300 files): stale, as now.
2. What the PR's checks read: ci-deps.py's dependency map for the verifiers the PR's own Gate selected (read from the run's Plan output, or recomputed from the PR's changed files with ci-deps.py exactly as the Plan did), plus the PR's own changed files; for phone-fit, the games its run measured and every shared path phone-fit-full.yml's "changed" job treats as all games.
3. Stale only when: (a) any judged file is read by a check the PR ran, or is one of the PR's own files; or (b) any judged file is a CI file (ci-groups.py's GATE_PREFIXES) or in no known area (ci-deps' run-everything rule); or (c) the PR's Gate ran everything (run_all) and main changed anything; or (d) anything in 1-2 cannot be read. Otherwise the Gate stands and the PR merges, and the log line names the merges passed over and why ("main gained 3 merges since this PR's Gate; none touches what its checks read").
4. The phone-fit run is judged the same way with its own inputs (2).
5. Nothing else in merge-pr.py changes: (a), (a'), (b), (b'), (b'') and the start-up rerun stand; --override still never waives (a'').
6. Selftest cases, each a fixture: a one-game PR and a docs merge on main: merges; two PRs on the same game: stale; main changes a shared asset the PR's verifier reads: stale; main changes .github/ or scripts/ci-*: stale; the PR ran everything: stale; three merges since, one overlapping: stale, naming it; a compare read that fails or is truncated: stale; a queue-only commit: passed over (as #1072). Plants, each caught: an overlap ignored; only the newest merge read.
7. AGENTS.md: the MERGE-GUARD line updated to the new rule in at most 300 bytes; canon §7.8.3 and §12 (SMART-GUARD: the reason, 15 Dec 2026's five refusals).

DO NOT TOUCH:
- ci-deps.py's dependency rules (read them, do not change them); the Gate's own judgement; phone-fit-full.yml; the nightly run and its refusal (CI-SPEED);
- games, shared assets, canon §0, docs/queue/.

SUCCESS CONDITION:
- After merge, a one-game PR whose Gate started before an unrelated merge (another game, or docs) merges without re-running; a PR overlapping a merge is still refused with the overlap named;
- the selftest passes with its plants; the Gate on this PR is green; the first real pass-over appears in a lane's merge log and is quoted in the PR.

STOP IF:
- the PR's selected verifiers cannot be read reliably from the run or recomputed identically: report how close you can get and stop for a decision;
- the rule would pass a PR whose checks read a file a newer merge changed (any case where (3) is narrower than the checks' real inputs);
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```

## NEW-LOOK-REST: the remaining games on the cream look, in batches (lane: cloud; tier: Medium)

What: carry on NEW-LOOK-REST from where it paused (game 21 of 63, probability-pioneer). Open PRs first for the branches already pushed, Fermi Lab first (DAILY-FERMI waits on it), then the rest 4-5 games to a PR, still one game a commit. Check each game on the phone and laptop sizes as the contract says, and let phone-fit on the PR judge it.
Done when: every game listed under NOT_YET in scripts/check-theme.py is migrated, or listed in decisions.md with why not.

## DAILY-FERMI: a daily Fermi question, sixth tile on the Daily view (lane: home; tier: Medium; take it only once cloud's Fermi Lab new-look PR has merged)

What: one Core-tier Fermi Lab question a day, the same for everyone, chosen by the UK day with `MaffsDay`, with its two-step follow-up (how an assumption changes the answer, the extra mark). A daily leaderboard ranked by how close the estimate is, using the "within ×N" factor the game already shows (to 1 d.p., smaller is better); ties broken by follow-up marks, then by who answered first; only a device's first attempt each day counts. A tile on the home page's Daily view.
Why: Jon's decisions, 13-14 Dec 2026: a starter for a Core Maths lesson.
Limits: the questions come from the Core bank as it stands; no new wording in Jon's voice (write decisions.md if a line is needed). If the leaderboard needs a Firebase rules change, it follows AGENTS.md's emulator rule and stops for Jon to deploy.

## CI-SPEED: PRs start only the jobs they need, main checks what each merge changed, the full run moves to nightly (lane: cloud; tier: Shared; #1067 has merged, so it can start)

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
CI-SPEED. Cloud lane, Shared tier (Gate files). From Project Claude, 15 Dec 2026, against main at 469f3f13. Jon's decision, 14 Dec 2026: "a daily check (overnight) is an acceptable compromise, 1 day of a fault is not the end of the world"; the nightly run at about 2am UK (15 Dec 2026, 23:5x).

TASK: Make a pull request spin up only the content jobs its change selects, make a push to main check what that merge changed instead of everything, and move the full run from weekly to nightly; one PR, Shared tier: stop at Gate green for Project Claude's review and Jon's "merge".

ROOT CAUSE: The selection is already right; the jobs are not. #1068 (8 docs files) selected 4 verifiers (its Plan log: check-canon-rooms, check-context-size, merge-pr and one more), yet its run started all 186 content matrix jobs: scripts/ci-groups.py builds the "content" matrix from every group whatever ci-deps selected, and each empty job still queues for a runner, pulls the image and checks out (20m 29s wall for the run, of which the Plan job 3m 47s). Then the push to main runs everything again (check-site.yml:42 "a push to main ... all run EVERYTHING"; ci-deps.py --all on any non-PR event, check-site.yml:91-96), about 6.4 runner-hours and 4-25 minutes per merge, and every lane's next merge waits on it (merge-pr.py (b')).

CLASS CHECK: Architectural, by definition: one workflow and the two scripts that plan it serve every PR and every merge from both lanes. The fix is in the plan (ci-deps.py, ci-groups.py, check-site.yml), never per game or per PR.

EXACT CHANGE:
1. Content matrix from the selection. The Plan job's groups output holds only the groups that contain at least one selected line (on a PR: ci-deps.py's selection; run_all true: every group). Inside a group only selected lines run (as now). When no line is selected, the content job does not start.
2. The Gate (check-site.yml gate job) treats content (and pr-budget, if it is affected) as passed when it was skipped BECAUSE the plan selected no line: read a plan output (e.g. selected_count == 0), never a bare "skipped"; a content job skipped or cancelled for any other reason still fails the Gate.
3. Push to main: select from the push's own change, `ci-deps.py --changed-from HEAD^1` (the squash merge's diff is the PR's change, rebased on main), with every existing rule kept: a CI change (.github/, scripts/ci-*, requirements*) or a path in no known area runs everything; a shared path selects every verifier that depends on it. A merge commit with more than one parent, or a HEAD^1 that cannot be read, runs everything.
4. Nightly full run (AMENDMENT 1, Jon 15 Dec 2026, 07:35): GitHub runs schedules late (phone-fit-full's 02:23 cron started at 16:15-17:43 UTC on 12-14 Dec), so the full run is started by Project Claude's own scheduled task at 01:47 UK time every night, by workflow_dispatch on main, which already runs everything. Remove check-site.yml's weekly Monday schedule line; add no other schedule. Update the header comment (SELECTIVE RUNS) to say: PRs and pushes to main run what the change selects; the nightly manual run (started at 01:47 UK by Project Claude's scheduled task) runs everything.
5. A red nightly run must not be missed: merge-pr.py (b') also refuses while main's newest COMPLETED full check-site run (workflow_dispatch or schedule) is a failure and no newer full run on main is green, naming the failed jobs; its own one-time start-up rerun rule applies to that run too. If no full run has completed in the last 36 hours, it prints a warning line (not a refusal) naming the newest one, so a missed night is seen. Selftest cases: nightly red refuses; nightly red then a green dispatch merges; nightly green merges; none for 36 hours warns and merges.
6. phone-fit-full.yml is unchanged (its "changed" job already selects on push, nightly at 02:23).
7. Selftests: ci-deps.py: a push of docs-only files selects only the docs verifiers; a push touching .github/ runs everything; a two-parent HEAD runs everything. ci-groups.py: a selection of 0 lines gives an empty groups list; 1 game's lines give only that game's groups. check-site's Gate step: a plant where content is "skipped" with selected_count > 0 fails.
8. Measure and report in the PR: the run on this PR itself (it changes CI, so it runs everything); then, after merge, the first docs-only PR and the first one-game PR (jobs started, wall time). Expected: a docs-only PR about 5 minutes and no content jobs; a one-game PR its game's groups only.
9. Canon §7.8 (selective runs) and §12 (a CI-SPEED entry: reason and the numbers above); AGENTS.md only if a rule every task needs changes (300 bytes max).

DO NOT TOUCH:
- What any verifier checks, its ci-line header, group or timeout; ci-deps.py's dependency rules other than adding the push mode;
- merge-pr.py's MERGE-GUARD (a''), its queue rule (#1072) and its start-up rerun (#1067), except the nightly refusal in step 5;
- phone-fit-full.yml, ci-image.yml, the container image and requirements-ci.txt;
- any game, shared asset, canon §0, docs/queue/ (Project Claude's), the other lane's branches.

SUCCESS CONDITION:
- On this PR's merge: main's push run selects from the merge's diff (its Plan log shows the changed files and the selection);
- A later docs-only PR starts no content job and its Gate is green; a one-game PR starts only that game's groups;
- check-site.yml has no schedule; a workflow_dispatch on main runs everything; merge-pr.py refuses on a red nightly and clears on a newer green full run, and warns after 36 hours without one (selftest);
- Every selftest passes; the Gate on this PR is green.

STOP IF:
- GitHub Actions cannot skip a matrix job cleanly from an empty matrix without the Gate seeing a failure, and step 2's rule cannot tell the two apart: report what you found and the option you would take;
- the push-mode selection would run less than the PR's Gate ran for the same change (any rule that exists for PRs but not for pushes): stop and list it;
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```

## LAPTOP-START-FOUR: Start on screen on a laptop for four games (lane: cloud; tier: Small)

What: factor-race, like-terms-collector, formula-forge and free-daily-pizza each have their start picture above Start, so Start sits below the fold at 1280x720 or 1366x768 (docs/todo.md rows LAPTOP-START-*). Move each picture below Start as the other games do (canon §7.5.4), one game a commit, one PR; drop each game's laptop known-failure entry as it passes.

## PERCENTAGE-FLIP-ART: Percentage Flip's cover shows two cards, not one sheet (lane: cloud; tier: Small)

What: redraw the cover so the two front cards are clearly two cards (an edge, a gap or an offset), in the new look's colours. Artwork only; the game is unchanged (docs/todo.md row PERCENTAGE-FLIP-ART).

## LB-LEVELS: level tags on the leaderboard hub for every game (lane: cloud; tier: Small)

What: the hub shows no level tags for probability-paradox and bearing-blitz. Find where the hub reads a game's levels and why these two come out empty; fix it at that source so every game is read the same way, and add the case to scripts/check-leaderboard-coverage.js (docs/todo.md row LB-LEVELS). If the fix is in a shared file under schools/assets/, it is the home lane's: write decisions.md.

## AA-PHONE-FOLD-ADOPT: the 30 games failing Aa on a phone adopt fold.css's Aa phone component (lane: cloud; tier: Medium)

What: canon §7.6.1 and docs/history/contracts/2026-12-10-aa-phone-fold.md: fold.css has an opt-in component (`maffs-fb-pic`, `maffs-spare` in `maffs-fb-open`, `maffs-fb-more`) that folds feedback away in Aa on a phone; It's Just Base 60, Bruv is its first adopter and the pattern. Adopt it in the 30 games on scripts/phone-fit-state.json known-failures "aa", Year 6, KS3 and GCSE games first (think-of-a-number, negative-number-line, better-value, terrible-advice, spot-the-muppet, wrong-on-the-internet, maths-court, equation-builder, word-problem-decoder, circle-theorem-spotter, quadratic-factoriser, probability-paradox, ...), 3-5 games a PR, one game a commit.
Each game: add the classes to its own feedback picture, spare options and secondary working; never hide the reason line or the answer; remove the game's Aa known-failure entries that now pass (lists only shrink); where an entry still fails, keep it with its new, lower figure from CI and say why in the PR.
Clash rule: a game still on NOT_YET in scripts/check-theme.py gets this in the same PR as its new look (NEW-LOOK-REST), not separately. fold.css itself is shared: if a game needs a change to it, write decisions.md and skip that game.
Done when: the "aa" known-failures list is empty or each remaining entry is explained in decisions.md.

## GOLF-HEADER: Estimation Golf's header, scorecard and a start screen (lane: cloud; tier: Small)

What: docs/todo.md rows GOLF-HEADER and GOLF-START-ART: the compact header on a phone (fold.css's compact header, canon §7.5.7) and the scorecard footer's cells matched to its header's columns; phone fit in normal and Aa. Jon ruled GOLF-START-ART (14 Dec 2026): Golf gets a start screen holding its unused assets/start.webp, then comes out of PARKED in scripts/apply-start-art.py. Equatle and Factor Theorem stay as they are (live boards, no cover): take them off that row.

## BETTER-VALUE-AA-SIDEWAYS: Better Value scrolls sideways in Aa at 320x568 (lane: either; tier: Small)

What: docs/todo.md row BETTER-VALUE-AA-SIDEWAYS. Trace it with phone-fit's own driver (the state a scripted pass doesn't reach), fix the overflow in the game, and take its entry off phone-fit-state.json's sideways/aa.

## D-BY-DX-AA-MEASURE: d by dx? Why?'s large-screen measurement finishes, so it gets its start picture (lane: either; tier: Small)

What: docs/todo.md row D-BY-DX-AA-MEASURE. Find why question 2 of pro-stage-9 in Aa at 1280x801 is "not marked" (the driver or the game), fix it, take the game off PARKED in scripts/apply-start-art.py, and run the write, the re-measure and apply-large-screen.py. If the game's marking is at fault, that is a correctness fix: say so first in the PR.

## PRIME-OR-COMPOSITE-START: Prime or Composite gets a start container and its cover (lane: cloud; tier: Small; once it is on the new look)

What: docs/todo.md row PRIME-OR-COMPOSITE-START, as written there. It is the most-played game with no identity (SR38-GAPS: 2,251), so its cover matters.

## FEEDBACK-FIND: a type-to-find box on the feedback page's game list (lane: cloud; tier: Small)

What: docs/todo.md row FEEDBACK-FIND: use schools/assets/search.js's matching and SYNONYMS as they are (never a second copy); the list filters as you type and says when nothing matches. If search.js needs a change to be reused, that is the home lane's: write decisions.md.

## REGRESSION-RUMBLE-DATA: regenerate its scenarios so r, the sums and the scatter always agree (lane: cloud; tier: Medium)

What: regression-rumble is withdrawn (todo §1.26): its verifier finds 62 faults in 37 of 40 scenarios. Jon ruled (14 Dec 2026): generate each scenario's points (a fixed seed per scenario, keeping its context, n, rough slope and strength), then compute r, the sums, the regression line and every answer from those points, never stored separately. The verifier recomputes everything from the points. It stays withdrawn: relisting is canon SR-21 after this, and Jon plays it first (write decisions.md when it is green).

## TRUTH-BUSTER-LEVELS: Truth Buster gets a level picker (lane: cloud; tier: Medium)

What: Jon ruled (14 Dec 2026): sessions by level, KS3/GCSE, A-Level and Beyond the curriculum, each with its own leaderboard, and a Mixed option kept (today's session, logged as level 'all' as now). Each statement's tier is in its bank; a level's session draws only its tier. Logged level is the resolved level (R10).

## BEST-KEY-PER-LEVEL: one personal best per level in six games (lane: cloud; tier: Small)

What: docs/todo.md row BEST-KEY-PER-LEVEL (percentage-flip, prime-factorisation, factor-race, index-laws, log-laws, trig-worms). Jon ruled (14 Dec 2026): a best per level ('<key>_' + level, fraction-equivalence's pattern), and a student's existing shared best is carried over once to the level they last played (if the game stores it; else the game's default level), then the old key is left alone. One PR, one game a commit.

## PRIME-OR-COMPOSITE-FOUNDATION: a Foundation level, 2 to 100, then Essentials (lane: cloud; tier: Medium; with PRIME-OR-COMPOSITE-START)

What: docs/todo.md row 3.17. Jon ruled (14 Dec 2026): a Foundation level with numbers 2 to 100; then add the game to SUITE in scripts/check-resit-page.py and a card on /essentials/ in the same PR. Own leaderboard for the new level. Do it with PRIME-OR-COMPOSITE-START.

## MONEY-UNITS: show the money unit at the answer box (lane: cloud; tier: Small)

What: docs/todo.md row MONEY-THOUSANDS. Jon ruled (14 Dec 2026): the number asked for is unchanged, and the unit shows at the box: '£ [ ] k' for thousands, '£ [ ] ×100' or the game's own '(£100s)' wording beside it for hundreds, '[ ] p' for pence. The games and items are listed in the row; the escape rooms (shared engine.js) are the home lane's: write decisions.md for those.

## LEVEL-VALUES: only real levels in the level field (lane: either; tier: Small)

What: docs/todo.md row LEVEL-VALUES. Jon ruled (14 Dec 2026): 'level' carries only the site's levels; deck, difficulty or tier ('main-easy', 'main-hard', 'higher') go in 'mode'. 'all' stays where R10 allows it (the game's boards list 'all'). Survey with grep, fix each game, and add the rule to .claude/rules/analytics.md with a check if scripts/check-level-logged.py can carry it.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.

## ANSWER-AUDIT-WIDEN: the answer audit on the remaining listed games (lane: home; tier: Medium)

What: Jon ruled (14 Dec 2026): run the 29 Nov answer audit (docs/audits/answer-audit-2026-11-29.md, its method and scripts) on the remaining listed games with banks, a few games a PR. Any disagreement or unclear answer goes in decisions.md for Project Claude first; nothing in a bank changes in these PRs.

## SIX-SEVENS-GOLD: the lit cells on Six Sevens, Bruv's grid pop again (lane: cloud; tier: Small)

What: Jon, 15 Dec 2026: "gold on cream doesn't give us the pop we once had on the grid". games/six-sevens-bruv/index.html:70 lights a learned fact with --gold-soft (a 14% tint), which nearly vanishes on cream. Make a lit cell a solid fill: background var(--gold-hi) (#e8b84b), text var(--on-gold), border var(--gold-ink); keep the flash keyframes (:72) ending on the new fill, not the tint. Check contrast with check-contrast.py --only six-sevens-bruv (text at 4.5:1, the cell edge against cream at 3:1) and phone fit as usual. Nothing else in the game changes. Then send Jon the link to look.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." Do (1) at once; leave this item in place for (2). Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## SHARED-APPROVAL: write the new Shared-tier rule into AGENTS.md (lane: home; tier: Small)

What: Jon, 15 Dec 2026, 16:47-16:48: Shared tier no longer waits for his "merge". Project Claude reviews at Gate green and writes "#N approved" in docs/queue/decisions.md; the lane then merges. Replace AGENTS.md's Shared-tier line and the "Jon's \"merge\" is the gate" wording (Checks section) with that, at most 300 bytes, reason in canon §12 (SHARED-APPROVAL), and update docs/agent-workflow.md's tier definitions to match. Listing or unlisting a game, new data collection, deleting data and spending money still need Jon. The rule is already live in docs/queue/README.md.

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
