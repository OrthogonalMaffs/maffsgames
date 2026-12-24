# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 1 EXIT-CONTROL (next batch); 2 BACK-LINK-CLASS (it frees 14 EXIT-CONTROL pages; only after SITE-NAV-BARE-BACK, home's, has merged); 3 ANALYTICS-FIELDS (only the three waiting games are left); 4 QUESTION-ID-BUILD (the pages left on scripts/question-id-warn.json; overnight lane exception, home's item).
Rules: Small or Medium items only, from this list only. A batch item (EXIT-CONTROL, ANALYTICS-FIELDS, QUESTION-ID-BUILD, AA-COMPACT) is claimed per batch, as EXIT-CONTROL's item says, and claimed slugs are skipped. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## In progress (home)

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

Left on their own width so far (surveyed exceptions, 24 Dec 2026): Given That (its tree-diagram labels are SVG text that scales with the column, `.tree-branch-label` 12px; its short-laptop `#gameScreen` is 1200px, wider than the shared 1100px. Project Claude: no page-level override of the token; when its turn comes the labels stay at 11px or more on the shared column, measured by verify-given-that.py at 1366x768 and 1280x720, normal and Aa); core-maths-paper1 (on the large-screen layer: its "answered 10" screen needs the measure or its own look) and core-maths-paper2c (calculator outside its card; its docked card is not steady on the wide column): both await a ruling in decisions.md.

## SITE-NAV-BARE-BACK: site-nav.js keeps a bare "← Back" link's text (lane: home; tier: Shared; before BACK-LINK-CLASS)

What: Project Claude, 24 Dec 2026 (decisions.md, BACK-LINK-CLASS answer). In schools/assets/site-nav.js `relink()`: always set the hub `href` as now; when the link has no `.back-text` span and its text, trimmed and without a leading "←", is "back" in any case, leave the visible text alone and set `aria-label` to "Back to " + the hub's name; every other link is rewritten exactly as today. Update the file's header comment (point 1). check-site-nav.py gains planted cases: a bare "← Back" and "← BACK" keep their text and get the hub href and aria-label; a "← Back to Games" link and a `.back-text` link are rewritten as today.
Done when: Gate green, Project Claude's approval, merged; no page that has `a.back-link` today changes its text or href from any hub (say so in the PR). Then BACK-LINK-CLASS may be pushed.
Stop if: any existing back-link page's visible label changes; the change needs a Gate file.

## BACK-LINK-CLASS: the 14 pages with an `a.back` link also carry `back-link` (lane: either; tier: Small)

What: Project Claude, 24 Dec 2026 (decisions.md, EXIT-CONTROL-SHELL). differentiation-duel, distinctly-average, factor-race, fraction-equivalence, index-laws, integration-duel, log-laws, modular-battle, percentage-flip, prime-factorisation, quadratic-factoriser, split-it, suvat and trig-worms write their back link as `<a class="back">`, which site-nav.js and stage-exit.js do not see (both read `a.back-link`): so these games miss the hub-return rule and cannot take the exit control. After SITE-NAV-BARE-BACK merges, change each link's class to `back back-link`, nothing else on the page; the page's own `.back` styles stay. Also change canon §7.5.8's sentence "No game's header or back-link markup is edited." to say this PR added the class to these 14 links (named here, so either lane may make that canon edit). Not bracket-factor (its `.back` is an SVG rect) or regression-rumble (withdrawn).
Done when: one PR; check-site, check-site-nav and check-start-back-link green; phone-fit green for the 14; opened from /op/ at 320x568, each header stays on one row (say so in the PR with the figures).
Stop if: a header wraps from a hub at 320 (list the pages in decisions.md and do not redesign the header); a check needs a Gate-file change.

## STAGE-EXIT-MULTI: stage-exit.js's data-game takes a selector list (lane: home; tier: Shared)

