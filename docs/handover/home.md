# Handover: home lane

**Queue (cross-lane facts; never archived)**

- Read docs/queue/next.md and decisions.md at the start of every task (LANE-FLOW trial, 14 Dec 2026).

- PHONE-SCROLL (Small; Project Claude, 10 Nov 05:55, Amendments 1-3): merged as a594c8f (#721) under Jon's one-off ruling of 10 Nov 07:05; main run 42772678182 GREEN (89/89 jobs; phone-fit-full 42772678203 green). Entry below.

- DOCS-BUNDLE (Docs; Project Claude, 9 Nov 19:10, Amendments 1-2): merged as 10d3167.

- WHOSE-SIDE: the cloud lane owns the game until stage 5; timer-policy.md's line is `docs/todo.md` row WHOSE-SIDE-TIMER-LINE. DONE lines moved to docs/history/handover-home-archive.md, 8 Nov.

- One lane at a time: AGENTS.md, Lane ownership (rule e, BACKLOG-ONE).

- DONE queue: docs/history/handover-home-archive.md

- how-many-parts: `docs/todo.md` row HOW-MANY-PARTS-FRACTION (§3)

- Cloud owns Gate files and docs/handover/cloud.md; home does not edit them. GATE-FIX #634 merged as 16c40530; incorporated here by merge dd370c69. GATE-RESUME #630–#632 and root-image removal #633 are merged.

## 2026-12-23 (home): GAME-WIDTH PR 5: the calculator column joins the shared width; ten calculator games take it (branch claude/game-width-5, Shared tier)

Project Claude's ruling (decisions.md, 19:45): on a game with a docked calculator the column takes the shared width less the dock's, so card and calculator sit side by side inside the same outer width. The cause of PR 2's finding was in `schools/assets/calculator.js`, not the layout: `column()` finds the game column as the dock element's nearest centred ancestor whose computed max-width is a pixel length, and the shared column's `var(--game-width)` computes to `min(1100px, 100%)`, so on a page with `data-game-width` no column was found, `makeRoom` never narrowed it, and the panel stayed in the flow. `column()` now also accepts a `min(` max-width when `<html>` carries `data-game-width`. The cap is the same arithmetic as before (the column less twice what the panel is short of, never under `DOCK.colMin` 640), so nothing else about the dock changes. `scripts/test-calculator-js.py` gains a shared-column case (1366, 1440, 1920 and 1280 px) and a plant (the shared column not recognised: caught); canon §4.4 says it. Ten games opt in (binomial-blaster, force-resolver, formula-forge, formula-unlocked, moments-master, normal-navigator, proportion-blaster, sequence-solver, unit-converter, scale-factor-scaling: the one `.container` max-width removed, data-game-width added). Measured with the dock open (check-calc-dock's walk at four sizes): the card is 716 px at 1280, 802 at 1366, 876 at 1440 and 1068 at 1920, docked everywhere, never moved by opening; the old 760 px column gave 716 at 1280 and 728 at 1366 and 1440, so no size is narrower than before. check-calc-dock passes for all ten; none is on the large-screen layer. check-site-nav's name-label case moved from 1280x720 to 1920x1080 (`TITLE_VP`): scale-factor-scaling is one of its real pages, and on the 1100 px column it leaves 90 px a side at 1280, so the label rightly has no room there (the Gate's self-test then found no label to move). At 1920 the margin is 410 px whatever the column; check and self-test both pass. check-calc-dock's self-test plant "colMin raised" expected only i-dropped-my-ice-cream to fail; scale-factor-scaling (its NARROW game) now needs the room made too at 1366, so the plant accepts either (self-test PASS, 5 cases). Left for later batches: cast-away, i-dropped-my-ice-cream and its-a-sine (their own clamp() column), the core-maths papers, games with `.screen` or `.game-area` columns (better-value, expected-damage, distinctly-average, split-it, suvat), stat-attack and test-the-claim (already 1100 px), and the width-readers and canvas games.

