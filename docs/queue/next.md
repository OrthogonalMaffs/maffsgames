# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 1 EXIT-CONTROL (next batch); 2 SCREEN-READER step 2 (next batch of 5-8 games off scripts/screen-reader-warn.json, the pages failing (b) or (c) first; no batch that needs the 45 draft diagram labels, which wait for Project Claude's review). BACK-LINK-CLASS is merged (#1275); ANALYTICS-FIELDS and QUESTION-ID-BUILD have nothing left that a night run can build (27 Dec 2026).
Rules: Small or Medium items only, from this list only. A batch item (EXIT-CONTROL, SCREEN-READER, ANALYTICS-FIELDS, QUESTION-ID-BUILD, AA-COMPACT) is claimed per batch, as EXIT-CONTROL's item says, and claimed slugs are skipped. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## In progress (home)



## PLOT-IT-LIST: list "Maffs It, Then Plot It, Bruv" with its cover (lane: home; tier: Shared; NEXT, before another GAME-WIDTH batch; Jon's go-ahead given 27 Dec 2026, 19:13)

What: Jon played maffs-it-then-plot-it-bruv and said, 27 Dec, 19:13: "maffs it, is working as it should. please list". Same steps as BRACKET-LIST (#1216).
1. Merge the cover first: #1220 with merge-pr.py (docs/art/covers/ only; it passes the cover brief: 1200 x 630 and 600 x 315 WebP inside the size limits, no people or writing, the string a true parabola through all seven pins). If it is still a draft, the cloud session takes it out with the REST call in AGENTS.md; never ask Jon to.
2. Then one listing PR. Roster row 121 moves from Unlisted to the Resit Fluency Strand, with "Look signed off by Jon, 2026-12-27." and the listed date and contract; the Unlisted and strand counts follow. Portal card (KS3 and GCSE, Algebra, New badge), hero count, sitemap, spec map (AQA A9, A11, A12 and A14, as far as the bank really covers each: check, do not copy this list), leaderboard hub (stage-1 to stage-4), /essentials/ card (data-calc non-calc: the roster tag is already "not allowed"), start picture from the cover by apply-start-art.py, launch date, /updates/ line dated the UK day of the merge. The page's UNLISTED comment goes. Every script that names this slug as unlisted, or uses it as its unlisted example, is updated.
3. The todo row MAFFS-IT-PLOT-IT is rewritten to what is still owed: Jon's lines (`LINES` stays empty and shows nothing) and the conversion graphs left out of Stage 4.
Limits: no change to questions, marking, logging or wording; write no jokes for `LINES`.
Done when: the game is on the portal, /essentials/, the sitemap and the leaderboard hub; the start screen fits every phone size with the picture; Gate and phone-fit green; Project Claude's "#N approved"; merged.
Stop if: the start picture pushes Start below the fold on a phone (write the figures in decisions.md).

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

## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)



## PLOT-SCALE: graphs with a real scale in "Maffs It, Then Plot It, Bruv" (lane: cloud; tier: Shared, plot.js; daytime; only after PLOT-IT-LIST has merged)

What: Jon, 27 Dec 2026, 19:18 and 19:19: a big graph needs a better scale and a wider margin, not leaving out; "yes, we allow a REASONABLE margin for clicking, but we don't have to keep the 1 square is 1 rule." It undoes departures (a) and (b) of MAFFS-IT-PLOT-IT (22 Dec): conversion graphs left out, cubics cut to x from -2 to 2.
Root cause: one square is always one unit on both axes (plot-it-gen.js: `win` in whole units, YMAX 12, SPAN_Y 28; the page: `square: true, grid: 1`, a tap rounded to a whole unit), so a large value can only make a taller picture.
Class check: the scale belongs to the graph, so plot.js gains it (a grid step for each axis, squares still drawn square) and the page and bank read it; no scaling trick in one stage. Y So Steep and d by dx draw exactly as now.
Do:
1. Each item carries a scale for each axis: what one square is worth, from 1, 2, 5, 10, 20, 50. The axes are numbered to it, and the plot step says it in plain words ("Up: 1 square is 10 km"). The 22 px square and the windows' size limits stay.
2. Marking a tap: a point is right when its true value is within half a square of the crossing tapped, on both axes (a value exactly half way accepts both lines). So with 10 a square, 48 goes on 50 and 16 on 20. Once the step is marked, the point is drawn at its true place and the curve goes through the true values. The feedback says so when it moved ("48 is just under the 50 line."). Table x values always lie on grid lines.
3. "One square out" and the swapped (y, x) slip are judged in squares, each on its own axis, and never fire on a point that was accepted. Lines never call a near value exact.
4. Read-offs: accepted within half a square of that axis, as now where a square is 1 (the turning point's 0.25 stays).
5. New items. Stage 4: miles to kilometres (5 miles = 8 km, k = 1.6m, 0 to 50 miles), pounds to euros (the question states its rate, £1 = €1.20), Celsius to Fahrenheit (F = 1.8C + 32, 0 to 40), and taxi and hire costs with realistic amounts. Stage 3: cubics with x from -3 to 3.
6. The bank refuses an item where two neighbouring table points with different y values would go on the same grid line: the student could not show the shape. At 5 a square x^3 - x, x^3 - 4x, x^3 - 5x and x^3 - 7x pass; plain x^3 does not (-1, 0 and 1 all land on 0), so it keeps x from -2 to 2.
7. The easiest questions of each stage keep 1 a square; scaled ones come later in the run. Stages 1 and 2 do not change.
Verifier: recomputes each scaled item's accepted crossings from its formula. Plants: a tap one full square out is refused; a tap half a square out is accepted; an item breaking point 6 is refused; a point drawn at the tap and not at its true value is caught.
Limits: no new event or field; the question ids of today's items do not change; `LINES` stays empty (Jon's). /updates/ line.
Done when: every new item fits 320x568, 375x667 and a laptop, normal and Aa, no worse than today's tallest; Gate and phone-fit green; Project Claude's "#N approved"; merged.
Stop if: Y So Steep or d by dx draws differently, or an axis cannot carry its numbers legibly at 320 px.

## CHECKOUT-STALL: a job that hung on its checkout is re-run like any other start-up failure (lane: cloud; tier: Shared, a Gate file; small)

What: Project Claude, 27 Dec 2026. #1297's Gate went red at 18:41 only because the Plan job's "Run actions/checkout@v4" hung for 10 minutes and was cancelled at the job limit (run 52152755336). merge-pr.py's one automatic re-run covers STARTUP_STEPS ("Set up job", "Initialize containers", the pip install) and not the checkout, so the PR sat red for an hour until Project Claude re-ran the job. Nothing of the PR had run.
Do: add the checkout step, by the name GitHub gives it, to STARTUP_STEPS and the docstring. A failure in any later step stays red. Self-test: a job cancelled in checkout is re-run once; the same twice is red; a job that passed checkout and failed a check is red.
Done when: --selftest passes, Gate green, Project Claude's approval, merged.
Stop if: a checkout failure can come from the PR's own change (a bad ref, a conflict) and would be hidden: re-run only a cancelled or timed-out checkout then.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

Claim first (Jon's lanes collided twice, 24 Dec 2026): before building a batch, push a docs/queue/-only commit adding one line under "## In progress (cloud)" or "(home)": `EXIT-CONTROL claim <date time>: <slugs>`; skip every slug another claim names; remove your line when the batch merges. A claim older than 6 hours with no open PR is void. What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Small batches)

What: Jon, 18 Dec 2026, 16:50 (docs/todo.md row SCREEN-READER; canon 7.6.3). The check is in (scripts/check-screen-reader.py, warn list scripts/screen-reader-warn.json). Fix in batches of 5-8 games a Small PR, easiest first (start with the 31 pages that fail (b) or (c), then the live regions), removing each from the warn list; where games share the shape, fix the shared asset once. Limits: no spoken audio added; no visual change except focus outlines where missing; the maths is never simplified. Claim each batch first.

## MATH-NAMES: a control whose name drops its maths gets a spoken name from one shared asset (lane: cloud; tier: Shared; daytime only, not the overnight list)

What: Project Claude, 27 Dec 2026, answering cloud's SCREEN-READER question. Chromium (159, checked) gives a button whose only content is KaTeX an empty accessible name, and drops the maths from a button of text and KaTeX ("Option " for "Option x²"): test-the-claim's dropdown options (#1293) and truth-will-set-you-free's expression options are live like this. Class check: the same shape on every page with maths on a control, so one asset in schools/assets/ (not MaffsSpeak, which is the on-device voice) that names every `button`, `[role=button]`, `[role=option]` and `[role=radio]` holding `.katex`, from the MathML KaTeX already writes, including controls added later (one observer, no per-page call); the page only loads it. Readings: digits and letters as written; `^2` "squared", `^3` "cubed", otherwise "to the power"; fractions "over"; roots "the square root of"; a compound power, numerator, denominator or root ends with "end power", "end fraction", "end root", so x^{2n+1} and x^{2n}+1 read differently; minus, plus, times, equals, brackets as words; anything it cannot read gives no label (the MathML stays) and a console warning, never a guess. KaTeX stays on its default output (canon 7.6.3 (d)); no visual change. check-screen-reader.py (b) fails a page with KaTeX on a control that does not load the asset. Done when: a table test of at least 40 expressions taken from the live banks, each reading checked by hand, passes in Chromium in CI; test-the-claim and truth-will-set-you-free load it; Project Claude's approval; merged. Then complex-converter and higher-power return to SCREEN-READER's batches. Stop if: a reading needs a choice of wording only Jon can make, or the asset would change what any game shows.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
