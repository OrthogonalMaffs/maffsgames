# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 0 LMAF-PHONE (added 22 Dec, Jon's phone, 15:58); 1 PERCENTAGE-FLIP-ART; 2 AA-PHONE-FOLD-ADOPT (next batch of 3-5 games); 3 EXIT-CONTROL (next batch); 4 ANALYTICS-FIELDS (next batch); 5 EMAIL-ANSWERS-SPLIT; 6 TEST-ASSETS-LOCAL; 7 QUESTION-ID-BUILD (the pages left on scripts/question-id-warn.json; overnight lane exception, home's item).
Rules: Small or Medium items only, from this list only. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.

## VOICE-INSTRUCTION: record Lend Me a Fiver's instruction line in the teacher's voice (lane: home; tier: Small; next home item when Jon is at his PC, todo 3.22)

What: Jon, 21 Dec 2026: the instruction "Push the beads, then press the tick." must be in the recorded voice, not the device voice. Do todo 3.22 as written: generate it as a teacher-mood line with tools/voice/generate.py, add it to the generator's strings, drop the exemption in verify-lend-me-a-fiver.py's check_lines. Jon signs in to Google for the tool and signs out after (the sign-out command as last time). One line, so the spend is pennies.

## UPDATES-DATE: an /updates/ line carries the date its PR merges (lane: home, owns AGENTS.md; tier: Small; next)