## 2026-12-23 (home): MAFFS-IT-PLOT-PLAY-FLAKE: verify-maffs-it-then-plot-it-bruv.py no longer reads a guide that a choice question does not have (branch claude/plot-play-flake)

Main's push run on f836b9f (GAME-WIDTH PR 4, 21:42) was red on the same failure as the 11:07 one (run 51304712573): "FAIL play 375x667 threw: 'geo'", Content verifiers 169 this time. The todo row guessed a timing race; it is not one. The play reads `ro['geo']` (the guide legs and answer ring) after a wrong read-off on question 4 (q == 3), but a read-off of kind `choice` ("what happens near x = 0?") has no `geo` key (schools/assets/plot-it-gen.js lines 23 and 326). The sessions are unseeded, so the verifier fails only when the fourth question happens to be a choice one: 7 of 800 sessions over stages 1-4 and seeds 1-200 (page evaluated directly; none of the 7 carries `geo`). The line is now `if ro.get('geo'):`, which is what a choice question needs (no legs, no ring to check). Both halves of the verifier (shard 1/2 and 2/2) pass with the fix; there is no planted fault for it, because the sessions cannot be steered from outside without a change to the page. The todo row is removed. The game and the shared files are untouched.

## 2026-12-23 (home): GAME-WIDTH PR 4: the shared column reaches .screen and .game-area; sixteen games take it (branch claude/game-width-4)

Project Claude's ruling (decisions.md, 23 Dec 19:45): extend the shared rule to the classes the games with no `.container` use, then the calculator games as PR 5. `schools/assets/theme.css` gains `:root[data-game-width] .screen, :root[data-game-width] .game-area { max-width: var(--game-width); margin-inline: auto; }`; `scripts/check-game-width.py` now holds `.screen` and `.game-area` as it holds `.container` and `.panel` (no max-width of their own on an opted-in page; theme.css must keep the rule; two new plants, six in all). Sixteen games opt in (data-game-width on `<html>`, the page's own max-width on `.screen` or `.game-area` removed): differentiation-duel, index-laws, integration-duel, terrible-advice, factor-race, fraction-equivalence, percentage-flip, prime-factorisation, think-of-a-number, expectation-station, equation-builder, spot-the-error, like-terms-collector, formula-plug-in, probability-pioneer, modular-battle. In the four that have a header bar capped to the game column (factor-race, fraction-equivalence, percentage-flip, prime-factorisation) the header's cap is now `var(--game-width)`, so bar and column stay level. Left out on purpose: calculator games (PR 5), width-readers and canvas games, equatle (own page width), and regression-rumble, hc-factor, boolean-blitz (their column is `.wrap` or `.game-layout`, not one of the two classes). Measured at 375, 1280, 1366, 1440 and 1920: every page's active screen is the window at 375 and 1100 px from 1280 up (1210 at 1920 on factor-race and like-terms-collector, which the large-screen layer zooms 1.1), no horizontal overflow. Those two are the only ones in data/large-screen.json; re-measured, their needs are unchanged (562/599 and 607/637), so the data file is untouched. No /updates/ line: PR 2 carried the wording for the game-width change.

## 2026-12-23 (home): GAME-WIDTH PR 3, 8 more games on the shared width (branch claude/game-width-3, Shared tier)

- The next plainest MIGRATED games (one .container, no canvas, no calculator dock, no script reading the window or column width): circle-theorem-spotter, prisoners-dilemma, fermi-lab, proof-builder, trig-identity-duel, probability-paradox, screening-room, dimension-checker. Each gains data-game-width and loses its own column width, exactly as in PR 2. None is in the large-screen layer's list (no remeasure), and no /updates/ line (PR 2 carried it).
- Left for now, by survey of the 107 games still on their own width: 52dle and free-daily-pizza (own header and stage-exit HUD: a look at each first); 42 with a calculator (the dock needs its own rule at 1100px, as PR 2 found); 36 that read widths in script; 13 with a canvas; 47 with no `.container` rule of their own (game-area or screen classes: the rule does not reach them yet, a choice for review).
- Stops at Gate green for Project Claude's "#N approved".

