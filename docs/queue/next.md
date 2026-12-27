# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 1 EXIT-CONTROL (next batch); 2 SCREEN-READER step 2 (next batch of 5-8 games off scripts/screen-reader-warn.json, the pages failing (b) or (c) first; no batch that needs the 45 draft diagram labels, which wait for Project Claude's review). BACK-LINK-CLASS is merged (#1275); ANALYTICS-FIELDS and QUESTION-ID-BUILD have nothing left that a night run can build (27 Dec 2026).
Rules: Small or Medium items only, from this list only. A batch item (EXIT-CONTROL, SCREEN-READER, ANALYTICS-FIELDS, QUESTION-ID-BUILD, AA-COMPACT) is claimed per batch, as EXIT-CONTROL's item says, and claimed slugs are skipped. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## In progress (home)

FONT-PIN-FLAKE claim 27 Dec 2026: branch claude/font-pin-flake (worktree ~/mg-font-pin-flake), PR to follow.

## FONT-PIN-FLAKE: the nightly font comparison stops failing on a single odd answer from Google (lane: home; tier: Shared; FIRST, before GAME-WIDTH)

What: Project Claude, 27 Dec 2026. The 01:48 full run on main was red on 25, 26 and 27 Dec, and the 07:49 run on 26 Dec, each time on "Pinned test assets" (scripts/fonts/fetch-fonts.py --compare). Shown: each run names one Google stylesheet of the 88 files, and not the same one (a980f1f8 on 25 and 27 Dec, cce86610 and 734ca1d2 on 26 Dec; jobs 159833170365, 160395887458, 160517511387, 160906904674); the runs of 25 Dec 08:06 and 27 Dec 07:46 passed against the same pins. So a file that "changed" was back to its pinned bytes hours later. Inferred, not shown: Google sometimes serves a differently written stylesheet for the same request; the log prints no difference, so nobody can tell. It matters because a red main stops the overnight lane.
Class check: the fault is in the shared compare(), which takes one fetch as proof for every pinned file. Fix it there, not by refreshing the pins (that would only move the mismatch).
Do: in compare(), a file whose bytes differ is fetched again, up to 4 more times, a few seconds apart. Any fetch that matches the pin: WARN naming the file and how many of the fetches differed, exit 0. Every fetch differs: FAIL as now. In both cases print a short unified diff for a stylesheet (first 20 lines), so the next one can be explained. HTTP 403/404/410 and unreachable files behave as now. Self-test plants: differs once then matches (WARN, exit 0); differs every time (FAIL, naming the file); no real sleeping in the self-test.
Done when: --selftest passes, the PR's Gate is green, Project Claude's "#N approved", merged. Say in decisions.md what the first printed diff shows when one turns up.
Stop if: a file differs on every fetch today: that is a real upstream change, so write the diff in decisions.md before refreshing anything.

## GAME-WIDTH: every game uses the screen's width, from one shared rule (lane: home; tier: Shared; after MN-CORE)

What: Jon, 16 Dec 2026, 19:22-19:24, playing The HC Factor: "needs to use more screen space"; asked for every game at once.

```
GAME-WIDTH. Home lane, Shared tier (shared stylesheet; every game page): PRs as below, each stopping at Gate green for Project Claude's review in decisions.md. After MN-CORE. From Project Claude, 16 Dec 2026; Jon approved 19:24 ("Every game at once"). Model: Sonnet, effort high.

TASK: Make every game use the width of the screen it is on, from one shared rule, instead of each page's own narrow column.

ROOT CAUSE: Each game page sets its own column width (.container max-width: 37 pages 760px, 21 pages 720px, others 560-1240px; many with an inner .panel capped at 600px, e.g. games/hc-factor/index.html:32,41), and schools/assets/large-screen.js zooms a page only when the window is at least 1500px wide (its rule a). So on laptops, classroom screens under 1500px and tablets in landscape a game sits in a strip about half the screen wide.

CLASS CHECK: Architectural: the column width is the same decision made separately in about 75 pages. One rule in schools/assets/theme.css decides it; the pages' own width overrides go. Reading text keeps a comfortable measure (at most about 70ch) inside the wider column.

EXACT CHANGE:
1. Survey first (in the first PR's body): every game page's container and panel widths, which pages override, and any page whose layout depends on its fixed width (canvas sizes, absolute positions, drag code reading widths). Those are listed and left on their own width, with the reason.
2. schools/assets/theme.css: one game column rule (a token such as --game-width, about min(1100px, 100% - 2rem)) for the page container, inner panels filling it, paragraphs of reading text capped near 70ch, answer buttons and grids allowed the full column.
3. PR 1: the rule, and The HC Factor adopting it (its .container and .panel width overrides removed) as the pilot. Jon looks at it before PR 2.
4. PR 2 onward: the migrated games (MIGRATED in scripts/check-theme.py) drop their own width overrides, about 15 a PR. Games still in NOT_YET take the shared width inside their NEW-LOOK-REST batch (the cloud lane is told in its queue item; this contract does not touch them).
5. Each PR: phone-fit (on the PR) and the large-screen measurement re-run for the pages it changes; data/large-screen.json refreshed by scripts/measure-large-screen.py, never by hand; a /updates/ line ("Games now use more of the screen on laptops and classroom screens.") on PR 2 only.
6. Canon §7.5 one paragraph (the width rule) and §12 GAME-WIDTH.

DO NOT TOUCH: any game's questions, marking, logging or behaviour; large-screen.js's zoom rules (only its measured data); the cloud lane's in-flight NEW-LOOK-REST pages; canon §0.

SUCCESS CONDITION: one width rule in theme.css; no migrated game keeps its own width override except the surveyed exceptions; phone-fit and large-screen green for every changed page; Jon has seen the HC Factor pilot.

STOP IF: a page's layout breaks at the wider width in a way its own CSS can't absorb without changing behaviour (list it, leave it on its width); phone-fit or large-screen fails for a reason not understood after a second fix; a push is refused.
```