What: Jon, 21 Dec 2026, 17:12 ("both please"). Three PRs written on 20 Dec merged after midnight (#1197, #1198, #1200), so their /updates/ lines said 20 Dec and today's changes looked like yesterday's; Project Claude corrected the three dates by hand. Add one AGENTS.md rule (at most 300 bytes; reason and history in canon §12): "Before merge-pr.py, the merging agent sets the PR's /updates/ line to the UK date of the merge, keeping its month section right." If a small, local check can catch a line dated before the PR's own first commit, add it to check-updates-months.py with a planted fault; if not, say so in the PR. Done when: the rule is in, check-context-size.py passes, merged.

## NUDGE-PHONE: Lend Me a Fiver's nudge never comes on Jon's phone (lane: cloud; tier: Shared, speak.js; after LMAF-PHONE)

What: Jon, 22 Dec 2026, 16:07, Android phone, Chrome: "the nudge didn't happen on the phone" (it works on desktop: #1199). The nudge is armed with MaffsSpeak.whenQuiet(5000, ...), which waits for speaking() to be false for 5 s in a row. speaking() (schools/assets/speak.js:160-164) is true while `playing` or `pending` or the browser's own speechSynthesis.speaking/pending is true. Two likely ways it never goes false on a phone: Chrome on Android is known to leave speechSynthesis.speaking true after speech has ended, and a recording whose `ended` event does not fire leaves `playing` true; either keeps whenQuiet waiting for ever (the fail-safe Project Claude approved in #1199, now hiding the feature).
Root cause class: shared code (speak.js) trusting state it does not own. Fix there: speaking() reports only MaffsSpeak's own work: `playing` is cleared on ended, pause, error, and by a timer of the clip's duration plus 1 s; the device voice counts only for MaffsSpeak's own utterance in flight, cleared on end or error or after a cap (text length based, at most 15 s), never the global synth.speaking. Add `?voice-debug` (no data sent or stored): a small on-screen line showing speaking(), playing, pending and the device-voice flag, so Jon can see on his phone which one sticks if it happens again.
Done when: the verifier plants (a) a synth.speaking stuck true and (b) a recording that never fires ended, and the nudge still comes 5 s after the line's real end in both; the #1199 checks still pass (no nudge while speaking, none during a tap); Gate green; Project Claude's "#N approved"; Jon hears the nudge on his phone.

## PLOT-SHAPE: a graph's grid squares are square and the graph fits the screen without scrolling (lane: home, owns plot.js; tier: Shared; after UPDATES-DATE)

What: Jon, 22 Dec 2026, 15:31, playing Maffs It, Then Plot It, Bruv (unlisted): "we need to scroll on a big screen? ... even full screen it still needs to scroll" (stage 1, y = 2x − 5, x −3 to 3, the graph box scrolled both ways at 1235x677 and at full screen).
Root cause: schools/assets/plot.js draws every graph in one fixed landscape picture (viewBox 480x340, plot box 364x280, plot.js:86-87) and maps x and y separately to fill it. A tall window therefore gets stretched squares (Jon's screenshot: 52 px across by 22 px high), and the game's 22 px floor (games/maffs-it-then-plot-it-bruv/index.html:288-301, MIN_PX applied to the shorter scale) scales the whole landscape picture up until the tall axis reaches 22 px, so the picture overflows both ways.
Class check: shared infrastructure. Every MaffsPlot caller works round the fixed shape: Y So Steep widens its window to the box's ratio (RATIO, games/y-so-steep/index.html:478) so its squares stay square (it must: perpendicular lines only look perpendicular on square squares); d by dx? Why? does not need squares. Fix it in plot.js, not per game.
Change: (1) plot.js gains an opt-in `square: true` option: the picture's viewBox is shaped from the window so one unit is the same length on both axes (a tall window gives a tall picture), labels and margins kept; without the option nothing changes, so Y So Steep and d by dx draw exactly as now (their verifiers and screenshots prove it). (2) Maffs It, Then Plot It uses it, and sizes the picture to the space it has: the largest square size that fits the graph column's width and the viewport height left under the HUD, so it never scrolls on a laptop or desktop; the 22 px floor applies only on a touch screen (pointer: coarse), where a scroll is still allowed. (3a) Jon, 22 Dec 2026, 15:48, phone in Aa (about 390 px wide): the table of values does not fit. Of x from -3 to 3, the column for 3 is cut off at the right edge, its y box half shown, with no sign that the table scrolls (.vt-wrap overflow-x:auto, cells min-width 44 px, Aa's wider letters). Fix: where the table would not fit its column (measure, not a fixed width), it wraps into two tables stacked one above the other (x -3 to 0, then x 1 to 3), each still a row of x over a row of y, every box still a 44 px keypad target; never a hidden scroll; the same for the marked copy of the table shown in the feedback after Check (Jon's second screenshot, 15:48: its x = 3 column cut off too, a thin scrollbar under it the only sign). Add 390x844 and 360x780 in Aa to the check in Done when (every item of all four stages: no table cell cut off or out of view sideways). (3b) Jon's phone run, 15:49 (y = x + 1, x -3 to 3): the read-off question asked y when x = 4, the window's own edge, so its marker is half cut off and the dashed guide runs along the border; the y-axis label is clipped by the box's top edge; and "Scroll the graph to reach all of it" shows although nothing scrolls. Fix: the window holds every point a step uses (table and read-off) with at least one grid unit beyond it; axis labels sit inside the box; the scroll line shows only when the box actually scrolls. The check in Done when covers all three over every item. (3) The game's windows: no more than one grid unit of margin beyond the table's x and y values (y = 2x − 5 for x −3 to 3 is y −11 to 1, so a y window of −12 to 2, not −14 to 4).
Done when: at 1280x720, 1366x768, 1920x1080 and a half-width 960x1040 window, every item of all four stages draws with no scrollbar and square squares (a check measures the drawn square's width against its height, and the figure's scroll size against its box, over every item in the bank); on 390x844 a square is never under 22 px; Y So Steep's and d by dx's verifiers pass unchanged; Gate green; Project Claude's "#N approved". No /updates/ line (the game is unlisted).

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

## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)

## LMAF-PHONE: Lend Me a Fiver's phone layout (lane: cloud; tier: Small; first on OVERNIGHT if not taken by day)

What: Jon, 22 Dec 2026, 15:58, on his phone (about 390x844, normal text): "Some issues immediately." From his two screenshots: (1) start screen: the word "Reception" is wider than its level card and spills over both edges; the three level cards are tall with empty space under the label; (2) in play (Reception, how many are hiding): the six answer tiles wrap as 0-4 on one row and 5 alone below, and the 5 sits over the top edge of the wooden panel; (3) the question box covers the Rekencorn's head (only the body shows below it); (4) a large empty gap between the Rekencorn and the rekenrek pushes the tiles down. Also worth a look while there: stage R1 is named "Show me", the same words as the teacher's Show me button.
Fix in the game page (not rekenrek.js or speak.js, which are shared; if a shared change is needed, write decisions.md): level-card labels fit their card at 320 px and up (size or wrap the word, never overflow), cards no taller than their content; answer tiles in rows of equal count (0-5 as 3 + 3 or one row of 6, 0-10 likewise), never one tile alone, never over the panel; the Rekencorn fully visible, beside or above the question box, never under it; the gaps closed so tiles and the speaker button sit above the fold at 390x844. (5) Jon, 16:01, "how many are hiding" (R2, and Year 1's y1s3, the same kind): on the reveal the cover lifts and the whole group shows as one (Here are 3: 3 beads), while the voice says "That's 2.", so the picture shows 3 as the right answer is praised. Fix (picture only, no new speech, so no recording needed): when the cover lifts, the beads that were under it are marked (a bright ring, kept until Next) and the bead or beads that were always visible stay plain, so the 2 that were hiding are what the child sees. The verifier checks, for every hidden item, that exactly h beads are marked and they are the covered ones. Rename stage R1 "Make the number" (Jon agreed, 22 Dec 16:07): the stage label only; the spoken question "Show me n." stays.
Done when: a check over every stage of all three levels at 320x568, 360x780, 390x844 and 768x1024, in normal text and Aa, fails if any two of these overlap (question box, Rekencorn, rekenrek, tiles, panel, speaker, Show me) or any text runs outside its box, with a plant for each; Gate green; Jon's screenshots' faults gone in the PR's own screenshots at 390x844. No /updates/ line (unlisted).

## AA-PHONE-FOLD-ADOPT: the 30 games failing Aa on a phone adopt fold.css's Aa phone component (lane: cloud; tier: Medium)

What: canon §7.6.1 and docs/history/contracts/2026-12-10-aa-phone-fold.md: fold.css has an opt-in component (`maffs-fb-pic`, `maffs-spare` in `maffs-fb-open`, `maffs-fb-more`) that folds feedback away in Aa on a phone; It's Just Base 60, Bruv is its first adopter and the pattern. Adopt it in the 30 games on scripts/phone-fit-state.json known-failures "aa", Year 6, KS3 and GCSE games first (think-of-a-number, negative-number-line, better-value, terrible-advice, spot-the-muppet, wrong-on-the-internet, maths-court, equation-builder, word-problem-decoder, circle-theorem-spotter, quadratic-factoriser, probability-paradox, ...), 3-5 games a PR, one game a commit.
Each game: add the classes to its own feedback picture, spare options and secondary working; never hide the reason line or the answer; remove the game's Aa known-failure entries that now pass (lists only shrink); where an entry still fails, keep it with its new, lower figure from CI and say why in the PR.
Clash rule: a game still on NOT_YET in scripts/check-theme.py gets this in the same PR as its new look (NEW-LOOK-REST), not separately. fold.css itself is shared: if a game needs a change to it, write decisions.md and skip that game.
Done when: the "aa" known-failures list is empty or each remaining entry is explained in decisions.md.

## TEST-ASSETS-LOCAL: the checks load KaTeX and the fonts from pinned copies in the repo, kept current by a check (lane: cloud, Gate files; tier: Medium; after AA-PHONE-FOLD-ADOPT)

What: Jon, 21 Dec 2026, 19:38 ("yes queue the load from repo, although we need to ensure that file is kept current"). Follows #1210: Tier 3's ERR_CONNECTION_CLOSED came from an outside file, and Just Pythag It's width fault showed only when the fonts arrived late. Checks that fetch KaTeX and Google Fonts from the internet fail on wobbles we do not control and hide timing faults by chance.
- Copies for the checks only, never served to users: the live pages keep loading KaTeX from jsdelivr and the fonts from Google, unchanged. Put the copies in one folder outside the site (for example tests/vendor/), with a manifest listing each file's source URL, version and SHA-256.
- KaTeX: every page loads katex@0.16.9 (341 references today). Vendor that exact version from npm (katex@0.16.9: katex.min.css, katex.min.js, auto-render, the fonts folder). In every browser check (Tier 1, Tier 3, phone fit, the verifiers' shared page helper), route requests to cdn.jsdelivr.net/npm/katex@<v>/ to the copy (Playwright page.route), in the one shared helper, not per script.
- Fonts: Outfit and JetBrains Mono, every weight any page asks for (today 400 to 800 Outfit, 400 to 700 JetBrains Mono; 5 different css2 URLs). Route fonts.googleapis.com/css2 to a local stylesheet built from the copies, and fonts.gstatic.com to the files. Take the files from Google itself if the lane can reach it; otherwise from the @fontsource packages on npm (the same upstream fonts), saying which in the PR.
- Kept current (Jon's condition), three ways: (1) a check fails if any page references a KaTeX version that is not the vendored one, or more than one version, so a KaTeX upgrade must update the copy in the same PR; (2) a check fails if any page asks Google for a family or weight the copy does not hold, naming it; (3) the nightly full run fetches the live KaTeX and Google files named in the manifest and compares hashes; on a difference it fails naming the file and the one command that refreshes it (a script, scripts/vendor-test-assets.py, which rewrites the copies and the manifest). Upstream unreachable in the nightly is a WARN, not a failure.
- With the copies in place, an outside request a page still makes is reported by URL; Tier 3's WARN from #1210 stays for anything else external.
Done when: the browser checks make no request to jsdelivr, googleapis or gstatic for KaTeX or the fonts (a check counts them); the three keep-current checks each have a plant they catch (a page with katex@0.16.8; a page asking for Outfit 900; a manifest hash altered); Gate and main green; the PR says how much the copies add to the repo. Limits: Gate files and the new folder only; no change to any page the public sees.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## EMAIL-ANSWERS-SPLIT: the daily email's "Questions answered" matches the Dashboard (lane: either; tier: Small)

What: Jon, 18 Dec 2026, 11:42-11:43. The daily email (docs/apps-script-endpoint.js, the OVERVIEW block, "Questions answered: " + answers.length, about line 421) counts every question_answered row, escape-room tries and Trig Wars shots included; the Dashboard's Daily Activity counts only question and puzzle games (rptCountsAnswers, line 165). Jon saw the two disagree on an escape-room-heavy day.
Change: in the email, "Questions answered" counts only rows whose kind passes rptCountsAnswers (the same rptKind lookup the Dashboard uses; no slug list), and two new lines follow it: "Escape-room attempts: N" (kind room) and, only when non-zero, "Trig Wars shots: N" (kind shot, by kind, not by slug). Nothing else in the email or the Dashboard changes.
Done when: on the same day's rows, the email's "Questions answered" equals the Dashboard's Daily Activity figure for that date; a test or the script's own self-check (whichever the file already uses) covers the three counts; the PR says that Jon must redeploy the Apps Script for it to take effect (he already owes a redeploy for the answer counts, so one redeploy covers both).
Limits: no new data collected; no change to doPost or the sheet's columns.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Shared for the check, Small batches for fixes)

What: Jon, 18 Dec 2026, 16:50. Visually impaired students use their own screen readers (VoiceOver, TalkBack, NVDA, JAWS); the site must work with them, not add its own voice. On 18 Dec only 45 of 121 game pages had an aria-live region, so on the rest a screen-reader user hears nothing when an answer is marked.
1. A new check, scripts/check-screen-reader.py (in CI, with a warn-list of pages not yet fixed that only shrinks): each game page has (a) a polite live region that receives the marking feedback ("Correct", "Not quite" and the reason), (b) an accessible name on every button and input, (c) every answer control reachable and usable by keyboard (a real button or input, or role plus tabindex plus Enter/Space handling), (d) KaTeX left on its default output, so MathML is present (no output:'html'). Selftest plants for each.
2. Fix in batches of 5-8 games a Small PR, easiest first, removing each from the warn list. Where games share the shape, fix the shared asset once.
3. canon §7.6 gains the rule with this date.
Limits: no spoken audio added for this; no visual change except focus outlines where missing; the maths is never simplified.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## WELLINGTON-ROOM: build and release the escape room "Don't Melt the Wellington" (lane: home; tier: Shared; after CALC-SKILLS part 1)

What: Jon approved the draft, 21 Dec 2026, 16:38 ("yes I'm happy with that"), and the three pictures (16:14-16:29). A new ★ room for grade 1-3 and resit students: no antagonist; the students look after an anxious teacher. The contract below is complete; the approved text inside it is the source.

```
WELLINGTON-ROOM. Home lane, Shared tier (hub, front page, sitemap, canon §11.1): one PR, stopping at Gate green for Project Claude's review in decisions.md, then Jon plays it before merge. From Project Claude, 21 Dec 2026; Jon approved 16:38.

START
Save this contract verbatim as docs/handover/contracts/2026-12-21-wellington-room.md in the first commit. Read canon §11, docs/escape-room-voice-rewrite.md (§2, §4, §6) and escape-rooms/christmas-tree-fiasco/room.js (the pattern) and docs/lock-bank-batch13.txt first.

LANE EXCEPTION, THIS CONTRACT ONLY: you may add escape-rooms/dont-melt-the-wellington/ and docs/lock-bank-batch14.txt, and edit escape-rooms/index.html (one card), the front-page escape-room band and its room count in index.html, sitemap.xml (one url), escape-rooms/variants.json, scripts/gen-escape-variants.py and scripts/escape_set_checks.py (this room's three locks only), docs/art/ (three pictures), canon §11.1 (one row), /updates/ (one line) and any other room count the checks name.

TASK
Build and release a new escape room, "Don't Melt the Wellington" (slug dont-melt-the-wellington), exactly as written in the approved draft below, its number libraries generated and checked like every other room.

ROOT CAUSE
New content (Jon, 21 Dec 2026): a Food Technology room at grades 1-3, for the core audience. Jon approved the draft below (prose, objects, locks, hints, misconceptions, worked solutions, generator rules, alt text). The draft is the source: do not rewrite its prose.

CLASS CHECK
Not a bug class: a new room on the existing engine, room.js pattern and generator, with no engine change. `misses` per variant already exists (COMPASS-ROSE). Every number comes from gen-escape-variants.py through escape_set_checks.py (canon §11.3), never typed into prose.

EXACT CHANGE
1. escape-rooms/dont-melt-the-wellington/room.js on the Christmas Tree Fiasco pattern: title "Don't Melt the Wellington", level 'gcse', minutes 15, penalty 45, art 'dont-melt-the-wellington'; hook, brief, stakes, win and wrongLines from the draft; the 8 objects with the draft's ids, names, where, clues (tokens as written) and the two blanks' flavour; three locks, mu (slider 0-1000 step 5, unit g), tp (keypad maxDigits 3) and tm (dial 0-120 step 5, unit minutes), each grade 3, with brief, instrument label, missTitle, missSays, misses where the draft gives them, three hints, solve and onOpen from the draft. sceneAlt, failAlt and winAlt from the draft. No lock sets missArt (the fail picture shows the time-out).
2. docs/lock-bank-batch14.txt: the three locks in batch 13's format (ID, LEVEL, TOPIC, INSTRUMENT, CONTEXT, CLUE, ANSWER, AHA, MISCONCEPTION, SOLVE, TIME, VERIFY, NOTE), Set A's numbers, NOTE = the draft's rules.
3. Number libraries: the three locks in gen-escape-variants.py and escape_set_checks.py with the draft's rules and derived tokens (mu.each; tp.mult; tm.g, tm.lots, tm.meat). Fixed clue figures 32 (tp) and 500 (tm) count for the VALID rules. At most 10 sets a lock; at least 20 VALID draws.
4. index.html and teacher.html for the room on the existing pattern (teacher page noindex). Premise copy (room meta, hub card, front-page card): "Mrs Whisk is the best baker you know, until a judge is watching. Get the school's new oven working in time for her showstopper." Cards carry data-stars from the derived rating (★). Sitemap url. Canon §11.1 row: Don't Melt the Wellington | dont-melt-the-wellington | GCSE | — (no antagonist; Mrs Whisk, Food Technology, has performance anxiety and the students look after her; the clock is the bake) | Live (date; ★).
5. /updates/ line: "New escape room: Don't Melt the Wellington. Mrs Whisk has made the final of the National Staffroom Bake-Off, and the school's new oven came with its manual in Mongolian. Scaling a recipe, Celsius to Fahrenheit and cooking times, against the clock."
6. Art: take docs/art/dont-melt-the-wellington-{scene,fail,win}.webp from branch origin/art/dont-melt-the-wellington (already through strip-gen-watermark.py --frame 1600x873; tip fdcf909) with git checkout origin/art/dont-melt-the-wellington -- docs/art/dont-melt-the-wellington-*.webp. Check each for lettering or people (none). Leave the art branch for Jon.

DO NOT TOUCH
escape-rooms/assets/ (engine, teacher.js, rating.js, css); every other room and its variants; tools/pack-generator/ (a pack is a later item); the draft's wording (report anything that does not fit a slot instead of rewording it); analytics; docs/handover/cloud.md.

SUCCESS CONDITION
check-escape-rooms.py passes with the room (its VALID count printed); test-escape-dial.py, test-escape-keypad.py, test-escape-setcodes.py and test-escape-rating.py pass; the room plays end to end at 390x844 and desktop with no sideways scroll; rating ★ Warm-up everywhere; Gate green; Project Claude's "#N approved" in decisions.md, then a decisions.md line with the PR's preview link for Jon to play, and merge on his word; home.md records the state with a Record line.

STOP IF
Fewer than 20 VALID draws under the draft's rules (report the count and the rule that binds); any lock's rules give fewer than 4 sets; a misconception equals its answer; the slider cannot reach every answer at step 5; any draft text needs a slot the engine lacks; a picture shows lettering or people; main moves and the branch conflicts (report; do not merge main in).

==================== THE APPROVED DRAFT (v1, Jon, 21 Dec 2026, 16:38) ====================
Numbers shown are Set A; the generator makes the rest. HTML entities as in other rooms' prose.

OPENING
Hook: Mrs Whisk is the best baker any of you have ever met. Her rough puff once made a Year 11 go quiet for a whole lesson. She can tell a cake is done by listening to it. And she has made the final of the National Staffroom Bake-Off, the only teacher in the county who did.<br><br>Here is the thing nobody outside this room knows. Put Mrs Whisk in front of a judge and her hands start to shake. In class she is a genius. In a competition she forgets her own name.
Brief: Twenty to four, after school. The final is being judged here, in the food room, and her Year 10 group have stayed behind to cheer her on. The showstopper is a beef wellington, and it has to go in the oven in fifteen minutes or it will not be ready when the judges sit down.<br><br>The oven is the problem. It is an Oven 3000, top of the range, donated last week by a local tech firm, Robo Tech For Quisine. Its manual came in Mongolian, so nobody has set it up right. Its scale still has the recipe for the wrong number of people, its panel only takes Fahrenheit, and its timer has never been set at all.<br><br>Mrs Whisk could make this dish in her sleep. She cannot make it with the judges on their way and an oven she does not understand. That&rsquo;s where you come in.
Stakes (time-out): At five to four the organiser puts her head round the door. The bake cannot finish in time, so Mrs Whisk is moving to the home round: she will bake it in her own kitchen on Saturday and send in a photo. She will probably still win. But you will not be there to see it.<br><br>She thanks you for staying anyway, and she means it.
Win: The wellington comes out at exactly the right moment: deep gold, the lattice crisp. Mrs Whisk cuts the first slice and it is pink all the way through, edge to edge. The judges go very quiet, the way judges only do when something is the best thing they have tasted all year. Nobody will announce it until Friday. Nobody needs to. It is by far the best dish in the country.<br><br>Before she says a word to the judges, Mrs Whisk turns round to you. &ldquo;I couldn&rsquo;t have done that without you,&rdquo; she says.<br><br>She could. Just not today. That&rsquo;s the point.

WRONG-ENTRY LINES (the last repeats)
1 head: The Oven 3000 will not take it. | body: From deep inside it comes a long, low Mongolian throat-sing. Mrs Whisk grips the worktop. &ldquo;It&rsquo;s fine. It does that. I think it does that.&rdquo;
2 head: The setting slides back. | body: Two notes at once now. Mrs Whisk starts reading her own recipe card as if it might have changed since lunch. Somebody hands her a tea towel, just to give her something to hold.
3 head: The panel blinks and resets. | body: She whispers the method to herself, word perfect. She has made this a hundred times. She knows it. It is the oven that doesn&rsquo;t.
4 head: Back where it started. | body: The oven holds its note. Mrs Whisk holds her breath. Somebody tells her it&rsquo;s going to be fine, and she nods as if she believes it.

OBJECTS (8: six clues, two blanks) — id | name | where | clue or flavour | lock
1 recipe-card | Mrs Whisk's recipe card | Propped against the rolling pin | In her neat capitals. BEEF WELLINGTON. SERVES {{mu.a}}. DUXELLES: MUSHROOMS {{mu.M}} g. Underneath: Chop them FINE. | mu
2 entry-form | Bake-Off entry form | Clipped to the clipboard by the door | SHOWSTOPPER. Must serve the judging panel: {{mu.b}} portions. No more, no less. Waste is marked down. | mu
3 sticky-note | Mrs Whisk's sticky note | On the oven door | OVEN: {{tp.C}} &deg;C. NOT A DEGREE MORE. Underlined three times. | tp
4 manual | The Oven 3000 manual | In the drawer under the hob | Forty pages of Mongolian. The only line anybody can read is the one with no words in it: F = 1.8 &times; C + 32. | tp
5 butcher-label | The butcher's label | On the paper round the beef | BEEF FILLET, CENTRE CUT. {{tm.W}} kg. Hand-trimmed. | tm
6 method-card | Back of the recipe card | Same card, other side | THE BAKE. {{tm.r}} minutes per 500 g of beef, then {{tm.f}} minutes more for the pastry to colour. DO NOT OPEN THE DOOR. | tm
7 boot | A green wellington boot | On the oven's middle shelf | (blank) Nobody knows whose it is or how it got in there. &ldquo;Don&rsquo;t let me forget that&rsquo;s in there,&rdquo; says Mrs Whisk.
8 plaque | Donor's plaque | Screwed to the side of the oven | (blank) DONATED WITH PRIDE BY ROBO TECH FOR QUISINE. THE FUTURE OF COOKING. Underneath, someone has written RTFQ in pencil and underlined it.
(name and where are escaped by the engine: write them with real apostrophes, not entities.)

LOCK mu — The scale (slider 0-1000 step 5, unit g) · grade 3
Brief: The Oven 3000&rsquo;s scale is still loaded with the recipe for the wrong number of people. First job: set it to the weight of mushrooms for the judging panel. Too few and the duxelles runs out. Too many and the pastry splits.
Label: MUSHROOMS FOR THE DUXELLES (g)
Set A: serves 4 with 300 g; panel of 6. 300 ÷ 4 = 75 g a portion; 75 × 6 = 450 g. Miss 200.
missTitle: That&rsquo;s the recipe scaled the wrong way.
missSays: {{mu.M}} &times; {{mu.a}} &divide; {{mu.b}} = {{mu.miss}} makes it smaller. More people need more mushrooms, not fewer.
Hints: 1. Work out how much one portion needs first. 2. One portion is {{mu.M}} &divide; {{mu.a}}. 3. Then multiply by the number of portions the panel needs.
Solve: {{mu.M}} &divide; {{mu.a}} = {{mu.each}} g a portion. {{mu.each}} &times; {{mu.b}} = <b>{{mu.answer}} g</b>.
onOpen: The scale settles. You read the number out, and Mrs Whisk weighs the mushrooms again herself, just to be sure. Same number. She lets out a breath she has been holding since lunchtime.
Rules: a in {2, 4, 6, 8}; b in {3, 5, 6, 9, 10, 12}, b ≠ a, neither b/a nor a/b whole; M 120 to 600; each = M/a whole; answer = M×b/a whole, a multiple of 5, 100 to 950, not 500; miss = M×a/b whole, a multiple of 5, not the answer.

LOCK tp — The panel (keypad, maxDigits 3) · grade 3
Brief: The recipe says Celsius. The Oven 3000 only takes Fahrenheit. Key in the temperature Mrs Whisk needs, in a unit she has never used.
Label: OVEN TEMPERATURE (&deg;F)
Set A: 200 °C. 1.8 × 200 = 360; 360 + 32 = 392 °F. Miss 360. Second miss 430.
missTitle: That&rsquo;s missing the + 32.
missSays: 1.8 &times; {{tp.C}} = {{tp.mult}} is only half the formula. Fahrenheit starts in a different place, so you add 32 as well.
misses: [{ value: 2C + 30, title: "That&rsquo;s the rough rule, not the formula.", says: "Double it and add 30 gets you close in a hurry. Close is not good enough for Mrs Whisk&rsquo;s pastry: use the formula." }]
Hints: 1. The manual has the formula. C is the Celsius temperature. 2. Multiply first, then add: 1.8 &times; {{tp.C}}, then + 32. 3. 1.8 &times; {{tp.C}} = {{tp.mult}}.
Solve: 1.8 &times; {{tp.C}} = {{tp.mult}}. {{tp.mult}} + 32 = <b>{{tp.answer}} &deg;F</b>.
onOpen: The panel glows a calm blue and the oven starts to pre-heat, humming something low and oddly soothing. &ldquo;Is it&hellip; singing?&rdquo; says Mrs Whisk. Yes. Nobody knows why. She laughs for the first time today.
Rules: C in {160, 170, 180, 190, 200, 210, 220}; mult = 1.8C; answer = 1.8C + 32; miss = 1.8C; misses 2C + 30. Fixed clue figure 32 counts for the VALID rules.

LOCK tm — The timer (dial 0-120 step 5, unit minutes) · grade 3
Brief: Last job. The Oven 3000&rsquo;s timer opens the door when it runs out, whether the wellington is ready or not. Set it to exactly how long this beef needs. Short and it&rsquo;s raw in the middle. Long and there&rsquo;s nothing pink left to cut.
Label: BAKING TIME (minutes)
Set A: 1.5 kg, 15 minutes per 500 g, plus 10. 1500 g = 3 lots of 500 g; 3 × 15 = 45; 45 + 10 = 55 minutes. Miss 45.
missTitle: That&rsquo;s forgotten the pastry.
missSays: {{tm.lots}} &times; {{tm.r}} = {{tm.meat}} cooks the beef. The pastry needs its {{tm.f}} minutes on top.
misses (only in sets where W×r + f is whole and a multiple of 5): [{ value: W×r + f, title: "That&rsquo;s per kilogram, not per 500 g.", says: "The card says per 500 g. A kilogram is two lots of 500 g, so count the 500s." }]
Hints: 1. Change the weight into grams. 2. Count how many lots of 500 g that is. 3. Each lot takes {{tm.r}} minutes, then add the {{tm.f}} minutes for the pastry.
Solve: {{tm.W}} kg = {{tm.g}} g = {{tm.lots}} lots of 500 g. {{tm.lots}} &times; {{tm.r}} = {{tm.meat}}. {{tm.meat}} + {{tm.f}} = <b>{{tm.answer}} minutes</b>.
onOpen: The timer locks in. Somebody lifts the wellington boot out of the oven and puts it on the floor. Mrs Whisk picks up the tray, stops at the oven door, and looks at you. You nod. In it goes.
Rules: W in {1, 1.5, 2, 2.5}; r in {10, 15, 20}; f in {5, 10, 15, 20}; g = 1000W; lots = 2W; meat = lots×r; answer = meat + f, 25 to 110; miss = meat. Fixed clue figure 500 counts for the VALID rules.

PICTURES (alt text)
sceneAlt: A school food-technology room in grey afternoon light. A huge, glossy chrome-and-black oven with a blank blue glowing panel stands among steel worktops; through its glass door a green wellington boot sits on the middle shelf. On a wooden board in front, an uncooked beef wellington with a pastry lattice, beside a rolling pin, a bowl of chopped mushrooms and a sheet of pastry. Aprons hang on hooks by the door.
failAlt: The same food room. The oven&rsquo;s panel glows red and a thread of smoke escapes the door seal; inside, the green wellington boot has melted over the shelf. On the board the beef wellington is burnt black. An apron lies dropped on the worktop and a cool box waits by the door, packed to go home.
winAlt: The same food room. The oven&rsquo;s panel glows green and the oven stands empty, its door shut; the green wellington boot is safe on the floor beside it. On the board, a deep-golden beef wellington with one slice cut to show a pink centre.
```

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
