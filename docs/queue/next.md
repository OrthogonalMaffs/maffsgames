# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## In progress (home)

## OP-CLAIM: OP for Secondary stops making an unsourced claim and loses its emoji (lane: either; tier: Small)

What: Project Claude, 16 Dec 2026; Jon agreed 16:40. op/index.html:474 states as fact "The biggest predictor of a student struggling in Year 7 maths isn't which primary school they attended - it's a small number of specific gaps arriving from Year 6." with no source; a teacher can't check it (the platform's "the maths must be right" covers claims too). Reword it as a plain statement of what the page does, no claim about predictors, e.g. "Year 7 builds on a few things from Year 6: negative numbers, the first steps of algebra, substituting into formulae and decimals. These games practise exactly those." Also op/index.html:337 starts "&#128197; Starting secondary in September?": remove the decorative calendar emoji (canon §7.5, no decorative emoji on the portal). Check the rest of /op/ for any other unsourced claim or emoji and fix them the same way. A /updates/ line. Done when: the page makes no claim it can't back and shows no emoji.

## TODO-S1-TIDY: docs/todo.md section 1 holds only real live faults (lane: home; tier: Small)

What: Jon, 16 Dec 2026, 09:20-09:28, after Project Claude checked all 20 rows of section 1 against main (4fe3825): "lets ensure we are giving correct information". Section 1 is "Live bugs and false claims" but holds done work, polish and internal work. In one PR (TODO-TRIM rules: finished parts word for word to docs/history/todo-done.md):
- To done: LAPTOP-START-FREE-DAILY-PIZZA (gone from phone-fit-state.json's laptop known-failures); LOCAL-BROWSER-PIN (AGENTS.md:57 and scripts/local_browser.py exist; confirm the helper says what to do when the pinned browser cannot be downloaded, else leave that part as a section 4 row).
- 1.26 rewritten: Jon ruled 14 Dec 2026 (regenerate the data); the work is queue item REGRESSION-RUMBLE-DATA. The "never reports a wrong answer" note under the table moves into that row (the rebuild logs every attempt).
- To section 4 (prevention and quality): ANALYTICS-FIELDS, ANALYTICS-SILENT-QUESTIONS, CI-DEPS-RUNTIME, 1.36 (its only known case is the unlisted graph-sketcher), PRIME-OR-COMPOSITE-START, GOLF-START-ART, D-BY-DX-AA-MEASURE, SLIM-START.
- To section 6 (Jon): 1.14.
- 1.71 Glorious Gantt rewritten to point at queue item GANTT-REBUILD (Jon, 16 Dec 2026: relevant from Sept 2027).
- Stay in section 1: 1.34, GOLF-HEADER, LB-LEVELS, PERCENTAGE-FLIP-ART, LAPTOP-START-FACTOR-RACE, -LIKE-TERMS-COLLECTOR, -FORMULA-FORGE.
Done when: every section 1 row is a fault a student or teacher can meet on a listed page today. Docs only, no game changes.


## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)

## NEW-LOOK-REST: the remaining games on the cream look, in batches (lane: cloud; tier: Medium)

What: carry on NEW-LOOK-REST from where it paused (game 21 of 63, probability-pioneer). Open PRs first for the branches already pushed (Fermi Lab is already migrated, check-theme.py:157, and DAILY-FERMI merged in #1086: nothing waits on it), then the rest 4-5 games to a PR, still one game a commit. Check each game on the phone and laptop sizes as the contract says, and let phone-fit on the PR judge it.
Done when: every game listed under NOT_YET in scripts/check-theme.py is migrated, or listed in decisions.md with why not.

## PER-PAGE-DEPS: a merge to one game stops sending every other game's PR back (lane: cloud; tier: Shared; after NEW-LOOK-REST)

What: Jon, 16 Dec 2026, 09:05, after SMART-GUARD (#1096). SMART-GUARD passes a PR over docs and queue merges, but any game merge still sends every other game's PR back: about 21 selective verifiers read every game page (fermi-lab vs equatle share 21 on ci-deps at eb67568), and most look at each page by itself. Declare, per check and audited by reading it, which ones judge each page alone, and let merge-pr.py's (a'') ignore another page's change for those only.

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
PER-PAGE-DEPS. Cloud lane, Shared tier (ci-deps.py and merge-pr.py are Gate files): stop at Gate green for Project Claude's review in docs/queue/decisions.md. After NEW-LOOK-REST. From Project Claude, 16 Dec 2026; Jon approved the item, 16 Dec 09:05.

TASK: Let a check declare that it judges each page by itself, and let merge-pr.py's (a'') count another game's or room's own files as unread by such a check, so one game's merge no longer makes every other game's PR stale.

ROOT CAUSE: ci-deps.py's dependency map (dependency_map(), scripts/ci-deps.py:377) records only which files a check reads, not whether its finding on one page can depend on another page. overlap_gate() (scripts/merge-pr.py:698) must therefore treat any shared check that reads both the PR's page and the merge's page as stale. SMART-GUARD's review (16 Dec) refused to assume per-page behaviour inside the guard (_own_game, removed) because the checks had not been audited.

CLASS CHECK: Architectural: the fact belongs to each check, declared in its own header and carried by the one map every consumer reads (the Plan and merge-pr.py), not hard-coded in the guard.

EXACT CHANGE:
1. A new "# ci-deps:" token, per-page (beside any-page, scripts/ci-deps.py:74), parsed by ci-groups' header reader; dependency_map() adds "per_page": True|False to each entry. The token only narrows merge staleness; selection by the Plan is unchanged.
2. Audit every check that reads more than one game or room page (the selective verifiers a game page selects, and the always-run checks), by reading its code. Declare per-page only where its finding on page X provably uses nothing from another game's or room's own files (no counts across pages, no uniqueness, no comparison, no totals, no listing). Anything doubtful stays undeclared. Write the audit as a table in the PR body: check, per-page yes/no, the line that decides it.
3. merge-pr.py overlap_gate(): for a check with per_page True, a merged file under games/<slug>/ or escape-rooms/<room>/ (not escape-rooms/assets/) counts only when that slug or room is one the PR itself changes. Everything else in SMART-GUARD stands: shared assets, CI files, unknown paths, run_all, unreadable reads, phone-fit.
4. Selftest: ci-deps: the token parsed, an undeclared script is per_page False. merge-pr smart_cases: a one-game PR and a merge to another game's page, all shared checks per-page: the Gate stands; the same with one shared check not per-page: stale, naming it; a per-page check and a merge to the PR's own game: stale; a per-page check and a shared asset: stale. Plants, each caught: the per_page flag ignored (always strict is not a plant; always lenient is: every check treated as per-page); a cross-page check (check-meta's duplicate-title test, scripts/check-meta.py:351-354, or the one the audit finds) wrongly declared per-page is caught by a case.
5. Canon §7.8.3 one sentence and §12 PER-PAGE-DEPS (the reason, the audit's counts); AGENTS.md unchanged unless its MERGE-GUARD line becomes untrue.

DO NOT TOUCH:
- What any check tests or how the Plan selects verifiers; phone-fit's rule; the nightly run; games, shared assets, canon §0, docs/queue/.

SUCCESS CONDITION:
- The audit table lists every check named in 2, with yes/no and the deciding line;
- after merge, a one-game PR whose Gate started before another game's merge merges without re-running when every shared check it ran is per-page, and the log names the merge passed over;
- the selftests pass with their plants; the Gate on this PR is green.

STOP IF:
- a check's per-page status cannot be settled by reading it: leave it undeclared and list it; stop only if that leaves fewer than half of the 21 shared verifiers declared (then report the list for a decision);
- the rule would pass a PR whose checks compare pages (any declared check found to read across pages);
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```

## LAPTOP-START-FOUR: Start on screen on a laptop for three games (lane: cloud; tier: Small)

What: (free-daily-pizza is already off the laptop known-failures in scripts/phone-fit-state.json, Project Claude 16 Dec: its row LAPTOP-START-FREE-DAILY-PIZZA moves to done in TODO-S1-TIDY.) factor-race, like-terms-collector and formula-forge each have their start picture above Start, so Start sits below the fold at 1280x720 or 1366x768 (docs/todo.md rows LAPTOP-START-*). Move each picture below Start as the other games do (canon §7.5.4), one game a commit, one PR; drop each game's laptop known-failure entry as it passes.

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

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## ANSWER-AUDIT-WIDEN: the answer audit on the remaining listed games (lane: home; tier: Medium)

What: Jon ruled (14 Dec 2026): run the 29 Nov answer audit (docs/audits/answer-audit-2026-11-29.md, its method and scripts) on the remaining listed games with banks, a few games a PR. Any disagreement or unclear answer goes in decisions.md for Project Claude first; nothing in a bank changes in these PRs.

## SIX-SEVENS-GOLD: the lit cells on Six Sevens, Bruv's grid pop again (lane: cloud; tier: Small)

What: Jon, 15 Dec 2026: "gold on cream doesn't give us the pop we once had on the grid". games/six-sevens-bruv/index.html:70 lights a learned fact with --gold-soft (a 14% tint), which nearly vanishes on cream. Make a lit cell a solid fill: background var(--gold-hi) (#e8b84b), text var(--on-gold), border var(--gold-ink); keep the flash keyframes (:72) ending on the new fill, not the tint. Check contrast with check-contrast.py --only six-sevens-bruv (text at 4.5:1, the cell edge against cream at 3:1) and phone fit as usual. Nothing else in the game changes. Then send Jon the link to look.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## PHONE-OVERFLOW-TWO: Trig Wars and the spec map stop scrolling sideways on a 320px phone (lane: either; tier: Small)

What: todo 1.34, the two oldest live faults on listed pages and in no lane's list (Project Claude, 16 Dec 2026). scripts/checker-allowlist.json tier1_phone_overflow: games/trig-wars/index.html at load and start, 711px wide (div.top-bar; canvas#battlefield; div.game-ui), and spec-map/index.html at load, 540px (span.spec-board; table). Fix each page's own layout so it fits 320px (the canvas scaled to its container with its aspect ratio kept, the spec map's table able to wrap or scroll inside its own box, never the page), remove each allowlist entry in the PR that fixes it (Tier 1 fails a stale entry), and rewrite todo 1.34 (TODO-TRIM). Trig Wars must stay playable: the angle and power controls reachable and the shot visible at 320x568. One PR per page or one for both. A /updates/ line for each.

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