Left on their own width so far (surveyed exceptions, 24 Dec 2026): Given That (its tree-diagram labels are SVG text that scales with the column, `.tree-branch-label` 12px; its short-laptop `#gameScreen` is 1200px, wider than the shared 1100px. Project Claude: no page-level override of the token; when its turn comes the labels stay at 11px or more on the shared column, measured by verify-given-that.py at 1366x768 and 1280x720, normal and Aa). core-maths-paper1 joined the column in #1281 (after the measure fix, #1276) and core-maths-paper2c is in #1284 (its unsteady card was its own `.screen` shrinking to the question; fixed on the page). Still on their own width: seven-bridges (todo GAME-WIDTH-SEVEN-BRIDGES), take-a-walk (todo GAME-WIDTH-TAKE-A-WALK), curling-friction (no theme.css), and as-you-can-see, possibly-maybe and who-ate-all-the-pies (their charts cap at 340px by reading the container).

## FONT-PIN-UNREACHABLE: a re-fetch that fails on the network is not counted as a changed file (lane: home; tier: Small; after #1287)

What: Project Claude's review of #1287, 27 Dec 2026. In fetch-fonts.py compare(), a re-fetch that raises is counted as "differed". Count only fetches that returned bytes. If the first fetch differed and no re-fetch returned anything, report the file as unreachable (WARN), not changed. A 403, 404 or 410 on a re-fetch still counts as gone (FAIL). Self-test plants: odd once, then network errors (WARN, exit 0); odd once, then 404s (FAIL).
Done when: --selftest passes, Gate green, merged.

## STAGE-EXIT-INLINE-ID: the shared exit row is not hidden on a page whose play screen is `#game` with no HUD (lane: home; tier: Shared; after #1284)

What: ruled 24 Dec 2026 (decisions.md, EXIT-CONTROL-INLINE-ID, which holds the full reasoning). schools/assets/stage-exit.css line 7 becomes `body:has(#game.active) .stage-exit-row:not(.stage-exit-inline){display:none}`; verify-stage-exit.py gains a unit (an inline row on a page whose active screen is `#game` stays visible) and a plant restoring the old rule, caught; games/maffscards/index.html's local override (line 39) goes in the same PR.
Done when: Gate green, Project Claude's approval, merged. Stop if: a page whose controls sit in its HUD changes.

## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)



## MERGE-GUARD-NIGHT: a nightly red that a newer green full run has cleared stops blocking merges (lane: cloud; tier: Shared, a Gate file)

What: Project Claude, 27 Dec 2026. scripts/merge-pr.py holds two rules that disagree. check_nightly() says a newer green full run clears a red one. check_main() judges main's newest merge by its newest push-or-manual run, so a red manual nightly on that commit replaces the commit's own green push run, and a later green full run cannot clear it when only skip-marker commits followed. That blocked every PR on 27 Dec (28abe42: push run 51695772113 green, nightly 51704377453 red, newer full run 52077032220 green).
Class check: the fault is in the shared guard, so fix it there; no override and no routine of unblocking commits.
Do: check_main() judges the newest merge by its push run, and by a manual run only when the commit has no push run. A red full run, manual or scheduled, stays check_nightly()'s to judge. Update the docstring's (b), (b') and (b'') and canon 7.8.3 to match.
Self-test cases: push green, nightly on the same commit red, newer full run green: passes. The same with no newer full run: refused, by check_nightly(). Push run red: refused. No push run and a red manual run: refused. No push run and a green manual run: passes.
Done when: --selftest passes, Gate green, Project Claude's approval, merged.
Stop if: any case that is refused today for a real failure would pass.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

Claim first (Jon's lanes collided twice, 24 Dec 2026): before building a batch, push a docs/queue/-only commit adding one line under "## In progress (cloud)" or "(home)": `EXIT-CONTROL claim <date time>: <slugs>`; skip every slug another claim names; remove your line when the batch merges. A claim older than 6 hours with no open PR is void. What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Small batches)

What: Jon, 18 Dec 2026, 16:50 (docs/todo.md row SCREEN-READER; canon 7.6.3). The check is in (scripts/check-screen-reader.py, warn list scripts/screen-reader-warn.json). Fix in batches of 5-8 games a Small PR, easiest first (start with the 31 pages that fail (b) or (c), then the live regions), removing each from the warn list; where games share the shape, fix the shared asset once. Limits: no spoken audio added; no visual change except focus outlines where missing; the maths is never simplified. Claim each batch first.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