What: Project Claude, 24 Dec 2026 (decisions.md, EXIT-CONTROL-SHELL). probability-pioneer (three stage screens) and complex-converter (roulette, triples, sniper) have several in-play screens and no `.hud`; `data-game` names one element. In schools/assets/stage-exit.js: read `data-game` with querySelectorAll; mark every match `.stage-exit-play` (stage-exit.css's `body:has(.stage-exit-play.active)` then shows the button while any is active, unchanged); observe each match (MaffsLock fresh window on becoming active, disarm on leaving); HUD controls go only to the first match that has a `.hud`. A single selector behaves exactly as today. verify-stage-exit.py gains a planted two-screen page (the button shows on each screen, hides on the start screen, leaving from the second screen works). Update the file's header comment.
Done when: Gate green, Project Claude's approval, merged; every existing stage-exit page unchanged in behaviour. Then the two pages join an EXIT-CONTROL batch.
Stop if: an existing stage-exit page's behaviour changes; the change needs stage-exit.css.

## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)

EXIT-CONTROL claim 24 Dec 2026 16:05 (cloud): chart-interrogator, higher-power, maffscards (angle-ace and scale-factor-scaling stay out: check-site-nav fixtures; expected-damage and given-that need their own header design; the unlisted games wait for their rebuilds).

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

Claim first (Jon's lanes collided twice, 24 Dec 2026): before building a batch, push a docs/queue/-only commit adding one line under "## In progress (cloud)" or "(home)": `EXIT-CONTROL claim <date time>: <slugs>`; skip every slug another claim names; remove your line when the batch merges. A claim older than 6 hours with no open PR is void. What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Shared for the check, Small batches for fixes)

What: Jon, 18 Dec 2026, 16:50. Visually impaired students use their own screen readers (VoiceOver, TalkBack, NVDA, JAWS); the site must work with them, not add its own voice. On 18 Dec only 45 of 121 game pages had an aria-live region, so on the rest a screen-reader user hears nothing when an answer is marked.
1. A new check, scripts/check-screen-reader.py (in CI, with a warn-list of pages not yet fixed that only shrinks): each game page has (a) a polite live region that receives the marking feedback ("Correct", "Not quite" and the reason), (b) an accessible name on every button and input, (c) every answer control reachable and usable by keyboard (a real button or input, or role plus tabindex plus Enter/Space handling), (d) KaTeX left on its default output, so MathML is present (no output:'html'). Selftest plants for each.
2. Fix in batches of 5-8 games a Small PR, easiest first, removing each from the warn list. Where games share the shape, fix the shared asset once.
3. canon §7.6 gains the rule with this date.
Limits: no spoken audio added for this; no visual change except focus outlines where missing; the maths is never simplified.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## WELLINGTON-LIST: list "Don't Melt the Wellington", with duxelles explained on the recipe card (lane: home; tier: Shared; Jon's go-ahead given 23 Dec 2026, 20:03)

What: Jon played the unlisted room (#1213) on 23 Dec 2026 (3/3 locks, no wrong settings, no hints) and said, 20:03: "yes please, list and the duxelle explanation if you would". Two parts, one PR:
1. List it: hub card, front-page ★ card in place of The Library Jam, sitemap url, /updates/ line (dated the UK merge day), canon §11.1 State to Live, counts 15. Markup is in the last amendment of docs/handover/contracts/2026-12-21-wellington-room.md (listed versions at 425256f on claude/wellington-room). The room page loses noindex.
2. Mrs Whisk's recipe card (room.js line 49, the card's clue): "DUXELLES:" becomes "DUXELLES (MUSHROOM PASTE):", in her capitals, inside the bold; the lock bank's line (docs/lock-bank-batch14.txt) the same; regenerate the variants if they carry the text. Nothing else in the room's words changes (the slider label "MUSHROOMS FOR THE DUXELLES (g)" stays).
Done when: the room is on the hub, the home page and the sitemap; the card reads as above in every variant; check-canon-rooms and test-escape-rating pass with the room Live; Gate green; Project Claude's "#N approved" (its scheduled review approves at Gate green; wait in the foreground, AWAIT-APPROVAL).
## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