## 2026-12-23 (home): SITE-NAV-FIXTURES: check-site-nav.py plays synthetic pages, not Angle Ace and Factor Race (branch claude/site-nav-fixtures)

The cloud lane's EXIT-CONTROL (#1227) found that the check's browser cases took two real games as its "plain back link" pages, and each game's migration to the stage-exit control ("← Games") fails them. The cases now open `scripts/fixtures/nav-game.html` (a centred 760 px column, "← Back to Games", site-nav.js) and `nav-other-game.html` (the page a student comes from game to game). The static plants still read Angle Ace and the static rule is unchanged. Angle Ace and Factor Race can now join EXIT-CONTROL batches. Still real pages in the browser cases (and so a later migration risk): free-daily-pizza (stage-exit already), chart-interrogator (full-width header), 52dle, scale-factor-scaling. check-site-nav --check and --selftest pass.

## 2026-12-23 (home): REKENREK-FLAKE: verify-rekenrek.py no longer leaves a flash timer running into the next step (branch claude/rekenrek-flake)

The enders step called `rk.flash(2, 2, 1)` and went on; the flash's timer ends with `set(0, 0)`, which stops a nudge, so on a slow runner it landed after the later `rk.nudge(0)` and the tap read [10, 0] as a miss (main's full run 51221843428). Now the step awaits the flash and sets 0, 0 before the next one. Proved both ways with a new `slow` option that makes every timer of 5 ms or less fire 300 ms late: the old line fails ("a tap with a nudge showing gave [3, 0]"), the new one passes. The selftest now also runs the real file and the "a nudge that outlives a press" plant with slow timers (real file passes; plant caught). rekenrek.js untouched. The verifier's selftest takes about 2 minutes locally.

## 2026-12-22 (home): The Bracket Factor: Calculator tag and its Essentials card

Project Claude ruled `not allowed` (canon §4.4). Roster row 103 Calculator cell, the /essentials/ card (Algebra, after Like Terms Collector, spec A4, One level), check-resit-page SUITE entry and a 22 Dec /updates/ line. The game page itself is unchanged (a `not allowed` game shows no calculator badge).

## 2026-12-22 (home): PLOT-SHAPE: a graph's squares are square and it fits the screen (branch claude/plot-shape; stops at Gate green)

