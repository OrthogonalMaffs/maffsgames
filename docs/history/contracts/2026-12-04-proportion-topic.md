# PROPORTION-TOPIC (contract, verbatim; received 4 Dec 2026)

PROPORTION-TOPIC. Cloud lane B (a second MaffsGames cloud session, Jon 09:11; it runs alongside lane A's KEYPAD-BOXES-PAGES then GRAVITY-RULE). Tier: Medium: merge on green with merge-pr.py (no hold); Project Claude reviews after merge; Jon checks the new questions by playing. Send: as soon as #987 (KEYPAD-BOXES) has merged. Branch from origin/main at or after #987's merge.
From Project Claude; Jon, 4 Dec 2026 08:56 ("a teacher introducing ratios or strengthening it, cannot use this game as practice if they have not done direct proportionality"), 08:58 (accepted Proportion / Mix plus a link to Split It; the link comes from RELATED-GAMES, not this task), 09:02 (Mix keeps the existing boards, Proportion gets its own; ?topic= in the URL: "all of those decisions are sound and sensible") and 09:11 (a second cloud lane for jobs that don't clash).
Recommended: Claude Code, Opus, high effort. One game: a topic picker, 13 new keyed questions, the verifier extended to them, two new boards.

TASK: Give Proportion Blaster a topic choice, Proportion or Mix, at both levels, so a teacher can set proportion-only practice; Mix stays exactly today's game.

ROOT CAUSE: Shown (main e901f9a). startGame() draws 20 at random from the whole level bank (games/proportion-blaster/index.html:276, questions=shuffle([...QUESTIONS[level]]).slice(0,totalQ)), and the bank (QUESTIONS, :160-265) mixes direct and inverse proportion with ratio items and percentage/growth/linear-model items, with no tag to select by. There is no way to ask for proportion alone. Project Claude's count (to be confirmed by you): gcse 50 = 34 proportion, 12 ratio, 4 other (reverse percentage, depreciation, compound growth); alevel 50 = about 37 or 38 proportion, 4 ratio, the rest other (y = ax + b, y = ax^2 + b, percentages, growth). Below the 40-question minimum per selectable set (canon), so new items are needed.

CLASS CHECK: Local. The draw, the bank and the start screen are this page's own code; no shared file holds the cause. Two notes, neither fixed here: (1) the link from this game to Split It belongs to the shared related-games work (contract RELATED-GAMES), so add no hand-written link to Split It; (2) a game reading its own option from the URL is already done ad hoc in games/split-it/index.html:251 (?mode=), games/glorious-gantt and games/test-the-claim; this adds a fourth. Follow the same plain pattern here and add a docs/todo.md row "URL-OPTION-READER" (a shared reader for game options beyond ?level=, like level.js; four games read their own) rather than build it now.

TWO LANES: Lane A is working at the same time (KEYPAD-BOXES-PAGES: games/who-ate-all-the-pies, the-6-ps, canon §7.6.1; then GRAVITY-RULE: force-resolver, curling-friction, moments-master, suvat, canon §0.3, a new Gate check). Lane A carries #987's close-out: you do no close-out. You both write docs/handover/cloud.md and updates/index.html: add your own entry and your own line, never edit or move another's; when merging main in, keep both sides. Whoever merges second must merge origin/main in and let the Gate re-run (merge-pr.py requires it).

EXACT CHANGE:
1. Tag every item in QUESTIONS with a topic field: 'proportion' when its context states a proportional or "varies as" relationship (including the y ∝ x^n percentage-change and multiplier items, and combined variation); 'ratio' for ratio items; 'other' for everything else (percentages, compound growth and depreciation, y = ax + b, y = ax^2 + b). No existing item's ctx, q, ask, correct or d changes. Report the counts per level and tag. STOP IF any item does not fit one tag by this rule (report it, do not guess).
2. Add these 13 items, tagged 'proportion', exactly as written (keys and distractors checked by Project Claude; your verifier must confirm every key). Write the symbols £, ∝, ², ³ and √ as the bank already does (its \u escapes). Place GCSE ones in gcse, A-Level ones in alevel, among the proportion items.
   gcse:
   {ctx:'y is directly proportional to x. When x = 7, y = 21.',q:'y = kx',ask:'Find y when x = 12',correct:'36',d:['26','252','33']}
   {ctx:'The cost C of petrol is proportional to the number of litres L. 20 litres cost £30.',q:'C = kL',ask:'Find the cost of 45 litres',correct:'£67.50',d:['£55','£60','£67']}
   {ctx:'y is directly proportional to x. When x = 4, y = 6.',q:'y = kx',ask:'Find k',correct:'1.5',d:['\\dfrac{2}{3}','24','2']}
   {ctx:'y ∝ x². When x = 3, y = 18.',q:'y = kx^2',ask:'Find y when x = 6',correct:'72',d:['36','216','24']}
   {ctx:'y ∝ x². When x = 4, y = 32.',q:'y = kx^2',ask:'Find x when y = 98 (x > 0)',correct:'7',d:['49','12.25','14']}
   {ctx:'y is inversely proportional to x. When x = 4, y = 9.',q:'y = \\dfrac{k}{x}',ask:'Find y when x = 6',correct:'6',d:['13.5','11','54']}
   {ctx:'It takes 6 workers 10 days to build a wall. The time t is inversely proportional to the number of workers w.',q:'t = \\dfrac{k}{w}',ask:'How many days for 4 workers?',correct:'15',d:['\\dfrac{20}{3}','8','60']}
   {ctx:'y ∝ 1/x². When x = 3, y = 4.',q:'y = \\dfrac{k}{x^2}',ask:'Find y when x = 6',correct:'1',d:['2','16','8']}
   alevel:
   {ctx:'y ∝ x³. When x = 3, y = 54.',q:'y = kx^3',ask:'Find y when x = 4',correct:'128',d:['72','96','64']}
   {ctx:'y ∝ 1/√x. When x = 4, y = 6.',q:'y = \\dfrac{k}{\\sqrt{x}}',ask:'Find y when x = 36',correct:'2',d:['\\dfrac{2}{3}','18','12']}
   {ctx:'The intensity I of light is inversely proportional to the square of the distance d. At 2 m, I = 45.',q:'I = \\dfrac{k}{d^2}',ask:'Find I at 3 m',correct:'20',d:['30','101.25','180']}
   {ctx:'y ∝ x². If x decreases by 20%, what happens to y?',q:'',ask:'Percentage change in y',correct:'-36\\%',d:['-20\\%','-40\\%','-4\\%']}
   {ctx:'p varies directly as q and inversely as √r. When q = 6, r = 9, p = 4.',q:'p = \\dfrac{kq}{\\sqrt{r}}',ask:'Find p when q = 10, r = 25',correct:'4',d:['\\dfrac{20}{3}','\\dfrac{12}{5}','2']}
   Every selectable set must then hold at least 40 items: gcse proportion, alevel proportion (and Mix, the whole level bank, as now). STOP IF either proportion set is under 40.
3. Start screen: under the level buttons (:116-119), a second row of two buttons in the same style, "Proportion" and "Mix", Mix selected by default, keyboard reachable, the selected one shown by more than colour (as the level buttons). Under them, the description (:120-123) rewritten to stay true, e.g. GCSE: y ∝ x, y ∝ x², y ∝ 1/x: find k, find missing values; A-Level: adds y ∝ √x, y ∝ x³, combined proportion, forming equations; "Mix adds sharing in a ratio and percentage change." Keep the page's existing look (grandfathered; no theme migration).
4. Draw: Mix draws from the whole level bank exactly as now (:276). Proportion draws 20 from that level's 'proportion' items only. Same round length (totalQ 20), scoring, streak and end screen.
5. URL: ?topic=proportion or ?topic=mix selects the topic, read the same plain way Split It reads ?mode= (games/split-it/index.html:251); any other value or none means Mix. ?level= keeps working through MaffsLevel (:273) and combines with ?topic=.
6. Boards: Mix submits to the boards it uses now (level keys 'gcse' and 'alevel', :323), so no existing score moves. Proportion submits to new keys 'gcse-proportion' and 'alevel-proportion'. Add both to the leaderboards hub (leaderboards/index.html:237) with readable names (GCSE Proportion, A-Level Proportion; follow how the hub names other keyed boards). The database rule (firebase/database.rules.json:10) already accepts such names: no Firebase change, no deploy.
7. Analytics: unchanged (game_started and the rest send exactly what they send now).
8. scripts/verify-proportion-blaster.py: TARGETS and PINNED for the 13 new items (each key recomputed from its own stem); the topic tag checked against the rule in step 1 for every item; in Chromium, one Proportion round per level shows only 'proportion' items, one Mix round can show the others, ?topic=proportion and ?topic=mix each select their topic, a bad value gives Mix, and each topic submits to its board key (stub the leaderboard). New plants, each caught: a new item mis-keyed, a ratio item tagged 'proportion', Proportion drawing a ratio item, Proportion submitting to the Mix board. Keep the existing plants.
9. docs/todo.md: the URL-OPTION-READER row (see CLASS CHECK); /updates/: one line under December 2026, e.g. "Proportion Blaster: choose Proportion only, or Mix with ratio and percentages."; roster row 42 (.claude/rules/game-roster.md) summary updated to the new counts and the topic choice, cell count per the roster's own rule.
10. docs/handover/cloud.md: your own entry; merge on green with merge-pr.py (merge origin/main in first if main has gained checks).

DO NOT TOUCH: any existing item's text, key or distractors; Split It; any link to Split It or another game (RELATED-GAMES does that); the page's theme and look beyond the new buttons and description; analytics events; firebase/ rules or anything needing a deploy; level.js, firebase-leaderboard.js and every other shared asset (if the hub cannot name the new boards without a shared-file change, stop); Gate registration lines and timings files; canon; lane A's files (games/who-ate-all-the-pies, the-6-ps, games/force-resolver, games/curling-friction, games/moments-master, games/suvat and their verifiers); other entries in cloud.md; other games.

SUCCESS CONDITION: Proportion Blaster's start screen offers Proportion and Mix at GCSE and A-Level; Proportion rounds contain only proportion questions, from sets of 40 or more; Mix is unchanged and keeps its boards and scores; ?topic= selects the topic; the 13 new items are in, each key recomputed by the verifier; the verifier passes with every plant caught; the hub shows the two new boards; todo row, /updates/ line and roster row written; merged on green; your cloud.md entry written.

STOP IF: #987 has not merged when you start; any item fits no tag or two tags by step 1's rule; either proportion set is under 40 after step 2; the verifier computes a different key for any of the 13 new items (report the item and both values, change nothing); the hub or leaderboard needs a shared-file change to show the new boards; a merge of main brings a conflict that needs more than keeping both sides.

## Ruling 1 (Jon, 4 Dec 2026, 10:15, in the implementing session)

The STOP IF "the hub or leaderboard needs a shared-file change to show the new boards" was met: the hub and the ticker name a board key only through `LEVEL_NAMES` in `schools/assets/firebase-leaderboard.js` (`levelLabel()`), and `scripts/check-leaderboard-coverage.js` fails any submitted key it cannot name. The implementer stopped and asked:

> May I add two label lines there ('GCSE · Proportion', 'A-Level · Proportion'), please?

Jon's answer: "Yes, lane exception (Recommended)": exactly two entries in `LEVEL_NAMES`, with a comment citing the exception; nothing else in that file changes.