- schools/assets/plot.js gains an opt-in `square: true` (picture shaped from the window, longer span 360 viewBox units, margins kept; state() reports viewBox and box). Without it nothing changes; Y So Steep and d by dx verifiers pass unchanged. test-plot.py: 7 new checks and a plant.
- Maffs It, Then Plot It, Bruv uses it. sizePlot picks the largest picture that fits the graph column's width and the height under the HUD (large-screen zoom handled with toPage); the 22 px floor applies only on a touch screen, where a tall window still scrolls. The tap hit-test reads the plot's own box. The table of values is cut into stacked tables (measured, re-measured on resize and Aa) rather than scrolled; the "Scroll the graph" line shows only when the box scrolls.
- plot-it-gen.js windowFor: the window is the table's points plus the read-off's answer point and its dashed legs, plus one grid unit, and nothing else (the old `extra` points are no longer used; a read-off point is always at least 1 unit inside the edge). The bank is the same 240/106/120/66 items in the same order; only the windows narrowed (stage 1's widest was 26 units tall, now 23). A window can exceed one unit beyond the table by the fraction of a non-whole y (stage 2: 16 items, under 2).
- verify-maffs-it-then-plot-it-bruv.py: new units `fit` at 1280x720, 1366x768, 1920x1080 and 960x1040 (every item at every step that shows the graph: square squares, no box or page scroll, picture not below the window on two-column layouts) and `tables` at 390x844 and 360x780 in Aa (every table and its marked copy: no cell cut off, no scroll inside, boxes 44 px); 3 plants. Geometry now read from the drawn svg (viewBox, clip box, grid lines) instead of 480x340 constants.
- Unlisted game: no /updates/ line. Large-screen measurement unchanged (690 / 1272).

## 2026-12-22 (home): UPDATES-DATE: an /updates/ line carries its merge's UK date

AGENTS.md has the rule (150 bytes; check-context-size passes); reason and the no-check decision in canon §12 UPDATES-DATE (the merge day is in the future when checks run and CI's shallow checkout has no reliable first-commit date, so a check could only guess). check-updates-months already rejects a line outside its month.

## 2026-12-22 (home): BRACKET-LIST: The Bracket Factor is listed (Resit Fluency Strand #103)

#1203's cover merged first (2d95ecb). The roster row moved from Unlisted to the Resit Fluency Strand ("Look signed off by Jon, 2026-12-20. Listed 20 Dec 2026 (contract BRACKET-LIST)", description updated for the typed MaffsExpr answers and the judges' introduction); portal card (GCSE, Algebra, New badge 2026-12-20, hero count 113), start picture (the cover, written by apply-start-art.py), sitemap, spec map (A4), leaderboard hub (rounds 1-5; round 6 still has no board), audit-register and check-theme notes, and the /updates/ line dated the merge's UK day. test-ticker-links and check-leaderboard-coverage's selftest used The Bracket Factor as their "unlisted game": they now use hc-factor and possibly-maybe. games/hc-factor/ stays a noindex forwarding page. NO /essentials/ card yet: that page's filter reads the roster's Calculator field, which is untagged for this game (a tag adds a badge to the game, in its own PR); Project Claude to rule on the tag, then the card (markup ready: data-topic algebra, spec A4, One level, after Like Terms Collector, plus the check-resit-page SUITE entry).

## 2026-12-22 (home): VOICE-INSTRUCTION: Lend Me a Fiver's instruction line is recorded

"Push the beads, then press the tick." is now a teacher-mood recording (914383f1fef284e3.mp3, one line, under a penny, Jon signed in and out of Google for it); tools/voice/generate.py's strings() includes it and voice/index.json names it. verify-lend-me-a-fiver.py's exemption comment is gone and its timing test now releases two recordings and leaves the instruction playing. No wording changed. Jon is signed out (credentials revoked).

## 2026-12-22 (home): WELLINGTON-ROOM, Don't Melt the Wellington merges UNLISTED (branch claude/wellington-room)

- Contract saved at docs/handover/contracts/2026-12-21-wellington-room.md. New room escape-rooms/dont-melt-the-wellington/ (room.js, index.html, teacher.html), the three pictures from origin/art/dont-melt-the-wellington (checked: no lettering, no people; the art branch is left for Jon), docs/lock-bank-batch14.txt, the three locks in gen-escape-variants.py and escape_set_checks.py (check_wellington), variants.json regenerated (9 mushroom sets, 7 oven, 10 timer; the other rooms' libraries unchanged), canon §11.1 row, sitemap, hub card, /updates/ line, data/games.json rooms entry, schools/assets/launch-dates.json line (check-ugh-stats fails a room without one), docs/audits/findings/dont-melt-the-wellington.yml.
- Results: check-escape-rooms 470 of 630 joint draws VALID, rating ★ Warm-up; check-lock-bank, check-meta, check-canon-rooms, test-escape-{dial,keypad,setcodes,rating,art,credit,analytics,order,times,format} pass. Played end to end at 390x844 and 1280x800 (every lock's miss and second miss, then the answer, then the win screen): no sideways scroll, no unfilled token, the teacher page fits at 390.
- Where the build departs from the contract's text, and why: (1) the draft's &deg; and &rsquo; in the keypad label and the win and fail alt texts are written as real characters (° and ’), because the engine escapes those slots and would print the entity; no wording changed. (2) Room meta (title, description) follows data/games.json, which check-meta enforces: search_phrase "Recipe Maths", topics "scaling a recipe, temperature conversion and cooking times" (the checker lowercases a capital mid-phrase, so "Celsius to Fahrenheit" cannot go there); the premise copy is on the hub card. (3) No front-page card: check-escape-rooms allows exactly three, one per star band, so the room is counted ("15 escape rooms", the band's count, lede and button) but not featured. (4) Lock ids: wellington-scale-mushrooms, wellington-oven-temperature, wellington-bake-time. The /updates/ line is dated 21 Dec; change it if the merge lands later.
- Open (superseded, see the unlisted entry line): Project Claude's "#N approved", then a decisions.md line with the preview link for Jon to play; merge on his word. tools/pack-generator is untouched (a pack is a later item).
- Unlisted shape (Jon via Project Claude, 22 Dec): noindex on index.html and teacher.html, no hub card, front-page card, sitemap url or /updates/ line; counts stay 14; canon row "Unlisted"; scripts/check-canon-rooms.py now knows Unlisted (no hub card, page noindex; 3 selftest plants). The lock mu rule is b > a. WELLINGTON-LIST (after Jon plays it) has its markup in the contract file's last amendment; the listed files are at 425256f.

## 2026-12-21 (home): QUESTION-ID-BUILD batch 9 (branch claude/question-id-batch-9)

- Nine more pages name their question (13 to 4 on the warn list). question_id: glorious-gantt (scenario id + node, e.g. CM_A1:e3), graph-sketcher (scenario id + question number), tax-theft (step id + the salary shown), the-perfect-prank (lock id), truth-will-set-you-free (index in the question library), who-ate-all-the-pies (stage:slot, the template), the-6-ps (its bank question id). question_text (hashed, never sent): trig-worms (the stem as shown), y-so-steep (the generator's item key + step id, because keys can pass 40 characters and Stage 2's stems repeat).
- Left on the warn list, with reasons: trig-wars (a question is a shot; the only text would be the student's angle and power), prisoners-dilemma (a round has no question), just-pythag-it-bruv (rounds 1-2 print no stem or id), escape-rooms/assets/engine.js.
- verify-who-ate-all-the-pies.py allows question_id; verify-y-so-steep.py allows question_id and question_text.
- play-answer-paths.py cannot play glorious-gantt, the-perfect-prank or who-ate-all-the-pies (same unedited); y-so-steep also times out (not tested unedited).

## 2026-12-21 (home): CALC-SKILLS 2 of 2 (branch claude/calc-skills-2)

- Table mode (f(x) table from a Start, End and Step; f(x) beside g(x)) and Statistics mode (mean and standard deviation of a list; from a frequency table) added to /calculator-skills/: four walkthroughs, banks of 95 and 80 generated questions (Fractions, nothing rounded until the end). Still unlisted, every walkthrough still verified:false.
- verify-calculator-skills.py recomputes every Table and Statistics answer from the printed question, checks the example numbers on each results screen, plays every topic at 375 px; 10 planted faults caught.
- Jon, January: check all six walkthroughs on the fx-85GT CW (the Table g(x) setting is one of them), then set verified:true, list, add the /updates/ line.

## 2026-12-21 (home): CALC-SKILLS 1 of 2 (branch claude/calc-skills-1)

- /calculator-skills/ (noindex, unlisted, off every list): pick fx-83GT CW / fx-85GT CW, then the Set-up check topic: two walkthroughs on our own drawn calculator (schools/assets/calc-sim.js, .css) and a practice round of 10 from a 96-question generated bank (calc-skills-data.js, page logic calc-skills.js). Table and Statistics are PR 2.
- Every walkthrough is verified:false with a note of what it assumes (key places, the SETTINGS key, the angle indicator are assumed: the guide shows keys as pictures). Jon checks each on his fx-85GT CW in January; only then set verified:true and list. verify-calculator-skills.py fails a listed page with an unverified walkthrough.
- Page is not a game: no roster row. Plumbing: check-publish-scope SITE, ci-deps KNOWN_TOP, site-nav HUBS. No /updates/ line till listed.



## 2026-12-21 (home): ROSTER-ROWS (branch claude/roster-rows)

- Probability Paradox's row names its 22 averages items and Normal Navigator's its 22 hypothesis tests (owed since #1198 and #1200 left the roster edit out for the Some Thingies timing unit, fixed in #1202). Fraction Snap's and Given That's rows were updated in their own PRs.

## 2026-12-21 (home): QUESTION-ID-BUILD batch 8 (branch claude/question-id-batch-8)

- Eleven more games name their question (24 to 13 on the warn list). question_id: as-you-can-see (stage:slot, the template), fermi-lab (its bank id), normal-navigator (index in the fixed bank), probability-paradox (mode letter + bank index; averages items a<i>), probability-pioneer (s1-, s2-, s3- + index), proof-builder (c/s/i + index; induction :stage, :done), shape-shifter (mode + index). question_text: split-it (the generated stem), squared-squirrel (the stem), suvat (the scenario, plus the step's prompt for Does SUVAT apply?), take-a-walk (its own long id, hashed in full as question_text so it is not cut at 40).
- Left on the warn list: prisoners-dilemma (a strategy round has no question), just-pythag-it-bruv, glorious-gantt, graph-sketcher, the-6-ps, escape-rooms engine, and the games below.
- verify-as-you-can-see.py allows question_id. play-answer-paths.py cannot finish squared-squirrel, take-a-walk or fermi-lab (time out, also unedited).

## 2026-12-21 (home): QUESTION-ID-BUILD batch 7 (branch claude/question-id-batch-7)

- Twelve more games name their question and come off the warn list (36 to 24). question_id: chart-interrogator (scenario id:question key, :cmp), complex-converter (bank id; sniper prefixed s), free-daily-pizza, graph-transformer (base:target transform), log-laws solve mode, matrix-crunch (section:index), possibly-maybe (stage:slot, the template not the drawn numbers), prime-factorisation (the number). question_text (the stem): equatle (the day's target equation: the puzzle, not a student answer), log-laws laws mode, modular-battle, percentage-flip, quadratic-factoriser.
- verify-possibly-maybe.py allows question_id. play-answer-paths.py cannot play log-laws solve stage 2 (driver error, same on main) or possibly-maybe (times out, also unedited).

## 2026-12-21 (home): QUESTION-ID-BUILD batch 6 (branch claude/question-id-batch-6)

- Eleven games name their question in question_answered and come off the warn list: question_id (the bank's own id) in expected-damage, factor-theorem (p<n> practice, T<n> test), given-that (id:1, id:2, id:ef<n>), higher-power (the two cards' ids), angle-ace (index in the level bank:part), distinctly-average, how-many-parts (its own content id); question_text (the stem as shown, hashed) in bearing-blitz (the printed target bearing, a random draw), decimal-detective, i-found-a-mark, its-on-sale. just-pythag-it-bruv left on the warn list: rounds 1 and 2 print no stem or id (the numbers are in the diagram), so any id would merge questions.
- verify-i-found-a-mark.py and verify-its-on-sale.py allow question_text now. play-answer-paths.py cannot play expected-damage (stuck at the session end), how-many-parts or its-on-sale (driver errors) on main either: found, not fixed (see decisions.md).

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 5 (branch claude/spec-gap-normal)

- Normal Navigator: A-Level hypothesis-test practice round (22 scenarios, hypotheses, probability, conclusion). scripts/gen-normal-hypothesis.py writes HT_BANK; verify-normal-navigator.py recomputes it (5 plants). Practice only: nothing sent.

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 6 (branch claude/spec-gap-paradox)

- Fallacy Spotter: 22 items on averages that mislead (outlier, median against mean, average of averages), with a named slip per wrong option; 4 of the 12 in a round. scripts/gen-paradox-averages.py writes them; verify-probability-paradox.py recomputes them (5 plants).

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 4 of 6, Given That (branch claude/spec-gap-given)

- Core 3.9: 24 expected-frequency asks on the Core tables and trees, 10 a round, practice only. The verifier holds its own answer per wording. Next: normal-navigator.

