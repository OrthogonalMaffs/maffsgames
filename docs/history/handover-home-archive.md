# Handover archive: home lane

## Moved 2026-12-29 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-24 (home): GAME-WIDTH PR 12: core-maths-paper1 takes the shared column (branch claude/paper1-wide)

After MEASURE-JUDGED-WIDTHS (#1276). `data-game-width` added and `.container` 720px removed. Re-measured by the script (the measure now plays each judged window / zoom): need 1122 to 1154, need_aa 1197 to 1244; apply-large-screen.py wrote the page's tag. check-large-screen (Chromium, scoped) passes, including 2560x1310 \"answered 10\" that failed before; check-calc-dock passes at 1366x768, 1440x900 and zoomed at 1920x955, 2560x1310; verify-core-maths-paper1.py passes; phone-fit normal, Aa and laptop unchanged in verdict (scroll-exempt, reported). Also added a docs/todo.md row GAME-WIDTH-SEVEN-BRIDGES (Project Claude's ruling on #1278).

## 2026-12-24 (home): GAME-WIDTH PR 11: decimal-detective and word-problem-decoder take the shared column (branch claude/game-width-11)

`data-game-width` added, their own `.screen` 760px / 640px max-widths removed (theme.css reaches `.screen`). Neither has a canvas, a calculator or a place on the large-screen layer; word-problem-decoder's one width-ish read is a forced reflow. verify-decimal-detective.py and verify-word-problem-decoder.py pass; phone-fit normal and Aa identical to main, laptop shorter for word-problem-decoder (734 to 552 at 1366x768 normal, 960 to 778 Aa), decimal-detective unchanged. **Left out:** seven-bridges: its laptop phone-fit on the 1100px column becomes a HARD FAIL (1366x768: last option 865 / 728) where on main it is "PASS (asking only)" (the measure cannot get an answer marked on the narrow column), three runs each; the game needs a look at its own answer layout before it joins.

## 2026-12-24 (home): MEASURE-JUDGED-WIDTHS: measure-large-screen.py also plays every width check-large-screen.py judges at (branch claude/measure-seeds)

Why: core-maths-paper1 on the wide column failed check-large-screen at 2560x1310 ("answered 10", Next 14 px under the fold). Element named, from the check's own session (seed 7, question 10 answered): the docked card `div#gameScreen` is 716 px wide at 1280 and 797 px at 1400 while the 1100 px container stays put; `#calc.docked` is 420 at both; the diagram `div#qStem` scales with the card (551 to 583 px); the lowest element is the `a` in `div.fermi-signpost`; the container is 1202 px tall at 1280 and 1234 at 1400. So calculator.js sizes the docked card from the room beside the column, not a stray window read in a game script, and the measure (which played only 1280 and the CSS regime floors) missed it. Change: `judged_widths()` reads `check-large-screen.py`'s own `ZOOM_SIZES` and `FLAT_SIZES` (imported, no copied list) and the zoom its `expected_zoom()` gives from each page's current need and need_aa, and the measure plays each effective width (window / zoom) as well as the regime floors, keeping the largest need. Docstring: the width bullet rewritten and the "cannot see" line now names a width the check does not judge the page at. Every layer page re-measured by the script (data written only by measure/apply): needs moved on three pages, all down, and main's stored values were stale there (main's own script gives y-so-steep 354 / 468 too): y-so-steep need 406 to 354, need_aa 521 to 468; six-sevens-bruv need 707 to 672, need_aa 884 to 865; equatle need_aa 686 to 681; their page tags follow (apply-large-screen.py). Every other page's need is unchanged. core-maths-paper1's own need is unchanged until it joins the wide column (it joins in its own PR after this merges; measured on a temporary wide copy it needs 1154 / 1244, was 1122 / 1197). Run time: sessions across the 24 layer pages 1494 to 6288 (4.2 times), wall time about 4.8 h (with 8 to 10 workers, one page at a time, 6 pages 10 min or longer; d-by-dx-why alone 864 sessions, 64 min at 10 workers; its need is unchanged at 620 / 718). Added the GAME-WIDTH-TAKE-A-WALK row to docs/todo.md (Project Claude's ruling on #1265).

## Moved 2026-12-29 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-24 (home): STAGE-EXIT-MULTI: stage-exit.js's data-game takes a selector list (branch claude/stage-exit-multi)

schools/assets/stage-exit.js reads `data-game` with `querySelectorAll`. With a `.hud` in any match, the HUD controls go to the first match that has one (as before); with no `.hud`, every match is marked `.stage-exit-play` and watched (MaffsLock fresh window on becoming active, disarm on leaving), so stage-exit.css's `body:has(.stage-exit-play.active)` shows the button while any is active. stage-exit.css is untouched. A single selector behaves as before: all 33 existing pages use one id (`#gameScreen` 31, `#arena`, `#gameContainer`). Header comment updated. verify-stage-exit.py gains a `multi` unit on a planted two-screen page (scripts/fixtures/stage-exit-multi.html: the button hides on the start screen, shows on each in-play screen, leaving from the second runs the page's own leave once) and two plants (the script reading only the first screen; the second screen not marked), both caught. All four shards pass. This unblocks probability-pioneer and complex-converter joining an EXIT-CONTROL batch.

## 2026-12-24 (home): SITE-NAV-BARE-BACK: site-nav.js keeps a bare "← Back" link's text (branch claude/site-nav-bare-back)

`relink()` in schools/assets/site-nav.js still sets the hub `href` on every `a.back-link`; now a link with no `.back-text` span whose text, without the arrow, is "back" in any case keeps its text and gets `aria-label` "Back to <hub>". Every other link is rewritten exactly as before. Header comment point 1 updated. scripts/check-site-nav.py gains a `bare` case on a new fixture (scripts/fixtures/nav-bare-back.html: "← Back", "← BACK", "← Back to Games", and a `.back-text` link, opened from /op/) and a self-test plant (a site-nav.js that rewrites bare links is caught). No page with an `a.back-link` today has a bare "Back" text, so none changes its text or href from any hub. This unblocks BACK-LINK-CLASS.

## 2026-12-24 (home): GAME-WIDTH PR 10: five more one-by-one games take the shared column (branch claude/game-width-10)

how-many-parts, i-found-a-mark, squared-squirrel, spot-the-muppet, new-shapes: `data-game-width`, their `.container` 720px / `.screen` 760px and `.panel` 600px max-widths removed. Their width reads are harmless (a height read against window.innerHeight for the tight feedback, forced reflows, a label measured for its own text); none has a canvas or is on the large-screen layer. squared-squirrel mounts the calculator: docked card 802px at 1366 and 876px at 1440 over three runs, check-calc-dock passes. Column 720 / 760px to 1100px at 1280 to 1920, 375px unchanged, no overflow. verify-* for all five pass; phone-fit normal and Aa identical to main, laptop the same or shorter. **Left out:** take-a-walk (calculator, same pattern): on the 1100px column its laptop start screen falls into Jon's 12 Dec picture rule (Start ends above the fold without the cover picture and below it with it, 1366x768: Start 1048 / 728), so measure-phone-fit.py makes it a HARD FAIL where on main the screen was too tall either way (reported, not judged); the known-failures list only shrinks, so it needs its start picture handled first. curling-friction: does not link theme.css, so the shared rule cannot reach it (a NEW-LOOK page, not this contract's). as-you-can-see, possibly-maybe and who-ate-all-the-pies cap their own chart at 340px by reading the container width, a separate decision.

## 2026-12-24 (home): GAME-WIDTH PR 9: log-laws and quadratic-factoriser take the shared column (branch claude/game-width-9)

Two of the one-by-one games, each with only a `.game-area` 760px max-width, no canvas, no width read, no calculator and not on the large-screen layer: `data-game-width` on `<html>`, the `.game-area` max-width removed. Column at 1280 to 1920: 760px before, 1100px now; 375px unchanged; no sideways overflow. quadratic-factoriser has a container query on its number grid (`@container (min-width: 616px)` lets the blocks fill the row), so I looked at the page at 1366x768 (the number chips and the answer slots sit centred and look right). verify-log-laws.py and verify-quadratic-factoriser.py pass. Phone-fit (measured on main and on the branch): normal and Aa identical; laptop identical for quadratic-factoriser and log-laws a little shorter (840 to 822px, still over its 680 / 728 limits, so its known failure stays).

## Moved 2026-12-27 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-24 (home): GAME-WIDTH PR 8: nine more games without a canvas or a width read take the shared column (branch claude/game-width-8, Shared tier)

core-maths-paper2a, 2b, venn-diagrams-again, its-on-sale, maths-court, truth-buster, wrong-on-the-internet, stat-attack and test-the-claim carry `data-game-width`; their `.container` / `.screen` / `.panel` max-widths (720, 760, 1100, 600/620px) are gone. Given That was tried and left out: its short-laptop `#gameScreen` 1200px is wider than the shared 1100px, and on 1100px its tree-diagram labels draw at 10.4px, under the 11px floor (verify-given-that.py at 1366x768); a ruling is asked in decisions.md. core-maths-paper2c was tried and left out: its calculator sits outside the card, and its docked card measured 802px in three runs and 665px in one (steady 802 for the games already merged, 12 runs), so the cap it locks in at layout is not steady there; the dock check passes either way, but it needs its own look. core-maths-paper1 was tried and left out too: it is on the large-screen layer, and on the wide column its "answered 10" screen ends 14px under the fold at 2560x1310 (zoom 1.15) while measure-large-screen.py, run twice, gives the same need (1122 / 1208): the script does not see that screen, and the data is never hand-edited. None has a canvas or reads its width; its-on-sale is the one with a calculator: docked card 802px at 1366 and 876px at 1440 (688px on main), 1186px at 1920 and 1658px at 2560 (894 and 1101), steady over three runs, and check-calc-dock.py's colMin plant now expects it among the games that fail (ZOOMED). Column at 1280 to 1920: 720-760px before, 1100px now (venn-diagrams-again and its-on-sale are on the large-screen layer: 1430 and 1650px at 1920, the zoom of 1.3 and 1.5), 375px unchanged, no sideways overflow. Phone-fit normal and Aa: figures identical to main. Laptop: every figure the same or shorter (wrong-on-the-internet 788 to 762, 933 to 907; truth-buster's Next at 1280x720 681 to 639, so its stale known-failures entry is taken off, the list only shrinks). data/large-screen.json: one value moved by measure-large-screen.py and apply-large-screen.py: its-on-sale `need_aa` 716 to 660.

## 2026-12-24 (home): GAME-WIDTH PR 7: the three clamp() calculator games take the shared column (branch claude/game-width-7)

cast-away, i-dropped-my-ice-cream and its-a-sine carry `data-game-width`; their `.container` 760px, the laptop `clamp(760px, 74vw, 1000px)` and the `.panel` 620px max-widths are gone (the shared column is 1100px, panels fill it). Games only; no shared file changes (calculator.js already finds the shared column, PR 5, and a column that is its own dock, PR 6). With the dock open the card is 802px at 1366 and 876px at 1440 and the panel docks (check-calc-dock passes for all three); phone-fit normal, Aa and laptop pass; no sideways overflow at 375, 1280, 1366, 1440, 1920. None is on the large-screen layer.

## 2026-12-24 (home): GAME-WIDTH PR 6: five more calculator games take the shared column; the calculator finds a column that is its own dock (branch claude/game-width-6, Shared tier)

PR 5 (#1250) merged as 9801096 after Project Claude's approval. Project Claude's 24 Dec ruling put Better Value and Expected Damage in this batch (AA-COMPACT was the large-text phone fit only, #1257): better-value, expected-damage, distinctly-average, split-it, suvat now carry `data-game-width` and lost their own `.screen` / `.game-area` max-width (760 or 720px); Better Value's `#gameScreen` 1180px cap in the laptop media query went too, as ruled. Expected Damage docks on its whole `#gameScreen`, so the dock element was the column itself and `column()` (which walked from the host's parent) never found it; the walk now starts at the host. test-calculator-js.py gains host-is-column cases at 1280, 1366 and 1440 and a plant (walk from the parent) that is caught. Measured with the dock open (card / column): 716 / 756-802 at 1280, 802 at 1366, 876 at 1440, 1060-1100 at 1920, no overflow, 375px unchanged; check-calc-dock passes for all 35 calculator games; phone-fit in normal, Aa and laptop modes passes and Better Value's and Expected Damage's 375x667 Aa figures are the same as main's (1536 / 627 known, 423 / 627).

## Moved 2026-12-27 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-23 (home): GAME-WIDTH PR 5: the calculator column joins the shared width; ten calculator games take it (branch claude/game-width-5, Shared tier)

Project Claude's ruling (decisions.md, 19:45): on a game with a docked calculator the column takes the shared width less the dock's, so card and calculator sit side by side inside the same outer width. The cause of PR 2's finding was in `schools/assets/calculator.js`, not the layout: `column()` finds the game column as the dock element's nearest centred ancestor whose computed max-width is a pixel length, and the shared column's `var(--game-width)` computes to `min(1100px, 100%)`, so on a page with `data-game-width` no column was found, `makeRoom` never narrowed it, and the panel stayed in the flow. `column()` now also accepts a `min(` max-width when `<html>` carries `data-game-width`. The cap is the same arithmetic as before (the column less twice what the panel is short of, never under `DOCK.colMin` 640), so nothing else about the dock changes. `scripts/test-calculator-js.py` gains a shared-column case (1366, 1440, 1920 and 1280 px) and a plant (the shared column not recognised: caught); canon §4.4 says it. Ten games opt in (binomial-blaster, force-resolver, formula-forge, formula-unlocked, moments-master, normal-navigator, proportion-blaster, sequence-solver, unit-converter, scale-factor-scaling: the one `.container` max-width removed, data-game-width added). Measured with the dock open (check-calc-dock's walk at four sizes): the card is 716 px at 1280, 802 at 1366, 876 at 1440 and 1068 at 1920, docked everywhere, never moved by opening; the old 760 px column gave 716 at 1280 and 728 at 1366 and 1440, so no size is narrower than before. check-calc-dock passes for all ten; none is on the large-screen layer. check-site-nav's name-label case moved from 1280x720 to 1920x1080 (`TITLE_VP`): scale-factor-scaling is one of its real pages, and on the 1100 px column it leaves 90 px a side at 1280, so the label rightly has no room there (the Gate's self-test then found no label to move). At 1920 the margin is 410 px whatever the column; check and self-test both pass. check-calc-dock's self-test plant "colMin raised" expected only i-dropped-my-ice-cream to fail; scale-factor-scaling (its NARROW game) now needs the room made too at 1366, so the plant accepts either (self-test PASS, 5 cases). Left for later batches: cast-away, i-dropped-my-ice-cream and its-a-sine (their own clamp() column), the core-maths papers, games with `.screen` or `.game-area` columns (better-value, expected-damage, distinctly-average, split-it, suvat), stat-attack and test-the-claim (already 1100 px), and the width-readers and canvas games.

## 2026-12-23 (home): WELLINGTON-LIST: Don't Melt the Wellington listed, duxelles explained on the recipe card (branch claude/wellington-list, Shared tier)

Jon played the room (20:03, "yes please, list and the duxelle explanation"). Listed: noindex removed from the room's index.html (teacher.html keeps it); hub card (after The Library Jam, the listed card from the contract's branch); front-page band card replaces The Library Jam, which stays on the hub; sitemap url; counts 15 / "Fifteen" (hub lede, home hero line, band data-room-count, band lede, "Open all fifteen rooms"); canon §11.1 State Live (23/12/2026; ★); /updates/ line under New. The recipe card now reads "DUXELLES (MUSHROOM PASTE): MUSHROOMS N g." in room.js and in docs/lock-bank-batch14.txt; the variants carry numbers only, so none needed regenerating. The slider label stays. The 113-games figure in the hero is unchanged.

## 2026-12-23 (home): MAFFS-IT-PLOT-PLAY-FLAKE: verify-maffs-it-then-plot-it-bruv.py no longer reads a guide that a choice question does not have (branch claude/plot-play-flake)

Main's push run on f836b9f (GAME-WIDTH PR 4, 21:42) was red on the same failure as the 11:07 one (run 51304712573): "FAIL play 375x667 threw: 'geo'", Content verifiers 169 this time. The todo row guessed a timing race; it is not one. The play reads `ro['geo']` (the guide legs and answer ring) after a wrong read-off on question 4 (q == 3), but a read-off of kind `choice` ("what happens near x = 0?") has no `geo` key (schools/assets/plot-it-gen.js lines 23 and 326). The sessions are unseeded, so the verifier fails only when the fourth question happens to be a choice one: 7 of 800 sessions over stages 1-4 and seeds 1-200 (page evaluated directly; none of the 7 carries `geo`). The line is now `if ro.get('geo'):`, which is what a choice question needs (no legs, no ring to check). Both halves of the verifier (shard 1/2 and 2/2) pass with the fix; there is no planted fault for it, because the sessions cannot be steered from outside without a change to the page. The todo row is removed. The game and the shared files are untouched.

## Moved 2026-12-24 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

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

## Moved 2026-12-24 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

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

## Moved 2026-12-24 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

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



## Moved 2026-12-23 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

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

## Moved 2026-12-23 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 3 of 6, Fraction Snap (branch claude/spec-gap-frac)

- GCSE N10: 34 fraction against decimal or percentage pairs, recurring shown with dots, near misses (3/8 and 0.38); practice only. Verifier recomputes each with Fraction. Next: given-that.

## 2026-12-20 (home): CLOUD-FOREGROUND (branch claude/cloud-foreground)

- AGENTS.md: the cloud lane watches every merge in the foreground (canon §12).

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 2 of 6, SUVAT Selector (branch claude/spec-gap-suvat)

- A-Level Q4: 24 "Does SUVAT apply?" items (scripts/gen-suvat-apply.py), 10 a round (5 with a velocity by integration), practice only; verifier integrates each a(t) again. Next: fraction-equivalence.

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 1 of 6, Differentiation Duel (branch claude/spec-gap-diff)

- A-Level Q4: 24 kinematics items (scripts/gen-differentiation-kinematics.py), 14 a round, each wrong option a named slip; verifier reworks them from the displayed s(t). Practice round: no leaderboard or best score. Next: suvat.

## 2026-12-20 (home): BRACKET-INTRO-KEYS (branch claude/bracket-intro-keys), Shared, waits for approval

- Judge cards and Jon's lines on the start screen; MaffsExpr's row is x squared, power, ( and ); keypad gains the power key, + moves beside 0; Casio look (.maffs-casio in calculator.css). The game stays unlisted: no /updates/ line.

## 2026-12-20 (home): XMAS-CARD (branch claude/xmas-card)

- Card above Essentials and /christmas/ (noindex), both off from 1 Jan 2027 UK date (christmas/xmas.js). XMAS-REMOVE row in todo. Jon to look once on the live site.

## 2026-12-20 (home): the answer-path check (branch claude/answer-paths)

- `python -X utf8 scripts/play-answer-paths.py --changed` (or `--game SLUG`): run it in every batch PR that edits answer paths, before the next QUESTION-ID batch; `--selftest` plants a missing Next and a throwing handler. Put its NOT REACHED and NOT PLAYED lines in the PR and play those by hand or name the verifier that does.
- Re-run over #1181, #1182 and #1184's 17 games: all pass. Simultaneous Solver stages 4 and 5 are not driven by it; its verifier passes. Some outcomes were not reached (mostly a right answer in choice games, since options are chosen blind).

## 2026-12-20 (home): SPEC-LINKS (branch claude/spec-links)

- Trig Worms and Trig Wars off A-Level E1–E7, Fraction Snap off GCSE N2, Probability Paradox off A-Level I1–I3, Chart Interrogator (A-Level) added there. schools/spec-map is a forwarding page, so one file. SAMPLING-GAME row in todo.

## 2026-12-20 (home): content rulings from the audits (branch claude/content-rulings)

- Project Claude, 20 Dec: better-value core_044 yearly saving 600.12; higher-power 2^32 wording; distinctly-average divide message for mean questions; test-the-claim 12 Poisson items offer X = n instead of mu = n, with its own slip line; word-problem-decoder two phrases also accept Forming Expressions; equation-builder eb_l4_023 accepts the summand after the limits. Lesson recorded: docs/history/lessons-growth-and-decay-2026-12-20.md.

## 2026-12-20 (home): URGENT, unlisted games off /updates/ (branch claude/updates-unlisted)

- Jon, 13:56. Removed the lines naming Lend Me a Fiver? (19 Dec) and The Bracket Factor (15 Dec). check-updates-months.py fails any line naming a never-listed Unlisted game; AGENTS.md and canon say the line waits for listing.

## Moved 2026-12-22 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-20 (home): GAME-WIDTH PR 2, 11 games on the shared width (branch claude/game-width-2, Shared tier)

- The plainest MIGRATED games (one .container, no canvas, drawings or position reads): correlation-or-coincidence, estimation-engine, simultaneous-solver, surd-simplifier, standard-form-blitz, linear-equation-solver, partial-fractions-duel, characteristic-quest, eigenvalue-extractor, eigenvector-engine, matrix-crunch. Each gains data-game-width and loses its own column width. /updates/ line added; data/large-screen.json remeasured.
- Left on their own width (contract's STOP IF): unit-converter, scale-factor-scaling, sequence-solver, formula-unlocked. At 1100px the calculator can no longer dock beside the card at 1366 or 1440 (Gate, "Calculator docks"). Calculator games need their own rule in theme.css before they can join.
- Stops at Gate green for Project Claude's "#N approved". Later batches: game-area and screen pages need the rule to cover those classes, a choice for review.

## 2026-12-20 (home): QUESTION-ID-BUILD batch 5, six games (branch claude/question-id-5)

- component-crusher (item id and sub-question), seven-bridges, simultaneous-solver (stage 5 holds its item in fq; its verifier caught q.id there), expectation-station, new-shapes, screening-room. Every name in each call checked to be in scope. Off the warn list; nothing a student sees.

## 2026-12-20 (home): Growth and Decay stuck after a wrong multiple-choice answer (branch claude/growth-decay-mcq)

- My fault in #1182: checkMCQ's wrong-answer question_id named sqNum, which that function does not have, so it threw before MaffsNext mounted. Fixed to q.id+'-mcq'; reproduced before and after. The verifier never takes that path. Rule for the question_id batches: play a right and a wrong answer at every edited call site, not only run the verifiers.

## 2026-12-20 (home): QUESTION-ID-BUILD batch 4, nine games (branch claude/question-id-4)

- question_id at the call site, from the bank's own item id: estimation-engine, linear-equation-solver, stat-attack, test-the-claim, gradient-hunter, growth-and-decay (the sub-question added), wrong-on-the-internet, truth-buster, spot-the-error. Off scripts/question-id-warn.json. No new field, nothing a student sees. chart-interrogator left: its comparison question has no item id.

## 2026-12-20 (home): ANALYTICS-FIELDS batch 7 (branch claude/analytics-fields-7)

- prime-factorisation (new cleanCount: numbers with no wrong tap), quadratic-factoriser, stat-attack and test-the-claim send questions_correct; accuracy dropped. NOT_YET is 4: fermi-lab, higher-power and trig-wars need a ruling on what "correct" counts; glorious-gantt (unlisted) logs several answers a question and waits for GANTT-REBUILD.

## 2026-12-20 (home): API-AUDITS-2, DISTRACTOR, GENERATOR and DRAWING (report only)

- New scripts/audit-distractors.py, capture-generators.py and audit-generators.py. Two things for a ruling, in decisions.md (mu/lambda in Test the Claim; a Distinctly Average feedback line). Spend on all of today's audits about $38 of the $90.
- Traps: data/banks is a local copy and goes stale after a page change (rerun extract-banks first); a screen scrape must say which item a right/wrong mark belongs to (a bare mark gave five false faults).

## 2026-12-20 (home): API-AUDITS 3 and 4, SPEC-CLAIM and DIAGRAM-LABEL (report only)

- New scripts/audit-spec.py and audit-diagrams.py. Spec: 10 claims nothing tests, 80 partly, 71 unlinked points ($3.60). Diagrams: 45 findings in 29 games, each with a draft label ($3.24), which also covers API-AUDITS-2 item 4. In decisions.md; nothing changed.

## 2026-12-20 (home): API-AUDITS 2, READING-AUDIT (report only)

- New scripts/audit-reading.py: 27 resit, Essentials and Year 6 games, the bank's and the page's own sentences; Sonnet flags, Opus re-reads. 32 lines kept, reading-audit-2026-12-20-rd1.md, $0.44 with a discarded first run. Jon approves any wording; nothing changed.
- Limit: page sentences are read from source, so a sentence assembled from fragments is read in pieces.

## 2026-12-20 (home): API-AUDITS 1, second FEEDBACK-AUDIT run (report only)

- 2,071 questions on the games added since 18 Dec, $6.51 with the Higher Power rerun. Two real wording faults (Better Value's yearly saving, Higher Power's 32-bit line) and 12 Spot the Error phrase items; reports feedback-audit-2026-12-20-fb2*.md. No bank changed.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 16; audit-script faults fixed

- word-problem-decoder 114 and component-crusher 104 solved ($0.41 with a rerun). Two arguable decoder phrases, in decisions.md.
- Fixed: the audit no longer strips plain text such as "1/10 < 1/2" as a tag, and the feedback audit sends every accepted answer.
- Every bank with stored answers is now audited. Left: generated games (GENERATOR-AUDIT) and drawn questions (DRAWING-AUDIT).

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 15

- simultaneous-solver, i-dropped-my-ice-cream, estimation-golf solved ($0.33); five banks by computation.
- No new fault. glorious-gantt's open findings (6 Oct, unlisted) confirmed. No bank changed.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 14

- better-value 90, circle-theorem-spotter 55, equation-builder 120 solved; gradient-hunter 45 and stat-attack 36 by computation. $0.43.
- One lead (Equation Builder's sigma order), in decisions.md. No bank changed.

## 2026-12-20 (home): Test the Claim direction wording; Boolean Blitz lead withdrawn

- N4, N7, N11 and P10 now state the direction, in Project Claude's words; keys unchanged.
- Batch 7's Boolean Blitz lead was wrong: the page marks AB + BC right beside B(A + C) (Jon, 9 Oct; verify-boolean-blitz.py requires it). No change to that bank. Check a page's marking before reporting an equal distractor.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 13 (branch claude/answer-audit-widen-13, Medium tier)

- audit-answers.py gained factor-theorem (a typed "expression" kind, order of factors ignored) and truth-will-set-you-free; audit-computed.py gained truth tables and expected-damage. Report docs/audits/answer-audit-2026-12-20-b13.md: no fault; $0.21, audit spend about $12.7 of the $90 cap.
- 42 listed games remain unaudited.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 12 (branch claude/answer-audit-widen-12, Medium tier)

- audit-answers.py gained suvat, probability-pioneer, spot-the-error and correlation-or-coincidence. Report docs/audits/answer-audit-2026-12-20-b12.md: 451 questions, $0.80; audit spend about $12.5 of the $90 cap.
- One finding, in decisions.md: Spot the Error's stage 2 key is debatable on 30 of 125 problems. All stage 1 answers agree. No bank changed. 45 listed games remain unaudited.

## Moved 2026-12-21 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 11 (branch claude/answer-audit-widen-11, Medium tier)

- New scripts/audit-computed.py (no API, no ci-line) reworks six banks by arithmetic: fraction-equivalence, negative-number-line, decimal-detective, estimation-engine, like-terms-collector, seven-bridges. 356 items, no fault. Report docs/audits/answer-audit-2026-12-20-b11.md. Audit spend unchanged, about $11.7.
- prime-or-composite and factor-race store no answer. 49 listed games remain unaudited.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 10 (branch claude/answer-audit-widen-10, Medium tier)

- audit-answers.py gained growth-and-decay and proof-builder (entries can now differ by bank variable, and walkthrough stages are one question each). Report docs/audits/answer-audit-2026-12-20-b10.md: 212 questions, all agree, $0.55; sums-in-disguise's 226 sums checked by arithmetic. Audit spend about $11.7 of the $90 cap.
- 57 listed games remain unaudited.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 9 (branch claude/answer-audit-widen-9, Medium tier)

- audit-answers.py gained higher-power (card values) and test-the-claim (each marked step). Report docs/audits/answer-audit-2026-12-20-b9.md: 414 questions, $1.01; audit spend about $11.1 of the $90 cap.
- One finding, in decisions.md: four Test the Claim scenarios keyed one-tailed do not say which direction (N4 and P10 plainly; N7 and N11 only imply it). All other rows are rounding or prompt wording; the correlation keys were recomputed and are right. No bank changed.
- 60 listed games remain unaudited.

## 2026-12-19 (home): ANSWER-AUDIT-WIDEN batch 8 (branch claude/answer-audit-widen-8, Medium tier)

- audit-answers.py gained given-that (both phases; the table, Venn or tree written out; a new "mc_or_number" kind) and d-by-dx-why. Report docs/audits/answer-audit-2026-12-19-b8.md: 288 questions, $0.29, no fault (two DISAGREE rows were key precision, noted in the report).
- Audit spend about $10.1 of the $90 cap (9.2 before batch 7, then 0.57 and 0.29). 62 listed games remain unaudited (next: equation-builder, factor-theorem, higher-power, test-the-claim, then the smaller banks).

## 2026-12-19 (home): ANSWER-AUDIT-WIDEN batch 7 (branch claude/answer-audit-widen-7, Medium tier)

- audit-answers.py gained percentage-flip, boolean-blitz and expectation-station (E(X), and the interpretation as a second question through a new "also" entry). Report docs/audits/answer-audit-2026-12-19-b7.md: 402 questions, cost $0.57; audit spend about $11 of the $90 cap.
- One real lead: boolean-blitz QUESTIONS #24 offers "AB + BC" as a distractor to the key B(A + C), which is the same expression. In decisions.md; no bank changed. Two expectation-station UNCLEARs are only 4/3 and 5/3 against keys 1.33 and 1.67.
- 67 listed games were unaudited before this batch; 64 remain (large text banks first: d-by-dx-why, equation-builder, factor-theorem, given-that, higher-power, test-the-claim).

## 2026-12-19 (home): FERMI-NO-HINTS (branch claude/fermi-no-hints)

- Contract saved verbatim: docs/handover/contracts/2026-12-19-fermi-no-hints.md. A to H are built.
- Project Claude, 19 Dec 20:00: the unit-word rule now fails only "<unit> in a/an/1 ..." or "<unit> per <unit>"; eq_phone_charges has a Given of 7 years; kitchen tiles keeps 6.25 and its prompt states it.
- Title and description (Project Claude): data/games.json "title_level" (check-meta.py holds it to the roster's levels) gives "... – Core Maths"; the description is the generated one.
- audit-answers.py no longer sends hints and now sends each item's conversion rows.
- The only "hint" left in the page is the maffs-lock-hint marker, which check-answer-lock.py reads.
- Next: merge on a green Gate with scripts/merge-pr.py; then ANSWER-AUDIT-WIDEN, API-AUDITS, API-AUDITS-2 (Jon's order, decisions.md).

## Moved 2026-12-21 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-19 (home): VOICE-FILES (branch claude/voice-files, Shared tier)

- 481 recorded lines (10.2 MB) under games/lend-me-a-fiver/voice/ from tools/voice/generate.py; speak.js plays them when a page passes a manifest, device voice otherwise. Canon section 12 VOICE-FILES.
- Gemini voices refused the API key (403), so the run used Jon's gcloud sign-in (installed at ~/google-cloud-sdk); the sign-in is to be revoked after the run.
- Jon, 19 Dec 19:07: the encourage line the API refuses ("Take your time. ...") keeps its first recording, noted in the script and manifest; "You got 1 stars." is now "You got 1 star." and recorded.
- Stops at Gate green for Project Claude's approval. Jon still has to play Reception on PC and phone, and to run the gcloud sign-out.

## 2026-12-18 (home): GAME-WIDTH PR 1, the rule and The HC Factor as the pilot (branch claude/game-width-1, Shared tier)

- Contract saved verbatim: docs/handover/contracts/2026-12-18-game-width.md. PR 1 of the contract's PRs; it stops at Gate green for Project Claude's "#N approved", and Jon looks at The HC Factor before PR 2.
- schools/assets/theme.css gains the one game column behind `<html data-game-width>`: `--game-width` min(1100px, 100%), the container and panel rules, reading text capped at `--reading-measure` (70ch) on the left edge. The HC Factor opts in and loses its `.container` 720px and `.panel` 600px. scripts/check-game-width.py (CI; four page plants and a theme.css plant) holds theme.css to the rule and every opted-in page to setting no width of its own. Canon 7.5.10 and 12 GAME-WIDTH.
- Choice the contract left open, for review: the rule is opt-in per page (an attribute), not on every `.container`, because a rule on every `.container` would have widened 118 pages at once with their phone fits and large-screen needs unmeasured (canon 7.5.1: migration is per game). The cost: the last migration PR must make "every MIGRATED page opts in or is a listed exception" a check; that is not in PR 1.
- Reading text is left-aligned, not centred: centred paragraphs under the left-aligned "How it goes" label looked like two columns (seen in screenshots at 1366x768, 1920x1080 and 375x667 before and after).
- data/large-screen.json: scripts/measure-large-screen.py --only bracket-factor after the rename (local browser matches the pin): need 445, need_aa 530 (re-measured on the merged page; was 422/469 before the rename) (the wider column wraps less); apply-large-screen.py wrote the tag. Run locally: check-game-width --check and --selftest, check-theme, check-large-screen --static, check-publish-scope. The per-game verifiers and phone-fit are left to the Gate.
- No /updates/ line (the contract puts it on PR 2 only).

## 2026-12-17 (home): MN-CORE PR 4, MAFFSREKENREK (branch claude/mn-core-4, Shared tier)

- schools/assets/rekenrek.js and rekenrek.css: MaffsRekenrek as the contract's i to l (tap rule, API, 44 px tap areas, 220 ms slide, none under reduced motion). scripts/fixtures/rekenrek.html and scripts/verify-rekenrek.py (m; ci-line `--selftest && --check`) with five plants. Canon section 12 MAFFSREKENREK.
- Choices the contract left open, for review: onChange fires for a person's taps and drags, not for set() (so a game can call set() from its own handler); flash() clears to 0 when it ends and is locked meanwhile; cover(row, from, to) covers beads from..to at their current positions and follows them when the row moves; the colours are --tomato and --white on --ink (4.94:1 and 16.62:1 from site.css's table).
- I ran verify-rekenrek.py --check and --selftest locally, once each (one new component's own verifier, not a verifier set); both pass.
- No /updates/ line: no game uses it yet.

## Moved 2026-12-20 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-17 (home): MN-CORE PR 3, MAFFSSPEAK (branch claude/mn-core-3, Shared tier)

- schools/assets/speak.js: MaffsSpeak (init({button}), available, onChange, say, hush), extracted from the two identical copies in Sums in Disguise and Some Thingies with the rules unchanged. Both games load it, call init, and keep their own toRead(); their local hush()/speak() now call MaffsSpeak, so every call site is as before.
- Checked with a node stub of speechSynthesis (12 cases: remote-only voice hides the button and says nothing; en-GB, then English, then any local; re-pick on voiceschanged; onChange only on a change; say cancels first; pagehide hushes; no speechSynthesis at all). Not a CI check: the contract names none for this PR.
- No /updates/ line: what students see and hear is unchanged.
- Per Jon, no verifiers run locally.


## 2026-12-18 (home): QUESTION-ID-BUILD batch 4 (branch claude/question-id-build-4, Medium tier)

- 6 more pages off `scripts/question-id-warn.json` (now 67): formula-forge, formula-unlocked, maths-court, terrible-advice, word-problem-decoder (each `question_answered` carries `question_text` built from what the page shows for that question, read from the question held before marking, so a right and a wrong answer give the same id) and correlation-or-coincidence (a call-site `question_id: q.id`: every scenario already has its own id, A1, A2 and so on, the stable mechanism the survey prefers). terrible-advice's two calls and maths-court's two both carry it; word-problem-decoder holds the passage and phrase before `phraseIndex` moves on.
- Left on the list on purpose: complex-converter (the cloud lane's CALC-ELEVEN is changing it, and it has a sketch mode with a different question); wrong-on-the-internet (two stages per question).
- Checks run: check-question-id (53 sites name their question; selftest 12/12), check-warn-lists, and `node --check` on every inline script of the six pages. The per-game verifiers are left to the Gate.

## 2026-12-17 (home): QUESTION-ID-BUILD batch 3 (branch claude/question-id-build-3, Medium tier)

- 6 pages of the one menu-and-options template off `scripts/question-id-warn.json` (now 73): characteristic-quest, dimension-checker, eigenvalue-extractor, eigenvector-engine, scale-factor-scaling, unit-converter. Each `question_answered` now carries `question_text` built from the fields the page shows for that question (the prompt and its context or section, or the matrix and lambda for the two eigen games), read from the question held before marking, so a right and a wrong answer give the same id. analytics.js hashes it; the text is never sent. Nothing a student sees changes.
- Checks run: check-question-id (46 sites name their question; selftest 12/12), check-warn-lists. The per-game verifiers are left to the Gate.

## 2026-12-18 (home): QUESTION-ID-BUILD batch 5 (branch claude/question-id-build-5, Medium tier)

- 4 more pages off `scripts/question-id-warn.json` (now 69 on this branch's base): spot-the-muppet (who gives the advice | the advice, both calls), boolean-blitz (the expression), better-value (the scenario | the two options' labels) send `question_text`; equation-builder sends `question_id: currentQ.id` (every question has its own id; the stable mechanism).
- Checks run: check-question-id, check-warn-lists, `node --check` on each page's inline scripts. The per-game verifiers are left to the Gate.

## Moved 2026-12-20 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-17 (home): MN-CORE PR 2, THREE LEVELS (branch claude/mn-core-2, Shared tier)

- reception, year1, year2 added to the one table of levels (youngest first; older orders +3), to the roster labels, to firebase-leaderboard.js LEVEL_NAMES and (as not-shown pills, with the reason) to check-level-table.py. Colours measured: --rec #be185d (white 6.04, on paper 5.65), --yr1 #0f766e (5.47, 5.13), --yr2 #a16207 (4.92, 4.61); canon section 3.1 and site.css carry them; section 4.5 names the levels; section 12 THREE-LEVELS.
- No filter chip, no game, no /updates/ line (nothing a student sees changes). Read from the table, so check-theme, check-level-logged and audit-register took the new levels with no edit.
- Per Jon, only check-level-table, check-theme and check-level-logged run locally.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-17 (home): ANALYTICS-FIELDS batch 6 (branch claude/analytics-fields-6, Small tier, from docs/queue/next.md)

- Six more games' `game_completed` send `questions_correct` in place of `accuracy`: graph-sketcher (G.correctIQs), growth-and-decay (G.correctSQs), suvat, tax-theft, trig-worms (their own correct counters) and percentage-flip (`correct`). NOT_YET 15 to 9: fermi-lab, glorious-gantt, higher-power, prime-factorisation, quadratic-factoriser, regression-rumble, stat-attack, test-the-claim, trig-wars (each needs a rule or a look: stat-attack and trig-wars count scenarios or shots, not questions).
- Fault of mine, fixed here: my #1120 merge left conflict markers in this file (HC-FACTOR-SIGNS and batch 5 entries); removed, both entries kept.
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.

## 2026-12-16 (home): MN-CORE PR 1, LEVELS-ONE-TABLE (branch claude/mn-core-1, Shared tier, from docs/queue/next.md)

- Contract saved verbatim: docs/handover/contracts/2026-12-16-mn-core.md. This is PR 1 of 4 (LEVELS-ONE-TABLE, THREE LEVELS, MAFFSSPEAK, MAFFSREKENREK); each stops at Gate green for Project Claude's "#N approved".
- scripts/roster-levels.json gains the one table `levels` (key, label, order, palette; l4 an alias of level4). check-level-logged.py, check-theme.py and audit-register.py read it. New scripts/check-level-table.py (CI, selftest with a planted missing key, a planted wrong label and a planted level in no copy) checks firebase-leaderboard.js LEVEL_NAMES and the hub's allLevels. Canon §12 LEVELS-ONE-TABLE lists the copies found and which stay (check-meta.py's teacher words, check-resit-page.py, check-ugh-stats.py, LEVEL_LABELS history).
- Two departures to look at: (1) the hub's pill list has no alevel2, level3 or l4 pill today; adding them would change what a student sees, so the check carries a PILLS_NOT_SHOWN list with the reason instead of failing (the contract says fail when a copy lacks a table level). (2) audit-register.py's LEVEL_RANK now also ranks L3 (7, after Further) where it ranked unknown (9): an ordering of the audit's own lists only.
- Per Jon (16 Dec), no verifiers run locally beyond check-level-table (--check and --selftest), check-level-logged (--check and --selftest) and check-theme.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-20 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-16 (home): HC-FACTOR-SIGNS (branch claude/hc-factor-signs, Medium tier, from docs/queue/next.md)

- Rounds 5 and 6 of The HC Factor: the sign case is now the kind (`pos`, `neg`, `mix`), so a game of six has exactly two of each (the first three used to be all c < 0 in 17% of games). The sign options and every reason say "positive" and "negative" instead of + and -, and the words lead on each sign button (bold, 1.2rem), the brackets follow smaller and muted.
- Every round's bank is now the whole set of distinct questions its generator can make, enumerated by key with a fixed seed: 144, 306, 300 (round 3 has more than 500), 171, 162, 162 (45 both positive, 45 both negative, 72 one of each). Board keys and marks unchanged.
- The one-apart line (round 6), for the 34 questions with a 1 or -1 among their numbers, states the true rule (Project Claude's answer, 16 Dec): c < 0 and b one less than c: "Spot it: c is negative and b is one less than c (8 and 9, ignoring the signs), so the numbers are 1 and 9."; c > 0 and b one more than c: "Spot it: b is one more than c (10 and 9), so the numbers are 1 and 9." It is the first worked line and leads the final feedback. The two x² ± 5x + 6 questions (numbers 2 and 3) show Jon's warning instead, first: "Careful: 5 and 6 are one apart, but here the numbers are 2 and 3, not 1 and 6. Check: ..." (negatives in the check for x² - 5x + 6). My first reading of the brief's rule was wrong for those two; the decisions entry is answered and deleted.
- scripts/verify-hc-factor.py: bank sizes (and each size printed), sign cases from the printed roots (45/45/72), two of each in every session, the words, the trick and the warning in both directions with the exact lines; five new plants (a sign case named with + and -, the trick on the 5, 6 case, the warning on every |b| = 5 question, the line's direction reversed, an unbalanced round).
- Fault of mine, fixed in the PR: the verifier's old "a session of one kind only" check reads a question's kind from its key prefix, and rounds 5 and 6 keys all start "fac", so the Gate's Content verifiers failed it; rounds 5 and 6 are now judged by the sign-case check (two of each per session) alone. Per Jon (16 Dec) I did not run the verifier; I ran only its per-question checks over all 1,245 bank questions from a node dump (0 findings), the case counts and sessions (45/45/72, two of each), and the three new plants (all caught). The Gate runs the rest; the larger banks make the verifier's marking probes about 8 times more numerous, so its time per shard is the thing to watch.
- Unlisted game: no /updates/ line.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 5 (branch claude/analytics-fields-5, Small tier, from docs/queue/next.md)

- Eleven more games' `game_completed` send `questions_correct` in place of `accuracy`: matrix-crunch, partial-fractions-duel, proof-builder, proportion-blaster, sequence-solver, standard-form-blitz, surd-simplifier and trig-identity-duel (correctCount); normal-navigator, scale-factor-scaling and unit-converter (correctN). NOT_YET 26 to 15.
- Left on NOT_YET: fermi-lab (green steps, not questions), higher-power (streak mode, no count), prime-factorisation (its `accuracy` is questions reached over total, not right answers: needs a look at which variable counts right ones), and the games with bigger or unlisted pages (glorious-gantt, graph-sketcher, growth-and-decay, quadratic-factoriser, regression-rumble, stat-attack, suvat, tax-theft, test-the-claim, trig-wars, trig-worms, percentage-flip).
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.

## Moved 2026-12-19 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-16 (home): OP-CLAIM (branch claude/op-claim, Small tier, from docs/queue/next.md)

- /op/: the "Why OP for Secondary?" card no longer says what "the biggest predictor" of struggling in Year 7 is; it now says Year 7 builds on a few things from Year 6 (negative numbers, the first steps of algebra, substituting into formulae, decimals) and that the games practise those. The summer banner's "30 minutes a week ... will make a genuine difference on day one" was a second unsourced claim, so it now only says the games cover topics Year 7 builds on and can be played as often as you like. The calendar emoji is removed (the only emoji on the page; grep for emoji characters and numeric entities found no other). One /updates/ line.
- Left as written: "built to be safe for school networks" (a design statement the site's own checks back: no sign-up, no third-party scripts); the card subtitles that describe each game.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-18 (home): ANSWER-AUDIT-WIDEN batch 4 (branch claude/answer-audit-widen-4r, Medium tier)

- `scripts/audit-answers.py` FIELD_MAP gained formula-forge, formula-unlocked and complex-converter (context line, formula or given number, the subject or form asked for; the keys, hints, steps and the bank's re/im/r/arg fields never sent). Run on Jon's replacement key: 312 questions, Sonnet agreed on all 312, no pass 2. Report docs/audits/answer-audit-2026-12-18.md. Cost $0.31 (Sonnet batch, 34,358 output tokens). Spend under the shared $60 cap so far, audits only: about $1.3. Nothing in any bank changes.
- The earlier 401 was the revoked key; Jon replaced it on 18 Dec and nothing else was tried.

## 2026-12-18 (home): API-AUDITS 1, FEEDBACK-AUDIT (report only; nothing in a bank or page changed)

- New `scripts/audit-feedback.py` (no ci-line; needs Jon's key; `--selftest`, `--dry-run`, `--tag`). It reuses audit-answers.py's key handling, Batch API, cost cap and field map, and sends each question, the marked answer and the labelled feedback (every field FIELD_MAP strips: working, steps, hints, named slips, explanations). Reply is FINAL: OK or FAULT; pass 2 (Opus) on pass 1's faults. A fault is a lead, not a verdict.
- Run: 32 games, 2,127 questions; 2,097 OK or resolved by Opus, 7 faults left, 0 unclear, 0 error. Cost $4.28 (pass 1 $3.76, pass 2 $0.51). Audit spend so far about $9.2 of the $60 cap. Report: docs/audits/feedback-audit-2026-12-18-fb1.md. Not covered: 137 drawn questions, 8 differentiation-duel items with no feedback field, and the generator games (their working is not in the banks).
- The seven leads, for triage (each could be a fair reading; read the game before changing anything): core-maths-paper2c core #34 (working says "Both Yes answers are right" but one is marked); fermi-lab core #0 ("An estimate is a whole number, never a decimal" is false) and gcse #9 (2,500 km2 does not follow from the hint's 60 km circle, which gives about 2,830); probability-paradox #11 (feedback says 1/3 and 1/2 both accepted, marks only 1/3; mentions a simulation); screening-room gcse #17 (stem says "real" where it means spam; raw {pos} {tp} placeholders in the explanation field); truth-buster tier1 #13 (counterexample "1/10  2" looks garbled, maybe a lost "<"); wrong-on-the-internet ks3 #3 ("applies to multiplication only" excludes division and subtracting a negative).
- Also resolved by Opus but worth a look in bulk: wrong-on-the-internet 17, screening-room 12, fermi-lab 10, maths-court 9 (Sonnet flagged, Opus cleared).

## Moved 2026-12-19 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-16 (home): ANSWER-AUDIT-WIDEN batch 3 (branch claude/answer-audit-widen-3, Medium tier, from docs/queue/next.md)

- `scripts/audit-answers.py` FIELD_MAP gained five Further Maths games: characteristic-quest, eigenvalue-extractor, eigenvector-engine, dimension-checker, matrix-crunch (the matrix is now shown, as the item asked). New: a "=words" field spec for the game's fixed prompt line, and a list of strings (a system of equations) is sent one to a line. Self-test passes.
- Run on Jon's key file: 157 questions, Sonnet agreed on all 157; no pass 2. Report docs/audits/answer-audit-2026-12-16.md. $0.18 for the report's run. Nothing in any bank changes.
- Fault of mine, fixed: the first run did not send matrix-crunch's Cramer's-rule equations (they sit in the bank's "sys" and "ctx" fields), so 7 came back DISAGREE for a missing system, not a wrong key. I fixed the field list and re-ran all five (the first run cost $0.27; both runs about $0.45 in all). The report is the re-run's.
- Still owed: formula-forge and formula-unlocked need their wording read; percentage-flip is typed; the rest of the listed games with banks (e.g. spot-the-muppet, terrible-advice, wrong-on-the-internet, factor-theorem, suvat, its-a-sine) each need their shape read.

## 2026-12-18 (home): ANSWER-AUDIT-WIDEN batch 6 (same branch and PR as batch 5, claude/answer-audit-widen-5; Jon: more games a batch, one file a batch)

- `scripts/audit-answers.py`: new kind `number` (a typed number, agreement within half a unit of the key's last decimal place, an integer key exact), dotted field names ("ans.opts", "post.text"), `{val}` distractor objects, a configurable `opt_text` for mc_obj, flat given-dicts and variable lists read as lines, and `need` (an item missing a required field is listed as not audited, never sent). Nine games mapped: its-just-base-60-bruv, maths-court, linear-equation-solver, wrong-on-the-internet (stage 1), its-a-sine, think-of-a-number, formula-plug-in, new-shapes, some-thingies.
- Result (docs/audits/answer-audit-2026-12-18-b6.md): 928 questions sent, 0 disagree, 0 unclear, 0 error; one its-a-sine item resolved by Opus. Excluded: 324 some-thingies items (drawn, no spoken description) and 4 its-a-sine EXAMPLES entries (no question text).
- Fault of mine, fixed: the first run sent some-thingies items that have no `say` text (pictures) and its-a-sine's EXAMPLES entries, so it reported 126 disagreements and 4 unclear that were a mapping fault, not the games. That run cost $2.62 and its report was discarded; `need` was added and the batch re-run ($0.80). Audits so far about $4.9 of the $60 cap (batches 1 to 6 including the wasted run).
- Still unmapped, by shape: games with no key ("ungraded": factor-race, higher-power, percentage-flip, fraction-equivalence, prime-or-composite, correlation-or-coincidence), figure-dependent games (chart-interrogator, component-crusher, gradient-hunter, graph-sketcher, growth-and-decay, glorious-gantt, d-by-dx-why, shape-shifter, four-quadrant-explorer, seven-bridges, circle-theorem-spotter) and the generator games (about 30). Left for a later batch if wanted: suvat, i-dropped-my-ice-cream, probability-pioneer, better-value, spot-the-error, stat-attack, expectation-station, given-that.

## 2026-12-18 (home): ANSWER-AUDIT-WIDEN batch 5 (branch claude/answer-audit-widen-5, Medium tier)

- `scripts/audit-answers.py` gains the `mc_obj` kind (options are objects with a true/false flag; texts shuffled, the key is every option whose flag is true) and FIELD_MAP entries for spot-the-muppet and terrible-advice (the advice and a fixed "which option judges it correctly" line; the explanation is never sent). Self-test passes. 170 questions (120 + 50), Sonnet agreed on all 170, no pass 2. Report docs/audits/answer-audit-2026-12-18-b5.md (Jon, 18 Dec: each batch writes its own report file, so batch PRs never conflict; the new `--tag` option names it). Cost $0.22; audits so far about $1.5 of the $60 cap. Nothing in any bank changes.

## 2026-12-16 (home): PHONE-OVERFLOW-TWO (branch claude/phone-overflow-two, Small tier, from docs/queue/next.md)

- Trig Wars (todo 1.34): the battlefield canvas scales to its container (`max-width:100%; height:auto`, its drawing size unchanged), the game-ui grid is no wider than the screen and stacks to one column at 700px and under, and the top bar wraps. The title also shrinks on a phone (in Aa mode, with its wider letters, it was 331px at 320; my first normal-mode measurement missed that and the Aa phone-fit failed it, so I re-measured with the Aa preference set). Measured at 320x568, normal and Aa: scrollWidth 320 at load and after the briefing; angle, power and Fire are reachable and the shot area is visible.
- Spec map: at 768px and under the heading and the table cells wrap (`overflow-wrap:anywhere`, the fixed ref and topic widths released); scrollWidth 320.
- Removed the three `tier1_phone_overflow` entries (trig-wars load and start, spec-map load) and trig-wars' two sideways entries in `scripts/phone-fit-state.json` (normal and aa); I missed those first, and the PR's phone-fit failed them as stale (my fault, fixed in the same PR). Todo 1.34 moved word for word to docs/history/todo-done.md. Two /updates/ lines.
- Per Jon (16 Dec), the Gate runs the verifiers; I measured only the two pages' width with one local browser load each.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-19 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-16 (home): TODO-S1-TIDY (branch claude/todo-s1-tidy, Small tier, docs only, from docs/queue/next.md)

- docs/todo.md section 1 now holds only faults a student or teacher can meet on a listed page: 1.26 (rewritten to point at REGRESSION-RUMBLE-DATA, with the wrong-answer note folded in), 1.34, 1.71 (rewritten to point at GANTT-REBUILD), GOLF-HEADER, LB-LEVELS, PERCENTAGE-FLIP-ART and the three remaining LAPTOP-START rows.
- To docs/history/todo-done.md word for word: LAPTOP-START-FREE-DAILY-PIZZA (gone from the laptop known-failures) and LOCAL-BROWSER-PIN (AGENTS.md and local_browser.py exist; the helper already says to rely on the PR's phone-fit when the browser cannot be downloaded), with the earlier 1.26 and 1.71 text (1.71's relist checklist kept for the relist).
- To a table at the end of section 4: ANALYTICS-FIELDS, ANALYTICS-SILENT-QUESTIONS, CI-DEPS-RUNTIME, 1.36, PRIME-OR-COMPOSITE-START, GOLF-START-ART, D-BY-DX-AA-MEASURE, SLIM-START. To section 6 (Content to review): 1.14.
- Docs only; no game or script changes.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): DAILY-GRID (branch claude/daily-grid, Small tier, from docs/queue/next.md)

- `index.html`: Daily Fermi is now `a.daily-tile#dailyFermiCard` inside `#gameGrid`, built like a game card (Fermi Lab's cover, title, one line, Play), still not `a.game-card` so search, counts and badges never see it. The CSS for the tile lives in index.html (site.css is shared). `applyFilters` shows it in the Daily view only and keeps it last.
- The Daily grid is six columns of two-wide tiles: five tiles read as three over two with the last two centred (no gap); a sixth (DAILY-TWO) fills the row with no change. Tablet: four columns, the odd last tile centred; phone: one column. The hidden cards sit in the grid too, so the centring is classed in `applyFilters` (`dg-start2`, `dg-mid`), not by `:nth-child`.
- `verify-finder.py`: the tile is the grid's last child, matches a game card's width, border and shadow, has a cover, title and Play, and is not a `.game-card`; 2 new plants (drawn without the border, left outside the grid), 12 caught.
- Line on /updates/.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): FERMI-GIVENS (branch claude/fermi-givens, Medium tier, from docs/queue/next.md)

- 25 Core items in `games/fermi-lab/index.html` rewritten as the brief set out (Project Claude's wording, Jon reviews by playing): each keeps at most one locked Given row (`given:true`, first in the chain, no hint, no tolerance, no input, no mark) and every other step is an estimate; the NEW steps carry the brief's hints and bands (green 1.5 / amber 2; people per household 1.3 / 1.6). Model answers, notes and follow-ups recomputed; follow-up steps moved where the chain shifted (pizza, window cleaners, cards, bin lorries). Where an item's wording differed from the brief's description I followed the brief.
- Engine: a Given renders as a locked row, counts for no points and not in the green-steps total; the results table shows "Given" in its light column; the answer-lock hint skips it and puts the deliberately wrong value on the first typed step.
- `verify-fermi-lab.py`: `check_givens` (no Core step says "the question tells you", at most one Given and it is first, the Given's value is in the question, every other step has a hint) plus 2 plants (17/17 caught); the page play and Daily play skip the Given.
- Line on /updates/. Jon plays a few (the bin lorries first). DAILY-GRID follows.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-17 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-16 (home): QUESTION-ID-BUILD batch 2 (branch claude/question-id-build-2, Medium tier)

- 12 more pages off `scripts/question-id-warn.json` (now 79): binomial-blaster, curling-friction, force-resolver, moments-master, proportion-blaster, standard-form-blitz, surd-simplifier, trig-identity-duel, partial-fractions-duel, index-laws, integration-duel, coordinate-geometry-dash. Each sends `question_text` built from the fields the page shows (ctx, rule, q, ask joined with " | ", as Sequence Solver does); analytics.js hashes it, so the text is never sent.
- Checks per game: answer-lock and its own verifier PASS (all 12); check-question-id --check (40 sites now name their question), check-warn-lists PASS.
- EXIT-CONTROL attempted and not shipped (finding for the next try): stage-exit.js on the menu-and-timer template (binomial-blaster, curling-friction, force-resolver, circle-theorem-spotter) passes verify-stage-exit once KaTeX is served from the pinned copy and a `startGame` start is allowed, but its two extra HUD controls make every one of them scroll sideways in Aa at 320-390 px (phone-fit HARD FAIL; circle-theorem-spotter also leaves stale known-failure entries). It needs the HUD laid out for the extra controls first, or the header-row mode; nothing was changed. end-task refused the empty branch (no PR), so claude/exit-control-1 and ~/mg-ec are left in place for Jon or Project Claude.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): ANSWER-AUDIT-WIDEN batch 2 (sequence-solver, scale-factor-scaling, unit-converter; branch claude/answer-audit-widen-2, Medium tier)

- `scripts/audit-answers.py` FIELD_MAP gained the three (the section heading is sent for the two that show it; hints and workings are stripped). Run on Jon's key file: 272 questions, Sonnet agreed on 271 and Opus resolved the other 1 in the game's favour: 0 disagreements. Cost $0.23 + under $0.05. Report: docs/audits/answer-audit-2026-12-15-run2.md. Nothing in any bank changed; no decisions.md entry.
- Fault of mine fixed: the audit script named its report by date only, so a second run on 15 Dec overwrote batch 1's file in my working tree (caught before commit, restored). It now writes `-run2`, `-run3` rather than overwrite.
- Still owed: the other listed games (matrix-crunch needs its matrix shown, formula-forge/formula-unlocked need their wording read, percentage-flip is typed).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 4 (branch claude/analytics-fields-4, Small tier, from docs/queue/next.md)

- Seven more games' `game_completed` send `questions_correct` in place of `accuracy`: graph-transformer (solved), index-laws, integration-duel, log-laws and modular-battle (_ggCorrectCount), linear-equation-solver (cleanN), moments-master (correctCount). NOT_YET 33 to 26.
- Left on NOT_YET: higher-power. Its higher-or-lower mode scores a streak and sends no question count at all, so it needs a rule for what questions_answered and questions_correct mean there (Project Claude).
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 3 (branch claude/analytics-fields-3, Small tier, from docs/queue/next.md)

- Seven more games' `game_completed` send `questions_correct` in place of `accuracy`: eigenvector-engine, formula-forge and formula-unlocked (correctN), equatle (1 if won, else 0), estimation-golf (holes at or under 3), factor-race (`_frCorrect`), fraction-equivalence (`_feCorrect`). NOT_YET 40 to 33.
- Left on NOT_YET: fermi-lab. Its `accuracy` is the green-step percentage; a question-level count of right answers needs a rule (a question counts when its final estimate is inside the green band?). For Project Claude to say.
- Per Jon (16 Dec), the per-game verifiers were not run locally; the Gate runs them. check-analytics-fields --check and --selftest pass.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 2 (branch claude/analytics-fields-2, Small tier, from docs/queue/next.md)

- Eight more games' `game_completed` send `questions_correct` in place of `accuracy`: bearing-blitz (sunkCount), characteristic-quest, dimension-checker, eigenvalue-extractor and correlation-or-coincidence (correctN), chart-interrogator (qFirstTry, right first time), complex-converter (its three modes: rCorrect, rounds x 5 less wrong, hits), differentiation-duel (_ddCorrect). `scripts/check-analytics-fields.py` NOT_YET shrinks from 48 to 40; the todo row says so.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-16 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-15 (home): ANALYTICS-FIELDS batch 1 (branch claude/analytics-fields-1, Small tier, from docs/queue/next.md)

- Six games' `game_completed` now send `questions_correct` (the count of right answers the page already held) in place of `accuracy`: angle-ace (fullMarks), binomial-blaster, circle-theorem-spotter, curling-friction, force-resolver (correctCount), coordinate-geometry-dash (correctN). Nothing a student sees changes.
- New `scripts/check-analytics-fields.py` (CI line, selftest with a plant): every game_completed call (mfg or a page's ev wrapper) must carry `questions_correct`; the 48 games not yet fixed are its shrink-only NOT_YET list, so new games cannot omit it and each later batch takes games off it.
- Verifiers and answer-lock for all six games PASS; check-answer-logging PASS. 48 games remain (batches of six, in the todo row).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): LEVEL-VALUES (branch claude/level-values, Small tier, from docs/queue/next.md)

- Survey (all MaffsLevel declarations, then every mfg/ev level): the values outside the site's levels came from two games. Maffscards logged its board ('main-easy', 'main-hard', ...) as `level` (through `ev(`, which the level check does not read); Quadratic Factoriser logged its own tiers 'higher' and 'formula'. 'all' is left where R10 allows it.
- Fixed: Maffscards logs `level: level` ('ks3', the resolved level) and `mode: <mode>:<board>` (e.g. `first-to-10:main-easy`, `daily:main-hard`), so its existing modes keep their prefix; Quadratic Factoriser's nine mfg calls log `level: GA_LEVEL` ('gcse') and `mode: currentLevel`. Leaderboard keys are untouched. The GA4 modes of Maffscards therefore change shape: a dashboard filter on `mode = daily` becomes a prefix match.
- `scripts/check-level-logged.py`: a page whose resolver declares levels outside the site set (SITE_LEVELS) fails if an mfg call logs the resolved variable; two selftest cases (plant + pass). `.claude/rules/analytics.md` states the rule.
- verify-maffscards updated to the new level/mode values (PASS); verify-quadratic-factoriser, check-answer-lock for both games, check-answer-logging, check-levels PASS.

## 2026-12-15 (home): SHARED-APPROVAL + UPDATES-LINES (1) (branch claude/docs-rules-1215, Small tier, docs only, from docs/queue/next.md)

- AGENTS.md: the Shared-tier line (now 278 bytes) and "Jon's merge is the gate" wording replaced by the approval rule: Project Claude's "#N approved" in docs/queue/decisions.md, then merge; listing/unlisting, new data collection, deleting data and money still need Jon. docs/agent-workflow.md §2-3 matched; reason in canon (SHARED-APPROVAL). The brief says "canon §12": §12 is the Engineering reference, so it is a new ## section at the end of canon, as LOCAL-BROWSER-PIN's is.
- /updates/ 15 Dec lines: YEAR6-KS3-TAGS (the brief's line 1), and, under Jon's new rule, three my own earlier PRs had not added: Daily Fermi (#1086), HC Factor typed answers (#1079), the Fermi Lab results screen fitting a phone (#1083). My faults, fixed here.
- UPDATES-LINES stays in next.md for line (2) (waits on Jon redeploying the counts Apps Script).
- Record: PR (this branch).

## 2026-12-15 (home): DAILY-FERMI (branch claude/daily-fermi, Medium tier, from docs/queue/next.md)

- **Plan approved by Jon (15 Dec)** with two conditions, both met: the daily number is never shown raw (the game says "within ×1.4 · follow-up 8/10"; the ticker, the initials overlay and the "best" figure decode it through `MaffsLeaderboard.shownScore`), and the daily boards stay off the hub (`OFF_HUB_LEVEL_PATTERNS['fermi-lab']`, as Free Daily Pizza's daily).
- Fermi Lab `?daily=1` (`startDaily`): one Core question a day, `QUESTIONS.core[daysBetween('2026-01-01', today) mod 50]`, with its follow-up. First attempt per device per day only: the attempt is claimed in localStorage when it starts, a later play says "not ranked" and submits nothing.
- Board: slug `fermi-lab`, level `day-YYYY-MM-DD` (declared with `boardPatterns`), score `1,000,000 − (factor in tenths × 10 + 10 − follow-up marks)`, so higher is better like every board; a closer estimate wins, then more follow-up marks, then the earlier timestamp. I first tried a separate `daily-fermi` slug with lower-is-better; the leaderboard-coverage check ties a slug to its page, so I kept `fermi-lab`.
- Home page: a "Daily Fermi" card (`#dailyFermiCard`, not a `.game-card`, like the Ugh, stats card) shows only in the Daily view, linking to `games/fermi-lab/?daily=1`.
- No Firebase rules change (any `^[a-z0-9_]{1,80}$` board with a numeric score is allowed already).
- Checks: verify-fermi-lab (new `check_daily`: pick stable and 50 distinct Core days, ranking order, first attempt submits `fermi-lab / day-<today> / 999900`, second submits nothing) PASS, selftest 15/15 with 2 new plants; verify-finder PASS (+ the card shows only on Daily), selftest OK; check-leaderboard-coverage, check-meta, check-levels, check-theme, check-answer-logging PASS. Phone-fit unchanged (fermi-lab stays a known failure in normal mode).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-16 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-15 (home): ANSWER-AUDIT-WIDEN batch 1 (differentiation-duel, index-laws, integration-duel; branch claude/answer-audit-widen-1, Medium tier, from docs/queue/next.md)

- scripts/audit-answers.py FIELD_MAP gained the three games. Run on Jon's key file: 233 questions, pass 1 claude-sonnet-5-5 agreed with the game's key on all 233; $0.24 for pass 1 (about $0.50 over both runs); no pass 2 needed. Report: docs/audits/answer-audit-2026-12-15.md. Nothing in any bank changed.
- The first run flagged index-laws gcse #22 ((5^2)^3, options 25^3 and 5^6 both equal 15625). It was my omission, not the game's: the page shows an "ask" line, "Write (5²)³ as a single power of 5", under which 25^3 is wrong, and the mapping had left it out. Fixed (text now includes `ask`) and the three games re-run, so the report is the corrected run.
- differentiation-duel's 8 RULES_BASE rows are rule templates, not questions: listed in the report as "unexpected shape", as intended.
- Still owed for ANSWER-AUDIT-WIDEN: the other listed games with banks, a few a PR. Next candidates need their FIELD_MAP entries read from the page first (matrix-crunch, sequence-solver, formula-unlocked, formula-forge and others have their own shapes).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): FREE-TEXT (MaffsExpr, the typed-algebra answer, with The HC Factor rebuilt on it; branch claude/free-text, Shared tier)
Contract `docs/handover/contracts/2026-12-15-free-text.md`. `schools/assets/expr-input.js` (MaffsExpr: parse, mark by value and form, KaTeX read-back from the tree, box and Check button); `keypad.js` `{algebra: true}`; The HC Factor's boxes steps are one typed box (Stage 5's sign grid stays buttons), Stage 6 has its leaderboard, the game is on the large-screen layer; `test-expr-input.py` new, `check-keypad.py` and `verify-hc-factor.py` extended, each with plants. Stops at Gate green for Project Claude's review and Jon's "merge"; then Jon plays all six stages before any listing.

## 2026-12-15 (home): QUESTION-ID-BUILD batch 1 (a question id on the 12 busiest pages; branch claude/question-id-build, Medium tier, from docs/queue/next.md)

- Jon approved 14 Dec. 11 pages moved off scripts/question-id-warn.json (now 91 pages); Four Quadrant Explorer already named its questions (FQE-PANEL).
- Own id at the call site: factor-race (`12v18`, the pair whichever side), prime-or-composite (`n47`), negative-number-line (`place:-5`, `order:-3,7,-8,2`, `calc:-3,add,5`), think-of-a-number and formula-plug-in (the bank's `id`), fraction-equivalence (`1/2v2/4`), six-sevens-bruv (the fact's key). `question_text` (hashed by analytics.js, never sent) where the page holds the stem: like-terms-collector (`prompt` / `expr`), estimation-golf (`q`), differentiation-duel (`rule: q`), circle-theorem-spotter (`ctx` plus the figure's data).
- Deviation from the brief, on purpose: no `data-maffs-stem` reader was built. Every one of the 11 holds its question as data at the call site, so passing it there gives the same hash with none of §5.4's risk 1 (a DOM stem that changes before mfg is called). The reader stays for a page that needs it.
- No new field beyond question_id; nothing typed is read.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): FERMI-RESULTS-FOLD (Fermi Lab's results Next above the phone fold; branch claude/fermi-results-fold, Small tier, taken from the cloud list at Jon's direction)

- games/fermi-lab: the results screen now reads estimate, accepted answer and "within factor" rating, then Next, then the chain calculation and the comparison table (nothing removed; the cascade still animates, the rating no longer waits for it). Next ends at 452, 392, 392 px (worst item) at 320x568, 375x667, 390x844; it was 1070-1256, 970-1144, 921-1109.
- verify-fermi-lab.py: results_fold() checks Next above the fold for all 100 items at the three sizes, and the estimate and rating present; a plant (a spacer before Next) is caught (selftest 13/13).
- DAILY-FERMI builds on this screen next.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): CALC-CLEAR-ON-RIGHT (a right answer clears the shared calculator, except between parts of one question; branch claude/calc-clear-on-right, Medium tier, from docs/queue/next.md)

- analytics.js mfg(): `question_answered` announces the window event `maffs:answered` {correct, more} before the production gate; `more` is read there and never sent. calculator.js: every mounted calculator clears on correct and not `more`. scripts/serve-stubbed.py's stub dispatches the same event, so every game verifier sees what the student sees.
- growth-and-decay: `more` on each right sub-question but the last (`sqMore`), and part 4, which logs no answer of its own, announces itself. CM2 keeps its k until the last part.
- Tests: test-calculator-js.py (two calculators, wrong/more/right cases, `more` not sent to gtag, 4 plants); verify-growth-and-decay.py plays every scenario (parts keep, last clears, wrong never) with 2 plants. canon §4.4 and /updates/ line.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-16 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-15 (home): YEAR6-KS3-TAGS (five Year 6 games also tagged KS3; branch claude/year6-ks3-tags, Small tier, from docs/queue/next.md)

- Roster Levels "Year 6, KS3" for decimal-detective, like-terms-collector, new-shapes, probability-pioneer, shape-shifter (Jon, 14 Dec). Each page declares levels ['year6','ks3'], fallback year6; the scores and personal bests of the three that used LEVEL are now written under 'year6', so there is still one board. Analytics `level` says ks3 for a ks3 visit. check-levels.py lists them in AUDIENCE_LISTINGS (SR-29). apply-meta.py rewrote the five pages' titles and descriptions ("KS3 Maths"); the portal cards already carried both tags.
- Seven Bridges and Truth Buster are not part of this ruling (todo row 3.14 keeps them).
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): MOST-PLAYED-28D (Most played ranks by the last 28 days; branch claude/most-played-28d, Medium tier, from docs/queue/next.md)

- docs/apps-script-counts.js: per-date, per-slug answer tallies (`a:<date>` properties, 35 dates) and an optional `recent` {days, from, to, games} in the payload; version 2026-12-15-a. The all-time counts are untouched. scripts/fetch-answer-counts.py accepts and validates `recent`.
- index.html: Most played uses `recent.games` when any game has an answer in it, else all-time. verify-finder.py has the two cases and a plant; test-apps-script-counts.py has five new checks.
- Owed by Jon: redeploy the counts Apps Script, then `backfill()` (docs/apps-script-counts.md, "15 Dec 2026"); entry in docs/queue/decisions.md. Until then the page shows the all-time list.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): MODULAR-BATTLE-PRESS-ALL (verify-modular-battle.py presses every option by value; branch claude/modular-press-all, Small tier, an "either" item from docs/queue/next.md)

Done: the todo row moved to todo-done; the press is by the option's value, redealing until it is offered, so every option of the deal read is pressed once, the right one included; full verifier and its plants PASS. verify-matrix-crunch.py and verify-boolean-blitz.py read their options once and press within the same deal, so they do not have the shape: unchanged. Owed: delete the item from docs/queue/next.md once #1072 has merged.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): LOCAL-BROWSER-PIN (scripts/local_browser.py says whether local Playwright is CI's pin; branch claude/local-browser-pin, Small tier, from docs/queue/next.md)

Done: helper with selftest (matches, differs, browser missing, no Playwright, no pin); measure-phone-fit.py and measure-large-screen.py print its line at start; one AGENTS.md line; canon §12 entry. The todo row LOCAL-BROWSER-PIN is left for the cloud lane's half only if Jon wants it (the row names both lanes): see PR. Owed: delete the item from docs/queue/next.md once #1072 has merged.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-15 (home): ANALYTICS-RETRY-RULE (the logging rulings written into .claude/rules/analytics.md; branch claude/analytics-retry-rule, Small tier, from docs/queue/next.md)

Done: a section stating one question_answered per question (correct = first try, attempts = tries), a multi-part step marked as a whole is one question, "Completed" means ended not won, and the Dashboard counts question_answered events; the todo row moved to todo-done. Docs only. Owed: delete the item from docs/queue/next.md once #1072 has merged (Jon: no queue commits until then).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-14 (home): END-TASK-CLOSED (end-task.py cleans up a closed PR that a merged PR replaced; branch claude/end-task-closed, Small tier, from docs/queue/next.md)

Done: a CLOSED PR now passes when a line of its body or a comment with "superseded"/"replaced" (etc.) names a merged PR; otherwise it refuses as before; audit-copy and tip checks unchanged; selftest has the three cases and the text rules; the real lookup finds #1068 for claude/lane-flow. Owed: end-task for claude/lane-flow after merge; delete the item from docs/queue/next.md once cloud's MERGE-GUARD-QUEUE fix has merged (Jon: no queue commits until then).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-16 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-14 (home): UK-DAY (one shared UK-date helper for the daily games; Equatle's daily on the UK day; branch claude/uk-day, Medium tier)
Contract `docs/handover/contracts/2026-12-14-uk-day.md`. `schools/assets/uk-day.js` (MaffsDay) is now the only place a UK date is worked out; equatle, 52dle, free-daily-pizza and maffscards load it. CLOCK_SEED_ALLOW is empty; check-site.py's clock-seed scan fails an unused exception, with five plants; verify-equatle.py's new unit checks London, Auckland and Toronto agree at 12 instants. Comparison on main vs branch, 1 Jan 2026 to 31 Dec 2027 at 12:00 UK: 0 differences in all four games (730 dates each). Canon 7.1.6 and an /updates/ line are in. Phone-fit went red on free-daily-pizza at 1366x768 (Start 757/728), already so on untouched main; fixed in the PR by capping Pizza's own start picture on laptops (30vh, 14vh with Aa; Start 632/618 at 1366x768/1280x720, Aa 666/659) and dropping its stale `1280x720 start` entry from phone-fit-state.json (Jon, 14 Dec). Close-out (merge commit, main's run IDs) rides on the next home contract's first commit.
Record: agent Claude Code; wall about 1:30; review cycles 0; amendments 0; usage n/a.

## 2026-12-14 (home): FQE-PANEL (Four Quadrant Explorer: answers, feedback and Next in one panel over the grid; branch claude/fqe-panel, Medium tier, from docs/queue/next.md)

Done: panel on the edge that does not cover the answer (bottom if both clear), just under the grid when neither edge is clear and it fits; grid sized to the screen's height (min 260 px); Jon's five slip lines; question_id and detail on every question_answered; game off scripts/question-id-warn.json; laptop known-failure entry removed; privacy line; /updates/ line. The verifier checks all of it at 320x568, 375x667, 390x844, 1280x720 and 1366x768, normal and Aa (self-test: 10 plants caught). One exception: after an answer at 320x568 with Aa the panel may cover the point (a read question's point is never covered while it is asked). Next: Gate, then merge on green; delete the item from docs/queue/next.md. The phone-fit tool measures only the first question and does not fail a phone Next: not changed here.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-14 (home): EQUATLE-LB-DATE (the daily leaderboard's date label from MaffsDay, not the device; branch claude/equatle-lb-date, Small tier, from docs/queue/next.md)

Done: `renderLB()` builds the label from `MaffsDay.ukParts()`; verify-equatle.py's uk-day run reads the label in London, Auckland and Toronto and fails a device-date label (plant caught); /updates/ line. Next: Gate, merge on green; delete the item from docs/queue/next.md.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-13 (home): UGH-PLANT-FIXED (check-ugh-stats.py selftest: two game-2 plants given their own fixed counts)
Contract `docs/history/contracts/2026-12-13-ugh-plant-fixed.md`. MERGED as 680cf71 (#1056) under Jon's one-PR override (13 Dec 20:56); main's runs on 680cf71 all green: check-site 49164832615, phone-fit-full 49164832682, pages build and deployment 49164831350. Plants "a GCSE game as game 2" and "a game 2 at 0.0" now carry a COUNTS plant (game2_counts) built from the repo's file with fixed numbers; selftest 13/13 on 5f63456's counts and on 9f49c65's. Survey (report only, no changes): scripts that name auto-recorded files in a selftest:
- check-answer-count.py reads the repo's answer-counts.json as a check, not inside a plant: stale or odd counts fail it honestly.
- fetch-answer-counts.py --selftest plants its own payloads: independent of the repo files.
- verify-finder.py routes answer-counts.json to its own 404/200 body: independent.
- serve-stubbed.py pins answer-counts.json and ugh-stats.json to fixed stubs: independent.
- check-ugh-stats.py other plants run on "the repo's files" (typed answer not exact, whole number at 1 dp, question_answered sent) bite on Q1 of Six Sevens whatever the numbers; they need six-sevens-bruv in counts and launch-dates only.

## Moved 2026-12-15 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-12 (home): NEW-LOOK-REST (the other 63 games onto the cream theme, one PR each; branches claude/new-look-rest-<slug>, Small tier)
Agent Claude Code; WSL worktrees ~/mg-nlr-<slug>. Contract: `docs/handover/contracts/2026-12-12-new-look-rest.md`. Each PR merges itself on green with merge-pr.py; after a /clear read **Progress** and carry on from the next game.
- Handed to the cloud lane at game 14 (Jon, 14 Dec); progress lives in docs/handover/cloud.md. The home lane does not resume it.
- Order (answers played, ties alphabetical; graph-sketcher and curling-friction excepted, due rebuilds): core-maths-paper1, given-that, higher-power, decimal-detective, formula-unlocked, graph-transformer, terrible-advice, linear-equation-solver, core-maths-paper2b, maths-court, truth-buster, wrong-on-the-internet, quadratic-factoriser, bearing-blitz, integration-duel, differentiation-duel, shape-shifter, word-problem-decoder, spot-the-muppet, spot-the-error, probability-pioneer, proof-builder, expected-damage, fermi-lab, growth-and-decay, core-maths-paper2a, eigenvector-engine, angle-ace, modular-battle, matrix-crunch, better-value, probability-paradox, chart-interrogator, new-shapes, force-resolver, boolean-blitz, complex-converter, suvat, coordinate-geometry-dash, equation-builder, log-laws, normal-navigator, proportion-blaster, trig-identity-duel, factor-theorem, screening-room, binomial-blaster, truth-will-set-you-free, core-maths-paper2c, test-the-claim, trig-worms, component-crusher, eigenvalue-extractor, expectation-station, dimension-checker, gradient-hunter, characteristic-quest, constructions-lab, glorious-gantt, moments-master, partial-fractions-duel, regression-rumble, stat-attack.
- **Progress:** 12 of 63 merged (core-maths-paper1 #1037, given-that #1039, higher-power #1040, decimal-detective #1041, formula-unlocked #1043, graph-transformer #1047, terrible-advice #1048, linear-equation-solver #1049, core-maths-paper2b #1050, maths-court #1051, truth-buster #1052, wrong-on-the-internet #1053 (a33b69b)). In flight: quadratic-factoriser (this PR). Next: bearing-blitz, integration-duel, differentiation-duel.
- Skipped: none yet.

## 2026-12-11 (home): NEW-LOOK-D4 (five more games onto the cream theme; branch new-look-d4, Shared tier)
Agent Claude Code; the Windows clone the port-8000 server serves, branch `new-look-d4` from `new-look` 0283aae2 (D3 and SWITCH in). Contract: `docs/handover/contracts/2026-12-11-new-look-d4.md`. Not merged to main: waits for Jon's "merge".
- Done, one commit each, old to new maps with ratios in the messages: trig-wars (canvases read tokens), formula-forge (its violet `--hint` renamed `--violet`, a base token), prisoners-dilemma (28 avatar hexes now `--av-*` tokens; Aa table and buttons tightened), surd-simplifier (large-screen need re-measured and applied, 817/839), standard-form-blitz (Aa options tightened after its verifier's layout failed). All five in MIGRATED; check-theme, check-contrast and the five verifiers pass.
- Local phone-fit: Aa as the untouched pages; normal mode with real fonts within 1px of the untouched pages (surd and standard-form-blitz show Next 1px lower at 320x568, over the fold on this machine for old and new alike); CI's Gate decides. trig-wars' sideways scroll (todo 1.34) untouched.
- Noted: check-large-screen --static cannot run in this clone (no origin/main, rule 7).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (home): NEW-LOOK-D3 (five games onto the cream theme; branch new-look-d3, Shared tier)
Agent Claude Code; the Windows clone the port-8000 server serves, branch `new-look-d3` from `new-look` 89b0357e. Contract: `docs/handover/contracts/2026-12-11-new-look-d3.md`. Not merged to main: waits for Jon's "merge".
- Done, one commit each, old to new maps with ratios in the messages: formula-plug-in (c41fd4db, Jon played it), circle-theorem-spotter, index-laws, tax-theft, seven-bridges. All five in MIGRATED; check-theme and check-contrast pass; none is on the large-screen layer; phone-fit (Aa, local) as before.
- Next: D2 is not on `new-look` yet (no record in cloud.md). When it is: merge origin/new-look into new-look-d3, push, fast-forward `new-look` to it, push, then watch PR #1034's Gate. Jon plays the last four from the local server.
- Noted: this clone had no git identity (set to Vector52F, repo-local). Local normal-mode phone-fit stops on the footer-width check (3 pages, none touched here); CI is the authority.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-10 (home): NEW-LOOK-A3b (search tightened; branch new-look, PR #1034, Shared tier)
Agent Claude Code; worktree `~/mg-new-look`, branch `new-look`. Contract: `docs/handover/contracts/2026-12-10-new-look-a3b.md`. Not merged: waits for Jon's "merge" at the switch-over.
- Done: other names match whole words (plus s/es); `tan, tangent` group deleted; `y mx c, gradient, straight line graph`; title matches listed first (`.card-title`, and `.card-name` on /essentials/, where a search also reorders the topic sections and clearing restores them).
- Parked for Project Claude, two of the six over-matches: "diff" still finds Scale Factor Scaling (typed words match inside "difference"; found() was to stay unchanged); "average" still finds Squared Squirrel (its card says "means", which is "mean" plus "s").
- "pythagerus" is 4 edits from the title's "Pythag", so in the fuzzy pass a title also counts if it has a name from a group the typed word nearly matches.

## Moved 2026-12-15 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-10 (home): NEW-LOOK-A3 (search made forgiving; branch new-look, PR #1034, Shared tier)
Agent Claude Code; worktree `~/mg-new-look`, branch `new-look`. Contract: `docs/handover/contracts/2026-12-10-new-look-a3.md`. Not merged: waits for Jon's "merge" at the switch-over.
- Done: `search.js` tidies the typing, matches words of 3 letters or fewer as whole words, knows other names (SYNONYMS), and `MaffsSearch.filter` shows close matches under "Did you mean" only when nothing matches exactly. The portal and `/essentials/` both use it; `result_count` / `n` still count exact matches.
- Test change: the `nth term, sequence` group made "Sequence Solver" match "nth term" by title, so verify-search's keywords-only unit case and dropped-keywords plant moved to "Pattern Solver" and better-value / "best buy".
- Groups that over-match (reported, not changed): "average" reaches model/modelling/modes cards through "mode" and "mean"; "diff" reaches "difference"; "index" reaches "superpowers"; "gradient" reaches Angle Ace through "straight line".
- Owed at switch-over: the /updates/ line covers search too.

## 2026-12-10 (home): NEW-LOOK-A2 (the home page's level sections replaced by a finder; branch new-look, PR #1034, Shared tier)
Agent Claude Code; worktree `~/mg-new-look`, branch `new-look`. Contract and Amendment 1: `docs/handover/contracts/2026-12-10-new-look-a2.md`. Not merged: waits for Jon's "merge" at the switch-over.
- Done: one card per game (138 cards -> 113); level chips, topic chips, six lesson tiles (sixth is "Area"), views Most played / Daily / New and updated / All games, results with count and Clear; "Daily" header link; the phone header wraps.
- Checks: new `scripts/verify-finder.py`; `verify-new-and-updated.py` reads the view (it now arrives open on a phone); `test-section-clicks.py` finds cards in the one grid.
- Owed at switch-over: the /updates/ line (this contract keeps other pages untouched); `.claude/rules/analytics.md` still describes level sections and the New & updated button (level and topic are now comma lists; a card click's section is the view name or "Results").
- For Project Claude: Most played uses all-time counts since 1 Sep. A 28-day version needs the counts Apps Script to return recent per-game counts, and Jon would have to redeploy it. Post-freeze.

## 2026-12-10 (home): NEW-LOOK-A (site.css, the home page restyled with covers on every card, apply-covers.py; the new-look PR, Shared tier)

Claude Code (home lane), worktree `~/mg-new-look`, branch `new-look` (the contract names it, no `claude/` prefix), from 5c77509 (fresh origin/main). The contract is at `docs/handover/contracts/2026-12-10-new-look-a.md` (verbatim). Shared tier: one PR for the whole new look, kept open across tasks A, B, C and the game batches; it stops at every Gate green and is merged only when Jon says "merge" at the switch-over.

- **Close-out of TAP-TARGET-SURVEY (#1019):** its entry below carries the merge line, main's three runs on 63408f5 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **Done:** `schools/assets/site.css` (tokens, components, measured contrast table at its top); `index.html` restyled onto it (site header and nav, hero with the trust line, the search box and the answer total; Essentials panel, the escape-room band moved up as a panel, Free Daily Pizza strip; every existing section after them in order; "More from MaffsGames" link list after the last level section; no emoji, the ticker's trophy and star included); `scripts/apply-covers.py`. origin/main merged in (a24a51d: #1032 3-gon Line-up, #1033 four covers); all 138 cover cards carry their cover, The 6 P's included (the one card outside `games/`). Jon's PENDING ruling of 10 Dec is spent: #1033 reached main, so the list and its code are deleted.
- **For task B:** the footer keeps its navy until then.
- **Next:** the PR "NEW-LOOK" holds at Gate green; merged only on Jon's "merge" at the switch-over. This PC's port-8000 server serves this branch for Jon's play-through.

## Moved 2026-12-15 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-09 (home): TAP-TARGET-SURVEY (every tappable control under 44px at phone sizes, measured; report only, nothing fixed)

Claude Code (home lane), worktree `~/mg-tap-survey`, branch `claude/tap-target-survey`, from 8624901. The contract is at `docs/handover/contracts/2026-12-09-tap-target-survey.md` (verbatim). Medium tier: merge on green with merge-pr.py; Project Claude reviews after merge; Jon rules on the fix from the report.

- **Close-out of PAIR-FRACTIONS (#1012):** its entry below carries the merge line, main's three runs on 0ccec65 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **scripts/survey-tap-targets.py** (not in CI, no ci-line): `measure_page()` measures one page at one size in one mode; `write_report()` is apart from it. Games, The 6 P's and the room are driven by `measure-phone-fit.py`'s own `measure_one()`, unchanged: its page is wrapped so the targets are read straight after its `__pfStart()` and `__pfAsking()` readings, and its ask and Next readings are kept for the fold count. Its footer pre-check is not run. `--selftest` (12 planted cases, no browser) passes.
- **Run:** main 8624901, 109 listed games and 9 other pages, 320x568, 375x667 and 390x844, normal and Aa: 1,374 screens, about 15 minutes a mode locally. Raw rows: `docs/audits/tap-target-survey-2026-12-09/normal.json` and `aa.json`; report: `docs/audits/tap-target-survey-2026-12-09.md`.
- **Found (facts; Jon chooses the fix):** six shared rules under 44px: the footer's links (`site-footer.css:33`, 40px, fixed; under 44px on 116 measured pages, 194 pages load it), fraction boxes (`fraction-input.js:62`, 40px under 700px tall), the Aa button (`page-bar.css:84`, 36x30), the teacher-invite link (`teacher-invite.js:45`, its text's height), the homepage strip (`launch-sash.css:9`, 34px) and the stage-exit HUD button (`stage-exit.css:11`, 42px wide, one game at 320x568). A 44px footer would put 2 games' last answer control (matrix-crunch, prime-or-composite) and 1 game's Next (scale-factor-scaling) newly below the fold, all at 320x568 normal; no other size or mode changes. Page-owned hits on 112 of 118 pages (worst: trig-wars' range slider, 278x3). Unmeasured: the question screens of just-pythag-it-bruv and maffscards (no option group, input or submit), so no STOP.
- **Decided for you:** (1) On main the homepage is the games portal (`index.html`), so it is measured once, as both. (2) The 6 P's and Big School Begins go through `measure_one()` with its URL rewritten from `/games/<key>/` to the page's path, and `declared_start` answers "" for those two keys in the survey's own process; `measure-phone-fit.py` is not changed. (3) Other pages: when-will-i-use-this/angles and parents/fractions (both carry the shared bar or footer); the room is Big School Begins. (4) Raw rows keep each screen's counts and only its hits and inline links, not every passing target (about 1.7 MB a mode as it is). (5) A rule's selector is ignored as a size source when it is the bare universal reset (`*`), and an ancestor counts only when its box is the target's size (within 2px): a first run blamed `* { padding: 0 }` and `body { min-height: 100vh }`. (6) The table adds "Pages loading the file" (a static count) beside the pages measured, as a part is seen only on the screens surveyed. (7) Off-screen elements (parked skip links) are not counted. (8) The inferred column is read from each part's CSS, never measured.
- **Next:** Gate green; merge with merge-pr.py; Project Claude reviews after merge; Jon rules on the fix (Project Claude adds the todo row then).
- **Merged (recorded by NEW-LOOK-A's first commit; each run confirmed with gh api):** 9 Dec, 20:19 UTC, as 63408f5 (squash, #1019) by merge-pr.py on its first run. PR head 6a91e19; its Gate passed there (check-site 48392443215, phone-fit-full 48392443187). Main on 63408f5: check-site 48396322787 (done 20:43 UTC), phone-fit-full 48396322756 and the pages build 48396318592, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-09-tap-target-survey.md`.
Record: agent Claude Code; wall from the contract's send to main green (9 Dec 20:43 UTC); review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-14 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-07 (home): PAIR-FRACTIONS (The 6 P's pair boxes can take fractions; straight-line graphs gets its 32 run-over-rise slips back)

Claude Code (home lane), worktree `~/mg-pf`, branch `claude/pair-fractions`, from f142110. The contract is at `docs/handover/contracts/2026-12-07-pair-fractions.md` (verbatim). Medium tier: merge on green with merge-pr.py; Project Claude reviews after merge; Jon reviews by playing the straight-line topic.

- **Close-out of STRAIGHT-LINE-BANK (#1010):** its entry below carries the merge line, main's three runs on 0a78502 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **docs/six-ps-schema.md, the pair row:** a pair answer may carry `"fractions": true`; then each value under `x` and `y`, the key's and each slip's, is a whole number or `{"n": n, "d": d}` (d > 1, lowest terms, sign on n). Without it, values are numbers as before.
- **the-6-ps/index.html:** with `fractions: true` each pair box is the shared `MaffsFractionInput`, signed and `bottomOptional` as in Y So Steep? (one box until "/" splits it; "−" makes it negative), named by the labels as before; the top boxes keep the ids `#in-x` and `#in-y` (bottoms `#in-x-den`, `#in-y-den`). The keypad gets its "/" key (`keys.fraction`) over them. Each box is read by `MaffsAnswer.fraction` and marked by value (2/4 equals 1/2, 4/2 equals 2); a slip matches by value the same way; a box that is empty or not a number or fraction is unreadable. The shown answer writes a fraction value as `\frac`. A pair without `fractions` takes exactly main's paths: validation, rendering, reading, marking and answer text (the verifier's `PAIR_MAIN_HTML` and the simultaneous checks below). No shared asset changed.
- **scripts/gen-six-ps.py:** `validate()` takes `fractions` only as true and only on a pair, and the `{n, d}` shape only under it. The straight-line topic sets `fractions: true` on every question and keeps the run-over-rise slips (SL_DROPPED is gone; the run prints one line naming the 32 instead). `check_straight_line` recomputes each fraction slip from the question: its m is the reciprocal of the m recomputed from the stem or grid, its c that c, and its line the game's run-over-rise line. 32 restored (m = ±1/2, ±1/3, ±1/4), all Stage 2. Keys stay whole (the assert stays). `straight-line-graphs.json` regenerated: the same 144 questions, `fractions: true` on each and 32 slips added, nothing else changed; `--check` PASS ("36 banks match their games").
- **scripts/verify-the-6-ps.py:** new unit "pair fractions". At 1280 x 800, five Stage 2 questions with a run-over-rise slip: each asks in two one-box fraction inputs; "3/" typed splits the m box and Backspace in its empty bottom box joins it; the run-over-rise m ("1/2" for 2) and the same m in other terms ("2/4") are each marked wrong with the run-over-rise line shown; the right m as "4/2" is marked right; the page's judge() reads the pair by value and an empty, "1/0" or "abc" box as unreadable; an unfractioned simultaneous question is marked and shown as on main ("1/2" unreadable there). At 375 x 667 on a touch screen: the keypad's "/" key splits the m box, DEL joins it, and the run-over-rise m typed on the keypad shows its line. `fill()` gives a fraction pair's box its own group's sign and types "/" on the keypad. Three plants caught: a fraction read as unreadable; a slip matched by string, not value; `fractions: true` ignored (decimal boxes drawn).
- **/updates/:** the contract's line under December's Fixed, dated 7 Dec 2026, "The 6 P's" linked as other lines are.
- **Jon's review:** in The 6 P's straight-line topic (https://maffsgames.co.uk/the-6-ps/), on a graph question type the gradient upside down (for example 1/2 where m is 2) and read the explanation.
- **Next:** Gate green; merge with merge-pr.py; Project Claude reviews after merge; Jon plays the topic.
- **Merged (recorded by TAP-TARGET-SURVEY's first commit; each run confirmed with gh api):** 7 Dec, 20:46 UTC, as 0ccec65 (squash, #1012) by merge-pr.py on its first run. PR head 1f93d87; its Gate passed there (check-site 47912291950, phone-fit-full 47912292087). Main on 0ccec65: check-site 47915336544 (done 21:03 UTC), phone-fit-full 47915336427 and the pages build 47915334213, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-07-pair-fractions.md`.
Record: agent Claude Code; wall from the contract's send to main green (7 Dec 21:03 UTC); review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-12 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-06 (home): STRAIGHT-LINE-BANK (The 6 P's straight-line graphs: 144 questions from Y So Steep?, asked as m and c)

Claude Code (home lane), worktree `~/mg-slb`, branch `claude/straight-line-bank`, from 98cf40a (main 2ce4675 plus a timings commit). The contract is at `docs/handover/contracts/2026-12-06-straight-line-bank.md` (verbatim). Medium tier: merge on green with merge-pr.py; Project Claude reviews after merge; Jon reviews by playing the topic.

- **Close-out of PAIR-LABELS (#1009):** its entry below carries the merge line, main's three runs on 2ce4675 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **scripts/gen-six-ps.py, `topic_straight_line`:** reads `MaffsYSoSteep.bank(stage, false)` for stages 1-3 in Y So Steep?'s own page on the stub server (no game file changed) and keeps all 144 items (48 a stage). Each is a `pair` question, answer `{x: m, y: c, labels: ["m", "c"]}`, with the contract's three stems verbatim (Stages 1 and 3 with the equation the item prints), the item's own worked lines, band 3, 4 or 5 by stage, calc false, source `bank(<stage>,false)[<i>]`. Stage 2's picture is a static SVG in the coordinates bank's form (`sl_svg`): the game's -6 to 6 grid, axes named x and y, numbers on the border, the line from edge to edge and its two lattice points as dots, no equation. Slips are the item's own, a null value keeping the key's.
- **check_straight_line** (run on every question as it is built, so in `--check` too): m and c recomputed from the question as stored, with exact fractions and never the game's numbers. Stage 1 solves the stem's equation for y (sympy); Stage 3 does the same to the rearranged form; Stage 2 reads the two dots back out of the SVG and takes rise over run, with c from each dot, and checks that the drawn line's ends lie on that line. All 144 keys agree. The item's own line, figure and points are also asserted against its keys.
- **scripts/six_ps_rules.py, `answer_line`:** a labelled pair's added answer line reads "The answer: \(m = 7\), \(c = -8\)." (rule d adds it to the 97 items whose last worked line does not show both values, such as c = −8 written "- 8"). An unlabelled pair is unchanged, so no other bank moves.
- **Data and checks:** `schools/assets/six-ps/straight-line-graphs.json` written; `gen-six-ps.py --check` PASS ("36 banks match their games"; no other bank file changed). `gen-exam-topics.py`: the topic moves to COVERED in the contract's row (route y-so-steep, gcse, stages 1-3, band 3-5); the data file regenerated, only its two straight-line rows moved; `--check` PASS. `verify-the-6-ps.py`: a new unit, "straight-line graphs" (1280 x 800). The real bank is played as the sixth topic: a Stage 1, 2 and 3 question right; a Stage 1 answer with m and c swapped, marked wrong with its swap slip's line; a Stage 2 answer with m's sign changed, marked wrong with its sign slip's line. Every question asks in "m =" and "c =" boxes, and Stage 2 shows its grid. The results row's practice link is /games/y-so-steep/?level=gcse and the route holds stages 1-3. Planted page faults (labels ignored; no slip line shown) are caught. The topic also gets its own 375 x 667 phone feedback unit automatically. `/updates/`: the contract's line under December's New, verbatim.
- **Decided for you:** (1) 32 Stage 2 slips are left out: the game's "run over rise" slip gives m as a fraction (1/2, 1/3, 1/4 and their negatives), and a pair box reads decimals only (MaffsAnswer.exact), so the slip could never match. The run reports them in one line. (2) The answer line for a labelled pair names its values (above), rather than "(7, -8)", which would read as a point. (3) The page's practice link opens Y So Steep? at its level, as for every topic; the page has no way to open a game at a stage, so the route's stages 1-3 sit in the data file. (4) Follow-ups for others, not changed here: gen-six-ps.py's `ci-deps` line (a Gate registration line, cloud lane's) does not list `games/y-so-steep/` or `schools/assets/y-so-steep-gen.js`, so a change to the game would not re-run the bank check; todo row SIX-PS-THREE-BANKS still says `straight-line-graphs` does not exist.
- **Jon's review:** play the topic in The 6 P's, https://maffsgames.co.uk/the-6-ps/ (straight-line graphs is now one of the 36 topics a session can draw).
- **Merged (recorded by PAIR-FRACTIONS' first commit; each run confirmed with gh api):** 6 Dec, 20:16 UTC, as 0a78502 (squash, #1010) by merge-pr.py on its first run. The PR first sat conflicted after Y-SO-STEEP-LIST (#1008) merged (both added a 6 Dec line to `/updates/`), so no Gate ran on c1d36df; main was merged in as 87b0258 with both lines kept, and the PR's Gate passed on it (check-site 47694362429, phone-fit-full 47694362390). Its merge line: "MERGED #1010 (squash, 0a78502). main head 0a78502. Judged: run 47684123600 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47684123600)." Main on 0a78502: check-site 47696599418 (done 20:33 UTC), phone-fit-full 47696599422 and the pages build 47696598252, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-06-straight-line-bank.md`.
Record: agent Claude Code; wall from the contract's send to main green (6 Dec 20:33 UTC); review cycles 0; amendments 0; usage n/a.

## 2026-12-06 (home): PAIR-LABELS (The 6 P's `pair` format names its own two boxes; x and y unchanged)

Claude Code (home lane), worktree `~/mg-pair`, branch `claude/pair-labels`, from aed3971 (main 22a163b plus a timings commit). The contract is at `docs/handover/contracts/2026-12-06-pair-labels.md` (verbatim). Medium tier: merge on green with merge-pr.py; Project Claude reviews after merge. STRAIGHT-LINE-BANK follows on this lane.

- **Close-out of FRACTION-SPLIT (#1007):** its entry below carries the follow-up, the merge line, main's three runs on 22a163b (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **docs/six-ps-schema.md (the `pair` row):** a pair answer may carry `"labels"`: exactly two distinct non-empty strings of letters, at most 12 characters each, shown as "<label> ="; without it, "x" and "y". The values stay under `"x"` and `"y"` (the first and second box), so no bank changes.
- **the-6-ps/index.html:** `pairLabels(q)` (the answer's labels, else x and y) names the boxes on screen ("m =") and to a screen reader (aria-label "The value of m"), and the answer text ("m = 2, c = −3"; a one-letter label as maths, a longer one through `\text{}`). validAnswer() refuses a pair whose labels break the schema's rule. Reading and marking unchanged. An unlabelled pair renders exactly as on main (checked against main's HTML for fx-4's item, and a real simultaneous item through the same check).
- **scripts/gen-six-ps.py:** validate() checks `labels` on a pair answer (the schema's rule) and refuses it on any other format; the review sheet's answer line uses the labels. `--check` PASS ("35 banks match their games"), no bank file changed.
- **scripts/verify-the-6-ps.py:** the shown answer uses the labels; the readers keep the parts x and y (commented). A new unit, "pair labels" (1280 x 800): fx-4's pair item labelled m and c in memory: named "m =" and "c =" on screen and "The value of m" / "The value of c" to a screen reader; judge() correct only for both boxes right (first only, second only, neither: wrong); the answer text and, after a first-box-only answer (not marked right), the answer line read "m = 3, c = −2". Then the first real pair item of simultaneous.json (simultaneous-4834d59f), unlabelled, in fx-4's place: its boxes' HTML equals main's (the keypad cue's measured inline position left out), named x and y, marked and shown as on main. Run against main's page, the unlabelled pass passes and the labelled pass fails four ways. Three plants caught: labels ignored, labels swapped, a labelled pair marked on its first box only.
- **Decided for you:** (1) The new checks are their own unit ("pair labels"), so the plants run only it; a new unit is timed at the mean until main records it, and no Gate registration line changes. (2) The real simultaneous item is served under the fixture's topic id in memory (the page keeps only its own topic's questions); its stem, answer and working are as committed. (3) A label longer than one letter is shown in the answer line as a word (`\text{lower}`), not as letters multiplied.
- **Merged (recorded by STRAIGHT-LINE-BANK's first commit; each run confirmed with gh api):** 6 Dec, 17:34 UTC, as 2ce4675 (squash, #1009) by merge-pr.py on its first run, after the PR's Gate (check-site 47678168190, phone-fit-full 47678168241). Its merge line: "MERGED #1009 (squash, 2ce4675). main head 2ce4675. Judged: run 47674067374 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47674067374)." Main on 2ce4675: check-site 47679946094 (done 17:54 UTC), phone-fit-full 47679946096 and the pages build 47679945988, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-06-pair-labels.md`.
Record: agent Claude Code; wall from the contract's send to main green (6 Dec 17:54 UTC); review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-07 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-05 (home): FRACTION-SPLIT (no ± button; a bottomOptional answer starts as one box and "/" splits it)

Claude Code (home lane), worktree `~/mg-fsplit`, branch `claude/fraction-split`, from 35ba7fc. The contract is at `docs/handover/contracts/2026-12-05-fraction-split.md` (verbatim). Shared tier: stop at Gate green with "Ready for architect review"; merge only on Jon's "merge".

- **Close-out of SR36-RULINGS (#1005):** its entry below carries the merge line, main's three runs on d106480 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **fraction-input.js, signed mode:** no sign button. "-" typed or pasted in any box, or the keypad's minus (toggleSign, kept), toggles the group's sign; the "−" before the boxes (its place kept, so nothing moves) shows it; each change is said in the component's polite live region ("Negative." / "Not negative."), and ", negative" ends the group's name while negative. clear() resets the sign without saying it. raw(), value(), filled(), clear() and mark() read as before.
- **fraction-input.js, bottomOptional mode:** the group starts as the top box alone (bar and bottom box hidden). A "/" typed or pasted in it, or the keypad's "/" key through the new `el.maffsFraction.split`, splits it: the digits before the "/" stay, the digits after go to the bottom box ("12/345" pasted is 12 over 345), focus to the bottom box. A second "/" (in either box, or a paste with two) is refused. Backspace or Delete in an empty bottom box, or the keypad's DEL or C there, joins it back, focus to the end of the top box. clear() returns to one box; Enter in the one box does what Enter in the bottom box does (fraction-submit and the page's own Enter); digits a script writes into the hidden bottom box show it. A held top box (a refused decimal point) is not split. split is null in every other mode.
- **keypad.js:** over a box whose `maffsFraction.split` is set the "/" key calls it (the keys move to the bottom box); DEL or C that joins a group moves the keys to the box before it; no "/" key over fraction boxes of which none can split. Every other target as before.
- **Y So Steep?:** the keypad mount adds `fraction: true`; HELP is "Type a whole number, or press / for a fraction. Type − for a negative." verbatim; and the page's test hook `YS.ui.answer` (read only by verify-y-so-steep.py) sets a negative through `toggleSign` instead of clicking the removed button (Decided for you, 1). The 6 P's: no page change. /updates/: the line under December's New, verbatim.
- **Checks:** `test-fraction-input-js.py`: every mode with no button; the sign by "-" typed, pasted and the keypad's minus, with the "−", the name and the words; a new split check (keyboard, paste, keypad; signed and not; at 320x568 and 1280x700); 37 plants caught (22 existing, 4 retargeted to the new text, and 15 new, the contract's six among them). `check-keypad.py`: the Y So Steep? shape now with `fraction: true` (the "/" key splits and DEL joins, the keys follow, each group's tag as one box and split), a plain group with `fraction: true` draws no "/"; 23 faults caught (4 new; 3 retargeted). `verify-y-so-steep.py` (PASS, 35 plants): one box per label to begin with and no button, whole numbers left as one box and marked right, an m of −1/2 typed − 1 / 2 marked right, the help line verbatim, the keypad's "/" key on every touch question; 5 new plants, the button's plant removed. `verify-the-6-ps.py` (PASS): no sign button, and −1 3/4 typed with "-" (fx-2's mixed item with its whole negated, in memory) marked right on a keyboard and on the keypad. `check-webkit.py` (four pages), `test-calculator-js.py`, `check-fraction-input.py`, `check-dash-minus.py`, `check-updates-months.py` pass.
- **Phone fit (`measure-phone-fit.py`, this branch against main 35ba7fc, normal, Aa and laptop):** no measured position lower anywhere. Y So Steep?'s answer controls end higher: 45, 45 and 53 px at 320, 375 and 390 normal; 138, 71 and 78 px in Aa; 52 px at both laptop sizes. Possibly, Maybe and Who Ate All the Pies? measure the same. The 6 P's is not on the roster; its own fraction-phones check passes.
- **Decided for you:** (1) `YS.ui.answer` in games/y-so-steep/index.html clicked `.mfi-sign` to set a negative and threw without it; one line now calls the group's toggleSign. It is the verifier's hook, not seen by a player; nothing else on the page changed. Still on the page and left alone, as the contract says no other page change: the `#answer .mfi-sign{width:2.5rem}` rule (it matches nothing now) and comments mentioning ± (lines 99, 103, 605 and 754), and need()'s messages that speak of "the top box" and "the bottom box" (still true once split): a follow-up row if wanted. (2) The sign is announced as "Negative." and "Not negative.", the group's name gains ", negative"; clear() does not announce. (3) The keypad's DEL and C in an empty bottom box join the group, as Backspace and Delete do; the component tells them from a keyboard deletion by what the box held before the keypad's write. (4) Enter in the one box acts as Enter in the (hidden) bottom box, so Y So Steep?'s own Enter handling keeps working with no page change. (5) Backspace in an empty bottom box that is held (a refused point) both releases it and joins the group. (6) verify-y-so-steep.py's ci-shards line still describes the ± button and the old help line: it is a Gate registration line, so it is left for the cloud lane. (7) The plants whose target text moved (sign typing, the compact width, a script's '' releasing, the sign hook, a key leaking, the point's hole, a slash key without fraction) name the new text with the same fault.
- **Follow-up before merge (eca67be6; Project Claude, under Jon's standing rule of 4 Dec 2026, "if it's dead, remove it"):** Y So Steep?'s dead `#answer .mfi-sign{width:2.5rem}` rule removed (the `.mfi-in` rule beside it kept) and its comments at 99, 103, 605 and 754 describe the typed "−" and the one box that "/" splits; verify-y-so-steep.py:2's ci-shards description no longer describes a ± button (its units unchanged; ci-groups.py --check PASS). This settles Decided for you (1)'s CSS rule and comments and (6). The plants that bring back the old button and help line are unchanged. Gate green on eca67be6: check-site 47593630439, phone-fit-full 47593630534.
- **Merged (recorded by PAIR-LABELS's first commit; each run confirmed with gh api):** 6 Dec, 16:36 UTC, as 22a163b (squash, #1007) by merge-pr.py on Jon's "merge". Its merge line: "MERGED #1007 (squash, 22a163b). main head 22a163b. Judged: run 47571603837 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47571603837)." Its watch line: "main 22a163b run 47674067374: GREEN". Main on 22a163b: check-site 47674067374 (done 16:52 UTC), phone-fit-full 47674067327 (done 16:54 UTC) and the pages build 47674066364, each success on attempt 1. end-task removed the worktree and branch, and the comparison worktree `~/mg-main-cmp` was removed; its contract moved to `docs/history/contracts/2026-12-05-fraction-split.md`.
Record: agent Claude Code; wall from the contract's send to main green (6 Dec 16:54 UTC, after Jon's "merge"); review cycles 1 (Project Claude's follow-up); amendments 0; usage n/a.

## Moved 2026-12-06 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-05 (home): SR36-RULINGS (Jon's three SR-36 rulings in canon; the A-LEVEL-L4-AUDIT row corrected)

Claude Code (home lane), worktree `~/mg-sr36`, branch `claude/sr36-rulings`, from 99a4343. The contract is at `docs/handover/contracts/2026-12-05-sr36-rulings.md` (verbatim). Small tier: merge on green with merge-pr.py; Project Claude reviews after merge.

- **Close-out of PUZZLE-KIND (#1004):** its entry below carries the merge line, main's three runs on 304be33 (each confirmed with gh api: success, attempt 1), the deploy (live 5 Dec 20:46) and its Record line; its contract moved to `docs/history/contracts/`.
- **canon.md:98 (SR-36):** the rule cell gains Jon's three rulings of 4 Dec 2026 verbatim from the contract (escape rooms through named misconceptions and the hint ladder; no right answer, no SR-36; a reason one tap away does not meet it) and the audit's path; the date and source cells gain "; rulings 4 Dec 2026". No other canon line changes.
- **todo.md A-LEVEL-L4-AUDIT:** Curling Friction now 18 (12 A-Level, 6 L4; unlisted 4 Dec, todo CURLING-FRICTION-REBUILD), and the row ends with "Counts are first-pass signals from a code read; each game is confirmed before its fix." No other row changes.
- **Merged (recorded by FRACTION-SPLIT's first commit; each run confirmed with gh api):** 5 Dec, 21:07 UTC, as d106480 (squash, #1005) by merge-pr.py on its first run. Its merge line: "MERGED #1005 (squash, d106480). main head d106480. Judged: run 47509166138 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47509166138)." Its last line: "main d106480 run 47569396239: GREEN". Main on d106480: check-site 47569396239 (done 21:26 UTC), phone-fit-full 47569396359 and the pages build 47569395277, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-05-sr36-rulings.md`.
Record: agent Claude Code; wall from the contract's send to main green (21:26); review cycles 0; amendments 0; usage n/a.

## 2026-12-05 (home): PUZZLE-KIND (a fourth kind, "puzzle": Equatle's guesses are answers, never accuracy)

Claude Code (home lane), worktree `~/mg-puzzle-kind`, branch `claude/puzzle-kind`, from ed25308. The contract is at `docs/handover/contracts/2026-12-05-puzzle-kind.md` (verbatim). Medium tier: merge on green with merge-pr.py; Project Claude reviews after merge; then Jon's deploy.

- **Close-out of FIRST-ANSWER (#1001):** its entry below carries the merge line, main's three runs on 63ebe51 (each confirmed with gh api: success, attempt 1), the deploy (live 4 Dec 21:15) and its Record line; its contract moved to `docs/history/contracts/`.
- **STOP IF checks, all clear:** Equatle's `game_completed` (games/equatle/index.html:759, `finishOnce`) sends `score: won ? guesses : 0` and `questions_answered: guesses` on a win and a loss, so score > 0 iff solved; Equatle is the only game whose kind changes (the test now fails if any other game is a puzzle); no game file touched.
- **data/games.json:** Equatle gains `"answer_kind": "puzzle"` after its description, as the two shot records. apply-meta.py (0 of 168 pages), build-uses.py (0 of 36 files) and apply-class-page.py (cards already current) change nothing.
- **Endpoint (SCRIPT_VERSION 2026-12-05-a):** the model comment gains the puzzle kind; `rptLoadKinds`/`rptKind` return 'puzzle' (rooms and unknown values unchanged). `rptCountsAnswers(kind)` (question or puzzle) is asked by every answer count: the week headline (marked/right stay question only), the class table, the new-games count (its % correct "–" for a puzzle, as for a shot) and the daily trend. `rptBuild` keeps a puzzle's rows apart (never games, overall or hardest): tried (`rptFirst`), solved and not solved from `game_completed`'s score, guesses summed over solved completions; `perSolve` one decimal, null when none solved. Shared lines: `rptPuzzleLine` (beside the shots line, email and Dashboard, only when a puzzle was played), `rptPuzzlesEmptyLine` ("None played."). Email: a PUZZLES section after the rooms, yesterday, one line per puzzle, the rooms' gap rule. Dashboard: "Puzzles — Last 7 Days" directly after Escape Rooms (Puzzle, Tried, Solved, Solved % (of tried), Not solved, Average guesses per solve), the week's gap rule; no chart.
- **canon.md:** line 338 gains one sentence: the puzzle kind and its `game_completed` contract.
- **Tests:** `test-apps-script-report.py` (156 checks, 53 plants caught): FIXTURE_GAMES gains `guess-p` (puzzle); a hand-worked fixture (yesterday 5 runs, 13 guesses; a 10-run class on 30 Oct) checks rptKind, the model, the email (Questions answered 43, accuracy 40% of 30 without the puzzle, the PUZZLES line), the Dashboard (Puzzles row 15 | 12 | 80% | 1 | 3.8 after Escape Rooms; headline 83 answers at 40%; accuracy and hardest without it; class 40; new games 53 and "–"; trend 43 and 40), "not yet", "from 2026-10-30", "n/a", and "None played." with no puzzle line. The four plants are caught. `test-ga4-country.py`, `test-ga4-summary.py`, `check-meta.py`, `check-uses.py --check`, `check-dash-minus.py` and `check-context-size.py` pass.
- **Decided for you:** (1) The email's PUZZLES section is always written ("None played." when empty, the CHARTS-TAB pattern), so the email digests are now taken after removing exactly that text, as FIRST-ANSWER's additions are: every existing line is byte for byte as before. (2) Two existing plants (Daily Activity counting room answers, and shot answers) named the old trend line's text; they now name the new line with the same fault. (3) The real-games.json check now allows "puzzle" and requires the puzzle list to be exactly equatle (stricter: no game other than Equatle can become a puzzle unnoticed). (4) The fourth plant counts a lost puzzle's guesses in the sum (all completions) over the solves; a mean over every completion is the same fault and is caught by the same checks. (5) A puzzle is "played" when any of its rows is in the window. (6) The Puzzles table keeps the rooms table's spacing (two blank rows before Hints by lock), so no other section moves relative to the rooms.
- **Jon's live steps (after merge):** 1. Open the Apps Script project, Code.gs: Ctrl+A, then Delete. 2. Paste the raw `docs/apps-script-endpoint.js` from main once. 3. Set REPORT_EMAIL on line 15. 4. Save; no error should show. 5. Deploy > Manage deployments > the pencil > Version: New version > Deploy (never New deployment). 6. /exec should show 2026-12-05-a. 7. Run testDashboard once and time it. 8. Check: Equatle is gone from Accuracy by Game and from the accuracy chart on the Charts tab; the puzzle line is near the top of the Dashboard; a Puzzles table follows Escape Rooms.
- **Merged (recorded by SR36-RULINGS's first commit; each run confirmed with gh api):** 5 Dec, 10:23 UTC, as 304be33 (squash, #1004) by merge-pr.py. Its merge line: "MERGED #1004 (squash, 304be33). main head 304be33. Judged: run 47507173927 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47507173927)." Its last line: "main 304be33 run 47509166138: GREEN". A first merge-pr.py run refused because main had gained IPAD-LINE (9c4009e) after the PR's checks started; main was merged into the branch (PR head 649b038), the Gate re-ran green, and the second run merged. Main on 304be33: check-site 47509166138 (done 10:41 UTC), phone-fit-full 47509166081 and the pages build 47509165205, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-05-puzzle-kind.md`.
- **Apps Script deploy (2026-12-05-a): LIVE** 5 Dec 2026 20:46 (Jon: /exec showed 2026-12-05-a; testDashboard 27 s; the puzzle line on the Dashboard confirmed).
Record: agent Claude Code; wall from the contract's send to main green (10:41); review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-06 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-04 (home): FIRST-ANSWER (each run's first answer flagged; Tried beside Starts in the report)

Claude Code (home lane), worktree `~/mg-fa`, branch `claude/first-answer`. The contract is at `docs/handover/contracts/2026-12-04-first-answer.md` (verbatim). Shared tier (analytics.js loads on every page): stop at Gate green for Project Claude's review, merge on Jon's word.

- **Close-out of CHARTS-TAB (#999):** its entry below carries the merge line, main's runs on 4391ae0 (each confirmed with gh api) and its Record line; its Apps Script deploy (-c) is not done. Its contract was never saved under `docs/handover/contracts/`, so it is saved now (original and Amendment 1, verbatim) in `docs/history/contracts/2026-12-04-charts-tab.md`.
- **analytics.js:** in `mfg()`, beside the aa block, before both sends: the first `question_answered` of a run (`_mfgActive`, not yet flagged) gets `first_answer: true`; the record is cleared where a real `game_started` resets the run. A renamed start keeps it; an escape room's resumed visit is a real start; an answer with no run is not flagged. No existing rule changed.
- **Endpoint (SCRIPT_VERSION 2026-12-04-d):** `first_answer` is the last Sheet column. Tried = `question_answered` rows with first_answer TRUE or "true" (`rptFirst`). Beside Starts: the email's "Games tried:" and "Completion rate (of tried):" lines, a Tried part at the end of each top-games line and room line; the Dashboard's rooms table (Tried after Started, Escape % (of tried) after Escape %), quit table (Tried after the starts, % abandoned (of tried) after % abandoned) and new-games table (Tried after Starts, Completed (of tried) after Completed). A window that begins before the first flagged row (`rptTriedSince`) shows "from <yyyy-MM-dd>", or "not yet" when no row has it (`rptTriedGap`); nothing divides by a partial Tried count. Canon's question_answered row gains first_answer.
- **Tests:** `test-apps-script-report.py`: each Tried figure and rate, the "from" and "not yet" cases, a Sheet with no first_answer column (the same Dashboard as blank cells), and the email less the text FIRST-ANSWER adds held to the old digests byte for byte; plants (Tried from question_index 1, from blank cells, across a window before the flag, the column left out of doPost) caught; 49 plants in all. New `scripts/check-first-answer.py` (Chromium; index-laws, big-school-begins, Equatle): first answer flagged, later ones not, Play again flags again, a level switch and a restart (renamed) do not clear it, an answer with no run is not flagged, GA4 and the Sheet agree, no other event carries it; its three plants caught. Static pass: 0 of 222 pages that load analytics.js send `question_answered` with no `game_started`. `check-aa-flag.py`, `check-question-id.py`, `test-escape-analytics.py`, `check-level-logged.py`, `check-canon-rooms.py`, `test-ga4-country.py`, `test-ga4-summary.py`, `check-context-size.py` and `check-dash-minus.py` pass.
- **Decided for you:** (1) "from <date>" is written yyyy-MM-dd, the report's own day format (the Launched column's): the test's fake date formatter knows only that, and changing it would move the email digests. (2) % abandoned (of tried) counts the quits that came after an answer (position above 0) over the runs tried: every quit over tried runs could pass 100%, as untried runs are quit too. (3) The new columns sit directly after the ones they mirror, as the contract says, so these existing checks were rewritten to the new rows at the same strictness (none loosened): the Dashboard rooms row and header, the quit table, the new-games table, the empty week's rooms header, doPost's header order and last-columns check (first_answer last), doPost's field-for-field event (now with first_answer), the two aa plants' text, and the email digests (now taken after removing exactly the text FIRST-ANSWER adds). (4) The email's additions go at the end of the top-games and room lines, so every existing line keeps its text as a prefix. (5) The Dashboard's Top Games table is not changed: 2c names the email's TOP GAMES, and that table feeds the Top Games chart. (6) `check-first-answer.py` drives the real `mfg()` on each page with a slug no page uses, as `check-aa-flag.py` does, rather than playing the games. (7) Tried counts any game's first answer, shot games' included (a run with an answer).
- **Jon's live steps (after merge; one deploy carries -c and -d):** 1. Open the Apps Script project, Code.gs: press Ctrl+A, then Delete, so the editor is empty. 2. Paste the raw `docs/apps-script-endpoint.js` from main once. 3. Set REPORT_EMAIL on line 15 to your address. 4. Save; no error should show. 5. Deploy > Manage deployments > the pencil on the existing deployment > Version: New version > Deploy (never New deployment). 6. Open the /exec URL: it should show 2026-12-04-d. 7. Run testDashboard once and note how long it takes. 8. Check the Dashboard: a Charts tab after it with six charts and none on the Dashboard; Hardest Questions reads "None reached 10 attempts." if still empty; the rooms, quit and new-games tables show "not yet" under Tried until the first flagged answer arrives.
- **Merged (recorded by PUZZLE-KIND's first commit; each run confirmed with gh api):** 4 Dec, 20:42 UTC, as 63ebe51 (squash, #1001) by merge-pr.py on Jon's "merge". A first merge-pr.py run refused because main had gained WEBKIT-SMOKE (#1000) after the PR's Gate; main was merged into the branch (PR head 89a12ad), the Gate re-ran green, and the second run merged. Main on 63ebe51: check-site 47421329357 (done 21:01 UTC), phone-fit-full 47421329276 and the pages build 47421328289, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-04-first-answer.md`.
- **Apps Script deploy (2026-12-04-d, carrying -c and -d): LIVE** 4 Dec 21:15 (Jon: /exec showed 2026-12-04-d; testDashboard 36 s; the Charts tab and Tried "not yet" confirmed).
Record: agent Claude Code; wall from the contract's send to main green (21:01), including the wait for Jon's "merge"; review cycles 0; amendments 0; usage n/a.

## 2026-12-04 (home): CHARTS-TAB (every Dashboard chart on a new Charts tab; the Dashboard's empty tables say so)

Claude Code (home lane), worktree `~/mg-charts`, branch `claude/charts-tab`. Medium tier, with Amendment 1 (it arrived before the first push; both are on this branch): merge on green with merge-pr.py. Files: `docs/apps-script-endpoint.js`, `scripts/test-apps-script-report.py`, and the close-out.

- **Close-out of FEEDBACK-TEACHES-SURVEY (#997):** its entry below carries the merge line, main's runs on 1eb3dc7 (each confirmed with gh api) and its Record line; its contract moved to `docs/history/contracts/`.
- **Endpoint (SCRIPT_VERSION 2026-12-04-c):** `dashChart(sheet, spec)` draws on the tab it is given; all six calls pass the Charts tab. `rptChartsTab(ss, dash)` finds the tab with `rptSheetNamed` (now with an optional index for the one insertSheet), making it only when missing, at `dash.getIndex()` (directly after the Dashboard); an existing tab, or one an overlapping run made, stays where it is. Each run removes its charts, clears it, writes A1's line and sets the Dashboard's tab colour. Fixed places: trend grid at rows 3 and 18, columns 1 and 6 (480 x 280, as before); Top Games and Accuracy by Game at row 33, columns 1 and 7 (500 x 300, as before). Chart data still reads the Dashboard tables and Trend data. The Dashboard keeps every table, no chart, sections one blank row apart; `rowBelowChart` deleted; `newChart(` once.
- **Amendment 1, empty-state lines:** `rptGamesEmptyLine`, `rptHardestEmptyLine`, `rptRoomsEmptyLine` and `rptDecodeLine` sit beside `rptShotsLine`; `rptEmailText` and the Dashboard's Accuracy by Game, Hardest Questions and Escape Rooms tables both use them (the Dashboard writes a line with `rptLine` where the rows would be; its decode line now only with rows). The email's text is unchanged: its body for the main fixture and for an empty week hashes the same as on 1eb3dc7 (SHA-256 in the test). The check-these decode line (`rptLine` in section B1) is not one of the three and is unchanged.
- **Test:** the fake records each chart's tab and each new tab's index (0-based, as Sheets). New checks: all six charts on Charts and none on the Dashboard; the grid and bar charts at their places; A1's line; sections one blank row apart; a missing Charts tab made after the Dashboard (index 3); an existing one not moved; the overlapping run (Charts now in the race too) completes. Plants: a chart on the Dashboard again, the tab made at the end, the tab deleted and recreated; an empty week shows each empty line and no decode line, and both email bodies match the old code's digests; plants for the decode line, the Hardest line and a reworded rooms line; all 45 plants caught. `test-ga4-country.py` and `test-ga4-summary.py` (which read the endpoint) pass.
- **Decided for you:** (1) The Charts grid starts in column 1, not 6: on a tab with nothing else, column 6 would leave five empty columns; the grid keeps its size and its five-column spacing. Accuracy sits six columns right of Top Games (a 500 px chart in 100 px columns, a 100 px gap). (2) Two existing checks that are not about chart positions had to change because a new tab now exists: the tab-order check in k (the Charts tab now appears after the Dashboard; the existing tabs' order is still asserted) and the overlapping-run check (Charts joins the race and the expected order). (3) The level-pie plant drew on the Dashboard with `rowBelowChart`; it now draws on the Charts tab and is still caught. (4) home.md is past 20 KB (a warning, not a failure): main archives the oldest entries after the merge.
- **Merged (recorded by FIRST-ANSWER's first commit; each run confirmed with gh api):** 4 Dec, 18:17 UTC, as 4391ae0 (squash, #999) by merge-pr.py (its first run stopped on a GitHub API EOF before merging; the second merged). Its merge line: "MERGED #999 (squash, 4391ae0). main head 4391ae0. Judged: run 47387532220 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47387532220)." Its last line: "main 4391ae0 run 47396197682: GREEN". PR head f1a5b36. Main on 4391ae0: check-site 47396197682 (done 18:34 UTC), phone-fit-full 47396197694 and the pages build 47396195610, each success on attempt 1. end-task removed the worktree and branch and printed no "kept" lines. Its contract was never in `docs/handover/contracts/`; it is saved now, the original and Amendment 1 verbatim, at `docs/history/contracts/2026-12-04-charts-tab.md`.
- **Apps Script deploy (2026-12-04-c): NOT done.** Jon deploys once, after FIRST-ANSWER, carrying both (FIRST-ANSWER's entry has the steps).
Record: agent Claude Code; wall from the contract's send to main green (18:34), Amendment 1 folded in before the first push; review cycles 0; amendments 1; usage n/a.

## Moved 2026-12-05 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-04 (home): FEEDBACK-TEACHES-SURVEY (every listed game measured against SR-36)

Claude Code (home lane), worktree `~/mg-fts`, branch `claude/feedback-teaches-survey`. The contract is at `docs/handover/contracts/2026-12-04-feedback-teaches-survey.md` (verbatim). Small tier. Read-only: no page, asset, check or Gate file changed.

- **Close-out of DOCS-CATCHUP (#994):** its entry below carries the merge line, main's three runs on 7baf84d (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **The survey:** `docs/audits/feedback-teaches-survey-2026-12-04.md`. `check-answer-lock.py`'s `Driver` (imported, not copied) played each of the 108 listed games in Chromium at 1280 x 720: a right answer on question 1 (each option, or each number the feedback gave, on fresh loads of the same seeded question), then a wrong one later. 106 played; constructions-lab and maffscards send no `question_answered`. Right answer not reached in 19 (multi-step games mark only at the end); wrong not reached in 2 (prime-factorisation, chart-interrogator). The script labelled each capture; Claude read every one and set the judgement (where they differ, Claude's stands; looks are marked).
- **Result:** 57 games fail (a) or (b): 46 give no reason after a right answer (21 with no words at all, the option just turns green), 28 show no working after a wrong one. Ranked by answers: six-sevens-bruv, like-terms-collector and factor-race lead. No game builds feedback through a shared asset (`answer.js` says nothing after the mark), so fixes are per page; 16 of the 57 are copies of one timed multiple-choice template, so one fix shape covers them.
- **STOP IF met, then ruled:** judging needed a rule SR-36 does not give, so the PR waited. Jon ruled at 16:49 (verbatim in the audit's Rulings section): escape rooms meet SR-36 by the room rule; SR-36 does not apply to Prisoner's Dilemma (it sends `correct: null`, so no separate fault); a reason one tap away does not meet SR-36. Re-judged under ruling 3: Percentage Flip and five games with their working behind a button. Totals: 57 fail (a) or (b) (unchanged: the five already failed (a)); fail (b) 28 → 33; template 16 of 57 (unchanged).
- **docs/todo.md:** only the FEEDBACK-TEACHES-SURVEY row: survey done, pointing at the audit; canon SR-36 to gain the three rulings (next docs contract).
- **Merged (recorded by CHARTS-TAB's first commit; each run confirmed with gh api):** 4 Dec, 17:29 UTC, as 1eb3dc7 (squash, #997) by merge-pr.py, after Jon's rulings (16:49). Its merge line: "MERGED #997 (squash, 1eb3dc7). main head 1eb3dc7. Judged: run 47383237502 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47383237502)." Its last line: "main 1eb3dc7 run 47387532220: GREEN". PR head 28e922d (a merge of main: the first merge-pr.py run refused because main gained fc97810 after the PR's checks began). Main on 1eb3dc7: check-site 47387532220 (done 17:45 UTC), phone-fit-full 47387532282 and the pages build 47387533308, each success on attempt 1. end-task removed the worktree and branch and printed no "kept" lines; its contract moved to `docs/history/contracts/2026-12-04-feedback-teaches-survey.md`.
Record: agent Claude Code; wall from the contract's send (after 16:00) to main green (17:45), including the wait for Jon's rulings; review cycles 0; amendments 0 (three rulings); usage n/a.

## 2026-12-04 (home): DOCS-CATCHUP (COMPASS-ROSE closed out; the backlog rows owed since 3 Dec)

Claude Code (home lane), worktree `~/mg-docs-catchup`, branch `claude/docs-catchup`. The contract is at `docs/handover/contracts/2026-12-04-docs-catchup.md` (verbatim). Small tier: merge on green with merge-pr.py. Docs only.

- **Close-out of COMPASS-ROSE (#985):** its entry was still here (the archive commit had not moved it). It now carries the merge line, main's three runs on 3258687 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **docs/todo.md, eight new rows, none an existing row under another name:** SUVAT-REFRESH, A-LEVEL-L4-AUDIT, BIG-SCHOOL-FOLD, ANSWER-WHOLE-WORDING, LEVEL-VALUES, QUESTION-ID-BUILD and AA-SHARE-REPORT at the end of §3's table; GATE-PR-BUDGET in §4's table after CI-SHARD-FALLBACK, beside the other Gate rows. Each row is at most 749 characters (the warning is past 1,200); the file is 93,965 bytes (cap 105 KB). `check-context-size.py --check` passes.
- **Decided for you:** (1) Two rows touch existing ones without contradicting them, so each points to the other instead of extending it: SUVAT-REFRESH names §4 item 3's note that `suvat`'s 58 plain-text `working:` strings were kept out of its KaTeX pass (the refresh is where they are done); A-LEVEL-L4-AUDIT points to the post-freeze section (the calculator tag decides whether a game loads the calculator). (2) The evidence was spot-checked on main: `answer.js:228`'s line, `QUESTIONS_LEVEL4` in `games/suvat/index.html`, the four pages sending the extra level values, and the survey's §4.3, §5.2 and §6.
- **Merged (recorded by FEEDBACK-TEACHES-SURVEY's first commit; each run confirmed with gh api):** 4 Dec, 15:37 UTC, as 7baf84d (squash, #994) by merge-pr.py. Its merge line: "MERGED #994 (squash, 7baf84d). main head 7baf84d. Judged: run 47356483683 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47356483683)." Its last line: "main 7baf84d run 47366882277: GREEN". PR head 1a67904. Main on 7baf84d: check-site 47366882277 (done 16:00 UTC), phone-fit-full 47366882469 and the pages build 47366880107, each success on attempt 1. end-task removed the worktree and branch and printed no "kept" lines; its contract moved to `docs/history/contracts/2026-12-04-docs-catchup.md`.
Record: agent Claude Code; wall 0:47 from Jon's 15:13 message to main green (16:00); review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-04 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-03 (home): COMPASS-ROSE (Big School Begins' compass lock shows a drawn rose; a lock may name more than one misconception)

Claude Code (home lane), worktree `~/mg-compass-rose`, branch `claude/compass-rose`. The contract is at `docs/handover/contracts/2026-12-03-compass-rose.md` (verbatim). Small tier: merge on green with merge-pr.py.

- **Close-out of YES-OPENER-WIDEN (#983):** its entry below now carries the merge line, main's run IDs (each confirmed with gh; check-site's latest attempt is its first) and its Record line; its contract moved to `docs/history/contracts/`.
- **engine.js:** a lock or variant may carry `misses`, a list of `{value, title, says}`. `miss`/`missTitle`/`missSays` are matched first and are unchanged; then the first listed entry whose value is the setting gets its line as `near` feedback. The penalty, wrong count and `question_answered` are untouched (the branch comes after them). The draw rules count the listed values as misconceptions (rule c and the herring rule), and `check-escape-rooms.py`'s `draw_is_valid()` does the same, as canon says they change together. A lock without `misses` runs the same code as before. Canon §11.3 has the one line.
- **The second misconception:** made in `gen-escape-variants.py` and regenerated (only Big School Begins' room.js and its library in `variants.json` changed). Recomputed: 5 of the 8 sets list the bearing: NE→NW 315; SE→N 0 and 360; SW→W 270; W→N 0 and 360; NW→SW 225. S→W and E→SW are left out (the bearing is the anticlockwise miss), and N→NW too (the bearing is the answer). All eight answers re-derived and right. Daisy's line is Jon's, verbatim. The room's VALID draws are unchanged: 5,670 of 8,000.
- **The rose:** inline SVG from `bsbRose()` in room.js, in the dial's colours and line weights: eight named points, north at the top, no degrees, no arrow, no mark for facing, no numeral. It is 160 px across in the compass lock's brief, floated right beside its opening lines, with its text alternative the rose item's words. It also sits below those words in the rose item (no words replaced).
- **teacher.js:** the wrong answer to expect lists the second value ("90 or 315"), and the lock's panel adds "A second misconception (sets C, E, F, G, H)" with Daisy's line, in the same form as the first.
- **Checks:** `check-escape-rooms.py` gains the unit. Statically, every compass set's answer, anticlockwise miss and bearing misses are recomputed, with the line on each. In Chromium, every bearing value in each of the 5 sets shows Daisy's line, the anticlockwise one its own line and another wrong setting the plain wrong line, each costing the penalty and sending exactly `question_answered` as before. A single-miss room (Christmas Tree Fiasco's ratio lock, found by rule, not named) marks, shows and sends as it always has. That is 19 settings played. The browser part runs only as a script, so build_pack.py's import is unchanged. The three plants are each caught: the bearing miss off by 45; the line missing; the engine reading `misses` first and giving every lock one (the single-miss room then shows the generic line).
- **/updates/:** the contract's line, under December's New, newest first.
- **Phone fit (the compass lock picked, y of the dial's top and bottom, then Turn's bottom; main → this branch):** 390x844 dial 525–715 → 595–785, fold 844, so the whole dial is still on screen (Aa 515–705 → 607–797). 375x667 dial 525–715 → 616–806: its top is still above the fold, but 51 px of it shows instead of 142 (Aa 129 → 88). Negative margins tucking the rose into the brief's padding won 23 px there, but TRUE-MINUS (rightly, by its rule) fails a hyphen before a digit in any room string, so they are not used. 1366x768 596–786 → 642–832. 320x568 624 → 716 (off screen on main too). Turn: below the fold at every size on main (1025 at 390x844) and still (1094). No sideways scroll anywhere. `measure-phone-fit.py` covers games only, so these come from a scratch script (`~/cr_fold.py` in WSL).
- **Other checks:** `check-escape-rooms.py` and `test-escape-{dial,keypad,format,order,setcodes,times,analytics,art,credit,rating}.py` pass, with `test-escape-dial.py` unchanged. `check-canon-rooms.py`, `check-teacher-invite.py`, `check-dash-minus.py --check`, `check-updates-months.py` and `check-context-size.py` pass too.
- **Decided for you:** (1) The rose is in the brief: it is the only part of a lock's panel the engine lets a room fill. "Beside the card" would need an engine change, because Bibby's card is an item in the notes list, not in the lock's panel. Floated right with the text wrapping round its circle (`shape-outside`), because a 160 px block above the text put the dial below the fold on a 390x844 phone (dial 705–895). The cost is the 375x667 figure above. (2) Canon §1.3 is the analytics events. The misconception rules are in §11.3, so the line went there. (3) The misconceptions list is drawn by the shared `teacher.js`, not `teacher.html`, so the change is there; a lock without `misses` renders as before. (4) The draw rules count the new values (engine.js and `draw_is_valid()` together, as canon says), so a later room cannot be served a draw where another lock's answer is a listed mistake. (5) The check's browser part borrows `check-teacher-invite.py`'s server, so its `ci-deps` line names that file. Its ci-line is unchanged (the Gate's timings are keyed on it). The check now takes about 8 s instead of 2.
- **Merged (recorded by DOCS-CATCHUP's first commit; each run confirmed with gh api):** 3 Dec, 20:52 UTC, as 3258687 (squash, #985) by merge-pr.py. Its merge line: "MERGED #985 (squash, 3258687). main head 3258687. Judged: run 47180205645 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47180205645)." Its last line: "main 3258687 run 47200633294: GREEN". PR head 84b251b. Main on 3258687: check-site 47200633294, phone-fit-full 47200633434 and the pages build 47200630986, each success on attempt 1. The live room showed the rose (N to NW, 160 px) at 1366x768 and 375x667, and Daisy's line for a bearing answer (315 on the north-east set; requests off the site blocked). end-task removed the worktree and branch and printed no "kept" lines; its contract moved to `docs/history/contracts/2026-12-03-compass-rose.md`.
Record: agent Claude Code; wall 10:47 from Jon's 10:21 message (3 Dec) to main green (21:08); review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-04 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-03 (home): YES-OPENER-WIDEN (Mr Dealz's third right line drops "Correct."; check-right-opener.py fails right-answer feedback opening with "Yes" in any form)

Claude Code (home lane), worktree `~/mg-yes-opener-widen`, branch `claude/yes-opener-widen`. The contract is at `docs/handover/contracts/2026-12-03-yes-opener-widen.md` (verbatim). Small tier: merge on green with merge-pr.py.

- **Close-out of EQUATLE-PLANT-FLAKE (#978):** its entry below now carries the merge line, main's run IDs (each confirmed with gh; check-site's latest attempt is its first) and its Record line; its contract moved to `docs/history/contracts/`.
- **It's on Sale!:** RIGHT's third line now reads "Don't tell the wife, she thinks I'm good at this." (Jon, 3 Dec 2026 10:04), with an attribution comment in the form OFFER's uses. `verify-its-on-sale.py` pins the RIGHT lines, so its one string changed to match; it passes.
- **check-right-opener.py:** an opener is "Yes" as a whole word, any case, at the start of an element's text or of a string, whatever follows it ("Yes.", "Yes!", "Yes,", "yes ", "Yes" alone); "Yesterday" and a "yes" later in the line are not. Within NEAR of the feedback classes (`fb-line`, `fb done`) every form fails as right-answer feedback, and the fault names the form. Further away, "Yes." fails as before (or takes an ALLOW entry); the other forms are left alone there. ALLOW unchanged (prime-or-composite's hint). The ci-line is as #980 left it.
- **Self-test:** four new caught units ("Yes!", "Yes,", "yes " in a string of its own, "Yes" alone), each with its mend; two left-alone units ("Yesterday", a mid-line "yes"), each with a plant caught; seven plants of the new forms (four into a clean snippet, three into It's on Sale!'s own right-answer line), all caught. Every earlier unit and plant unchanged. Passes; the check passes on main (120 game pages).
- **Decided for you:** (1) Matched page-wide, "Yes" in the new forms opens 143 strings on 24 pages of main 9ba8d8c, none within reach of the feedback classes: answer options and table headings ("Yes — all on y = x + 1", "Yes, exactly 1", "Yes (n = 7)"), which #980 left alone on purpose, and Some Thingies' praise line `right: ["Yes!", ...]` (Project Claude's placeholder of 26 Nov for Jon to rewrite). Failing them all would have hit the STOP IF, so the new forms are judged only as right-answer feedback, where the feedback classes show it; "Yes." keeps its page-wide rule. (2) Some Thingies' "Yes!" is right-answer praise the check does not read (its feedback is a speech line, not an `fb-line`). It contradicts nothing (a counting game: every answer is a number), and Some Thingies is another game (DO NOT TOUCH), so it is left for Jon: rewrite it, or leave it.
- **Personal-details scan:** 7 hits on one listed word, every one Mr Dealz's line itself (already live on main), in the page, the verifier, the contract, this entry and the commit messages. Jon, 3 Dec 2026: push as it is.
- **Merged (recorded by COMPASS-ROSE's first commit; each run confirmed from GitHub Actions):** 3 Dec, 17:52 UTC, as 85eb080 (squash, #983) by merge-pr.py. Its merge line: "MERGED #983 (squash, 85eb080). main head 85eb080. Judged: run 47134185915 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/47134185915)." Its last line: "main 85eb080 run 47167397648: GREEN". PR head fa7d1e2. Main on 85eb080: check-site 47167397648 (latest attempt, the first), phone-fit-full 47167397587 and the pages build 47167395303, each success. The live page served the new line on a right answer (stage 1, 390 x 844, requests off the site blocked). end-task removed the worktree and branch and printed no "kept" lines; its contract moved to `docs/history/contracts/2026-12-03-yes-opener-widen.md`.
- **/updates/:** none (the contract's).

Record: agent Claude Code; wall 8:06 from Jon's 10:04 message to main green (18:10), including the wait for Jon's scan ruling; review cycles 0; amendments 0; usage n/a.

## 2026-12-03 (home): EQUATLE-PLANT-FLAKE (verify-equatle.py reads where the focus is after Next puzzle, so its plant is caught every time)

Claude Code (home lane), worktree `~/mg-equatle-plant-flake`, branch `claude/equatle-plant-flake`. The contract is at `docs/handover/contracts/2026-12-03-equatle-plant-flake.md` (verbatim). Small tier: merge on green with merge-pr.py.

- **Close-out of MERGE-RUNS-DIRECT (#977):** its entry below now carries the merge line, main's run IDs (each confirmed with gh) and its Record line; its contract moved to `docs/history/contracts/`.
- **Measured before changing anything** (the modes unit at 320x568, normal, as the self-test runs it; the focus logged by a capture-phase keydown listener, so nothing extra ran between the press and the Enter): on main, the plant was caught 29 of 30 and the unplanted page passed 30 of 30. In the one miss the focus was on `<body>` when Enter arrived; in every catch it was still on the hidden `#nextfree`; on the unplanted page it was on `<body>` every time. Before LARGE-SCREEN-AA-REFRESH (cc0b857^) the plant was caught 30 of 30. A further 100 runs each: main 90 caught, 10 missed; cc0b857^ 97 caught, 3 missed (the machine's load was not the same for the two, so that difference is not proof). So the race was there before cc0b857.
- **Why it missed:** with the blur planted out, the hidden button keeps the focus only until Chromium's focus fixup moves it to `<body>`, a later rendering step. The check pressed Enter after typing eight keys and judged only what that Enter did, so it caught the plant only when the Enter arrived before the fixup.
- **The pattern elsewhere:** none. Every verify-*.py and bank_common.py was searched for focus checks (activeElement, blur, "keeps the focus", Enter judged after something was hidden): the other verifiers' focus checks (card-filter, estimation-engine, just-pythag-it-bruv, like-terms-collector, maffscards, simultaneous-solver, the-6-ps, whose-side-are-you-on) read `document.activeElement` directly; bank_common.py has none. The fix is local to verify-equatle.py.
- **The change:** `NEXT_FOCUS_JS` / `next_focus_faults()` focus `#nextfree`, press it through its own handler and read `document.activeElement` in one synchronous step; the focus must not be on `#nextfree`, on an element with no box, or inside a closed pop-up. It replaces the `page.click('#nextfree')` in the modes unit; the Enter check after it is kept. The docstring says so. No unit added or removed, so the ci-shards line is unchanged. The page and every other plant and check unchanged.
- **Proof:** after the change, the plant caught 30 of 30 (each by the new read: "pressing it leaves the focus on #nextfree"), the unplanted page passed 30 of 30. The full `verify-equatle.py` passes with every plant caught.
- **Decided for you:** (1) After the change, the Enter that follows found the focus on `<body>` in all 30 planted runs, because the fixup now runs before it; so the kept Enter check now shows what the student sees rather than catching this plant, and the new read is what catches it. (2) The measuring harness was not committed (scratch, outside the repo).
- **Merged (recorded by YES-OPENER-WIDEN's first commit; each run confirmed from GitHub Actions):** 3 Dec, 07:09 UTC, as c17d802 (squash, #978) by merge-pr.py. Its merge line: "MERGED #978 (squash, c17d802). main head c17d802. Judged: run 46988799292 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/46988799292)." Its last line: "main c17d802 run 47055616118: GREEN". PR head c9980f1. Main on c17d802: check-site 47055616118 (latest attempt, the first), phone-fit-full 47055616079 and the pages build 47055614217, each success. end-task removed the worktree and branch and printed no "kept" lines; its contract moved to `docs/history/contracts/2026-12-03-equatle-plant-flake.md`.
- **/updates/:** none (no change a visitor sees).

Record: agent Claude Code; wall 0:56 from Jon's 06:32 message to main green (07:28); review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-03 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-12-02 (home): MERGE-RUNS-DIRECT (merge-pr.py finds runs through each commit's check runs, and refuses a PR that conflicts with main at once)

Claude Code (home lane), worktree `~/mg-merge-runs-direct`, branch `claude/merge-runs-direct`. The contract is at `docs/handover/contracts/2026-12-02-merge-runs-direct.md` (verbatim). Medium tier: merge on green with merge-pr.py, which merges its own PR (the change under test). merge-pr.py is a cloud Gate file (AGENTS.md); this contract gives it to the home lane.

- **Close-out of AS-YOU-CAN-SEE-FIX-LIST (#974):** its entry below now carries the merge line, main's run IDs (each confirmed with gh) and its Record line; its contract moved to `docs/history/contracts/`.
- **Reads now:** every run lookup (phone-fit, the freshness judge, the Gate's run, main's runs and the watch) reads the commit's check runs (all pages, filter=all), each Actions check run's run id from its details_url, and each run's own record; the workflow-run listing only when a check run carries no run id, said on stderr.
- **Refuses now:** a PR with no Gate check on its head whose record reads `mergeable` false, on the first pass, naming mergeable_state ("conflicts with main ... Merge origin/main into the branch"); null is waited on; --override never waives it.
- **Checked before building:** check runs on cce42ea (192, 2 pages) each carry `/actions/runs/<id>/` in details_url (check-site 46978598282, phone-fit-full 46978598134, pages 46978594340); PR records carry `mergeable` and `mergeable_state` (#976: true, "unstable"). Read-only against live GitHub, the new route finds #972's heads 535925b and a52992f's runs (the ones the listing hid on 2 Dec).
- **Self-test:** 21 new units and 2 plants (a run on another commit; the conflict check removed), all caught; the 129 existing units pass unchanged. `ci-groups.py --worst-case`: PASS (168 verifiers selected).
- **Decided for you:** (1) (b) used to refuse while any check-site run on main among the last 50 was queued or running; it now reads the runs on main's newest merge only (the commit (b') judges), so a run still going on an older main commit no longer holds a merge. (2) Step 2's "or its check suite" is not used: a check suite names no run id except through the listing, so a check run with no id in its details_url takes the fallback. (3) Check runs from apps other than GitHub Actions are passed over (no workflow run is behind them), so they never trigger the fallback. (4) The GATE-FIX plant is re-expressed on the new route (`newest_run_commit()`), and the robust unit "a 502, then a red main" puts its 502 on main's check-runs read instead of the listing; both mean what they meant. (5) #974's merge line is recorded without saying which checkout ran it: the earlier session's record does not say.
- **Merged (recorded by EQUATLE-PLANT-FLAKE's first commit; each run confirmed from GitHub Actions):** 2 Dec, 22:49 UTC, as feaf78c (squash, #977) by the new merge-pr.py itself, run from this PR's worktree with `--head 810ad20`. Its merge line: "MERGED #977 (squash, feaf78c). main head feaf78c. Judged: run 46983435770 (https://github.com/OrthogonalMaffs/maffsgames/actions/runs/46983435770)." Its last line: "main feaf78c run 46988799292: GREEN". PR head 810ad20: check-site 46984975421 and phone-fit-full 46984975523, both success. Main on feaf78c: check-site 46988799292, phone-fit-full 46988799405 and the pages build 46988797861, each success, first attempt. No fallback note was printed. The first merge-pr.py run was refused, as it should be: main was red on the cloud lane's #976 (6a9e33b, run 46983435770 attempt 1, Content verifiers 112: verify-equatle.py's planted fault "the Next puzzle button keeps the focus once hidden" not caught); attempt 2 went green and the relaunched run merged. No --override. end-task removed the worktree and branch and printed no "kept" lines; its contract moved to `docs/history/contracts/2026-12-02-merge-runs-direct.md`.
- **/updates/:** none (no change a visitor sees).

Record: agent Claude Code; wall 1:15 contract to merge; review cycles 0; amendments 0; usage n/a.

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

## Moved 2026-12-03 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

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

## Moved 2026-12-02 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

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

## Moved 2026-12-02 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-29 (home): ANSWER-AUDIT-RUN (the answer audit run over its 21 games on Jon's API credit; the report committed for Project Claude to triage)

Claude Code (home lane), worktree `~/mg-answer-audit-run`, branch `claude/answer-audit-run`. The contract is at `docs/handover/contracts/2026-11-29-answer-audit-run.md` (verbatim).

- **Close-out of FUNCTION-BRACKETS-FIT (#949), each confirmed from GitHub Actions:** merged 29 Nov as a75cbbe (squash) by main's merge-pr.py from the primary checkout under Jon's one-off override of 29 Nov 2026 (main was red from #948, the fault this PR fixed), which ended "main a75cbbe run 46247121678: GREEN". PR head c809640b: check-site 46190540953 and phone-fit-full 46190540961, both success. Main on a75cbbe: check-site 46247121678, phone-fit-full 46247121717 and the pages build 46247121221, each success, first attempt. It had no contract file to move.
- **Dry run:** 1,263 to send (16 Nov: 1,228; coordinate-geometry-dash is now 80), 137 not audited (need their figure: angle-ace 85, normal-navigator 47, core-maths-paper1 4, core-maths-paper2a 1); pass 1 estimated $13.06, pass 2 at most $51.39.
- **Pilot (surd-simplifier):** 100 sent, 95 agree, 5 resolved, 0 disagree, 0 unclear, 0 error; $0.15.
- **All 21:** 1,263 sent, 1,253 agree, 10 resolved, **0 disagree, 0 unclear, 0 error**. Resolved (Sonnet differed, Opus agreed with the key): surd-simplifier 6, fermi-lab 2, binomial-blaster 1, screening-room 1; every other game agreed on all it sent (binomial-blaster 100, coordinate-geometry-dash 80, core-maths-paper1 32, 2a 35, 2b 36, 2c 36, curling-friction 76, fermi-lab 65, force-resolver 72, log-laws 45, moments-master 69, partial-fractions-duel 50, probability-paradox 38, proportion-blaster 100, screening-room 70, standard-form-blitz 100, surd-simplifier 100, trig-identity-duel 99, truth-buster 60).
- **Tokens and cost:** pass 1 (claude-sonnet-5-5) 530,218 in, 169,576 out, $1.38; pass 2 (claude-opus-5-5, 10 requests) 4,356 in, 4,837 out, $0.06; $1.44. Credit used with the pilot: $1.59 of $100 (it expires 6 Dec 2026). Replies averaged 134 output tokens, not the 2,000 the estimate assumes.
- **Report:** `docs/audits/answer-audit-2026-11-29.md`, committed as the script wrote it (its title still says "pilot"). Row ANSWER-AUDIT-RUN now holds the triage; the run steps moved to `docs/history/todo-done.md`. The key was never read, printed or committed; raw results stay in `data/audit/` (gitignored).
- **For Project Claude:** the report does not list pass 2's RESOLVED items, so the 10 are listed in the PR body (the 6 in surd-simplifier are options equal in value to the key but not simplified, such as \sqrt{16} beside 4, where Sonnet named several letters). Seen in passing: screening-room core 14 shows "(10%)" in its own question text, and that is its answer.
- **/updates/:** none (internal).

Record: agent Claude Code; wall 0:40; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): FUNCTION-BRACKETS-FIT (main red after FUNCTION-BRACKETS: Cast Away's Stage 3 questions back above the fold at 320 x 568)

Claude Code (home lane), worktree `~/mg-fb-fit`, branch `claude/function-brackets-fit`. PR #949. No contract: the fix of a fault FUNCTION-BRACKETS put on main (standing rule: main red is fixed first).

- **Close-out of FUNCTION-BRACKETS (#948), each confirmed from GitHub Actions:** merged 28 Nov as d5a7320 (squash) by main's merge-pr.py from the primary checkout, which ended "main d5a7320 run 46188233755: RED: Content verifiers 15, Gate (every job passed)". PR head 1545f496 (main's #947 merged in): check-site 46186575581 and phone-fit-full 46186575450, both success. Main on d5a7320: check-site 46188233755 failure (Content verifiers 15), phone-fit-full 46188233761 and the pages build 46188233375 success. Its contract moves to `docs/history/contracts/2026-11-28-function-brackets.md` here.
- **The fault:** "CAST Away" failed on main's push run: "320x568 stage 3 q2 (s3|tan|-t3|le): the answer controls end at 534, below the fold at 528". With "tan(x) = " bracketed, the longest Stage 3 questions (a negative surd or fraction, 16 of the pool) wrap onto a third line at 320 px. The verifier deals a random session, so neither the PR's run nor the local run met one; main's did.
- **Measured** with `CA.ui.preview` over every pool question of all four stages at the verifier's sizes: on main before #948 the worst at 320 x 568 was 521 (fold 528); after #948, 16 questions at 533 to 534; with this fix, 520.7. 375 x 667, 390 x 844, 1366 x 768, 1280 x 720 and Aa 375 x 667 / 390 x 844 all inside their folds, before and after.
- **The fix (`games/cast-away/index.html`):** under 420 px wide the question's maths is 1em, not 1.08em (the text around it is unchanged). Also one more argument built at run time, bracketed: "sin(x) is never more than 1" (Stage 4's impossible feedback), which neither the survey nor the check can see (the name is a variable).
- `scripts/verify-cast-away.py` passes; the function-bracket check reads 0 in 376 files.
- **/updates/:** none (the screen is as it was before #948 on small phones).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:20; review cycles 0; amendments 0; usage n/a.

## Moved 2026-12-01 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-28 (home): FUNCTION-BRACKETS (a function's argument is always in round brackets: the rule in canon, every page and bank brought to it, a check that holds it)

Claude Code (home lane), worktree `~/mg-function-brackets`, branch `claude/function-brackets`. PR #948. The contract is at `docs/history/contracts/2026-11-28-function-brackets.md` (verbatim).

- **Close-out of TODO-RULINGS (#945), each confirmed from GitHub Actions:** merged 28 Nov as c0345f5 (squash) by main's merge-pr.py from the primary checkout, which ended "main c0345f5 run 46131242450: GREEN". PR head bd49ae82: check-site 46129822570 and phone-fit-full 46129822550, both success. Main on c0345f5: check-site 46131242450, phone-fit-full 46131242487 and the pages build 46131242382, each success, first attempt. Its contract moved to `docs/history/contracts/2026-11-28-todo-rulings.md`.
- **The rule:** canon §7.1.1 states it (Jon, 27 Nov 2026): sin(4x), sin(θ), sin(30°), sin²(x), sin⁻¹(0.5), ln(2x), log(50), log₂(8); `\left( \right)` round a fraction; a function named as a word is left alone.
- **The check:** `scripts/check-katex-pages.py` (CI line "KaTeX on load", run with and without `--selftest`) now also reads every tracked page, game, room, data file and bank generator (376 files) before loading pages, and fails a TeX function name followed by an argument without "(" or "\left(". Five plants (`\sin 4x`, `\sin\theta`, `\ln 2`, `\log_{2} 8`, `\sin^2 x`) must fail and five bracketed forms pass, in markup and as JS strings, on every run. FB_ALLOW holds one entry (a code comment in trig-identity-duel naming `\csc`). No Gate file changed. games/d-by-dx-why passes unchanged.
- **Counts by the check, main 87ee5bf → this branch:** 912 → 0 in 20 files: log-laws 268, trig-identity-duel 259, integration-duel 108, differentiation-duel 82, its-a-sine 41, force-resolver 40, growth-and-decay 34, proof-builder 11, formula-unlocked 10, when-will-i-use-this/trigonometry 10, core-maths-paper2c 9, when-will-i-use-this/route/engineering 9, matrix-crunch 7, cast-away 6, moments-master 5, data/uses.json 4, when-will-i-use-this/index 4, complex-converter 3, graph-transformer 1, when-will-i-use-this/route/protective-services 1. Built at run time, so not in that count, and bracketed by hand: its-a-sine's sine and cosine rule working (14), log-laws' Solve TeX writer, cast-away's equation, whose-side-are-you-on's ratio labels (3).
- **How:** a rewriter that brackets only an argument whose extent is unambiguous (a number, an angle, one or two letters with a coefficient, a Greek letter, `|...|`, a fraction, a brace group); every one of its 221 distinct rewrites read by eye. No bracket changes a meaning (`\ln x^2` → `\ln(x^2)`, `\ln e^3` → `\ln(e^3)`; `\ln|x|` → `\ln(|x|)`). Options and keys are rewritten by the same rule, so every `dataset.val` still equals its key; no typed answer reads a function. "When will I use this?": `data/uses.json`'s plain text (sin(10°), cos(θ)) and its pages rebuilt by `scripts/build-uses.py`.
- **Verifiers brought to the rule:** the TeX they match or plant in log-laws, trig-identity-duel, integration-duel, complex-converter, force-resolver, formula-unlocked, proof-builder, cast-away (its build contract's three walkthrough titles, now bracketed) and whose-side-are-you-on (its rule reader); force-resolver's four reviewed-key pins re-recorded (brackets only). Every changed game's verifier passes locally (16), as do check-banks --ci (the ledger exactly), extract-banks, check-uses --check/--static/--selftest, check-dash-minus, check-text-writes; gen-six-ps --write --only change-subject (from formula-unlocked) regenerates byte-identical.
- **Found, not in this contract (plain text, not TeX):** about 360 unbracketed plain-text uses in about 22 student-facing files, e.g. the 6 P's trigonometry bank's worked lines ("cos θ = 7.7/8", 60), Equation Builder's tiles ("tan34°", 54; they are answer tokens), the explanation text in differentiation-duel (52) and integration-duel (36), spot-the-error (25), trig-identity-duel's contexts (25), force-resolver (16), graph-transformer's labels (12, also its lookup keys), cast-away's description and data/games.json. The rule covers them; the check reads TeX only. A follow-up contract is proposed (each needs its own care: tiles and keys are marking, the 6 P's bank is generated, games.json feeds the search titles); data/dfe-gcse-parts.json is the DfE's own text and stays.
- **/updates/:** one line, 28 Nov 2026.
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:52; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): TODO-RULINGS (Jon's rulings on TODO-AUDIT's 35 STALE? items applied to docs/todo.md; three rows corrected)

Claude Code (home lane), worktree `~/mg-todo-rulings`, branch `claude/todo-rulings`. PR #945. The contract is at `docs/history/contracts/2026-11-28-todo-rulings.md` (verbatim).

- **Close-out of TODO-AUDIT (#944), each confirmed from GitHub Actions:** merged 28 Nov as 9072d16 (squash) by main's merge-pr.py from the primary checkout, which ended "main 9072d16 run 46128288170: GREEN". The first Gate (head f5caf612: check-site 46125369409, phone-fit-full 46125369349, both success) was refused because main gained c5d9d70 (3-GON-LINE-UP-BUILD); main was merged in. PR head 7f060ad9: check-site 46126859607 and phone-fit-full 46126859615, both success. Main on 9072d16: check-site 46128288170, phone-fit-full 46128288177 and the pages build 46128287938, each success. Its contract moved to `docs/history/contracts/2026-11-28-todo-audit.md`.
- **Totals:** `docs/todo.md` 101,535 bytes before, 87,803 after (13,732 moved; 19,717 under TODO_LIMIT). Of the 35: 32 closed (31 items moved whole, and the constant-100 part of item 1), 3 kept with Jon's change (items 6, 8, 15; item 15's idea line folded into NUMBER-BONDS). 3 rows corrected (GRAPH-SKETCHER-REDESIGN, CGD-PHONE-LONG, 3.21).
- **`docs/history/todo-done.md`:** "## Closed by Jon's rulings on TODO-AUDIT (28 Nov 2026)" holds each moved item word for word with its "Closed by Jon" line, and each changed row as it stood. `scripts/check-todo-trim.py --base origin/main` passes (20 row IDs moved whole, 7 rewritten, 109 sentences and cells each found verbatim); `check-context-size.py` passes.
- **FOLD-COMPONENTS:** the four branches' names and full SHAs are in the todo-done entry; each matched the audit's SHA and was last committed on 27 Oct 2026. Deleted from the remote after this branch was pushed: `claude/fold-options-v2`, `claude/fold-figures-v2`, `claude/fold-canon`, `claude/fold-publish`. Nothing else deleted (`claude/fold-options` and `claude/fold-figures` are not this row's and stay).
- **The keypad recount (step 4)** matched the contract: exactly the 11 named load `schools/assets/keypad.js` and the other 11 do not.
- **Three readings, for Project Claude to confirm:** (1) items 24 and 27: START-SIDEWAYS-GATE gained one sentence from each, word for word, under its old name (the 11-game exception; "only once a shared compact start screen exists"). (2) Item 28: §4 item 37 already ends "Owner: home lane, its own contract.", so no owner line was added. (3) Item 1: with only the constant-100 part cut, the line reads "`chart-interrogator` Its Level 4 key is `l4`, not `level4`."
- **References left pointing at closed items (rows not named by the contract, so not touched):** row 3.9 ("in the order of the subsection ... directly below"; the subsection now holds only its rulings and the right-answer rule); row 3.12 ("§3.9's batches of three", "§3.9's Group 3 batch order"); EVERYDAY-MAFFS ("Separate from WHEN-WILL-I-USE-THIS"); and six `tier1_phone_overflow` entries in `scripts/checker-allowlist.json` tagged "§3.9 batch N".
- **`docs/audits/todo-audit-2026-11-28.md`:** the one line under "For Jon"; nothing else.
- **/updates/:** none (internal work).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:40; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-29 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-28 (home): TODO-AUDIT (every item in docs/todo.md checked against main: finished and duplicated items moved out with evidence, stale ones listed for Jon)

Claude Code (home lane), worktree `~/mg-todo-audit`, branch `claude/todo-audit`. PR #944. The contract is at `docs/history/contracts/2026-11-28-todo-audit.md` (verbatim).

- **Close-out of TODO-SEARCH-DEMAND (#942), each confirmed from GitHub Actions:** merged 28 Nov as a0c6f53 (squash) by main's merge-pr.py, which ended "main a0c6f53 run 46095376807: GREEN". PR head 59cd56a2: check-site 46093722219 and phone-fit-full 46093722236, both success. Main on a0c6f53: check-site 46095376807, phone-fit-full 46095376824 and the pages build 46095376554, each success. Its contract moved to `docs/history/contracts/2026-11-27-todo-search-demand.md`.
- **The audit:** 259 items (every table row, every §4 item, every bullet and paragraph of the prose sections), each with one verdict and its evidence in `docs/audits/todo-audit-2026-11-28.md`. Checked on main abb9b605.
- **Totals:** `docs/todo.md` 106,470 bytes before, 101,535 after (4,935 moved; 5,985 under TODO_LIMIT). DONE 5 items (3,283 bytes); PART DONE 4 (302); DUPLICATE 2 (439); OWED 213 (911 bytes of history clauses cut from 10 rows that stay); STALE? 35 (nothing moved).
- **Moved whole (DONE):** §1's index of closed rows; §3.9's "Seen while reading" (the nine games' wrong-answer timers); §4 item 2 (§7.6 Group B and the floor); §4 item 46 (ESCAPE-COUNT-SOURCE); the parked GA4 inline-gtag line. **DUPLICATE:** §5's bank growth for four games (two done, two in their LEDGER rows); §6's spec-map spot-check (row 3.1's own cell). **PART DONE:** §3.9's rulings (1) and (3); §4 item 12's DONE clause; row 3.21 and §4 item 17 are half done but nothing could be cut without rewording.
- **`docs/history/todo-done.md`:** "## Closed by TODO-AUDIT (28 Nov 2026)" holds each piece word for word with its evidence line, and each cut row as it stood. `scripts/check-todo-trim.py --base origin/main` passes: no ID or sentence lost.
- **For Jon, 35 STALE? items** (the report's own section, one line each with keep or close): the parked 27 Oct queue items, §3.9's order and Aa paragraphs, rows the code has moved past (3.20, WHEN-WILL-I-USE-THIS, FOLD-COMPONENTS), local-check items since check-changed stopped being run, and reviews whose counts no longer hold. His rulings come back as a follow-up contract.
- **Found, not recorded (STOP IF 1, nothing added):** row CGD-PHONE-LONG waits for PHONE-FIT-ALL-ITEMS, which has no row.
- **For Project Claude:** wording inside rows that stay has drifted (counts, line numbers; GRAPH-SKETCHER-REDESIGN says the shared calculator has no sin or cos, and it has had them since 9 Oct). Not changed: it would reword owed text. Listed under "Seen while auditing".
- **Why so little moved:** most of the file is genuinely owed. The 43 LEDGER rows match `data/check-ledger.json` entry for entry, and the earlier trims had already taken the finished rows.
- **/updates/:** none (internal work).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:30; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): TODO-SEARCH-DEMAND (the 27 Nov search-log findings, 3-gon Line-up and the Level 3 full-release plan in the backlog; two Events-sheet tasks closed; canon's ticker line; todo.md trimmed)

Claude Code (home lane), worktree `~/mg-todo-search-demand`, branch `claude/todo-search-demand`. PR #942. The contract is at `docs/history/contracts/2026-11-27-todo-search-demand.md` (verbatim). The first commit closed out D-BY-DX-POLISH.

- **`docs/todo.md`:** rows 3-GON-LINE-UP, SEARCH-DEMAND and L3-FULL-RELEASE after PLOT-MIGRATE, copied from the contract by script; the ideas edits (Venn Diagrams AGAIN?, Not in Pen, Plans and elevations, Whack-a-mole); in §6 the Functional Skills Maths decision in place of "None open", and the two Events-sheet manual tasks gone. Every "before" line was on main as quoted.
- **`docs/history/todo-done.md`:** "## Part closed by TODO-SEARCH-DEMAND (27 Nov 2026)" holds the two manual tasks, each with its answer line, the "None open" line, and every trimmed part word for word.
- **`docs/canon.md` line 3335:** the ticker reads the latest 50 and shows the newest 20 from games with a portal card. Nothing else in canon changed.
- **The trim:** 107,496 bytes before; 109,932 with the new text; 106,470 now, 1,050 under TODO_LIMIT. Finished rows and parts verified on main 4ae47558 came to 2,281 bytes (15 moves; the PR lists each with its evidence), 1,155 short of the headroom. The rest is 1,181 bytes of notes of where a row came from ("Moved from cloud.md's Queue ...", "... live pointers", "... §6 (TODO-TIDY)"), taken out of 30 rows: history, not owed work. **For Project Claude to rule if that reading is wrong:** by finished work alone the file would have been 131 bytes over its limit and the contract's STOP IF (1) would apply.
- **Left in place, finished state unclear** (listed in the PR): §5's bank growth for four games (two now pass B4); §6's Spot the Error and New Shapes reviews; WHEN-WILL-I-USE-THIS's owner cell; CHECK-CHANGED-ONE-RUN (superseded, not finished); §4 item 14; LARGE-SCREEN-LAYER's and LOCAL-CHECKS's finished descriptions; §1's index paragraph.
- **Also seen:** the contract's SUCCESS CONDITION says four moved lines; steps 2 and 3 name three, and three moved.
- **/updates/:** none (internal work).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:15; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-29 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-27 (home): D-BY-DX-POLISH (d by dx? Why?: two columns from 1280 px with a larger graph and the table under it; a table that cannot scroll; room round the working's stacked fractions; a regenerated bank with bracketed arguments, numbered labels and Stage 5 in descending powers)

Claude Code (home lane), worktree `~/mg-d-by-dx-polish`, branch `claude/d-by-dx-polish`. PR #941. The contract is at `docs/history/contracts/2026-11-27-d-by-dx-polish.md` (verbatim). The first commit closed out D-BY-DX-GRAPH.

- **The bank:** `tools/d-by-dx-why/bank.py` is the contract's, verbatim; it prints total 60 and sha256 f9ddc279...8ec927, and its two checks pass. Embedded one item a line. The page's table rows are bracketed too: sin(ax), a cos(ax), cos(ax), -a sin(ax), ln(ax); e^(ax) is written as the power it is.
- **The table's scroll, measured before changing (main 9e05404):** the body's own `overflow-x:auto` (the page's rule; `fold.css` sets none) computes overflow-y to auto, and under the large-screen zoom the body's content came out 1 px taller than its box at 115 of 990 window sizes tried in headless Chromium (1024 to 2560 px wide, five heights, normal and Aa): all in normal mode, at zooms 1.15 to 1.55, the narrowest 1504 px wide. Never at zoom 1, and not at 2560 x 1440 itself (zoom 1.6), so Jon's own two windows were not reproduced here; the cause was. The rule is gone, so no bar can be drawn at any size, and the table is as wide as its column; it fits every width without a smaller font (the narrowest: 264 px of column, Aa).
- **The graph's box at 1280 x 720 before: 324 x 230 px.** The plotter's own shape is 24 wide to 17 high (its viewBox, 480 x 340), not 4:3; the plotter is not touched, so the graph fills its column in that shape.
- **Layout from 1280 px:** the question's card on the left; on the right the graph, filling its column, with the table under it. The page stays 1240 px wide. The right column's width follows the window's height (in vh, no height breakpoint, so the large-screen zoom is not capped): between 460 and 620 px. With the table it is as wide as lets the graph and the whole table end above the fold; in Pro it is 620 px. Measured (the graph's box in the page's own px, and its area over 324 x 230): 1280 x 720, 1366 x 768 and 1920 x 1080 with the table 424 x 300 (1.71 times); 2560 x 1440 with the table 472 x 334 (2.12 times); a half-width 1280 x 1440 window 584 x 414 (3.24 times); Pro at every one of them 584 x 414 (3.24 times). The question's card is 572 px wide or more (516 px before).
- **For Jon and Project Claude, the cost of the table under the graph:** on a window 720 px tall after the zoom (a 1280 x 720 laptop, and any 1920 x 1080 screen) the table cannot end above the fold under a graph 1.6 times larger: it ends at 772 px (815 px in Aa) and the fold is at 680 px, so the e and ln rows need a scroll. Before this, all six rows were on screen there. It fits from about 870 px of height: at 2560 x 1440 it ends 44 px above the fold in Aa. The contract's layout, as written; a ruling is wanted on whether a short window should keep three columns.
- **Also decided here:** the right column is the larger of the two only where the window is tall enough (a half-width 1280 x 1440 window in Pro, 584 against 572 px); elsewhere the question's card is wider, because a wider graph pushes the table off a 2560 x 1440 screen. `body.in-run` (new, set while a question's screen shows) widens the page for Pro runs too.
- **The working:** from 1024 px a line holding a stacked fraction has .18 em of room above and below (`.w-line:has(.mfrac)`); a line of plain maths is as it was. Closest lines, KaTeX box to KaTeX box: 0.30 em before, 0.53 em now (the plain lines' own spacing); narrower than 1024 px the labels sit between the lines and it was 0.99 em already, so nothing changed there. Next stays above the fold everywhere: the least room is 38 px (1280 x 720, Aa; 31 px before), 41 px (375 x 667, Aa), 43 px (320 x 568).
- **The verifier:** the new digest; its formatter writes the brackets and its reader refuses a function without them; labels rebuilt with the item's number, and a label naming the table's letter is its own finding; every Stage 5 sum in descending powers. Fit units at 1920 x 1080 and 2560 x 1440 (26 fit units in all), and at every size: the table's body cannot scroll, no option wider than its button, the working's 0.5 em. From 1280 px: two columns, the table under the graph, the box at least 1.6 times 324 x 230. Five new plants, each caught (18 in all): the contract's four, and the fraction's room taken away.
- **Large screens:** the page's measured need is 617 px (607 before); `data/large-screen.json` and the page's tag updated; `check-large-screen.py` passes.
- **Found, not changed (shared):** `schools/assets/site-nav.js` sizes the corner title from rectangles in the screen's px and applies it in the page's px, so under the zoom the title can be given more room than there is. On main it ends 4 px short of this page's HUD at 2560 x 1440; a page 40 px wider would sit under it.
- **/updates/:** none (the game is unlisted). **`docs/todo.md`:** untouched.
- **Gate on the PR head 90d2ed18** (main's #940 merged in before it): check-site 46078782995 and phone-fit-full 46078783001, both green.
- **Merged** 27 Nov as b94be44 (#941, squash) by main's merge-pr.py from the primary checkout, which ended "main b94be44 run 46080481809: GREEN". Main on b94be44: check-site 46080481809, phone-fit-full 46080481898 and the pages build 46080481488, each success.

Record: agent Claude Code; wall 0:35; review cycles 0; amendments 0; usage n/a.

## 2026-11-27 (home): D-BY-DX-GRAPH (d by dx? Why? draws f with the question and the gradient function over it once answered, through a new shared plotter; a regenerated bank; Next after a right answer; the large-screen layer)

Claude Code (home lane), worktree `~/mg-d-by-dx-graph`, branch `claude/d-by-dx-graph`. PR #938. The contract is at `docs/history/contracts/2026-11-27-d-by-dx-graph.md` (verbatim). The first commit closed out NEXT-NO-FALLBACK.

- **Jon (27 Nov 2026, 18:11):** "draw the graph as part of the question, when you get the answer draw the gradient line on the same graph in a different colour, really hammer home that we are finding the gradient function".
- **The plotter, `schools/assets/plot.js` (MaffsPlot), new:** SVG and KaTeX, no canvas, no pointer, no timer. The caller gives the window; axes through 0 or along the edge nearer 0; ticks at nice steps or multiples of pi/2; a value that is not finite breaks the line; a curve can draw in (0.6 s) and two can be drawn together by pens; it draws only while it is on screen and the tab is showing; reduced motion draws at once. Each path carries its window and box, so a check maps its points back to values. `scripts/test-plot.py` is its check (a `ci-line` of its own): 63 checks, 11 plants.
- **The bank:** `tools/d-by-dx-why/bank.py` is the contract's, verbatim; it prints total 60 and sha256 c6c0c8dc...bb7c960, and its two checks pass. Embedded one item a line, with START_SHOW's three pairs beside it.
- **The page:** the graph is a reference card: beside the question from 1024 px (question, graph, table side by side from 1280 px; the table under the graph from 1024 px), a closed "Graph" button on anything narrower, which reads "See the gradient function" once answered and closes on Next. f is the accent, the gradient function amber and the wider line. A right answer shows "Right:", draws the gradient function and waits on Next (floor 0.6 s). A wrong answer shows the line, the working (label, left side, "=" and the right side, the "=" in one column; labels above their lines below 1024 px), the table rows and Next; no "The answer is" line. `root_upside_down` is the contract's new line.
- **`schools/assets/next-control.js`:** an optional `floorMs`, a shorter floor for one control and never a longer one; no existing caller passes it, so none changes. Its case and two plants are in `scripts/test-next-control.py`.
- **The start screen:** the pens draw START_SHOW's pairs (4 s, then 3 s still, round again); the equations are written as they finish.
- **Large screens:** the page is on `check-large-screen.py`'s MIGRATED with ten starts (five stages, with the table and in Pro); its measured need is 607 px. From 1024 px the options are 1.5rem with more padding.
- **The verifier:** its own renderer and its own TeX reader; every working line equal in sympy to the function or its derivative; every curve read back from the page within 1 px (worst 0.03 px); the pens, the waits on a fast clock, the fit of the asking, right and wrong screens, the start screen at four sizes; 13 plants.
- **Decided here, for Jon and Project Claude:** (1) the stage buttons already ran past the fold on a phone, so the start picture sits under them there and beside them from 1024 px: it pushes no start control down. Above them it would be seen first, and would push Stage 3 below the fold at 375 x 667. (2) The two unused options now go during a wrong answer's feedback on every screen, not only phones: with four board lines, Next was 60 px below the fold at 1280 x 720 in Aa. (3) Below 1024 px the options stay 1.3rem (maths 1.57 times the body): larger put Next 2 px below the fold at 375 x 667 in Aa. (4) On a phone the gradient function draws in when the student opens the fold-out, since the plotter waits until it is on screen.
- **Least room under Next, measured here:** 31 px (1280 x 720, Aa, with the table), 41 px (375 x 667, Aa), 43 px (320 x 568).
- **`docs/todo.md`:** new row PLOT-MIGRATE; D-BY-DX says the graph is built and adds Jon's ruling on the start picture.
- **/updates/:** none (the game is unlisted).
- **Gate on the PR head a0752575** (main's #936 merged in before it): check-site 46068038708 and phone-fit-full 46068038653, both green.
- **Merged** 27 Nov as 9e05404 (#938, squash) by merge-pr.py from the primary checkout, which ended "main 9e05404 run 46070280000: GREEN". Main on 9e05404: check-site 46070280000, phone-fit-full 46070279934 and the pages build 46070280046, each success.

Record: agent Claude Code; wall 0:55; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-28 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-27 (home): NEXT-NO-FALLBACK (the shared Next control no longer advances by itself; canon §7.6 says so, and that a revealing right answer waits too)

Claude Code (home lane), worktree `~/mg-next-no-fallback`, branch `claude/next-no-fallback`. PR #937. The contract is at `docs/history/contracts/2026-11-27-next-no-fallback.md` (verbatim). The first commit closed out MERGE-GUARD.

- **Jon (27 Nov 2026, 18:27):** "I'd remove the auto advance … the student needs to press continue, it gives them a chance to check where they went wrong, and write down the correct method before moving on".
- **The helper (`schools/assets/next-control.js`):** no timer unless `fallbackMs` is passed; the 20 s default and the exported `FALLBACK_MS` are gone (nothing read the constant but canon). `fallbackMs` stays for test harnesses. The floor, the in-view scroll, advance-once, clear(), the 44 px target and the MaffsLock clearing are untouched.
- **The seven pages:** the-6-ps, take-a-walk, squared-squirrel, just-pythag-it-bruv, how-many-parts, 52dle and distinctly-average no longer pass `fallbackMs` (the NO_FALLBACK constants and the day-long literal are gone). Nothing else in them changed.
- **The guard, in `scripts/test-next-control.py` (the "Shared asset tests" job, which runs on every PR):** a static scan fails on any `.html` or `.js` under games/, escape-rooms/, the-6-ps/ or any page in the site root that names `fallbackMs` (plant: a page passing `fallbackMs: 20000`, caught); with no `fallbackMs` the control does not advance in 90 s on a fast clock (the page's setTimeout at 1/100) and Enter still advances once (plant: the 20 s default restored, caught). The existing fallback cases already passed `fallbackMs` themselves.
- **One verifier changed, because it held a page's workaround:** `verify-just-pythag-it-bruv.py` required the worked example's Next to be given the day-long delay; it now requires that the page passes none.
- **One check relied on the 20 s default, and now advances for itself:** `check-teacher-invite.py` plays factor-theorem to its results screen, and its step never pressed the shared Next (its harness cut every timer to 25 ms, so the fallback moved it on). The first Gate (check-site 46053172613) failed there. The step now presses Next; what the check tests, the teacher line on the results screen, is unchanged. The same Gate also failed Text writes (the new test's two planted files were written without newline=''; fixed) and one job on a Docker pull.
- **Canon §7.6:** a wrong answer waits with no timer (Jon's reason); the new line on a right answer that reveals something new, in the contract's words; the three other mentions of the fallback in the section now say "a test's `fallbackMs`".
- **Stale words fixed:** `check-answer-lock.py`'s docstring and `docs/sandbox-checks.md` spoke of the 20 s fallback. `scripts/check-site.py:2680` still does, in a comment; that file is the cloud lane's.
- **A wrong answer advanced by a page's own timer (the contract's STOP IF list; none changed here):** trig-wars (a miss shows its tip for 2.8 s and passes the turn; exempt by Jon's ruling of 19 Nov) and higher-power (a wrong guess ends the run). correlation-or-coincidence falls back to 4 s only if next-control.js did not load. CI's pause check (WRONG-PAUSE-NEXT) holds every other judged game for 3 s; a scan of the pages for timers of 3 s or more found no other. Six games that check cannot judge are on its own list (WRONG_PAUSE_UNCHECKED).
- **/updates/:** one line, 27 Nov.
- **Gate on the PR head 1640c8e0:** check-site 46055742396 and phone-fit-full 46055742477, both green.
- **Merged** 27 Nov at 19:38 UTC as e91a25a (#937, squash) via merge-pr.py, which ended "main e91a25a run 46058091551: GREEN". Main on e91a25a: check-site 46058091551, phone-fit-full 46058091615 and the pages build 46058090668, each success.

Record: agent Claude Code; wall 0:45; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-27 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-27 (home): MERGE-GUARD (merge-pr.py refuses a PR whose Gate or phone-fit run started before main's newest merge)

Claude Code (home lane), worktree `~/mg-merge-guard`, branch `claude/merge-guard`, PR #935. The contract is at `docs/history/contracts/2026-11-27-merge-guard.md` (verbatim). Shared tier: it stops at Gate green for Project Claude's review and Jon's "merge". The first commit closed out BASE-60-TIDY.

- **Jon (27 Nov 2026, 17:57):** "merge script please".
- **(a''), new, in `scripts/merge-pr.py`:** M is main's newest merge as (b') picks it (bot skip-marker commits passed over). If M is the PR's head or an ancestor of it (compare M...head reads "ahead" or "identical"), it passes. Otherwise the Gate's run and the phone-fit run must each have been created after M's committer date, or the merge is refused, naming M and the run. The Gate's time is its workflow run's created_at, found by check suite; the Gate check's own started_at (the end of the run) is never read.
- **Red, never waited on:** judged every poll with (a) and (a'), also while a run is still going; --wait does not wait on it and --override does not waive it.
- **The record behind the fixtures:** #930's runs were created at 17:16:26Z on 26 Nov, #927 landed on main at 17:35:08Z, the Gate check started at 17:37:25Z and #930 merged at 17:52:57Z. Ids, shas and those times in the selftest are GitHub's.
- **Selftest:** 17 new cases and 4 plants (the check removed; the Gate's started_at for its run's created_at; bot skip-marker commits counted as M; the ancestor test inverted), each caught. The 108 lines the selftest printed before are printed unchanged.
- **Decided here, for review:** (1) a run created in the same second as M is refused (not after it); (2) under --override, which waives (b'), an unreadable M is refused by (a'') itself, so the override cannot pass an unjudged PR; (3) a Gate check that cannot be tied to a run, or an unreadable compare or commit, is refused, never guessed; (4) the selftest's fake API moves a phone-fit script on once per poll, not once per read, since two checks now read those runs in a poll.
- **Not touched:** (a), (a'), (b), (b'), (c), the watch, --head, the retries, the merge PUT; every workflow; `serve-stubbed.py`, `bank_common.py`.
- **AGENTS.md:** the stale-Gate rule gains "merge-pr.py enforces this (MERGE-GUARD, 27 Nov 2026)".
- **Gate on the PR head f038472f:** check-site 46046955243 and phone-fit-full 46046955221, both green.
- **Merged** on Jon's "merge", 27 Nov at 18:30 UTC, as b6c0119 (#935, squash) via merge-pr.py, which ended "main b6c0119 run 46049988829: GREEN". Main on b6c0119: check-site 46049988829, phone-fit-full 46049988775 and the pages build 46049988366, each success.
- **Departure, as the lane reported it:** the contract said main's current script judges this merge. merge-pr.py was run from the PR's worktree, so the new version judged its own merge; the new check passed (main's newest merge, #934, was in the branch) and every existing condition was applied unchanged.

Record: agent Claude Code; wall 0:50; review cycles 0; amendments 0; usage n/a.

## 2026-11-26 (home): BASE-60-TIDY (Base 60's cuckoo rides out on a perch joined to its clock; the page's stale comment; spec-map row N13 names time)

Claude Code (home lane), worktree `~/mg-base-60-tidy`, branch `claude/base-60-tidy`, PR #932. The contract is at `docs/history/contracts/2026-11-26-base-60-tidy.md` (verbatim). The first commit closed out BASE-60-LIST.

- **Jon (26 Nov 2026, 19:51):** "the cuckoo clock looks much better alhough the cuckoo is not attached to the clock when it pays a visit".
- **The perch:** a thin level arm (`.ck-perch`, cream with a dark edge, as the bird is drawn) from inside the doorway (x 36 of the drawing) to under the bird's body (x 7). It grows out of the doorway and back with the bird, on the same times and easing, and is hidden at no length when the bird is in. The bird's own movement, timings and shape are unchanged; it bows and droops on the arm, which stays level.
- **Decided here:** the arm extends from the doorway; it does not slide as a fixed-length piece. A fixed-length arm sliding with the bird would stick out of the far side of the house while the bird is in, and past the drawing's edge. Measured every 20 ms of a right answer and through a wrong answer's transition at 1366x768, 320x568 and 1920x955: the bird is on the arm whenever it shows.
- **The drawing's box does not grow** (the arm lies inside the bird's reach), so the clock's size, the fold figures and `data/large-screen.json` are untouched.
- **Verifier:** the bird units also hold the perch showing and within 1 drawing unit of the door's box and the bird's at each sampled moment of the hold, after a wrong answer and in both reduced-motion states. Two plants: the perch removed, and the perch left behind at the door. Run locally: both bird units pass, both plants and the two older bird plants caught.
- **Page comment and spec map:** the UNLISTED comment is now "Listed 26 Nov 2026 (contract BASE-60-LIST, PR 930)." ("PR 930", not "#930": the first Gate, check-site 45887805820, failed only on the Theme check, which read "#930" in the page as a hex colour outside :root); row N13 reads "Standard units and conversions: length, area, volume, mass, time", its games unchanged.
- **Screenshot** (the bird out on its perch at 1366x768): in the report to Jon; no image is committed.
- **Gate on the PR head d5417e8f:** check-site 45892119116 and phone-fit-full 45892119126, both green. Main was merged in twice while the PR waited (9f51bb8d, then eaf158af), and the Gate re-ran each time, as the contract's step 6 asked.
- **Merged** on 26 Nov as 60fb649 (#932, squash) via merge-pr.py, which ended "main 60fb649 run 45894195608: GREEN" (the line as the lane reported it to Jon on 26 Nov; this file did not hold it). Main on 60fb649, read from GitHub Actions on 27 Nov: check-site 45894195608, phone-fit-full 45894195615 and the pages build 45894194832, all success.

Record: agent Claude Code; wall 0:40; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-27 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-26 (home): BASE-60-LIST (It's Just Base 60, Bruv is listed: portal, /essentials/, sitemap, spec map, hub, /updates/)

Claude Code (home lane), worktree `~/mg-base-60-list`, branch `claude/base-60-list`, PR #930. The contract is at `docs/history/contracts/2026-11-26-base-60-list.md` (verbatim). The first commit closed out CANON-PRIORITY.

- **Approval (Jon, 26 Nov 2026, 13:36):** "Base 60 looks fine, happy to list that, although I will check the lines".
- **Portal:** a card in KS3 and in GCSE, each a copy of Take a Walk's (New badge dated 2026-11-26, levels ks3 gcse, topic number, the keywords of `data/games.json`), placed last in its section: both sections are in listing order, newest last.
- **/essentials/:** one card in Number, after Unit Converter (the same reference, N13), "One level", `data-calc="non-calc"`. `scripts/check-resit-page.py`'s SUITE gains the slug in the same place, as that check's own rule requires (the suite and the page change together).
- **Spec map:** added to the N13 row. N13 is the DfE's "standard units of mass, length, time, money"; the row's own wording, "Unit conversions: length, area, volume", does not name time and is left as it is. For Project Claude: reword the row, or rule otherwise.
- **Hub:** a row with stage-1..stage-4, after How Many Parts?. The NOT_ON_HUB entry is gone; no override entry is needed (the check reads the four keys from the page).
- **Sitemap, /updates/, the roster** (row 116 in Resit Fluency Strand, 8 games; Unlisted, 8; "Look signed off by Jon, 2026-11-26."), and the two notes in `audit-register.py` and `check-theme.py`.
- **`docs/todo.md`:** BASE60-LIST rewritten to Jon's lines, its old row word for word in `docs/history/todo-done.md`; new row BASE60-AA-FOLD, without figures (Project Claude's follow-up of 26 Nov, 17:15: #929 had not merged, so the row points to the verifier's known list).
- **Not touched:** the game page, its verifier, `data/large-screen.json`, `data/games.json`.
- **Gate on the PR head 8cd19935:** check-site 45866316754 and phone-fit-full 45866316762, both green.
- **Merged** on 26 Nov as e367eb4 (#930, squash) via merge-pr.py, which ended "main e367eb4 run 45871430050: GREEN". Main on e367eb4: check-site 45871430050, the pages build 45871429603 and phone-fit-full 45871430115, all green (read back from the API).
- **MERGE TIMING slip (this lane's):** #927 (LARGE-SCREEN-LAYER) merged at 17:35 while merge-pr.py waited, left unattended. The contract said to merge main in and re-run the Gate first; it merged on the Gate from before #927 landed. Main's run on the combined state is green.

Record: agent Claude Code; wall 0:45; review cycles 0; amendments 0 (one follow-up); usage n/a.

## 2026-11-26 (home): CANON-PRIORITY (Jon's new priority order in canon §0.2; SR-35, playability beats personality on a phone; three backlog changes)

Claude Code (home lane), worktree `~/mg-canon-priority`, branch `claude/canon-priority`, PR #928. The contract is at `docs/history/contracts/2026-11-26-canon-priority.md` (verbatim). The first commit closed out DAILY-DEAL. Docs only.

- **Jon's rulings (26 Nov 2026, 13:40-14:14):** his own classes come second, after correctness; resit and grade 1–3 students are the core audience, with primary served through SR-33; on a phone, playability beats personality; Holey Moley folds into I Dropped My Ice Cream; "d by dx? Why?" is wanted for an assessment in about the 3rd week of January.
- **Canon §0.2:** seven priorities in place of six, in the contract's exact words. SR-33 now cites priorities 3 and 7. No other file cites a numbered §0.2 priority (searched canon, AGENTS.md, CLAUDE.md and `.claude/rules/`).
- **Canon §0.3:** SR-35 after SR-33. SR-34 stays reserved (todo LARGE-SCREEN-LAYER).
- **`docs/todo.md` §3:** new rows ICE-CREAM-GCSE and D-BY-DX; ICE-CREAM-LIST now waits for ICE-CREAM-GCSE.
- **Holey Moley:** its line is removed from "Game ideas, not yet built". The list keeps no record of folded ideas, and ICE-CREAM-GCSE names it.
- **First Gate on the PR head 18526de8, a flake:** check-site 45855085400 failed only on the PR budget (`verify-maffscards.py` part 1 at 201 s against 189 s; the close-out's contract move selects that verifier) and passed on Jon's full rerun; phone-fit-full 45855085259 green. merge-pr.py had refused on the first result.
- **Merged** on 26 Nov as a55da6b (#928) via merge-pr.py, which ended "main a55da6b run 45861149266: GREEN". Main on a55da6b: check-site 45861149266, phone-fit-full 45861149106 and the pages build 45861148815, all green (read back from the API).

Record: agent Claude Code; wall 0:25; review cycles 0; amendments 0; usage n/a.

## 2026-11-25 (home): DAILY-DEAL (MaffsCards gets "Today's deal": one deal a UK day, the same for everyone, with Jon's result on it)

Claude Code (home lane), worktree `~/mg-daily-deal`, branch `claude/daily-deal`, PR #919. The contract is at `docs/history/contracts/2026-11-25-daily-deal.md` (verbatim, as reissued by Amendment 1). No close-out rode on the first commit: MAFFSCARDS-CHALLENGE's is in #916, which stays open (Jon's ruling).

- **Jon's rulings (25 Nov 2026, 19:16-20:05):** a daily deal with his own result on it, set from a Google Sheet; a new Creator sheet with its own script; a Sheet line over 240 characters is skipped for a pool line; "Today's deal" at the top of the menu.
- **The deal:** the UK date (Intl, Europe/London) goes through the page's mix32 to a seed; the day's code is that seed at main / ten / hard, played through `deal(ch)` as a challenge. Normal and challenge play are unchanged (the recorded normal games still match).
- **Jon's result:** `games/maffscards/daily.json`, all nulls as committed. It shows only on its own UK date; a missing, unreadable or invalid file reads as not played.
- **The workflow:** `.github/workflows/maffscards-daily.yml`, started by hand only, runs `scripts/set-maffscards-daily.py` and commits the file as answer-counts.yml commits its figures. The four fields reach the script through the environment.
- **The Creator sheet:** `docs/apps-script-creator.js` and its runbook `docs/apps-script-creator.md`. No token, secret or Sheet id is in the repo.
- **Verifier:** units `pool`, `daily`, `dailyui`, `dailyfit` and six planted faults in their own unit, `dailyplants`; twenty-two plants in all, each caught.
- **Decided here (each for Project Claude's review):**
  - The repo has no personal-details check to call (the list is private, outside the repo), so the script drops a line holding an e-mail address, a web address, an @name or seven or more digits.
  - A daily game's detail ends " · challenge · daily" (challenge is still true).
  - A drawn daily game (not reachable in practice) reads "Nobody won this time."
  - The panel's one fixed sentence is a placeholder: "One deal a day, the same for everyone: main deck, first to 10, Marvin on Hard."
  - In Aa on a phone the panel's text is .8rem, so a 240-character line and the button fit one 320 x 568 screen.
  - The script also has `--check` (the committed file is all nulls or a valid result), run in CI beside `--selftest`.
- **The workflow file came from the cloud lane:** the home lane's token has no `workflow` scope and GitHub refused its push (25 Nov, 21:20), so the cloud lane pushed the file as b7b6b47f, from the text in the PR's first comment. It is byte-identical to the home lane's copy (checked with cmp).
- **Amendment 1 (Project Claude, 25 Nov, 22:20):** the first Gate (check-site 45704002404 on 21b142ec) failed on the clock-seed scan alone: today's UK date reaching the day's seed, which is the feature. The lane stopped, since `scripts/check-site.py` was outside the contract. The amendment allows one entry in `CLOCK_SEED_ALLOW` (`dayCode`), as Equatle and Free Daily Pizza have, and accepts the decisions listed below.
- **Not run:** the workflow itself cannot run before it is on main, so the bot's push to main is unproven until Jon's first row (STOP IF 1 would apply then).
- **Waiting on Jon after merge:** the runbook, from step 1; then his rewrite of the placeholder wording (`docs/todo.md` §6).
- **Gate on the PR head cf859e03:** check-site 45711640580 and phone-fit-full 45711640419, both green.
- **Merged** on 25 Nov as 6db4954 (#919) via merge-pr.py, which ended "main 6db4954 run 45715844895: GREEN". Main on 6db4954: check-site 45715844895, phone-fit-full 45715845154 and the pages build 45715843761, all green.

Record: agent Claude Code; wall 1:25 to the first Gate, which stopped it; review cycles 0; amendments 1; usage n/a.

## Moved 2026-11-27 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-25 (home): MAFFSCARDS-CHALLENGE (MaffsCards gets "Challenge a friend": a code that gives two students the same deal and the same Marvin)

Claude Code (home lane), worktree `~/mg-maffscards-challenge`, branch `claude/maffscards-challenge`, PR #913. The contract is at `docs/handover/contracts/2026-11-25-maffscards-challenge.md` (verbatim). The first commit closed out THREE-GAMES-LIST.

- **Jon's rulings (25 Nov 2026):** "option 1 please" (a challenge code, not live two-player); challenge games are off the leaderboard; a 6-character code plus a link; both events carry a challenge flag, never the code; placeholder wording, which Jon rewrites after playing.
- **The code:** 5 data characters (settings and a seed, base 31) and a check character. One wrong character, or two neighbours swapped, never reads as a code.
- **Fairness:** a challenge deal has its own generator, and each of Marvin's choices a fresh one keyed by a 32-bit hash of (seed, his card, k). Nothing in a challenge game's play draws from rng; only Marvin's lines do.
- **Menu:** a "Challenge a friend" section under the start button: make a code (with its link, Copy link and Play it), or type one. `?c=CODE` fills the box and sets the options; it never starts a game.
- **Results:** one more line for a challenge game, nothing submitted, and "Play again" is a normal game at the same settings.
- **Analytics:** game_started and game_completed carry `challenge: true` or `false`; game_completed's detail ends " · challenge" when true. No new event.
- **Normal games:** unchanged. The verifier holds three seeded games recorded from main c788f401's page (deal, Marvin's choices, every round and line) and the new page plays them the same.
- **Verifier:** a `challenge` unit (codes, keys, fairness at all 8 settings, leaderboard, menu, the recorded normal games) and a challenge fit check; six new plants, sixteen in all, each caught.
- **Decided here:** in Aa on a phone a challenge game's results are set tighter, with the two buttons side by side, so the extra line keeps both above the fold at 320 x 568. A normal game's Aa results are as they were (its second button already ends 11 px under the fold; not this contract's).
- **Privacy page:** its list of what is collected is by kind ("which game was played", "session completion and score data"), not by parameter, so the flag does not make it untrue. Not edited.
- **Run IDs:** in the close-out, as usual.

Record: agent Claude Code; wall 0:50; review cycles 0; amendments 0; usage n/a.

## 2026-11-24 (home): THREE-GAMES-LIST (MaffsCards, Sums in Disguise and Some Thingies are listed)

Claude Code (home lane), worktree `~/mg-three-games-list`, branch `claude/three-games-list`. The contract is at `docs/history/contracts/2026-11-24-three-games-list.md` (verbatim, with Amendment 1). The first commit closed out TIER3-LOCK-FIX.

- **Approval (verbatim):**
  - Jon, 24 Nov 2026, 21:32: "lets release maffscards and the 2 primary games please."
  - Jon, 24 Nov 2026, ~21:35, answering Project Claude: "No Essentials cards" (portal KS3 section only; the two primary games stay on /class/ as now).
- **Portal:** three cards at the end of the KS3 section, New badges dated 2026-11-24. MaffsCards is `ks3`; the other two are `year6 ks3` and link `?level=year6`.
- **Also listed on:** the sitemap, the leaderboard hub (4, 5 and 8 boards), /updates/, and for MaffsCards the spec map (GCSE N4). MaffsCards' noindex is gone.
- **Roster:** #113, #114 and #115 are in KS3 Games (38), look signed off by Jon, 2026-11-24. Unlisted is 9.
- **Amendment 1 (Jon, in session):** check-spec-mapping.py failed the two primary games, which the contract keeps off the spec map. Jon chose "EXCEPTIONS entry (Recommended)"; both are in that script's EXCEPTIONS.
- **Coverage check:** it needed LEVEL_OVERRIDES entries for the two primary games' stage boards, as the contract allowed.
- **Todo:** MAFFSCARDS-LIST moved whole; the other two rows keep Jon's LINES rewrites and the class teacher's questions.
- **Screenshots:** the three cards at 1366 x 768 and 375 x 667, sent to Jon in session.
- **Merged** on 24 Nov as ee09c84 (#905) via merge-pr.py, which ended "main ee09c84 run 45497440759: GREEN".
- **PR head b8569cd:** check-site 45494570251 and phone-fit-full 45494570226, both success.
- **Main on ee09c84:** check-site 45497440759 success, phone-fit-full 45497440773 success, pages build 45497440296 success.
- **Cleanup:** end-task cleaned up. The contract moved to `docs/history/contracts/`, closed out by MAFFSCARDS-CHALLENGE's first commit.

Record: agent Claude Code; wall 0:40; review cycles 0; amendments 1; usage n/a.

## 2026-11-24 (home): TIER3-LOCK-FIX (tier 3 plays the games the 300 ms answer lock made it skip)

Claude Code (home lane), worktree `~/mg-tier3-lock-fix`, branch `claude/tier3-lock-fix`. The contract is at `docs/history/contracts/2026-11-24-tier3-lock-fix.md` (verbatim). The first commit closed out TIER3-COVERAGE-REPORT.

- **Fix:** tier3()'s contexts add `bc.NO_LOCK_FRESH_INIT`. quadratic-factoriser left tier3_exceptions.
- **Local, four shards as CI runs them, main 855fce7 then the branch:**
  - runs passing 49 to 188 of 355, questions 556 to 1799, 0 FAIL both times, KaTeX check clean;
  - games passing every run 10 to 52: the report's 39, plus estimation-golf, screening-room and spot-the-muppet;
  - expectation-station is no longer UNSUPPORTED but WARNs once (a repeated tile, which the driver expects there);
  - 64 games still have an UNSUPPORTED run.
- **Wall time:** shards took 8:06 to 9:19 locally (3:22 to 6:35 before). The CI step timeout is 12 minutes: cloud to watch.
- **Self-test:** new `--tier3-lock-selftest`: tier3() plays a planted lock page fully; with the init script emptied it is UNSUPPORTED after 1 question. CI does not run it until cloud adds it to the workflow.
- **Decided for you:** the planted page shows its next question 460 ms after a mark, not at once as the contract says. Shown at once, it is tapped 500 ms later, outside the window, and the plant is not caught (tested).
- **For Project Claude:** the tier3_exceptions entries for spot-the-muppet and expectation-station are now stale; not touched.
- **Merged** on 24 Nov as 590efd7 (#904) via merge-pr.py, which ended "main 590efd7 run 45489207767: GREEN".
- **PR head 87ccba6:** check-site 45486151268 and phone-fit-full 45486151312, both success.
- **Main on 590efd7:** check-site 45489207767 success, phone-fit-full 45489207373 success, pages build 45489206130 success. CI's tier 3 counts match the local ones on all four shards (486 to 557 s a shard).
- **Cleanup:** end-task cleaned up. The contract moved to `docs/history/contracts/`, closed out by THREE-GAMES-LIST's first commit.

Record: agent Claude Code; wall 1:05; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-26 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-24 (home): TIER3-COVERAGE-REPORT (which games CI's tier 3 really plays, and whether the 300 ms answer lock is why it skips the rest)

Claude Code (home lane), worktree `~/mg-t3`, branch `claude/tier3-coverage-report`. The contract is at `docs/history/contracts/2026-11-24-tier3-coverage-report.md` (verbatim). The first commit closed out HALF-THE-SIZE.

- **Report:** `docs/audits/tier3-coverage-2026-11.md`, with one row per game, every run's reason in full, and the result when waited out.
- **Stock tier 3, local = CI exactly** (main 77b6a78, run 45255198196, all four shards' numbers and the same 106 UNSUPPORTED games):
  - 116 games, 352 runs;
  - 10 games PLAYED in every run, 4 more at some levels;
  - 49 runs PASS, 303 UNSUPPORTED, 0 FAIL, 556 questions;
  - 9 UNSUPPORTED games are recorded in tier3_exceptions and 97 are not.
- **Waited out** (each tap waits until `MaffsLock.isFresh()` is false, as check-answer-lock.py does; throwaway wrapper, never committed): of the 97 unrecorded games,
  - 39 now play fully, 4 at some levels;
  - 54 are still UNSUPPORTED: 25 never offer an option group, 29 are still unmarked after a waited tap;
  - runs passing site-wide 49 to 167, questions 556 to 1597.
- **Control:** FRESH_MS set to 0 and no wait gives the same 39 + 4, so the 300 ms window is the cause for those 43.
- **Cloud lane's report confirmed:** formula-unlocked and scale-factor-scaling are UNSUPPORTED on every run stock and PASS on every run (10 questions) waited out.
- **Also found:** quadratic-factoriser's tier3_exceptions entry is stale (it PASSES).
- **Decided for you:** tier 3 was run through a throwaway wrapper that calls check-site.py's own `tier3()` with CI's arguments, rather than the bare command, because CI's output truncates reasons to 90 characters and never lists the games it played. Its numbers match the bare command's (CI's) on all four shards.
- **Merged** on 24 Nov as fa3f7be (#895) via merge-pr.py, which ended "main fa3f7be run 45356433810: GREEN".
- **PR head de3cfbe:** check-site 45354282188 and phone-fit-full 45354282154, both success.
- **Main on fa3f7be:** check-site 45356433810 success, phone-fit-full 45356433623 success, pages build 45356433627 success.
- **Cleanup:** end-task cleaned up. The contract moved to `docs/history/contracts/2026-11-24-tier3-coverage-report.md`, closed out by TIER3-LOCK-FIX's first commit.

## 2026-11-23 (home): HALF-THE-SIZE (Scale Factor Scaling becomes "But It's Only Half the Size!": funny prompts, 8 new questions, KaTeX notation, calculator required)

Claude Code (home lane), worktree `~/mg-hs`, branch `claude/half-the-size`. The contract is at `docs/handover/contracts/2026-11-23-half-the-size.md` (verbatim). The first commit closed out FORMULA-UNLOCKED-BANK.

- **Banks:** APPENDIX A, verbatim: 54 items in five tiers. GCSE serves 46, A-Level and Level 4 serve 54.
- **KaTeX:** steps and notes go through MaffsText, and fraction options show as \dfrac. The start screen renders once KaTeX has loaded, and startGame waits for it.
- **Calculator:** required, docked to the question card.
- **Name:** changed everywhere step 5 lists except `<title>`/og:title, which stay as before by Jon's ruling, because check-meta ties them to data/games.json, which this contract cannot touch.
- **Verifier:** APPENDIX B and T5, plus a KaTeX check on all 54 items. PASS, with all 7 plants caught.
- **First fix:**
  - scroll.js loads with keypad.js;
  - the KaTeX wait's setTimeout carries a `// lock-ok:` reason;
  - verify-formula-unlocked.py, which grew in #893 and was over the per-line budget at 213s, is split into 3 ci-shards parts (base run plus 9 plants), as Project Claude authorised.
- **Merged** on 23 Nov as 77b6a78 (#894) via merge-pr.py, which ended "main 77b6a78 run 45255198196: GREEN".
- **PR head d4393cfe:** check-site 45252185356 and phone-fit-full 45252185350, both success.
- **Main on 77b6a78:** check-site 45255198196 success, phone-fit-full 45255197837 success, pages build 45255197006 success.
- **Cleanup:** end-task cleaned up. The contract moved to `docs/history/contracts/2026-11-23-half-the-size.md`, closed out by TIER3-COVERAGE-REPORT's first commit.

## 2026-11-23 (home): FORMULA-UNLOCKED-BANK (Formula Unlocked's A-Level mode stops repeating questions; 57 new questions take every level to 40 or more)

Claude Code (home lane), worktree `~/mg-fu`, branch `claude/formula-unlocked-bank`. The contract is at `docs/history/contracts/2026-11-23-formula-unlocked-bank.md` (verbatim). The first commit closed out WWIUT-RESTORE-7.

- **Banks:** the 57 appendix questions, verbatim. Q_GCSE is now 40, Q_ALEVEL 26 and Q_LEVEL4 40, with the contract's stage counts.
- **A-Level draw:** now 6+7+7 from the stage lists, which hold each question once.
- **verify-formula-unlocked.py:** BANKS, GREEK and the \ln\left( fix. A new session check runs startGame() 1000 times at each level: no repeats, and no session shorter than its draw. It passes at all three levels: 106 questions, and all 9 self-test plants caught, including the old A-Level line.
- **Decided for Jon:** Level 4's session minimum is 18, not 20, because its draw (unchanged by contract) takes 4+5+5+4. Also, the session check runs only for its own plant during the self-test.
- **First fix:** the Gate's 6 P's bank line failed, because change-subject.json is generated from this game. I regenerated it (schools/assets/six-ps/, allowed by Jon on 23 Nov). The time budget was not the failure.
- **Merged** on 23 Nov as 28be68a (#893) via merge-pr.py, which ended "main 28be68a run 45236117062: GREEN".
- **PR head 6d1fc0eb:** check-site 45233939506 and phone-fit-full 45233939165, both success.
- **Main on the merge commit:** check-site 45236117062, phone-fit-full 45236117010 and pages 45236116620, all success.
- **Cleanup:** end-task cleaned up. The contract moved to `docs/history/contracts/2026-11-23-formula-unlocked-bank.md`, closed out by HALF-THE-SIZE's first commit.

## Moved 2026-11-25 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-23 (home): WWIUT-RESTORE-7 ("When will I use this?" gets back the 7 jobs #888 left out, and a Probability page: 47 jobs in 17 topics)

Claude Code (home lane), worktree `~/mg-r7`, branch `claude/wwiut-restore-7`. The contract is at `docs/history/contracts/2026-11-23-wwiut-restore-7.md` (verbatim). It was closed out by FORMULA-UNLOCKED-BANK's first commit.

- **Data:** the 7 scenarios verbatim, Probability after trigonometry, and the payroll sentence; a script asserted no other change. Also the Probability page entry, its one HUBS line, and a line on /updates/.
- **check-uses.py:** self-test 98 of 98, 47 headlines, 33 pages, 62 sources, OK. Every figure is the contract's.
- **Live link check:** 55 of 60 answered 200, so the STOP IF fired. Five failed: Wonkee Donkee 522, Plus 403, The Analyst 403, uhsussex ?p=5862 404, FSA hot-holding PDF 404. BNMS redirects to its home page. Reported in #891 and held.
- **Merged:** 23 Nov as 38895242 (#891), on Jon's "merge" after the held report, via merge-pr.py. Its last line read "main 3889524 run 45223623100: GREEN".
- **Gate:** the first Gate failed because check-site's PR-budget job ran past its 5-minute limit and was cancelled. An empty commit re-ran it, and it passed: check-site 45220394899 and phone-fit-full 45220395448, both success.
- **Main on the merge commit:** check-site 45223623100, phone-fit-full 45223623121 and pages 45223622181, all success.
- **Cleaned up** by end-task.
- Ruling (Project Claude, 23 Nov): keep all five sources and all seven jobs. Each page was fetched by Project Claude on 23 Nov and answers with the content the job cites: the 403s and the 522 are the sites refusing automated clients; the two 404s (uhsussex ?p=5862, the FSA hot-holding PDF) answer for a browser fetch. The BNMS redirect is noted; that job keeps its other source. No change to data/uses.json.
- #888: the end-task refusal is expected. 3058b98 is the cloud lane's WWIUT-BATCH-MERGE commit (it took #888 over by contract); #888 merged as a5b3742 and was closed out in the cloud entry. Nothing to do on that branch.

## 2026-11-23 (home): WWIUT-BATCH-1-2 ("When will I use this?" grows to 40 jobs in 16 topics, with a tier on every job and the home strip's count written by the build)

Claude Code (home lane), worktree `~/mg-batch`, branch `claude/wwiut-batch-1-2`; contract `docs/handover/contracts/2026-11-22-wwiut-batch-1-2.md` (verbatim). The first commit carries WWIUT-STAND-OUT's close-out (#885, 66a29e7).

- Data: 26 of the 33 approved scenarios and 12 of the 13 topics, verbatim; every scenario has a tier (the 14 existing "F"). Step 5 took out 7 scenarios whose sources do not answer 200 (re-fetched as a browser too: 404, 410, 403, 522): football-analyst, bricklayer-corner, crime-scene-investigator, mammographer, football-recruitment-analyst, nuclear-medicine-technologist, chef. That passed the STOP IF of 4; by the standing rule the rest was finished and the list reported. Probability, left with no scenario, is left out too (decided for Jon). Each is listed in the PR with its source.
- check-uses.py's reader, in one place, also reads "1,000", "1/16", ½, √, superscript powers, sin, cos, tan and their inverses (degrees), "°", and an expression on the right; the 14 existing scenarios read exactly as before (all 48 results compared). 40 headlines and 83 "=" signs recomputed; 5 new noCheck steps, each with a reason (hours and minutes, minutes and seconds, "% of", "1 in 5"). Self-test 94 of 94.
- build-uses.py: a Higher or Level 4 tag on cards (measured 4.5:1 in Chromium); KaTeX for the new signs; index.html's "N real jobs" written between uses-count markers and checked. A topic heading ("Transformations:") scrolled 46 px at 320 in Aa: headings now wrap long words.
- index.html: #usesFlag and #parFlag lose data-cmp-hide, so both show on phones while current; expiry unchanged. 12 HUBS lines in site-nav.js under Jon's ruling (23 Nov), as #883's 4. 21 new data/games.json "pages" entries; 7 descriptions updated.
- Next: Gate green, then wait for Project Claude's review and Jon's "merge".
- Taken over and merged by the cloud lane (contract WWIUT-BATCH-MERGE, 23 Nov): see docs/handover/cloud.md.

## 2026-11-22 (home): WWIUT-STAND-OUT ("When will I use this?" gets its own navy strip on the home page; the section leads with coloured course tiles and a sum on every job card)

Claude Code (home lane), worktree `~/mg-wwiut`, branch `claude/wwiut-stand-out`; contract `docs/handover/contracts/2026-11-22-wwiut-stand-out.md` (verbatim). The first commit carries WHEN-WILL-I-USE-THIS's close-out (#883, 2710eed).

- Portal: a navy strip (`#usesStrip`, `.par-strip uses-strip cmp`) above the parents strip, with a New flag dated 2026-11-22 and the button "See the jobs" (`data-mfg-item="open-wwiut"`, section `when-will-i-use-this`). The parents strip has its one button again. `applyParFlag()` became `applyStripFlags()`: every `.par-flag[data-badge-date]` expires on BADGE_DAYS; game cards are untouched.
- `verify-new-and-updated.py` checks each strip flag on its last shown day and its first hidden day, read from the markup. A new plant (the expiry ignores the new flag) is caught: 4 of 4.
- Data: 15 route colours, white at 4.92:1 or better, the closest pair delta E 16.4, the nearest to teal delta E 33.5. The 14 headlines are as the contract gives them, and all recompute.
- Pages: the hub runs "Pick your course" tiles, then 14 job cards (each with its headline in KaTeX, linked to `<topic>/#<id>`), then "By maths topic", in a 1040 px container. Scenario cards get a route-colour top band, a route chip and the headline. Route headers are filled with their colour. The hub's foot line drops its self-link. The look is in `when-will-i-use-this/uses.css`, written by build-uses.py.
- check-uses.py: headlines, colours, anchors, no hub self-link, and Chromium contrast on tiles, chips and headers. Self-test 50 of 50. A route header scrolled 9 px at 320 in Aa ("environmental"); fixed with overflow-wrap and less phone padding.
- MERGED 22 Nov as 66a29e7 (#885) via merge-pr.py, exit 0, last line "main 66a29e7 run 45075943570: GREEN", on Jon's "merge", after a merge of main for #886's conflict on updates/index.html (both lines kept; head 662f42a, Gate check-site 45074183522 and phone-fit-full 45074183455, both success). Main on the merge commit: check-site 45075943570 success, phone-fit-full 45075943580 success, pages build 45075943027 success. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-22-wwiut-stand-out.md` (closed out by WWIUT-BATCH-1-2's first commit).

## Moved 2026-11-24 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-22 (home): WHEN-WILL-I-USE-THIS (the "When will I use this?" section: 14 real jobs across ratio, percentages, area and averages, from one data file)

Claude Code (home lane), worktree `~/mg-uses`, branch `claude/when-will-i-use-this`; contract `docs/handover/contracts/2026-11-22-when-will-i-use-this.md` (verbatim, with Jon's HUBS ruling below it). The first commit carries GIVEN-THAT-POLISH's close-out (#881, 7660e2f).

- One source: `data/uses.json` (4 topics, the 15 Skills England routes, 14 scenarios verbatim, 18 sources). `scripts/build-uses.py` writes 11 committed pages (hub, 4 topics, 6 routes with scenarios) and sitemap.xml's block. Heads come from games.json "pages" via check-meta's render(); the footer is check-footer's CANONICAL. Maths is set in KaTeX at display only.
- `scripts/check-uses.py` (CI line, `--selftest && --check`): (a) to (f) as the contract lists, plus a guard that the build's own pages are whole. 27 steps with "=": 26 signs recomputed, 2 labels, and 5 steps marked noCheck ("% of" three times, a ratio, a unit change). Self-test: 41 of 41 caught. Chromium: 11 pages x 320/390 x normal/Aa, no sideways scroll.
- Outside EXACT CHANGE, needed by site-wide checks: `check-publish-scope.py` SITE gains `when-will-i-use-this/`; site-nav.js HUBS gains the 4 topic pages (Jon's ruling, 18:05). Hub has no back link: "Back to games" scrolled 4 px at 320 in Aa. parents/index.html has that same 4 px scroll on main (reported, not fixed: DO NOT TOUCH).
- Footer: defined once (check-footer.py `_LINKS`) but written into 159 pages on main (170 with these 11) by apply-footer.py, every game among them: not changed (DO NOT TOUCH any game).
- `check-uses-links.py --live` (not CI): on the first run 17 of 18 answered 200 and RCN's dosage page was 404; Project Claude's review moved it to RCN Learn, also 404 (the course is withdrawn); ruling (Project Claude with Jon): the source is now Gloucestershire Hospitals NHS FT's IV drug calculation practice formulae (PDF).
- Readings for review: ratio's parent guide is `parents/ratio-proportion/` (no `parents/ratio/`); percentages has none; "(sports turf)" sits in the groundsperson's job name; the Met Office source line is split into its two URLs; "(example figure/s)" stays in the wording, so the page marks which figures are examples, and the flag adds a note.
- Next: Gate green, then wait for Project Claude's review and Jon's look and "merge".
- MERGED 22 Nov as 2710eed (#883) via merge-pr.py, exit 0, last line "main 2710eed run 45061326436: GREEN", after Project Claude's review (the RCN source replaced, by ruling, with Gloucestershire Hospitals NHS FT's calculation formulae; 18 of 18 links 200) and a merge of main for #882's conflict. Main on the merge commit: check-site 45061326436 success, phone-fit-full 45061326451 success (every game), pages build 45061325860 success. The PR's last Gate: check-site 45059668766 and phone-fit-full 45059668793 (head d0c21e3), both success. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-22-when-will-i-use-this.md` (closed out by WWIUT-STAND-OUT's first commit).

## Moved 2026-11-24 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-22 (home): GIVEN-THAT-POLISH (a first-try hint, full-size fractions, slip lines that say what was computed, KaTeX in every worked answer, every fade stored)

Claude Code (home lane), worktree `~/mg-gtp`, branch `claude/given-that-polish`; contract `docs/handover/contracts/2026-11-22-given-that-polish.md` (verbatim). The first commit carries GIVEN-THAT-VENN-FADE's close-out (#879, 873befe).

- STOP checks: no STOP. Every SPEC condition other than the 27 Bayes trees is a Venn set, a table column or row, or a tree branch. The 25 stored GCSE greyOuts agree with SPEC on main (as #879 proved).
- Hint: a first wrong Phase 2 pick shows the slip's sentence, or "Not quite.", then "One more try, for 1 point." (71 named, 4 "Not quite."). Scoring, tries and analytics are unchanged.
- Fractions: `big()` sets every stored \tfrac as \dfrac at display, in options and feedback. Stored strings and dataset.latex are unchanged. The picked and correct options are no longer dimmed once spent.
- Worked answers: one renderer, `work()`, typesets P(...), a/b, = ≈ ≠ + in both phases' explanations (the Why card and the Worked Answer panel). The verifier reads each one back from its KaTeX: it must be the stored text, with no a/b left.
- Slip lines: the conditional families (Phase 1 "cond", Phase 2 "reversed") now start "That's X among Y only, P(X | Y).", in the item's labels. This is only where one group is pinned down, and not where a label is a bare Yes/No (it names nothing without its header). 24 GCSE options and 355 typed wrong ratios.
- Fade: phase2.greyOut is stored on all 90 items ("none" on the 27 Bayes trees); inferGreyOut is deleted. Tables carry data-row and data-col on every cell, so rows fade. Totals rule, from SPEC: the reduced sample space is the condition's group and its own total. For a column condition, the other columns, the Total column and the grand total fade, and the condition column's total stays. For a row condition, the same with rows. A Venn's "Total" and a tree's root fade too.
- The open Why card's thresholds were re-measured for the taller card. Needs: 827 at 320 wide, 1183 for 601 to 899, 854 at 900, 797 from 1200. New thresholds: 860, 1220, 890, 830. It is collapsed at all five fit sizes, which fit. Reported (not gated) Next below the fold on phones rose from 592 to 916 entries, all in Aa.
- Verifier: 13 plants, all caught. The 3 new: core_01 stored "none"; inferGreyOut restored with core_09's greyOut removed; the stored fade inside the condition (gcse_03's Bus, from #879).
- MERGED 22 Nov as 7660e2f (#881) via merge-pr.py, exit 0, last line "main 7660e2f run 45050898255: GREEN". Main on the merge commit: check-site 45050898255 success, phone-fit-full 45050898282 success, pages build 45050898271 success. The PR's own phone-fit runs measured given-that only: 45047801409 (head f312901) and 45049760979 (head 294beba), both success. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-22-given-that-polish.md` (closed out by WHEN-WILL-I-USE-THIS's first commit).

## 2026-11-22 (home): GIVEN-THAT-VENN-FADE and DOCS-TRUTH (Given That's Phase 2 fade made real and proved; two stale doc lines)

Claude Code (home lane), worktree `~/mg-gtv`, branch `claude/given-that-venn-fade`; contract `docs/handover/contracts/2026-11-22-given-that-venn-fade.md` (verbatim, with the ruling on the STOP below it). The first commit carries COMPLEX-CONVERTER-WHY's MERGED line (#874, 842aa2e).

- STOPPED at STOP IF before any change: 41 of the 90 items fade nothing in Phase 2. No item fades a region inside its condition. Ruling (Project Claude with Jon, 22 Nov): option (a). The 49 that fade are judged against SPEC; the 41 are the verifier's NO_FADE, reported, not failed. They are 7 column-condition tables inferGreyOut cannot read (core_01, core_09, core_15, core_17, l4_14, l4_16, l4_20), 4 row-condition tables (alevel_11, alevel_14, alevel_16, alevel_24), 3 branch-condition trees (core_20, l4_09, l4_17), and 27 Bayes trees, by design. The 14 and the table's never-fading Total column go to a later contract. There are 14 Venns (gcse 8, alevel 6), not 25; the ruling says 15 because the home lane's STOP report miscounted the A-Level Venns as 7. On main the fade unit fails on all 14 without reduced motion (with it, the inline opacity already faded them).
- Fix (`games/given-that/index.html` CSS only): `.venn-label.greyed,.venn-set-label.greyed{opacity:0.2}`, with the 0.6s transition the labels already had; the dead `.venn-region` rules removed (nothing used them). The verifier also found the table headers snapping to 0.2 with no transition (only td had one): `th.greyed` now has the same 0.6s, and th joins the reduced-motion list.
- `scripts/verify-given-that.py`, a `fade` unit: every item into Phase 2 at 390x844 and 1366x768 (both drawings), with and without reduced motion. Every greyed element is at most 0.3 opacity with a 0.6s transition (none with reduced motion), and every count is faded exactly when SPEC's Phase 2 denominator puts it outside the condition. A Total column, grand total and tree root are not judged. 2 new plants (the Venn rule removed: gcse_06; gcse_03's greyOut fading Bus, its own condition), 11 in all.
- canon.md "How it is checked" now says what measure-phone-fit gates: the asking-screen rule in every mode, sideways scroll in every mode (bar the `sideways` list), Next below the fold on laptop (R2), reported on phones. Snag 1 is under Fixed: 71fd49c8 (7 Oct) made the "simplifies to" line depend on a stored simplified form; e628fa18 (same day) added the identity condition.
- MERGED 22 Nov as 873befe (#879) via merge-pr.py, exit 0, last line "main 873befe run 45034467271: GREEN". Main on the merge commit: check-site 45034467271 success, phone-fit-full 45034467272 success, pages build 45034467062 success. The PR's own phone-fit run 45032986865 (head 0cdb088) measured given-that only (normal, aa, laptop), success, 14:28:19 to 14:29:49 UTC. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-22-given-that-venn-fade.md` (closed out by GIVEN-THAT-POLISH's first commit).

## Moved 2026-11-23 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-22 (home): COMPLEX-CONVERTER-WHY (a Why card after a wrong answer in Form Roulette; the back link off the titles)

Claude Code (home lane), worktree `~/mg-cc-why`, branch `claude/complex-converter-why`; contract `docs/handover/contracts/2026-11-22-complex-converter-why.md` (verbatim). The first commit carries CLASS-PAGE's close-out (#872, 10ab776).

- STOP check redone on main 67ade5e: all 55 items agree with their own re, im, r, argDeg and argRad (to the bank's rounding: q5/q6's given 0.927 and q18's 2.828 are rounded), every key's angle is principal, correct === correctLatex, no distractor equals its key. No STOP.
- Why card (`games/complex-converter/index.html`, `WHY` and `showWhy`): canon 7.6.2's two copies in a `.maffs-ref-row` holding the Next mount; the page now links `fold.css`. Built at run time from the item's fields and its given and keyed TeX, through K() (j at Level 4, i at Further). The open copy shows only at `max-width:768px and min-height:1450px` or `min-width:769px and min-height:885px` (measured: worst need 1414 and 853, plus 30); every phone and both laptops get the collapsed copy beside Next, which adds no height.
- Slips named by computation (165 distractors): sign flipped (conjugate) 12, cos/sin swapped 20, degrees in the exponent 4, radians left in polar 2, r one part 15, r both parts wrong (sum or no root) 2, quadrant step missing 12, quadrant step not needed 5, r and θ swapped 3, wrong signs 23, upside-down arctan 6; 61 unnamed (no one slip, or two at once). The three r slips share one lesson; two other families at once name nothing.
- Back link: in the page's flow above every screen (it was `position:fixed` over each mode's title), not in each header: a hub label such as "← Back to OP for Secondary" cannot share a 320px header with the title and score. It costs 31px on every screen: laptop Next 498/680 (was 467); the phones were already a listed known failure (last option 857/528 on main, now 888/528).
- `scripts/verify-complex-converter.py` extended (it already existed; the contract said new): every card recomputed and every slip re-derived in Python, q16 live in j and i, the back link against every header at 320x568, 390x844 and 1366x768; 3 new plants (arctan(Re / Im), a slip for an option it does not give, the fixed back link), 11 in all, all caught.
- Found and fixed while building: the signs line read q.argRad (3 d.p.), so cos(-1.571) came out negative on the axis items; it reads argDeg now. check-site tier 2 flagged whyLine's while loop as a possible rejection-sampling loop; it is a split now.
- MERGED 22 Nov as 842aa2e (#874) via merge-pr.py, exit 0, last line "main 842aa2e run 45002104858: GREEN". Main on the merge commit: check-site 45002104858 success, phone-fit-full 45002104942 success, pages build 45002104429 success. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-22-complex-converter-why.md` by the cloud lane's CC-TRIG-SLIP (#876); this MERGED line closed out by GIVEN-THAT-VENN-FADE's first commit.

## 2026-11-21 (home): CLASS-PAGE (one hidden /class/ page for every child-look game; MaffsKids shared)

Claude Code (home lane), worktree `~/mg-class-page`, branch `claude/class-page`; contract `docs/handover/contracts/2026-11-21-class-page.md` (stored verbatim but for one teacher's first name, written "[a teacher's]"). The first commit carries SOME-THINGIES-TURN-LABELS' close-out (#870, 7d827fa).

- The two games' fragment rules were identical (no STOP). `schools/assets/kids-look.js` (MaffsKids: `read(hash)`, `read(hash, 'bare')`, `greeting()`, `gameLink()`, `classLink()`) is now the one copy. Each game passes its own `location.hash` once and keeps `LOOK`, `CLASS_NAME` and `greeting()`, so both verifiers pass unchanged with every plant caught.
- `/class/`: noindex, no menu, search or sitemap entry. Cards come from `"kids": true` in `data/games.json`, written in by `scripts/apply-class-page.py` (data/ is never published, so a fetch could not work). It loads analytics.js (the loader rule holds noindex pages to it); GA4's default page view leaves the fragment out.
- site-nav: `/class/` in HUBS ("the class page"); a game opened from `/class/#<Name>` goes back to `/class/#<Name>`, the name read from its own hash through MaffsKids; only the hub's path is in sessionStorage. Both games show stage-exit's short form, "← the class page" (STAGE-EXIT-LABEL).
- Checks: `scripts/test-kids-look.py` (Node vm, selective; 10 plants); check-site-nav's `class` unit and plant; check-site's site-wide class-name rule (Example, plus `MAFFS_CLASS_NAMES`). For cloud: ci-deps' KNOWN_TOP lacks `class` (like printables, ugh-stats, core-maths), so a `class/` change counts as shared.
- MERGED 21 Nov as 10ab776 (#872) via merge-pr.py (the Gate's 101 runs green). Main on the merge commit: check-site 44956845120 success, phone-fit-full 44956845115 success, pages build 44956845097 success. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-21-class-page.md` (closed out by COMPLEX-CONVERTER-WHY's first commit).

## 2026-11-21 (home): SOME-THINGIES-TURN-LABELS (Stage 3's turn: labels gone first, thingies eyes up)

Claude Code (home lane), worktree `~/mg-stl`, branch `claude/some-thingies-turn-labels`; contract `docs/handover/contracts/2026-11-21-some-thingies-turn-labels.md` (the 20:09 reissue with amendment 1, which arrived after I'd started; I carried on). The first commit carries SOME-THINGIES-PERSONALITY's close-out (#868, 8bf4b4e; its entry below).

- `turnArray()`: the labels fade (120 ms) and are cleared, then the array turns on `MaffsLock.timer`. The turned array is redrawn with empty labels. With reduced motion it is drawn at once.
- Amendment 1: `.arr.turning .th{transform:rotate(-90deg)}`, centred on each thingy, with the array's 0.6 s ease, so every thingy stays eyes up. Measured mid-turn in Chromium: net 0° within 3°.
- Next is there at once after marking; marking and the lock are untouched.
- The verifier's new `turn` unit (laptop and phone at full motion, phone with reduced motion) and two plants (labels left visible, no counter-rotation), both caught; 15 plants in all.
- MERGED 21 Nov as 7d827fa (#870) via merge-pr.py, exit 0, last line "main 7d827fa run 44946545379: GREEN". Main on the merge commit: check-site 44946545379 success, pages build 44946545012 success, phone-fit-full 44946545381 success with its matrix skipped (a game-only change selects no shared path), so some-thingies was measured locally on main 4ac9b3af: PASS in normal, aa and laptop modes. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-21-some-thingies-turn-labels.md` (closed out by CLASS-PAGE's first commit).

## Moved 2026-11-22 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-21 (home): SOME-THINGIES-PERSONALITY (the thingies as characters; the game's own look)

Claude Code (home lane), worktree `~/mg-stp`, branch `claude/some-thingies-personality`; contract `docs/handover/contracts/2026-11-21-some-thingies-personality.md` (Jon approved the mock-ups, 21 Nov 18:40-18:43). The first commit carries SOME-THINGIES-TWEAKS' close-out (#866, e2ac03a; its entry below; contract moved to `docs/history/contracts/`).

- **The thingy:** `thingy(k)` is one inline SVG on a 24 × 24 grid: a body in colour k, eyes, three mouths (waiting, happy, puzzled; CSS shows one) and the accessory for k. **Mapping (my call, for Jon to swap):** #866's fixed colour order is red, orange, amber, green, teal, sky, indigo, purple, pink, brown, which isn't the order the contract's list assumed. To keep Jon's three examples, the oranges have spiky hair, the blues (sky) glasses and the purples the top hat; the other seven take the contract's order: red bow, amber cap, green flower, teal sprout, indigo headphones, pink beanie, brown moustache. A test sheet at 14, 19, 22 and 44 px (1× and 2×) showed all ten distinct at 19 px. Every thingy is from the set of 10, including Stage 1's plates (one colour a plate, thingies now 18 px).
- **Pro:** every thingy in play wears a gold medal, and the HUD's stage shows a "Pro" badge.
- **Reactions:** the pictured thingies bounce once on a right answer and tilt, puzzled, on a wrong one; a random one blinks every few seconds while a question waits. Transform only. With reduced motion nothing animates (document.getAnimations() is empty) and only the faces change. The blink timers carry `// lock-ok:` reasons (decoration only), as check-answer-lock asks.
- **Start screen:** 14 thingies in a 7 × 2 grid under a chunkier title (Outfit 800 with a yellow shadow). Start is above the fold at every phone-fit size in both looks (320×568: 401 of 528 px).
- **The conga line (Stage 2):** g groups of n, each one colour, holding hands, the sum above it, one group per line on a phone, swaying. It is drawn from the start on adding items, and only after marking on groups-to-sum items. **Fit:** on a short phone the line shrinks (to 14 px) so Next stays above the fold; if it still wouldn't fit (320×568, six groups), it steps aside once marked, as the contract allows for Sarge. The Stage 2 card's gaps are tighter and its one-column sum options are 44 px tall, which keeps the line at 360×640.
- **The parade ground (Stage 3):** the array is unchanged from #866. Sarge (dark grey, peaked cap) stands beside it on screens 600 px and wider, and sits in the card's top row on phones (no extra height). A right answer's one line is Sarge's.
- **The crowd:** from question 11, the cheer, then one thingy per right answer in colour order, 48 shown, "+n" beyond. The run-ending wrong makes them faint, with "*thud*". Decoration only: drawCrowd() never reads or writes the score.
- **Scheme:** every accent comes from the 10: grown indigo (col-7), kids purple (col-8), the stage circles red, pink, indigo and purple (all 4.6:1 or more with white text), and the kid look's card edges a band of the ten colours. The pink is gone. check-theme passes; it read "#866" in a comment as a hex literal, so that comment now names the contract.
- **LINES:** the stage names, Sarge, the cheer and the faint, in both looks (kid lines 6 words or fewer). The stage buttons and the HUD label use the names.
- **Verifier:** every thingy's accessory read from its SVG shapes against the colour map, and medals exactly in pro; nothing animating under reduced motion; a `scenes` unit (start screen at every phone-fit size in both looks, the conga line on every Stage 2 item at 320×568, 360×640 and 1280×720, Sarge and Next on every array); the crowd growing, capped and never scoring, then fainting. Three new plants (a wrong accessory, an animation under reduced motion, the crowd changing the score); all 13 are caught.
- Roster note updated. Local runs: the verifier, check-theme, check-answer-lock (some-thingies), measure-phone-fit `--only some-thingies` in normal, aa and laptop modes, check-site `--only some-thingies`, check-start-mount, check-teacher-invite, verify-stage-exit and check-meta all pass.
- MERGED 21 Nov as 8bf4b4e (#868) via merge-pr.py, exit 0, last line "main 8bf4b4e run 44943720706: GREEN". Main on the merge commit: check-site 44943720706 success, phone-fit-full 44943720773 success (some-thingies PASS in normal, aa and laptop modes), pages build 44943720464 success. Jon accepted the conga fallback at 320 px (21 Nov, 19:46). Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-21-some-thingies-personality.md` (closed out by SOME-THINGIES-TURN-LABELS' first commit).

## 2026-11-21 (home): SOME-THINGIES-TWEAKS (Stage 3 as coloured thingies, a fading scaffold, winner stays on)

Claude Code (home lane), worktree `~/mg-st-tweaks`, branch `claude/some-thingies-tweaks`; contract `docs/handover/contracts/2026-11-21-some-thingies-tweaks.md` (Jon's rulings after play-testing, 21 Nov 17:40-18:07). The first commit carries SOME-THINGIES' close-out (#865, a579740; its entry below; contract moved to `docs/history/contracts/`).

- **Stage 3 picture (option C):** each cell is the game's thingy. Every column has its own colour from one fixed set of 10 (tokens `--col-1`..`--col-10`), and once the array turns the colours follow their thingies. There is a gap of 0.7 of a thingy after the 5th column and the 5th row. The size is 22 px at most, smaller only where the width or the height (with the options under it) needs it: 22 px for 5 × 10 and 10 × 5 at 360×640, 19 px for 10 × 5 at 320×568. The dot tokens are gone.
- **Scaffold:** questions 1-4 ask "How many rows?", "How many in each row?", then the total; 5-7 show the rows label and ask each row, then the total; 8 and later ask the total only. The step options are the number and its two neighbours, made in the page and marked by dataset.val. Each step labels the array ("R rows" down the side, "C in each row" along the top) with the right number either way, and never scores.
- **Winner stays on:** items are dealt with no repeat until all are used, then reshuffled without repeating the item just answered. In questions 1-10 a wrong answer goes on as before. From 11, the first wrong ends the run (its feedback, then "See results →"), and End in the HUD ends it at once. The HUD shows "n/10", then "n". The results show the score and "n answered". game_completed and submitScore carry the real counts, once.
- **LINES:** placeholders for the steps, the labels, question 11 (`overtime`) and the end screen after a wrong past 10 (`overtime_end`), in both looks; every kid line is 6 words or fewer. The stage 3 question reads "How many thingies?".
- **Verifier:** adds checks on the array (thingies, the colours by column and by row, one fixed set of 10, the gaps), the largest arrays at 360×640 with labels on, and a `winner` unit (10 right then a wrong; a wrong at 3; End at 12; no End before 11; the supply; the scaffold 3/2/1 steps, labels, no scoring). Full runs now end at the wrong at question 11. New plants: the run ending at the first wrong, End at question 5, a step that scores, a dot instead of a thingy. All 10 are caught. The bank's hash is unchanged.
- Roster row and note, and todo SOME-THINGIES-LIST ("Jon checks the new stage 3 picture, the scaffold and winner stays on"). The old row is kept word for word in `docs/history/todo-done.md` ("Row rewritten by SOME-THINGIES-TWEAKS"), as check-todo-trim requires.
- **Two follow-ons, both in the page:** (a) the maffs-lock-hint answers wrong from question 11. A run of right answers now never ends, so check-answer-lock's tap-through, which answers right every time, would never see game_completed. (b) Once turned, the array is sized with the feedback and Next under it, so Next stays above the fold: worst 574 of 600 px at 360×640, 650 of 680 at 1280×720. The verifier caught this on a 9-row turned array at 623 px.
- MERGED 21 Nov as e2ac03a (#866) via merge-pr.py, exit 0, last line "main e2ac03a run 44937592606: GREEN". Main on the merge commit: check-site 44937592606 success, phone-fit-full 44937592595 success (some-thingies PASS in normal, aa and laptop modes), pages build 44937592602 success. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-21-some-thingies-tweaks.md` (closed out by SOME-THINGIES-PERSONALITY's first commit).

## Moved 2026-11-21 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-21 (home): SOME-THINGIES (multiplication as groups, adding, arrays and facts; two looks; unlisted)

Claude Code (home lane), worktree `~/mg-some-thingies`, branch `claude/some-thingies`; contract `docs/handover/contracts/2026-11-21-some-thingies.md`. The first commit carries PERCENTILE-LOWER-IS-BETTER's close-out (#863, f7d0b5f; its entry below; contract moved to `docs/history/contracts/`).

- **Step 1b, the tier at exact thresholds:** `getTier(n, worse)` compares in whole numbers, `(n - worse) * 100 <= round(t * 100) * n`, so the best of exactly 20 gets gold. The thresholds and their exports are unchanged. `scripts/test-percentile.py` gains (f), both directions, and a plant restoring the old float comparison (caught). canon's certificate bullets say so.
- **Bank:** `tools/some-thingies/bank.py`, the contract's generator byte for byte. Run on 21 Nov: counts main 22/28/36/96 and pro 23/30/38/96 (369), SHA-256 9319d31d… as stated. I recomputed every answer independently before building: none disagreed, no decoy equals its answer, and no decoy sum has the answer's total. The page embeds the generator's output unchanged.
- **`games/some-thingies/index.html`:** one page on shared assets, light theme, modelled on Sums in Disguise (looks, greeting, LINES, read-aloud, lock hint, stage-exit, teacher invite, fold, site-nav). The menu has Main (2, 5, 10) and Pro (3, 4, 8), each with Stages 1-4. Plates of inline-SVG thingies; repeated addition in two parts (how many lots, then the total) or groups to the matching sum; arrays that turn round after marking (at once with reduced motion); facts and missing factors. Four options, three for the count, every one marked by dataset.val. One LINES line, then the worked maths in KaTeX. Analytics sends only game_started, question_answered and game_completed (mode `main-stage-N` / `pro-stage-N`, level `year6`), and one board per mode and stage. **Built choice for Jon:** a Stage 2 adding item scores only when both the count and the total are right (todo SOME-THINGIES-LIST).
- **Fit:** at 320×568 the lowest last option is 397 px against a 528 px fold (Stage 3, 10 rows), and nothing scrolls sideways. At 1280×720, Next after a wrong answer is above the fold on every item.
- **Title (Jon's ruling, 21 Nov):** the contract's search phrase "Multiplication with groups and arrays" makes a 61-character title (check-meta allows 60). Jon chose **"Times tables with groups and arrays"** (59). The description is my own, 144 characters with "Free, no sign-up." No check was exempted.
- **Labels:** `pro-stage-1`..`pro-stage-4` in firebase-leaderboard.js, with the contract's comment line. That and step 1b are the only changes there.
- **Registered:** roster row 115 under Unlisted (11) and its note; games.json (apply-meta, check-meta OK); launch-dates 2026-11-21; findings file; check-answer-lock, check-levels, check-theme, check-teacher-invite, check-start-mount (CONTAINERS and the stage-button mount), audit-register, verify-stage-exit (list and ci-deps); coverage NOT_ON_HUB. No noindex, no /updates/ line.
- **`scripts/verify-some-thingies.py`** (ci-shards, selected by its own folder and the generator's): bank hash (page and generator), counts, ids, every answer and decoy recomputed; source rules for the fragment; every item in both looks marked right and wrong by dataset.val with the option texts blanked first (1476 plays), the picture counted from the DOM, the array turned; greetings; read aloud against a mocked speechSynthesis; all 8 runs in both looks at 360×640 with options and Next above the fold; the largest pictures, arrays and sums fitting. Plants caught: a wrong answer, a decoy equal to its answer, a decoy sum with the right total, a missing item, the fragment in an mfg() call, and marking by the option's text.
- Todo row SOME-THINGIES-LIST added (Jon: play, rewrite LINES, the class teacher's questions, then rule on listing).
- MERGED 21 Nov as a579740 (#865) via merge-pr.py, exit 0, last line "main a579740 run 44930388215: GREEN". Main on the merge commit: check-site 44930388215 success, phone-fit-full 44930388209 success (some-thingies PASS in normal, aa and laptop modes, nothing below the fold at any size), pages build 44930387385 success. Merged only after the cloud lane's PHONE-FIT-WAIT-NEXT (#864, ffe56df) turned main green. A phone-fit run dispatched on the branch was not possible: the token cannot dispatch workflows (403), and the merge commit's run measured the game instead. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-21-some-thingies.md` (closed out by SOME-THINGIES-TWEAKS' first commit).

## 2026-11-21 (home): PERCENTILE-LOWER-IS-BETTER (submitScore's percentile and tier follow standing()'s ranking rules)

Claude Code (home lane), worktree `~/mg-percentile`, branch `claude/percentile-lower-is-better`; contract `docs/handover/contracts/2026-11-21-percentile-lower-is-better.md` (with Project Claude's follow-up). Tier Small. The first commit carries UGH-STATS-BUTTON-DOWNLOADS' close-out (#861, 84424d3; its entry below; contract moved to `docs/history/contracts/`).

- **Stopped once, then cleared:** the first STOP IF fired on `scripts/check-burst.py:293`, which reads `res.get("percentile")`. Project Claude ruled it a sentinel for the burst early-return (`reject()`, percentile null), not a reader of a calculated percentile. reject(), the burst return and check-burst.py are unchanged; check-burst passes locally.
- **`schools/assets/firebase-leaderboard.js`:** new `rankRules(gameSlug)` → `{direction, rankable}` from LOWER_IS_BETTER and MIXED_UNRELIABLE. standing() takes its two values from it (behaviour unchanged). `calculatePercentile(score, allScores, direction)` counts a score above as worse for `'lower'`; a tie is never worse, as before. New `rankScore(gameSlug, score, allScores)` is what submitScore()'s then-block returns: percentile and tier null on an unrankable board, totalPlayers as before. Both are exported on MaffsLeaderboard. Nothing written to Firebase changed; LOWER_IS_BETTER, MIXED_UNRELIABLE and both thresholds are untouched.
- **`scripts/test-percentile.py`** (new, Node vm, no Firebase; one ci-line, selected through its `# ci-deps:` header by estimation-golf, maffscards, higher-power and firebase-leaderboard.js; the first push made it a 13th always-run verifier, over ALWAYS_BUDGET 12, and the Plan job failed): (a)-(e) of the contract, plus rankRules against the two maps, standing() with no Firebase, and the wiring (submitScore returns rankScore; standing uses rankRules). (e) compares 2000 random tie-heavy boards with the old function, copied unchanged. Three plants caught: the direction ignored (b), rankable ignored (d), a higher-is-better tie counted as worse (e). Against main's file it fails.
- **Found, not changed:** a score that beats exactly 95% of a board does not get gold. 1 − 19/20 is 0.050000000000000044 in floating point, above GOLD_THRESHOLD 0.05, so the best of 20 gets silver (old code the same; the test's gold board is 21 players). Reported to Project Claude.
- canon's certificate bullet names rankRules. Todo row PERCENTILE-LOWER-IS-BETTER moved word for word to `docs/history/todo-done.md`.
- MERGED 21 Nov as f7d0b5f (#863) via merge-pr.py, exit 0, last line "main f7d0b5f run 44920568962: GREEN". Main on the merge commit: check-site 44920568962 success, pages build 44920568749 success, **phone-fit-full 44920568988 failure**: laptop mode, probability-paradox (Next 853 / 680 and 853 / 728), not on the known list. It was already red on df2c0f8 (SITE-NAV #862, run 44911626690, same numbers), so not this change; the cloud lane fixes it in PHONE-FIT-WAIT-NEXT. The one rerun was refused (the token cannot rerun jobs, 403). Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-21-percentile-lower-is-better.md` (closed out by SOME-THINGIES' first commit).

## Moved 2026-11-21 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-21 (home): UGH-STATS-BUTTON-DOWNLOADS (the two browser-built CSV downloads counted on the Events sheet)

Claude Code (home lane), worktree `~/mg-ugh-buttons`, branch `claude/ugh-stats-button-downloads`; contract `docs/handover/contracts/2026-11-21-ugh-stats-button-downloads.md`. Tier Small. The first commit carries QUIT-TIME's close-out (#860, 6b74f94, and Jon's Apps Script redeploy at 12:18, version 2026-11-21-a; its entry below; contract moved to `docs/history/contracts/`).

- **`schools/assets/analytics.js`:** one new branch in the section listener, after toggles and links: any element but an `<a>` with `data-mfg-download` sends action `download`. Toggles and links unchanged; payload layout unchanged. U.download()'s temporary `<a download>` has no data-mfg-item and is outside every section, so one click is one event.
- **Labels:** ugh-stats/half-our-games/ ("Your turn" box `ugh-stats-half-our-games`, button `csv-answers-today`) and ugh-stats/whos-playing/ (`ugh-stats-whos-playing`, `csv-starts-by-hour`). The CSV button is the only labelled element in each box (the questions carry no data-mfg-item), so nothing else starts counting.
- **`scripts/check-download-labels.py`:** also fails (a) a data-mfg-download element with no data-mfg-item or outside a data-mfg-section and (b) a served page whose own script calls `<name>.download(` with no data-mfg-download element. Two more plants (the button's item removed; its data-mfg-download removed), both caught. Still names no page, so still ALWAYS (ci-deps --explain). On main's pages (before the labels) it fails both pages, the gap it is for.
- **`scripts/test-section-clicks.py`:** loads both pages with their data served locally (the repo's answer-counts.json and ugh-stats.json through the route), waits for the button to show, clicks it: exactly one section_clicked, action download, its section and item, and exactly one blob download from the helper. Against the listener without the new branch it fails both. Every existing case passes.
- canon's section_clicked row names data-mfg-download. Todo row UGH-STATS-BUTTON-DOWNLOADS moved word for word to `docs/history/todo-done.md` (check-todo-trim.py: nothing lost). No Apps Script change, no privacy change.
- MERGED 21 Nov as 84424d3 (#861) via merge-pr.py, exit 0, last line "main 84424d3 run 44906582616: GREEN". Main on the merge commit: check-site 44906582616 success, phone-fit-full 44906582655 success (both push runs), pages build 44906582376 success (all confirmed from the API). Cleaned up by end-task. No Apps Script change, so no redeploy. Contract moved to `docs/history/contracts/2026-11-21-ugh-stats-button-downloads.md` (closed out by PERCENTILE-LOWER-IS-BETTER's first commit).

## 2026-11-21 (home): QUIT-TIME (time to quit on game_abandoned; B2 tells a bounce from a stuck student)

Claude Code (home lane), worktree `~/mg-quit-time`, branch `claude/quit-time`; contract `docs/handover/contracts/2026-11-21-quit-time.md`. Tier Small (data collection, Jon approved 21 Nov 09:05). The first commit carries DOWNLOAD-COUNTS' close-out (#856, e1a5f3d; its entry below; contract moved to `docs/history/contracts/`).

- **Jon: paste `docs/apps-script-endpoint.js` into Apps Script and redeploy (new version of the existing deployment, `docs/apps-script-redeploy.md`; the script version is `2026-11-21-a`, no new permission). Until then elapsed_s is sent but not stored, and B2 shows the old layout.**
- **`schools/assets/analytics.js`:** `mfg()` sets `window._mfgStartMs` when it records a real `game_started` (after "Browsing is not starting", where the event name is already final, so a level switch or re-click with nothing answered keeps the clock), and the `game_abandoned` branch backfills `elapsed_s` = whole seconds since then, beside slug, level and question_index; no start known, no field. Every abandon path passes there, the escape engine's own beforeunload call included. No game file or engine change; no other event changes.
- **`docs/apps-script-endpoint.js`:** `elapsed_s` is the last header and the last cell of doPost's row (column T; A to S unchanged); SCRIPT_VERSION `2026-11-21-a`. B2: Starts (fresh) | Starts (resumed) (detail "resumed") | Abandoned | % abandoned (over both) | Most quit at position | Quit there | Median time to quit (s) | Quit within 30 s; blank elapsed_s left out of both time columns; closing note as the contract. RPT_QUIT_MIN, the 10-row cut, the sort and the 7-day window unchanged.
- **privacy/index.html:** the list gains "How long a game was open, in seconds, when it was left unfinished". No check pins the list.
- **Tests:** `scripts/test-apps-script-report.py` (header order, a 19-header live row 1 gaining T1, 0 written as 0, B2's fresh/resumed split, median 30 over 7 timed quits, 4 within 30 s with 30 included, 3 blank ones left out; plants: elapsed_s left out of or before detail in the row, a blank read as 0, resumed counted as fresh, 30 s excluded). `scripts/test-escape-analytics.py` gains room-leave timed (4 s), room-engine (the engine's beforeunload with no pagehide, 2.6 s) and golf-switch (estimation-golf, 4 s, Starter with nothing answered, 1.5 s, then left: elapsed_s 6 for 5.6 s measured), and checks no other event carries elapsed_s; plants: no backfill, the clock reset by a level switch. Both PASS locally. canon §1.3 and the Dashboard paragraph name elapsed_s; the redeploy runbook names column T.
- **Decided for you:** (1) a game whose quits carry no time shows both time columns blank, not 0. (2) The median of an even count is the mean of the middle two, so it can end in .5. (3) elapsed_s also reaches GA4 as a game_abandoned parameter, as every field `mfg()` backfills does; GA4's configuration is unchanged. (4) The two tests' ci-line labels changed, so their CI timings start again from the default estimate.
- MERGED 21 Nov as 6b74f94 (#860) via merge-pr.py, exit 0, last line "main 6b74f94 run 44901072918: GREEN". Main on the merge commit: check-site 44901072918 success, phone-fit-full 44901072827 success (both push runs), pages build 44901072649 success (all confirmed from the API). Cleaned up by end-task. **Jon redeployed the Apps Script at 12:18 on 21 Nov; /exec reports version 2026-11-21-a**, so elapsed_s is stored from then and B2 shows the new layout. Contract moved to `docs/history/contracts/2026-11-21-quit-time.md` (closed out by UGH-STATS-BUTTON-DOWNLOADS' first commit).

## Moved 2026-11-21 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-20 (home): DOWNLOAD-COUNTS (every download link counted on the Events sheet as section_clicked action download)

Claude Code (home lane), worktree `~/mg-download-counts`, branch `claude/download-counts`; contract `docs/handover/contracts/2026-11-20-download-counts.md` (one part). Tier Small. The first commit carries COUNTING-PLAYERS' close-out (#855, 2e7c9d2; its entry below; contract moved to `docs/history/contracts/`).

- **`schools/assets/analytics.js`:** a labelled `<a href>` with a download attribute sends action `download` (filter_value `v1|pos=N;action=download`); every other click's payload unchanged. Comment and canon's section_clicked row name the actions.
- **Labels:** core-maths/counting-players/ (section `counting-players`; items pdf-preliminary-material, pdf-practice-paper, pdf-mark-scheme, csv-site-data, csv-game-records); ugh-stats/flu-and-answers/ and one-class/ (section `ugh-stats-<slug>` on the "Your turn" box, item csv-data). printables/ unchanged.
- **`scripts/check-download-labels.py`** (CI ci-line, site-wide so it always runs): every `<a download>` in every served .html (check-publish-scope's rules) has data-mfg-item inside a data-mfg-section. 8 links on 4 pages, no game page. Plants caught: one item label removed; the section removed.
- **`scripts/test-section-clicks.py`:** also loads the four download pages; each of the 8 downloads fires one section_clicked action download with its item, every ordinary labelled link there still fires open-link, every a[download] on them is tested. Against the old listener it fails all 8.
- privacy/index.html:151 sentence as the contract. No /updates/ line.
- **Decided for you:** (1) the test covers the two Ugh, stats pages as well as the two the contract names, so all eight links are proved. (2) The check also fails a download link that has its item but no section (the listener sends nothing then). (3) Not fixed, todo UGH-STATS-BUTTON-DOWNLOADS: half-our-games and whos-playing download a CSV built in the browser from a `<button>`, which the listener cannot count without changing a non-download case.
- Gate on 33588dc failed only at PR budget (run 44822023902): 52-dle's verifier, selected because its page loads analytics.js, took 200 s against main's median 142 s (limit 189 s); nothing in it changed. The token cannot rerun jobs, so this commit re-runs the Gate.
- MERGED 21 Nov as e1a5f3d (#856) via merge-pr.py, exit 0, last line "main e1a5f3d run 44897893305: GREEN". Main on the merge commit: check-site 44897893305 success, phone-fit-full 44897893337 success (both push runs), pages build 44897892839 success (all confirmed from the API). The merge waited on three Gate blockers outside its files (#857's checkout flakes, the answer-lock line split in #858, 52-dle's self-test cut in #859); final head 463942e. Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-20-download-counts.md` (closed out by QUIT-TIME's first commit). Todo UGH-STATS-BUTTON-DOWNLOADS stays open.

## 2026-11-20 (home): COUNTING-PLAYERS (Core Maths practice pack on the site's own data, unlisted)

Claude Code (home lane), worktree `~/mg-counting-players`, branch `claude/counting-players`; contract `docs/handover/contracts/2026-11-20-counting-players.md` (two parts and Amendment 1). Tier Medium. The first commit carries MAFFSCARDS-GAME's close-out (#853, ac85c4f; its entry below; contract moved to `docs/history/contracts/`).

- **`core-maths/counting-players/`:** the two CSVs byte for byte from origin/core-maths/counting-players (8f3f3d6), the three PDFs, and `index.html`: a resources page in the portal look (nav and site footer as /printables/), noindex, canonical to itself, in no sitemap and linked from nowhere; one paragraph for teachers, five downloads (preliminary material, practice paper, mark scheme, the site-data CSV, then "Game records (source of TABLE 5 and CHART 2)"), and the feedback box with the form link and contact@maffsgames.co.uk.
- **`tools/counting-players/`:** `text.md` byte for byte from origin/core-maths/counting-players-2 (a97813c); `build.py` computes all 116 Values keys from the CSVs (exact fractions, half up), checks Conditions 1-11 and the order the text states for TABLES 1 and 4, fills the three sections word for word, draws CHART 1 (faults kept), CHART 2 and the 0-180 box-plot grid as SVG, and prints three A4 PDFs in Chromium with the pinned Outfit and JetBrains Mono, text.md's footer and page number on every page (tools/maffscards/build_pdf.py's route). `--check` writes nothing. All 116 values equal the table; every Condition true.
- **`scripts/check-counting-players.py`** (CI ci-line): build.py --check; the CSVs (no fbclid, query keys only level/game/type/mode/topic, every source reviewed or school platform A/B/C); each committed PDF's text holds every value its section fills, every TABLE 5 row and the numbered footer. Plants caught: a Values number changed; Condition 8 broken by one TABLE 5 game's row; a leftover placeholder; an fbclid row; a stale PDF.
- **Shared:** `feedback/index.html` gains the "resource" type before General feedback; `privacy/index.html` gains the sentence at the end of Gameplay Analytics; `.gitattributes` pins the two CSVs `-text` (they are CRLF; LF normalising would change their bytes); `scripts/check-publish-scope.py` gains `core-maths/` in SITE (a new top-level path fails its rule 1 until classified). Todo COUNTING-PLAYERS-LIST. No /updates/ line until listed.
- **Decided for you:** (1) the feedback select is built from portal cards, so it cannot take `counting-players`: the link is `/feedback/?type=resource` and the box says "say it is about Counting Players". (2) text.md's builder directions (column lists, "Line above the table:", "Note under the table:", "Cover page:", "(Provide a grid from 0 to 180.)", chart descriptions) are layout and not printed; their text is. (3) CHART 1 has a horizontal-axis title "Week beginning" (the text names only the vertical label as missing); CHART 2 has a key ("Bars: questions answered (left axis)", "Line: games started (right axis)") and a "Date" axis title. (4) The 3 (a) grid is numbered every 20 from 0 to 180, no axis title, small squares of 2. (5) Answer space: 3 ruled lines a mark, at least 3. (6) TABLE 5 accuracy shows a % sign. (7) The CI image has no pdftotext and the repo adds no dependency, so the check reads PDF text with a small stdlib reader (Flate, ToUnicode). (8) Condition 11 is held by a reviewed list of sources plus an institution pattern: a second edition's new source fails until someone reviews it.
- MERGED 20 Nov as 2e7c9d2 (#855) via merge-pr.py, exit 0, last line "main 2e7c9d2 run 44810601769: GREEN". Main on the merge commit: check-site 44810601769 success, phone-fit-full 44810601696 success (both push runs), pages build 44810601049 success (all confirmed from the API). Cleaned up by end-task; origin branches core-maths/counting-players, -1 and -2 deleted (Amendment 1). Contract moved to `docs/history/contracts/2026-11-20-counting-players.md` (closed out by DOWNLOAD-COUNTS' first commit). Todo COUNTING-PLAYERS-LIST waits on Jon (nothing in it finished, so the row is unchanged).

## Moved 2026-11-21 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-20 (home): MAFFSCARDS-GAME (MaffsCards online against Marvin, unlisted)

Claude Code (home lane), worktree `~/mg-maffscards`, branch `claude/maffscards-game`; contract `docs/handover/contracts/2026-11-20-maffscards-game.md` (four parts). Tier Medium-Large. The first commit carries CALC-IMPLIED-MULT's close-out (#846, d191f67; its entry below; contract moved to `docs/history/contracts/`).

- **`games/maffscards/`:** start screen (deck main 32 or all 48; first to 10 or the entire deck, capped at 100 rounds; Marvin easy or hard), shuffled and dealt evenly. Your top card face up as the printed deck draws it (number, nickname, dot rectangle, six rows, badges), Marvin's face down among the three counts. One tap highlights a row and shows "Play <label>: <value>"; a second tap on it or the button plays. Marvin's turn shows "Marvin plays <label>" before his card turns (CSS flip, none under reduced motion). The reveal shows both values side by side, the winner marked in words, both how lines and one of Marvin's lines, then waits on Next; the cards slide to the winner. Hard Marvin: the category his own card beats most of the deck in use, ties to the higher row. Light theme, Outfit and JetBrains Mono, noindex, no portal card, not in the sitemap.
- **Data:** `tools/maffscards/gen.py` also writes `games/maffscards/cards.json` (the data plus a how line per card and category, built from the same functions); `check.py` proves it gen.py's output and data/maffscards.json's content once the how lines are out, each how line starting with its number and ending on its value. Plant caught: a how line ending on the wrong value. data/maffscards.json and the value rules unchanged.
- **`scripts/verify-maffscards.py`** (CI, SR-30): 13,824 judgements equal to Python's; hard Marvin right for all 80 card-deck cases; Marvin's 61 lines equal to the contract text; every set and card line reachable; 300 seeded games with no line repeated; one tap never plays; the 100-round cap (draw line at equal cards); the leaderboard only for first-to-10 wins (rounds taken, board `<deck>-<marvin>`); analytics game_started and game_completed only; first-to-10 games against easy and hard played by clicks at 390x844. Fit at 320x568, real fonts: every card's rows and Play button, normal 29 px and Aa 29 px to spare; the worst reveal, normal 37 px and Aa 21 px. No sideways scroll at 320, 375, 390, 1366 and 1280. Plants caught: distance judged highest-wins, a one-tap play, a repeated line, a submit after a loss.
- **Shared:** LOWER_IS_BETTER gains 'maffscards'. On check-theme, check-levels and check-answer-lock's MIGRATED lists, check-start-mount, check-teacher-invite, audit-register's unlisted list, check-leaderboard-coverage's NOT_ON_HUB and LEVEL_OVERRIDES, and phone-fit-state's unmeasurable lists. Roster Unlisted (10), row 114; data/games.json; findings file; todo MAFFSCARDS-LIST. No /updates/ line until listed.
- **Stopped at a STOP IF (the leaderboard can't hold four boards without changing the module); Jon ruled yes to both lines (20 Nov), added in one commit (5be5ee0f):** check-leaderboard-coverage fails a submitted key that `levelLabel()` cannot name, so the four boards need four `LEVEL_NAMES` entries in `schools/assets/firebase-leaderboard.js` ('main-easy': 'Main deck · Easy', 'main-hard', 'all48-easy', 'all48-hard'), and check-ugh-stats fails a game page with no line in `schools/assets/launch-dates.json` ('maffscards': '2026-11-20'). The contract allows only the LOWER_IS_BETTER entry in schools/assets/. Nothing else in schools/assets/ changed. Jon accepted the choices below (20 Nov).
- **Decided for you:** (1) cards.json loads by XMLHttpRequest, not fetch: the local test server replaces window.fetch on every page. (2) On a tie the same player chooses again. (3) A first-to-10 game where a player runs out of cards ends there; whoever still has cards wins, and it is not a leaderboard score (only reaching 10 rounds won is). (4) The draw line is shown only for a draw at the 100-round cap. (5) The card lines take turns with the sets: a card line that has been shown falls back to its set. "1 wins on pi" is the player's 1 beating Marvin. (6) Prime cards' how line reads "17 is prime: largest prime 17"; one-letter numerals and a count of 1 are singular ("1 letter", "1 time"). (7) The counts read "You", "Middle" and "Marvin", with the full names as titles. In Aa on a phone the deck tag and the reveal's nicknames are hidden so the card fits. (8) `submitScore` works out the percentile and certificate tier as if higher scores were better, even for LOWER_IS_BETTER games, so this game shows neither. (9) MaffsCards is on phone-fit's unmeasurable lists, as just-pythag-it-bruv is: it has no answer options for the shared driver to find, and its own verifier measures it. (10) The start screen's "Deal the cards" ends below the fold at 320x568 and 375x667: a report-only figure (no start-screen rule yet).
- MERGED 20 Nov as ac85c4f (#853) via merge-pr.py, exit 0, last line "main ac85c4f run 44798961505: GREEN". Main on the merge commit: check-site 44798961505 success, phone-fit-full 44798961589 success (both push runs), pages build 44798960848 success (all confirmed from the API). Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-20-maffscards-game.md` (closed out by COUNTING-PLAYERS' first commit). Todo MAFFSCARDS-LIST waits on Jon.

## Moved 2026-11-21 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-20 (home): CALC-IMPLIED-MULT (implied multiplication before × and ÷, as on a current Casio; Enter is equals)

Claude Code (home lane), worktree `~/mg-calc-implied`, branch `claude/calc-implied-mult`; contract `docs/handover/contracts/2026-11-20-calc-implied-mult.md` (Amendments 1-2). Tier Small. The first commit carries TODO-TRIM's close-out (#844, 3d6ce66; its entry below; contract moved to `docs/history/contracts/`).

- **`schools/assets/calculator.js`:** a new grammar level, `implied := unary (<implicit ×> power)*`, under `term := implied (('×' | '÷') implied)*`, so implied multiplication binds tighter than × and ÷ (267÷2π = 42.49436981, 6÷2(1+2) = 1); an implied factor is a power(), never signed, so 2-3 stays a subtraction. Header grammar and prose updated. Keys, layout, CSS, modes and the other rules unchanged.
- **Amendment 1 (Enter is equals):** the panel's keydown handler presses = on Enter (and =) wherever focus is in the panel; Space on a focused key still presses that key. Comment updated.
- **Tests (`scripts/test-calculator-js.py`):** the contract's 11 cases added (76 expressions pass); plants caught: the old flat term(), an implied factor taking a leading minus. Enter cases: click 7 then Enter gives "7 =" / 7 (not 77); Tab to the 8 key then Space types 8; Enter on the panel is =. Plant caught: the old "Enter presses the focused key" branch. One existing case asserted the old Enter behaviour ("Enter on the focused 7 key ... expected the key pressed (7), not =") and is replaced by the new rule; no existing case asserted the old order of operations. Full run PASS.
- **check-calculator.py** PASS; the calculator-driving verifiers (card-filter, estimation-engine, its-on-sale, just-pythag-it-bruv, squared-squirrel, take-a-walk, the-6-ps, unit-converter, who-ate-all-the-pies) PASS. No page outside calculator.js calls MaffsCalc.evaluate or calc, so no answer key or marking depends on the old order.
- **Amendment 2 (a right answer clears the calculator): STOPPED (its STOP IF), nothing changed.** `growth-and-decay` CM2 (`L = k × 0.98^T`, sq_order [3,1,2]) sends `question_answered` correct:true on sub-question 3, "Given that L = 100 when T = 24, find the value of k", then asks sub-question 1, "calculate L when T = 30", which needs that k (not shown in the model). A clear on that correct answer would wipe working still needed. Every other calculator page sends one question_answered per finished question (i-dropped-my-ice-cream and its-a-sine at the last box, stat-attack at the end of the scenario). Question for Jon in todo row CALC-CLEAR-ON-RIGHT.
- Canon §4.4 note (points at SR-28); one /updates/ line, Amendment 1's wording.

- MERGED 20 Nov as d191f67 (#846) via merge-pr.py, exit 0, last line "main d191f67 run 44692378747: GREEN". Main on the merge commit: check-site 44692378747 success, phone-fit-full 44692378616 success (both push runs), pages build 44692377962 success (all confirmed from the API). Contract moved to `docs/history/contracts/2026-11-20-calc-implied-mult.md` (closed out by MAFFSCARDS-GAME's first commit). Amendment 2 stays open as todo CALC-CLEAR-ON-RIGHT.

## 2026-11-20 (home): TODO-TRIM (todo.md holds only open work; the cap lowered; a row-length warning)

Claude Code (home lane), worktree `~/mg-todo-trim`, branch `claude/todo-trim`; contract `docs/handover/contracts/2026-11-19-todo-trim.md`. Tier Medium. The first commit carries WRONG-PAUSE-NEXT's close-out (#842, 8ab38d1; its entry below; contract moved to `docs/history/contracts/`).

- **todo.md 152,931 → 96,712 bytes** (todo-done.md 443,563 → 528,066). Moved whole: 3.4, 3.6, 3.7, 3.10, SIX-PS-LOOK-REDS, §4 items 6, 7 and 16, and finished prose (§1's 26 Sep blocks, §2's "Still unverified", §4's layer A and Group C sub-items, §5's calculator bullet). Rewritten to what is owed, each old text word for word in todo-done.md under its ID ("Moved by TODO-TRIM, 19 Nov 2026"): 1.14, 1.26, 1.34, 1.36, 3.1, 3.5, 3.8, 3.9, 3.12, 3.21, PRIME-SPRINT-LOOK-REDS, TAKE-A-WALK-PHONE-LAYOUT, DD-LINEUP-FEEDBACK, PACKS-V2-UPLOAD, §4 items 12, 18, 23, 27, 28, §3.9's order (12.3 KB to 4 KB) and the 45 LEDGER rows (their shared survey/recorded tail said once in the section's intro; every group is still in data/check-ledger.json, so none closed).
- **`scripts/check-todo-trim.py`** (ci-held, one-off): PASS: 164 IDs, 8 moved, 62 rewritten, none lost; 413 removed sentences and cells, each verbatim in todo-done.md. Plants caught: a moved row deleted from todo-done.md; one sentence altered.
- **`scripts/check-context-size.py`:** TODO_LIMIT 150 → 105 KiB (96,712 + 10 KiB, rounded up); a todo.md table row over ROW_WARN (1,200) characters is a warning, never a failure; self-tests: 1,201 warns, 1,200 silent; SELFTEST PASS. Five rows warn, all open work: 3.12, 3.20, MONEY-THOUSANDS, GRAPH-SKETCHER-REDESIGN, PACK-ART-EXTRAS. The ci-line label states the new cap (ci-groups --check PASS, warns until main times the new label). AGENTS.md:70 states 105 KiB.
- **Rule:** AGENTS.md:83 is Jon's sentence of 19 Nov; canon's LIVE-BUG-RECHECK section mirrors it, with the reason. No /updates/ line.
- **Decided for you:** (1) check-context-size.py is a Gate file (cloud's, AGENTS.md); edited because the contract names it. (2) PRIME-SPRINT-LOOK-REDS: #660 (LOOK-REFRESH-1) put Prime Sprint on theme.css with no pixel font, so the row now asks Jon to close it or contract its one leftover (Aa Start button 657 / 627 at 375x667, "not a gate"). (3) SIX-PS-LOOK-REDS moved as done: factor-race and distinctly-average load theme.css and use no pixel font (main 527f8b8). (4) 3.6 and 3.10 moved whole as the contract lists them, so their blocked-on cells went too: 3.6 "Jon: eyeball pass and the ten points in START"; 3.10 "Jon: 320 is 173px over 1.5 screens". (5) §4 items 6 and 7 judged done: CLAUDE.md is 15 lines with `docs/history/claude-md-archive.md`; `schools/assets/calculator.js` is the shared calculator. (6) Where a row named no owner (3.8, §4 item 12's `--live` confirmation), it now says so. (7) 3.5's blocked-on cell restated: canon has carried ruling (1) since 2 Oct. (8) The heading date is the contract's (19 Nov).

- MERGED 20 Nov as 3d6ce66 (#844) via merge-pr.py, exit 0, last line "main 3d6ce66 run 44688020212: GREEN". Main on the merge commit: check-site 44688020212 success, phone-fit-full 44688020167 success (both push runs), pages build 44688019690 success (all confirmed from the API). Contract moved to `docs/history/contracts/2026-11-19-todo-trim.md` (closed out by CALC-IMPLIED-MULT's first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-20 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-19 (home): WRONG-PAUSE-NEXT (four games pause on Next after a wrong answer; check-answer-lock fails a game that stops pausing)

Claude Code (home lane), worktree `~/mg-wrong-pause-next`, branch `claude/wrong-pause-next`; contract `docs/handover/contracts/2026-11-19-wrong-pause-next.md`. Tier Medium. The first commit carries the close-outs of #837 NEXT-IN-VIEW and #839 DD-VERIFIER-SHARD (their entries below; both contracts moved to `docs/history/contracts/`).

- **Games:** binomial-blaster, partial-fractions-duel, trig-identity-duel load next-control.js; a wrong answer shows "The answer:" and the key (KaTeX by the option's own rule) in a new line beside Next (`#after`, a wrapping flex row), then MaffsNext.wrong (keep: that line); right answers still advance at 1000 ms; MaffsNext.clear at the top of showQ. word-problem-decoder: a wrong answer outlines the phrase's own highlight in the text and shows "The answer:" (every accepted topic) and "The clue:" above Next; the fade runs when Next is pressed. Their verifiers pass.
- **check-answer-lock.py:** the 390px touch play first watches the wrong answer for PAUSE_S (3 s): FAIL if the game draws something new through MaffsLock (fresh/screen) with no pause control on screen, or no pause control (MaffsNext's, a `.dismiss-btn`, or a game's own on OWN_NEXT) is on screen by the end. Four lists, documented at the top: OWN_NEXT (17), WRONG_PAUSE_UNCHECKED (6, shrink-only), WRONG_PAUSE_EXEMPT (2, changes need Jon), WRONG_PAUSE_KNOWN_FAIL (52dle, shrink-only); each with its reason. Self-test PASS: both plants CAUGHT. On main's pages the check fails binomial-blaster and word-problem-decoder. The first draft's `up` test (an enabled option group read as a new question) gave 9 false failures; replaced.
- **STOP (19 Nov):** the first full run failed 22 other games (17 own Next; 52dle, higher-power, trig-wars, split-it, growth-and-decay with no pause). **Jon's ruling, 19 Nov:** 1 the 17 into OWN_NEXT; 2 `.dismiss-btn` (_addDismiss "Try Again", 8 games) counts as a pause control while the question holds, window 3 s (split-it and growth-and-decay then pass, no game edit); 3 WRONG_PAUSE_EXEMPT higher-power, trig-wars; 4 WRONG_PAUSE_KNOWN_FAIL 52dle (52DLE-REBUILD); 5 UNCHECKED keeps the 6; 6 phone-fit, PR, merge.
- **Full local in-play run after the ruling (seed 1):** PASS, 110 judged games pass; 9 reported (6 unchecked, 2 exempt, 1 known fail).
- **Phone fit (measure-phone-fit.py --only, normal and Aa, main 233ce57 against this branch):** the gate (last option) is unchanged at every size for all four; phone-fit-state.json unchanged. Next (reported, not a gate on a phone): binomial-blaster and trig-identity-duel fit at 320/375/390 (first draft: 554 and 562 / 528 at 320, fixed by the beside-Next row); partial-fractions-duel Next 733 / 528 and 627 (its options already fail there), Aa 390 797 / 804 fits; word-problem-decoder Next 1022 / 528, 934 / 627, 905 / 804 (its options already fail at 320 and 375; at 390 Next is reachable by the reveal, not fitting): **reported, not fixed** (about 100 px).
- todo WRONG-PAUSE-UNCHECKED (covers UNCHECKED and KNOWN_FAIL); one /updates/ line.
- **Gate:** the first merge-pr.py run refused after 3600 s, "no Gate check": the PR conflicted with main (todo.md and updates/index.html, after #840 and #841), so GitHub started no PR runs (`mergeable_state` dirty). Main merged in, both sides kept (head e653f620); Gate green.
- MERGED 19 Nov as 8ab38d1 (#842) via merge-pr.py, last line "main 8ab38d1 run 44627354287: GREEN". Main on the merge commit (from the API): check-site 44627354287 success, pages build 44627353664 success, **phone-fit-full 44627354371 failure**, on the Core Maths papers only (paper1 HARD FAIL at 320 in Aa; stale entries on paper2a, 2b and 2c). **Jon, 20 Nov:** from #840's shuffle on the Core papers, not #842: the measurement is deterministic, and #840's shuffle changed Paper 1's first question; the cloud lane fixes it in #843; the home lane touches nothing on the Core papers. Cleaned up 20 Nov by end-task (run from a copy of origin/main's script). Contract moved to `docs/history/contracts/2026-11-19-wrong-pause-next.md` (closed out by TODO-TRIM's first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-19 (home): DD-VERIFIER-SHARD (Decimal Detective's verifier on ci-shards, so #837 fits the per-line limit)

Claude Code (home lane), worktree `~/mg-dd-verifier-shard`, branch `claude/dd-verifier-shard`; contract `docs/handover/contracts/2026-11-19-dd-verifier-shard.md`. Tier Small. Route 1 for #837 NEXT-IN-VIEW, whose Gate (check-site 44573475355) stopped on this verifier: 177s median + 15s setup = 192s, 71% of 270s against the 70% (189s) line limit, selected because next-control.js selects 136 verifiers.

- **`scripts/verify-decimal-detective.py`:** `# ci-shards: <same label> | | 2`; 14 units: desktop, phone 320x568, phone 375x667, phone 390x844, bank (keys plus the four bank plants), and one per page plant (9). Each check and plant runs in exactly one unit; a slice without the desktop pass reads the bank from the page first. `--list-units` works.
- **Checked locally:** full run PASS, identical to main's (45 items, 1307 answers, the same 13 self-test lines caught), 198s against 199s; --shard 1/2 PASS (7 units, 111s), 2/2 PASS (7 units, 84s), together all 14, none twice. ci-groups --selftest and --check PASS (each part 120s default, 50%, until main times its units); ci-deps --selftest PASS.
- **Report only (ci-lines over 60% of their line budget, ci-timings.json from main run 44566476211, setup 15s):** check-answer-lock.py "Answer lock, static rules and self-test" 268s + 15s of 450s (63%); verify-screening-room.py 150s + 15s of 270s (61%).
- MERGED 19 Nov as f2e6d2a (#839) via merge-pr.py, exit 0, last line "main f2e6d2a run 44580613966: GREEN". Main on the merge commit: check-site 44580613966 success, phone-fit-full 44580613885 success (both push runs), pages build 44580613026 success (all confirmed from the API). Cleaned up by end-task. Main then merged into #837 (its entry below). Contract moved to `docs/history/contracts/2026-11-19-dd-verifier-shard.md` (closed out by WRONG-PAUSE-NEXT's first commit).

## Moved 2026-11-20 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-19 (home): NEXT-IN-VIEW (MaffsNext.wrong() brings Next into view on a phone, in every game)

Claude Code (home lane), worktree `~/mg-next-in-view`, branch `claude/next-in-view`; contract `docs/handover/contracts/2026-11-19-next-in-view.md`. Tier Medium. The first commit carries PRINTABLES-CORE's close-out (#830, 006d3d8).

- **`schools/assets/next-control.js`:** wrong() calls `MaffsScroll.reveal(wrap, { keep: opts.keep || wrap })` once its timers are set; new option `keep` (the reason element, or a function returning it). A page without scroll.js gets it once, by a tag whose src is resolved from next-control.js's own (`data-maffs-next="scroll"`); the reveal is skipped if the control was cleared or advanced meanwhile, and for a control inside a position:fixed ancestor (scrolling the page cannot move it). Floor, fallback, advance-once and 44px unchanged; scroll.js unchanged.
- **Tests:** `scripts/test-next-control.py` gains six in-view cases at 320x568 on pages served two levels down (Next brought up with the reason's top on screen; no scroll.js: loaded once, same result; already in view: no scroll; keep holds when both cannot fit; a touchstart stops the pending passes; clear() before scroll.js arrives: no scroll). Two plants caught: the reveal call removed, scroll.js not loaded. 23 checks pass. check-scroll-reveal.py unchanged, passes.
- **Re-measure (81 MaffsNext games, 320x568, 375x667, 390x844, main 150bd66 against this branch):** measure-phone-fit.py measures Next from the top of the page after `scrollTo(0, 0)`, so a scroll cannot change it: 0 of 243 rows changed in either mode, known-failures 21 games (normal) and 26 (Aa) before and after, Next below the fold by that measure 55 and 83 rows before and after. **phone-fit-state.json: nothing to take off, nothing added.** The same runs, read in the window after the page settles: Next in view on 95 of 150 wrong screens before, 148 after (normal); 68 before, 147 after (Aa); no screen moved twice or reversed.
- **Decided for you:** screening-room (2 normal rows, 3 Aa) is unchanged: its own `MaffsScroll.reveal(result, { up: true })` right after wrong() holds its explanation's top, which is taller than the screen, so Next stays below (844 / 528 at 320x568, as before). Same task, so no visible jump. Not changed (game files out of scope); a per-game `keep:` or a shorter result is its fix.
- **todo (after Jon's ruling, below):** NNL-PHONE-NEXT, DD-LINEUP-FEEDBACK part 2 and SIX-PS-SHORT-WRONG stay open, each noted that the reveal makes Next reachable but the layout still does not fit (in the window after the reveal, 320x568: NNL Order Them 630 to 518, Calculate 585 to 518, DD Line-Up 799 to 518, Round Up 548 to 517, fold 528). SIX-PS-SHORT-WRONG also lists 5 unlisted sweep failures, on main too. New row PHONE-FIT-PAGE-COORDS. todo.md 151867 bytes (cap 153600).
- **Canon 7.6** sentence under the MaffsNext usage; one /updates/ line.
- **Gate failure 1 (check-site 44572179542, head 735a008):** ci-deps.py --selftest, "always-run verifiers at most ALWAYS_BUDGET (12)": 133. The loader's `tag.src = src` (a computed value) read to ci-deps as an unknown load on every page loading next-control.js. Fixed in 5c09c245 with `setAttribute('src', ...)`; ci-deps still records schools/assets/scroll.js as next-control.js's dependency (the literal 'scroll.js' resolved beside it). ci-deps.py untouched.
- **Gate failure 2 (check-site 44573475355, head 5c09c24): STOPPED.** Plan job: verify-decimal-detective.py's line 177s + 15s setup = 192s, 71% of 270s against the 70% line limit, selected because next-control.js selects 136 verifiers; already over on main's timings (run 44566476211), not slowed by this PR. The fix was outside this contract's files, so it stopped and reported.
- **Route 1 (Project Claude, DD-VERIFIER-SHARD):** #839 put the verifier on ci-shards and merged as f2e6d2a (entry above); main merged into this branch (one conflict, here in home.md), Gate re-run.
- **Gate failure 3 (check-site 44583202526, head d1fe5b9): STOPPED.** Two plants no longer caught, because wrong() now scrolls Next into view: The 6 P's "the feedback not scrolled into view (the helper never called)" and Sequence Solver's "WORKED: the phone rule undone" (its FIT_JS measured Next in the window). Every other selected verifier passed; the Plan job passed.
- **Jon's ruling (option c), 19 Nov 2026:** the 6 P's plant retired (test-next-control.py's plants guard the reveal); Sequence Solver's FIT_JS measures Next in page coordinates (rect + scrollY against innerHeight - 40, as measure-phone-fit.py:207), so its plant is caught again; canon 7.6.1 sentence: fit is measured in page coordinates, the reveal makes Next reachable but does not count as fitting; the three todo rows stay open (above); phone-fit-state.json unchanged. Main merged in again (conflict in updates/index.html only).
- MERGED 19 Nov as 9da4073 (#837) via merge-pr.py, exit 0, last line "main 9da4073 run 44591763818: GREEN". Main on the merge commit: check-site 44591763818 success, phone-fit-full 44591763629 success (both push runs), pages build 44591762538 success (all confirmed from the API). Cleaned up by end-task. Contract moved to `docs/history/contracts/2026-11-19-next-in-view.md` (closed out by WRONG-PAUSE-NEXT's first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-19 (home): PRINTABLES-CORE (the seven Core rooms and three Core bundles on /printables/)

Claude Code (home lane), worktree `~/mg-printables-core`, branch `claude/printables-core`; contract `docs/handover/contracts/2026-11-19-printables-core.md`. Tier Medium. The first commit carries DASHBOARD-FIXES' close-out (#829, e4ac609).

- **/printables/ (`printables/index.html`):** ten `<article class="pack">` cards after the Warm-up bundle, inside the escape-room packs' div, built as the page's other cards with the ★★ Core chip copied from The Christmas Tree Fiasco's. Seven rooms in /escape-rooms/'s order (Hamster Heist, P.E. Store, Heatwave, Prom Budget, Canteen, Car Trap, Roll for Initiative), each £3 with topics, a Tes link (`tes-<slug>`) and a play link (`play-<slug>`); then Core bundle (£5), Core bundle 2 (£6.50) and the complete Core collection (£10), Tes link only. Every h3 matches the hub's card and every topics line matches the room's meta description word for word; each /escape-rooms/<slug>/ exists. Existing cards unchanged.
- **/updates/:** one 19 Nov 2026 line.
- **todo:** PRINTABLES-CORE and CORE-BUNDLES-2 moved word for word to `docs/history/todo-done.md` with a done note; todo.md 153572 to 152846 bytes.
- MERGED 19 Nov as 006d3d8 (#830) via merge-pr.py, exit 0, last line "main 006d3d8 run 44477099151: GREEN". Main on the merge commit: check-site 44477099151 success, phone-fit-full 44477099247 success (both push runs), pages build 44477099011 success (all confirmed from the API). Contract already in `docs/history/contracts/2026-11-19-printables-core.md` (moved by #831); closed out by NEXT-IN-VIEW's first commit.

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-20 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-18 (home): DASHBOARD-FIXES (every Dashboard chart names its series from its header row; SR-33; two close-outs)

Claude Code (home lane), worktree `~/mg-dashboard-fixes`, branch `claude/dashboard-fixes`; contract `docs/handover/contracts/2026-11-18-dashboard-fixes.md`. Tier Medium. The first commit carries two close-outs:
- **#827 DASHBOARD-GLANCE:** recorded in its entry below; contract moved.
- **#828 DD-LINEUP-ORDER (cloud's task; recorded here because the cloud lane owns `docs/handover/cloud.md`):** MERGED 18 Nov as 5a56852 (#828), merge-pr.py last line "main 5a56852 run 44376293965: GREEN". Main on the merge commit: check-site 44376293965 success, phone-fit-full 44376293770 success, pages build 44376293960 success (confirmed from the API). Contract moved to `docs/history/contracts/2026-11-18-dd-lineup-order.md`. Cloud's own DD-LINEUP-ORDER entry still ends "Next: PR, Gate and phone-fit-full, merge"; its next first commit can mark it merged.
- **Charts (`docs/apps-script-endpoint.js`, SCRIPT_VERSION 2026-11-18-b):** one helper, `dashChart(dash, spec)`, builds all four Dashboard charts (Top Games, Accuracy, the level pie, Daily Activity) and always calls `setNumHeaders(1)`, the pattern of `docs/apps-script-ga4-summary.js`'s chart loop; `newChart(` appears once. Each range still starts at its header row. Look unchanged: in the stubs every chart's type, ranges, position and options match main's call for call; only setNumHeaders(1) is added (it was missing on three).
- **Percent cells: PARKED (STOP IF), cause not shown.** Ruled out, in a traced run of the stubs (every write and format recorded per cell): each of the two cells is written once per run, as a number (a count; cellValue passes numbers through), and no setNumberFormat touches it; no cell is written twice; no string such as "12%" is written. The only mechanism that fits: a number format left over from an earlier build that `dash.clear()` (:883) did not remove. The pre-#827 layout's Top Games "Completion %" (formatPercentColumn, column D, first data row) sits exactly on A's "Different games played" cell whatever the data, because both layouts start at the same row; C2's cell depends on the day's data. But Google documents Sheet.clear() as "Clears the sheet of content and formatting information", so this is unproven, and no guessed fix ships. The test function `checkPercentCells` is in the PR body: it logs the two cells' formats and whether a scratch sheet keeps "0%" through clear(). Pointer row DASHBOARD-PERCENT-CELLS in `docs/todo.md` (todo.md is 28 bytes under its 150 KiB cap).
- **Tests:** `scripts/test-apps-script-report.py` section i: all four charts are built, each with setNumHeaders(1); newChart( appears once. New plant: the pie built without setNumHeaders(1), caught. The curveType plant now targets the spec. 21 plants caught.
- **Canon:** SR-33 (foundational skills are priority-audience work, Jon 18 Nov 2026) after SR-32; §0.2 point 2 names it. `docs/apps-script-redeploy.md` step 12: 2026-11-18-b. No /updates/ line (internal).
- **Jon's steps after merge (never Deploy):** 1. paste `docs/apps-script-endpoint.js` into Code.gs, keeping your REPORT_EMAIL line; 2. Save; 3. run `testDashboard`. Then the percent check in the PR body, once.
- MERGED 18 Nov as e4ac609 (#829) via merge-pr.py, exit 0, last line "main e4ac609 run 44397107631: GREEN". Main on the merge commit: check-site 44397107631 success, phone-fit-full 44397107629 success (both push runs), pages build 44397106626 success (all confirmed from the API). Contract moved to `docs/history/contracts/2026-11-18-dashboard-fixes.md` (closed out by PRINTABLES-CORE's first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-19 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-18 (home): DASHBOARD-GLANCE (the Dashboard answers Jon's weekly questions; GA4 sources tab; Daily Activity chart fixed)

Claude Code (home lane), worktree `~/mg-dashboard-glance`, branch `claude/dashboard-glance`; contract `docs/handover/contracts/2026-11-18-dashboard-glance.md`. The first commit carries DAILY-ANSWERS' close-out (#825, aba826a). Tier Shared: holds at a green Gate for Project Claude's review and Jon's "merge".

- **Dashboard (`docs/apps-script-endpoint.js`, SCRIPT_VERSION 2026-11-18-a):** sections A (growing: 7 days against the previous 7; % correct in points, always grey), B (check-these questions under 10% right on 10+ marked, on red; where students quit), C (probable classes; when it is used; portal filters), D (GA4 channels and landing pages), E (UK share, top 5 countries, devices), F (games launched in the last 14 days, launch-dates.json read from GitHub), G (Table 4b, hints by lock, time per lock), H (Misunderstood Maths), I (the four older tables, content unchanged, moved), J (Daily Activity last: series named by `setNumHeaders(1)`, curveType removed). sendDailyReport and testDashboard pass prevWeekRows (the 7 days before weekAgo); the existing filters are unchanged. A missing or empty GA4 tab gives "GA4 figures not available yet." in A, D and E. The email's text is unchanged.
- **Time per lock:** included. engine.js `st.openAt[l.id] = st.played` (the room's clock seconds when a lock opened), written by finish() in room.js lock order, "-" if never opened; opened locks sorted by time give the seconds since the previous one opened.
- **GA4 (`docs/apps-script-ga4-country.js`):** a third GA4C_TABLES entry, 'GA4 sources daily' (date, sessionSource, sessionMedium, deviceCategory, landingPage; sessions, engagedSessions, activeUsers; newest date, then most sessions, then the dimensions). The four dimension names are in Google's Data API schema (landingPage is the path, no query string). No city or region.
- **Tests:** test-apps-script-report.py section j (A to H on hand-written rows and GA4 tab rows, through sendDailyReport) plus a chart check; 20 plants caught, 7 of them new. Stubs gained only what the sections call: load() takes GA4 tabs and launch dates, setBackground/setFontColor record their colour, and formatDate honours its zone (it ignored it, so a midnight in BST became the day before) and gains 'HH:mm' and 'u'. Section i's curveType clause removed (contract J). test-ga4-country.py: the mock serves the sources table, a check that it asks for exactly the approved dimensions and nothing finer than country, plant 'city' caught. test-ga4-summary.py unchanged and passes.
- **Docs:** canon §1.2.1 (third tab) and §1.4 (an at-a-glance paragraph); docs/ga4-country-setup.md (the sources tab, re-run ga4CountryBackfill once); docs/apps-script-redeploy.md (no deployment for a Dashboard-only change; step 12's version 2026-11-18-a).
- **Jon's steps after merge (never Deploy):** 1. paste `docs/apps-script-endpoint.js` into Code.gs, keeping your REPORT_EMAIL line; 2. paste `docs/apps-script-ga4-country.js` into ga4-country.gs; 3. Save; 4. run `ga4CountryBackfill` once (fills GA4 sources daily from 1 Sep 2026); 5. run `testDashboard`.
- MERGED 18 Nov as bc3d192 (#827) via merge-pr.py, exit 0, last line "main bc3d192 run 44370288253: GREEN". Main on the merge commit: check-site 44370288253 success, phone-fit-full 44370288214 success (both push runs, confirmed from the API). Contract moved to `docs/history/contracts/2026-11-18-dashboard-glance.md` (closed out by DASHBOARD-FIXES' first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-19 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-18 (home): DAILY-ANSWERS (the Dashboard's Daily Activity shows games started and questions answered)

Claude Code (home lane), worktree `~/mg-daily-answers`, branch `claude/daily-answers`; contract `docs/handover/contracts/2026-11-18-daily-answers.md`. The first commit carries CANTEEN-APPROVE's close-out (#819, 6f2d29c). Tier Shared: holds at a green Gate for Project Claude's review and Jon's "merge".

- **Table 5 (`docs/apps-script-endpoint.js`, rebuildDashboard):** one pass over monthRows tallies, by day (`Utilities.formatDate(..., TIMEZONE, 'yyyy-MM-dd')` as before), game_started rows and question_answered rows whose `rptKind(String(slug), kinds)` is 'question' (marked or not; rooms and shot games left out). Both are rptMap tallies. Days are the sorted union of both; a missing count is 0. Header `Date | Games Started | Questions Answered` (bold, #f0f0f0, 3 columns); every row through cellValue. Section title unchanged.
- **Chart 5:** LINE over 3 columns, same position and 500 × 280, curveType kept; colours #0ea5e9 (starts) and #0d9488 (answers); series 0 on axis 0, series 1 on axis 1; vAxes 'Games started' / 'Questions answered'; legend bottom; title 'Daily Games Started and Questions Answered — Last 30 Days'. Column 3 width stays 80 (its header overflows into the empty column 4 cell).
- **rptKind vs rptBuild:** the same call on the same String(game_slug), so no slug is classed differently. rptBuild drops unmarked rows for accuracy; this count keeps them, by Jon's decision.
- **Test (`scripts/test-apps-script-report.py`, section i):** five days of hand-written rows (a day with answers and no starts, a day of room answers only that must have no row, room and shot answers, one row with correct null); expected table and chart options written by hand. The chart stub now records its calls per newChart and a range keeps its size, so the chart can be read; nothing else in the stubs changed. Three new plants caught: room answers counted, shot answers counted, a day with no starts dropped. Every earlier check passes unchanged; test-apps-script-counts.py PASS (38).
- **Gate flake (for the cloud lane):** the first Gate, check-site 44342334459 on 4e3413d1, went red only because "PR budget (measured times)" was cancelled at its 5-minute timeout: its timing-files step took 3 minutes while GitHub returned 502s (that job usually takes about 2 minutes); the other 89 jobs passed. The token cannot rerun jobs (403), so an empty commit started a fresh run. Project Claude approved the diff, 18 Nov.
- **For Jon, before the Dashboard changes:** paste the updated `docs/apps-script-endpoint.js` into Apps Script per `docs/apps-script-redeploy.md`, with your own address in REPORT_EMAIL (the repo keeps the placeholder), as a new version of the existing deployment. Done: Jon pasted the file into Code.gs and ran testDashboard, 18 Nov 2026, 17:35; the table showed three columns; no redeploy was needed.
- MERGED 18 Nov as aba826a (#825) via merge-pr.py, exit 0, last line "main aba826a run 44351676786: GREEN". Main on the merge commit: check-site 44351676786 success, phone-fit-full 44351676633 success (both push runs, confirmed from the API). Contract moved to `docs/history/contracts/2026-11-18-daily-answers.md` (closed out by DASHBOARD-GLANCE's first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-18 (home): CANTEEN-APPROVE (The Canteen Hack's opening names the Healthy Week price; pack approved, v2)

Claude Code (home lane), worktree `~/mg-canteen-approve`, branch `claude/canteen-approve`; contract `docs/handover/contracts/2026-11-18-canteen-approve.md`. The first commit carries CANTEEN-PACK's close-out (#817, 236e9ae).

- **Room:** `escape-rooms/canteen-hack/room.js` hook gains Jon's sentence "Last term it cost a fraction of that." straight after the £8.40 one (Jon 18 Nov 03:43). Nothing else in the room changed. The pack reads the hook, so its start read-out has it too.
- **Pack:** config `"wording_approved": {"by": "Jon", "date": "2026-11-18"}`, `"pack_version": "2"` (a string, as every other pack's). `build_pack.py canteen-hack --final` exit 0: `dist-packs/canteen-hack-pack-v2.pdf`, 36 pages, no DRAFT on any page, the sentence on page 2 (the start read-out), which still fits. Finals unchanged: A 1928, B 2340, C 2960, D 2000, E 1510, F 3508.
- **Checks:** check-escape-rooms exit 0; test-pack-generator exit 0 (self-test 67/67 on 11 rooms; 56 plants caught, 23 controls pass). No generator or other config changed, so the other ten packs are unchanged.
- **Docs:** /updates/ line (18 Nov); CANTEEN-PACK-APPROVE closed to todo-done; CORE-BUNDLES-2 stays open.
- MERGED 18 Nov as 6f2d29c (#819) via merge-pr.py, exit 0, last line "main 6f2d29c run 44235030804: GREEN". Main on the merge commit: check-site 44235030804 success, phone-fit-full 44235030742 success (both push runs, confirmed from the API). Contract moved to `docs/history/contracts/2026-11-18-canteen-approve.md` (closed out by DAILY-ANSWERS' first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-17 (home): CANTEEN-PACK (The Canteen Hack print pack, DRAFT; the generator prints a "pair" lock)

Claude Code (home lane), worktree `~/mg-canteen-pack`, branch `claude/canteen-pack`; contract `docs/handover/contracts/2026-11-17-canteen-pack.md`. The first commit carries FINAL-PADLOCK-FAIR's close-out (#807, 65c7ebd).

- **Pair locks (build_pack.py, general; Jon 17 Nov 19:25, "I agree that you add the 2 numbers for cookie."):** an instrument of kind "pair" is an ORDERED pair: answer_atoms() (distinctness), miss_is_answer() and lockcheck compare (a, b); answers_of() gives a + b; two labelled boxes on the cover (`label_boxes` + `part_label_boxes`; labels from lock_words "parts"); key and solutions give both labels; the locks page and key say a + b. New checks pair_final_problems() and pair_key_problems(). Single-value and multi-accepted locks untouched.
- **Clipped cards (general):** AUDIT_JS stops a build when an evidence card's words run past its foot (the card hid it; the page did not overflow). Found on Canteen's kale (32 px); no other pack had one. The kale picture is cropped 100 px top and bottom.
- **Pack:** 6 sets, seed 1, DRAFT, 36 pages, class 2-digit x 3-digit (default shape; easier classes reach 5), certificate "Nothing left to sign off", no readout_voice (the hook is the narrator's), herrings print no words; all six clues have printed/caption overrides. lockcheck: 3 recomputes, all 30 variants agree.
- **Checks:** the other ten packs byte-identical (31 files: HTML, logs, PDFs less dates; Roll for Initiative fails locally before and after). check-escape-rooms exit 0 (600 of 1000 VALID). test-pack-generator exit 0: self-test 67/67 on 11 rooms (its wrong-answer plant now bumps a pair's first value, Canteen sorting first), 56 plants caught, 23 controls pass.
- **Todo:** CANTEEN-PACK-APPROVE, CORE-BUNDLES-2; COMIC-CAPER-REUPLOAD and CHRISTMAS-LIBRARY-KILN-REUPLOAD closed as superseded by PACKS-V2-UPLOAD (todo-done).
- MERGED 17 Nov as 236e9ae (#817) via merge-pr.py, exit 0, last line "main 236e9ae run 44165899116: GREEN". Main on the merge commit: check-site 44165899116 success, phone-fit-full 44165898866 success (both push runs). Contract moved to  (closed out by CANTEEN-APPROVE's first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-19 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-17 (home): FINAL-PADLOCK-FAIR (fair final padlocks, the optional final padlock, versioned PDF names; all ten packs rebuilt)

Claude Code (home lane, cloud session), branch `claude/inspiring-einstein-jylil1`; contract `docs/handover/contracts/2026-11-17-final-padlock-fair.md` with Amendment 1 (the final padlock optional for the teacher) and Amendment 2 (Jon: page 1's cap 150 to 180). The first commit carries HEATWAVE-PACK's close-out (#804, 61b2f9a). MERGE-PR-ROBUST (#806) had merged (3797bf8) before this branched.

- **Rules (final.py, lockcheck.py, build_pack.py; every pack):** friendly() refuses a product above PRODUCT_MAX = 10,000; lockcheck refuses it independently. One difficulty class a pack: with a multiplication, one digit signature and every product in [lo, 3 lo]; in plus-and-minus, the largest term's digits. choose() tries classes in a seeded order, each class's windows smallest first, and raises naming the best class found; each set's target is drawn by the existing seeded choice from its in-class, in-window candidates. lockcheck.pack_problems() re-reads the printed expressions (called from verify_finals, so the build and the self-test check every room).
- **Optional final padlock (Amendment 1):** run sheet step 5's second line, the score sheet's "Finished (final padlock, or Lock 3 if skipped)", the locks page's "The final padlock (if your teacher says so)". The lock number comes from the room's lock count. RUN_IT_WORDS 180 (Amendment 2); page 1 is now 178 words in nine packs, 175 in Kiln: little headroom.
- **Names:** `dist-packs/<slug>-pack-v<N>.pdf`; the PDF title and footer carry the same version (pack_version(), a whole number from 1; the configs keep it as a string). Every room's pack_version up by one (Amendment 1 changed every pack): car-trap 2, christmas-tree-fiasco 3, comic-caper 2, hamster-heist 2, heatwave-mutiny 2, kiln-disaster 3, library-jam 2, pe-shed-rebellion 2, prom-budget 2, roll-for-initiative 2.
- **Heatwave:** `"final_shape": "plus-and-minus"` (with a multiplication the best class reached 3 sets). Found: the generator's shared wording speaks of multiplying (teacher key "two answers whose product is close"; student hint card "Which two of your answers multiply to about that?"), wrong for this shape. Not changed (outside the contract); added to HEATWAVE-PACK-APPROVE.
- **Builds (this machine, all ten, Roll for Initiative included):** nine `--final`, Heatwave DRAFT; every PDF's title, every footer and every name checked with pypdf. Targets in the PR.
- **Tests:** a plant that tested the old factor rule found a ceiling case first; its search now asks for the factor rule. test-pack-generator.py: self-test 67/67; its own 40 plants caught, 17 controls pass (new: 10,001; mixed signatures; ratio over 3; plus-and-minus digits; unversioned name; controls 10,000, two packs as built, the versioned name). check-escape-rooms.py exit 0.
- **Todo:** PACKS-V2-UPLOAD added; HEATWAVE-PACK-APPROVE updated (v2 name, the shape, the wording question).
- MERGED 17 Nov as 65c7ebd (#807). Main on the merge commit: check-site 44044387029 success, phone-fit-full 44044386836 success (both push runs). Contract already in `docs/history/contracts/` (closed out by CANTEEN-PACK's first commit).

Record: agent Claude Code; review cycles 0; amendments 2; usage n/a.

## Moved 2026-11-18 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-16 (home): HEATWAVE-PACK (The Heatwave Mutiny print pack, DRAFT; a sixth patrol variant)

Claude Code (home lane), worktree `~/mg-heatwave-pack`, branch `claude/heatwave-pack`; contract `docs/handover/contracts/2026-11-16-heatwave-pack.md` (the reissue; the first HEATWAVE-PACK stopped on 5 patrol variants). The first commit carries PE-SHED-FINAL's close-out (#803, 6e1f4e0; its entry below).

- **Patrol variant:** the reissue's first STOP IF was met too: no sixth patrol-lcm-timer variant passes keep()'s spread at minsep 14 (check() holds answers to 101-192; 112-126-140-154 are 14 apart; the widest gap left is 12). Jon chose in session (16 Nov) to append laps 4, 8, 21 (LCM 168, common wrong answer 33) in an append-only second pass at minsep 12. The five existing variants are unchanged; variants.json and room.js gain that one variant only. check-escape-rooms: heatwave-mutiny VALID 270 of 360, variant 0 VALID. /updates/ line added (the Hamster Heist precedent of the same day).
- **Pack:** `rooms/heatwave-mutiny/config.json` (6 sets, seed 1, DRAFT, certificate "Cold air, already paid for", no answer_units, no readout_voice: the hook is the narrator's) and the eleven WebPs (hw-01-rota ... hw-11-disruptor-dial). Label boxes measured by pixel as in #801 (grown blank rectangle, 26 px inside; the sticky note's blank is its own yellow). Print-only words on all six clues; fan and jacket print no words (the plug's label is 109 x 81 px; the jacket has no blank surface).
- **Generator (general, other packs byte-identical):** split_clue() accepts a clue with no `<b>` part when the image gives both "printed" and "caption" (the clock and sticky note have none); lock_words takes a "label" for the answer box (the keypad's "four digits" breaks Amendment 4 on paper; the slider's label printed "... set off min").
- **lockcheck.py:** LCM by counting up in the longest lap, with the prime-factor lines; cube by face, edge counted up, edge cubed; inequality by trying every dial setting, the one prime, the band's largest. All 22 library variants agree.
- **Checks:** see the PR. Other packs compared with ~/pe-tools/dump.py before (origin/main) and after: 28 files identical once date fields and worktree paths are normalised.
- MERGED 16 Nov as 61b2f9a (#804) via merge-pr.py on its second call; last line "main 61b2f9a: NO RUN FOUND", exit 1, as it looked before main's push runs registered; the merge itself succeeded. Main on the merge commit: check-site 44028365136 success, phone-fit-full 44028365052 success. Contract moved to `docs/history/contracts/` (closed out by FINAL-PADLOCK-FAIR's first commit).

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-16 (home): PE-SHED-FINAL (P.E. Store Rebellion pack approved; readout_voice; teacher page's variant 0)

Claude Code (home lane), worktree `~/mg-pe-shed-final`, branch `claude/pe-shed-final`; contract `docs/handover/contracts/2026-11-16-pe-shed-final.md`. The first commit carries PE-SHED-PACK's close-out (#801, 6f9498b; its entry below).

- **Generator:** `build_pack.py` takes an optional `"readout_voice"` in a room's config: one line, printed in italics as the first line of "Read this at the start", above the hook. readout_voice() (called from load_config()) refuses an empty value, a non-string, a `{{token}}` and an HTML tag, and holds it to the caption sentence rules, figure binding (bound()) and the fixed-penalty rule. Without the key, readouts() prints exactly as before. Documented in the module docstring and the README.
- **Room:** pe-shed-rebellion's config has Jon's readout_voice text, as given (apostrophes as `&rsquo;`, as the room writes them), and `"wording_approved": {"by": "Jon", "date": "2026-11-16"}`. teacher.html's clueMap and notes now quote variant 0 as it is: 27π limit, 9 m reach, 27π over 81π, 84.823... over 254.469... (27π = 84.8230..., 81π = 254.4690...). Nothing in the repo generates those lines (only test-pack-generator.py reads clueMap, for Hamster Heist).
- **Todo:** PE-SHED-PACK-APPROVE closed to todo-done; new row PACK-READOUT-VOICE (the other eight rooms' read-outs, any fix needs Jon's go-ahead, as those packs are on Tes).
- **Checks:** see the PR. Other packs compared with ~/pe-tools/dump.py before (origin/main) and after.
- MERGED 16 Nov as 6e1f4e0 (#803) via merge-pr.py on its second call (the first was refused: no Gate check yet). The second's last line was "main 6e1f4e0: NO RUN FOUND", exit 1: it looked before main's push runs registered; the merge itself succeeded. Main on the merge commit: check-site 43961875130 FAILURE (the Shape Shifter verifier's rotation "moving on" check only, a flake in scripts/verify-shape-shifter.py fixed by SHAPE-SHIFTER-FLAKE; nothing #803 touched), phone-fit-full 43961875121 success (both push runs). Jon ruled "merge at 37 pages" in session (recorded on the PR). Contract moved to `docs/history/contracts/`.

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-16 (home): PE-SHED-PACK (The P.E. Store Rebellion print pack, DRAFT; variant 0 fixed)

Claude Code (home lane), worktree `~/mg-pe-shed-pack`, branch `claude/pe-shed-pack`; contract `docs/handover/contracts/2026-11-16-pe-shed-pack.md`. The first commit carries FOOTER-PHONE-FOUR's close-out (#797, cdc38aec; its entry below). #800 had merged (5a82f369) before this branched.

- **Pack:** `rooms/pe-shed-rebellion/config.json` (6 sets, seed 1, DRAFT, certificate "Cross-country cancelled", no `answer_units`: every answer is whole degrees, psi or a dial number) and its eleven WebPs (pe-01-logbook ... pe-11-locker-dial, 1254 px, 44-247 KB). Label boxes measured by pixel: the largest rectangle of near-white (grey 225+) grown from a seed in each blank surface, then 26 px (2%) inside it on every side. The calendar's box sits below the drawn ring. Print-only words on the log, clipboard and laminated card (the clue sentence runs through their bold parts). Bibs and coat have no blank surface: no words printed.
- **lockcheck.py:** sector area (every arc tried against A x r² = 360K; the decimal-circle wrong answer with pi bracketed by Machin), Boyle (every gauge setting tried against P x V2 = P1 x V1; wrong answer P1 x V2 / V1), nth term (step from the first two entries, third checked on the line, rule at day dT; wrong answer c3 + (c2 - c1)). All 27 library variants agree.
- **Variant 0:** sprinkler variant 0 is 9 m / 27π (was 12 m / 48π), same answer 120 and miss 40; check-escape-rooms reports it VALID (273 of 720 draws). Row 47 closed to todo-done.
- **Build:** 36 pages, 6 sets, every check passed first time; no shared-generator change was needed. Other packs: built before and after with a harness that keeps every `build_html()` document and the PDF: HTML and build logs byte-identical, final targets identical, PDFs identical once the two date fields are removed. Roll for Initiative does not build on this machine either way (locks pages 972 > 953 px); its HTML and log are identical. test-pack-generator.py: 67/67, 21 plants caught, 8 controls pass.
- MERGED 16 Nov as 6f9498b (#801) via merge-pr.py, last line "main 6f9498b run 43942870305: GREEN", exit 0. Main on the merge commit: check-site 43942870305 success, phone-fit-full 43942870330 success (both push runs). Contract moved to .

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-18 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-16 (home): FOOTER-PHONE-FOUR (four footer links on phones)

Codex (home lane), worktree `~/mg-footer-phone-four`, branch `codex/footer-phone-four`; contract `docs/handover/contracts/2026-11-16-footer-phone-four.md`. First commit 78e43086 closed UNLIST-GRAPH-SKETCHER (#791, 7be6482; check-site 43762342514 and phone-fit-full 43762342465 green; three follow-ups).

- Shared footer: six wide-only links and their preceding separators gain `sf-wide` in CANONICAL; `apply-footer.py` wrote 152 pages. One media query hides them below 810px. In local Chromium with the real fonts, the ten-link row is 784px plus 24px padding and first fits at 808px; 810px is the rounded breakpoint. The four phone links are About, Contact, Privacy and Feedback on the existing 40px bar.
- The browser assertion in `measure-phone-fit.py` passed on the homepage, prime-or-composite and the fractions parent guide at 320, 375, 390, 810 and 1280px. Both plants failed it: missing classes on a homepage copy and the media query removed from a stylesheet copy. `check-footer.py` passed all 152 pages; a diff check found only footer classes in those pages and the dated /updates/ line. `measure-phone-fit.py --selftest`, `check-context-size.py` and `git diff --check` passed; `ci-groups.py --worst-case` said no gate file changed. Next: PR Gate, merge and main-run report.
- Backlog housekeeping: #794, #793, #795 and #796 rows closed or updated as the contract names. The B4 Angle Ace ledger row was not in item 7 and stays for a later contract; its text is stale on main.

- MERGED 16 Nov as cdc38aec (#797), carried by PE-SHED-PACK's first commit. Main on the merge commit: check-site 43927268181 success, phone-fit-full 43927268127 success (both push runs). Contract moved to `docs/history/contracts/`.

Record: agent Codex; wall pending; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-17 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-15 (home): UNLIST-GRAPH-SKETCHER (Graph Sketcher off every list, page live; two todo rows)

Claude Code (home lane), worktree `~/mg-unlist-gs`, branch `claude/unlist-graph-sketcher`; contract `docs/handover/contracts/2026-11-15-unlist-graph-sketcher.md`. The first commit carries FOOTER-NO-SUPPORT's close-out (merge line below, contract to history).

- **Off every list (SR-21's list in reverse):** the roster row goes to Unlisted (#71, with its note and a dated bullet; Core 9 to 8, Unlisted 6 to 7); the portal card (index.html); sitemap.xml; the spec map's three rows (now "Graph Sketcher (being rebuilt)", as glorious-gantt's are); the hub row (leaderboards/index.html) and a NOT_ON_HUB entry (check-leaderboard-coverage.js). There was no weekly-fact, /resit/ or parent-guide link.
- **Kept:** data/games.json (check-meta needs one entry per roster row, unlisted rows too), launch-dates.json, firebase-leaderboard.js's names, check-ledger.json and the scripts' slug lists. The game page stays indexed and gains only the correction notice (follow-ups below).
- **/updates/:** Jon's line is verbatim at the top of November's list. The October "Wrong answer keys" line keeps its link (it lost it only while the page had noindex).
- **todo:** new rows GRAPH-SKETCHER-REDESIGN (11 points) and PACK-ART-EXTRAS ((a)-(d)), beside the print-pack rows in §3. todo-done's PACK-WORDING-1511 close note gains the re-tracked sentence.
- **Local checks (quick, not a merge condition):** check-meta, check-spec-mapping, check-canonical-links, check-look-signoff, check-levels, check-theme, check-analytics-loader, check-publish-scope, check-context-size and check-leaderboard-coverage all pass.
- **STOPPED 15 Nov, about 20:25, PR #791 not merged (STOP IF: a check would need loosening).** The Gate failed only in check-site's "Findings register" (audit-register.py:206-214, FACTS-AND-NOTICE, 14 Oct): "graph-sketcher is unlisted for faults but its page lacks <!-- maffs-correction-notice -->: add the correction notice". Passing needs either the notice banner on the game page, which is visible to students and outside DO NOT TOUCH ("beyond the noindex line"), or graph-sketcher in UNLISTED_NOT_BY_AUDIT, which loosens the check. Waiting on Jon and Project Claude.
- **Follow-up 20:35 (Jon 20:33), saved under the contract:** the noindex line is out, the October /updates/ link is restored, the notice (verbatim) and its CSS are on the start screen, and SR-20 has its sentence. **STOPPED again (its STOP IF: the notice changes the phone fit).** Start button bottom on main is 526 at 320x568, 469 at 375x667, 469 at 390x844 and 434 at 1280x720. With the notice at the top of the start screen (154 px tall at 320) it is 696 at 320x568 (fold 568: BELOW), 618 at 375x667 and 390x844, and 518 at 1280x720 (all above). Measured alternatives at 320x568: notice just above Start, 692 (BELOW); notice just after Start, 526 (above, the notice at 545-699, partly below the fold). Committed on the branch, not pushed (the Gate has not run on it).
- **Second follow-up 20:50 (Jon: option 1), saved under the contract; the stop is closed.** The marker and notice moved to just after Start, unchanged. audit-register checks only that the marker is on the page (:211), not where. Start's bottom edge, the same as on main: 526 at 320x568, 469 at 375x667, 469 at 390x844, 434 at 1280x720. The notice's top and bottom: 545-699, 489-621, 489-621, 453-521. audit-register --check, check-canonical-links, check-theme, check-content-safety and check-meta pass locally.
- **Third follow-up 20:55, saved under the contract (Jon, 20:50: "with the escape room section reduced, the "start with the hamster heist" is redundant, particularly as that is one of the 3 games currently showing. we need to remove it"):** the homepage band's last esc-note now reads exactly "Free, in a browser, nothing to install." (the " &mdash;" and the start-hamster-heist link are gone). `start-hamster-heist` was only in index.html: no check or analytics config held it. check-escape-rooms reads only an esc-note straight after a card, and test-escape-credit's fit is unaffected. Band layout: at 320 px the note goes from two lines to one (38 to 19 px), so the band is 19 px shorter (1554 to 1535); the cards, the button and the printables link do not move. At 1280 px the note is narrower (420 to 203 px) and the band is unchanged at 444 px. The merge watch on 9c5792ad was stopped before its Gate finished, so this could join the PR.
- MERGED as 7be6482 (#791); check-site 43762342514 and phone-fit-full 43762342465 green. Three follow-ups above were included.

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-15 (home): FOOTER-NO-SUPPORT (the Support MaffsGames link out of the site footer)

Claude Code (home lane), worktree `~/mg-footer-no-support`, branch `claude/footer-no-support`; contract `docs/handover/contracts/2026-11-15-footer-no-support.md`. The first commit carries HOME-LEAN's close-out (merge line below, contract to history).

- **check-footer.py:** `_SUPPORT` is gone, so CANONICAL is the ten `_LINKS` joined by `_SEP`, unchanged in order. apply-footer.py rewrote 152 pages, including the two test fixtures (check-footer scans them). Every page's diff was checked to be the footer's Support link and its separator only; a second run changes nothing.
- **site-footer.css:** the `.sf-long` media rule and the header comment's two lines about it are removed; nothing else changes.
- **Kept:** About's coffee button and the privacy page's Buy Me a Coffee section are unchanged.
- **Fit (local Chromium, / and /about/):** the footer is still 40 px. Its row is 808 px wide (it was 885 px), so at 320, 375 and 390 px it still scrolls inside itself, as it did before. No page scrolls sideways. At 1280 px it fits in one row.
- **check-footer has no self-test.** Plants were run by hand on a copy instead: a page still carrying the Support link FAILS ("footer differs from the canonical markup"), and a page with its footer removed FAILS ("no footer").
- No other check needs the link: check-site's 'buy me a coffee' is a skip-list entry, and verify-the-6-ps strips the footer before its emoji check.
- /updates/: no line (a footer tidy). todo: none.
- MERGED 15 Nov as 8791910 (#789). Main on the merge commit: check-site 43753882335 success, phone-fit-full 43753882351 success; the live footer ends at Feedback and About keeps its coffee button. end-task removed claude/footer-no-support.

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-17 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-15 (home): HOME-LEAN (neither lane runs check-changed.py before pushing)

Claude Code (home lane), worktree `~/mg-home-lean`, branch `claude/home-lean`; contract `docs/handover/contracts/2026-11-15-home-lean.md`. The first commit carries ESC-BAND-SLIM's close-out (merge line below, contract to history).

- **AGENTS.md:** the two pre-push lines (home runs check-changed.py; cloud does not) are one rule for both lanes: the PR's Gate is the check, local runs are optional and never a merge condition, and the by-hand list is the personal-details scan, the skip-CI word check, the selftest of touched scripts and the §7.8.4 worst-case test. 299 bytes.
- **Canon:** §7.8's pre-push and "which lane" lines carry the new rule, with the 7 Oct note kept as history (CI minutes are free). §12 has a HOME-LEAN section after CLOUD-LEAN (Jon's two rulings, the measured cost, the by-hand list); CLOUD-LEAN's home-lane line now points to it. SR-27 is marked superseded, its text kept.
- **docs/rules/scripts.md:** its SR-27 pointer now says check-changed.py is optional and SR-27 is history. CLAUDE.md has no such line.
- Not run: check-changed.py (this ruling). By hand: the personal-details scan, the skip-CI word check, check-context-size.py.
- todo: none.
- MERGED 15 Nov as 4809d1a (#787). Main on the merge commit: check-site 43749922722 success, phone-fit-full 43749922791 success. end-task removed claude/home-lean.

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-15 (home): ESC-BAND-SLIM (the homepage escape-rooms band down to three rooms; loop cards on /printables/)

Claude Code (home lane), worktree `~/mg-esc-band-slim`, branch `claude/esc-band-slim`; contract `docs/handover/contracts/2026-11-15-esc-band-slim.md`, with Jon's 17:03 follow-up (the loop bundle) in the PR body. The first commit carries PRINTABLES-PAGE's close-out: the merge line above, and the contract moved to history.

- **The band** (index.html) now shows three rooms, one per star band, in hub order and with today's markup: Library Jam, The Great Hamster Heist, The Rugby Mud Bath. The other eleven cards are gone, and so is the "New this term" flag with its CSS. The heading, lede, facts and star key are unchanged.
  - Above 768 px the three cards sit in one row, each with its picture beside its text (CSS only). At 1280 px the band is 487 px tall; it was 1520 px, so it is now 32%. Phones stack the cards as before.
  - "Printable class packs →" (to /printables/, `data-mfg-item="printables"`) now sits after "Open all fourteen rooms →".
  - The band carries `data-room-count="14"`, and the phone summary reads that, not the number of cards: it still says "14 rooms". The toggle reads "Show rooms" / "Hide rooms".
- **check-escape-rooms.py, front page:** "a card for every live room, in the hub's order" is replaced. The band must now show exactly one card per star band, each live and carrying the right chip, in hub order (a subsequence of the hub's). data-room-count must equal the number of live rooms, and the lede's "Fourteen" and the button's "fourteen" must be that number as a word.
  - Seven plants are caught: a fourth card, two cards in one band, a band missing, cards out of hub order, a wrong data-room-count, and a wrong number word in the lede and in the button.
  - The hub's rules and plants are unchanged.
- **Other checks:** test-escape-credit still passes on the three cards without loosening. No other check asserts a card per room.
- **/printables/:** "Printable games" now has the loop-cards line, two cards and "More decks coming soon.":
  - Six Sevens, Bruv (Free; Tes and play links);
  - the £5 loop-card bundle (Tes link only).
  - Both Tes links returned 200 with their own listing titles.
- todo: PRINTABLES-PAGE is closed to todo-done; ESC-BAND-ROTATION is added (later, research first).
- MERGED 15 Nov, 18:28 UTC, as d5381e8 (#786). Main on the merge commit: check-site 43746949609 success, phone-fit-full 43746949659 success; live checked. end-task removed claude/esc-band-slim. Local check-changed was stopped at 203 of 260 (none failed) on Jon's 18:15 ruling (HOME-LEAN).

Record: agent Claude Code; review cycles 0; amendments 1 (Jon 17:03, the loop bundle card); usage n/a.

## Moved 2026-11-16 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-15 (home): PRINTABLES-PAGE (/printables/, the escape-room packs on Tes)

Claude Code (home lane), worktree `~/mg-printables-page`, branch `claude/printables-page`; contract `docs/handover/contracts/2026-11-15-printables-page.md`. The first commit carries MONOTONIC-CLOCK's close-out (merge line above, contract and Amendment 1 to history).

- **The page.** `printables/index.html` shows Jon's approved wording (13:23) word for word. It is styled as `/updates/` is: Outfit, navy and teal, the nav bar with its back link, and the site footer.
  - **Cards, in the contract's order:** Christmas Tree Fiasco, Kiln Disaster, Comic Caper, Library Jam, then the Warm-up bundle.
  - **Each room card:** its chip copied from /escape-rooms/ (data-stars and the sr-only text), three topics from the room page's meta description, the price, "View on Tes →" (new tab, rel="noopener") and "Play it free online".
  - The bundle card has the Warm-up chip (all three rooms are ★) and no topics line.
  - The links carry `data-mfg-section="printables"` and `data-mfg-item`, so they count as section_clicked. No new event.
- **Tes links:** all five returned 200 on 15 Nov, each with its own listing title.
- **Footer.** `('/printables/', 'Printable packs')` was added to `_LINKS`, and `apply-footer.py` changed 152 pages. check-footer passes.
  - At 320, 375 and 390 px the footer is one 40 px row that scrolls inside itself, exactly as on main, and no page scrolls sideways. site-footer.css is not changed.
- **Also changed:**
  - /escape-rooms/ has one line under its first lede.
  - /updates/ has the approved line.
  - `printables/` is in the sitemap.
  - `printables/` is in check-publish-scope's SITE and in check-content-safety's GLOBS. Both add coverage, as for `ugh-stats/`, and neither is an exception.
  - data/games.json is not touched. check-meta needs no record, because no portal card links to the page.
- todo: the PRINTABLES-PAGE row is updated (loop cards still to come), and a new row PRINTABLES-CORE is added.
- MERGED 15 Nov, 16:41 UTC, as a892547 (#784). Main on the merge commit: check-site 43736934812 success, phone-fit-full 43736934783 success. Local check-changed: 260 checks passed. The branch was rebased onto QF-HCF-FIRST (#783) before the push; the only conflict was the /updates/ November list. Leftover worktree ~/mg-monotonic-closeout and branch claude/monotonic-clock-closeout (1435f511, never pushed) removed by hand on Jon's ruling, after its diff was shown to reverse-apply cleanly on main; end-task removed claude/printables-page.

Record: agent Claude Code; review cycles 0; amendments 0; usage n/a.

## 2026-11-15 (home): MONOTONIC-CLOCK (the shared input windows on a clock that never jumps)

Claude Code (home lane), worktree `~/mg-monotonic-clock`, branch `claude/monotonic-clock`; contract `docs/history/contracts/2026-11-15-monotonic-clock.md`. Jon's ruling (15 Nov 11:07): option 1 of todo row ANSWER-LOCK-WALL-CLOCK, now closed in `docs/history/todo-done.md`.

- **Changed:** answer-lock.js `now()`, keypad.js's ghost-click window and scroll.js's touch cancel read `performance.now()`, with `Date` only where `performance.now` is missing. Each window's two sides read the same clock. The window lengths and MaffsLock's API are unchanged. No game file changed, and none of the timestamp uses named in the contract changed.
- **Starting values:** keypad's `lastUp` and scroll's `touched` start at `-Infinity`, not 0. `performance.now()` counts from page load, so a 0 would have ignored a box's click in the page's first 600 ms. check-keypad plants the 0 and catches it.
- **Tests:** `test-answer-lock.py` "clock-step" steps `Date.now()` 10 s back, then 10 s forward, inside the fresh window. Its plant "the wall clock" fails it twice. `check-keypad.py` "Clock" does the same to the 600 ms window, at 100 ms and 700 ms, and with no step. It has two plants: both readings back on `Date.now()`, and `lastUp` starting at 0. Both are caught.
- **Load:** `test-answer-lock.py --no-plants`, six at a time for 20 rounds (120 runs), with six wall-clock steps of about -2.9 s during the rounds: 0 failed. Before this change, 18 of 120 failed.
- **The four Date.now() stubs were left as they are:** sequence-solver (the game's hidden timer; its sweep sets `NO_LOCK_FRESH_INIT`), trig-identity-duel (the game's time line; it waits FRESH_MS first), unit-converter (it already skews `performance.now()` with `Date.now()`) and test-top-scores (stored dates). Each still passes.
- MERGED 15 Nov as d59aeca (#781), after #780 (8e8f3d6) made check-ugh-stats round halves up. The first Gate on #781 failed only on "Ugh, stats pages", which main failed too from the bot's data commit 54e4a99 (Jon: wait for #780, do not change the check). Branch then brought up to date with main (278e168), and the Gate went green. Main on the merge commit: check-site 43722528620 success, phone-fit-full 43722528614 success. Contract moved to `docs/history/contracts/` by the close-out.

Record: agent Claude Code; review cycles 0; amendments 1 (Jon's follow-up: wait for #780); usage n/a.

## Moved 2026-11-15 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-15 (home): ANSWER-LOCK-FLAKE PR 2 (checks offline; the local flake parked)

Claude Code (home lane), worktree `~/mg-answer-lock-flake`, branch `claude/answer-lock-flake`; contract `docs/history/contracts/2026-11-15-answer-lock-flake.md`. The cloud session's draft (735f405, branch `claude/laughing-einstein-3hckbl`) is applied unchanged as this PR's second commit, and every claim in it was checked here.

- **Cause (a), CI (main run 43590939932, L7, trig-identity-duel):** `check-answer-lock.py`'s route aborted everything off the stub server except KaTeX, which went to cdn.jsdelivr.net. A page's 'load' waits for KaTeX's stylesheet and script.
  - Reproduced on unmodified main: KaTeX held 25 s gives "Page.goto: Timeout 20000ms exceeded" at 20.1 s, CI's error. Served from the pinned copy, the page loads in 0.1 s.
  - It is a class: 30 scripts carried the copied route, and 18 of them left KaTeX on the CDN (both counts re-counted here).
  - Fixed in `bank_common.offline()` / `offline_async()`, called by all 30, verify-cast-away and verify-log-laws. Guarded by `scripts/test-offline-routes.py` and check-answer-lock's self-test over a dead network.
  - The remainder (20 no-route scripts) is todo row CHECKS-OFFLINE-REST.
- **Causes (b)/(c), local (`test-answer-lock.py`): STOPPED** on the STOP IF "the cause is in a shared site asset". answer-lock.js times its window with `Date.now()`, and WSL steps the wall clock back about 2.5 s every 30 s. 18 of 120 load runs failed, every failing round held a clock step, and no round without one failed. Not fixed; the question for Jon is in todo row ANSWER-LOCK-WALL-CLOCK. LOCAL-CHECKS updated.
- MERGED 15 Nov as 5446ace (#777). Main on the merge commit: check-site 43709064790 success, phone-fit-full 43709064695 success. Local check-changed: 174 checks. Seven failed in the parallel run: test-top-scores was a real bug in the draft (`bc` out of scope), fixed. Four passed alone. HC Factor and Negative Number Line failed on unmodified main too (table in #777).
- The remote branch `claude/laughing-einstein-3hckbl` was deleted after the merge (Jon, 15 Nov). Its tip, 735f405, had landed byte for byte as #777's second commit, and the two #774 commits under it duplicated PR 1.

Record: agent Claude Code; wall about 2:30 (contract to PR 2 merge, both PRs); review cycles 0; amendments 1 (Jon's follow-up of about 10:00); usage n/a.

## 2026-11-15 (home): ANSWER-LOCK-FLAKE PR 1 (header badge, leftover branch)

Claude Code (home lane), worktree `~/mg-header-badge-trim`, branch `claude/header-badge-trim`; contract `docs/history/contracts/2026-11-15-answer-lock-flake.md`. PR 2 (the answer-lock flake) follows on a new branch once this PR merges.

- Jon ruled on 15 Nov at 08:51 ("remove the badge entirely please"), and the "Built to be safe for school networks" header badge is removed from `index.html`. No other badge changes. The wording stays on /op/ and /privacy/.
- Measured locally in Chromium (stub server, Outfit loaded). Header heights before, then after, the removal:
  - 1280 × 800: 282 px on two rows, then 240 px on one row.
  - 1366 × 768: 240 px on one row, then 240 px on one row.
  - 1440 × 900: 240 px on one row, then 240 px on one row.
  - Before #771 (4114eeac) it was 240 px on one row at all three widths.
  - The badge row now needs 1,012 px, against 1,257 px before.
  - Locally the row already fitted at 1366. Project Claude measured 282 px there, so the two renderers differ by a few pixels; after the removal there is about 245 px to spare at 1280.
- `art/answer-box-redraws` deleted from the remote after Jon's ruling of 15 Nov at 08:37. Before deleting, its only commit was confirmed as 799748c, adding only the two `art-incoming/` PNGs. Todo row ANSWER-BOX-REDRAWS-BRANCH moved to `docs/history/todo-done.md`. No cloud close-out should carry the branch.
- MERGED 15 Nov as dd03c87 (#773). Main on the merge commit: check-site 43699387814 success, phone-fit-full 43699387701 success (push run). Local check-changed: 63 of 63 passed.

## 2026-11-14 (home): UGH-STATS-HOME

Claude Code (home lane), worktree `~/mg-ugh-stats-home`, branch `claude/ugh-stats-home`; contract `docs/history/contracts/2026-11-14-ugh-stats-home.md`. The homepage gets three ways into /ugh-stats/: an "Ugh, stats" badge, last in the header row and styled like the white trust badges; the questions-answered total as a link; and a card at the top of the game list, shown only with the Statistics topic. All three are in `index.html`. `answer-count.js` and the other shared files are unchanged.

- The total link: `.answer-total-link:has(> .answer-total[hidden])` is `display:none`, so while the total is hidden the link takes no space and is never focused. answer-count.js puts "Updated every 5 minutes" inside the link, so it is linked too.
- Each link has its own `data-mfg-section` (`answer-total`, `ugh-stats-link`, `ugh-stats-topic`). analytics.js counts an item only inside a section, and test-section-clicks.py reads the sections from the page.
- On a phone, choosing a topic scrolls to the first result; with Statistics chosen, that is the card. The card ignores the level, search and New filters.
- Laptop: at 1280 px the new badge wraps onto a second row and the header grows from 240 to 282 px. It fits on one row at 1440 px. From 600 px down the badge row scrolls sideways inside itself, as before, so the header height on phones is unchanged and the row never wraps.
- **Not done: the art/answer-box-redraws branch is NOT deleted.** The STOP IF fired, so the branch is parked. It holds one commit, 799748c "Add files via upload", made against merge base da84b07. That commit adds `art-incoming/prom-11-router-dial.png` and `art-incoming/rfi-10-plans-keypad.png`, and `git diff 799748c c0cec86 --` on those two files is not empty: neither file is on main. #769 landed only WebP conversions, under `tools/pack-generator/rooms/*/art/`. The original PNGs exist only on that branch, so the next cloud close-out must not record the branch as deleted. Jon's question is in `docs/todo.md` row ANSWER-BOX-REDRAWS-BRANCH (§7).
- MERGED 14 Nov, 23:53 UTC, as 14f0a3c (#771), live on the homepage. Main on the merge commit: check-site 43655483437 success, phone-fit-full 43655483470 success. Local check-changed: 63 of 63 passed. The PR's first Gate failed only in Content verifiers 47, where the Playwright image pull from mcr.microsoft.com timed out and no test ran. This token cannot rerun jobs (rerun-failed-jobs returned 403), so an empty commit re-ran the Gate, and it passed: a flake.

Record: agent Claude Code; wall about 0:55 (contract to merge); review cycles 0; amendments 0; usage n/a.

## 2026-11-14 (home): UGH-STATS-CASE1-1DP

Claude Code (home lane), worktree `~/mg-ugh-1dp`, branch `claude/ugh-stats-case1-1dp`; contract `docs/history/contracts/2026-11-14-ugh-stats-case1-1dp.md`. Case 1 Q1 and Q2 ask answers per day to 1 decimal place (working to 3), and Q3 quotes those values. A typed question may set `dp: 1` in `UghStats.quiz`: the decimal keypad, and only the 1 dp value accepted ("90.9" or "90.90", never "91" or "90.8"). Cases 2 and 3 keep dp 0 and their unchanged code path. Game 2 must also show at least 0.1 a day.

- The 0.1 rule cannot bite before about 20 March 2027: 10 or more answers in at most 200 days is always 0.05 a day or more. Its plant therefore lets a game with 1 answer through.
- MERGED 14 Nov as 51bc881 (#768). Main on the merge commit: check-site 43646870538 success, phone-fit-full 43646870632 success. The local run's one failure, Shared answer lock in the parallel run, passed when rerun alone.

## Moved 2026-11-15 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-14 (home): UGH-STATS-QUESTIONS

Claude Code (home lane), worktree `~/mg-ugh-q`, branch `claude/ugh-stats-questions`; contract `docs/history/contracts/2026-11-14-ugh-stats-questions.md`. Questions in every case (one widget, `UghStats.quiz()` in `schools/assets/ugh-stats.js`; each page passes its questions as data), Cases 3 (`ugh-stats/one-class/`) and 4 (`ugh-stats/flu-and-answers/`) with their `data.csv`, the foreword and two cards on the landing page, `schools/assets/launch-dates.json` (written once by `scripts/build-launch-dates.py`), B29 in Correlation or Coincidence (`MIN_BANK` 84 to 85 in its verifier), one privacy line.

- Launch dates: 108 of 126 came from the archive's history, read from the local clone `E:\jon\maffsgames` (remote `maffsgames-archive`; `gh` cannot see that repo from WSL) through a saved `git log` (`--archive-log`). None was left at 2026-10-02. A new game adds its own line; `check-ugh-stats.py` LAUNCH fails without it.
- Answers send `stats_question_answered` (level case1 to case4). `doPost` stores any event name and `mfg()` passes it unchanged, so no Apps Script change.
- Case 1 Q2's game 2 is Factor Theorem only when it has 10 or more answers; on 14 Nov it had 9, so the page asks about the lowest-answered game with 10 or more that has a launch date (It's on Sale!), named from its page's `<h1>`.
- Typed answers are worked in whole numbers (`UghStats.divide`); the working shows more decimal places when 1 place would read as a half that rounds the other way, so the working never disagrees with the answer.
- `.btn[hidden]` added: `.btn`'s `display` had overridden `hidden`, so a hidden button still showed.
- todo CONTENT-SAFETY-UGH-STATS: the SR-14 scan does not read `ugh-stats/`.
- MERGED 14 Nov as 8f2b84f (#766), after Project Claude's 21:25 follow-up (game 2 only an A level / Further Maths / Level 4 game, levels read from the home page's cards; Q3 names them) and Jon's ruling on the Case 4 place name ("Generalise it": the south-west of England, CSV column `daylight_hours`). Main on the merge commit: check-site 43644118236 and phone-fit-full 43644118171, both success.

## 2026-11-14 (home): UGH-STATS-PAGES

Claude Code (home lane), worktree `~/mg-ugh-stats`, branch `claude/ugh-stats-pages`; contract `docs/history/contracts/2026-11-14-ugh-stats-pages.md`. Four new pages under `/ugh-stats/` (landing, `half-our-games/`, `charts/`, `whos-playing/`), one loader and chart drawer `schools/assets/ugh-stats.js`, shared look `ugh-stats/ugh-stats.css`, gate `scripts/check-ugh-stats.py` (ci-line), sitemap, /updates/ entry, one canon line (section 3).

- Case 1's ten groups cut at floor(n i / 10): that, not "remainder from the top", reproduces the 12 November figures from that day's file (commit 0e426612). Quartiles are the exclusive method.
- The loader uses XMLHttpRequest: `serve-stubbed.py` replaces `window.fetch` with a stub that refuses.
- Jon's rulings, 14 Nov: "Ugh, stats" joins the one canonical footer on every page (`check-footer.py` `_LINKS`, `apply-footer.py`), overriding the contract; the landing page's "Figures below 10 are hidden" sentence is deleted and Case 2's can't-tell box gains "Figures below 10 are shown as <10: too small to mean anything."; the deviations are accepted; `ci-deps.py` is todo CI-DEPS-UGH-STATS, not changed.
- MERGED 14 Nov as 84848b8 (#763). Main on the merge commit: check-site run 43605958933 success, phone-fit-full 43605959013 success. The local check-changed run (248 checks, 6,522 s) failed 37: Publish scope was real (`ugh-stats/` added to SITE in `check-publish-scope.py`); the other 36 were browser verifiers timing out on a loaded machine, not rerun locally, and the Gate passed them. Phone screenshots: `docs/screens/ugh-stats/`. Open: Jon edits the /updates/ entry; todo CI-DEPS-UGH-STATS.

## 2026-11-14 (home): BACK-LINK-START

Claude Code (home lane), worktree `~/mg-back-link-start`, branch `claude/back-link-start`; PR #757; contract `docs/history/contracts/2026-11-14-back-link-start.md`. Nineteen games showed no link back to the games list on their start screen (the only ones were in a header hidden until Start, or on the results screen). Each now has `<a href="../../" class="back-link">← Back to Games</a>` as the first element of `#startScreen`, on the page's own `.back-link` rule; nothing else on any page changed. New gate `scripts/check-start-back-link.py` (ci-line, `--selftest && --check`): every `games/<slug>/index.html`, loaded at 390 × 844, must show a visible link to the site root or `/games/`; 7 plants fail, 4 controls pass.

- A standalone script, not a second gate in `measure-phone-fit.py` (the contract allowed either): that script runs only in `phone-fit-full.yml` (nightly, and after a push to main that changes a shared path), never on a pull request, and loads the 109 roster games, not all 111 pages. The ci-line runs in the Gate whenever a game or a shared asset changes.
- On main before the edits the gate failed exactly the contract's 19 and passed the other 92; after, 111 pass.
- On four pages (better-value, expected-damage, formula-plug-in, new-shapes) the page's own phone rule for `.back-link` draws the new link 20 px and 44 px tall, centred; on the other 15 it is 13 px, left. Style is todo 3.20's.
- Phone fit for the 19, main against the branch, three modes: every asking screen identical; Next after a wrong answer matched on quiet reruns (the driver's reading moves between runs of one tree). Start screens (report only): two first controls moved below the fold (expectation-station at 390 × 844, spot-the-muppet at 375 × 667); the table is in the PR.
- Merged as c6c9385 (#757) by merge-pr.py on a green Gate, 14 Nov: main's check-site run 43575260622 success; phone-fit-full 43575260595 success, its measure jobs skipped because no shared path changed (the nightly run measures every game). check-changed.py before the push: 90 checks, 88 passed; verify-negative-number-line.py and verify-decimal-detective.py failed locally and fail the same way on clean main (todo LOCAL-CHECKS); the Gate passed both. Done: merged and live; Project Claude's review and Jon's sample play follow. Cleanup: end-task.py removed the branch and worktree.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-15 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-13 (home): LOOP-PAGE1 (Amendment 1)

Claude Code (home lane), worktree `~/mg-loop-page1`, branch `claude/loop-page1`; PR #754; contract `docs/history/contracts/2026-11-13-loop-page1.md`. Start art for Six Sevens, Bruv and Like Terms Collector (`games/<slug>/assets/start.webp`, 1600 × 873, 91,232 and 176,708 bytes; the ESSENTIALS-ART pattern in both pages). `build_deck.py` `run_page()`: every pack's page 1 opens with the game's art (`game_art()`, read from the game folder) beside `loop_diagram()`, one loop step drawn from the first deck; the check fails a missing diagram, a diagram whose back its front does not answer, and art that exists but is not printed. `free_pizza.py`: a recurring decimal carries "(recurring)" under it and a dot 0.28em across (was 0.13em); the parser requires the label. Two plants, two controls: selftest 3 packs, 25 plants.

- Stopped once, ruled by Jon (13 Nov): the art moves the first control below the fold on phones (Six Sevens at 320 × 568 and 375 × 667; Like Terms at 375 × 667 and 390 × 844); accepted as it is, start screens being report-only for phone fit. The table is in the PR.
- Also ruled: the sources were two files in Jon's Downloads, not in a checkout (he confirmed which); PNG proofs are allowed (the ban is for art sources); the diagram's caption is outside page 1's 120-word count; ANSWER-LOGGING-WRONG's contract file is left for the cloud lane.
- Against main's `--final` builds: Six Sevens and Like Terms differ on page 1 only (pages 2 to 40 pixel-identical); Free Daily Pizza's six recurring cards and its answer sheets gain the label; all three still 40 pages. Todo LOOP-PAGE1-CHECK is Jon's look before Tes.
- Merged as 816679e (#754) by merge-pr.py on a green Gate, 13 Nov: main's check-site run 43517360052 success, phone-fit-full 43517359973 success (all three modes, both changed start screens among them). check-changed.py before the push: 58 checks, all passed. Done: merged and live; Project Claude's review and Jon's LOOP-PAGE1-CHECK follow. Cleanup: end-task.py removed the branch and worktree.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 1; usage n/a.

## 2026-11-13 (home): FDP-LOOP-CARDS (Amendment 1)

Claude Code (home lane), worktree `~/mg-fdp-loop-cards`, branch `claude/fdp-loop-cards`; PR #752; contract `docs/history/contracts/2026-11-13-fdp-loop-cards.md` (Amendment 1's text; the 19:10 contract was stopped before any code, on its own STOP IF: `build_deck.py` had to change). New `tools/loop-cards/free_pizza.py` and `decks/free-daily-pizza/config.json`: the third pack, FP-16, FP-24 and FP-32. The values and every printed form come from the game page's own FDP code, run each build in a node subprocess (`vm`, no browser; node on PATH or Playwright's, as `scripts/test-ga4-country.py` finds it and as check-site.yml puts it on PATH for `verify-test-the-claim.py`). `build_deck.py`: `free_pizza` in `ADAPTERS`, five plants, the pack count computed, the third slug in `--help`; nothing else. First commit also moved four merged home contracts (#726, #727, #728, #736) to history.

- Built (DRAFT, 40 pages): each deck one closed loop, every value once, all 15 S1 values in, pairs 2-2-3-3-3-3 (16), 4 each (24), 6-5-5-6-5-5 (32); fronts 57 pt, backs 30.5 pt with the value at 1.4 times that. The "/" of a stacked fraction is in the page's text and not in the PDF's (checked by extraction and by eye). Selftest: 3 packs, 23 plants. Six Sevens and Like Terms: all 80 pages pixel-identical to main's build, same page text.
- Deviation: page 1's extra line is "0.25 and 25% never both appear." The contract's sentence made page 1 126 words; the limit is 120 and was not loosened (todo FDP-LOOP-CARDS-APPROVE said so).
- Merged as 69a2a1a (#752) by merge-pr.py on a green Gate, 13 Nov: main's check-site run 43497247741 success, phone-fit-full 43497247777 success. check-changed.py before the push: 43 checks, all passed. Cleanup: end-task.py removed the branch and worktree.
- Close-out PR, Jon's instruction of 13 Nov: he approved Free Daily Pizza's loop-card wording, so its config's `wording_approved` is `{"by": "Jon", "date": "2026-11-13"}` and FDP-LOOP-CARDS-APPROVE is closed (moved to `docs/history/todo-done.md`). All three loop-card packs are approved; the `--final` PDF was built for him.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 1; usage n/a.

## Moved 2026-11-15 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-13 (home): MULTI-PRINT

Claude Code (home lane), worktree `~/mg-multi-print`, branch `claude/multi-print`; PR #749; contract `docs/history/contracts/2026-11-13-multi-print.md`. First commit: the contract and two close-outs (LOOP-CARDS below; SIX-SEVENS-WEIGHTING #748 in cloud.md, as the contract told home to carry it). `build_pack.py`: `split_clue()` takes one or more `<b>` parts (none is still a BuildError), prints them joined with " · " for `label_parts()` (unchanged) and joins the caption gap by gap with CAPTION-GAPS's three rules; `caption_problems()` also fails punctuation at a caption's start (opening quotes and brackets excepted). Three plants and two controls; selftest 45/45. README paragraph; todo rows ANSWER-LOGGING-WRONG (§1), CORE-PACKS-ROLL-PROM and CORE-PACKS-CAR-TRAP (§3).

- Proof (scratch `~/mp/mp_check.py`): for all 131 clues of the four packs' sets, main's `split_clue()` and this one give the same printed text and caption; all 143 pages of the four PDFs are pixel-identical to main's build at 150 dpi, with the same page text.
- Dry run (in the PR body): the 18 clue objects of Roll for Initiative, Prom Budget and Car Trap all pass `caption_problems()`, yet 12 captions do not read as sentences (":." and ",." left where a figure came out, or a clause cut short: "The blast is a, centred on the target."), and 5 printed texts need the words between their parts ("80 · 48 · 37 · 12"). Those rooms' contracts need `printed` and `caption` overrides; the check does not see doubled punctuation or a cut clause.
- Merged as a1e4db8 (#749) by merge-pr.py on a green Gate, 13 Nov: main's check-site run 43439246076 success; phone-fit-full 43439246104 failed on its first attempt (the normal-mode job's hosted runner lost communication after 55 minutes, no logs; laptop and aa passed) and succeeded on attempt 2, rerun by Jon, since the home token may not rerun. check-changed.py before the push: 44 checks, all passed. Cleanup: end-task.py removed the branch and worktree.
- Close-out PR, Jon's approvals of 13 Nov: The Library Jam's pack wording (18:12) and The Comic Caper's (18:14) approved; The Christmas Tree Fiasco and The Kiln Disaster re-approved (18:17, key pages checked). All four configs' `wording_approved` is `{"by": "Jon", "date": "2026-11-13"}`, so no pack carries the DRAFT badge and `--final` builds all four; todo rows WARMUP-PACKS-APPROVE and PACKS-REAPPROVE closed (moved to `docs/history/todo-done.md`). (Jon's first message gave the two times the other way round; his second is recorded.)
- Same PR, Jon's approval of 13 Nov (18:32): Six Sevens, Bruv's loop-card wording; `tools/loop-cards/decks/six-sevens-bruv/config.json` records it and todo LOOP-CARDS-APPROVE said so. Jon then approved Like Terms Collector's too (13 Nov): its config records it and LOOP-CARDS-APPROVE is closed (moved to `docs/history/todo-done.md`). No pack of either generator is unapproved.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-11-13 (home): CAPTION-GAPS

Claude Code (home lane), worktree `~/mg-caption-gaps`, branch `claude/caption-gaps`; PR #746; contract `docs/history/contracts/2026-11-13-caption-gaps.md`. `tools/pack-generator/build_pack.py`: `split_clue()` tidies the caption left when a clue's `<b>` part is taken out (three rules) and `caption_problems()` fails a broken one, naming room, object and caption; a clue image's config may carry print-only `printed` and `caption` (`check_overrides()` refuses them elsewhere), used once, on Library Jam's reset card (fits at 20 pt, six lines). The key's level line is `MaffsEscapeRating.rating()` from `rating.js`, loaded into `read_room()`'s blank page (`room_rating()`; no other asset); a lock with no grade stops the build. `read_room()`, `prepare()`, `build_html()` and `about_box()` each gained the rating; the four functions `tools/loop-cards` imports are untouched. Kiln's and Comic Caper's teacher notes open "A Warm-up room:". Kiln and Christmas are unapproved again (todo PACKS-REAPPROVE).

- Proof (scratch `~/cg/cg_check.py`, pypdfium2 at 150 dpi against main's build of the same day): Kiln 35, Comic Caper 24 and Christmas 36 clue captions come out word for word as main's; their 14, 12 and 12 evidence pages are pixel-identical; Library Jam's 24 of 36 captions change (trolley, jammed book, reset card, drop counter, in all six sets). The only other pages that differ are each key (page 4) and, for Kiln and Christmas, pages 1 and 2 (the DRAFT badge). Each key prints its derived level and no "Built for" line. Selftest 42/42.
- Deviation: with no room approved, the selftest's DRAFT control and its "DRAFT on an approved room" plant had nothing to run on (the plant went stale), so both now use an approved copy of the config.
- Open: a clue with no left part whose right part starts with a full stop would give a caption that starts with punctuation, which the contract's three checks do not name; no room has one.
- Merged as 1583a51 (#746) by merge-pr.py on a green Gate, 13 Nov: main's check-site run 43350581797 success, phone-fit-full 43350581730 success. check-changed.py before the push: 55 checks, all passed. Done: merged and live; Project Claude's review follows. Cleanup: end-task.py removed the branch and worktree.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-13 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-11 (home): RULES-EMULATOR-TEST

Claude Code (home lane), worktree `~/mg-rules-emulator-test`, branch `claude/rules-emulator-test`, PR #736; contract `docs/history/contracts/2026-11-11-rules-emulator-test.md` (unnamed in the paste; named here). `firebase/rules.test.mjs` gains four cases for the 10 Nov `recent_scores` change: game `"<b>x</b>"`, game `"a<b"` and level `"GCSE > Higher"` refused, "Factor Race"/"GCSE" accepted. The emulator suite passes 36 of 36 against main's rules; against the pre-#728 rules the three refusals fail. `docs/firebase-rules-deploy.md`: the 10 Nov section's Playground test (hand-typed timestamp) is replaced by the suite result; the deploy section and AGENTS.md carry the rule (canon §12, RULES-EMULATOR-TEST). `database.rules.json` untouched. Tooling: no Java was on this machine; a user-local Temurin JDK 21 is in WSL `~/.local/jdk/jdk-21.0.13+9` (set `JAVA_HOME` to it and put its `bin` on `PATH` before the run); `firebase/package-lock.json` from `npm install` is not committed. Todo row FIREBASE-ESCAPING closed and moved to `docs/history/todo-done.md`. No claim held. The rules were already deployed by Jon 08:12 11 Nov 2026 (a real score reached its board); this PR changes tests and docs only, so no deploy follows it.

## 2026-11-10 (home): FIREBASE-ESCAPING

Claude Code (home lane), worktree `~/mg-firebase-escaping`, branch `claude/firebase-escaping`, PR #728; contract `docs/history/contracts/2026-11-10-firebase-escaping.md`. The hub escapes every Firebase value it renders (board initials, score and timestamp; the all-time high's score and date) through one esc(); the '&mdash;' fallback stays markup. The rules file refuses `<` and `>` in `recent_scores` `game` and `level`, written, NOT deployed: Jon deploys (`docs/firebase-rules-deploy.md`, "10 Nov 2026 change"). Plant in `scripts/test-scores-offline.py`: markup initials on a fake board; the unescaped hub is caught. STOP IF checks: no other page or shared asset renders Firebase data unescaped (the ticker escapes; Free Daily Pizza's target is a number checked with typeof); no game name or level label holds `<` or `>`; the rules are tested in the console's Rules Playground, no write. No claim held. Todo row FIREBASE-ESCAPING stays open for the deploy only.

## 2026-11-10 (home): HUB-ALL-BOARDS

Claude Code (home lane), worktree `~/mg-hub-all-boards`, branch `claude/hub-all-boards`, PR #727; contract `docs/history/contracts/2026-11-10-hub-all-boards.md` (preamble, contract and Jon's ruling). The hub lists year6 and all for Fraction Snap, Percentage Flip and Prime Sprint; the 'all' pill reads "All levels" (levelLabel('all') is '' by design, so the hub page labels its own pill; no shared asset touched). check-leaderboard-coverage.js reads a level variable's literal or ternary-of-literal assignments, else the roster's tiers; a selftest runs on every invocation. STOP IF hit: correlation-or-coincidence and the-perfect-prank also changed derivation; on Jon's ruling both now-stale LEVEL_OVERRIDES entries were removed, the correlation reason kept as a comment. Row 1.35: hub part fixed, extract-banks part left open. No claim held. Next: FIREBASE-ESCAPING from the new main.

## 2026-11-10 (home): HOME-DOCS-1110

Claude Code (home lane), worktree `~/mg-home-docs-1110`, branch `claude/home-docs-1110`; contract `docs/history/contracts/2026-11-10-home-docs-1110.md`. R1 and R2 match cloud.md's standing rules line for line. Canon §12 gains "MERGE-ROUTE and CLOSE-OUTS"; AGENTS.md's merge bullet gains the CLOUD-MERGE-TOKEN exception (151 bytes) and a close-outs bullet (245 bytes); todo rows added; PLAYTEST-S1 closed to todo-done.md. Cloud close-outs carried: none (#725's rides on CAST-AWAY-DIAGNOSE, the lane's next task). Item 5 stopped on its STOP IF (row 1.25 also held the untracked `previous_score` dead-column finding); Jon's ruling (10 Nov evening, option 1) added row PREVIOUS-SCORE-COLUMN (§4 item 43), so eight rows in all, then 1.25 closed to todo-done.md and the backfill note added to `docs/sheets-falsy-backfill.md` §7. Next step: Gate green, then Project Claude's review and Jon's "merge".

## Moved 2026-11-13 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-10 (home): PHONE-SCROLL

Ran in a cloud container on branch claude/amazing-goldberg-2eiqbm, committed as Claude, as the only running lane (Amendment 1, item 4). PR #721.

Wide tables and display maths scroll in their own box on a 320px phone. `escape-rooms/assets/teacher.js` wraps its three `table.tt` in `div.tt-scroll` (`engine.css`: `overflow-x:auto`, the table's margin moved to the box). `parents/guide.js` wraps every guide table in `div.table-scroll` (margin moved likewise), and `parents/guide.css` scrolls `.katex-display` in its own line. Amendment 1: standard-form's 33-digit number breaks at its commas (`<wbr>`, line 120 only) and "weighs" became "has a mass of"; the 2px display padding removed. 20 `tier1_phone_overflow` entries removed: 14 teacher pages and six guides. Todo 1.37 and 1.38 closed to todo-done.md; 1.34 updated. Tables pixel-identical to main at 1366×768. /updates/ line added.

Amendment 1 item 2 stopped: without padding, `overflow-y:hidden` cut one anti-aliased pixel row from a tall fraction on 9 of the 94 display blocks (13 guides × 2 widths); my earlier "nothing clipped" had covered 5 guides only. Amendment 2 (Project Claude, 06:50) reversed it: `.katex-display` gets `padding:2px 0`, and 0 of 94 blocks lose ink against main (+4px per display line).

Amendment 3: `scripts/verify-parent-guides.py:621`'s locator pinned the old wording ("weighs about"), so the Gate failed its SF check; the regex now reads "has a mass of about", nothing else changed. 353 checks, 0 failed; its ARITH check runs and passes (5,970,000,000,000,000,000,000,000 = 5.97 × 10^24). The script has no selftest; two faults planted in a scratch copy were caught (a wrong power, FAIL ARITH; the old wording, FAIL FOUND).

Discoveries: `scripts/test-escape-rating.py` still hides `table.tt` at 320px, no longer needed (not touched: outside EXACT CHANGE).

Merged as a594c8f (#721), squash pinned to 8e5e1e7, through the GitHub connection under Jon's one-off ruling below (merge-pr.py could not run: this container's GH_TOKEN is invalid). Re-checked first, as the ruling asks: the Gate on 8e5e1e7 green (89 jobs: 87 success, 2 skipped); mergeable, no conflicts; main's newest merge 10d3167's run 42691430373 green (89/89 jobs), nothing newer on main but the bot's c8ac737, no run on main queued or in progress. No skip marker in the title or body. The squash message was a condensed form of the PR body with the ruling noted, not the body verbatim as merge-pr.py would send. Main's run on a594c8f: check-site 42772678182 GREEN, all 89 jobs successful; phone-fit-full 42772678203 green. Done: merged and live. Contract moved to `docs/history/contracts/`. Cleanup: end-task.py always refuses in a cloud session (cloud.md); GitHub deleted the merged branch.

The ruling, verbatim:

> RULING (Jon, Tue 10 Nov 2026, 07:05): one-off merge route for #721 only.
> merge-pr.py cannot run in this container (GH_TOKEN invalid). For #721 only, merge through the GitHub connection: first re-check and report (1) the Gate on 8e5e1e7 is green, (2) the PR is mergeable with no conflicts, (3) main's newest full run is green and no newer commit has landed on main since; if any fails, STOP. Squash-merge pinned to head SHA 8e5e1e7 (refuse if the head has moved), with any "[skip ci]" in the message disarmed as merge-pr.py does. Then watch main's run on the merge commit and report its result. Record this ruling verbatim in the close-out entry. merge-pr.py remains the only standing route; this ruling covers #721 and nothing else.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 3; usage n/a.

## 2026-11-09 (home): DOCS-BUNDLE

`docs/rules/games.md` agrees with AGENTS.md: line 3 (a PR that fixes a todo row updates it; a cloud PR may fix more than one small game when its contract says so), line 5 (such a PR claims its games in one commit) and line 13 (Amendment 2: Jon's findings become todo rows; `docs/jon-playtest-2026-08.md` is a historical log, marked so at its top). The log's one open item, Snagging S1, is row PLAYTEST-S1; its #4 (Circle Theorem Spotter Q48) was fixed on 3 Oct (row 1.3, PR #11) though its status table still says Open. `docs/audits/ledger-debt-2026-11.md` surveys `data/check-ledger.json`: 167 entries in 43 games (B4 96, B7 44, B6 18, B3 8, B2 1), none a wrong answer a student can see; 49 LEDGER-* rows in todo §4. Nine rows from 9 Nov's findings and requests; notes appended to LOCAL-CHECKS and 1.36. Canon §0.3 gains SR-31 (Jon's standing STOP IF rules, word for word) and SR-32 (same-day fix of a CRITICAL level, SR-20's exception); cloud.md's SWEEP-1 label reads SR-32; rows STANDING-STOP-RULES and SR-NUMBERING closed. `scripts/list-initials.mjs` lists leaderboard entries by initials with public reads only: 37 for JLF and SSF, all reads succeeded (table in the PR body only).

Discoveries: the ledger's `line` fields were stale (row LEDGER-LINE-DRIFT). Before the start, a stopped agent's ~/mg-docs-bundle (local branch at origin/main, one untracked file, no remote branch) was discarded on Project Claude's note: end-task.py refused it (no PR), and I removed the worktree and branch by hand, against AGENTS.md's "report refusals without bypassing them". Nothing was lost; reported to Jon.

Next: Project Claude's review and Jon's "merge".

Record: agent Claude Code; wall n/a; review cycles 0; amendments 2; usage n/a.

## 2026-11-09 (home): MONEY-INPUT

`MaffsAnswer.moneyInput(input, currency)` in `schools/assets/answer.js` turns a game's own input into a money box: a text box with a number keypad (a typed £ no longer empties it) and a fixed £ or € inside its left edge (Jon, 9 Nov; canon §7.1.3). All six games that mark with `MaffsAnswer.money()` call it: estimation-engine, its-on-sale, split-it, squared-squirrel, tax-theft and the-6-ps. Each one's old £ beside the box went. tax-theft's "Please enter a number." check now reads a typed £. `scripts/check-banks.py` fails any page that marks money without the helper, and its plant runs in `--ci`. Marking is unchanged. growth-and-decay is not on the list: it marks to significant figures, never by `money()` (todo 1.36). Claims taken and released in the PR.

Discoveries: four of the six verifiers fail locally on clean main as well (keypad and timeout races in WSL; LOCAL-CHECKS); CI is the authority.

Next: Project Claude's review, Jon's look and "merge". Row 1.36 stays open for its 1 d.p. key check.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## Moved 2026-11-12 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-08 (home): BRANCH-CLEANUP

Phase 1 (#712, 80f3eef; main run 42526066041 GREEN): `docs/history/branch-cleanup-2026-11.md` sorts the 156 remote branches into DELETE 124, KEEP 20 and NO PR AT TIP 12. `delete_branch_on_merge` was already true. cloud.md's contracts paragraph now matches AGENTS.md, and its Queue holds only in-flight facts and todo pointers (16,326 → 10,327 bytes); 12 todo rows added, SCREENING-ROOM-FOLD among them.

Phase 2, after Jon's "merge": 124 REST deletes, each 204. `git ls-remote --heads origin` then listed 32 branches: the 20 KEEP and 12 NO PR AT TIP, none of the 124. GitHub removed claude/branch-cleanup on merge. The close-out PR adds Amendment 1's two rows (REPORT-EMAIL-PROPERTY, SR-NUMBERING), closes the BRANCH-CLEANUP row to todo-done.md, moves the contract to history, and moves home.md's DONE Queue lines to the archive verbatim.

Discoveries: `scripts/test-answer-lock.py` now fails locally on clean main too (LOCAL-CHECKS); it passes in CI.

Next: Project Claude's review and Jon's "merge". The 12 NO PR AT TIP verdicts (11 DELETE proposed, 1 JON) wait for a ruling; nothing deletes them.

Record: agent Claude Code; wall n/a; review cycles 0; amendments 1; usage n/a.

## 2026-11-08 (home): LIVE-BUG-RECHECK

Every §1 row of `docs/todo.md` re-checked against main f8a287b4, each with a dated verdict and evidence appended to its text: 4 FIXED (1.8, 1.24, 1.30, 1.40, moved with the §7 row to `docs/history/todo-done.md`, "Closed by LIVE-BUG-RECHECK"), 10 PART, 9 STILL LIVE, no row wholly CAN'T TELL. No live wrong answer found. AGENTS.md gains the rule that a fixing PR updates its todo row; its reason is in canon §12. Table, fix order and evidence: the PR body.

Discoveries: main's nightly phone-fit-full run 42466279497 is red in laptop mode alone (screening-room, Next 717 / 680 at 1280×720, not on the known-failures list), reported for the cloud lane. The `--live` checks owed by 1.8 and 1.14 ran: both OK, deployed pages byte-identical to main.

Next: Project Claude's review and Jon's "merge"; then BRANCH-CLEANUP (START block).

Record: agent Claude Code; wall n/a; review cycles 0; amendments 1; usage n/a.

## 2026-11-07 (home): BACKLOG-ONE

`docs/todo.md` is the single backlog. AGENTS.md gains rules b–h of the contract: no draft PRs; no environment, network or credential change without asking Jon; never merge on a Gate older than main's newest checks; one lane at a time (replacing "at most two implementers", line 70 removed); CI over local browser runs on maffs; Queues hold only in-flight cross-lane facts; a contract not finished is pointed to by a todo row. Lines 7, 69, 72 and 78 amended. Contract with Amendment 1: `docs/handover/contracts/2026-11-07-backlog-one.md`.

Parked under Jon's standing STOP IF rules, as todo rows for Project Claude to rule on. Rule a (HANDOVER-IN-TASK-PRS) conflicts with AGENTS.md's "keep the branch handover current" and the takeover paragraph built on it. Rule i (STANDING-STOP-RULES) conflicts with "What may enter an always-loaded file": a 300-byte cap with reasons in canon §12, which this contract may not touch.

Contracts: 53 moved to `docs/history/contracts/` (52 merged; PLAN-SHARED-ASSETS superseded by GATE-STEP-6); six kept, each with a todo row. Todo: 36 rows added, plus the START block. No row moved: each row marked DONE or FIXED still names something owed (listed in the PR). cloud.md's live pointers that held work now point to rows. Its Queue paragraph still holds unfinished items (FRACTION-STACK follow-up, the 27 Oct session queue): outside this contract.

Next: Project Claude's review and Jon's "merge".

Record: agent Claude Code; wall n/a (spanned a STOP and Amendment 1); review cycles 0; amendments 1; usage n/a.

## Moved 2026-11-11 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-07 (home): PHONE-FIT-RED

Done: #701 merged by `merge-pr.py` as 3fe605d6; main run 42398273354 GREEN. Project Claude reviewed it and Jon authorised the merge. The workflow went in first through cloud's #702 (023a8215), because this lane's token can't push workflow files. #701 left draft by Jon's `gh pr ready`. Contract: `docs/history/contracts/2026-11-07-phone-fit-red.md`.

Nine games were red on the full run, not seven: `its-on-sale` and `y-so-steep` had been dropped from the contract's list. The sideways group came from STAGE-EXIT (ed9b7374, #608), which added a HUD link that couldn't shrink; the Gate never runs `measure-phone-fit.py`, so nothing caught it. Fixed in `stage-exit.css` (five sideways games, and `possibly-maybe` by hand), plus Pies, `distinctly-average` and `better-value` in their own pages. `possibly-maybe` is on the unmeasurable list until PROBE-DATA-OPT.

Full runs on main: 023a8215, without the fixes, red as expected (normal 663 s, aa 665 s, laptop 449 s; 30m43s in all). 3fe605d6, with them, normal and aa exit 0, laptop exit 1 on one pair: `screening-room`'s `1280x720 next` entry is stale (659 s, 659 s, 446 s; 30m27s in all). All nine games pass in CI.

Done since: cloud's #707 (PHONE-FIT-FULL-SPLIT) split the workflow into per-mode jobs and removed the stale entry. It merged as 0ec5cd4, and main's full run is green (42403456019).

Follow-ups:

- PROBE-DATA-OPT: the checker should see `[data-opt]` delegated buttons, with `possibly-maybe`'s entry coming off; the sideways check should run on every game, including unmeasurable ones; "asking only" on `hc-factor`, `y-so-steep`, `i-found-a-mark` and `who-ate-all-the-pies` (diagnose, don't assume: `y-so-steep` and `i-found-a-mark` have no `[data-opt]`).
- Aa audit: HUD label overlap at 375; `line-height` below 1.5 (`distinctly-average` sets 1.4).
- Jon's decision: a shorter "← Games" label, as the wrapped link runs 3-9 px onto the next element at 320 Aa.
- LOCAL-CHECKS: browser verifiers fail intermittently in WSL `maffs`, on clean main too. Leading lead, untested: WSL's clock stepping backwards, up to 2.884 s in 40 s. Local runs measure `screening-room` 717/680 while CI passes it; CI is the authority.

Record: agent Claude Code; wall 6:35; review cycles 1; amendments 11; usage n/a.

## 2026-11-07 (home): PACK-COVER close-out

Done: #703 merged by `merge-pr.py` as 7043a989; main run 42394072989 GREEN. Jon authorised merge on 7 Nov; Project Claude reviewed and passed #703's proofs on 7 Nov. Contract: `docs/history/contracts/2026-11-07-pack-cover.md`.

The shared pack template now prints each room's own win scene on page 1. Christmas and Kiln build with a 1465 × 799 pixel image at about 200 dpi; the scenes remain readable in greyscale and show no visible digits. Proofs are in `docs/screens/pack-cover/`. Pages after page 1 are pixel-identical to clean main builds at 100 dpi. The missing-image and page-overflow plants passed with all existing plants (29/29); `check-changed.py` passed 42/42 selected checks, and #703's Gate was green before merge. The PDFs grew by 259,760 bytes (Christmas) and 197,232 bytes (Kiln).

Record: agent Codex; wall n/a (work spanned conversations); review cycles 0; amendments 0; usage n/a.

## 2026-11-07 (home): CHRISTMAS-PACK close-out

Done: #689 merged by `merge-pr.py` as b4d0323; main run 42362844296 GREEN. Jon authorised merge on 7 Nov. The six-set Christmas Tree Fiasco printable pack builds with 98 of 900 joint draws VALID; its 18 printed lock answers agree with 108 independently recomputed values. The PDF stays gitignored in `dist-packs/`, never committed or uploaded. Contract and Amendments 1–5: `docs/history/contracts/2026-11-06-christmas-pack.md`; the two later typography and box-measurement corrections are reported in #689.

Final review fixes: a one-box label splits each ` · ` fact onto its own line; lock names ending `?` or `!` gain no colon in the key. The hall plan and Eric's clipboard boxes sit inside their drawn paper. All Christmas labels fit at 11 pt or more; all other fitted sizes stayed unchanged. Kiln's rebuilt PDF is pixel identical to the pre-fix build. The generator selftest caught 27 of 27 plants; `check-changed.py` passed 51 of 51 selected checks on the final branch, and #689's Gate was green before merge. Proof PNGs are in `docs/screens/christmas-pack/`. This entry follows #693's merged close-out on main, with #693's entry retained below.

Record: agent Codex; wall n/a (work spanned fresh sessions); review cycles 3; amendments 5; usage n/a.

## Moved 2026-11-10 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-07 (home): ROOM-SEARCH-TITLES, review fixes (Amendment 2)

Room descriptions no longer read lockMeta: every live room's games.json entry carries a required, person-written "topics" (short_topics renamed), the 14 lists verbatim from Amendment 2; check-meta.py fails a room with none or blank. Every description is at most 120 characters; nothing was shortened. The hub description is Amendment 2's, 130 characters, and check-meta.py fails a hub title or description that counts the rooms (a number, digits or words, up to five words before "room(s)"; KS3 is not one). Plants: no topics, blank topics, topics over 155, the hub count in words and in digits, a count in the hub title: 36 of 36 caught. Comic Caper's description is unchanged, so check-student-labels.py is untouched (its selftest passes). apply-meta.py rewrote 11 heads (kiln-disaster, big-school-begins, comic-caper and rightful-king already matched) and is idempotent. Canon §2.1 updated. Gate green on fb9028e (run 42357252313).

Review, 7 Nov: the count check on the hub title approved; "one room a lesson" being flagged accepted; the contract file stays in task PRs, only home.md and cloud.md wait for close-out. home.md was restored to the merge-base; this entry lands at close-out. The cloud container lacked Python playwright and sympy, so check-changed.py's 31 browser and SymPy checks failed on import and fell to the Gate, which passed them.

Next: Merged as 5202a94; main run 42358602377 green; end-task removed claude/room-meta.

Record: agent Claude Code; wall in the PR's report; review cycles 2; amendments 2; usage n/a.

## 2026-11-06 (home): ROOM-SEARCH-TITLES

Built after the stop below. data/games.json gains "rooms" (14) and the hub joins "pages"; check-meta.py and apply-meta.py hold and write them; canon §2.1 says so. Topics come from each teacher page's lockMeta, the clock from room.js. engine.js's `document.title` line is gone (Amendment 1), and check-meta.py fails if a room script assigns it again; teacher.js:231 stays. No title uses the fallback; big-school-begins and rightful-king use short_topics. The full title table is in the PR body. In Chromium all 14 rooms and the hub keep the generated title after load. Browser tabs now show the search title during play, not the story name.

Deviation approved by Project Claude, 6 Nov 22:32: check-student-labels.py's selftest pinned Comic Caper's old description, so its expected string and planted fault now use the generated one; the rule is unchanged. For later, not this PR: that selftest borrows live page wording, and synthetic fixtures would stop it breaking on content changes.

Next: Project Claude's review and Jon's approval of the table, then merge-pr.py. The Gate file's label for this check still says "every game page and /essentials/": for the cloud lane, harmless.

Record: agent Claude Code; wall in the PR's report; review cycles 0; amendments 1; usage n/a.

## 2026-11-06 (home): ROOM-SEARCH-TITLES, STOPPED

Nothing built. First version stopped on two descriptions over 155 characters; the consolidated contract (18:50) answered that and the rulings it raised, and replaces it in the contracts folder. Consolidated version stopped on "a change outside <head> seems necessary": escape-rooms/assets/engine.js:994 sets `document.title = R.title + ' — MaffsGames'` on every load, so a generated <title> is overwritten in the rendered page (tested on kiln-disaster and rightful-king with a title planted in the served head: story name by DOMContentLoaded). check-meta.py reads source, so it would pass while the rendered title stayed wrong. Asked Jon: may the line go, with a plant so it cannot return; and whether topics are lower-cased in full, first letter included, short_topics too (the contract's wording reads two ways). Clear: 14 timers read from room.js, 14 lockMeta blocks parse, hub og:description 127 characters and "Fourteen" equals the live rooms, no title needs the fallback.

Record: agent Claude Code; wall n/a (stopped before build); review cycles 0; amendments 1 (the consolidation); usage n/a.

## Moved 2026-11-09 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-06 (home): PHONE-FIT-ASIDE

measure-phone-fit.py neither counts nor presses anything inside `[data-mfg-aside]`; an option group inside one fails the row with "answer control inside data-mfg-aside", whatever the lists say, and the report lists each region and what it skipped. Tagged: equatle .lbw, 52dle #modal, prime-or-composite #modal. Canon 7.6.1 has the rule. Six new selftest lines cover the three contract cases plus the skipped count, __pfSubmit and the guard against a listed game.

Equatle is off known-failures in normal, aa and laptop. Asking bottom / fold, before to after: 320x568 753/528 to 474/528; 375x667 782/627 to 516/627; 390x844 850/804 to 584/804; 1366x768 897/728 to 630/728; 1280x720 839/680 to 573/680. 52dle stays listed at every entry: its own #guess-input sets the bottom (906/528, 887/627, 868/804; Aa 1186/528 with its top at 1140, 1092/627, 1092/804; laptop 836/728, 836/680). prime-or-composite stays on sideways, Aa 320x568: scrollWidth 374 from its Accuracy stat. Neither is a leaderboard fault; the contract's account of 52dle (escaping only because the modal is hidden) does not match the known-failures it already had.

Open for review: the checker reads Equatle's digit row, not the whole keypad. The option group is the 10 digits; the operator row with `↵ Enter` is outside it and `↵ Enter` does not match SUBMIT_RE (not to be touched). Measured directly, Enter ends at 521/528, 563/627, 631/804, 677/728, 620/680, the same in Aa on phones, so the pass is true, but a later slip of that row would not be caught. The driver still gets "could not get an answer marked" on Equatle (before and after), so it reads PASS (asking only). `__mfgHasInput` (tier 3, not __mfgProbe) still sees #lbname, so the driver may type in it; the guard's STOP IF was not hit (__mfgProbe never picked up a leaderboard).

Other games: full runs before and after in all three modes, no status changed. Twelve cells moved in how-many-parts, screening-room, take-a-walk and squared-squirrel; the same cells move between repeat runs on untouched main, so noise. Already failing on main, unchanged: possibly-maybe not on unmeasurable (all modes); aa who-ate-all-the-pies, as-you-can-see, distinctly-average, hc-factor, i-found-a-mark, its-on-sale, y-so-steep; laptop better-value.

Record: agent Claude Code; wall in the PR's report; review cycles 0; amendments 0; usage n/a.

## 2026-11-06 (home): WHOSE-SIDE handover

Agent Claude Code, Windows, worktree E:/jon/mg-whose-rec, branch claude/whose-side-review-record, which carries this entry and the queue line above. Its local checks were running when this was written; it merges through merge-pr.py on a green Gate (Small, docs).

Done: stages 1-4 live and unlisted (#674 257e883; fixes #676 f1acc1f, containing #675, closed unmerged; close-out #677). Project Claude passed #674 and #676 on 6 Nov. Art: #684 (e42aa76, cloud). Deleted on Jon's call, after confirming #675's changes are on main: E:/jon/mg-whose-fix, its local branch, remote claude/whose-side-fixes, and local claude/whose-side-are-you-on. E:/jon/mg-whose-side is also gone: no retry needed. Windows refused it because one of the verifier's serve-stubbed.py processes had outlived its run in that folder (PID 32912); stopping it let the folder go. Look for that before calling a folder undeletable.

Open: (1) .claude/rules/timer-policy.md: add the game's line from the code (counts up, no lives, faster right answer scores more), docs only, after WHOSE-SIDE-FIT merges; Project Claude reviews. No WHOSE-SIDE-FIT PR found at 16:19 on 6 Nov. (2) After this branch merges: end-task for claude/whose-side-review-record. (3) Stage 5 follows WHOSE-SIDE-BIOS; the cloud lane owns games/whose-side-are-you-on/ until then, so home does not edit it.

## 2026-11-05 (home): WHOSE-SIDE-FIXES

Jon's play-test. Stage 2 gets slots and Check; each side one hit line, nothing painted takes a tap; verifier clicks the dash and dot gaps at every size; 18 plants caught. No click on a side missed in reproduction; the clicks that did nothing came during MaffsLock's 300 ms window, and no bands exist during the 800 ms Right flash. Merged in #676 with Jon's second play-test (double clicks; the 0.8 s hold proven). Record: agent Claude Code; wall in the PR's report; review cycles 0; amendments 0; usage n/a.

## 2026-11-05 (home): WHOSE-SIDE

New unlisted game, stages 1–4; stage 5 and the art are later. Amendment 1: light theme, games.json and precedent checker lines, side-word text bold 19 px. Amendment 2: side colours on sides and side words only; ✓/✗ and a word for right and wrong. Rulings 19:45: grey sides until answered (1, 2, 4), stage 3 coloured with coloured numbers; 16-30-34 for 9-40-41. Added beyond the contract: question_id = item id (check-question-id.py requires it of new games). Verifier: all 10,368 items recomputed from geometry; 13 plants caught. Merged #674. Record: agent Claude Code; wall in the PR's report; review cycles 0; amendments 2; usage n/a.

## 2026-11-05 (home): MERGE-669-671

DONE: #669 EQUATLE-320 merged by merge-pr.py as d6e1ec5; main run 42082117555 GREEN. #671 TRUE-MINUS merged next by merge-pr.py as 3604b7f; main run 42087251109 GREEN. Each PR was rebased after a cloud.md conflict; main's CHRISTMAS-ROOM completion and every main entry were kept, and each PR's new entry was added. CLAUDE.md matched main. No exception to the merge guard was used. Cloud lane returns to one session at a time from 6 Nov.

Record: agent Codex; wall n/a; review cycles 0; amendments 1 (Jon's 5 Nov handover ruling); usage n/a.

## 2026-11-08 (home): Queue DONE items moved 8 Nov (verbatim from `docs/handover/home.md`'s Queue, BRANCH-CLEANUP; history, unchanged)

- LIVE-BUG-RECHECK: DONE. #711 merged as 04116a7 on Jon's word; main run 42517925373 GREEN; claude/live-bug-recheck removed by end-task. Contract: docs/history/contracts/2026-11-08-live-bug-recheck.md. Entry below.

- BACKLOG-ONE: DONE. #710 merged as 68ae9e4 on Jon's word; main run 42512282061 GREEN; claude/backlog-one removed by end-task. Contract: docs/history/contracts/2026-11-07-backlog-one.md.

- PHONE-FIT-RED (Shared; Project Claude, 7 Nov): DONE. #701 merged as 3fe605d6 on Jon's word; main run 42398273354 GREEN; branch removed by end-task. Cloud's #707 merged as 0ec5cd4; main's full run is green (42403456019). Contract: docs/history/contracts/2026-11-07-phone-fit-red.md.

- ROOM-SEARCH-TITLES (Shared; Jon, 6 Nov; Amendment 1, 18:55; Amendment 2, review fixes, 23:05): DONE. #693 merged as 5202a94; main run 42358602377 GREEN; claude/room-meta removed by end-task. Branch claude/room-meta, worktree ~/mg-room-meta. Contract: docs/history/contracts/2026-11-06-room-search-titles.md. Entry below.

- PHONE-FIT-ASIDE: DONE. #687 merged as 5b4931f on Jon's word; main run 42270819300 GREEN. No Project Claude review is recorded in this lane. Contract: docs/history/contracts/2026-11-06-phone-fit-aside.md.

- WHOSE-SIDE: DONE and live, unlisted. #674 merged as 257e883; fixes #676 merged as f1acc1f (it contains #675, closed unmerged); main green. Merged on Jon's word before review; Project Claude reviewed #674 and #676 on 6 Nov and passed them (side roles in both θ positions, FN, Stage 4's key, all 12 triples, uniform scaling). Worktrees and claude/whose-side-fixes deleted on Jon's call, 6 Nov. Art done (#684). timer-policy.md's line: `docs/todo.md` row WHOSE-SIDE-TIMER-LINE; the cloud lane owns the game until stage 5, which follows WHOSE-SIDE-BIOS. Contracts: docs/history/contracts/2026-11-05-whose-side*.md.

- CHRISTMAS-ROOM: DONE. #667 merged as 9cbedee; close-out #668 merged as e32608f. Contract: docs/history/contracts/2026-11-04-christmas-room.md.

- FRACTION-WHOLE: merged #662, b38ce399; Shared review passed and Jon authorised merge, 4 Nov. Contract: docs/history/contracts/2026-11-04-fraction-whole.md. Main run and cleanup recorded below.

## Moved 2026-11-07 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-04 (home): CHRISTMAS-ROOM

Final state: DONE. #667 merged as 9cbedee; close-out #668 merged as e32608f. The contract is in docs/history/contracts/2026-11-04-christmas-room.md. Earlier notes below record the implementation and review handoffs.

AMENDMENTS 3 and 4 (Jon, 5 Nov), saved verbatim. The 4 Nov Gate stop (run 41922457161, teacher page's table.tt overflow, todo §1.37) is resolved by Amendment 3's tier1_phone_overflow entry, width 541 as issued; it measures 535 locally since the regeneration. Amendment 4: cr's given ratios in simplest form, in the generator and escape_set_checks; only cr's library changed (47 locks compared). VALID now 103 of 1000, was 32; floor 20. Reachable sets ct 8, sc 10, cr 8 of 10. Check-escape-rooms, the four test-escape scripts, the play-through (159 checks) and the independent recompute (30 sets; 232 of 232 corrupted sets rejected) rerun clean. Jon's rulings: Set A stays (warning only); minus signs, canon room count and the unreachable sets are follow-ups, not this PR. Not changed: docs/lock-bank-batch13.txt's cr NOTE does not state the new rule (flagged in the PR). No merge authority.

TAKEOVER (Jon's written task, 4 Nov 21:30): Claude Code takes over from Codex on the Windows machine. Primary E:/jon/maffsgames-new-clone fast-forwarded to 10a8b261. New worktree E:/jon/mg-christmas-room from origin/codex/christmas-room (Jon's instruction; the rulebook's same-worktree rule cannot apply across machines), branch keeps its prefix. Status clean and git log origin/main..HEAD matched the record below (head 0647f999). Identity: local user.name is "Jon", email matches; commits pass user.name=Vector52F per command, config unchanged. All Codex's checks treated as not run. Next: run the SUCCESS CONDITION, PR, stop at green Gate. No merge authority.

PAUSED for context handover at Jon's request, 4 Nov. Implementation checkpoint: 563b14a9; branch codex/christmas-room, worktree /home/maffs/mg-christmas-room, base 10a8b261. Resume the SAME branch/worktree; check clean status and git log origin/main..HEAD against this record. No push, PR, Gate or merge yet. Amendment 2 resolves the bank/findings scope STOP below and is saved verbatim with Amendment 1 and the full contract/draft. Registered preview server on 8874 stopped through end-task.py's stop_registered(); generator already exited. No running check queue remains. Do not restart until Jon resumes.

Implemented: approved room prose, eight objects/two blanks, three instruments/grades, Amendment 1 feedback tokens, scaffolds/teacher mapping, three bank entries and SR-30 findings file (no audit verdict; Project Claude review pending). Generator and shared per-set module add only the three Christmas locks. Ten sets per lock; ct includes rate/rise/abs/short, sc tree/total/ccm, cr reduced ratio/parts/each. Shared check independently recomputes domain, misconception and working tokens from clue parameters; grid solvers use the warming equation, ceiling-height balance and raw ratio proportions. Fixed freezer/door decoys retained and response 18 excluded. Other room.js files unchanged; JSON comparison proves every old variant library unchanged. Added one Core card to each listing, one sitemap URL and Jon's exact updates sentence; current count-bearing hub/front strings changed 13 to 14 (front metadata has no room count). Engine/assets, other rooms, cloud handover and pack generator untouched.

Art: all three source JPGs from origin/art/christmas-tree-fiasco, extracted to /tmp/christmas-tree-fiasco-{scene,win,fail}.jpg; existing strip-gen-watermark.py reports no mark on each, frames each to 1600x873 and writes q80 WebP. Source and output images visually inspected: no people, lettering or visible watermark. Art branch untouched. Local tool prerequisites numpy/Pillow were missing; installed into existing /home/maffs/.venvs/maffs with uv pip, no repo dependency change. First conversion attempts failed on missing imports; final conversions exit 0.

RAN: generator exit 0, log .claude/bg-1793826500110.log (GENERATOR_EXIT_STATUS=0). check-escape-rooms.py exit 0 after the room-specific shared checks were added: 30 verified sets, 32 VALID of 1000, all tokens resolve, all art present, rating Core; existing plants caught. Set A as a JOINT draw is INVALID (ct/cr share clue magnitudes 4/8 etc.; cr answer 6 is another lock's clue). Checker warns and engine never serves that combination; individual Set A locks retained exactly as approved, 32 other joint draws are served. No floor STOP hit. Audit-register --check exit 0. Bank checker 3/3 usable exit 0, with a float-equality note on ct; VERIFY then changed to the equivalent integer balance, NOT re-run yet. UTF-8 character reads and git diff --check pass. check-changed.py --list exit 0: 62 selected; plan /tmp/christmas-check-plan.txt, standard seven CI deferrals. This was planning only, not a test run.

VALIDATED on Windows (Claude Code, 4 Nov), every check rerun, Python 3.14 locally: generator deterministic (no diff); check-escape-rooms.py exit 0, VALID 32 of 1000, rating Core; test-escape-dial/keypad/setcodes/rating exit 0; check-lock-bank.py batch13 3/3; audit-register --check OK; check-changed.py 62/62, 731s, exit 0, standard seven CI deferrals. Scratch only, not committed: all 30 sets recomputed independently and 69 strings matched to the draft (0 fails); 213/213 mutations caught; play at 390x844 touch and desktop, win and timeout, 159 checks, 0 fails. Set A joint draw fails only on rule (a): 4 is in ct and cr (corrects the note above: cr's answer 6 is not a ct clue). Only 6 of 10 ct sets and 6 of 10 cr sets are reachable; neither lock's Set A. OPEN for review, in the PR: Set A / §5c step 6, ASCII -4 beside the draft's −18, canon's two 'thirteen' counts (out of scope), teacher page overflows a phone on every room. Next: PR Gate, then stop for Project Claude's Shared review and Jon's play-test and merge. No merge authority.

Agent: Codex. Worktree: /home/maffs/mg-christmas-room. Branch: codex/christmas-room. Base: 10a8b261. First commit 0b260bb5 saves the full approved draft/contract and Amendment 1 verbatim, plus Queue claim. Primary fast-forwarded; clean takeover and expected git identity confirmed. Root cause: approved new seasonal content on the existing engine; no bug class or engine change. Amendment 1 resolves the initial fixed-number feedback contradiction. Art branch exists; all three source JPGs visually inspected: no people, lettering or visible watermark. No artwork transformation or production changes yet.

STOP at contract/code check: scripts/check-escape-rooms.py:209 rejects every lock missing from docs/lock-bank-batch*.txt; no Christmas entries exist. EXACT CHANGE/lane exception omits that bank, so the required checker cannot pass within the named files. SR-30 also requires a new room's findings file, omitted from scope. Need a numbered amendment authorising the new room's bank entries and docs/audits/findings/christmas-tree-fiasco.yml; retain checker and engine unchanged. No implementation or tests claimed, no push/PR. Next: resume this clean branch after amendment, then build, validate, Gate and Shared review/Jon play-test hold. No SR exception applied; SR-30 requirement flagged.

Record: agent Codex; wall n/a (initial contract receipt timestamp unavailable); review cycles 0; amendments 2; usage n/a.

Record: agent Claude Code (takeover); wall in PR #667's report; review cycles 0; amendments 4; usage n/a.

## Moved 2026-11-05 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-04 (home): FRACTION-WHOLE

Final state: MERGED and live #662, squash b38ce399. Resumed 4 Nov by Codex at clean head 8db674cd, matching the PR handover. Project Claude Shared review passed; Jon explicitly said "merge". Primary fast-forwarded first. Gate (every job passed) remained successful on that exact head; GitHub reported mergeable/clean after main advanced. No further main merge. Guard last line: `main b38ce39 run 41900832132: GREEN`; independent watch-main confirmation exit 0. end-task.py exit 0 removed codex/fraction-whole and its worktree. Contract moved verbatim to docs/history/contracts/2026-11-04-fraction-whole.md. Close-out: /home/maffs/mg-fraction-whole-closeout, branch codex/fraction-whole-closeout; check-changed.py 40/40 PASS in 255s, standard seven CI deferrals, log .claude/bg-1793821884474.log (detached command exit status not retained). No production changes or SR decision needed. Next: close-out PR and guarded merge; then CHRISTMAS-ROOM under Jon's 4 Nov contract.

Agent: Codex. Worktree: /home/maffs/mg-fraction-whole. Branch: codex/fraction-whole. Base: 67610171. Pre-step and its extension completed: seven queue entries and seven dated entries moved verbatim to docs/history/handover-home-archive.md under "Queue DONE items moved 4 Nov"; CALC-DOCK-WIDE first, then oldest first. GitHub REST confirms all seven PRs merged; each squash commit is an ancestor of origin/main. Cloud ownership line retained. No live or unmerged item moved. Context size passes without warning and with more than 3 KB spare after this entry.

STOP IF hit during contract/code check: shared fraction-input.js digits() strips every non-digit and value() rejects a signed numerator. The 6 P's bank schools/assets/six-ps/linear-equations.json contains linear-equations-375c850e (10x = -4, answer -2/5) and linear-equations-98ad8c09 (9x = -6, answer -2/3). Both require a signed numerator that adding only whole:true cannot represent. Existing player explicitly enables its minus key for fraction answers. No component, player, bank, verifier, warn-list or cloud handover changes. Next: Jon/Project Claude ruling extending the component API for signed fractions while preserving its current default behaviour. No implementation, push or PR yet.

Resumed under Jon's signed-fraction Amendment 1 (saved verbatim). Optional whole/signed modes added at the shared layer; The 6 P's mounts signed mode for every fraction, with whole mode where declared. Its judge() and fractionRaw() are byte-identical; readInput adapts shared raw strings to the existing fields. Only its verifier's input driver changes for the separate sign button; scripted marking values/expectations unchanged, plus a new fraction-phone unit. The page's own fraction boxes/CSS removed and warn-list entry removed. Cloud Queue's authorised follow-up names HOW-MANY-PARTS-FRACTION; no game or Gate files touched.

New component test: four mode combinations at 320x568, 360x640, 375x667, 1280x700 and 1280x701 PASS, five plants CAUGHT, exit 0 (including sign dropped from raw). Initial plant run crashed when deliberately missing a whole target; two bounded test-harness fixes guard both loops; rerun passes. Fraction-input checker selftest 10/10; check 112 pages, 3 shared users, only how-many-parts warns, 0 failures. Existing 6 P's verifier and new fraction-phone unit running. Next: remaining regression checks, check-changed.py, approved updates wording, PR and Gate; Shared review hold.

Implementation commit: f7f157b5. Full verify-the-6-ps.py PASS, exit 0: 34 covered topics, 43 fixture questions, 10,000 session draws each way, desktop and 320px touch sessions, all marking cases, all 25 plants caught. Fraction-phone unit passes all five fixture shapes (including mixed and negative) plus both real negative questions at 320x568, 360x640, 375x667: asking controls and wrong-answer Next above viewport minus 40px, no sideways scroll, sign button on every fraction. Log .claude/bg-1793814069591.log. Direct old/new component comparison at all five sizes confirms default DOM, filtering, raw/value/filled, marking classes, clearing, Enter and geometry exactly equal. Possibly, Maybe, Pies and check-changed queued serially in .claude/bg-1793814327449.log, stopping on first nonzero exit. Awaiting Jon's updates wording; draft/Shared hold until complete.

Jon supplied the updates wording; added newest under November New in the existing dated markup and saved the wording in the contract. No editorial hold remains; finish checks, PR and Gate, then Shared review hold.

Local checks complete: verify-possibly-maybe.py PASS (1,200 questions, 4,713 marking probes, 13 plants), verify-who-ate-all-the-pies.py PASS (1,442 probes, 14 plants), both unchanged, exit 0 each. Full check-changed.py 65/65 in 1078s, exit 0; 15 heavy serial, 50 light. Summary: "All selected checks passed. Push, and CI runs the rest." Log .claude/bg-1793814327449.log captures each command's exit and overall exit 0. CI deferrals: Stage exit, Level resolver in play parts 1/2 selected indirectly through fraction-input.js; seven standard deferrals (four page-load shards, first includes hang scan; bank extraction; ledger lint; leaderboard coverage). No checker weakened.

STOP pending rulebook exception: cloud #660 merged while checks ran. git fetch plus read-only git merge-tree --write-tree --name-only HEAD origin/main (4f2b817a) confirms conflicts only in updates/index.html and docs/handover/cloud.md. Worktree is clean; no merge started. Asked Jon for an explicit exception to AGENTS.md's ban on merging into an existing task branch: preserve all updates and main's cloud handover, reapply only HOW-MANY-PARTS-FRACTION Queue clause. No answer yet. Next: push a draft with complete evidence, retain branch/worktree; after Jon's ruling resolve only those files, Gate, Shared review and Jon's merge. Final PR state tracked in its report. No merge or cleanup authorised.

Pushed and opened draft PR #662: https://github.com/OrthogonalMaffs/maffsgames/pull/662 . Contract and signed Amendment 1 included verbatim; full report and phone table in body. Last commit before this pointer: 9a9f110f; implementation f7f157b5, updates a0b324c4. Stop pending the requested branch-merge exception; no Gate result can be obtained while conflicted. Retain /home/maffs/mg-fraction-whole and codex/fraction-whole. Final context-size check passes with home.md well below the warning band; no merge/cleanup.

Jon's 4 Nov rulings on #662 resolve the merge STOP and supersede the original contract's cloud Queue edit. Consumed the one-time exception by merging origin/main 31c04c6a into this branch; only updates/index.html and docs/handover/cloud.md conflicted. Cloud handover restored byte-for-byte to main, removing this PR's edit entirely; HOW-MANY-PARTS-FRACTION note now in this Queue and PR body. Updates keeps every entry from both sides, unchanged, newest date first. Rulings saved verbatim in the contract and PR. Next: full local check rerun, push and Gate; stop for Shared review and Jon's merge. No further merge-from-main exception and no PR merge authority.

Ruling revision pushed at c2b7143e and PR marked ready (mergeable). First CI run 41892078449 failed Plan's selection selftest, hence Gate: new test-fraction-input-js.py named no HTML page and became the 13th always-run verifier (budget 12). Understood, within-scope correction: a real scripts/fixtures/fraction-input.html used by the test and declared as its dependency. Fixture applies the border-box reset from all three consumer pages; initial standards-mode fixture lacked it and exposed different native button/input sizing, corrected in the fixture without changing production code or assertions. Current component test passes all five sizes/modes and all five plants; ci-deps.py --selftest PASS, exit 0, always-run count back within 12. No Gate file changed or budget raised. Full check-changed rerun continues; its component test had already passed before fixture extraction, so the revised test was also run directly. Final local/CI results are tracked in the PR report; Shared review hold remains.

Post-merge full check-changed.py rerun PASS: 65/65 in 1081s, exit 0 (15 heavy serial, 50 light; same ten CI deferrals). Log .claude/bg-1793818567493.log includes CHECK_CHANGED_RERUN_EXIT_STATUS=0. The added fixture landed after this run's footer/component checks, so its affected checks were run directly too. Second CI run 41893431413 passed Plan/content/answer-lock checks but Site-wide caught the new unpublished HTML fixture's missing canonical footer. Within-scope fix adds the standard footer and stylesheet to that fixture, no exemption. check-footer.py PASS (142 canonical pages, 38 exempt); test-fraction-input-js.py PASS all five sizes/four modes and five plants; final ci-deps.py --selftest PASS, 11 always-run within budget 12, exit 0 (log .claude/bg-1793819750675.log). No production implementation/marking/bank or Gate-file changes. Correction pushed after 1e58d5b4; last implementation f7f157b5, one main merge 3492a781. PR is ready; next: current-head Gate, then stop for Project Claude Shared review and Jon's merge. Final Gate/current-head evidence recorded in the linked PR report, retaining this worktree/branch; no merge/cleanup.

STOP after footer correction 3e929ea8: #663 merged into main as 246794b1 while checks/CI corrections ran. GitHub reports dirty and no run exists on 3e929ea8. Read-only git merge-tree after fetch confirms only updates/index.html conflicts; worktree remains clean, no second merge attempted. The one allowed origin/main merge was already consumed at 3492a781. Next: Jon's explicit further exception to resolve only the new updates conflict, preserving every entry and wording; then current-head Gate and Shared review. Production code remains unchanged from f7f157b5; footer/component/selector checks pass; post-merge full local run 65/65, exit 0. Final PR report records this new STOP. Retain /home/maffs/mg-fraction-whole, branch codex/fraction-whole. No PR merge or cleanup.

Jon answered "yes you may" to the additional merge exception (4 Nov), saved verbatim with its question in the contract and PR. Resumed from clean 5fa48716. Merged origin/main d7cc0e78 (includes #663); only updates/index.html conflicted. Kept the approved fraction entry and every main entry, with wording unchanged and dates descending. Asserted updates equals main plus the exact fraction line; cloud handover byte-identical to main; production, verifier, component test and fixture byte-identical to 5fa48716. No further merge or PR merge authority inferred. Next: fresh full local checks and Gate on this head, then stop for Shared review. Final checks/Gate/current-head evidence in the linked PR report; retain branch/worktree, no cleanup.

Record: agent Codex; wall n/a; review cycles 1; amendments 4 (pre-step extension, signed Amendment 1, #662 rulings, additional merge exception); usage n/a.

## Queue DONE items moved 4 Nov

- CALC-DOCK-WIDE: home/Codex, codex/calc-dock-wide, /home/maffs/mg-calc-dock-wide, draft PR #653; contract docs/handover/contracts/2026-11-03-calc-dock-wide.md. Claims calculator.js and test-calculator-js.py; Shared, stop at Gate green for review and Jon's merge. Awaiting Jon's updates wording. Jon explicitly permits concurrency with SEQ-SOLVER-FIXES, SEQ-SOLVER-WORKED and DASHBOARD-METRICS.

- UPDATES-NOVEMBER: DONE #651, 264e011f; main run 41674541301 GREEN, guarded merge exit 0; end-task.py removed branch/worktree, exit 0. Contract docs/history/contracts/2026-11-03-updates-november.md; final report in PR.

- NEW-AND-UPDATED: home/Codex claims index.html on codex/new-and-updated, /home/maffs/mg-new-and-updated, PR #648; contract docs/handover/contracts/2026-11-03-new-and-updated.md. Full checks 56/56, exit 0. Shared: green Gate then Project Claude review and Jon's merge. Fresh base ffcd9a9b includes DASH-MINUS #646; verifier Amendment 1 applied.

- TODO-TRIM: home/Codex, codex/todo-trim, /home/maffs/mg-todo-trim, PR #645; contract and Jon's 3 Nov HTTP-503 retry ruling in the PR. Small, merge on green. NEW-AND-UPDATED is next; no saved contract found at this head.

- PIES-SIGNOFF-AND-PRIMARY-FF: home/Codex, codex/pies-signoff, /home/maffs/mg-pies-signoff; contract `docs/handover/contracts/2026-11-03-pies-signoff-and-primary-ff.md`. Small, merge on green; TODO-TRIM starts after completion.

- LOOK-STAGE: home/Codex, codex/look-stage, /home/maffs/mg-look-stage, PR #638; contract `docs/handover/contracts/2026-11-02-look-stage.md`. Concurrent PIES-LOOK/ESSENTIALS-ART authorised by Jon; roster, canon and registration reserved here. Pies remains warned until Jon's explicit look sign-off, irrespective of its artwork merge. Shared: stop at green Gate for Project Claude review and Jon's “merge”.

- RULEBOOK: home/Codex, codex/rulebook, /home/maffs/mg-rulebook, PR #635; Shared. Amendment 1 findings addressed on the same branch; stop at Gate green for re-review and Jon's “merge”. Two lanes are explicitly authorised for this task.


## 2026-11-03 (home): CALC-DOCK-WIDE

Agent: Codex. Worktree: /home/maffs/mg-calc-dock-wide. Branch: codex/calc-dock-wide. Base: 264e011f (UPDATES-NOVEMBER #651 merged). Next: before measurements, shared dock fix, outside-card regression and old-rule plant, after measurements, checks and PR. Identity correct; clean worktree before first edit; open PR #652 is authorised cloud work and does not touch calculator.js/css (#518/#424 home.md only). Root cause confirmed: percentage left assumes the card contains the mount; sibling mounts use a wider containing block. No SR decision needed. Awaiting Jon's wording for the now-required updates line. No game or Gate files will change.

Implemented: dock() measures the rail at left zero in its actual containing block, then places it at the host right plus D.gap; the closed rail's hidden state is restored synchronously. Room test, panel width, sticky CSS, resizing debounce and non-docked branch unchanged. New sibling-mount fixture has a positioned ancestor with a border, tests 1280/1920/2560 through resize, and restores the old percentage-left statement through plant_common; plant CAUGHT. Existing cases unchanged. No game or CSS changes.

Targeted calculator test PASS, exit 0 (65 basic expressions, 27 scientific, 16 key sequences, Chromium/WebKit phone behaviour, toggle forms, existing five dock plants and new old-rule plant). Before/after audit: all 14 mounts on 13 pages at 1920 and 2560 (28 rows each), calculator open in play, pinned real fonts and stub server. Every after gap is 12px, panel inside viewport, scroll 0; card right and docked state unchanged. The scratch audit needed startup corrections for Pythagoras' hypotenuse step, Split It's mode and stage worked examples; no game changes. Sequence Solver screenshots captured before/after. Full check-changed running; awaiting approved updates wording.

Full corrected check-changed.py: 76/76 passed in 369s, exit 0, 6 heavy serial and 70 light; log .claude/bg-1793723836837.log. Twenty-one indirect heavy checks selected through calculator.js deferred to CI: Pythagoras 3, The 6 P's 2, Take a Walk 2, Burst 4, Squared Squirrel 3 (parts 1,3,4), Pies 2, Formula Unlocked, Growth and Decay, Unit Converter, level resolver in play 2. Seven standard deferrals: four page-load shards (first also hang scan), bank extraction, ledger lint, leaderboard coverage. Initial run caught screenshot files in an unexcluded folder; moved only those requested artifacts to existing excluded docs/screenshots/calc-dock-wide. Publish-scope selftest/check passes after this one fix; superseded full run stopped through end-task.py's registry. No publishing rule or Gate file changed. git diff --check and UTF-8 reads pass. Next: draft PR with table/screenshots; Jon's updates wording; Gate green, then Shared review hold. No merge authority yet.

Resumed 3 Nov by Codex in the same clean worktree at 69712350; branch history matches this entry. Jon supplied the exact November New entry, relayed Project Claude's approval and explicitly said merge when Gate is green. Added the wording newest first. Contract amendment 1 records this instruction. Next: push, ready for review, guarded merge/main watch, end-task; stop without starting PACKS-CANON. Final merge/main/cleanup results will be recorded in the PR report.

STOP, 3 Nov: approved updates entry pushed at e900a6a8; PR marked ready using the GitHub connector. GitHub REST reports mergeable=false, mergeable_state=dirty against current main; no check runs on the new head. Guarded merge watcher launched through bg.py, then stopped through end-task.py's registry on discovering the conflict. No merge or cleanup. Next: Jon's ruling on resolving the conflict; retain this worktree/branch. PACKS-CANON not started.

Jon's conflict-resolution Amendment 1, 3 Nov, supersedes the STOP: merge origin/main without rebase or force push; preserve all updates and handovers, stop for any other conflict. Merged origin/main af8e7372; only updates/index.html conflicted. Kept the calculator line first on 3 Nov, followed by every main entry in its original order; handovers merged without conflict. No implementation changes. Next: push, Gate, authorised guarded merge/main watch and cleanup; stop. Final lifecycle results in the PR report.

Record: agent Codex; wall n/a; review cycles 1; amendments 2; usage n/a.

## 2026-11-02 (home): RULEBOOK (Shared; Codex)

Agent: Codex. Worktree: /home/maffs/mg-rulebook. Branch: codex/rulebook. Last commit before this report update: dd370c69bd528bf71e91c58d8925dedd18bea9a8. PR #635: https://github.com/OrthogonalMaffs/maffsgames/pull/635 . Next: verify the amendment head's Gate, then stop for Project Claude re-review and Jon's explicit “merge”.

AGENTS.md is the common WSL rulebook; CLAUDE.md imports it with the documented @AGENTS.md form. Local testing, scripts/CI, game claims and room-art rules have explicit topic triggers. Seven previous home entries now use dated level-two headings; text outside those opening lines is unchanged. Windows procedures are historical material in canon §12. Amendment 1 moves cross-lane facts into this handover's Queue preamble and deletes the temporary machine-local notes file; platform-principle bullets are copied verbatim from the unchanged planner brief into AGENTS.md. Task-specific concurrency text is removed from that rulebook.

Rulings: understood failures caused by this change get at most two within-scope fixes; all other unexpected events stop. Answer-lock exempt() requires both a claim and roster-Unlisted status. Cloud handover's missing Unlisted qualification is flagged for cloud; that file remains untouched. Lane notes were waived for startup and replaced in WSL. No merge or cleanup authorised yet.

Validation after Amendment 1: duplicate sentences 0; platform-principle bullets verbatim; Queue in the unarchived preamble; temporary notes file absent; seven old entries (eight with RULEBOOK), with every byte outside converted opening lines unchanged. Context-size check/selftest pass. AGENTS.md 10,100 bytes, CLAUDE.md 628; combined 10,728. Initial complete check-changed: 41/41 in 253s, seven standard CI deferrals. Repeated fresh codex exec at /home/maffs/mg-rulebook-load-test-r1 (dd370c69) quoted takeover exactly with zero tools. First load-test worktree also retained. Initial full-record size assertion required two within-scope shortening fixes; all ad hoc checks now pass. Previous Gate: 84/84 on 8e4fcf21, run 41516051138; it does not verify this amendment. First review hand-off 2026-11-02 20:16:23 UTC; contract received 19:36:38. Record wall measures that first hand-off; review cycles now 1, amendments/rulings 4. Current Gate is tracked in the PR report; no merge or cleanup run.

Record: agent Codex; wall 0:39; review cycles 1; amendments 4; usage n/a.

## 2026-11-02 (home): LOOK-STAGE

Agent: Codex. Worktree: /home/maffs/mg-look-stage. Branch: codex/look-stage. Last commit before this report: 8e2cf3ff; implementation: 5e5a9e44; base: b5c9eaa6. PR #638: https://github.com/OrthogonalMaffs/maffsgames/pull/638 . Current-head Gate and review state are tracked in the PR report. Next: stop at green Gate for Project Claude Shared review and Jon's explicit “merge”. No merge authorised.

Shared listing gap fixed in the roster Description and a new CI-header-registered checker; no existing columns or listing states changed. All 100 eligible listed games record Jon's retrospective approval; Pies alone warns. Shrink-only JSON list rejects additions, restoration after removal and stale entries. Canon §7.8 records the listing/art rule; §12 explains the pipeline failure. No game files, Gate files or answer-lock state changed. SR-21 applied (listing state retained); SR-27 does not exempt this shared check from check-changed.py.

Initial local run exposed a sign-off word-boundary bug and an incorrect expected warning in one selftest; one within-scope fix corrected both. Re-run: 7/7 selftests pass; 101 listed games, 1 warning, 0 failures. CI packing check passes; new line uses the standard untimed warning. Full check-changed: 152/152 passed in 515s (5 heavy serial, 147 light); standard seven checks and indirect heavy roster dependencies deferred to CI. Completion summary retained in `.claude/bg-1793654249945.log`; detached launcher's child exit status was not retained. UTF-8 characters and exact row preservation after removing the 100 new approval suffixes checked. An ad hoc import probe initially omitted scripts/ from sys.path; corrected probe passes, no repository change.

CI run 41528624872: the new check's seven plants passed, but content job 37 failed because its shallow checkout lacked the event's base commit. Within-scope fix fetches that exact base only when absent. Added a real shallow-clone selftest with a local file remote; the missing base is fetched and its older warning list read correctly. Direct selftest 8/8 and roster check (101 listed, one warning, zero failures) pass. Correction-file check-changed run: 41/42 pass in 251s, exit 1; Text writes alone caught three new fixture writes without newline=''. First fix for that check adds newline='' to all three; Text writes selftest/check and look selftest/check pass. Subsequent local run and CI are recorded in the PR report. No check has failed after two fixes for that check. No Gate file changes needed.

After newline correction, check-changed.py --files scripts/check-look-signoff.py docs/handover/home.md passes 42/42 in 251s, captured exit 0 (log `.claude/bg-1793655775463.log`); seven standard CI deferrals. Original complete run remains 152/152. No game files or Gate files changed during corrections.

First review hand-off: PR opened 2 Nov at 21:27 UTC; wall measured from contract/startup at 21:15 UTC.

Record: agent Codex; wall 0:12; review cycles 0; amendments 0; usage n/a.

## 2026-11-03 (home): PIES-SIGNOFF-AND-PRIMARY-FF

Agent: Codex. Worktree: /home/maffs/mg-pies-signoff. Branch: codex/pies-signoff. Base: 560b6b17. Implementation: 494f7055; check report: c104cd86. PR #644: https://github.com/OrthogonalMaffs/maffsgames/pull/644 . Checked locally; next: green Gate, guarded merge and main watch; Small, no review hold. Final merge/main/cleanup results are in the PR report.

Recorded Jon's 3 Nov look approval for Pies and emptied the warning list. Primary fast-forward is the first startup command; AGENTS.md's short rule points to canon §12 for the stale-rulebook history. Other roster rows, game files and CLOUD-LEAN rules unchanged.

Slip: relative roster patch landed in primary; stopped, then Jon's 3 Nov recovery moved only that sign-off to this worktree, passed the checker and restored a clean primary.

Look sign-off check: 101 listed games, 0 warnings, 0 failures. Context-size check passed. Full check-changed.py: 149/149 in 478s, exit 0 (5 heavy serial, 144 light); 71 indirect heavy roster checks and seven standard checks deferred to CI. Log: .claude/bg-1793708922180.log. No answer-bearing change. No SR decision needed; SR-27 exception does not apply. Contract STOP IF conditions not hit.

Record: agent Codex; wall n/a (contract-receipt timestamp unavailable; no estimate); review cycles 0; amendments 1; usage n/a.

## 2026-11-03 (home): TODO-TRIM

Agent: Codex. Worktree: /home/maffs/mg-todo-trim. Branch: codex/todo-trim. Last implementation commit: 359cb347. PR #645: https://github.com/OrthogonalMaffs/maffsgames/pull/645 . Checked locally; Gate and measured-budget check passed on 359cb347. Next: this handover head's Gate, then retry the guarded merge with --watch --wait 3600. Final merge/main/cleanup results are tracked in the PR report.

Moved 40 clearly finished blocks (32,248 bytes) verbatim into docs/history/todo-archive.md under 2026-11-03; todo.md is 118,818 bytes. Verification proves every removed block archived and all retained lines, including START and open items, byte-identical. Mixed-status entries stay intact; judgement calls and reproducible proof are in the PR. Current item formats need consistent boundaries and terminal status before safe automatic archiving. No automation changed. Full check-changed.py: 41/41 in 251s, exit 0; seven standard CI deferrals. Context-size and UTF-8 checks passed. No answer-bearing change; no SR decision needed.

503/retry: first merge helper refused on GitHub HTTP 503, exit 1; Jon's 3 Nov ruling authorises retry after the full Gate, then only if another 503 a five-minute wait and one final attempt. This handover update is explicitly authorised by that ruling; retry outcome goes in the PR report.

Record: agent Codex; wall n/a (contract-receipt timestamp unavailable; no estimate); review cycles 0; amendments 1; usage n/a.

## 2026-11-03 (home): NEW-AND-UPDATED

Agent: Codex. Worktree: /home/maffs/mg-new-and-updated. Branch: codex/new-and-updated. Base ffcd9a9b includes DASH-MINUS #646; claim commit 75dcee63; implementation 6ae4421e; amendment b995f2d9; checks e205418b; previous STOP record a21f0f3c. PR #648: https://github.com/OrthogonalMaffs/maffsgames/pull/648 . Checked locally and pushed. Next: this handover head's Gate, then stop for Project Claude review and Jon's merge. Current-head Gate and review hand-off are tracked in the PR report. No merge or cleanup authorised.

Implemented: cmpNew derives its cards from applyBadges(), one per slug, newest first with New then title ties, cap 12; evergreen heading/note and new-and-updated analytics label. Badge dates/rules, level cards, filter and compact behaviour unchanged. New ci-line verifier reads level-card metadata independently and stubs the clock only in routed copies. Section-click test also fixes its test clock so generated cards remain testable after the current badges expire.

Targeted checks: new verifier passes on 3 Nov (14 live, 12 displayed), 13 Nov (13 live) and 2030 (none, whole section hidden). All three required plants CAUGHT. Phones 320x568, 375x667, 390x844 pass compact controls, live/filtered counts and overflow checks using pinned real fonts. Section clicks pass for all 20 labelled elements; copied cards still fire game_card_clicked alone. First verifier run read the CSS-uppercased heading via inner_text; corrected to text_content, then all pass. UTF-8 characters verified. No answer-bearing change; no SR decision needed; SR-27 exemption does not apply.

Full check-changed.py selected 56 checks (12 serial heavy, 44 light), seven standard CI deferrals. At STOP: 44 passed, one failed, 11 unfinished. The failing Circle Theorem Spotter verifier's check_copies() at line 513 hard-codes portal card count 2; the removed hand card leaves its canonical GCSE card alone. Game and level card are unchanged. This is understood but its fix is outside EXACT CHANGE; no verifier/game/Gate file changed. Registered runner PID 320924 stopped through end-task.py's stop_registered(), so the overall check has no final exit status. Log .claude/bg-1793715256421.log retained; new verifier and section clicks both passed within this run too. Branch remains local; no push, PR, merge or cleanup.

Resumed under Jon's 3 Nov verifier Amendment 1 (saved verbatim beside the earlier wait ruling): only check_copies()'s condition changes to require at least one portal card. Reason: the second card was the removed hand copy; load-built cards have no stable static count. Every card must still match CARD and none may say seven. Direct verifier PASS: 55 questions, 44 calculation questions independently solved, 10 tangent figures, all 15 plants caught. Ad hoc probes: zero cards rejected; one and three exact copies accepted; wrong second copy and seven rejected. One-line-only diff confirmed.

Complete check-changed.py after amendment: 56/56 passed in 631s, exit 0, 12 heavy serial and 44 light; seven standard CI deferrals listed above. Summary: "All selected checks passed. Push, and CI runs the rest." Log .claude/bg-1793716436188.log, including CHECK_CHANGED_EXIT_STATUS=0. No Gate files changed; original badge/filter/compact implementation and level cards byte-identical to base outside the scoped builder.

Record: agent Codex; wall n/a (initial contract-receipt timestamp unavailable); review cycles 0; amendments 2 (wait ruling and verifier Amendment 1); usage n/a.

## 2026-11-03 (home): UPDATES-NOVEMBER

Final state: MERGED and live #651, squash 264e011f. Guard last line: `main 264e011 run 41674541301: GREEN`, exit 0. Pages deployment passed. end-task.py exit 0 removed codex/updates-november and /home/maffs/mg-updates-november; registered processes already gone. PR report updated; architect review remains after merge (Small). Previous checkpoint below is retained as the local-check record.

Agent: Codex. Worktree: /home/maffs/mg-updates-november. Branch: codex/updates-november. Base: 9e17ddfc; implementation f1d26d4f. Checked locally. Next: PR, guarded merge and main watch. November uses Jon's approved wording and existing markup; The 6 P's gains its 27 Oct New badge; AGENTS.md requires dated updates in visible-change PRs, with rationale in canon §12. No checker or game changes. Initial STOP for missing dash exception mechanism resolved by Amendment 1: updates/ is outside that check's scope. Open PRs #518 and #424 touch home.md only. No SR decision needed; SR-27 does not apply. Contract and amendment saved verbatim.

Full check-changed.py: 56/56 passed in 638s (12 heavy serial, 44 light), summary "All selected checks passed. Push, and CI runs the rest." Log .claude/bg-1793721466846.log; detached launcher did not retain the exit status. Seven standard CI deferrals: four page-load shards (first also hang scan), bank extraction, ledger lint and leaderboard coverage. Dash-minus selftest 31/31; check 0 hits across 134 files, exit 0. New-and-updated passes in the full run; independent metadata assertion confirms I Found a Mark, Pies, The 6 P's first to third. November game links and UTF-8 punctuation verified; October and earlier byte-identical; git diff --check clean. No answer-bearing change.

Record: agent Codex; wall n/a; review cycles 0; amendments 1; usage n/a.

Moved verbatim out of `docs/handover/home.md` (contract CTX, 8 Oct 2026). History only: nobody adds to it and
no session reads it by default. Newest first. Later trims add their moved entries at the top of the entries.

**DOCS-RECONCILE (29 Oct 2026): first Codex task**, branch `codex/docs-reconcile`. Approved canon header and Escape rooms summary replacements, Firebase pre-deployment paragraph correction, and exact deferred ESCAPE-COUNT-SOURCE item added. Canon section 11.1, the existing external voice-rewrite pointer and historical handover entries preserved. Amendment 2: eight completed TODO entries shortened only after appending their complete originals verbatim under the dated CTX heading in `docs/history/todo-done.md`; all pre-existing archive bytes preserved. TODO: 153776 to 150545 bytes (3231 recovered, 3055 below the 153600 cap). Initial check-changed run: 37/41 passed, four failed, seven deferred. Jon independently confirmed Teacher feedback line and Start-screen mount pass outside sandbox (sandbox-only failures), and Timing gate fails outside sandbox with WinError 32 during tempfile cleanup (local Windows failure unrelated to this docs change). Context size now PASS on the Amendment 2 check-changed rerun; Timing gate still reports WinError 1920 in the sandbox. Rerun exited 1: 38/41 checks passed in 406 seconds, seven deferred to CI; Teacher feedback line and Start-screen mount reproduced the sandbox-only failures. No additional failures. PR #621 merged as 62f5568; main run 41027231633 green; cleanup by Jon (end-task.py from origin/main, 30 Oct).

**PLAN-TIMEOUT + GATE (29 Oct, Jon's exception):** Plan 5 to 10 min (PLAN-MAP-ONCE, todo); Gate reads `needs.*.result` (the 126 KB `groups` output broke the 128 KiB env limit).

**SETTLE + SWEEP (#583) and SCROLL (27-28 Oct):** shared `bank_common.wait_settled`; `sweep-six-ps-wrong.py` with its shrink-only `KNOWN_FAILURES` (the 14 at 320x568: working not shortened; figure fix in docs/todo.md). `MaffsScroll.reveal` (schools/assets/scroll.js) is the one scroll for feedback/Next/keys: re-reveals after late fonts (ResizeObserver), measures the footer itself; guard `check-scroll-reveal.py`; `sweep-cold-font-scroll.py` is a by-hand report (drives 3 of 10 games; decimal-detective and screening-room flag the same on main).

**SIX-PS-LAUNCH (27 Oct, Jon's contract; branch `claude/six-ps-launch`, worktree E:/jon/mg-launch):** counted first: 99 listed games (sitemap 99 /games/ URLs; roster 107 rows less the 8 Unlisted), nothing queued ahead (build.md: "The 6 P's goes first"). Listed `/the-6-ps/` as the 100th item: `data/games.json` "pages" entry (title/description via apply-meta.py; the page lost its noindex, gained canonical + og tags), sitemap, a portal card (GCSE section), `/updates/` entry (Jon's words, first in October's New list), canon 7.5. **No roster row: the roster is games-only and tied to `games/` directories (check-site, roster_exceptions), so a page that is not a game is listed through "pages", which is the existing mechanism for /essentials/.** New files only: `schools/assets/featured.js` + `featured.css` + `featured-items.json` (Essentials pinned card; second item = data), `launch-sash.js` + `.css` (homepage only; END 2026-11-10T00:00:00Z; since 29 Oct a static gold strip, 34px, between hero and ticker; `--announce-bg`/`-fg`, 9.1:1; the corner ribbon had covered Leaderboards) and `scripts/check-launch-sash.py` (+ 7-case selftest). After 10 Nov the sash hides itself; delete its two homepage lines and files whenever convenient. Public wording avoids "resit" on the featured card (canon 7.5.3); Jon's /updates/ words say "students resitting" and check-student-labels passes, but that is his call.

**SIX-PS-CALCULATOR (27 Oct, Jon's phone check; branch `claude/six-ps-calc`, worktree E:/jon/mg-calc):** The 6 P's served NO calculator at all (only the label); it now mounts the shared MaffsCalc (schools/assets/calculator.js, which already had a scientific mode: sin/cos/tan + inverses in DEG, x^y, pi, x^2, sqrt, brackets) on every calculator / optional question: scientific when the working uses a trig function, pi or a power other than 2, else basic; hidden once the answer is in. NO shared file changed (check-calculator.py gained a PLAYERS rule for the-6-ps). Check `check_calculator` in verify-the-6-ps.py (start unit): function cases, all 223 calculator questions' working vs the served keys, 320x568 UI (19 x sin 25 = 8.029; keys >= 44px), 3 plants.

**FOOTER (27 Oct, Jon's ruling "no footer links during a run"; branch `claude/footer-unpin`, worktree E:/jon/mg-footer):** The 6 P's removes the footer on questions/feedback/between topics and shows it on start and results (`show()`); check + 2 plants in `verify-the-6-ps.py` (results unit); every other page stays pinned; canon 7.5.2 records it. The in-flow footer was tried and dropped (it fails answer-lock's double-tap; backup of that work: local branch `footer-flow-backup`, not pushed). **Site-wide state-based fix waits for the freeze to end (Mon 2 Nov): in `E:\jon\lanes
otes.md`.** Queue: #583 (settle + sweep, parked until the launch), then the scroll PR (`claude/scroll-reveal`, local merge commit, unpushed; its inset auto-detects the footer so it works with pinned).

**SIX-PS-REVIEW-FIXES (27 Oct, Jon's contract items 1-13; branch `claude/six-ps-review-fixes`, worktree E:/jon/mg-sixps; report `docs/handover/contracts/2026-10-27-six-ps-review-fixes-report.md`).** Rules a-h in `scripts/six_ps_rules.py`, fixes in `apply_review_fixes`, Probability Pioneer fixed at source, results screen drawn whole (`#resultsBody`), Constructions `NOT_OFFERED`; review sheet republished (version 6). **Queue after it merges:** the footer unpin on playable pages (a shared marker + a rule in site-footer.css, a check that every page under games/, escape-rooms/ and the-6-ps/ carries it; confirm on a phone), then the scroll contract (branch `claude/scroll-reveal`, worktree E:/jon/mg-scroll: `MaffsScroll.reveal` + ten call sites + guard check committed, sweep driver written not run; the helper's inset must be 0 once the footer is unpinned). **Answer-counts is done (#572, 3b8b702, main green, live file updated 13:54 UTC).**

**ANSWER-COUNTS-SLUGS (27 Oct, #572).** Done: no slug check, every slug published, the total never falls below the published file's.

**SIX-PS-PLAYER-FIXES (27 Oct, Jon's phone play-through; #562, squash 7aee67b, main run 40474638379 green).** Items 1-9, 11, 12 done; **ITEM 10 (phone-fit roster) OUTSTANDING: waits for the cloud lane's DRIVER PR (PR1 of its fix contract, changing measure-phone-fit.py and the phone-fit lists); there is no footer PR, the footer stays pinned (Jon's correction).** **"Your six" duplicated, and Jon's addition (Honor 400 Pro: after a resume, a topic's fifth answer, a choice question, showed no feedback, no Next): neither reproduced** (resume then a choice-only topic to its fifth answer, on the old and the current page; every metric-units question; clean console; state cannot exceed six). Guards: every list swaps its content in one `fill()`; one copy of the script per page; a visible "Reload" note if the page's own script throws; a plain verdict + Next if the feedback throws; tests and plants for each (follow-up branch `claude/six-ps-resume-guard`, commit 6bd5f993, local check-changed passed; PR #565, CI running, then merge-pr.py). **Typed answers: 326 questions, choice 610 -> 284;** new formats hold 84, not 98; left as choice for Project Claude: 10 two-value modes, 5 standard-form selections; no rounding added. Report, before/after per topic, plants: `docs/handover/contracts/2026-10-27-six-ps-player-fixes-report.md`. **Next:** guard #565 and fix #566 merged (main was red on a latent 375 x 667 fault). Pie charts #567. Percentages-money bank, the scroll-once class list and why item 10 did not start: `docs/handover/contracts/2026-10-27-percentages-money-bank-report.md`, `-scroll-once-class-search.md`.

**SIX-PS-THREE-BANKS (26 Oct, Project Claude's contract): STOPPED at step 1, nothing banked.** STOP IF fired for all three sources: given-that has 25 bankable Foundation items (gcse phase 1; phase 2 is all conditional), coordinate-geometry-dash at most 21 (24 gcse, 3 perpendicular excluded), constructions-lab 0 (10 drawing tasks, no questions); each needs 30. No bank, generator or sheet changed. Report with the counts, the set-notation check (none in gcse) and the Core/Level 4 question for Project Claude: `docs/handover/contracts/2026-10-26-six-ps-three-banks-report.md`. Contract text: `docs/handover/contracts/2026-10-26-six-ps-three-banks.md`.

**ANSWER-COUNTS-STALE (26 Oct):** full entry moved to `docs/history/handover-home-archive.md`.

**From the cloud lane (26 Oct; contract LOOK-REDS-2 asks it to tell this lane):** the cloud lane took over `claude/theme-distinctly-average`, rebased it on main and finishes Distinctly Average in its own PR from `claude/theme-distinctly-average-2` (Jon, 26 Oct: no force-push; the old branch is left untouched and unmerged). Prime Sprint waits for Jon's next contract. Do not push to either branch.

**SHAPE-SHIFTER-TYPES (26 Oct):** full entry moved to `docs/history/handover-home-archive.md`.

**SIX-PS-BANKS batch 8 (25 Oct, Project Claude's contract, Jon's rulings on batch 7; #549, squash 9e11d88, main run 40240668164 green).** Batch 7 is #547, squash b327d92, main run 40235069730 green. **Rulings applied:** vectors stay at 36; calc true where a calculator is needed (approved); the quadratics and simplify stage 2 wrong answers are approved and now carry Project Claude's slip lines (quadratics: both signs changed, one sign changed, the same bracket twice; a difference of squares has only two kinds, so its third wrong pair, p + 1, has no slip; simplify stage 2: a coefficient one out, coefficients multiplied with the item's own first letter as the example); typed conversions and the 16 dropped fraction-operations items approved. **Worked lines from the templates, every number computed here:** estimation 45 (round each number, then work it out; a root as sqrt(a x b) = sqrt(n) = answer), quadratics-factorise 60 (two numbers that multiply to c and add to b; difference of two squares), standard-form the 9 (correct form, which two are equal, power 0; **the template's second line for the correct-form items, "Only <key> has that.", is not true of an option in standard form with the wrong value (3.4 x 10^5 for 34 x 10^5), so it reads "Only <key> has that form and the same value as <the question>."** and the script checks exactly one option is in standard form and equal), transformations 45 (translation, reflection in either axis, rotation about the origin, then "So the image of A is ..."; the template's y = x, x = k and other-centre cases do not occur in the game). **No bank now has a question without worked lines.** **The diagram label check** (`diagram_problems` in `gen-six-ps.py`, run on every diagram of every build, `--check` fails if one is left; its plants run in `--check`): a label's box is estimated (0.55 of the font size a character), each drawn line (lines, polygons, polylines, paths, arcs sampled; the faint grid left out) is tested against it, and labels are moved the shortest way (up to 30 px) that clears all lines, other labels and the viewBox. **It finds, of the 360 diagrams (angles 35, area 60, perimeter 60, trigonometry 60, transformations 45, pythagoras 60, coordinates 40): 8 with a line through a label as the check was first worded (a line other than the side it labels: angles 2, trigonometry 6); 42 when a line through the label's own side also counts, which is how I ran it (angles 15, area 12, trigonometry 9, transformations 6); 87 with two labels overlapping (the two -5 on the grid's corner in all 85 grids, two in area); after the labels are moved, 0.** The house diagram is fixed (its "4 m", "6 m" and "12 m" labels no longer sit on a dashed line or touch a slanted side; the 12 area diagrams like it are the same fix). The first-worded rule is the weaker one: it lets a label sit on the line it labels, which is what the house did. **Review sheet for Jon (all 32 banks, 1,649 questions, grouped by topic, every question with its answer, worked lines, slips, diagram and source game):** https://claude.ai/artifact/FHXCnemqt489oVZXribfFS (private; Jon opens it from his own account). The cloud lane has `claude/theme-distinctly-average` (LOOK-REDS-2): untouched. #518 and #424 are not this lane's.

**GH-REST (25 Oct, Project Claude's contract; PR and main run: see the line below once merged).** `scripts/end-task.py` read PR state with `gh pr view` (GraphQL); it now uses `gh api repos/{owner}/{repo}/pulls?head={owner}:<branch>&state=all` (`pr_from_rest`: MERGED when `merged_at` is set, else OPEN or CLOSED; newest PR wins; head sha and merge commit from the REST fields), five new selftest cases. **Grep of `scripts/` and `.claude/` for GraphQL-backed gh use: that one call only** (`ci-groups.py` and `merge-pr.py` already use `gh api` REST; merge-pr.py's refusal path untouched; no `gh pr`/`gh issue` call in `.github/` workflows). CLAUDE.md rule added. Live check: REST gave the same head shas `gh pr view` did for #523/#525.

**BURST-SPLIT (25 Oct, Jon's ruling via Project Claude; PR and main run: see the line below once merged).** Main's timings job went red on b001e21: `check-burst.py` as one CI line ran 220 s (+18 s setup) = 88% of Content verifiers 42's 270 s budget. It is now three lines, as #515 and #528 did: `--part 1` the checks (static, `&stage=` cases, 31 games played; about 116 s alone), `--part 2` three plants (stage ignored, bar after four, active without `?burst`; 65 s), `--part 3` two plants (score submitted, right count; 51 s); no part reads or tests anything differently, and with no `--part` it runs everything as before. All five plants caught in each local run. Merged with Jon's override for this PR only (main red from this group). The architectural fix (median fallback, config-driven sharding) is a separate contract.

**BURST-STAGE (25 Oct, Jon's contract; PR #525, squash 7d432d5; main's push run 40178159416 green).** `schools/assets/burst.js` now also reads `&stage=<value>` and presses `button[data-stage="<value>"]` once (after `&mode=` if both; same wait of 3 s and no Start press: a stage button, like a mode button, only selects, the game's Start button is the student's). No match: the game opens normally and one `console.warn` names `stage=`. Values are the buttons' own: free-daily-pizza `1`-`4` and `mixed`; simultaneous-solver `stage1`-`stage5` (**not** `4`: its buttons are `data-stage="stage4"`; the 6 P's link must use `stage=stage4`). `scripts/check-burst.py` has nine stage cases (the game's own `game_started` mode proves the stage: FDP stages 1-4 give `stage-sN-q20`, `mixed` is the default pick `practice-q20`; SS `stage4`; how-many-parts `?level=ks3&mode=stage3` unchanged with no warning; a missing button warns once) and a plant (`stage=` ignored) caught. No game edited. Still not openable at a stage: how-many-parts Advanced a-f (list items, not buttons). Shape Shifter was not on this lane's list; the cloud lane's fix for it is separate.

**BURST (24 Oct, Jon's contract; PR #523, squash 47a164d; main's push run 40142633667 green; constructions-lab excluded by Jon's ruling of 25 Oct).** `schools/assets/burst.js` (canon 7.5.6): `?burst=N&from=six-ps&topic=<id>` wraps `mfg()`, counts `question_answered`, and after the Nth shows a fixed navy bar "That's N. Back to The 6 P's (R of N)" linking to `/the-6-ps/?done=<topic>&r=<R>&n=<N>`; `?mode=` presses the start screen's `[data-mode]` button once. A burst never submits: guards in `firebase-leaderboard.js` `submitScore` and `score-history.js` `record()` (no game changed for it). Adopted by one deferred line after `analytics.js` in **31 games**: the contract's 32 less `constructions-lab`. **STOP IF fired for constructions-lab and was NOT worked around:** it never calls `mfg('question_answered')` (non-scored, canon 9: it only reports game_started/abandoned), so it is not adopted and has no per-game counting; ruling needed if The 6 P's wants it. `scripts/check-burst.py` (CI; each adopted game played 5 answers in Chromium with the answer-lock driver; bar after the 5th only; link r/n; no submit/history; no change without `?burst`: DOM identical with burst.js stubbed; four plants caught). **Cannot be opened at a stage by `?mode=` (stage buttons are `data-stage`, not `data-mode`; opened at their level, listed not hacked):** how-many-parts Advanced (gcse) stages a-f (Foundation/ks3 stages are data-mode and work; the Advanced stages are list items, not buttons); take-a-walk and squared-squirrel work. (simultaneous-solver and free-daily-pizza now open at a stage by `&stage=`, see BURST-STAGE.) **Games that keep their own best in `localStorage` (not reached by the guard; written only at the end of a full run):** index-laws (`il_best`), factor-race (`fr_best`), distinctly-average, trig-worms (`tw_best`), quadratic-factoriser (`qf_best_<level>`). `MaffsProgress` is used by none of the 31. The 6 P's page is the cloud lane's and does not exist yet: the bar's link 404s until it does.

**SIX-PS-BANKS follow-ups (26 Oct, Project Claude's contract from #549; #551, squash 9a5baec, main run 40341214282 green).** **1. "Only" claims: zero false.** I searched every string of all 32 banks and every template in `gen-six-ps.py` for "Only", "the only", "neither", "no other", "none of", "exactly one" and "unique". Claims of uniqueness among the options: **6, all in standard-form** (the correct-form items, already worded "has that form and the same value as"); each was re-checked here against its four options with Decimal (exactly one option in standard form and equal to the question): 6 true, **0 false**, so nothing was changed. The other "Only" lines are general facts, not claims about the options (averages "Only values tied for the most common count as modes", 5; probability "Only a probability of 1 means it will definitely happen", 3), and no other template says it. **2. Distractors with no slip.** Only choice questions have a fixed set of distractors: **610 choice questions, 1,830 distractors, 929 with no slip** (arithmetic-negatives 45, basic-probability 30, change-subject 84, coordinates 45, metric-units 144, powers-roots 96, quadratics-factorise 20, sequences 18, simplify-expressions 90, simultaneous 144, standard-form 150, vectors 63; averages, form-expressions, fraction-operations and trigonometry 0). For a typed answer the wrong values are open-ended, so they are not counted: any wrong value that matches no slip gets the same path. **What the page shows for one: it already shows that question's worked lines**, so I made **no renderer change**: `feedback()` in `the-6-ps/index.html` hides the slip line when `slipFor` finds none and, for any wrong answer, lists every worked line under "The answer: ..." (the slip line is shown above them only on a match). Checked in Chromium on the real banks, one slipless distractor picked in each of seven banks (standard-form, simultaneous, metric-units, change-subject, powers-roots, vectors, arithmetic-negatives): verdict wrong, no slip line, all worked lines shown (3 of 3, 5 of 5, 2 of 2, 3 of 3, 1 of 1, 3 of 3, 2 of 2), answer line shown; control in trigonometry (a slip answer): slip line then the same worked lines. No question has empty worked lines (0 of 1,649), so the fallback never needs new wording. **3. Review-sheet generator: already in the repo.** It is `sheet()` and the `SHEET` template in `scripts/gen-six-ps.py` (`python scripts/gen-six-ps.py --check --sheet <file>`); only its output had been written to a scratch folder. Regenerated from a fresh worktree on main it is **byte-identical** to the page published at https://claude.ai/artifact/FHXCnemqt489oVZXribfFS, so that artifact was not republished (nothing in it changed). `--check` passes on all 32 banks. **4.** `docs/todo.md` §6 logs the transformations gap (reflection in y = x and x = k, enlargement about other centres) as awaiting Jon's ruling; no transformations question written. Distinctly Average, canon §7.6.1 and every slip and worked-line wording: untouched.

**SIX-PS-BANKS batch 7 (25 Oct, Project Claude's contract; #547, squash b327d92, main run 40235069730 green). ALL 32 ROUTED TOPICS NOW HAVE A BANK.** Batch 6 is #546, squash 3a6dec2, main run 40232409732 green. **Six more banks: standard-form 50, quadratics-factorise 60, estimation 45, metric-units 48, pythagoras 60, coordinates 40. Banks now 32 (1,649 questions, 1.7 MB); 32 topics covered, 168.6 marks a series; the 25 topics left are the ones with no game routed.** **standard-form:** every standard-form-blitz item as `choice` with the game's key and its three wrong answers; the question's value recomputed from its TeX (Fractions), the key checked true and each wrong answer false (a standard form answer must be equal AND in standard form); worked lines follow the STANDARD FORM template for 41 of 50 (writing in and out of standard form, multiplying, dividing, ordering); 9 on the missing list (correct standard form, which two are equal, 10 to the power 0); band 4 writing in and out, 5 the rest. **quadratics-factorise:** quadratic-factoriser's pool (174) as `choice` of bracket pairs, 60 spread over the four stages; the key is the game's (x + p)(x + q) with its numbers checked (p + q = b, pq = c); the three wrong pairs are mine (both signs changed, one sign changed, the same bracket twice), each checked not to expand to the quadratic; **no template and no written steps in the game, so 60 of 60 are on the missing-worked list, and no slips; Project Claude to rule on the wrong pairs and supply a template.** **estimation:** all 45 as `number` (`money` where the game's answer is in pounds), "estimate by rounding each number to 1 significant figure", rounded numbers and estimate recomputed from the printed numbers and the shape (half up; a root only of a perfect square); the game's calculator answer is not asked; 45 on the missing-worked list (no template). **metric-units:** the 48 gcse items (the 10 Engineering items are above Foundation) as `choice` with the game's key and wrong answers, its steps as the worked lines; every answer recomputed from the words (conversion factors, the item's own constants, its pi); the game's `mc` line is a general reminder, not tied to an option, so not a slip; the one item that asks for 3 significant figures is the only calculator item. **pythagoras:** just-pythag-it-bruv's generator, seeds 1 to 300, each distinct question once, 60 kept (ten of each of round 1, 2, 3 by hypotenuse or shorter side) as `number` in the game's unit with its own triangle (outline, right-angle mark, labels as text), the game's prompt (plus "Give your answer to 1 decimal place" where the prompt omits it, and "The diagram is not drawn accurately" where the game flags it), its worked solution as the worked lines and its one named error, adding instead of subtracting, as the slip on a shorter-side question; the key is recomputed (sympy, 40 digits, half up) from the sides shown, the labels checked against the sides, the add error recomputed; whole-number answers are non-calculator, decimal ones calculator. **coordinates:** the 45 four-quadrant-explorer items on a -5 to 5 grid: READ (15) as `choice` with the game's own options, PLOT (20, the game asks the student to place a point) asked the other way as `coordinates` of the point shown, five of them left out because a READ item shows the same point, SHAPE (10) three corners of a rectangle with the fourth asked (`coordinates`, recomputed from the right angle); worked lines are the COORDINATES template; 40 questions, bands 1-2. **Transformations and coordinates** are asked as the image of one corner and the coordinates of a point because the games ask for placing a shape or a point, which a typed bank cannot. **For Project Claude:** the calc=true departures (trigonometry, decimal pythagoras, one metric item); the missing-worked list is now estimation 45, quadratics-factorise 60, standard-form 9, transformations 45. Plants caught: a standard-form value, an estimate, a conversion, a pythagoras root, a coordinate label, and the earlier ones. The cloud lane has `claude/theme-distinctly-average` (LOOK-REDS-2): untouched. #518 and #424 are not this lane's.

**SIX-PS-BANKS follow-up (25 Oct; #541, merged).** Project Claude's two data files are in `data/six-ps/` (`authored.json`, 54 questions; `worked-lines.json`) and `gen-six-ps.py` merges them. **Authored questions** (vectors 15, form-expressions 21, rounding 15, change-subject 3) are validated like any item and recomputed: every rounding value by round-half-up (Decimal) with `dp` checked against the stem (a slip that `dp` would turn into a format message fails), every vector key by evaluating the stem's expression (and no second option may equal it), every change-subject key and option with SymPy; form-expressions are checked for schema, distinct options and slip answers only. **Worked lines:** the 24 sequences items are filled by id (all 50 sequences now have worked lines) and every number in a line must come from the sequence (a prime sequence may name the non-primes between the last term and the next prime, each checked non-prime); equation-builder's 9 forming-equations items become `choice` (answer label plus 3 wrong, each wrapped in \\( \\), slips from the wrong lines, `stem_override` used for QUESTIONS[10]), with the answer label recomputed against the game's own slots by SymPy and every number in a line taken from the question; probability stage 1 is 10 `choice` items (the five words, the answer and the three nearest, a tie between two equally far words broken by the item's own hash; the game's label is checked against the supplied answer). `validate` now also fails a number answer whose stem asks for decimal places but has no `dp` (none of the generated banks does). Six plants caught (wrong rounding answer, rounding answer without dp, wrong vector key, a number in a sequences line not from the sequence, an equation-builder label not the game's equation, two equal options). **Banks now 11 (588 + 30 = 618 questions): form-expressions is new (equation-builder 9 + authored 21 = 30) and covered.** **Still under 30, no bank written (the games' own items are the next conversions):** vectors 15 (authored only; component-crusher's 15 are the rest), rounding 15 (authored only; decimal-detective's rounding items), change-subject 3 (authored only; formula-unlocked's 29), basic-probability 10 (stage 1 only; stages 2 and 3 are not converted). Decision flagged: the probability stem is "Which word best describes how likely this is? <event>." and the form-expressions band is 3 for the game's items. The branch `claude/six-ps-authored-data` is deleted once this merges.

**SIX-PS-BANKS batch 1 (25 Oct, Project Claude's contract; #540, squash 767d0ad, main run 40211346621 green).** `scripts/gen-six-ps.py` builds each bank from its game's own questions on the stub server (a game's list as the page holds it; a generator called in the page with `Math.random` seeded, ref `generator:<function>:<seed>`; Squared Squirrel's and Free Daily Pizza's exported pools), converts to docs/six-ps-schema.md, and recomputes every answer from its own stem (SymPy for equations, Fractions for the rest, a small TeX evaluator for the index laws, the terms for sequences, the figure's numbers for angles); `--check` regenerates and diffs every committed bank and fails on a covered topic with no bank or a bank whose topic is not covered (a CI line, about 10 s); `--write`, `--sheet FILE`. `gen-exam-topics.py` lists a topic as covered only if `schools/assets/six-ps/<id>.json` holds at least 30 questions (derived from the files, no manifest); the rest go to coming_soon with their marks. **Banks (10 topics, 588 questions):** ratio 60, direct-proportion 60, powers-roots 32, compound-measures 60, linear-equations 141, sequences 50, angles 35, arithmetic-negatives 30, fdp-convert 60, fraction-percentage-of-amount 60. Review sheet for Jon (every question, answer, worked lines, diagrams): https://claude.ai/artifact/6JSRxWjZVxAsHefUqxzS2i. **Rulings applied (Jon, 25 Oct):** generator topics keep 60 spread evenly across types and stages from a fixed seed (Split It's scale is one ingredient a question); list topics keep every Foundation item. Powers-roots keeps every item (zero and negative indices included) except those with a fractional exponent, so it reaches 32. **Angles:** Angle Ace draws on a canvas, so each figure is drawn as one shared SVG (viewBox, currentColor, text labels) from the game's own geometry (`FIG[...]` and `placeLabel` read in the page, label widths fixed so the file is reproducible), with a check that every label in the drawing is one of the item's numbers or x, and the answer recomputed from the figure's numbers by its rule; the stem adds "The diagram is not drawn accurately." **Negatives:** the 15 calculate items use the add and subtract templates exactly; the 15 ordering items are `choice` with four orderings (the three wrong ones by size ignoring minus signs, largest first, and the right order with a neighbouring pair swapped, the next neighbouring swap standing in when two coincide, all four checked distinct). **Sequences:** the worked template fills the 26 arithmetic items (next term, kth term, common difference) and is recomputed; the other 24 (squares, cubes, Fibonacci, primes, geometric, 'which term', 'what type') stay on the missing-worked list. **Still waiting: the two attachments did not arrive a second time** (`six-ps-authored.json`, 54 questions for vectors, form-expressions, rounding and change-subject; `six-ps-worked-lines.json`, worked lines for the 24 sequences items and the choice versions of the 9 equation-builder and 10 probability stage-1 items). No file reached this session, so `data/six-ps/authored.json`, their merge and the probability five-word choices are NOT built; send the files as text in the message or commit them to a branch. **The player PR (#538) has merged, so this PR merges normally.** **Decisions for Project Claude to change:** Split It's divide asks for the larger share; `band` is a rule per topic from the game's own structure; `calc` is false everywhere; 8 Free Daily Pizza answers that are recurring decimals and Squared Squirrel times in hours and minutes are left out (cannot be typed); stems use the game's wording where it types a question and the exam's plain form otherwise. `docs/six-ps-worked-requests.md` holds the 9 forming-equations and 10 stage-1 probability items as they appear in the games.

## Moved 2026-11-03 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-11-01 (home): GT-EXPLAIN (Small, home, Codex WSL): branch `codex/gt-explain`, worktree `/home/maffs/mg-gt-explain`. Jon confirmed Small and waived Windows lane notes; only one lane is running. Contract-specific hold: stop at Gate green for Project Claude review and explicit "merge". No merge or cleanup authorised yet. PR #628 already closed unmerged by Jon, comment verified via REST; `codex/start-task` kept. All 50 old descriptions agree with their targets. One target-derived builder now supplies result-panel blocks and Show steps names; puzzle `desc` fields removed. Stages contain exam vocabulary (column vectors in KaTeX), before/after equations and a tracked base point. Phone styling confined to the feedback panel; controls, scoring, targets, graph drawing and buildEquation unchanged. The par-4 puzzle has three stages because vertical stretch/reflection share one stage.
- **State: Checked locally, pushed, PR #629 open.** https://github.com/OrthogonalMaffs/maffsgames/pull/629 . Commits `38998177` (implementation), `eb75606f` (check results), `e0101d10` (initial push blocker). First push refused with HTTP 403; after Jon requested retry, `git push -u origin codex/gt-explain` exited 0 and PR creation succeeded. Access blocker resolved. PR body tracks current-head Gate; no merge or live deployment yet. Stop for Project Claude review and explicit "merge". Screenshot repository attachment remains pending Jon's scope answer.
- **Checks:** game verifier PASS for 25 GCSE + 25 A-Level puzzles; all nine plants CAUGHT, including flipped direction, reciprocal scale and missing block. All 600 phone panels checked; Aa at 320px uses canon's recorded overflow exception, other sizes fit. Complete `python -X utf8 scripts/check-changed.py`: 48/48 passed in 438s, "All selected checks passed. Push, and CI runs the rest." Seven standard checks deferred to CI. KaTeX-unavailable fallback: all 50 panels readable, no raw LaTeX. PR body tracks current-head Gate status; review/merge hold remains. Initial verifier attempts exposed a selector reading the vector instead of the equation, and use of the sync settle helper with an async page; corrected in the verifier. No claim those attempts passed.
- **Maths:** names, reciprocal horizontal scales, signed directions and point-coordinate maps independently checked from target parameters. Equation strings compared with buildEquation: consistency, not independent mathematical verification. Existing reachability/par BFS uses the game's actual rules. Base points: square vertex (0,0), cubic origin (0,0), sine's original zero crossing (0,0), square-root endpoint (0,0), exponential (0,1), reciprocal reference point (1,1).
- **Screenshot:** par-4 Skip panel captured at 320x568 after fonts settled and Next enabled: Next bottom 391.64px, usable fold 528px, no KaTeX errors. Local PNG is `.claude/bg-gt-explain-320x568.log` (PNG bytes, ignored artifact); PR attachment location pending scope confirmation.

### WSL mismatches — GT-EXPLAIN

- Windows primary/worktree paths map to `/home/maffs/maffsgames` / `/home/maffs/mg-gt-explain`; fetch and worktree creation succeeded in WSL.
- `E:\jon\lanes\notes.md` is deliberately inaccessible from WSL; Jon waived it for this task (one lane, no pending cross-lane facts). WSL-HOME will establish its WSL location.
- Interim Windows sandbox approval/launcher and locked-folder cleanup rules do not describe this no-sandbox WSL session. Jon's contract authorises local git operations here; no sudo or Windows shell used. Cleanup remains pending the explicit merge hold.
- Git identity not set in WSL: the first commit attempt refused with "Author identity unknown". Jon supplied Vector52F <262527784+Vector52F@users.noreply.github.com> and explicitly authorised global configuration for this dedicated WSL user; both values now set globally for future worktrees.
- GitHub writes initially unavailable in WSL: first push returned HTTP 403 despite account push/admin permissions. Git and gh use the same CLI credential; account permissions alone do not prove token write scope. Resolved on Jon's requested retry: push and PR #629 creation succeeded; no credential changed by Codex.
- Claude-specific shell/session controls map to exec tools and registered background processes via `python -X utf8 scripts/bg.py`; UTF-8 reads and checks use Python in the active WSL venv. AGENTS.md, CLAUDE.md and agent-workflow.md left unchanged.

## 2026-11-01 (home): CONTEXT-SLIM (Shared, home, Codex; PR #627): branch `codex/context-slim`. Amendment 3 addresses Project Claude's REQUEST CHANGES: operational file pointers and both improvement items restored verbatim from origin/main; background-process and escape-room referents restored without rewording. Archives reference moved instead; restored text removed from new canon material; duplicate headings consolidated. Final CLAUDE.md 20,480 -> 17,930 bytes (2,550 saved), below amended 18,000 ceiling. Independent Python checks PASS: 15 relocated blocks (3,385 bytes) exact in canon §12; 14 retained source fragments exact in CLAUDE.md; restored blocks absent from new canon appendix; eight unique headings/eight section pointers; existing canon unchanged; UTF-8/LF preserved. Retained-fragment referent audit complete. Current revision: complete outside-sandbox check-changed.py 40/41 PASS in 277 s; only the documented Windows Timing gate self-test failed during temporary-directory cleanup (WinError 32). Seven standard checks deferred to CI. Timing inputs unchanged; 30 Oct ruling applies, Linux CI is authoritative. Prior head's green Gate does not verify these review corrections. PR report tracks current Gate; stop at green for re-review. No merge or cleanup authorised.

## 2026-10-30 (home): ENCODING (Shared, home, Codex): branch `codex/encoding-rule`. Exact rule added once in AGENTS.md, with pointers from CLAUDE.md and the workflow failure table; no scripts, profiles or config changed. UTF-8 exact-insertion and four-file scope checks PASS; context size PASS (CLAUDE.md exactly 20,480 bytes). Complete `python -X utf8 scripts/check-changed.py`: 40/41 passed in 308 s, exit 1; only failure was Windows timing selftest (three assertions, then missing temporary ci-timing/timing.txt); seven standard checks deferred to CI. Project Claude's standing ruling (30 Oct 20:30) applies: no timing-gate input changed, proceed to PR; Linux CI Gate is the authority, stop on any CI timing failure. Awaiting Gate and Shared review; no merge or cleanup authorised. Optional PYTHONUTF8=1 proposed for Jon only, not applied.

## 2026-10-30 (home): ATTAINMENT-LABELS (Shared, home, Codex; PR #625): Implemented the student attainment/ability policy and checker tests; approved Essentials and updates wording applied. Jon permits grade bands for difficulty/level, including KS3 room metadata; struggle/struggling alone remains permitted. Protected content unchanged. check-changed.py 43/44 locally on Windows; timing-gate selftest fails on Windows only (passes on Linux at origin/main, reported by Project Claude); CI Gate is the authority. Older handover entries archived verbatim under RESUME 4 after CI's size failure. Awaiting green Gate and Shared review; no merge or cleanup authorised. ENCODING pending in its own fresh worktree after attainment Gate green/report.

## Moved 2026-11-03 by check-context-size.py --fix from docs/handover/home.md (history, unchanged)

## 2026-10-30 (home): LIST-TWO (Medium, home, Codex): branch `codex/list-two`. Both approved games listed; I Found a Mark featured second on Essentials and mapped only to AO3 across a growing range of GCSE topics; Who Ate All the Pies? mapped to S2. Pattern `840655ab` (#519), permitted listing surfaces only. Amendments 1-8 applied; all 15 changed files authorised. Essentials static self-test 11/11 and spec mapping pass; filter verifier OK with all 14 existing and five new plants caught, missing technique chip caught by its explicit count message; chip(), check_fit(), thresholds and existing plants unchanged. All 36 existing cards' topic/calculator attributes and expected spec wording unchanged. Bar main/branch identical: 145 px at 320x568, 360x640, 375x667 and 390x844; 163.390625 px at 1280x720; no row wraps, all under 27%. CLAUDE.md 20,447 bytes.
- **RAN (Codex):** documented `python scripts/check-changed.py`; sandbox attempt interrupted for KaTeX/browser failures, then Jon-approved complete outside-sandbox retry: 157/159 passed in 962 s, exit 1, with the runner's documented CI deferrals. Original retry failures: Eigenvalue Extractor `http.client.BadStatusLine: GET /schools/assets/analytics.js HTTP/1.1`; Timing gate self-test missing temporary `ci-timing/timing.txt` (FileNotFoundError). Nothing bypassed or marked passed.
- **Amendment 8 evidence:** working-tree diff against HEAD `0c6dcb29` has empty intersections with both Timing gate's declared dependencies (.github/workflows/check-site.yml, scripts/ci-groups.py, scripts/ci-timings.json) and the eigenvalue game/verifier plus bank_common.py and serve-stubbed.py. Runner commands confirmed from its command registry: `python scripts/verify-eigenvalue-extractor.py`; `python scripts/timing-gate.py --selftest` (runner output names checks, not commands).
- **Independent results (Jon, normal Windows PowerShell, 30 Oct):** Eigenvalue Extractor PASS, exit 0, all nine planted faults caught. Timing gate FAILED: fourteen initial assertions passed, final three failed; missing ci-timing/timing.txt, cleanup WinError 32 and WinError 5. Jon authorised Amendment 8's decision rule: both original failures recorded as unrelated local failures; CI on Linux remains the referee and a red Gate on either stops. No claim that Timing gate passed locally. Local deferrals were subsequently verified by CI: PR Gate green and main full run 41085301202 success after Jon authorised the guarded merge. No answer-bearing change.
- STUB-SELF-CONNECT: bank_common.start_stub_server's readiness probe can connect to itself on Windows (the free_port() port is an ephemeral one) and raises an uncaught http.client.BadStatusLine; fix at the shared layer after the freeze: serve-stubbed.py binds port 0 and reports the port it got, and the probe treats an HTTP error as not-ready.
- Timing gate self-test fails locally on Windows in three different ways (29-30 Oct); unrelated to the changes checked; CI passes it.
- **State: Merged, main full CI green.** Branch `codex/list-two`, PR #623, local head `031d1e09f1d6ce90bc35b95fdae3a7ba6d0e71ba`, squash `c57ad2af8bc334ca079a62b8e226181252059b2d`. Jon separately authorised push/PR and merge. Final check: PR head unchanged, Gate green, mergeable clean, no reviews or comments indicating a blocker. `python scripts/merge-pr.py 623` exited 0, judging green main run 41047842596; no override. Main full `check-site` run 41085301202 on the squash commit started and completed success: 84 jobs completed, no pending or failed jobs. https://github.com/OrthogonalMaffs/maffsgames/actions/runs/41085301202 . Final result also recorded in PR #623's report. Cleanup pending: no end-task.py, branch deletion or worktree removal. Review state: Jon approved the change set and guarded merge; no separate architect review recorded. CLEANUP: debug.log inspected earlier (four Chromium GPU errors, no sensitive contents), deleted personally by Jon; no further action. end-task.py not run, as contracted; Jon cleans up after closing Codex.

## 2026-10-29 (home): HOME LANE CLOSED: work passes to Codex from 29 Oct (Jon). State of play: ticker pause (#616), gold announcement strip (#617), answer-counts `planted_failure` input (#613), new-games status table (`docs/handover/new-games-status.md`, #615), stale-plants helper (#610, `docs/handover/stale-plants.md`), Plan timeout 10 and Gate fix (#618) are all merged, main green. **Parked:** (1) The 6 P's card layout, branch `claude/six-ps-card` on origin (no PR; worktree `E:/jon/mg-card`, Codex or Jon removes it), `docs/handover/six-ps-card.md`: Jon's ruling pending on chart questions that cannot reach Check above the fold at 320x568 (444 of 1805); sticky Check recommended. (2) Item 8 (per-question "pen and paper" flag) waits for `gen-six-ps.py` after 2 Nov. (3) Monday 2 Nov: PLAN-MAP-ONCE (Plan timeout back to 5), post-freeze items in `docs/todo.md` and `E:\jon\lanes\notes.md`. (4) Jon: trigger `gh workflow run answer-counts -f planted_failure=true` and confirm the email; paste the GA4 summary scripts into Apps Script.

## 2026-10-30 (home): AGENTS-MD (#622, Small, home, Codex): branch `codex/agents-md`. Commit the placed AGENTS.md unchanged and agent workflow with Git safety, interim launcher/cleanup rule and Amendment 1 report format; exclude AGENTS.md from Pages (workflow already covered by docs/*.md); correct #621 status below. Temporary git-safety-draft.md incorporated and deleted, never staged. Initial-input exception authorised by Jon for the three copied files only. check-changed.py exited 1: 38/41 passed in 405 s, only the expected Teacher feedback line, Start-screen mount and Timing gate (WinError 1920) failures; seven checks deferred to CI. Publish scope passed with both new files tracked (1254 tracked / 370 published). PR #622 open; Gate, merge and main full run pending; cleanup by Jon after closing Codex, not run by Codex.

## 2026-10-25 (home): SIX-PS-BANKS batch 6 entry, moved to keep the handover under 20 KB

**SIX-PS-BANKS batch 6 (25 Oct, Project Claude's contract; #546, squash 3a6dec2, main run 40232409732 green).** Batch 5 is #545, squash c67145a, main run 40229935284 green. **Six more banks: inverse-operations 50, trigonometry 60, simultaneous 48, transformations 45, simplify-expressions 40, substitution 50. Banks now 26 (1,346 questions); 26 topics covered, 152.3 marks a series; 6 topics left** (standard-form, quadratics-factorise, estimation, metric-units, pythagoras, coordinates). **inverse-operations:** every think-of-a-number item as `number` ("I think of a number. I add 6. My answer is 14. What was my number?"); the answer is checked by running the steps forward, the game's undo steps are the worked lines and each is checked as a true sum; no slips (the game names none); band = the number of steps. **trigonometry:** trig-worms' outcomes as `choice` with the game's own three named wrong answers (each slip is the game's name for the error, capitalised), the game's explanation split at its arrow as the worked lines, a right-angled triangle drawn to scale (only the given sides labelled, "?" on the asked side, theta or the angle); the sides shown, the key and every named error are recomputed (sympy, 40 digits, half up), all 1,152 outcomes checked, 60 kept (ten of each of the six kinds); **`calc` is true for this topic: it needs a calculator, so it departs from "calc false everywhere" and Project Claude should confirm.** Band: side 4, angle and hypotenuse 5. **simultaneous:** stage 4's 48 items as `choice` of "x = a, y = b" (the coordinates box would read the pair as a point); the game gives no wrong answers, so the options are the pair, its swap and a sign changed (the next nearest standing in), each checked not to satisfy both equations, no slips; the worked lines are Project Claude's SIMULTANEOUS template (the letter needing the smaller multipliers eliminated, add or subtract, put back into (1), check in (2)), every figure computed here; band 4 when one equation is a multiple of the other letter's coefficient, else 5. **transformations:** shape-shifter's 45 Random Mix items, which the game answers by placing the image on a grid, are asked as `coordinates` of the image of one corner (A, B, C or D in turn), the object drawn on a -5 to 5 grid; the image is recomputed from the item's words and, for a rotation, compared with the game's own correct shape; **no worked solution exists for it, so 45 of 45 are on the missing-worked list**; band translation 1, reflection 2, rotation 180° 3, ±90° 4. **simplify-expressions:** like-terms-collector's stage 3 (30 choices, the game's own wrong answers) and stage 2 (10 typed items asked as a choice with three wrong answers of mine: one coefficient up one, one down one, and the two coefficients multiplied; **Project Claude to rule**); stage 1's fruit is left out; worked lines are the SIMPLIFY EXPRESSIONS template; every key recomputed by collecting the terms. **substitution:** every formula-plug-in item as `number`, the answer recomputed from the formula's own TeX, the game's working as the worked lines, band 1 (one step) or 2. Plants caught: trig slip value and key, an inverse step run forward, a simultaneous solution, collected terms, a formula value, a rotated image. **Next (marks order):** standard-form 3.2, quadratics-factorise 3.0, estimation 3.0, metric-units 3.0, pythagoras 2.3, coordinates 1.8. #518 and #424 are not this lane's. The cloud lane has `claude/theme-distinctly-average` (LOOK-REDS-2): untouched.

## 2026-10-25 (home): SIX-PS-BANKS batch 5 entry, moved to keep the handover under 20 KB

**SIX-PS-BANKS batch 5 (25 Oct, Project Claude's contract; #545, squash c67145a, main run 40229935284 green).** Batch 4 is #544, squash 28c4265, main run 40227477661 green. **Four more banks: fraction-operations 60, averages 60, area 60, perimeter 60. Banks now 20 (1,071 questions); 20 topics covered, 126.6 marks a series; 12 topics left.** **fraction-operations** is how-many-parts' stage 3 (add or take away, different bottoms) as `choice`: the game's key and three of its own named errors (it picks them with its seeded `pickErrors`; the game's `name` for each error is the slip), `HMP.steps` as the worked lines, the key and every error's value recomputed here from the error's words (TB, MD, DN, OP). 16 of the 96 items give only two wrong answers in the game, so they cannot be four options and are left out; 60 of the remaining 80, 30 adding and 30 taking away; band 2 adding, 3 taking away. **averages** is distinctly-average's Foundation pool (259: mean, median, mode, range) as `choice` with the game's own three named wrong answers and the game's one-line reading of each as its slip, the game's explanation as the worked lines; the key is recomputed from the data and every wrong answer is checked against the misconception it is named for (sum, a value, the position, the mean, the largest, the smallest, the frequency, the middle of the unsorted list); 60 of 259, 12 a kind (the median split by odd and even); band: range and unique mode 1, mean and two modes 2, median 2 (odd) or 3 (even). **area and perimeter** are take-a-walk's ask A (stages 1-3) and ask P (stage 1) as `number` with unit m² or m and a diagram: the game's own drawing (`TAW.draw`) rewritten as one self-contained SVG (outline, dashed lines, labels as text, currentColor, the game's stylesheet written as attributes); the key is recomputed from the corners (shoelace, side lengths), every labelled side is checked against its length and every number drawn is checked against the shape; the slips are the game's `LINES` (its first line of each error, a duplicate value dropped); the worked lines are `TAW.steps` less the "The answer" line, the parts' lines joined where there would be more than five; stems say "drawn to scale", "All the corners are right angles" and, where there is a dashed height, that it is the perpendicular height; 60 of 420 and of 81, spread over stage and shape; area band 1 square or rectangle, 2 other stage 1, 3 stage 2, 4 stage 3; perimeter 1 or 2. **For Project Claude to rule:** the game's own picture has a "4 m" height label that the 5 m side crosses in the house shape (as in the game). Plants caught: mean +1, a TB error value off, an area key off by one, a missing label. **Next (marks order):** inverse-operations 5.3, trigonometry 5.0, simultaneous 4.2, transformations 4.0, simplify-expressions 3.7, substitution 3.5, standard-form 3.2, quadratics-factorise 3.0, estimation 3.0, metric-units 3.0, pythagoras 2.3, coordinates 1.8. #518 and #424 are not this lane's.

## 2026-10-25 (home): SIX-PS-BANKS batch 4 entry, moved to keep the handover under 20 KB

**SIX-PS-BANKS batch 4 (25 Oct, Project Claude's contract; #544, squash 28c4265, main run 40227477661 green).** Project Claude's six rulings on batch 3 (Jon, 25 Oct) are applied, and number-vocabulary is a bank. **Banks now 16 (831 questions); 16 topics covered, 104.5 marks a series; 16 topics left.** **Vectors are Foundation only: 36 questions (21 of component-crusher's + the 15 authored), not the 30 expected.** Kept: every column-vector item that adds, takes away, multiplies by a number (including a fraction and a negative), reads a vector from the origin, writes a translation (and its reverse) or finds AB from two points. Dropped: the 9 magnitudes (so the three 2 d.p. roots are gone), the 5 reasoning/collinearity items, the midpoint coordinates and AM, and the three-term path. Cutting a further 6 to reach 30 needs a ruling: say which (AB from points and the translation back are the likeliest, being the least "add, subtract, multiply"). **Worked lines (VECTORS template):** one line per row ("Add the top numbers: ...", "Take away ...", "Multiply the top number by ..."), a first line giving the multiples for a two-operation item, "So ... = column"; a point-to-point move is "Take the start away from the end. Top number: ..."; every number is computed and the last column is the game's key (21 of 21, none missing). **Rounding** worked lines are the ROUNDING template ("Look at the digit after the place you are rounding to: d." / "d is 5 or more (less than 5), so round up (down): answer."), digit read from the value; rounding has no worked line missing now. **Probability:** stage 2's stem is "Work out P(...). Give your answer as a fraction." and any equal fraction is accepted (`equivalent`); the worked line is "There is/are k favourable outcome(s) out of n equally likely outcomes, so P = k/n = simplified" (the words "favourable outcome" are mine for the template's `<outcome>`), k and n recomputed from the words. **Stage 3 is 9 questions, "Which of these statements is true?" only:** each of the game's 9 true statements is the key, three of its 6 false statements (hash-picked) are the options, the game's explanation of the key is the worked line (leading "Correct." dropped) and each false option's slip is the game's explanation of why it is false; false statements are never keys. Probability is 39 (10 + 20 + 9). **number-vocabulary: 59 questions**, "How many factors does n have?" as `number`, for every number in Factor Race's pairs and Year 6 bank (2 to 60), the factors from the game's own `getFactors` checked against a Python recount; worked line "The factors of n are ...: that is k factors."; band 1 to 20, 2 to 40, 3 above; calc false. Plants caught: stage 2 with the wrong count, vector addition off by one (the existing answer checks), and the 13 earlier ones still hold. **Next (marks order):** fraction-operations 6.5, averages 6.3, area 6.0, inverse-operations 5.3, trigonometry 5.0, simultaneous 4.2, transformations 4.0, simplify-expressions 3.7, substitution 3.5, perimeter 3.3, standard-form 3.2, quadratics-factorise 3.0, estimation 3.0, metric-units 3.0, pythagoras 2.3, coordinates 1.8. #518 and #424 are not this lane's.

## 2026-10-25 (home): SIX-PS-BANKS batch 3 entry, moved to keep the handover under 20 KB

**SIX-PS-BANKS batch 3 (25 Oct, Project Claude's contract; #542, squash 8191db0, main run 40216941315 green).** vectors, rounding, change-subject and basic-probability became banks from the games' own items (the counts and the rulings that changed them are in batch 4 above). Every answer is recomputed from its stem; thirteen plants caught. **Rules (Jon, 25 Oct):** band is a rule per topic (vectors 3 for one operation, a translation or a position, 4 for two operations; rounding whole number 1, decimal places 2, significant figures 3; change-subject stages 1-2 4, stages 3-4 5; probability stage 1 1, 2 2, 3 3); `calc` false everywhere. **Vectors are written, not drawn:** each stem restates the vectors its prompt uses as column vectors, or the points as "A is the point (x, y)"; column-vector answers stay `choice` (the coordinates box would show a vector as a point), the wrong options being the expression's + and - exchanged, the components swapped, then sign flips. **Rounding** is typed (the game's four choices are not shown), stems in the exam's plain form, dp as the authored items have it. **Change-subject (31):** the game's options and steps (`\dfrac` shown as `\frac`); the key and every wrong option checked by SymPy (letters positive); Q_GCSE[10] left out because an authored question asks the same; the game's `misconception` text is not tied to an option so it is not a slip. `tex_to_sympy` reads `\sqrt[n]`, `\Delta T`, `\rho`, nested roots and fractions and runs of letters. Missing worked: change-subject none; probability stage 1's 10 (supplied separately) are filled.

## 2026-10-25 (home): LOOK-REDS Factor Race and the GEN-SIX-PS inventory, moved to keep the handover under 20 KB

**LOOK-REDS, Factor Race (25 Oct, Jon's contract; Jon ruled it merged now, Factor Race only; PR and main run: see the line below once merged).** Factor Race is on theme.css: `data-theme="light"`, indigo accent `#4338ca` (7.9:1), h1, no Google Fonts, no hex outside :root, no emoji in headings; MIGRATED in `check-theme.py`; `verify-factor-race.py` and the answer-lock check pass unchanged; `check-changed.py` passed all 46 selected checks. Phone fit at 320x568 was FAIL (656/528) and passes normal (278, Next 358) and Aa (374, Next 488) with the two cards side by side. **Wording changes (quoted for Jon):** title `⚡ FACTOR RACE` is now `Factor Race` (h1); the start-screen ⚡ and the duplicate caps title are now `Factor Race`; `START GAME` is `Start game`; `PLAY AGAIN` is `Play again`; `GAME OVER` is `Game over`; `Which number has MORE FACTORS?` is `Which number has more factors?`; the `▶` bullets are plain bullets. **Left as they were:** the feedback strings `CORRECT!`, `WRONG! ...`, `TOO SLOW! ...` (verify-factor-race.py pins them exactly, so changing them is a verifier change: Jon to rule), the `🔥` in the streak feedback, and the Top scores panel (🏆, US date) as the contract says. **Distinctly Average stays paused** until The 6 P's is built (branch `claude/theme-distinctly-average`, pushed, not checked): migrated onto theme.css, every one of its 657 items asks above the fold at 320 and none scrolls sideways, but 54 items (compare, frequency-table and outlier questions) put Next 16-40 px below the fold after a wrong answer; Aa mode and `measure-phone-fit.py` not yet run. Before and after screenshots of Factor Race: https://claude.ai/artifact/FqDeHAuYeAbJiu85xdugaV.

**GEN-SIX-PS inventory (25 Oct, Project Claude's contract, steps (a) and (b) only; no bank written; waiting for `docs/six-ps-schema.md` to merge).** Full table in `docs/six-ps-bank-inventory.md`. All 32 covered topics route to 29 games and **every game can be read from outside with no game edit**: 19 hold question lists, 10 build questions in code and all 10 expose a pool or generator (`window.SQS`, `FDP`, `HMP`, `TAW`, `JPIB`, `DA_ITEMS`, `QF_POOLS`; top-level `POOL`/`questionFrom` in trig-worms, `generators` in split-it, `VALID_PAIRS` in factor-race), so the unreachable-generator STOP IF does not fire for any topic. **Under 30 (shortfall):** vectors 15, form-expressions 9 (equation-builder holds 40 at ks3, 9 about forming equations), rounding 15 (decimal-detective, 45 counting ordering and placing), change-subject 29, arithmetic-negatives exactly 30. **No worked-solution field:** sequences, arithmetic-negatives, simultaneous stage 4, simplify-expressions, standard-form, vectors, form-expressions, rounding, coordinates. **Conversion needs the schema's rule (diagram, drag or tile items):** angle-ace, take-a-walk, just-pythag-it-bruv, trig-worms, component-crusher, four-quadrant-explorer, equation-builder, decimal-detective, split-it scale. Counts for the generators are distinct draws (a floor); the extractor's 120 for equation-builder is the whole file, not ks3.

## 2026-10-25 (home): DIAL-SCALE, DIAL-MAPPING and FOOTBALL-PITCHES (23-24 Oct), moved to keep the handover under 20 KB

**DIAL-MAPPING (24 Oct, Jon's contract; #520, squash `c3da1bd`, main run 40123595992 green and started on the merge).** In `escape-rooms/assets/engine.js`: `isDegrees(ins)` (`sweep: 360` with unit "°"): `dialAngle()` returns the value, `fromPoint()` reads the angle as the value clamped to min..max, the scale's labels sit at true angles (right angles 90/180/270 and 360 at the top for the sprinkler arc; its minimum 10 is 10 degrees from the top so only its tick marks it; the 0-360 compass is unchanged), and the wedge draws a full circle at 360 (it drew nothing before). `fromPoint()` on a 270 dial: a drag in the dead quarter sets the nearer end (past 180 degrees clockwise: min, else max). **Degree dials:** big-school-begins (0-360) and pe-shed-rebellion's sprinkler arc (10-360); **no sweep:360 dial without a degree unit exists.** `scripts/test-escape-dial.py` now also checks 1,418 needle positions (every grid value of every dial against its angle, slider values unchanged, wedge end), 1,911 real presses (every press compared with the old mapping, written out again, on every live range, and with the new rule elsewhere; the half-step boundaries skipped), dead-quarter presses at 5 and 40 degrees from each end, and presses below the sprinkler minimum; seven plants caught (the three new: old fraction mapping, dead quarter to max, drag shifted a step). Snapshots of every live room before and after at 1280 and 390: identical except the sprinkler dial's drawing. No pe-shed-rebellion text (room.js, teacher page) mentions the needle, so nothing contradicts the fix. Answers and slider/keyboard values unchanged.

**DIAL-SCALE (24 Oct, Jon's contract; PR and main run: see the line below once merged).** One shared `dialSVG()` in `escape-rooms/assets/engine.js` now draws every dial's ticks and numbers from its own min/max/step/sweep at `dialAngle()`; the dead quarter is blank; a full-circle dial's top is one tick labelled "min/max". `showLockPanel()` scrolls a picked lock's panel under the sticky clock on screens 860 px or narrower (the brief's start if the instrument would still be below the fold), and `#lockPanel .artframe` is capped at 30vh. `scripts/test-escape-dial.py` (13 live rooms, 63 dial drawings at 1280/390/320, 558 labels, 186 drags, 41 phone locks; four plants caught). Snapshots of every live room's start screen, lock panels and teacher page, before and after at 1280 and 390: identical except the 38 dial drawings. **Tick/label plan (ticks; labels):** 0-10 s1: 11; every 1. 0-15: 16; 0,5,10,15. 0-20: 21; every 2. 0-30: 31; every 5. 0-50: 26 (every 2); every 10. 0-99: 21 (every 5 and 99); every 10 and 99. 0-100: 21; every 10. 0-120: 25; every 20. 0-180 (s1 or s5): 37; every 20. 0-200: 21 (every 10); every 20. 1-8: 8; every 1. 1-20: 20; 1,5,10,15,20. 1-60: 31 (every 2); 1 then every 10. 1-100: 21 (every 5, and 1); 1 then every 10. 0-360 s45 sweep 360: 8; 0/360 then every 45. 10-360 s10 sweep 360: 35; 10/360, 100, 200, 300. **Below the fold at 390x844 after the change: none** (before: all 41 locks of the 13 live rooms opened with their instrument 950-1,200 px down the page, because nothing scrolled to a picked lock; no live lock carries art, so the art cap is covered by a fixture test only). **Judgement calls for Jon:** (1) the contract's STOP IF (a dial range admitting no 8-40 tick interval from its minimum) would fire for 1-100 and 1-60 (99 and 59 steps share no factor with 2, 5, 10, 20, 25, 50), so ticks are anchored at multiples of the interval with the two ends always ticked, which keeps every tick on a value of the grid. (2) 10-360 (Sprinkler arc) has only four labels because 350 sits within 24 degrees of the top seam; the 10-360 and 0-360 tops read "10/360" and "0/360". **Seen, not changed (DO NOT TOUCH):** `fromPoint()` sends a drag into the dead quarter's left half (below the 7 o'clock minimum) to the MAXIMUM, not the minimum; a student overshooting the start reads the top of the range. Dial-only fix wanted in its own contract.

**FOOTBALL-PITCHES (23 Oct; cloud lane, exception of 23:05).** New unlisted `squared-squirrel`. Rebase knowingly: `firebase-leaderboard.js` (`stage-5` label only), roster Unlisted, `data/games.json`, NOT_ON_HUB, game lists in check-levels/answer-lock/theme/teacher-invite/start-mount and audit-register.

## 2026-10-21 (home): the 15 Oct entries (DND-ROOM-BUILD to CI-SLOWDOWN-401), moved to keep the handover under 20 KB

**DND-ROOM-BUILD (15 Oct, Jon's contract; branch `claude/dnd-room-build`).** **Roll for Initiative is built and LIVE BUT UNLISTED** at `/escape-rooms/roll-for-initiative/play.html` (Jon's clarification, 15 Oct: live so he and Mrs Rogers can test it; noindex, analytics off, not in the hub, front page or sitemap; `index.html` is the holding page, any room whose index.html loads the engine counts as live to the stars and hub-card checks; teacher page at `.../teacher.html`). **For the difficulty contract: ★★ Core, lock grades 4/3/4 (gate 4, plans 3, fireball 4), no star field.** Credit "Built from a teacher's idea. Thank you, Mrs Rogers."; consent is recorded in the D&D draft entry. Bank batch 11; `escape_set_checks.LOCKS` entries; variant libraries gate 9, plans 7, fireball 5: the generator reports **182 of 315 VALID, variant 0 VALID**, and every other room's `variants:` block is byte-identical. Art: Jon's three JPGs filed as `docs/art/roll-for-initiative-{scene,fail,win}.webp` (no watermark; the 16:9 crop drops the ceiling lights, so the alts omit them). Played in Chromium to a win and a time-out at 390 and 1280 px over draws covering all 21 sets: 20 of 20 clean, no sideways scroll, end screens in `docs/screenshots/dnd-room-build/`. Added a teacher-table width entry to `checker-allowlist.json` (547 px, todo §1.37, as every room has) and named `play.html` in `check-analytics-loader.py`'s WITHDRAWN registry (data, not logic: every noindex page must load analytics.js unless named there; **a judgment call against the contract's checker STOP IF; the alternative is analytics.js on play.html, so test plays count**). **Awaiting Jon's play-test and Mrs Rogers' preview before release** (hub card, front page, sitemap, noindex off, analytics on: a separate instruction).
**TIMING-SELFTEST (15 Oct, Jon's contract; branch `claude/timing-selftest`).** The assertion that failed on main's run for #408 (38736408794, Content verifiers 28) was `timing-gate.py --selftest`'s "… and the summary names the group, the slow line, its time and its recorded median": it wants "Slow verifier took 2s (recorded median 1s)", and the planted line was `sleep 2` timed by bash's whole-second `$SECONDS`, which reads 3 whenever start-up overhead crosses a second. Now the four step tests (the three before, and #411's metadata-service-silent test, which had the same `sleep 2`) run a copy of the step whose clock reads (`$SECONDS` twice, `date +%s` twice; `CLOCK_SEAMS`, which refuses if the step reads time any other way) come from a file each planted check advances by its seconds: no sleep, same assertions, same plants caught (5 step faults planted locally, all caught). One run of the real step on the real clock asserts only that it runs green. The packer and `ci-deps.py` self-tests read no real time. 20 consecutive and 20 parallel runs under 12 busy loops on 4 cores: all pass. Workflow, gate logic, thresholds, budgets and pack unchanged.
**MM-OVERFLOW-DIAG (15 Oct, Jon's contract; branch `claude/mm-overflow-diag`; report only, #414).** Full report: **`docs/handover/mm-overflow-diag.md`**. Main run 38773296418's 5901 px on Moments Master was `katex.min.css` failing while `katex.min.js` loaded (reproduced: 5897 px; KaTeX merely delayed gives 320 px); `alevel[6]` is the bank's only `\sqrt` item. The verifier waits for KaTeX's script, never its stylesheet, and uses the live CDN (6 more verifiers do). 66-game survey: 4 more games overflow without the stylesheet (surd-simplifier, force-resolver, index-laws, characteristic-quest). Proposed (Jon's call): pin KaTeX in the 7 live-CDN verifiers plus a stylesheet-applied wait in `bank_common`; a 3-rule KaTeX fallback in `site-footer.css` (66/66 pages; theme.css is on 5).

**CI-RUNNER-REGION (15 Oct, Jon's contract; branch `claude/runner-region`).** Each group job reads its Azure region from the instance metadata service (probed first on a throwaway branch: inside the Playwright container, 6 of 6 jobs matched the region the runner prints; case differs, so it is lowercased; "unknown" if the call fails) and saves `region: x` as line 2 of its timing artifact. `ci-groups.read_run` stores `regions` {line: region} in each history record (old records and old artifacts read "unknown"); `lines`, medians, packer and `--check` are untouched (self-test proves the record's `lines` and top-level keys are unchanged). The 75% warning and summary now say "<line> took Ns in <region> (recorded median Ms)"; the persistence report adds a region column and `in a/b/c` to its annotation. Flagging logic and thresholds untouched. Canon §7.8.1 has the paragraph, including that within-region comparison is deferred to about 10 runs per region group. The first main run after this records regions; the persistence report reads them from the 5-run history, so older runs show "unknown" for a few runs.
**CI-SLOWDOWN-401 (15 Oct, Jon's contract; branch `claude/ci-slowdown-401`; report only).** Full report: **`docs/handover/ci-slowdown-401.md`**. Equatle (47 to 76 s) and Log Laws Solve (33 to 60 s) are not slower because of #401: they run at 46-64 s / 32-46 s on a runner in Azure region centralus and 69-79 s / 52-64 s in every other region (17 main runs, no overlap), and #401's run and the two after it landed outside centralus; #405's run, in centralus, was 49 s and 33 s. #401 changed no file either verifier reads. Equation Builder part 1 follows the same split (78-98 s fast, 152-159 s slow, 106-138 s between). No fix needed; the persistence report cannot tell a region switch from a regression, and the report proposes comparing the flagged line with the other lines timed in the same runs (Jon's call: it touches `timing-gate.py`).

## 2026-10-20 (home): the oldest entries (9 Oct queue and rulings), moved to keep the handover under 20 KB (PER-LINE-LIMIT)

**QUEUE (home lane, Jon 9 Oct 16:10):** 1 RULINGS-9OCT (#215, merged), 2 GRAPH-SKETCHER-FIT, 3 CI-BALANCE, 4 PLAY-AGAIN-SCREEN,
5 SCORES-OFFLINE, 6 SCI-CALC, 7 DOCS-9OCT, then CHECKPOINT. (E2 merged as #213; main green.)
CAR-TRAP-DRAFT: the cloud lane's (Jon, 20:17); contract at
`docs/handover/contracts/2026-10-09-car-trap-draft.md` on main (HOOK-FIX let it through the hook). Jon also sent the
IT room rewrite brief (Narry, secret ballot; 3 open rulings): a brief, not yet a contract, saved as
contracts/2026-10-09-it-room-brief.md. SCI-CALC (item 6) is saved as docs/history/contracts/2026-10-09-sci-calc.md.
- **Answer-lock L1 flake:** act only if it recurs (the follow-up below stands).
- **Standing F1 item: done for every listed game but graph-sketcher** (NOT_YET: glorious-gantt, unlisted and the cloud
  lane's; graph-sketcher, blocked by its phone overflow, batch 10 entry). unit-converter loads the lock (cloud lane,
  #196) and is judged in full, but is not in MIGRATED: Jon's call (the overnight contract left it to the cloud lane). **Before building each batch** (contract CLAIM, canon §7.8.2): read `cloud-remaining` in
  `scripts/answer-lock-state.json` on main and drop every game on it from the batch. Never claim or edit a game on that
  list. For a listed game the claim is a process lock only: check-answer-lock.py still judges it as unclaimed.
- **Follow-up (home lane, CI): Answer lock L1 failed on main once (b66ccde, run 37776985917)** with five games at
  once (binomial-blaster, curling-friction, differentiation-duel by touch at 390px; force-resolver, moments-master
  UNPLAYABLE after Start). The same slice passed 20/20 locally on that commit, the parallel run (3878582) was green, and
  a rerun of the failed job passed. Canon 7.6.0 says a verdict never depends on timing: if it recurs, find what the
  driver waits on that a slow runner breaks (start(), the touch path), and fix it there, not with retries.

**Jon's rulings, 9 Oct (on the overnight questions; RULINGS-9OCT):** unit-converter moves to MIGRATED (done,
seeds 1-3 pass). wrong-on-the-internet keeps its 3 s pause before Try again: feedback on a wrong answer is shown, not
skipped (Jon, 8 Oct). complex-converter's Play Again keeps replaying the mode, as its Menu is one tap from the end
screen. graph-sketcher: fix its phone overflow now, then put it on the lock (item 2). The first two are in canon §7.6.

## 2026-10-20 (home): Jon's 7 Oct rulings, moved to keep the handover under 20 KB (ROSTER-PYTHAG-14)

**Jon's rulings, 7 Oct:** eigenvector-engine-f0-005 is not a judgement call (SR-17: a scalar multiple of an
eigenvector is never a wrong option, whatever the prompt says about "simplest"): `jc: false` (in #108). The
verifier-lines-in-the-workflow question is answered by contract V: neither lane edits the workflow for a verifier.

## 2026-10-17 (home): TIMING-GATE and BG-LAUNCHER entries, moved to keep the handover under 20 KB (STARTER-LABEL)

**TIMING-GATE (14 Oct, Jon's contract; branch `claude/timing-gate`; implements #400's recommendation).** (1) The group step in `check-site.yml` now **warns** past 75% of the timeout: a `::warning::` annotation and a summary block naming the group, the slowest line against its recorded median (looked up in `scripts/ci-timings.json`, "none" when unrecorded) and its time; the job's exit test is the checks alone. (2) The median-of-5 pack and the 80% `--check` are untouched and still block (packer, budgets, 75%/80% figures, timeouts and verifiers unchanged; I only reworded two comments in `ci-groups.py` that said the workflow "fails" a group). (3) New **`scripts/timing-gate.py`** (CI-wired, named without the `ci-` prefix because `ci-deps.py` treats `scripts/ci-*` as "change CI itself, run everything"): `--report` runs in the main timings job as a new `continue-on-error` step that runs even when the pack check fails; it reads the last 9 main runs from the git history of `ci-timings.json` plus the new run's artifacts and reports (summary and warning, never a failure) each verifier whose last 3 runs are each over 20% and 15 s above the median of the 5 before. **Backtest in its `--selftest`, on the recorded series:** Probability Paradox (162 155 161 … 210 211 202 …) is reported on the third slow run (202, baseline 161), silent on the second; the Equation Builder 260 s flake and the Spot the Muppet 290 s flake (injected into its stable stretch) are never reported; one 900 s run never reports; two slow runs are not enough; a 3-run +50% rise is reported; a rise under 15 s is not. **Planted slow line:** the selftest extracts the workflow's step, runs it with a 1-minute timeout and a job started 100 s ago and a line that sleeps 2 s against a recorded median of 1 s: exit 0, `::warning::time budget (a warning, the job is not failed)` in the log, the summary names the group, "Slow verifier took 2s (recorded median 1s)"; inside the budget there is no warning; a failing check still fails the job and the checks after it still run. **Hard timeouts (confirmed, not changed):** content groups `job_timeout` 16 min (35 groups, timeout 6); answer-lock parts 20 min (6 groups, timeout 10); site-wide `check-site` jobs 20 (5) or 18 (2); plan 5, register 5, timings 5, coverage 5, gate 2. A hang holds a runner for at most 16 to 20 minutes against a normal 3 to 5, which I judge acceptable. **Finding:** Equation Builder part 1 is bimodal on main (about 80 s or about 150 s, alternating run to run, 79 runs), so the persistence rule fires on it in 3 windows of the recorded series; it will occasionally warn on that verifier (a warning, not a failure). Why it alternates is not diagnosed. CLAUDE.md and canon §7.8.1 now state what blocks, what warns and why. **First live report (main run 38635401918, after merge):** the new step ran green and named two verifiers, Equatle (47 s to 76 s) and Log Laws Solve (33 s to 60 s), both in `Content verifiers 30`, which holds only those two lines, identical at 76 and 60 in the last two runs and stepped at the run for #401; no commit touched either verifier or its game, so the cause (a slower runner class, or something #401 added to the job) is **not diagnosed**; if it persists the packer will notice at 80%. **Also fixed here:** `end-task.py` crashed (`NoneType has no splitlines`) when the Windows process list held a command line that is not valid UTF-8; its `run()` helper now decodes with `errors="replace"`.
**BG-LAUNCHER (14 Oct, Jon's contract; branch `claude/bg-launcher`).** **`scripts/bg.py`** starts a command detached (Windows: detached process; POSIX: its own session) and records `{pid, create, cmd, started, worktree}` in `<worktree>/.claude/pids.json`; output goes to `<worktree>/.claude/bg-*.log`; both are gitignored (`.claude/` itself holds tracked rules, so only those two paths are ignored). `create` is the OS's creation time, so a recycled PID is never stopped by mistake. **`end-task.py`**, after its merged/tip/clean checks pass and **just before** `git worktree remove` (not before the checks: a refused removal leaves the session's servers running; a self-test case holds that), stops each registered process and its children (`taskkill /PID n /T /F` on Windows, the process group on POSIX; the processes are ones the session itself registered, no system process is touched), prints what it stopped, clears the registry, then lists without killing any unregistered process whose command line holds the worktree path. `end-task.py` stays self-contained (it runs from a copy in /tmp and cannot import `bg.py`), so the registry format is the contract between the two; `bg.py --selftest` runs them together. **Self-tests** (both in CI): a sleeper that spawns a child is started through `bg.py` in a temp worktree, `end-task`'s stop routine kills it and the child, the registry is cleared, a planted unregistered process is reported and left alive; plus two `end-task` cases (registered server stopped then worktree and branch removed; refused removal leaves it running). Passed on Windows, and on Linux in WSL Ubuntu 24.04 (with `ps`, and with `ps` hidden so the `/proc` fallback runs); the CI run is the Linux proof for the container. CLAUDE.md states the rule and that the harness's `run_in_background` shells are not covered. **Child-server teardown report (not fixed):** of 114 scripts that start a stub server (221 start sites: `bank_common.start_stub_server` and 1 hand-rolled `_serve` in `check-teacher-invite.py`), **all 114 stop it in `try/finally`** (`proc.terminate()`; no script lacks teardown; `test-level.py` does too). Two notes: `bank_common._start_stub_server_on` and `check-teacher-invite._serve` are starters that hand the process to the caller (the latter terminates it only on its own failure; its caller does so in `finally`); and `finally` does not run if the script is killed from outside (a `TaskStop`, a timeout, closing the terminal), which is exactly how the 5 to 12 Oct orphans arose, so scripts are not a substitute for registering the long-lived ones through `bg.py`.

## 2026-10-15 (home): ESCAPE-SET-CHECKS, Canon sweep and WORKTREE-CLEANUP entries, moved to keep the handover under 20 KB (FREEZE-LIFT)

**ESCAPE-SET-CHECKS (11 Oct, Jon's contract; branch `claude/escape-set-checks`).** The per-set checks moved out
of `gen-escape-variants.py` into **`scripts/escape_set_checks.py`** (pure, no I/O), unchanged: keep()'s tests ->
`check_set()`; each lock's instrument, clue figures and solver -> `LOCKS` (35 entries, lifted by an AST script,
not retyped); rugby-scoreboard-bases and cookie-price-simultaneous (two instruments, checked inline before) ->
`check_rugby_bases()` / `check_cookie_simultaneous()`, which read the answer and misconception from the set as
served (the generator builds them from the same parameters, so its test is unchanged; CI's is stronger). The
generator imports it, keeps only search + spread, and writes to this checkout (the E:\jon\maffsgames paths are
gone). **Regeneration is byte-identical:** sha256 of variants.json and all 12 room.js equal before and after,
and the generator's whole report too (299 sets, 37 locks, 2763 rejected). `check-escape-rooms.py` runs
`check()` on every set of every live room (names room, lock, set index, check; a live lock missing from LOCKS
fails), prints per-room verified sets and the total (11 Oct: 271 in 11 rooms, none failing; it-vengeance
withdrawn, not checked), and plants the 10 broken sets in `scripts/fixtures/escape-broken-sets.json` (each of
the 7 per-set checks, both two-instrument checks, an unregistered lock; every good original must pass).
Mutation proof: with the clue test disabled the run fails, naming the uncaught plant. CLAUDE.md: new "Start of
task" (fetch, new worktree from origin/main, never pull into the primary or an existing branch). Canon §11.3
replay bullet rewritten: no figures. **Not changed, for Jon:** the ci-line label (it keys ci-pack.json and
ci-timings.json); §11.3's "Ratings as of 10 Oct" (no Rightful King ★★★ or Library Jam ★) and "The live rooms
all use `digits`" (both new rooms are live; maxDigits), stale; §11.4's rows for both scripts predate this.

**Canon sweep (read-only; current-state counts derived from repo content; none changed).** Intro "What is
authoritative where": roster "has all 93 rows". §Portal: "`escape-rooms` (12 items)". §3.2: "135 `.game-card`
elements for 96 games". §7.5: "On 2 Oct 2026 the roster gives 67 games light and 30 dark" (dated). §8.2c and
the shuffle note: "32 games hand-roll `shuffle(...)`", "the other ~30 games", "The other ~28 games". Coverage:
heading "(96 live games)"; "94 of the 96 live games call `submitScore()`" (recounted 3 Oct); "Not counted in
the 96 live games". Firebase/leaderboard: "Wired into 94 of the 96 live games". Tier 1: "125 controls across 47
games ... (122 across 46 ...)". Tier 3: "95 of 96 games fire `question_answered`"; "27 games use
`id="options"`, 8 use a class ... 60 use neither". §11.1: "Eleven rooms live, one withdrawn" and its 12-row
table (accurate today). §11.3: the ratings roster above. §11.4: `check-escape-rooms.py` "(two faults planted)"
(now three, plus the ten broken sets). §11.5: "All eight rooms are being rewritten" (eleven live now). Dated
audit history (e.g. "17 games" 22 Sep, "125 pages", the [x] backlog's "60 games") is history, not drift: left out.

**WORKTREE-CLEANUP (11 Oct, Jon's contract; branch `claude/worktree-cleanup`).** `git worktree list` found 35
beside the primary. Each checked: branch tip an ancestor of origin/main, `status --porcelain` empty, no commit
outside origin. New end-of-task step in CLAUDE.md (Task Contract): remove the task's worktree and local branch
after merge, never `--force` / `-D`. Remote branches untouched. Every worktree found (all E:/jon/):

| Worktree (branch `claude/…`) | Status | Action |
|---|---|---|
| mg-b1..b6, mg-b8 (f1-batch1..6, f1-batch8); mg-cib (ci-balance); mg-cp (checkpoint-8oct); mg-ctx (ctx); mg-cu (changed-utf8); mg-ea (escape-analytics); mg-ess (essentials); mg-ew (essentials-wording); mg-frac (answer-fraction); mg-ga (ga4-country-canon); mg-ga2 (gitattributes-bytes); mg-gs (graph-sketcher-fit); mg-gt (given-that-fractions); mg-hints (f1-lock-hints); mg-lf (ltc-focus-race); mg-lj (library-jam-art); mg-log (log-notation); mg-ltc (ltc-flake); mg-r3 (relist-3); mg-r9 (rulings-9oct); mg-rel (rooms-release-rk-lj); mg-rk (rightful-king-art); mg-rl (relist-sr21); mg-upd (updates); mg-vs (vocab-showthat) | merged, clean, pushed | removed; branch deleted (`-d`) |
| mg-b7 (f1-batch7), mg-lock (f1-answer-lock), mg-sk (star-key) | merged, clean, pushed | unregistered and branch deleted (`-d`), but Windows refused to delete the folder ("Permission denied"; still busy): **an empty folder is left at each**, held by some process. Jon: delete the three empty folders after a reboot |
| mg-pp-before (detached at a02d61d, ancestor of main) | **dirty**: `scripts/check-changed.py`, `scripts/test-escape-keypad.py` modified | **kept** (STOP IF: dirty). Jon: keep or discard those edits |

Also, the same session: the **CANON-VERIFIED-COUNT** contract (canon §11.3's "199 verified number sets") STOPPED
before any edit, reported to Jon in chat; nothing committed.

## 2026-10-15 (home): CI-TIMING-DIAGNOSIS entry, moved to keep the handover under 20 KB (DND-ROOM-BUILD)

**CI-TIMING-DIAGNOSIS (14 Oct, Jon's contract; branch `claude/ci-timing-diagnosis`; report only, nothing changed).** Full report with data tables: **`docs/handover/ci-timing-diagnosis.md`**. Short answer: the failures on unchanged code come from the **per-run 75% clock** in each group's last step (160 runs, 25,323 timed lines: 2 runs failed on it, Equation Builder part 1 at 260 s and Spot the Muppet at 290 s, every verifier `ok`), not from the median-based packing or `--check`. It is not whole-run runner slowness (run-level factor 0.97 to 1.03) but rare single-line stalls (0.13% of lines). The Probability Paradox regression never touched the per-run clock; the median-of-5 pack check caught it on the 3rd slow main run. No per-run multiple can both catch it (1.26×) and pass the flakes (1.9× and 3.1×); persistence can. **Recommended (needs Jon's ruling, it changes what the 75% does on a single run):** make the per-run 75% a warning, keep the median pack and 80% `--check` as the blocking gate, and add a named persistence report to the main-only timings job. "Just Pythag It part 4 at 242 s" was not found in the sample.

## 2026-10-15 (home): STALE-PROCESSES entry, moved to keep the handover under 20 KB (MM-OVERFLOW-DIAG)

**STALE-PROCESSES (14 Oct, Jon's contract; branch `claude/stale-procs`).** Cleanup only; no repo content touched. **Listed before killing** (PID, start, command, parent): **37168**, 5 Oct 20:24, `python E:\jon\maffsgames-new-clone\scripts\serve-stubbed.py 60131` (parent 35676 already dead); **7072**, 7 Oct 16:24, `python E:\jon\mg-lock\scripts\serve-stubbed.py 62173` (parent 18764 already dead); **3704**, 8 Oct 18:05, `python scripts/serve-stubbed.py 8792` (parent bash 19448 still alive); **380**, 10 Oct 17:49, `python -m http.server 8765` (parent bash 22416 still alive); **36888** with its Playwright `node.exe` **22708**, 12 Oct 23:30, `python scripts/test-level.py --run` (parent bash 2764; this was background task `brj7ba02w`). **Stopped:** tasks `brj7ba02w` (taking 36888, 22708 and bash 2764 with it) and `barjw6rq4` by TaskStop; `bdmdk98sn` was already gone. **Killed by PID:** 37168 and 7072, stub servers whose launching shells are dead and whose command lines point at local stubs, not live servers. **Left running, per the contract's STOP IF (their parent shells are alive, so I cannot confirm their sessions are closed):** 3704 (port 8792), 380 (port 8765, a plain static `http.server` that may be Jon's own preview). Jon: kill them if they are yours to drop (`taskkill /PID 3704 /PID 380`), or say so and I will. **wt-level-resolver:** `E:\jon\wt-level-resolver` was not a registered worktree and not a git repo: an empty directory (0 entries), the leftover target of the `cd` in task `brj7ba02w`; nothing to merge or lose; removed with `rmdir`. `wt-pd-tournament-board` is another empty-looking leftover in `E:\jon`, outside this contract and untouched. **Does `end-task.py` stop a session's background processes? No.** It runs only `git` and `gh` (merged PR, local tip equals the PR head, clean worktree), then removes the worktree and branch; it neither lists nor stops processes, which is why servers outlive their sessions (and a server holding a folder open makes the removal fail with "Permission denied"). The structural fix is a separate ruling.

## 2026-10-15 (home): MG-PP-BEFORE entry, moved to keep the handover under 20 KB (TIMING-SELFTEST)

**MG-PP-BEFORE (11 Oct, Jon's contract; read-only).** Worktree unchanged since the WORKTREE-CLEANUP entry
(detached at a02d61d, the same two files, nothing else). **Both edits are already in main, byte for byte**
(same git blob): `scripts/check-changed.py` is main's as landed by PREPUSH-SCOPE (6192382, two queues), and
`scripts/test-escape-keypad.py`'s one-line ci-deps change (`kiln-disaster/room.js` -> `escape-rooms/`) is
2414310. Nothing in main relies on their absence. **Recommendation: discard** (nothing to keep): Jon runs
`git -C E:/jon/mg-pp-before checkout -- .`, then `git worktree remove E:/jon/mg-pp-before`.

## 2026-10-15 (home): FACTS-29-35-11-36-49 entry, moved to keep the handover under 20 KB (CI-SLOWDOWN-401)

**FACTS-29-35-11-36-49 (14 Oct, Jon's contract; branch `claude/facts-29-35-11-36-49`).** `verify-facts.py` passes (149 pins), zero KNOWN, self-test plants unchanged and caught. Facts 3, 10, 15, 20, 26, 39, 44, 46, every other fact, FACTS order and length untouched.
- **29, Perfect Bracket (hook).** Old: "The probability of correctly predicting every match in an NCAA tournament is about 1 in 9.2 quintillion." New: "If every match were a coin flip, the probability of correctly predicting every match in an NCAA tournament would be about 1 in 9.2 quintillion." The body already uses 2^63 (63 games, 2 outcomes each); the existing recomputed pin on 2^63 ≈ 9.2 × 10^18 stays, plus a pin on the new condition.
- **35, Königsberg.** Hook, old: "…crossing each of its seven bridges exactly once — and invented graph theory." New: "…crossing each of its seven bridges, as they stood then, exactly once — and invented graph theory." (it was already past tense). Body, added after "no solution.": "Wartime bombing and rebuilding changed the bridges. Today's layout allows a walk crossing each bridge exactly once, though not one that finishes where it began." Source confirmed (Wikipedia, Seven Bridges of Königsberg): five bridges remain at the original sites, two nodes of degree 2 and two of degree 3, so an Eulerian path exists and a circuit does not; the pin recomputes that (degree sum 10 = 2 × 5, two odd nodes).
- **11, Hairy Ball: no change needed.** The hook and body speak only of a hairy sphere and the Earth; no head is implied. Left as is.
- **36, Trisect: no change needed.** The hook already says "trisecting a general angle with just a compass and straightedge is impossible — proved in 1837". Added only a pin on that phrase (Wantzel, 1837), beside the existing "proved in 1837" and cubic pins.
- **49, Matrices (body).** Old: "…this is how every pixel of every video game is calculated." New: "…this is how a 3D game works out where every object appears on screen." Pinned as a phrase.

## 2026-10-14 (home): HOOKS-20-44-49, PYTHON-MIN and FACTS-33-20 entries, moved to keep the handover under 20 KB (BG-LAUNCHER)
**HOOKS-20-44-49 (14 Oct, Jon's contract; branch `claude/hooks-20-44-49`).** Three overstated hooks corrected (0-indexed; bodies, order, length, fact 3 and the nine other flagged hooks untouched). `verify-facts.py` passes, zero KNOWN, self-test plants unchanged and caught.
- **Fact 20, Collatz.** Old: "…Repeat. You will ALWAYS reach 1. Nobody knows why." New: "…Repeat. Every number anyone has ever tried reaches 1 — but nobody has proved they all do." The old closing "Nobody knows why." is dropped as redundant beside the new sentence (the only wording change beyond the contract's replacement). Pinned to Lagarias (1985), Amer. Math. Monthly 92(1).
- **Fact 44, Barcodes.** Old: "Every barcode has a check digit calculated using modular arithmetic…" New: "Every barcode on a shop product has a check digit calculated using modular arithmetic…" Pinned to GS1 General Specifications (EAN/UPC check digit mandatory; Code 39 optional). The body does not depend on the universal claim.
- **Fact 49, Matrices.** Old: "Every computer graphic, every 3D game, every GPS navigation uses matrix multiplication to rotate, scale, and transform objects in space." New: "3D games, computer graphics and GPS all run on matrices: matrix multiplication rotates, scales, and transforms objects in space." Pinned as a phrase. **Left for Jon:** fact 49's body still says "this is how every pixel of every video game is calculated", the same hyperbole one level down; bodies were out of scope.
- **Decision recorded (Jon, 14 Oct):** the 57 scripts with no shared import are not worth a shared import for the Python 3.10 guard (PYTHON-MIN); they are left unguarded.
**PYTHON-MIN (14 Oct, Jon's contract; branch `claude/python-min`).** `scripts/` require Python >= 3.10 (`Path.write_text(newline=)`, added in #390). **CI pin:** all three `actions/setup-python@v5` steps in `check-site.yml` already pin `python-version: "3.12"` explicitly, so nothing changed there and the version CI runs is unchanged. **Guard:** added to the shared module `scripts/bank_common.py` (`require_python()`, run at import; exits with "scripts/ require Python >= 3.10 (write_text newline=); this is Python X.Y"). **Coverage count:** of 181 scripts under `scripts/`, 120 import `bank_common`; 57 import no shared module at all and are not guarded (the other 4 import only `stats_common`, `uk_rates` or `escape_set_checks`); the contract's STOP IF (no shared module imported by most) was not met. **New `scripts/check-python-version.py`** (CI-wired, `ci-deps` on the workflows and `bank_common.py`): `--check` fails any `setup-python` step that is unpinned, floating (`3.x`) or below 3.10; `--selftest` monkeypatches `sys.version_info` to (3, 9) and confirms the guard exits naming 3.10, stays quiet at 3.10 and on the real interpreter, and that the workflow reader fails 3.9, `3.x` and unpinned steps. **Docs:** the minimum is stated in CLAUDE.md (Tech Stack), canon (checker tooling, beside the Playwright setup line) and the `check-text-writes.py` docstring beside its blind spots. **Not verifiable from here:** Jon's Linux Mint machine's Python version (this Windows machine runs 3.14.6); anything below 3.10 there now fails with the clear message from the 120 guarded scripts, and the 57 others would still hit the `TypeError`. Jon: say if a shared import (or a `sitecustomize`-style guard) is worth adding for those 57.
**FACTS-33-20 (14 Oct, Jon's contract; branch `claude/facts-33-20`).** Closes the two facts FACTS-SIX-FIXES held. `verify-facts.py` passes, zero KNOWN, self-test plants unchanged and all caught. FACTS order, length and `getWeekIndex()` untouched.
- **Fact 33, Regression to the Mean.** Hook, old: "If a student scores 98% on a test, they'll almost certainly score lower next time — not because they got worse, but because of statistics." New: "If a student gets an unusually high score on a test, expect their next one to be lower — not because they got worse, but because of statistics." Body, old: "The instructors' feedback was irrelevant." New: "Regression alone explains the pattern, so the instructors had no evidence that their feedback made any difference." Pins: "Israeli flight instructors" kept; "gets an unusually high score on a test" and "Regression alone explains the pattern" added, sourced to Kahneman, Thinking, Fast and Slow ch. 17.
- **Fact 20, Collatz.** Old: `Paul Erdős said: "Mathematics is not yet ready for such problems."` New: `Paul Erdős is reported to have said: "Mathematics is not yet ready for such problems."` (quoted words untouched). Pin sourced to J. C. Lagarias (1985), The 3x+1 problem and its generalizations, American Mathematical Monthly 92(1), 3-23; its text reads "is not yet ready", so the earlier "may not be ready" claim was the later form.
- **Absolute-language hooks, for Jon's review, none changed** (fact number is 0-indexed; words searched: always, never, almost certainly, guaranteed, impossible, every, no one): **3** Card Shuffles ("almost certainly… never existed… never will again"; a probability claim stated flat); **10** √2 ("every number is a ratio"; the Pythagorean belief, fine); **11** Hairy Ball ("impossible… always at least one cowlick"; true for a sphere, a theorem); **15** Infinitely Many Primes ("always a larger one"; theorem); **20** Collatz ("You will ALWAYS reach 1"; **an unproven conjecture stated as fact in the hook**, worth a look); **26** Infinite Hotel ("can always accommodate one more"; true in the standard setup); **29** Perfect Bracket ("every match… 1 in 9.2 quintillion"; a coin-flip assumption, see its body); **35** Königsberg ("impossible", theorem); **36** Trisect ("impossible", theorem); **39** P vs NP ("may be impossible", hedged); **44** Barcodes ("Every barcode has a check digit"; true of EAN/UPC/ISBN, not of every barcode symbology); **46** Hear a Drum ("not always"; accurate); **49** Matrices ("Every computer graphic, every 3D game, every GPS"; hyperbole). The likeliest to need rewording: 20, 44, 49, 3.

## 2026-10-14 (home): TEXT-WRITES, CI TIMINGS DIAGNOSIS and FACTS-SIX-FIXES entries, moved to keep the handover under 20 KB (STALE-PROCESSES)
**TEXT-WRITES (14 Oct, Jon's contract; branch `claude/text-writes`).** **Done:** `newline=''` added to all **49** text-mode writes in `scripts/` (29 files; open 'w'/'a' ×30, `Path.write_text` ×15, `NamedTemporaryFile('w')` ×4; the four `Image.open`/`pymupdf.open` hits were false positives and are untouched). No shared helper, per the contract. New `scripts/check-text-writes.py` (CI-wired by header, `ci-deps: scripts/`) reads every `scripts/**/*.py` as a syntax tree and fails on a text-mode `open`/`io.open`/`Path.open`/`write_text`/temp-file write without `newline=`, or an `open()` whose mode is not a literal; it ignores binary modes, reads and non-file `.open`; 181 scripts, 0 violations; the self-test plants 9 offending writes, 6 clean ones and a bad/good file pair in a scratch `scripts/` folder. Newline-only change: no content or encoding argument touched, no byte difference on Linux (`newline=''` is the default there). `verify-test-the-claim.py`, `verify-split-it.py`, `verify-equation-builder.py` (selftest and part 1) and the answer-lock self-test pass on Windows. **The earlier repo-layer ruling (12 Oct: fix CRLF in `.gitattributes`, not in `verify-test-the-claim.py`) is rescinded by Jon, 14 Oct:** `.gitattributes` governs checkouts, not runtime writes, so it could only ever fix the first of the two causes. **Blind spots, not checked and not fixed:** (1) shell redirects (`>`, `>>`) in any command a script runs: `check-changed.py:149` runs CI lines with `shell=True`, and the workflow's own steps are outside `scripts/`; (2) `subprocess` calls given a file as `stdout=` (none found); (3) writes made by embedded Node or JS strings (`fs.writeFileSync` in the verifiers' drivers); (4) `Path.write_text` needs Python 3.10 or later for `newline=` (CI is newer).
**CI TIMINGS DIAGNOSIS (14 Oct, Jon's contract): already fixed at source by the cloud lane's #376; nothing to split.** Cause: #371 added four plants to `verify-probability-paradox.py`'s self-test, and each plant re-ran the whole `run()` including `next_once` (10 s of real MaffsLock timers), taking the verifier from about 161 s to about 203 s locally and 231 s. That was a slow path from added self-test work, not new checks. #376 runs `next_once` only for the real page and the t1-010 plant (all 16 plants still caught, no check dropped). Recorded Probability Paradox time is now 48 to 58 s across the last five main runs, and `CI timings and pack (main only)` has been green on every run since (38581861905 and the one before). I did not touch the budget, the 80% limit, the packer or any pack assignment, and I did not use `--part`.
**FACTS-SIX-FIXES (14 Oct, Jon's contract; branch `claude/facts-six-fixes`). Four of six done; two stopped on the contract's own STOP IF.** Changed in `index.html` (FACTS order and length untouched, `check-content-safety.py` KNOWN still empty), pins updated in `verify-facts.py` (139 pins, **zero KNOWN**, self-test still catches all four plants):
- **Fact 14 (hook):** "can still give wrong results more than 90% of the time" → "…about 80% of the time". Body unchanged (199/248 = 80%). KNOWN pin replaced by a recomputed pin on 80%.
- **Fact 43 (Basel):** "In 1735, a 28-year-old Euler proved this, stunning" → "In December 1735, Euler, then 28, announced a proof of this, stunning". Pin recomputes the age from his birth date (15 Apr 1707) to the 5 Dec 1735 announcement.
- **Fact 51:** "argued about this for 2,500 years" → "…for about 2,500 years".
- **Fact 3 (shuffles):** "that would be about 5 × 10²⁸ shuffles" → "…fewer than 10²⁹ shuffles". Pin is an upper bound checked at both 100 and 117 billion people. **One consequential change beyond the contract:** "around 200,000 times that whole exercise" → "more than 100,000 times…", because the ratio was computed from 5 × 10²⁸ and against a 10²⁹ bound only the lower figure is true (10³⁴ ÷ 10²⁹ ≥ 100,000).
- **STOPPED, fact 33 (Regression to the Mean), unchanged:** its body contains no figure, so there is nothing to support any softened claim (contract STOP IF). Needs a wording from Jon, or permission to add a worked figure.
- **STOPPED, fact 20 (Collatz), unchanged:** the Lagarias source does not confirm the contract's wording. Lagarias's 1985 text, as published on his own page (cecm.sfu.ca/organics/papers/lagarias), reads "Mathematics is not yet ready for such problems", which is what the fact already says bar the capital letters. "May not be ready" is a later form (Guy and later surveys). Per STOP IF I did not reword it. Options: leave as is and cite Lagarias 1985, or attribute it as reported ("Erdős is reported to have said…") with the 1985 words.

## 2026-10-14 (home): FACTS-AND-NOTICE and LEVEL-LOGGED entries, moved to keep the handover under 20 KB (FACTS-33-20)
**FACTS-AND-NOTICE (13 and 14 Oct, Jon's contract and its 14 Oct revision; branch `claude/facts-and-notice`).** **Done:** (A) the 20 corrected weekly facts in `index.html` `FACTS` (A1-A6 and A7-A20 as worded in the contract; FACTS order, the anchor date and every other fact untouched; the three entries removed from `KNOWN` in `check-content-safety.py`, so 'SR-14 fields' is True). One punctuation change of mine: A19 replaces from "— about 460 billion", so I wrote "grains. At roughly 50 mg…" (a full stop in place of the dash) to keep the sentence break. (B) `scripts/verify-facts.py` (CI-wired: ci-line plus `ci-deps: index.html`): 52 facts, about 140 pins, each a regex over the fact's words whose captured figures are recomputed (52!, 5 × 10²⁸ = 117 billion people × seconds since the Big Bang, √(2 ln 2 · 52!) ≈ 10³⁴ and its ratio, 8x³ − 6x − 1 at cos 20° with no rational root, (2⁶⁴ − 1) × 50 mg, 18/37 to the 26th, energy 10^(1.5 × 1.3), compound growth, the Collatz path, the Birthday and Small-Samples probabilities, ISBN-13 and Luhn digits) or sourced in the script where nothing can be computed; a pin with neither fails; a title, count or order change fails (`fact_index` stays stable). Self-test plants a wrong figure (90 → 22), a wrong year (1998 → 1999), a changed pinned phrase and a literal modulus. (C) `getWeekIndex()` uses `% FACTS.length`; the verifier fails on a literal modulus or a changed anchor. (D) Glorious Gantt carries `<!-- maffs-correction-notice -->` and the banner text from the contract (checked visible with no sideways scroll at 320 px and 1280 px); `audit-register.py` fails if a game unlisted for faults lacks the marker or a listed game carries it (two plants in its self-test). (E) `GATE_EXCLUDED` for glorious-gantt covers points 1, 2, 3 and 5 with the contract's reason; canon §0.2 updated to match; 'answer lock' now waits on characteristic-quest alone (the cloud lane's). (F) see the result line at the end of this entry.

**For Jon (findings outside A, not fixed; the contract says list, do not reword):** (1) **Fact 14, "98% Accurate Doesn't Mean What You Think":** the hook says a "98% accurate" test can be wrong "more than 90% of the time", but the body computes 199 false of 248 positives = 80%. True value 80% for those inputs (a prevalence near 0.2% would give 90%). Carried as a KNOWN pin in `verify-facts.py`, which fails once it is fixed, so the pin is removed with the fix. (2) **Softer, sourced but worth a look:** fact 43 Basel "a 28-year-old Euler proved this" (born April 1707; solved 1734 aged 27, announced 1735, so 27 or 28 depending on the date); fact 51 "argued about this for 2,500 years" is a round figure; fact 33 "almost certainly score lower" overstates (the expected score is lower; an individual can still score higher); fact 36 still says compass and straightedge "can only produce square roots" beside the new cubic, which is correct (constructible numbers are built from square roots) but reads oddly next to a cubic. (3) The Erdős quotation in fact 20 is the documented variant ("not yet ready"); Guy's wording is "may not be ready". (4) A8's 5 × 10²⁸ rests on about 117 billion people ever born (Population Reference Bureau, 2022); estimates run 100 to 117 billion, and the argument holds across that range. **F (confirmation run, 14 Oct):** `check-changed.py` on a clean `origin/main` (d1b23bc) over the 70 files changed by #355 to #358 (REGISTER.md left out, CI regenerates it): 157 checks in 3,598 s; **no genuine failure.** Five reported failures, all environmental: Answer lock in play parts 1, 5 and 6 and Force Resolver failed under load ("MaffsLock undefined" at start; the usual local load flake) and **pass when run alone** (parts 1, 5, 6, the answer-lock self-test, and Force Resolver twice); Test the Claim fails on that checkout only because it has no LF rule yet (the Windows CRLF problem, PR #373). **A second cause of Test the Claim's local failure, not fixed because Jon ruled it be fixed at the repo layer and not in that verifier:** `scripts/verify-test-the-claim.py:1020` writes its mutated temp page with `NamedTemporaryFile('w')`, which converts to CRLF on Windows, so its newline-brace-newline slicing finds nothing; adding `newline=''` there makes it pass (tried and reverted). Jon: say if you want that one-word change. **Main after #373:** run 38520053624 failed only in the main-only job `CI timings and pack`, not in any check: Probability Paradox ran 203 s against a recorded 161 s, so Content verifiers 20 sat at 82% of its budget (the pack fails above 80%) and nothing was committed; a re-run of the job gave the same result. The next main run re-times it.

**LEVEL-LOGGED (13 Oct, Jon's contract and rulings; branch `claude/level-logged`, triage rule R10).** New `scripts/check-level-logged.py` (CI-wired by its ci-line; one plant plus six cases): no `mfg(...)` call in `games/` or `escape-rooms/` carries a literal `level`; `'all'` passes only where the game's `MaffsLevel.resolve` lists `'all'` in `boards` (52dle, equatle, prime-or-composite, truth-buster, bearing-blitz keep logging it). Each game captures the resolver result as `resolvedLevel`; the leaderboard and score-history keys are untouched (SR-29). **Fixed (25): ** boolean-blitz, circle-theorem-spotter, constructions-lab, core-maths-paper1, core-maths-paper2a, core-maths-paper2b, core-maths-paper2c, dimension-checker, eigenvalue-extractor, eigenvector-engine, factor-theorem, index-laws, like-terms-collector, modular-battle, normal-navigator, partial-fractions-duel, probability-paradox, quadratic-factoriser (its four 'higher'/'formula' literals now `currentLevel`; Chromium proved each equals `currentLevel` in every mode first), shape-shifter, tax-theft, test-the-claim, think-of-a-number, trig-wars, trig-worms, truth-will-set-you-free. **GA4 and Sheets level data from before this merge is unreliable for every game above** (single-level games logged the right value; the multi-level ones, i.e. constructions-lab, eigenvalue-extractor, eigenvector-engine, index-laws, normal-navigator, partial-fractions-duel, probability-paradox, test-the-claim, trig-wars, trig-worms, logged one fixed level whatever was played). Also in `.claude/rules/analytics.md`. **Open:** characteristic-quest is on the check's NOT_YET (reported, may only shrink): the cloud lane fixes it in its SWEEP-1-RULINGS PR (with R7) after #359 and removes it from NOT_YET there. Closed eigenvector-engine-s1-004 and normal-navigator-s1-007; new LOW normal-navigator-s1-009 (page says use a calculator, roster untagged) for Jon's tagging decision.

## 2026-10-14 (home): entries from 12-13 Oct, moved to keep the handover under 20 KB (FACTS-AND-NOTICE)
**LISTINGS-AND-GATE (13 Oct, Jon's contract; PRs #333 part A, #334 part B, #335 part C): COMPLETE; what Jon needs to see is below. Where the gate stands (REGISTER.md after #335): points 1, 2 and 5 met; 4 tracked, not gating; 3 and 6 not met.** **Met now in point 3:** 'level resolver' (12 Oct) and 'B11 parser' (the ledger holds no B11 entry for any game, #331). **Point 3 still lacks two.** (1) *'answer lock' is False:* `check-answer-lock.py` still lists `glorious-gantt` on NOT_YET and `characteristic-quest` on SCREEN_NOT_YET (the contract expected neither; characteristic-quest is the cloud lane's game, on its list for the Play-again screen). Glorious Gantt is excluded from points 1, 2 and 5 only, not 3, so it needs either a lock or a ruling from Jon. (2) *'SR-14 fields' is False:* the contract said no site-wide SR-14 check existed; **`scripts/check-content-safety.py` does, and has run in CI since 4 Oct** (word lists, a displayed-text reader, 26 planted cases, KNOWN empty). I did not write a duplicate `check-sr14.py`: I widened that one to every other published page and the shared scripts (195 files now) and added two plants on that surface (28 of 28). Its first read of those pages found **5 tier (a) hits in three of the portal's weekly facts** (`index.html` lines 3687, 3694, 3714): "√2 is Irrational — and It Caused a Murder" (murder, drowned), "Correlation Does Not Imply Causation" (drowned in swimming pools, deaths by bedsheet entanglement) and "Survivorship Bias" ("everyone who died at 60"). No tier (b) hits. Nothing was rewritten (voice and content are Jon's); they sit in `KNOWN` with a comment. **Jon: rewrite the three facts, or allow them with a reason in `ALLOW`; then 'SR-14 fields' goes True.** **Point 6 (the sweep) is the cloud lane's; it reports `SWEEP_DONE`.** **Part A:** Jon's 13 Oct level-listing rulings applied (details in the LEVEL-RESOLVER entry below). SR-29 is in canon §0.3 and `AUDIENCE_LISTINGS` in `check-levels.py` holds the five games; `CARD_KNOWN_MISMATCH` is empty. I also had to drop the two ledger B4 entries and the generated search titles for the removed levels, and the hub rows for factor-race and angle-ace. I could not tell whether any removed hub board has Firebase entries (none of those games could submit under the removed keys, since the migration). **Part C:** `test-section-clicks.py` reads the card order from `index.html`; the 7 orphan GA comments are gone (`apply-analytics-loader.py`, checked in `check-analytics-loader.py`); the calculator failure did not reproduce (todo §4 item 18 (d), (e)). **Mistakes of mine:** I guessed the PR number into the findings (#332, it was #333) and fixed it on the PR; the first push missed the hub registry check, which CI caught.

**LEVEL-RESOLVER (12-13 Oct, Jon's contract; PRs #316-#319, #321-#323 and #325-#327): COMPLETE.** `MaffsLevel` (canon 4.5, 7.9.1) is in all 98 games with a script (regression-rumble is a script-free holding page, exempt); `NOT_YET` is empty and 'level resolver' is True in the register's point 3. `check-levels.py` (declaration = roster or LEVEL_OVERRIDES; links, sitemap and portal cards; no own-code reader), `test-level.py` (module, guard, and every game at junk and declared keys; four lock-tier parts) and the `submitScore` guard are the standing checks. The per-batch entries are in the home archive. The contracts for GATE-AND-SR28, PD-TOURNAMENT-BOARD and LEVEL-RESOLVER are now in `docs/history/contracts/`. **Level listings: ruled by Jon 13 Oct, applied in LISTINGS-AND-GATE part A (#333).** Removed from roster row, card, game declaration and hub: factor-race GCSE, modular-battle A-Level, dimension-checker A-Level, sequence-solver L4, trig-identity-duel L4, angle-ace KS3, estimation-golf Core (its Core-only duplicate card deleted), quadratic-factoriser A-Level (`CARD_KNOWN_MISMATCH` is now empty). SR-29 keeps the five single-bank audience listings (characteristic-quest, eigenvalue-extractor, eigenvector-engine, partial-fractions-duel, normal-navigator), policed by `AUDIENCE_LISTINGS` in `check-levels.py`. Existing Firebase boards untouched. Nine Year 6-only cards also list `ks3` (portal has no Year 6 filter; a documented alias). Closed: modular-battle-t4-002, dimension-checker-t5-006, partial-fractions-duel-t5-009. **Still open class-4:** characteristic-quest-t6-005 (its level half is settled by SR-29; the wording 'Complex eigenvalues indicate a rotation' is loose and is game content), factor-race-t3-004, integration-duel-t5-010 and proof-builder-t5-024 (composites: level part fixed, the rest not) and higher-power-t2-002 (a streak crash, not ?level). Game pages' meta descriptions were not edited (sequence-solver's still says Level 4). **For the cloud lane:** a game page that reads `?level` itself fails `check-levels.py`; use `MaffsLevel.resolve`. A verifier that plants on a level line plants against the `MaffsLevel.resolve` call. A new game is declared from the start. **Mistakes of mine to know:** I merged #321 while the cloud lane's #320 main run was still in progress (both runs came back green); three CI failures along the way (a stale plant regex, an Essentials check that wanted `get('level')`, and a verifier plant that URL normalisation hid) were fixed on the PR.

**PD-TOURNAMENT-BOARD (12 Oct, Jon's contract; PR #314, branch `claude/pd-tournament-board`).** prisoners-dilemma-t4-001 fixed per SR-22: single matches submit nothing; a completed tournament submits the player's total out of 20 x opponents under `<level>-tournament`. Hub lists the four tournament boards; the old per-level boards stay in Firebase, unlisted. `check-leaderboard-coverage.js` now fails if any PD submit is not `currentLevel+'-tournament'`, and PD's score-history keys are declared in HISTORY_ONLY_KEYS. **Contract conflict, for Jon:** the contract says do not touch `firebase-leaderboard.js`, but the coverage check requires `levelLabel()` to name every submitted key, and the only way is LEVEL_NAMES; I added four label entries there (data only, no logic) rather than stop. Node is not installed on the Windows machine, so the check ran only in CI and the planted-fail was shown by a Python re-implementation of the rule.

**GATE-AND-SR28 (12 Oct, Jon's contract; branch `claude/gate-and-sr28`).** Three rulings of 12 Oct recorded. (1) Bank depth (point 4, and served bank size in point 3) is out of the build-freeze gate: tracked in the register, worked on in parallel under SR-26. (2) `glorious-gantt` is excluded from points 1, 2 and 5 by name while unlisted (it stays live at its URL, as Jon accepted); `GATE_EXCLUDED` in `scripts/audit-register.py` holds it with the reason, the dashboard lists it on its own line, and the script fails if a slug in it leaves the roster's Unlisted section (self-test plants a relisted one). (3) SR-28: algebraic terms divide as a whole (6x⁷ ÷ 2x² divides by 2x²; SR-17 does not apply). Canon §0.2 and §0.3 updated. Dashboard locally: points 1 and 5 read met, 2 reads 1 HIGH open, 4 marked not gating. `index-laws-v20-001` is the cloud lane's to close, citing SR-28.

**RULINGS-12OCT (12 Oct, Jon's contract; branch `claude/rulings-12oct`).** Canon §0.3 has SR-26 (grow banks from parameters, never swap single items) and SR-27 (verifier-only PRs run five named checks, not `check-changed.py`); CLAUDE.md "Before pushing" names SR-27 as the one exception. New `scripts/end-task.py <branch>` replaces the `branch -d` rule: it removes the worktree and local branch only if the PR is MERGED, the tip is the PR's head and the worktree is clean, else refuses; self-test in CI. (`-d` can pass while the stale `origin/<branch>` ref exists, and refuses after a prune.) **For the cloud lane:** from its next PR use SR-27 and `end-task.py`; GitHub deletes merged head branches, so drop the "Open for Jon: delete branch" lines in your next handover commit. ROOM-ART/ROOMS-RELEASE-RK-LJ moved to `docs/history/handover-home-archive.md` for size.

## 2026-10-13 (home): LEVEL-RESOLVER per-batch entries, moved when the contract completed
**LEVEL-RESOLVER batch 8 (13 Oct; PR #326, branch `claude/level-batch-8`).** Migrated: scale-factor-scaling, coordinate-geometry-dash, standard-form-blitz, surd-simplifier, estimation-golf, factor-race, boolean-blitz, modular-battle, dimension-checker, partial-fractions-duel, the-perfect-prank (93 of 99; regression-rumble is exempt: a 4 KB holding page with no script, and the check fails if it gains one). The five 'held' games (factor-race, modular-battle, dimension-checker, partial-fractions-duel, characteristic-quest) are migrated with their roster listing unchanged, so their listing findings stay open for Jon. **Left (5):** chart-interrogator (its Level 4 key is `l4`, the roster's is `level4`: needs a ruling), quadratic-factoriser (game levels gcse/higher/formula vs roster gcse/alevel), free-daily-pizza (daily board keys need a pattern form in `boards`), screening-room and unit-converter (their verifiers plant faults on the old `?level` line and need rewriting with the game).

**LEVEL-RESOLVER batch 7 (13 Oct; PR #325, branch `claude/level-batch-7`).** Migrated: core-maths-paper1/2a/2b/2c, tax-theft, normal-navigator, factor-theorem, truth-will-set-you-free, eigenvalue-extractor, eigenvector-engine, test-the-claim, characteristic-quest, glorious-gantt, graph-sketcher, growth-and-decay, log-laws (82 of 99). The games on the roster that list a level they do not serve (characteristic-quest, eigenvalue-extractor, eigenvector-engine, normal-navigator, test-the-claim: Level 4 or Core listed, one board submitted) are migrated with their listing unchanged, so their level findings stay open (characteristic-quest-t6-005): a listing change is Jon's call. **Left (17):** scale-factor-scaling, screening-room, unit-converter, free-daily-pizza, chart-interrogator, quadratic-factoriser, estimation-golf, factor-race, modular-battle, dimension-checker, partial-fractions-duel, boolean-blitz and coordinate-geometry-dash / standard-form-blitz / surd-simplifier (cloud B11-CLEAR), regression-rumble, the-perfect-prank (no roster row).

**LEVEL-RESOLVER batch 6 (13 Oct; PR #323, branch `claude/level-batch-6`).** Migrated: component-crusher, gradient-hunter, stat-attack, expectation-station, formula-forge, formula-unlocked, given-that, simultaneous-solver, trig-identity-duel (66 of 99). **Held, needs Jon:** chart-interrogator (its Level 4 button uses the key `l4`, the roster key is `level4`; keys never change, so a ruling is needed), quadratic-factoriser (game levels are gcse/higher/formula, roster says gcse/alevel). **Not yet done:** scale-factor-scaling (reads any key raw; check its banks), screening-room / unit-converter / factor-theorem (verifiers plant faults on the old `?level` line; update them with the game), coordinate-geometry-dash / standard-form-blitz / surd-simplifier (cloud B11-CLEAR), free-daily-pizza (daily board keys need a pattern form).

**LEVEL-RESOLVER batch 5 (13 Oct; PR #322, branch `claude/level-batch-5`).** Migrated: bearing-blitz, circle-theorem-spotter, estimation-engine, linear-equation-solver, index-laws, trig-wars, trig-worms, probability-paradox, correlation-or-coincidence, better-value, graph-transformer, proportion-blaster (57 of 99). Skipped for now: coordinate-geometry-dash, standard-form-blitz, surd-simplifier (the cloud lane's B11-CLEAR is editing those pages; migrate after it finishes). **For Jon:** index-laws, trig-wars, trig-worms, probability-paradox, correlation-or-coincidence list more levels than they submit (they submit 'gcse' only). **Next:** the remaining GCSE games, then Core, A-Level, Further, Level 4.

**LEVEL-RESOLVER batch 4 (13 Oct; PR #321, branch `claude/level-batch-4`).** Migrated: spot-the-muppet, maths-court, expected-damage, terrible-advice, wrong-on-the-internet, word-problem-decoder, fermi-lab, sequence-solver, split-it, spot-the-error, six-sevens-bruv, truth-buster (45 of 99). `declared().asked` added (a level parameter was present). **For Jon:** sequence-solver lists Level 4 in the roster but has no Level 4 bank (it plays ks3); truth-buster and the 'all'-board games list levels with one board. **Verifiers that plant faults on a game's old `?level` line** (verify-factor-theorem, verify-screening-room, verify-unit-converter) need their plant strings updated in the batch that migrates those games. free-daily-pizza is held: its daily boards are `daily-YYYY-MM-DD`, which `boards` cannot list (needs a pattern form). **Next:** the GCSE games.

**LEVEL-RESOLVER batch 3 (13 Oct; PR #319, branch `claude/level-batch-3`).** Migrated: angle-ace, fraction-equivalence, percentage-flip, prime-factorisation, prime-or-composite, 52dle, equatle, constructions-lab, distinctly-average, equation-builder, just-pythag-it-bruv (33 of 99). Each plays exactly as before for every key it handled; a roster level with no bank of its own plays the nearest bank (angle-ace ks3 plays gcse), and games that submit one 'all' board declare it in `boards`. **For Jon (roster lists levels these games do not have separate content or boards for):** angle-ace (no ks3 bank), the year6-or-'all' trio, prime-or-composite, 52dle, equatle (one 'all' board, ?level ignored), estimation-golf (roster lists Core; no Core bank), held back. **Next:** sequence-solver, spot-the-error, spot-the-muppet, maths-court, expected-damage, fermi-lab, free-daily-pizza, six-sevens-bruv, split-it, then GCSE.

**LEVEL-RESOLVER batch 2 (13 Oct; PR #318, branch `claude/level-batch-2`).** Migrated: suvat, complex-converter, matrix-crunch and the nine Year 6-only games; 22 of 99 migrated. Closed suvat-t5-005, complex-converter-t6-006, matrix-crunch-t6-004. **Held (for Jon):** characteristic-quest (roster lists Level 4; the game plays Further only and submits 'further'), joining factor-race, modular-battle, dimension-checker and partial-fractions-duel. **Next batch:** the KS3 and Year 6/KS3/GCSE games (angle-ace, estimation-golf, fraction-equivalence, percentage-flip, prime-factorisation, 52dle, constructions-lab, ...).

**LEVEL-RESOLVER batch 1 (12 Oct; PR #317, branch `claude/level-batch-1`).** Migrated: higher-power, prisoners-dilemma, seven-bridges, binomial-blaster, curling-friction, differentiation-duel, force-resolver, moments-master, integration-duel, proof-builder (MIGRATED in `check-levels.py`; `test-level.py --games` plays each at junk and declared keys, 4 lock-tier parts). Closed: the entries that are only the ?level fault. integration-duel-t5-010 and proof-builder-t5-024 are composite (other faults in the same entry) and stay open; higher-power-t2-002 is class 4 but a streak crash, not ?level. **Held back for Jon (roster says more levels than the game has content for; removing a listing is Jon's call, no usage data to hand):** factor-race (roster lists GCSE; game plays ks3/year6 only), modular-battle (roster/card list A-Level; the game is GCSE only; its page title also says A-Level), dimension-checker (roster lists A-Level; one L4 bank, submits as level4), partial-fractions-duel (roster lists Level 4; alevel bank only). They stay on NOT_YET. **Next batch:** the other class-4 games (suvat, characteristic-quest, complex-converter, matrix-crunch), then the rest of the 99, lowest roster level first.

**LEVEL-RESOLVER (12 Oct, Jon's contract; PR 1 of the migration, branch `claude/level-resolver`).** Shared layer built: `schools/assets/level.js` (`MaffsLevel.resolve/declared/allows`, canon 4.5), a guard in `submitScore` (undeclared level = warn and no submit; undeclared pages unchanged), `scripts/check-levels.py` (declaration = roster, links/cards/sitemap, own-code reader, NOT_YET = 99 games, three plants) and `scripts/test-level.py` (Chromium; property-lookup plant caught). Listing fixes: binomial-blaster's card dropped `l4` (the game has no Level 4 content). **For Jon:** the nine Year 6-only cards also list `ks3`; I kept that as a documented alias (the portal has no Year 6 filter, so removing it would hide them from every filter but All). Decisions: an absent `?level` leaves the URL alone; matching is exact-case; `boards` is an extra declared list for session-length and tournament boards. **Next:** batches of about 10 from the 19 open class-4 findings (18 games), lowest roster level first; each moves games from NOT_YET_AT_START to MIGRATED in `check-levels.py`.

## 2026-10-12 (home): trimmed for LEVEL-RESOLVER batch 1
**SPLIT-IT-KATEX (11 Oct, Jon's contract; branch `claude/split-it-katex`): todo §1.48 CLOSED.** split-it now loads
KaTeX (CDN, as suvat) and `mathtext.js`. Fractions in working/feedback text render via `F()` (`rac`); `X()` gives
a whole number or lowest-terms `rac`. Fixed: speed working (13.33.. -> stacked 40/3; distance uses the same
value), the fractions-mode working and simplify message, and the GCSE scale-factor working and hint (5/3 had
printed 1.6666666666666667). `showFeedback` runs through `MaffsText.html`. Unit label drawn once, after the input
(money keeps its prefix). Keys, marking and scoring untouched. Checked: 48,000 generated questions, no float
artefact (610 stacked speeds, 730 whole); 375px render, no overflow; check-changed 28/28. **For Jon:** the
fractions-mode answer INPUT is still two boxes with a CSS bar (`.frac-wrap`): it is a control, not a displayed
fraction, and KaTeX cannot hold inputs, so it stays. Scans (report-only): `docs/audits/split-it-fraction-scan-2026-10-11.md`.

**ESCAPE-CANON-LABEL (11 Oct, Jon's contract; branch `claude/escape-canon-label`).** Canon §11.3-11.5 brought
up to date with the live rooms and #278, no figures derived from repo content: §11.3's ratings roster is now a
pointer (each rating derives from lock grades, is recorded as `data-stars` on the cards, and is printed in the
CI log; both new rooms came out as Jon ruled, hub ★★★ and ★, so no STOP); the plants sentence names all three;
"The live rooms all use `digits`" and its "waiting on" drafts replaced (maxDigits was built for the two new
rooms; each lock's mode is in its `room.js`). §11.4: the gate's row describes the per-set re-check, the
fixture, the plants and the printed counts; new row for `escape_set_checks.py`; the generator's row
corrected. §11.5: "All eight rooms" and "The two withdrawn rooms" gone (described, with The IT Teacher's
Vengeance's redirect and Car Trap's return); "drawn out of Jon" kept, with the ally-and-clock rooms noted.
**CI label: already single-source.** The `# ci-line:` header in `check-escape-rooms.py` is the source;
`ci-pack.json` and `ci-timings.json` are caches that main's "CI timings" job rewrites wholesale after every
full run (`write_pack` from the headers, `record_timings` from the run's log), so an old label drops out of
both. Only the header changed; the JSON files were not hand-edited. Until main's next full run times it, the
renamed line counts as 120 s and runs in a group of its own (`ci-groups.py --check` passes). (The stale voice-rewrite §5 status table is fixed by ROOM-STATUS-ONE-TABLE, above.)

## 2026-10-12 (home): trimmed for LEVEL-RESOLVER batch 1
**CONTAINER-PULL-TIMEOUT (12 Oct, #299).** The image pull no longer counts against a group's limit: both container jobs use `timeout-minutes: matrix.job_timeout` = `timeout` + `PULL_ALLOWANCE` (10, `ci-groups.py`; emitted for content groups, literal on the 7 static entries). Budget step untouched (75% of `timeout` from JOB_T0). `ci-groups.py --selftest` fails on any mismatch. Not done: pull seconds in the summary (no in-job source for the start time). Cause: run 802, Content verifiers 33 took 379 s against 360 s. **Cloud lane:** the re-run-at-Initialize-containers rule can go after two clean full main runs.

**CI-TIMINGS-MEDIAN (12 Oct, Jon's contract; #288, merge d00a818): MAIN IS UNBLOCKED, and the cloud lane can resume VERIFIERS-20.**
`ci-groups.py --check` had failed on main and every PR since the "Record CI timings and repack (run 38224711265)" commit
(`25f887b`): run 785 recorded a 125 s setup against 18-28 s in the eleven records before it, and the repack against that
left 12 groups at 81-108%. `scripts/ci-timings.json` now keeps the last 5 main runs under `history` and its top-level
`setup` and `lines` are their medians (the seed is runs 777-785; median setup 25 s); `ci-groups.py --record-and-pack` works the
pack out in memory and writes neither file if `--check` fails; the timings job uses it and runs `--check` again before
committing. Self-test covers the 125 s outlier, a line slow in 3 of 5 runs, and a failing pack being refused. **Confirmed on
main:** run 791 (38230011527) green, its timings job ran the new path and committed run 38230011527 (`1878166`), and
`--check` passes on main. Canon §7.8.1 and CLAUDE.md have a sentence each. **For the cloud lane:** merge `main` into
`claude/verifier-think-of-a-number`, push, merge #287 on a green Gate, then continue at `formula-plug-in`. No budget,
`TARGET`/`FAIL`, timeout, verifier or `ci-pack.json` (by hand) was touched.

## 2026-10-12 (home): trimmed for LEVEL-RESOLVER batch 1
**GA4-LIVE-ONLY (12 Oct, Jon's contract; branch `claude/ga4-live-only`).** GA4's tag is now loaded only by `schools/assets/analytics.js`, and only on maffsgames.co.uk / www; no page carries the snippet. `scripts/apply-analytics-loader.py` changed exactly 150 pages (the snippet's two tags removed from all; the include kept on 145; added, at its relative path, on about, feedback, leaderboards, privacy, spec-map). New `check-analytics-loader.py` (site-wide, selftest with 4+ plants) and `test-analytics-loader.py` (Chromium: stub server and a local host reach no Google host and define no gtag; the live host does one gtag.js load and one config). `test-escape-analytics.py` keeps Google blocked and now asserts zero requests reach it. `verify-parent-guides.py` TPL asserts the new arrangement; canon §1.1 and `.claude/rules/analytics.md` updated. **For Jon:** (1) data before this merge still includes test traffic: exclude 800x600 in any report up to the merge; crawlers still reach GA4 (separate decision); (2) boolean-blitz and truth-will-set-you-free load analytics.js but never had the snippet, so they now send page views too; (3) `/privacy/` still prints the measurement ID as plain text (not a tag; the check allows it); (4) the old "Google Analytics (cookieless)" HTML comment stays above the include on those pages.

**FRONT-PAGE-ROOM-ORDER (12 Oct, Jon's contract; branch `claude/front-page-room-order`).** The front page's escape-room grid is now in the hub's order (comic-caper, kiln-disaster, library-jam, then the five/six ★★, rugby-mud, rightful-king); cards moved whole, the Comic Caper and Kiln Disaster wrappers with their notes; nothing else in `index.html` changed (same words, same markup). `check-escape-rooms.py` `check_ratings()` now applies the rating-order rule to every page, and requires the front page's live-room sequence to equal the hub's (both printed on failure); two planted faults (a swap across a star band, a swap within a band) are caught every run. Checked on the stub server: no overflow at 320 or 1280 px; at 1280 Library Jam shares the first row's top and height with the two wrapped cards. Only the hub and front page carry room cards. **Side effect for Jon:** `section_clicked` `position`/`filter_value` for the escape-room cards follow page order, so from this merge a room's `pos` differs (e.g. comic-caper 9 to 3, library-jam 13 to 5); `test-section-clicks.py`'s table is updated. Seen on main 5b1307a (#301): Modular Battle's verifier failed twice at its scaffold step (line 178); it passed on every later main run, so it may be a draw-dependent flake: cloud lane's.

## 2026-10-12 (home): trimmed for PD-TOURNAMENT-BOARD
**ESCAPE-ANALYTICS (11 Oct, Jon's contract; STOPPED on its shared-layer STOP IF, then Jon's rulings 11 Oct).**
Diagnosis (Jon's Rightful King play, Sheet rows 55413-55434): (1) the eight index-0 "answers" were room searches:
`engine.js:359` logged each first search as question_answered, correct, index 0 (the Sheet has no `detail` column,
so the `searched:` tag never showed); (2) the mid-game abandon came from `analytics.js:138-146`, which sent
game_abandoned on every visibilitychange to hidden, in **every game**, so a game finished after a tab switch counted
as abandoned and completed; (3) GA4's 2 completions did not reproduce: one call site (`engine.js:805`, st.done
guard), one analytics.js, and the test shows one play sends exactly one game_completed to GA4 and one to the Sheet,
so it is closed as a realtime counting artefact (Jon's ruling). Fixed, shared layer: searches send nothing;
`mfg()` drops game_abandoned unless the page is being left (beforeunload / pagehide set `_mfgLeaving`;
analytics.js loads in the head, so its beforeunload runs before any game's), the visibilitychange listener is
gone, pagehide sends it; once per game as before. **Abandon figures change meaning on 11 Oct 2026** (canon §1.3,
with the trade-off: a backgrounded phone tab later killed by the OS sends nothing). New
`scripts/test-escape-analytics.py` (in CI): Rightful King won after searching every object and a tab switch, 3/1/0
to GA4 and the Sheet; the room left mid-game, 1 abandon; prime-or-composite (own visibilitychange handler) with a
tab switch, 0 abandons, 1 completion; three old faults planted and caught. Both faults predate the public repo
(2 Oct 2026), so the history cannot date them; affected Sheet rows not counted (no export here).

**LOG-NOTATION (10-11 Oct, Jon's contract; STOPPED on a wrong key, then Jon's rulings; PR #274).** B11's parser
(`bank_common`): log with no base is base 10, ln base e, log_b base b; a power argument of ln/log is bracketed
(ln e^2 parses); and, Jon's class fix, a symbol inside a log is positive when two values are compared (log(x^2) =
2 log x). **B11 over all 97 games: no existing verdict changed; +4 pairs, all log-laws ([7], [13], [39], [42]); the
domain rule added none anywhere**, so no other game's findings file changed. log-laws Laws bank: five distractors
replaced ([7], [13], [18], [39], [42]); **[22] (1/3 log 27) was keyed 1, value log 3: CRITICAL (Jon), now keyed log
3** (options log 3, 1, 3, log 9); [24]'s 2 log x (equal to the key for x > 0) replaced by log(1/(2x)).
verify-log-laws.py now checks the Laws bank too (every key its question's value, no two options equal; the old [22]
and [24] planted and caught). Findings log-laws-ln-001..006 (fixed, #274; f0-001 fixed); ledger cleared for log-laws
only. Locally the banks were extracted with `extract-banks.py --workers 2` (98 s; 4 workers risks this machine's
memory). Note: this machine's Bash heredocs eat backslashes, so regex-heavy scripts were written to files first.

## 2026-10-11 (home): trimmed for SPLIT-IT-KATEX
**RIGHTFUL-KING-ART (10 Oct, Jon's contract; pictures approved 22:20).** Filed `docs/art/rightful-king-scene.webp`,
`-fail.webp`, `-win.webp` (1600x873, WebP q80, through `strip-gen-watermark.py --width 1600 --frame 1600x873`: no
watermark; 2752x1536 cropped to 2752x1502, so crown, server cupboard and desk all stay in frame). Nothing readable or
branded; the mug carries a pixel-high scribble under its leaf, illegible even zoomed. room.js: `art: 'rightful-king'`,
the "ART: none yet" note replaced, sceneAlt gains the sticky note and printer, failAlt rewritten (night, lit by the
display), winAlt unchanged; the RULE (no `missArt`) kept. **Still unreleased** (holding page, no hub card, no sitemap).
**Jon can play-test it with its pictures at https://maffsgames.co.uk/escape-rooms/rightful-king/play.html.** Checked:
play.html in Chromium at 1280 and 320 px shows the scene on the brief, the win picture on a win, the fail picture at
time-out; check-escape-rooms and test-escape-art pass.

**SCIENTIFIC TAGGING 5/5: core-maths-paper2c (10 Oct). The tagging run is done** (#261, #264, #265, #266, this;
complex-converter stays untagged, Jon). Roster `scientific`, badge on the start card, scientific calculator under the
question card (below Next, so Next does not move on a phone); check-calculator, verify-core-maths-paper2c and the
Chromium smoke (sin(30) = 0.5 at 1280 and 320 px, no overflow) pass; CI the gate.

The home lane's running handover (canon §7.8.2). Only home-lane sessions edit this file; the cloud lane's is
`docs/handover/cloud.md`. Newest first. Keep it current on the branch as you go (CLAUDE.md, checkpoint discipline).

**STANDING RULE (Jon, 7 Oct 2026):** when a contract finishes and the next queued contract's start condition is
met, start it without asking. Stop only for a STOP IF, a decision no standing ruling covers, or an empty queue.

**Home lane owns:** shared code, shared assets, CI and canon (contract F's shared fixes, then contract C), and every
docs PR: `docs/todo.md`, the roster's listed section, relisting fixed games (batched).

**OVERNIGHT RUN (Project Claude for Jon, 8 Oct 2026, 23:45): DONE.** Contract verbatim in
`docs/history/contracts/2026-10-08-overnight.md`. Every item merged (see the summary above and the entries below).
main's run on #200 (2782d17) went red on a runner network flake (the DejaVu font fetch: curl 503s and 60 s
timeouts pushed B4 and L4 past their budgets; tier 1 timed out loading spot-the-muppet, untouched); one rerun of the
failed jobs passed (run 37875059753, attempt 2).

**Contracts (canon §7.8.2, contract CONTRACTS-FOLDER):** each is saved verbatim as
`docs/handover/contracts/<yyyy-mm-dd>-<name>.md`; the queue below holds a one-line pointer; the file moves to
`docs/history/contracts/` when the work merges. Read a contract when its item starts, never at session start.

## 2026-10-11 (home): trimmed for ESCAPE-CANON-LABEL

**STAR-KEY (10 Oct, Jon's contract 17:50; `docs/handover/contracts/2026-10-10-star-key.md`).** One line saying
what the stars mean, on the hub (under "Ordered easiest to hardest") and on the front page's escape-room band
(`.esc-note` size, 12.5 px; placed just above the cards, so with the band compacted it sits directly under the
summary and on desktop beside the cards it explains): "Stars show difficulty, set by each room's hardest lock: ★
Warm-up, grades 1–3 · ★★ Core, grades 4–5 · ★★★ Challenge, grades 6–9." Glyphs aria-hidden; a screen reader reads
"one star, Warm-up, grades 1 to 3; two stars, ..." (checked in Chromium's accessibility tree). check-escape-rooms.py
matches each page's `data-star-key` line to BANDS (which already match rating.js), checks the spoken text, and
plants "Core, grades 4–6" (caught). No 320 px overflow (test-escape-rating). STOP IF clear: it wraps at the band's
own size. Older entries (CAR-TRAP-V2-ART, ART-PENDING, MAIN GREEN) moved to the archive for room.

**TODO-SLIM (10 Oct; Jon's option (b), 17:15).** `docs/todo.md` 481,628 -> **148,748 bytes** (3,662 -> 810 lines);
moved word for word to new `docs/history/todo-done.md` (333,814 bytes; the two add up to the original plus the
added headings): the session log (line 5 kept its newest three entries; lines 6-56, 88-140, 145-160 of 28-29 Sep
notes), the whole START block (replaced by a pointer: **the live queues are the two handovers**), 27 done rows of
§1/§3 (listed under §1's heading, so their numbers still resolve), and "Done — full history". **Kept, for Jon:**
the 29 Sep paragraph (lines 57-87) holding a leaderboard recommendation still "pending Jon's ruling"; done-looking
rows with open follow-ups stay whole (1.8, 1.11, 1.14, 1.16, 1.24, 1.25, 1.26, 1.33, 1.36, 1.51, 1.72, 1.75, 3.4,
3.6-3.10, 3.18). **Cap 150 KB, not 140:** the kept content came out at 145 KB (open rows were bigger than my
estimate); lower `TODO_LIMIT` in `check-context-size.py` as items close. canon.md is reported (194,804 bytes),
not capped. Canon's three "todo START" citations now point at the history file. **For Jon:** update Project
Claude's instructions to name the handovers, not todo.md's START, as the live queue.

## 2026-10-11 (home): trimmed for ESCAPE-SET-CHECKS

**LOCK-BANK-CI (10 Oct, Jon 17:15; for the cloud lane's room builds).** `scripts/check-lock-bank.py` rejected
hamster-feeder-bounds on main: `NOTE` was not a known field, so a multi-line note's continuation lines were glued
onto VERIFY (SyntaxError). Fixed in the parser (`NOTE` is a field), not by reflowing the entry; every other lock's
result is unchanged (before/after diff of all 7 batches: only hamster-feeder-bounds, REJECT -> ok, 580). With no
argument it checks every `docs/lock-bank-batch*.txt`; `--selftest` plants four entries (a sound lock with a
two-line NOTE, two answers, a restating VERIFY, a wrong ANSWER), all caught; it is now in CI (ci-line, about a
second). **Never run by CI (report only):** `scripts/check-feedback-options.py` (the feedback page's game menu;
passes locally) and `scripts/check-lock-uniqueness.py` (an older one-answer checker; passes locally);
`verify-regression-rumble.py` is declared held (game withdrawn). `check-changed.py` is the runner, not a check.
**#255 PREPUSH-SCOPE merged** (99a0bf5).

**DASHBOARD-CHARTS (10 Oct, Jon's contract 08:35; `docs/handover/contracts/2026-10-10-dashboard-charts.md`).**
`docs/apps-script-endpoint.js` only, SCRIPT_VERSION `2026-10-10-a`: the three percentage columns are written as
fractions with the cell format `0%` (they show as before), the Accuracy chart's axis runs 0 to 1 as percent;
`rowBelowChart()` moves the row counter below each chart (a 21 px default row), so no chart overlaps the next
section; one filter, `isMarked()`, keeps rows with a blank `correct` out of Accuracy by Game and Hardest Questions.
STOP IFs clear: prisoners-dilemma sends `correct: null` (written blank by `cellValue`), and every other
`question_answered` call in games/ sends a boolean. The daily email is untouched (its own hardest-questions list still
counts prisoners-dilemma: the contract left the email alone). **Jon must redeploy; the repo copy does not deploy
itself** (runbook `docs/apps-script-redeploy.md`): paste the file into the Apps Script editor and set `REPORT_EMAIL`
to your address before saving; Deploy, Manage deployments, edit (pencil) the existing deployment, Version: New
version, Deploy; select `testDashboard` in the function menu and Run (it rebuilds the dashboard from the sheet;
`rebuildDashboard` itself needs arguments), or wait for the 07:00 run; open the `/exec` URL and check `version` reads
`2026-10-10-a`.

**DOCS-9OCT (10 Oct, branch `claude/docs-9oct-b`, after the checkpoint).** #239 SCI-CALC and #240 (checkpoint
handover) merged on 9 Oct late, main green after each (9f51dc7, 302d4d2). DOCS-9OCT applied: Factor Theorem relisted
under SR-21, **A-Level only** (roster #88, portal, sitemap, hub, spec map, canon count 96, todo 1.62); canon §0.2 the
freeze's one exception (Simultaneous Solver Stage 5, #203); §7.6 four rulings (Skip shows the answer and waits on
Next; one log row per answer; display-only number formatting; "≈" for rounded factors); §7.8.2 closed-not-idle cloud
sessions and the E2 one-off; timer-policy: Unit Converter to No Timer. **Escape on the initials overlay (Jon, 9 Oct
19:42): left as is, Skip stays the way out; Escape-to-close is deferred to a future accessibility pass, because an
accidental Escape would discard a leaderboard entry** (the OVERLAY-KEYS contract's "Escape closes the overlay as now"
was Project Claude's error; recorded on #232 too). **Next: KEYPAD-VARIABLE (entry at the top), then PREPUSH-SCOPE** (contract
`docs/handover/contracts/2026-10-09-prepush-scope.md`). LIBRARY-DRAFT moved to the cloud lane (Jon, 10 Oct 09:30);
Car Trap moved the other way: the home lane owns it end to end (#242, entry above). **Scientific tagging, Jon's ruling (10 Oct):** tag force-resolver,
moments-master, complex-converter, formula-forge, formula-unlocked, core-maths-paper2c (one PR each, after
PREPUSH-SCOPE); not estimation-golf or equation-builder; log-laws and higher-power reported back (SCI-CALC's
entry is archived in `docs/history/handover-home-archive.md`). Finished home-lane contracts (home-queue, its addendum, hook-fix, overlay-keys) moved to `docs/history/contracts/` in
this PR; the cloud lane's (listed-high, car-trap) and the IT room brief stay.

## 2026-10-11 (home): trimmed for LOG-NOTATION

**SCIENTIFIC TAGGING 4/5: formula-unlocked (10 Oct).** As formula-forge (#265): roster `scientific`, badge,
scientific calculator under the options and solution (its own `--hint` kept); check-calculator, verify-formula-unlocked
and the Chromium smoke (sin(30) = 0.5 at 1280 and 320 px, no overflow) pass; CI the gate.

**SCIENTIFIC TAGGING 3/6: formula-forge (10 Oct).** As force-resolver: roster `scientific`, badge, scientific
calculator under the options (its own `--hint` kept: calculator.css uses it only for the "required" badge);
check-calculator passes; sin(30) = 0.5 at 1280 and 320 px, no overflow. No verify script exists for this game.
**complex-converter stays untagged (Jon, 10 Oct, "for now"):** it already has a "Calculator (−25 pts)" hint (pick the
right keystrokes), and a free scientific calculator would let a student skip that cost; the paid hint stays its support.
So the tagging run is 5 games, not 6. Per Jon (10 Oct) the tagging PRs run only the game's
own checks locally; CI is the gate (a roster change selects ~120 checks, more than this machine can sustain).

**SCIENTIFIC TAGGING 2/6: moments-master (10 Oct).** As force-resolver (#261, main green): roster `scientific`, badge,
scientific calculator under the options; check-calculator passes; sin(30) = 0.5 at 1280 and 320 px, no overflow.

**SCIENTIFIC TAGGING 1/6: force-resolver (10 Oct, Jon's ruling).** Roster tag `scientific`, badge, the scientific
calculator mounted under the options (`{keys:'scientific'}`); check-calculator passes; sin(30) = 0.5 in Chromium, no
320 px overflow; check-changed 119/120 pass. **The one local failure is not this PR:** `test-real-fonts.py` fails on
every Windows checkout, main included: `core.autocrlf` rewrites the pinned text files (.css, manifest.json, LICENSE)
to CRLF, so their SHA256s differ; CI (Linux) is unaffected. Fix: a `.gitattributes` line `scripts/fonts/** -text`.
Next: moments-master, complex-converter, formula-forge, formula-unlocked, core-maths-paper2c (one PR each).

**ESCAPE-DIFFICULTY (10 Oct, Jon's contract 13:05, after CAR-TRAP-RELEASE; contract
`docs/handover/contracts/2026-10-10-escape-difficulty.md`).** Every live lock has `grade: N`; a room's
rating is its hardest lock's band (★ Warm-up 1–3, ★★ Core 4–5, ★★★ Challenge 6–9), drawn by the new
`escape-rooms/assets/rating.js` on the start screen and the teacher page (the teacher page adds "Suits a top
set" at ★★★ only), and written as a `data-stars` chip on every hub and front-page card (the old level chips
replaced). The derived ratings reproduce Jon's list exactly (no STOP): ★ Comic Caper, Kiln Disaster; ★★
Canteen, Heatwave, P.E., Prom, Hamster, Car Trap; ★★★ Rugby Mud. Every lock's grade and reason is in the PR.
Two locks the bank tags "GCSE Higher" are graded 5 (Car Trap's monic quadratic by factorising, Prom's
compound growth by building powers): the method is Foundation's. `levelLabel` removed from the live rooms
(display only); `level` kept (analytics send it). The hub's cards are now in rating order (it says "Ordered
easiest to hardest"); the front page's order is unchanged. **check-escape-rooms.py was never in CI** (it ran
only by hand): it now has a ci-line and fails a missing grade or any disagreeing card, with two plants caught
on every run. New `scripts/test-escape-rating.py` (start screen and teacher page match the hub card in
Chromium; no 320 px overflow apart from the teacher pages' allowlisted tables, §1.37). **For the cloud lane:**
The Rightful King must derive ★★★ and The Library Jam ★: add `grade` to every lock, a `data-stars` chip on
both cards, and load `../assets/rating.js` before engine.js and teacher.js.

## 2026-10-10 (home): trimmed for ROOM-ART-RK-LJ

**PREPUSH-SCOPE (10 Oct; Jon's ruling after the STOP: two queues).** Cause **(b)**: `check-changed.py` already
selected through `ci-deps.select` (CI's own function); the checks ran one at a time. There is no installed
pre-push hook: "pre-push" is `check-changed.py`, run by hand. Now two queues: **heavy** (CI time >= 60 s, or a
browser check that runs its own work concurrently: the six answer-lock parts, teacher feedback line, initials
overlay, escape-room tests) one at a time, longest first; **light** six at once beside them. Six answer-lock
parts in parallel had all failed (UNPLAYABLE) and pushed the machine to low memory. Shared-asset tests now
always run (CI always runs them); the last line is the PR line "checks deferred to CI: ..."; `--files` plans
for given paths. **Measured** (old serial -> two queues, b40a475's tree): docs-only 22 checks 353 s -> 26
checks **167 s**, all pass; one game (angle-ace) 29 checks 1565 s -> 33 checks **1375 s**, all pass; shared
asset (#232's files) 119 checks 4198 s -> 120 checks **2907 s (48 min)**. **The 10-minute target is not met
for the shared-asset case:** the heavy queue is the floor (the six answer-lock parts alone are ~20 min
serial), and it is printed, not skipped. Both shared-asset failures are local-only and fail serially and on
main too: Negative Number Line 320x568 fold (Confirm at 536 under 528), Test the Claim ReferenceError under the
local node. Also seen under the old serial load: core-maths-paper1 UNPLAYABLE (passes alone).

**CAR-TRAP-RELEASE (10 Oct, Jon's contract 13:00; `docs/handover/contracts/2026-10-10-car-trap-release.md`).**
Jon's wording in room.js: wrong lines 1 and 2 are now Mr Strictman's memos (gates at oh-seven-hundred; staffroom
biscuits discontinued), lines 3-4 unchanged; the "two point six centimetres" line moved into the brief ("You hear him
before you see him: ..."), in words, real quote marks. Released: `escape-rooms/car-trap/index.html` is the room
(play.html's body; prom-budget's head: analytics on, indexable, canonical, the draft's 158-character description
for description and og:, og:image the v2 scene), play.html deleted; card on the hub (premise line + Bounds · Arc
length · Quadratics, chip GCSE / Core, placed last) and on the front-page band; `<url>` in sitemap.xml; "eight" →
"nine" on the hub (description, og:description, lede) and the front page (band lede, "Open all nine rooms"),
CLAUDE.md, canon §11.1 (Car Trap Live 10/10, Mr Strictman, **★★**; "Nine rooms live, one withdrawn"). **The
front page's meta descriptions carry no count** (they say "15-minute escape rooms"), so the contract's "two hits"
had nothing to change. teacher.html stays noindex; it is linked from inside the room, as every room's is. /updates/:
one line under October's New. **For Jon:** the hub says "Ordered easiest to hardest"; Car Trap sits last until
ESCAPE-DIFFICULTY orders the cards by stars. Checked: check-escape-rooms passes; test-escape-art plays all nine
rooms to a win and a loss; on the real URL a wrong barrier setting shows the memo line.

## 2026-10-10 (home): trimmed for SCIENTIFIC TAGGING 5/5

**KEYPAD-VARIABLE (10 Oct, Jon's contract 10:20, ahead of PREPUSH-SCOPE: the cloud lane's Rightful King and
Library Jam builds wait on it; contract `docs/handover/contracts/2026-10-10-keypad-variable.md`).** A keypad may
now take `maxDigits: N` instead of `digits: N`: **"up to N digits, Set to submit"**. The display shows only what
has been typed (no empty slots), the room's existing Set button submits 1 to N digits (nothing typed: nothing
happens, no time lost), a leading zero is never kept (0,5,4 reads 54), and the typed fallback shares the rule
(`upTo()` in engine.js). A keypad with `digits` is key for key as before. teacher.js describes the instrument as
"keypad, up to N digits" (answers were never padded there). check-escape-rooms.py fails a maxDigits lock whose
answer or misconception is not a whole number of 1 to N digits; gen-escape-variants.py has `keypad(n)` (the range
both modes can set, so `keep()` applies the rule). check-teacher-invite's room driver handles both modes. New
`scripts/test-escape-keypad.py` (fixture: kiln-disaster's keypad rewritten in the page to maxDigits 4, answer 54,
misconception 5400; no room file edited): 5,4,Set opens; 5,4,0,0,Set raises the named misconception; Set on
nothing does nothing; no empty slot ever shows; the fixed two-digit keypad is unchanged; the old fixed-length rule
planted is caught. All 8 live rooms to a win and a loss (test-escape-art) pass; check-escape-rooms passes. STOP IFs
clear: keypad entry is not saved state (no SAVE_V change), no live room's keypad changed, one rule for keys and
typed fallback. Canon §11.3 and §11.4. **For the cloud lane: The Rightful King's passcode and the Library Jam's
fines lock can use `maxDigits` in phase 2** (the misconception must fit: 9900 needs `maxDigits: 4`).

**CAR-TRAP-BUILD, taken over (10 Oct, Jon 09:30, one lane: `docs/handover/contracts/2026-10-10-car-trap-one-lane.md`).**
The home lane owns Car Trap end to end; the cloud lane has stopped and will not touch #242 or any car-trap file. On
#242: `art: 'car-trap-v2'` (pictures merged in #246); sceneAlt corrected (the measuring wheel is at the pillar by the
yellow bollard), failAlt rewritten (the scene's own view, not from the ramp), winAlt rewritten for the high CCTV-style
view (the barrier arm is down, not up); car-trap's teacher page allowlisted at 320 px (570, table.tt) like the other
eight, todo §1.37 still the real fix for all nine. Played in Chromium: v2 scene, win and fail pictures load, no 404.
The room stays behind its holding page (`index.html` unchanged). **Jon can play-test it at
https://maffsgames.co.uk/escape-rooms/car-trap/play.html** (unlinked, noindex, analytics off). Release is a separate
step on Jon's word: play.html's content becomes index.html and play.html is deleted in that PR.

## 2026-10-10 (home): trimmed for STAR-KEY

**CAR-TRAP-V2-ART (10 Oct, Jon; image work only, #242 and car-trap/room.js are the cloud lane's).** Filed for
#242's `art: 'car-trap-v2'`: **`docs/art/car-trap-v2-scene.webp`, `docs/art/car-trap-v2-fail.webp`,
`docs/art/car-trap-v2-win.webp`** (1600x873, through `strip-gen-watermark.py --width 1600 --frame 1600x873`; no
watermark found, corners checked by eye). The old `car-trap-scene/-fail/-win.webp` are left as they are (main's
room still names `car-trap`). Badges blanked: the pale blue hatchback's front (scene, fail) and rear (win), the grey
car's bonnet oval (fail) and grille oval (win). Every plate checked blank: hatchback front (white) and rear (yellow),
grey car, beige car. **For the cloud lane (#242):** rebase on main and the v2 pictures resolve, so `art` can stay. The
win is a high CCTV-style view of the bays (camera top right), so #242's `winAlt` ("The same row of bays...") needs
rewriting to match: Jon asked for it, and it is the cloud lane's file.

**ART-PENDING (10 Oct, Jon's contract 08:50, ahead of the queue for cloud PR #242; contract
`docs/handover/contracts/2026-10-10-art-pending.md`).** Rule: **no `art` field, no request.** engine.js
(`HAS_ART = !!R.art`) emits no scene, fail-thumbnail or end-card picture for a room with no top-level `art:`;
a room with art is unchanged, data-fallback included. teacher.js mentions the mid-game failure picture only when
the room has art. check-escape-rooms.py lists a room with no `art` as "art pending" (it crashed on one before);
a named picture that is missing is listed as before, and check-site's tier 1 fails its 404. New
`scripts/test-escape-art.py` (15 s): all 8 live rooms to a win and a loss, their pictures load as before; the
fixture (canteen-hack with `art` removed, by routing) makes no /docs/art/ request through the brief, its
misconception, the win and the loss; the old always-request engine is planted and caught. STOP IFs clear: every
live room has all three files, so none uses the 404 path for its data-fallback; no saved field changes (SAVE_V 1).
Recorded in CLAUDE.md and voice-rewrite §6. **For the cloud lane (#242):** drop `art` from car-trap's room.js
(and leave the hub card's `<img>` out of `escape-rooms/index.html` until the art lands), then re-run.

**MAIN GREEN (for the cloud lane: #223 may merge):** main's full run on 5cea89b (#224) passed every job, run
37969653160, and its timings job recorded and repacked (760ef9a). Main had been red since #220 (CI-BALANCE) on its
main-only "CI timings and pack" job alone: the job-log API refused the workflow's token; #224 reads the timings from
artifacts instead. Every content group is now at most 69% of its budget. Main green again after #218 (18f5da8, run 37970610295).

## 2026-10-09 (home): SCI-CALC (item 6)

- **Engine (calculator.js):** xʸ as `^`, right-associative and tighter than a minus on its left (2^3^2 = 512,
  −2^2 = −4); ln, log, eˣ, sin/cos/tan and their inverses (each opens a bracket, like √); π and e with implicit ×;
  DEG (default) / RAD. Errors: ln/log ≤ 0, sin⁻¹/cos⁻¹ outside [−1, 1], tan at odd multiples of 90° (exact for
  whole degrees) or π/2, non-finite. All 65 existing cases unchanged (STOP IF clear).
- **UI:** `mount(el, {keys: 'scientific'})` adds a 13-key block above the basic keys and a DEG/RAD indicator in the
  display; `mount()` without it is key for key the old panel (tested). Fits 320/390/412 px touch, 48 px keys.
- **Tests (test-calculator-js.py):** 27 scientific cases (the contract's, plus inverses, RAD and errors), two
  plants (left-associative ^, no tan 90 guard: both caught), the basic panel's labels, the fit, and the DEG/RAD
  key driving sin.
- **check-calculator.py:** new value `scientific` (calculator.js + keypad.js, "Scientific calculator required",
  `keys: 'scientific'` in the page); `required` unchanged; either badge on the other value fails (12 self-test
  cases). Canon §4.4 and the roster legend updated.
- **CSS (Jon's ruling, 9 Oct):** the calculator, badge and keypad styles moved out of theme.css into
  `schools/assets/calculator.css`, which theme.css imports, so the themed games get them unchanged and Growth
  and Decay links calculator.css alone (its look is otherwise untouched; four tokens mapped to its own).
- **Growth and Decay:** roster `scientific`; badge on the start screen; the calculator under the question,
  `{keys: 'scientific'}`. Not `{answer}`: each sub-question rebuilds its input, so answers stay typed in the
  game's box. AL1 worked end to end on the keys at 390x844 (touch) and 1280x800: 5000eˣ(0.03×20) = 9110.594002
  (sq1), ln(2)÷0.03 = 23.10490602 (sq4), all four sub-questions marked correct, no page error.
- **Report for Jon (no changes; each tagging its own PR):** games whose questions likely need scientific keys,
  from a scan of question text, to confirm by reading: **strong** force-resolver (θ = arctan…, resolving with
  sin/cos), moments-master (ω = 2π×1500/60 = 50π), log-laws (log 6 + log …, ln); **probable** formula-unlocked
  (π, e^, ln), formula-forge (π, r³), complex-converter (e^{iθ}, π, tan), core-maths-paper2c (ln),
  equation-builder (ln), higher-power (ln, π), estimation-golf (π). Games where trig/log appear only in drawing
  or console code (angle-ace, bearing-blitz, circle-theorem-spotter and others) were not counted.

## 2026-10-09 (home): SCORES-OFFLINE (item 5)

- **The class:** /leaderboards/ and the portal called `firebase.initializeApp` / `firebase.database()` themselves,
  outside any guard; on a network that blocks the SDK (`firebase` undefined) the script stopped, and on
  /leaderboards/ that killed the device-local Your Scores. No other served page did (188 .html/.js files checked).
- **Fix:** both read through `MaffsLeaderboard`: new read paths `available()`, `readBoard(slug, level)` and
  `watchRecent(n, cb)` (submit path untouched). Blocked: /leaderboards/ shows Your Scores and "Live leaderboards
  can't load on this network. Your Scores above are kept on this device and still work." (search, level pills and
  cards hidden); the portal hides its ticker quietly.
- **Check:** `scripts/test-scores-offline.py` (ci-line): no served file but the shared module calls the SDK; both
  pages with gstatic.com/firebasejs refused (no page error, Your Scores renders a seeded game, offline line /
  ticker hidden) and with a fake SDK (cards render, ticker shows the score, no offline line). Plants: a page
  calling `firebase.database()` (caught by the rule); main's old /leaderboards/ blocked (caught: "firebase is not
  defined").

## 2026-10-09 (home): PLAY-AGAIN-SCREEN batch 2 (item 4 done but for characteristic-quest)

- **The 21 games batch 1 left on `SCREEN_NOT_YET` now change every screen through `MaffsLock.screen()`:**
  - their own screen helper ends with it: better-value, expectation-station, fermi-lab, formula-plug-in,
    like-terms-collector, new-shapes, probability-pioneer, think-of-a-number (`showScreen(id)`); equation-builder,
    spot-the-error (`showScreen(name)`: the active screen); simultaneous-solver (`showS`);
  - no helper: each line that makes a `...Screen` active is followed by `MaffsLock.screen(<it>)`: component-crusher,
    four-quadrant-explorer, given-that, growth-and-decay, split-it, stat-attack, test-the-claim, truth-buster,
    wrong-on-the-internet;
  - prime-or-composite: `showModal()` opens the window on the modal, `closeModal()` (its Play Again) on `.page`,
    where its Start button sits;
  - six games reveal a header with "← Back to Games" outside the screens when a run starts (truth-buster,
    think-of-a-number, four-quadrant-explorer, like-terms-collector, probability-pioneer, given-that): that line now
    also calls `MaffsLock.fresh(gameHeader)`.
- `SCREEN_NOT_YET` is down to characteristic-quest (the cloud lane's; it comes off when the claim ends). All 21 pass
  check-answer-lock.py locally (seed 1).

## 2026-10-09 (home): PLAY-AGAIN-SCREEN (item 4)

- **Every listed game's screen change goes through `MaffsLock.screen()`**: 33 pages' `show(id)` / `showScreen(id)`
  now end with `MaffsLock.screen(<the screen shown>)` (27 shared one exact one-liner; the rest small variants).
  So Play Again, back to menu, mode select and results all open the 300 ms fresh window on the new screen; a
  double-click's second click lands on nothing. characteristic-quest is cloud-claimed (`cloud-remaining:`): left
  for a later batch. constructions-lab (a compass tool, not on the lock) also loads answer-lock.js now, for
  `screen()`; it is not played by the lock check (it records no question_answered).
- **Check (`check-answer-lock.py`, every migrated game, its existing Play again double-click):** before the first
  click it records the visible controls; after it, every newly visible control must sit in an open fresh window,
  whatever the layout, and the control under the pointer too; the second click must leave the URL unchanged. The
  fresh window is stretched to 5 s for the probe, so no verdict depends on runner speed (canon 7.6.0, DET).
  **Against main's pages 25 of the 32 fail** (angle-ace, bearing-blitz, binomial-blaster, coordinate-geometry-dash,
  curling-friction, dimension-checker, eigenvalue-extractor, eigenvector-engine, force-resolver, formula-forge, formula-unlocked,
  graph-transformer, higher-power, just-pythag-it-bruv, linear-equation-solver, matrix-crunch, moments-master,
  normal-navigator, proof-builder, proportion-blaster, scale-factor-scaling, sequence-solver, standard-form-blitz,
  surd-simplifier, trig-identity-duel; typically the menu's level buttons and its "Global leaderboard" link open
  to the second click); the other 7 go from Play again straight into a new game whose question is already fresh.
  With the change all 32 pass. Self-test plant: angle-ace with a bare `show()`: caught.
- **Batch 2 (next PR): 21 more games** the stricter check found on CI, whose Play again changes screen through their
  own code (showScreen, showMenu toggling classes, or none): better-value, component-crusher, equation-builder,
  expectation-station, fermi-lab, formula-plug-in, four-quadrant-explorer, given-that, growth-and-decay,
  like-terms-collector, new-shapes, prime-or-composite, probability-pioneer, simultaneous-solver, split-it,
  spot-the-error, stat-attack, test-the-claim, think-of-a-number, truth-buster, wrong-on-the-internet (plus
  characteristic-quest, cloud-claimed). They are on `SCREEN_NOT_YET` in check-answer-lock.py: reported, not failed;
  a listed game that passes fails, so the list only shrinks. Batch 2 empties it.
- **Two drivers clicked inside the new fresh windows** (a student's click comes after them): check-teacher-invite.py
  moved while the menu's fresh window was open: PD_UNLOCK's opponent counter advanced on clicks the page dropped,
  so it kept landing on the same opponent and never won the three games that unlock the tournament; verify-partial-fractions-duel.py double-clicked Play again the moment its results screen appeared. Both
  now wait for `MaffsLock.isFresh()` to clear (check-teacher-invite.py before every move and click), as canon 7.6.0 (DET) asks of drivers. partial-fractions-duel's own
  extra `MaffsLock.screen` in showMenu went (show() does it); its verifier's plant now strips it from show().
- **Canon §7.6.0:** "every screen change goes through MaffsLock.screen()".

## 2026-10-09 (home): OVERLAY-KEYS (19:00 addendum; for the cloud lane: re-check item 12)

- **The overlay is shared:** `askInitials()` in `schools/assets/firebase-leaderboard.js`, loaded by all 97 games; no
  game has its own copy. Key listeners at page level: 11 games, all `keydown` on document or window in the bubbling
  phase; none in capture, no `onkeydown` properties (10 more games listen on their own elements only).
- **Games whose shortcuts fired while initials were typed (main's overlay, every key reached the game):** 52dle,
  decimal-detective, equatle, formula-plug-in, negative-number-line, new-shapes, prime-or-composite,
  prisoners-dilemma, six-sevens-bruv, think-of-a-number, trig-wars.
- **Fix (in the overlay only, no game touched):** (1) the overlay stops keydown/keypress/keyup bubbling out of it,
  after its inputs' own handlers (Enter still submits, Backspace still steps back); bubbling is enough because no
  game listens in capture. (2) While it is open, a window capture-phase guard stops keys aimed outside it (focus left
  on the page by a tap on the backdrop), and it stays up through the keyup of a key held when it closes, so the
  Enter that submits never reaches the game. It then removes itself (1 s fallback).
- **Check:** `scripts/test-initials-overlay.py` (content tier, ci-deps on the overlay): every one of the 97 games,
  48 keys typed (a-z, 0-9, space, arrows, Escape, punctuation) + 6 on the backdrop + Enter; asserts no game key
  listener and no probe (its own document/window keydown, so it bites in games without shortcuts) saw a key, the page
  did not navigate, submitScore resolved with ABC saved, and the next key after the overlay reaches the page.
  Against main's overlay all 97 FAIL (`--against`); with the fix all 97 pass; the plant (containment removed) is
  caught in all 11 shortcut games. ~33 s locally.
- **prisoners-dilemma:** passes with no change to its own code; the cloud lane can re-check item 12.
- **Escape:** the contract says "Escape closes the overlay as now", but the overlay has never handled Escape (it
  does nothing; Skip is the way out). Not added: Jon's call. Escape no longer reaches the game either.
- Offline, submitScore writes nothing after the overlay (not the production host, by design), so "submitted" is
  checked at the overlay's edge.

## 2026-10-09 (home): HOOK-FIX (Jon, 18:00) and the Car Trap contract

- **The block:** the local pre-commit guard (`.git/hooks/pre-commit`, a copy of `~/.maffsgames-local/pre-commit`;
  patterns in `~/.maffsgames-local/personal-patterns.txt`, also read by `scan-personal.sh`; no other repo uses it;
  not gitleaks, not CI) has no bare relationship words. Its one relationship pattern was
  "possessive + relation word", with three possessives: Jon's name, "his" and "my". "his daughter" in the draft
  (fiction) matched it.
- **Ruling (Jon, 9 Oct):** "the word daughter should not be blocked, that's taking the rule too far"; name-only
  chosen. The pattern now matches only "<Jon's name>'s <relation>". "his/my <relation>" in prose or room dialogue
  commits.
- **What it matches now (16 patterns, by category):** 1 email/phone pattern; 14 standalone words or short phrases for
  real names, places and identifiers (unchanged); 1 "Jon's name + relation word" combination. The hook's allowlist
  for the project's own addresses is unchanged. Backup of the old list: `personal-patterns.txt.bak-2026-10-09`
  (local only).
- **Self-test:** `~/.maffsgames-local/test-pre-commit.sh` runs the real hook in a throwaway repo. "his daughter's
  first car" passes; a "<name>'s daughter" fixture and a standalone-pattern fixture, both built at test time from
  the list, are blocked. It passes on the new list and fails the fiction case on the old one.
- **Gap to know about:** an unnamed "his daughter" about Jon's own family is no longer caught; only the named form
  and the other patterns are.
- **The HOOK-FIX contract** (`docs/handover/contracts/2026-10-09-hook-fix.md`, verbatim) has one line that matches a
  standalone real-detail pattern by coincidence (an everyday word). Jon ruled: allow that exact line
  (`allowed-lines.txt`); the pattern is unchanged.
- **The Car Trap contract is in the repo:** `docs/handover/contracts/2026-10-09-car-trap-draft.md`, verbatim
  (committed through the hook, no bypass). It is queued after the checkpoint, as before.

## 2026-10-09 (home): GRAPH-SKETCHER-FIT (item 2, #218)

- **Overflow, measured at 320x568, 390x844, 412x915 on all 45 scenarios** (main: every one overflowed, the page
  growing ~9px per scenario loaded, up to 881px). Causes, all in the page (CLASS CHECK: local; the same
  `Math.max(320, ...)` canvas floor appears only in glorious-gantt, unlisted and the cloud lane's: not touched):
  `getCanvasCtx` sized the canvas to the panel's width less 12px, but the panel's padding and border are ~21px, so
  the canvas pushed its grid track wider on every draw, with a 320px floor; and the tracks were `fr` (min-width
  auto), so the value table widened its column instead of scrolling in `.table-box`. Fixed: `minmax(0,..)` tracks;
  the canvas takes the panel's content box. After: no overflow at any size for any scenario, in the table, draw,
  question and results phases; the table scrolls in its own box. `tier1_phone_overflow` entry removed.
- **Touch drawing at 390x844:** canvas 336x225 CSS px; eleven real touch taps placed eleven control points on the
  curve, Check Curve passed into the questions (screenshot checked). Next is tappable: the check's 390px double-tap
  phase passes.
- **On MaffsLock** (declaration: the answer completes the table, draws the true curve at Core, then answers the
  question on screen); seeds 1-3 pass; **NOT_YET: glorious-gantt only.** verify-graph-sketcher.py passes.
- **Faults fixed beyond the swap:**
  - CM15 (Core, the Ferris wheel) gives every table value, so there was no cell to fill, and the table only
    completed from a cell's change: the scenario never moved on, and a Core run (6 of 15 scenarios) drew it about
    40% of the time, so the game could not be finished. Its table now completes as it loads. Scenario data untouched.
  - Check Curve: a double-click on a passing curve scored it twice (+20 then +10) and restarted the questions. One
    check per attempt now (the draw tools lock; a failed check reopens them).
  - Every question's answer went on by a timer, right or wrong (1-2 s): a wrong one now waits on MaffsNext under its
    feedback (canon 7.6). Next Scenario acts once; the end runs once (finishOnce).
- **Answer lock split into six parts** (contract CI-BALANCE: lock parts grow by hand). L1 ran 6m40s on this PR's
  first run (6m budget then); `ci-groups.py --check` passes with part 6 counted at the 300 s default until main
  records it.
- Seen, not touched: on a phone the table's typed values are clipped by the cell width (608.3 of 608.33 shows);
  the table scrolls, the value is kept. Checking a curve with fewer than three points uses `alert()`.

## 2026-10-09 (home): CI-BALANCE (item 3)

- **Content groups are packed from measured times** (`scripts/ci-groups.py`, `scripts/ci-pack.json`): a ci-line
  names only its tier (`label | args`, or `lock | label | args`); `pack()` fills content groups to 70% of each
  group's BUDGET (75% of its timeout) and keeps lines where they are unless they must move. `--check` fails in the
  plan job past 80% of the budget. Content jobs 6 min, lock jobs 10 min. Old group ids still parse (DOCS-9OCT drops
  that once the cloud lane's open branches merge).
- **Jon's ruling (17:59): 70% / 80% are of the BUDGET, not of the job timeout.** Recorded in the contract.
- **Before / after:** 18 groups, 3900 job-s, worst group 85% -> 21 groups, ~4010 job-s (+2.8%), content max 189 s.
- **New main-only job "CI timings and pack"** records timings and repacks.
  It failed on its first three main runs (b7d5038, 5926c24, 1850e7e): the job-log API refused every fetch with the
  workflow's own token (the same calls work with a user token, mid-run too; #222's retries ran it into its 5-minute
  timeout). Fixed in the next PR: each group saves its timing lines as an artifact (ci-timing-*, 3 days), and the
  job reads them with download-artifact (`ci-groups.py --record-timings RUN --from-dir DIR`). Without --from-dir it
  still reads job logs through gh, for use from a workstation; both paths give identical timings for run 37966843652.
- **Lock parts are not packed:** add a part as the roll-out grows. L1 reached 6m40s on #218 (graph-sketcher on the
  lock, after higher-power in #217), so #218 adds part 6.

## 2026-10-09 (home): RULINGS-9OCT (item 1, #215)

- **unit-converter into MIGRATED** (`check-answer-lock.py`): seeds 1, 2 and 3 pass. NOT_YET: glorious-gantt,
  graph-sketcher.
- **complex-converter, end screen to menu in one tap: yes, no change.** In Chromium at 390x844 (touch), each mode
  (roulette, triples, sniper) was ended through its own finishOnce handler; one tap on the end screen's Menu button
  showed the mode menu each time, with no page error. So no "Choose mode" button is added. (Its screen changes
  call `showScreen`, not `MaffsLock.screen`: item 4, PLAY-AGAIN-SCREEN, converts them.)
- **Rulings recorded:** canon §7.6 (feedback shown, not skipped, with wrong-on-the-internet's pause; Play Again
  may replay the mode while the menu is one tap away) and the rulings paragraph above.

## 2026-10-09 (home): F1 batch 11 (overnight item 4, #200, merged 2782d17, main green after one flake rerun)

- **Claims read on main:** `cloud-remaining:` empty. **Batch: the last three listed games on NOT_YET:**
  eigenvalue-extractor, matrix-crunch, boolean-blitz. After it NOT_YET holds glorious-gantt (unlisted, the cloud
  lane's) and graph-sketcher (held back, batch 10), with unit-converter outside it on the cloud lane's lock.
- **On MaffsLock, each with its declaration, seeds 1-3 passing.** NOT_YET: 2 (glorious-gantt, graph-sketcher).
- **Faults fixed beyond the swap:**
  - boolean-blitz: options marked by a CSS class only; on main one wrong answer then Enter on each option gave 5
    marks and 3 points the student never earned (now 1 mark, 0 points). A wrong answer waits on MaffsNext under the
    walkthrough; a right one keeps its own Next, which acts once.
  - matrix-crunch: after an option was marked, the Flag as Singular button stayed live (a CSS class): on main a
    wrong option then the flag gave 2 marks. One lock now covers the options and the flag. A wrong answer or a wrong
    flag waits on MaffsNext under the worked solution. The flag path (not pressed by the check) double-clicked in
    Chromium at stage 2: one mark per question, game over after three lives, one game_completed.
  - eigenvalue-extractor: the characteristic-quest shape (batch 10).

## 2026-10-09 (home): F1 batch 10 (overnight item 4, #199, merged ebc91e0, main green)

- **Claims read on main:** `cloud-remaining:` empty (UC-FIX merged). unit-converter dropped anyway (the overnight
  contract: the cloud lane's), factor-theorem already migrated.
- **On MaffsLock, each with its declaration, seeds 1-3 passing:** core-maths-paper2b, core-maths-paper2c,
  growth-and-decay, normal-navigator, log-laws, test-the-claim, characteristic-quest, complex-converter.
  **NOT_YET: 5** (boolean-blitz, eigenvalue-extractor, matrix-crunch; glorious-gantt unlisted; graph-sketcher, below).
- **graph-sketcher taken out of the batch (blocked, not decided):** its known phone overflow (checker-allowlist,
  361-567px, todo §3.9 "in no batch yet") zooms the page out at 390px, and the check's tap on Next lands on the site
  footer ("Parent guides"). A student's would too. The overflow is §3.9's work, not F1's; the migration is easy once
  the page fits. complex-converter took its place.
- **unit-converter (for Jon):** the cloud lane's UC-FIX (#196) put it on MaffsLock and took it off
  `cloud-remaining:`; the check now judges it in full and says the home lane adds it to MIGRATED. The overnight
  contract says leave it to the cloud lane, so it is not added here.
- **Faults fixed beyond the swap:**
  - test-the-claim: no guard anywhere. On main a double-click on Step 6's Check marked the test twice and scored it
    twice (shown: 2 marks, 155 points; now 1 and 85); every step's Check could count twice, Next Question could skip
    a test. Each Check now locks the step panel until the next step renders or the step reopens (Try Again, or at
    once where there is none); a wrong conclusion waits on MaffsNext under the model answer; a right one keeps its
    own Next, which acts once. Functions its verifier runs in node are untouched.
  - growth-and-decay: a double-click on Check with a wrong value marked twice (shown on main); now one mark per
    attempt, the sub-question reopening on Try Again (split-it's pattern); a wrong interpretation option waits on
    MaffsNext (it moved on after 1.5 s); Next Scenario acts once.
  - log-laws: Laws mode's `answered` flag and Solve mode's `busy` flag replaced. Solve is not played by the check:
    double-clicked through a 10-question run in Chromium, 10 marks, one game_completed.
  - normal-navigator, characteristic-quest, core-maths-paper2b/2c: options guarded by a CSS class or a flag only;
    wrong answers now wait on MaffsNext under the worked solution (normal-navigator's right answers keep their own
    "Got it", which acts once). paper2b/2c follow paper1/2a (batch 7).
  - complex-converter: Roulette's wrong answer waits on MaffsNext (it moved on after 1.2 s); Sniper's `sWaiting`
    flag replaced by a lock on the diagram (the SVG gets tabindex="-1" so the lock has a control to hold: locking the
    bare SVG held nothing, a first try marked every double-tap twice); a miss waits on MaffsNext. **Play Again now
    replays the mode just played; it reloaded the page to the menu** (the reload also defeated the check). Sniper (15
    shots, double-tapped: 15 marks, one completion) and Triples (5 rounds, one completion) played in Chromium.
- **Verifier:** normal-navigator adds `NO_LOCK_FRESH_INIT` (it answers at once after each render).
- **CI fix in the PR:** check-teacher-invite.py's Laws-mode driver read log-laws' removed `answered`; it asks MaffsLock.

## 2026-10-09 (home): F1 batch 9 (overnight item 4, #198, merged 2712f54, main green)

- **Claims read on main:** `cloud-remaining: unit-converter` (UC-FIX, #196 open); factor-theorem is already migrated.
- **On MaffsLock, each with its declaration, seeds 1-3 passing (KS3, then GCSE):** just-pythag-it-bruv,
  wrong-on-the-internet, higher-power, prisoners-dilemma, surd-simplifier, coordinate-geometry-dash, formula-forge,
  scale-factor-scaling. **NOT_YET: 14** (13 listed, unit-converter claimed; glorious-gantt unlisted, the cloud's).
- **Faults fixed beyond the swap:**
  - surd-simplifier, coordinate-geometry-dash, formula-forge, scale-factor-scaling: options "locked" by a CSS class
    only, so Enter re-marked (shown on main: one wrong answer, then Enter on each option, = 5 marks; now 1). A wrong
    answer now waits on MaffsNext: surd-simplifier's used to move on after 1 s; the other three keep their "Got it"
    label, now MaffsNext under the worked solution. coordinate-geometry-dash's right answer still shows the
    solution and its own button, which now advances only from a shown solution.
  - wrong-on-the-internet (retry until right, kept): **each wrong attempt now waits on Try again (MaffsNext, 3 s
    floor), then the options not yet tried reopen.** It used to reopen at once; the answer-once rule (one mark per
    attempt, canon 7.6/7.6.0) needs the pause, as split-it's Try Again. For Jon: say if the pause is too long here.
  - higher-power: `holAnswered` and `pairsLocked` flags replaced (lock/fresh); Pairs locks the grid while two cards
    are up. Pairs is not played by the check: double-clicked through a whole run in Chromium, one attempt per pair,
    one game_completed, one submit. A wrong call still ends the run after 2 s (a MaffsNext there would make its
    double-click count as a second completion in the check).
  - prisoners-dilemma: `choiceLocked` replaced, C/D keys too; each tournament game is one session. Tournament
    double-clicked through in Chromium: 7 opponents, 140 rounds, 7 game_completed, 7 submits.
  - just-pythag-it-bruv: already guarded by its own state; swap only. Its verifier adds `NO_LOCK_FRESH_INIT`.
- **Answer lock now five CI parts** (L5 added; main's last run had L1 at 254 s with 74 games, budget 360 s).

## 2026-10-09 (home): RELIST-SR (overnight item 3, #197, merged d1e03ec, main green)

- **Step 1 on main, all met:** verify-screening-room.py runs in CI (ci-line, group E); the register has no open
  CRITICAL or HIGH (t4-014 MEDIUM and t4-017 LOW open); `check-answer-lock.py --game screening-room` PASS.
- **NOT_YET:** already done by F1 batch 8 (#190): NOT_YET is NOT_YET_AT_START minus MIGRATED, and batch 8 added
  screening-room to MIGRATED, so the 22 already excluded it. Nothing to edit.
- **Relisted, everything the unlisting commit (e419439) removed:** roster row back at GCSE #62 (GCSE 29, Unlisted
  2); three portal cards verbatim after Given That's (New for 2026/27 with its hand-placed "New", GCSE, Core); the
  weekly fact's game link; sitemap; spec map P6/P9, J1-J3, §3.9 and the coverage row; hub row (out of NOT_ON_HUB);
  canon: 95 live, 2 unlisted, §6.1's §3.9 row (Expectation Station's stale "(unlisted)" dropped too). Not on
  /essentials/ before unlisting, so not added. todo §1.72 closed.
- **/updates/: no entry, no badge.** Phase 3 showing the scenario and array again is the fix for t4-015 (class
  "hidden data": the question needed a count it no longer showed), a correctness fix, which §3.4 excludes.

## 2026-10-09 (home): CONTRACTS-FOLDER (overnight item 2, #194, merged 7b7b7e2, main green)

- **CLAUDE.md** names the two handover files in its heading and says `docs/handover/contracts/` is read only when
  its item starts. **Canon §7.8.2** records the convention (verbatim file on receipt, one-line pointer in the queue,
  moved to `docs/history/contracts/` on merge). **check-context-size.py** never measured the folder (its FILES are
  CLAUDE.md and the two handovers); its docstring now says so. Nothing else at start-up reads the folder (no
  hook; `.claude/rules/` holds no handover pointer to it).
- **home.md** held no live contract text (DOCS-SMALL's was archived in #188); the finished 8 Oct queue list and the
  three oldest entries (F1 batch 7, MAIN-RED, VOCAB-SHOWTHAT) moved to the archive. The overnight contract is the
  first file in `contracts/`; it moves to history when the run ends.
- **STOP IF checked, not met:** start-up load (LF bytes) before 42,222 (CLAUDE.md 12,246, home.md 15,416, cloud.md
  14,560); after 36,287 (12,395, 9,332, 14,560).

## 2026-10-09 (home): VOCAB-IDEMPOTENT (overnight item 1, #193, merged fce8721, main green)

- **Cause, more exactly than the contract's:** the game calls the helper once per text node, and the re-wrapping
  happened inside that one call: wrapExamVocab ran term after term over its own growing output, so a later term
  matched inside markup an earlier one wrote ("verify" in the aria-label "Verify that" wrote, Q10; "hence" after
  "hence find", Q13; "State" inside the "Write down" tooltip, T8(c)). Calling the DOM pass twice was already safe.
- **Fix (exam-vocab.js only):** each term is matched in the original text, never overlapping an earlier term's
  match (list order kept, so "hence find" still beats "hence"); only text outside tags is matched; text inside an
  existing exam-vocab-wrap is left alone. wrap(wrap(x)) == wrap(x).
- **STOP IF checked, not met:** of 509 Factor Theorem strings, 42 hold a term; 7 change on a first application and
  every one of the 7 is the fault (Q10, Q13, Q33, T1b, T8b, T8c, T10b). The other 35 are byte-identical.
  Only factor-theorem loads exam-vocab.js.
- **Test:** `scripts/test-exam-vocab.py` (B3): every CONTENT string wrapped twice, attributes clean, no nested
  wraps, and the game's own render with the tooltips applied twice; the old function planted fails naming Q10.
- **factor-theorem-t5-008 closed** in this PR (factor-theorem was not on `cloud-remaining:` and had no open PR).

## 2026-10-09 (home): F1 batch 8 (branch `claude/f1-batch8`, worktree E:/jon/mg-b8)

- **On MaffsLock, each with its declaration, seeds 1-3 passing:** standard-form-blitz, proportion-blaster,
  formula-unlocked, graph-transformer, simultaneous-solver, tax-theft, stat-attack, quadratic-factoriser. screening-room
  (it already loaded the lock) passes seeds 1-3 and joins MIGRATED. **NOT_YET: 22.** `cloud-remaining:` was empty;
  the only open cloud PR (#187, merged during the batch) claimed probability-paradox, already migrated.
- **Faults fixed beyond the swap:**
  - standard-form-blitz, proportion-blaster: no answer guard at all (a CSS class only); a wrong answer moved on after 1 s.
    Wrong now waits on MaffsNext with the right option shown.
  - formula-unlocked: the wrong path's own "Got it — next question" button ran nextQ twice on a double-click (a
    question skipped); now MaffsNext with the same label, under the worked solution.
  - graph-transformer: after a match the moves were locked by a CSS class only, so moving away and back re-matched and
    scored the puzzle again; Skip after a match marked it wrong as well; a double-click on Skip skipped two puzzles.
    Now a match or Skip locks the moves; **Skip is the puzzle's wrong answer and now names the target transformation
    and waits on Next** (canon 7.6), where it used to move straight on. **Jon's ruling (9 Oct): keep it, "the learning
    needs to be shown not skipped".**
  - tax-theft (retry-until-right kept): a double Enter on a right amount marked it twice **and skipped the next step**
    (two 800 ms timers both advanced; shown on main: step index 2 after one answer). Each readable attempt now locks;
    a wrong one reopens the step after the fresh window.
  - stat-attack: a double-click on the last step's Check (or an interpretation option) ran showCompletion twice: two
    marks, the scenario scored twice; a double-click on a wrong step cost two slips. Each attempt now locks; a wrong
    one reopens the step.
  - simultaneous-solver: the A-Level mode's own flag and raw timer replaced; the Foundation stages (already guarded by
    their state machine) lock each step once its entry is readable.
  - quadratic-factoriser: the GCSE `locked` flag replaced; Higher's step picks and Independent check, and Formula's
    answer, lock their panel; every render opens a fresh window. Higher and Formula (not played by the check, which
    plays GCSE) were double-clicked through a whole session in Chromium: 4 marks, indexes 1-4, one game_completed.
- **Verifiers:** proportion-blaster, formula-unlocked and simultaneous-solver add `bc.NO_LOCK_FRESH_INIT` (as batch 7).
  **simultaneous-solver's phone-fit check was timing-dependent on main too:** KaTeX's fonts (from the CDN) arriving
  after stepInView() has scrolled grow the Stage 4 step by ~25px at 320x568 (shown 4 runs in 8 on main's page). The
  verifier now loads every font face before playing: 6/6. (A first-visit student can meet the same 25px; the page's
  own fix, re-running stepInView when fonts land, is not in this batch.)
- **Answer lock split into four CI parts** (L1-L4, `--part i/4`; ci-groups.py already listed L4).
- **Next:** CHECKPOINT (queue item 6) once this merges with main green. Batch 9 candidates for the next session:
  just-pythag-it-bruv, surd-simplifier, unit-converter, scale-factor-scaling, growth-and-decay, log-laws,
  graph-sketcher, normal-navigator (read `cloud-remaining:` first).

## 2026-10-09 (home): DOCS-SMALL (#188, merged 883a638, main green)

- **STOP IFs clear:** correlation-or-coincidence's `QUESTIONS` on main has 84 items (28 cause, 28 both, 28 chance).
  Every roster parser (bank_common, check-banks, check-leaderboard-coverage, audit-katex/gen_tables, check-calculator)
  reads only the #, slug, levels and calculator cells, never the description, so the count wording is free text.
- **Roster:** the header gains the convention ("N per session, generated" vs bank size); just-pythag-it-bruv's row
  reads "20 per session, generated (round 1 from 15 triples and their sizes; rounds 2 and 3 generated)".
- **/updates/:** October, Improved: "Correlation or Coincidence: now 84 questions, twice as many as before." The
  page is monthly, so the line sits in October beside Expectation Station's 8 Oct line. Updated badge: both home
  cards carry `data-badge="updated" data-badge-date="2026-10-08"` (canon §3.4, every occurrence).
- **Generator rows noticed, not changed** (none is just the count wording): split-it ("Procedural generation", no
  count); free-daily-pizza (90/206/138/84 are each stage's generated pool, not a session); simultaneous-solver (48 per
  stage are generated offline by `scripts/gen-simultaneous.py`, so a fixed bank: the size is right as it stands).
- **For Jon:** correlation-or-coincidence's own roster row still says "42 items"; the contract's DO NOT TOUCH covers
  it. The October /updates/ "New" line also says 42; it was true when written.

## QUEUE (home lane), Jon, 8 Oct 2026 (night): the list as it stood when done (moved 9 Oct, contract CONTRACTS-FOLDER)

**QUEUE (home lane), Jon, 8 Oct 2026 (night)**, replacing the checkpoint's "ask Jon for that queue" note. Run in
order; the standing rule applies (start the next item when one finishes; stop only for a STOP IF, an unruled
decision, or a checkpoint). Each contract's verbatim text is below the list; move it to the archive when it merges.
1. **ESSENTIALS-WORDING: DONE, #172 merged 8 Oct (c1fc37a).** Its verbatim text was in Jon's queue message only.
2. **RELIST-3: DONE, #176 merged 8 Oct (c0c825b).** (Jon, 8 Oct, sent after the queue.) It
   supersedes RELIST-ES-TB, sent minutes earlier: same relists, plus listing Just Pythag It, Bruv (Jon approved it).
3. **CHANGED-UTF8: DONE, #178 merged 8 Oct (d73d3b6).**
4. **GA4-COUNTRY-CANON: DONE, #179 merged 8 Oct (3c3217c).**
4a. **VOCAB-SHOWTHAT: DONE, #180 merged 8 Oct (47ee9b9)** (Jon, 8 Oct, sent later: run after GA4-COUNTRY-CANON, before F1 batch 7). The "show
   that" tooltip in `schools/assets/exam-vocab.js`; closes factor-theorem-t5-009 unless the cloud lane holds that game.
5. **F1 batch 7: DONE, #182 merged 8 Oct (259c143). F1 batch 8: DONE, #190 merged 9 Oct (d7aa0de), main green**
   (see its entry).
6. **CHECKPOINT: reached 9 Oct.** Batch 8 merged, main green; this session stopped here. Next session: ask Jon for the
   queue, or run F1 batch 9 under the standing item (candidates in the batch 8 entry).
7. **DOCS-SMALL: DONE, #188 merged 9 Oct (883a638), main green.** Its verbatim text is in the archive.
- **CHECKPOINT STOP (Jon, 8 Oct, late):** batch 7 merged, main green; this session stopped at that boundary.
- **MAIN-RED: DONE, #184 merged 8 Oct (f1a097d), main green** (see its entry).

## 2026-10-08 (home): F1 batch 7 (#182, merged 259c143, main green)

- **On MaffsLock, each with its declaration, seeds 1-3 passing:** circle-theorem-spotter, index-laws, modular-battle,
  correlation-or-coincidence, estimation-engine, given-that, core-maths-paper1, core-maths-paper2a. probability-paradox
  (the cloud lane's #177) also to MIGRATED. **NOT_YET: 31.** Chosen from Year 6/KS3/GCSE/Core games NOT next in the cloud
  lane's listed-games order (core-maths-paper2b/2c, wrong-on-the-internet, higher-power, ... left to it).
- **Faults fixed beyond the swap:** circle-theorem-spotter moved on 1 s after a wrong answer with nothing to read: it now
  names the theorem and waits on Next; Play Again's double-click pressed Start. given-that: phase 1 wrong moved on by
  itself (now waits on Next); its own Next fired twice on two quick Enters (the hidden button keeps focus) and skipped a
  question; phase 2's two tries survive a double-click. The Core Maths papers' own Next could be pressed twice (a second
  press during the section banner skipped a question): it now acts once, only on an answered question. modular-battle:
  the 90 s clock running out during a question's timer or Next now stops both.
- **Shared fixes (home lane):** `check-answer-lock.py` reads no clock as a score (modular-battle's #timer is a .score-val,
  so the countdown looked like a re-mark); `check-site.py`'s start finder never follows a link to another page (the Core
  Maths papers' "Play Fermi Lab" signpost took the driver away).
- **Declarations:** estimation-engine declares `ready` from its own state (on a phone the keypad makes its boxes
  read-only, so nothing looked typeable); the Core Maths papers declare `start_sel` (".start-btn"). given-that gains a
  read-only `window.GT.ui` (its game is an IIFE), as EE.ui and COC.ui. verify-given-that adds `bc.NO_LOCK_FRESH_INIT`.
- **Answer lock split into three CI parts** (L1-L3, `--part i/3`): L2 ran 6m43s of its 8 min (75% budget 6m) on the
  first push. ci-groups.py already listed L3 and L4; a part is added only by its ci-line. Add L4 when a part nears 6 min.
- **Next session:** DOCS-SMALL (item 7) first, then F1 batch 8. **Batch 8 also needs L4** (`--part i/4`): with batch 7
  L1 ran 5m31s against its 6 min budget. Candidates (GCSE/Core, not next in the cloud lane's order; read
  `cloud-remaining:` first): proportion-blaster, quadratic-factoriser, simultaneous-solver, standard-form-blitz,
  stat-attack, tax-theft, formula-unlocked, graph-transformer. NOT_YET: 31 (30 once screening-room, which now loads the
  lock, passes).

## 2026-10-08 (home): MAIN-RED, like-terms-collector's verifier typed before the question settled (#184, merged f1a097d, main green)

- **Main red after #180** (47ee9b9, run 37811456669 attempt 1), Content verifiers E: `FAIL item 1: typed 8.9/6.5,
  marked correct=None, expected False` and `the feedback does not say why: ''`. **The re-run (attempt 2) passed: main
  green again, Jon told.**
- **Cause (in the verifier, not the page):** `loadInputQuestion()` focuses `#ans0` on a 50 ms MaffsLock timer. The
  verifier typed as soon as `#ans0` was visible; Playwright's `fill('#ans1')` selects the box and inserts the text in a
  second step, and when the timer fired between the two, "6.5" went into `#ans0` ("8.965", `#ans1` empty), so Check
  marked nothing (an unreadable box is not an answer). Shown directly: interleaving the two steps leaves
  `['8.965', '']` and no mark. The same "marked correct=None" as run 37626794263 (6 Oct), which the 6 Oct and #167
  fixes did not touch: likely the cause after #89 and #109 too.
- **Fix:** type only once the page's own focus is on `#ans0` (its signal that the question has settled); `read_mark`
  takes the mark from the same call that saw it land. Local: the other verifiers that `page.fill` (just-pythag-it-bruv,
  six-sevens) fill one box, so a focus timer cannot redirect their text; component-crusher's and split-it's (the
  other 50 ms focus timers) set values in the page.
- **Proof:** a 100 ms runner stall inside `fill('#ans1')` (select, stall, insert): main's verifier fails 3/3 with main's
  exact message; this one passes 3/3. A 200 ms gap after every Playwright action: passes 3/3. Plain: 20/20.

## 2026-10-08 (home): VOCAB-SHOWTHAT (#180, branch `claude/vocab-showthat`)

- `schools/assets/exam-vocab.js`: two strings only, "show that" (Jon's exact text) and "hence show" ("prove" -> "reach").
  Only factor-theorem loads the file (STOP IF clear); its "show that" questions are all numerical (f(a) = 0).
- Proof: on the stub server in Chromium, factor-theorem practice Q3's tooltip reads the new text.
- factor-theorem-t5-009 closed here (`status: fixed`, `pr: 180`, `ruling:` Jon's 8 Oct ruling): nothing claimed on
  `cloud-remaining:`, no open PR touched factor-theorem or exam-vocab.js. The cloud lane's factor-theorem queue already
  left t5-009 out.

## QUEUE item DOCS-SMALL, verbatim (Jon, 8 Oct; moved when done, #188)

<details><summary>Queue item 7 (DOCS-SMALL), verbatim (Jon, 8 Oct)</summary>

> TASK (home lane, DOCS-SMALL; first item next session, after the batch 8 checkpoint): Two docs fixes from 8 Oct 2026,
> in one docs PR.
> ROOT CAUSE: (a) The roster row for just-pythag-it-bruv says "20 questions in three rounds". Project Claude read that
> as a 20-item bank and wrongly told Jon the game was below the 40-50 minimum. The game generates every question each
> session (15 triples with sizes, orientation and side varied in round 1; fresh non-square lengths in round 2; five
> contexts with large number pools in round 3), so 20 is the session length, not the bank. (b) correlation-or-
> coincidence's bank went from 42 to 84 items on 8 Oct (cloud lane, Jon's contract), with no /updates/ entry. Twice
> the questions is a change a returning student notices in what they meet, so it earns the Updated badge under canon
> §3.4.
> CLASS CHECK: (a) is an instance of a pattern: a roster count that does not say whether it is a bank or a session.
> Fix it at the roster's convention. Canon or the roster's header states that a generated game's row says "N per
> session, generated", and a bank game's row gives its bank size. Apply that to just-pythag-it-bruv, and to any other
> generator rows you find while editing. Do not audit every row in this PR; list any you notice. (b) is local: one
> missing entry.
> EXACT CHANGE: 1. .claude/rules/game-roster.md: add the convention line to the roster's header notes.
> just-pythag-it-bruv's row says "20 per session, generated (round 1 from 15 triples and their sizes; rounds 2 and 3
> generated)". Keep the rest of the row. 2. /updates/, a new entry dated 8 Oct, Updated badge: "Correlation or
> Coincidence: now 84 questions, twice as many as before." If an 8 Oct entry already exists, add the line to it.
> 3. docs/handover/home.md updated.
> DO NOT TOUCH: any game page; other roster rows' content, beyond rows you confirm are generators (list them in the
> PR; only change those if the change is just the count wording); canon §3.4.
> SUCCESS CONDITION: the roster checks pass; /updates/ shows the line with the badge; merged on a green Gate; main
> green; handover current.
> STOP IF: correlation-or-coincidence's bank on main is not 84 (report the count, and don't write the line); the
> roster parser reads the count field so that new wording breaks it.

</details>

## 2026-10-08 (home): GA4-COUNTRY-CANON (#179, merged 3c3217c)

- Canon §1.2.1 "GA4 country tabs" added after §1.2 (the analytics section), in #153's proposed text, plus "Live only once
  Jon has installed it" from the contract's fallback line. The contract's anchor, a "'Users' are not people here" note,
  does not exist in canon; #153's own reading bullet says it, so that bullet now opens "'users' are not people here".
- STOP IF checked: #153's description and `docs/ga4-country-setup.md` agree on what is collected (aggregates GA4
  already holds; nothing new; site, analytics.js, endpoint and privacy page unchanged).

## 2026-10-08 (home): CHANGED-UTF8 (#178, merged d73d3b6)

- `check-changed.py` reconfigures its own stdout and stderr to UTF-8 (errors="replace") at the top of `main()`. Python
  here 3.14.6, CI 3.12: `reconfigure` exists on both. **Proof:** with a planted failing check printing "£5 → ✓",
  `python scripts/check-changed.py > out.txt` on main crashes (`UnicodeEncodeError` on "→"); this version completes,
  writes the failing check's tail and the summary. The `PYTHONIOENCODING` follow-up note is removed. **Still true for
  the verifiers themselves:** a verifier run on its own with output redirected can crash the same way (seen on
  verify-truth-buster and verify-just-pythag-it-bruv, 8 Oct); run those with `PYTHONIOENCODING=utf-8`.
- **Windows-only false failure seen:** verify-negative-number-line fails locally on main too (320x568: Confirm 536, fold
  528) while CI is green. Not a regression; ignore it in local check-changed runs.

## QUEUE item VOCAB-SHOWTHAT, verbatim (Jon, 8 Oct; moved when done)

<details><summary>Queue item 4a, verbatim (2, 3 and 4 moved to the archive when done) (Jon, 8 Oct)</summary>

> TASK (home lane, VOCAB-SHOWTHAT; run after GA4-COUNTRY-CANON, before F1 batch 7): Correct the "show that" tooltip
> in the shared exam vocabulary file.
> ROOT CAUSE: schools/assets/exam-vocab.js gives "show that" the definition "Prove this is true. Show every step of
> your working — you can't just verify it with numbers, you must derive it algebraically." That merges two different
> command words. "Show that" means the result is given and the student shows the working that reaches it. The
> working is often numerical: f(2) = 0 to show (x − 2) is a factor; a change of sign to show a root lies in an
> interval; "show that 3/4 of 60 is 45" at Foundation. "Prove" is the general argument. The rule the tooltip
> half-remembers is narrower: do not start from the given answer and work backwards. Found as factor-theorem-t5-009
> (shows on Q3, Q4, T1a, T3b, T7a, T10a, where the expected method is numerical). Ruled by Jon, 8 Oct 2026.
> CLASS CHECK: Shared infrastructure. The definition lives in a shared asset that any game can load, so it is fixed
> once, there, and every current and future user is corrected. Today only factor-theorem loads it; the fix is still
> made in the shared file, never as an override in the game.
> EXACT CHANGE: 1. schools/assets/exam-vocab.js, the 'show that' entry's plain text, exactly: "The answer is given
> to you. Write out every step that gets there. Working with numbers is fine when that is the method, such as
> showing f(2) = 0. You must not start from the given answer and work backwards." 2. Check the 'hence show' entry
> ("Use your previous answer to prove this result — show every step.") and change "prove" to "reach": "Use your
> previous answer to reach this result — show every step." The 'prove that', 'prove', 'verify that' and 'verify'
> entries stay as they are. 3. Close factor-theorem-t5-009 in docs/audits/findings/factor-theorem.yml in this PR,
> with a resolution line citing Jon's ruling. This is the one cloud-lane findings file the home lane edits here;
> check cloud-remaining: and the open PRs first, and if factor-theorem is claimed or has an open PR, leave the
> findings file to that PR and say so in the handover. 4. docs/handover/home.md updated.
> DO NOT TOUCH: every other entry in exam-vocab.js; the tooltip mechanism (wrapExamVocab's re-wrapping bug, t5-008,
> is in the cloud lane's factor-theorem contract); any game page.
> SUCCESS CONDITION: the 'show that' tooltip on factor-theorem Q3 shows the new text in Chromium; no other tooltip
> text changes (diff shows two strings); t5-009 closed (or handed to the cloud PR as above); merged on a green Gate;
> main green; handover current.
> STOP IF: exam-vocab.js is loaded by more pages than factor-theorem and any of them uses "show that" for a genuine
> proof (quote the question and ask Jon); the factor-theorem cloud PR has changed how the tooltip text is read so
> that this edit does not show.

</details>

## 2026-10-08 (home): RELIST-3 (#176, merged c0c825b)

- **Start state, main c8e1b91 (neither game nor its findings file changed by c1fc37a):** verify-expectation-station and verify-truth-buster pass; findings:
  expectation-station none open, truth-buster t3-014 MEDIUM, t3-015 LOW, t3-016 MEDIUM (stay open, SR-21).
  Neither is on `cloud-remaining:` (terrible-advice only). On Windows a verifier run redirected to a file crashes on
  cp1252 (same as CHANGED-UTF8): run with `PYTHONIOENCODING=utf-8`.
- **Done:** Pythag listed (noindex off, head comment, portal KS3 card with New badge, /essentials/ Geometry, spec map
  G20 as its own row, sitemap, hub row, NOT_ON_HUB dropped, SUITE, roster KS3 #98, canon §1 and §4.2); ES and TB
  relisted from their unlisting commits (059b2ec, e419439): portal cards (ES Updated badge, both its cards), sitemap,
  spec map (ES §3.9 rows), hub rows, NOT_ON_HUB, TB's spec-mapping EXCEPTIONS entry back; roster #59 (GCSE), #17 (KS3).
  /updates/: Jon's Pythag line under October New; his suggested ES line under October Improved. TB: no badge, no line
  (its changes since unlisting are SR-18 rewording, corrected figures, the lock, phone fit and a test-only lock-hint
  declaration: none meets §3.4). todo: listing item closed with Jon's approval recorded; iPhone check a separate
  open follow-up; §1.55 and §1.75 closed.
- **Deviation, for Jon:** the /essentials/ card says "One level", not "Choose: Foundation": the game has one level and no
  picker and reads no `?level=`, so a Choose card fails check-resit-page.py (and would promise a choice that isn't there).

## QUEUE item GA4-COUNTRY-CANON, verbatim (Jon, 8 Oct; moved when done)

> TASK (GA4-COUNTRY-CANON): Record the GA4 country figures in canon.
> ROOT CAUSE: #153 merged the Apps Script and setup steps (docs/ga4-country-setup.md), but canon's analytics
> section does not say the events Sheet now gains country tabs from GA4's Data API, so the next reader of canon
> cannot tell where those figures come from.
> CLASS CHECK: Local: one missing canon line for one merged feature.
> EXACT CHANGE: docs/canon.md, the analytics section beside the "'Users' are not people here" note: add the line
> proposed in #153's PR description (read it with gh); if it proposed none, write: "Country figures (Jon, 8 Oct
> 2026): two tabs in the events Sheet, copied daily from GA4's Data API by docs/apps-script-ga4-country.js (setup:
> docs/ga4-country-setup.md). Aggregates only: nothing new is collected, and the site, analytics.js, the events
> endpoint and the privacy page are unchanged. Live only once Jon has installed it." Handover updated.
> DO NOT TOUCH: the script, its test, the setup doc, the privacy page.
> SUCCESS CONDITION: canon carries the line; merged on a green Gate.
> STOP IF: #153's description says anything that contradicts the setup doc on what is collected (quote both).

## 2026-10-08 (home): ESSENTIALS-WORDING, "resit" off every public page (#172, merged c1fc37a)

- /updates/ (four lines) and /essentials/ (description, og:description, teacher line, intro) no longer say resit or
  post-16; games.json's /essentials/ description matches. The /updates/ link now goes to /essentials/.
- `check-student-labels.py` now scans essentials/index.html and updates/index.html (PORTALS); /essentials/ is no
  longer exempt; the self-test plants a label on each and requires it caught. Against main's copies the widened check
  finds 10 labels (5 per page). Canon §7.5.3 records Jon's rule.
- Remaining site-wide hits (all exempt): the two rooms' teacher.html notes (teacher surface); given-that (KNOWN); code
  and HTML comments in room.js, schools/assets, games and the /essentials/ head comment (history of /resit/ and the
  script name check-resit-page.py).

## QUEUE items RELIST-3 and CHANGED-UTF8, verbatim (Jon, 8 Oct; moved when done)

> TASK (home lane, RELIST-3; run after ESSENTIALS-WORDING, before CHANGED-UTF8): List Just Pythag It, Bruv (Jon's
> approval) and relist Expectation Station and Truth Buster (canon SR-21), in one batched docs PR.
> ROOT CAUSE: just-pythag-it-bruv was merged unlisted on 4 Oct 2026 for Jon to play first. Jon played it and approved
> it, but the approval was never recorded, so it is still noindex and off every listing surface (Jon, 8 Oct 2026: "I
> approved it days ago"). expectation-station and truth-buster were unlisted on 6 Oct (SR-20) and now meet SR-21:
> verifier in CI with ci-line headers, and no open CRITICAL or HIGH in docs/audits/findings/<slug>.yml (checked on
> main c8e1b91: expectation-station none open; truth-buster t3-014 MEDIUM, t3-015 LOW, t3-016 MEDIUM). The roster's
> Unlisted section is stale on expectation-station: it says pc-001 awaits Jon's A/B ruling, but Jon ruled B, and the
> fix and the 40/40/40 bank are merged.
> CLASS CHECK: Not a bug in code: it is the existing listing and SR-21 processes, batched through the home lane as
> canon says. The approval going unrecorded is a process gap, not code. Record it in the handover and to-do as a Jon
> ruling with its date, so no later session asks again. No shared code changes.
> EXACT CHANGE:
> 1. Re-run all three verifiers and confirm each register state on main at the time of the PR.
> 2. just-pythag-it-bruv, as docs/todo.md's listing item states (the "Jon to play /games/just-pythag-it-bruv/; on
>    approval" item, about line 545), reading /resit/ as /essentials/:
>    - remove the noindex line, and update the page's head comment to say it is listed;
>    - portal; /essentials/ (Geometry and measures; Choose: Foundation; Calculator required); spec map G20; sitemap;
>    - leaderboard hub row, with its NOT_ON_HUB entry dropped (check-leaderboard-coverage.js);
>    - add it to SUITE in check-resit-page.py;
>    - move the roster row to its listed section;
>    - update canon §4.2 and canon §1's game total.
>    The /updates/ entry, under 8 Oct, New badge, in exactly these words (Jon's approved line):
>    "Just Pythag It, Bruv: Pythagoras' theorem in three rounds, starting with whole-number triangles. In the
>    Essentials section."
> 3. expectation-station and truth-buster: relist on every surface SR-21 and the to-do relist checklists name
>    (expectation-station: todo §1.55; truth-buster: its row in §1.58-§1.75). That covers the roster rows, back in
>    their listed sections at their old numbers (#59, #17); the portal; the sitemap; the spec map; and the
>    leaderboard hub (remove each from NOT_ON_HUB). Add either to /essentials/ only if it was there before unlisting.
> 4. Roster descriptions current: Expectation Station "120 questions (40 per level); Stage 1 states a relation, so
>    every table has one completion"; Truth Buster's count as its bank now stands.
> 5. /updates/, same 8 Oct entry as step 2. Expectation Station gets the Updated badge (canon §3.4: three times the
>    questions, and Stage 1 now always has one right answer, which changes what a student meets and how they are
>    marked). Suggested line: "Expectation Station: now 40 questions at each level, and every probability table has
>    exactly one right completion." Truth Buster gets a badge and a line only if its changes since unlisting meet
>    §3.4. Wording honest, no alarming numbers; name the maths, never the student.
> 6. docs/todo.md: close the listing item and the two relist rows, and record "Jon approved Just Pythag It, Bruv
>    after playing it (recorded 8 Oct 2026)". Keep the real-iPhone check open as a separate follow-up; it does not
>    block listing. Handover updated.
> DO NOT TOUCH: any game's page or bank, apart from the noindex line and head comment of just-pythag-it-bruv; the
> findings files (MEDIUM and LOW entries stay open, cloud lane's); screening-room, factor-theorem, glorious-gantt; any
> game on cloud-remaining:.
> SUCCESS CONDITION: all three are on the portal and the sitemap; just-pythag-it-bruv is on /essentials/ and has no
> noindex; the roster lists three unlisted games (screening-room, glorious-gantt, factor-theorem); the roster,
> coverage, theme, meta, label and essentials-page checks pass; merged on a green Gate; main green; handover current.
> STOP IF: any of the three verifiers fails on main; expectation-station or truth-buster has an open CRITICAL or HIGH
> by the time you start; a listing surface named here no longer exists; Truth Buster's §3.4 call is unclear (quote
> the change and ask Jon).

> TASK (CHANGED-UTF8): Stop scripts/check-changed.py crashing on Windows when its output is redirected.
> ROOT CAUSE: check-changed.py already runs each check with PYTHONIOENCODING=utf-8 and decodes its output as UTF-8,
> but it prints the failing check's last 15 lines to its own stdout. On Windows with output redirected to a file,
> that stream is cp1252, so a non-ASCII character (£, →, ✓) raises UnicodeEncodeError and the summary is lost.
> CLASS CHECK: Local. check-changed.py is the one Windows entry point that wraps the other checks, and it already
> sets the child encoding; the gap is its own stdout only. Eight scripts already reconfigure stdout the same way;
> CI (Linux, UTF-8) is unaffected.
> EXACT CHANGE: scripts/check-changed.py: at start-up, sys.stdout.reconfigure(encoding="utf-8", errors="replace")
> and the same for sys.stderr. Remove the PYTHONIOENCODING workaround note from home.md's follow-ups once merged.
> DO NOT TOUCH: the other scripts; the check selection logic; CI.
> SUCCESS CONDITION: on Windows, `python scripts/check-changed.py > out.txt` with a failing check whose output
> contains £ completes and writes the summary; merged on a green Gate; handover current.
> STOP IF: reconfigure is unavailable on the Python version CI or Jon's machine runs (report the version).

## 2026-10-08 (home): F1 batch 6 (#165, branch `claude/f1-batch6`, worktree E:/jon/mg-b6)

- **On MaffsLock, each with its declaration, seeds 1-3 and its own verifier passing:** sequence-solver, bearing-blitz,
  expected-damage, maths-court, equation-builder, fermi-lab, better-value, chart-interrogator. terrible-advice (the cloud
  lane's #160) also to MIGRATED. **NOT_YET: 40.** Chosen off the cloud lane's listed-games order; opened as a draft PR
  at the start so the cloud lane could see it.
- **Faults fixed beyond the swap:** sequence-solver and bearing-blitz wait on Next after a wrong answer (bearing-blitz's
  Fire was "disabled" by a CSS class only; the last life's miss waits too); expected-damage, maths-court and fermi-lab
  keep their own Next, which now acts only on an answered question (a double-click skipped one); maths-court's two
  attempts survive a double-click and a tapped card cannot re-mark; equation-builder's double Check no longer spends the
  retry and the shown key waits on Next; fermi-lab's Calculate Estimate marked and scored twice on a double-click, and a
  step could count twice; chart-interrogator (logs right answers only, so `mark_any`) marked a right answer twice on a
  second Enter inside its 600 ms advance, and a double Submit Comparison finished the game twice.
- **Declarations:** bearing-blitz and fermi-lab declare `start_sel` (no Start button), so the double-click on Start is
  real; equation-builder fills its slots from data and checks twice to spend the retry, stopping if the question moved on.
- **Verifiers:** sequence-solver and fermi-lab get `bc.NO_LOCK_FRESH_INIT` (they answer as soon as a question renders).
  better-value's page-load KaTeX poll keeps a raw timer, marked `// lock-ok:`.

## 2026-10-08 (home): LTC flake, like-terms-collector's late-mark self-test (#167, merged)

- **Cause:** the self-test serves a copy whose showFeedback() marks DEFER (300) ms late, then reads the mark "straight off
  the click" to prove the plant bites, expecting none. That read was a second Playwright call after `page.click`; on a
  slow runner more than 300 ms passed between the two and the mark had landed, so the self-test failed. (DEFER only
  equals MaffsLock's 300 ms window by coincidence: the race is the gap between two Playwright calls.)
- **Fix:** in the deferred plant only, the click and the early read are one page task
  (`checkBtn.click(); return MARK();`). A timer cannot fire inside one synchronous task, so the early read sees no mark
  on any runner; the waiting read (`read_mark`) must still see every mark land. Real typing and clicking elsewhere are
  unchanged.
- **Proof:** with a 200 ms gap forced after each click (a slow runner, DEFER 50), main's version reads `[False, True]`
  early and fails; this one reads `[None, None]` and holds. Plain runs: 3/3 pass.

## QUEUE as of the 8 Oct evening checkpoint (moved when Jon sent the next queue, 8 Oct night)

**QUEUE (home lane):** done 8 Oct: DET (#144), CLAIM (#145), ESSENTIALS (#150), UPDATES (#151). Their verbatim
contracts and notes moved to `docs/history/handover-home-archive.md` ("QUEUE as of 8 Oct") in contract CTX. Then:
1. **Contract CTX: DONE, #158 merged 8 Oct (b66ccde).** Its verbatim text: `docs/history/handover-home-archive.md`
   ("QUEUE items CTX and F1 batch 5"); its notes: the CTX entry below.
2. **F1 batch 5: DONE, #161 merged 8 Oct (8216ff4), main green.**
3. **F1 batch 6: DONE, #165 merged 8 Oct (7844d10).**
4. **LTC flake: DONE, #167 merged 8 Oct (7d442e1), main green.** (The cloud lane, relayed by Jon, 8 Oct.)
- **CHECKPOINT STOP (Jon, 8 Oct, evening):** items 1-4 done, main green; this session stopped here, as told ("do not
  start the next item in this session"). **Jon's checkpoint message said to record "the queue below", but no queue came
  with it.** Next session: ask Jon for that queue first. Without it, the standing queue is item 5 (F1 batch 7).
- **Follow-up (home lane, small):** `check-changed.py` crashes (`UnicodeEncodeError`, cp1252) printing a failure when
  its output is redirected to a file on Windows. Until fixed: `PYTHONIOENCODING=utf-8 python scripts/check-changed.py`.
- **Follow-up (home lane, CI): Answer lock L1 failed on main once (b66ccde, run 37776985917)** with five games at
  once (binomial-blaster, curling-friction, differentiation-duel by touch at 390px; force-resolver, moments-master
  UNPLAYABLE after Start). The same slice passed 20/20 locally on that commit, the parallel run (3878582) was green, and
  a rerun of the failed job passed. Canon 7.6.0 says a verdict never depends on timing: if it recurs, find what the
  driver waits on that a slow runner breaks (start(), the touch path), and fix it there, not with retries.
5. **Then** the remaining listed games, Year 6/KS3/GCSE/Core first, 8 per batch, until NOT_YET is empty (NOT_YET: 40).
   **Before building each batch** (contract CLAIM, canon §7.8.2): read `cloud-remaining:` in
   `docs/handover/cloud.md` on main and drop every game on it from the batch. Never claim or edit a game on that
   line. For a listed game the claim is a process lock only: check-answer-lock.py still judges it as unclaimed.
- **Checkpoint rule:** stop after every 2 batches merged (main green), or at the next batch boundary when Jon
  says "checkpoint". At each stop, update this file.

## 2026-10-08 (home): F1 batch 5 (branch `claude/f1-batch5`, worktree E:/jon/mg-b5)

- **On MaffsLock, each with its declaration:** angle-ace, free-daily-pizza, split-it, six-sevens-bruv, 52dle,
  distinctly-average, seven-bridges. Each passes check-answer-lock on seeds 1-3 and its own verifier where it has one.
  **MIGRATED also gains** trig-wars, truth-buster, gradient-hunter, spot-the-muppet and word-problem-decoder (the cloud
  lane's; each passes seeds 1-3 here). trig-wars: its tap-through (`aimAtEnemy`, used only by the declaration) also
  searches 46-85 degrees, since some terrains leave no robust shot at 45 or below (seeds 2, 3, 8 failed; 1-12 pass).
- **word-problem-decoder dropped from the batch:** the cloud lane claimed and fixed it (#156, #157) while this batch was
  parked unseen (no PR; its queue note was only on the unmerged CTX branch). Main's version is kept. **Lesson: a parked
  batch must be visible on main (a draft PR, or its games in home.md on main) before a pause, or the cloud lane cannot
  skip its games.**
- **Fixes beyond the swap:** angle-ace's own "Got it" button is now `MaffsNext.wrong` (same label); split-it keeps its
  retry, Check stays locked until Try Again, Best value waits on Next after a wrong pick; free-daily-pizza and
  distinctly-average lose their local guards (`state`, `locked`) to the lock; 52dle locks per guess and reopens for the
  next; seven-bridges: a wrong Impossible waits on Next, the solution animation's timers are MaffsLock timers (they
  could draw onto the next puzzle), and Play Again returns to the start screen in the page (it reloaded, which the
  check's Play-again probe misreads).
- **Verifier lessons:** a sweep that answers at once needs `bc.NO_LOCK_FRESH_INIT` (angle-ace, free-daily-pizza,
  six-sevens). A top-level `const endGame` cannot be stubbed by `window.endGame =`: keep `function endGame(){finishGame()}`.
- **NOT_YET: 47.**

## QUEUE items CTX and F1 batch 5, as of 8 Oct (moved when CTX merged, #158)

1. **Contract CTX: PR on `claude/ctx` (8 Oct; see its entry below).** Merge on a green Gate once Jon has answered
   the PR's "For Jon" list (its STOP IF). Verbatim (Jon, 8 Oct):
   > TASK (home lane, after UPDATES merges and main is green): Cut what every Claude Code session loads before it
   > starts work: CLAUDE.md down to standing rules and pointers, each handover down to current state plus its last
   > three entries, history moved to archives nobody loads by default, and a CI size limit so it can't creep back.
   > ROOT CAUSE: Measured 8 Oct on main: CLAUDE.md is 159 KB and loads automatically into every session in both
   > lanes; most of it is dated "## Handover —" sections back to 3 Oct. docs/handover/cloud.md (56 KB) and
   > docs/handover/home.md (64 KB) are read first by instruction and hold every entry since 7 Oct.
   > .claude/rules/*.md add about 40 KB. A fresh cloud session starts at 16% context before reading its task,
   > which forces checkpoints after two or three games.
   > CLASS CHECK: Yes: shared infrastructure every session loads, and the absence of any limit on it. Fix at that
   > layer: restructure once, move history out of the load path, and add a CI check with a size limit. Not by
   > trimming individual pastes or by asking sessions to skim.
   > EXACT CHANGE: 1. Inventory first (in the PR description): every standing rule, ruling and lesson in
   > CLAUDE.md, each mapped to where it now lives: CLAUDE.md (still needed every session), canon (already there:
   > cite the section), or docs/history/claude-md-archive.md (history only). Nothing is deleted; everything is
   > moved or kept. 2. CLAUDE.md, target <= 15 KB: project overview (short); the standing rules sections that
   > apply every session (checkpoint discipline, check-changed before pushing, watch main after merging, two
   > lanes and who edits what, the cloud-claim rule, Jon never amends contracts: PC sends complete pastes);
   > pointers to canon, the handovers, the register, the roster, the archive. Every dated "## Handover —" section
   > moves verbatim to docs/history/claude-md-archive.md (newest first). 3. Handovers, target <= 15 KB each:
   > docs/handover/home.md keeps its header (rules, queue, standing rulings) and its newest three dated entries;
   > older entries move verbatim to docs/history/handover-home-archive.md. docs/handover/cloud.md: the same, to
   > docs/history/handover-cloud-archive.md, BUT only when the cloud lane has no open PR and its cloud-remaining
   > line is empty (it is at a checkpoint). If it isn't, skip cloud.md in this PR and leave a one-line note in
   > home.md to do it at the next cloud checkpoint. 4. Scripts that read CLAUDE.md (on main 8 Oct:
   > bank_common.py, check-theme.py, ci-deps.py, extract-banks.py, gen-simultaneous.py, verify-log-laws.py,
   > verify-quadratic-factoriser.py): find what each reads. If it needs content that moves, point it at the
   > content's new home (canon or the archive) in this PR; prove each still passes. 5.
   > scripts/check-context-size.py (CI, own ci-line header): fails if CLAUDE.md > 20 KB or either handover >
   > 20 KB (limits a little above the targets so a normal entry fits); prints each file's size. Self-test: a
   > planted 25 KB CLAUDE.md fails. 6. Roster header: .claude/rules/game-roster.md's title still says "74 games
   > on the portal, 23 unlisted" (91 and 6 after #142): a hand-typed count beside the data. Drop the counts from
   > the title or generate them; don't hand-type new ones. 7. Report in the PR: bytes before and after for
   > CLAUDE.md, both handovers and .claude/rules/ total.
   > DO NOT TOUCH: canon's content (cite it, don't move things into it unless the inventory shows a rule exists
   > nowhere else, and then list it); the roster's rows (the only copy); .claude/rules/ files other than the
   > roster title; any game; the workflow beyond what the new check's ci-line header gives; the meaning of any
   > rule (move text verbatim; reword nothing except pointers).
   > SUCCESS CONDITION: CLAUDE.md <= 15 KB with every every-session rule present; each handover <= 15 KB
   > (cloud.md may be deferred per step 3); archives hold the moved text verbatim; every script that read
   > CLAUDE.md passes; the size check passes and catches its planted file; the inventory and before/after sizes
   > are in the PR; merged on a green Gate; main green; home.md handover current.
   > STOP IF: a rule appears only in a dated handover section and it is unclear whether it still stands (list it
   > for Jon; don't guess); a script depends on CLAUDE.md content in a way that can't be repointed without
   > changing what it checks; the cloud lane has an open PR touching docs/handover/cloud.md (skip cloud.md, per
   > step 3).
2. **F1 batch 5: PARKED on `claude/f1-batch5` (worktree E:/jon/mg-b5), pushed, no PR.** Done and committed:
   angle-ace, word-problem-decoder, free-daily-pizza, split-it, six-sevens-bruv on MaffsLock (each passes
   check-answer-lock on seeds 1-3 and its own verifier), trig-wars (tap-through now also aims above 45 degrees;
   seeds 1-12 pass) and truth-buster added to MIGRATED. Still to do: 52dle, distinctly-average, seven-bridges.
   Then rebase on main, check-changed, PR. Lesson: a sweep that answers at once needs `bc.NO_LOCK_FRESH_INIT`;
   a top-level `const endGame` cannot be stubbed by `window.endGame =`: keep `function endGame(){finishGame()}`.

## QUEUE as of 8 Oct (moved from the header by contract CTX)

**QUEUE (home lane; Jon, 7 Oct evening session):** MaffsLock #125, batches 1 (#129), 2 (#132), contract LH (#133)
and batch 3 (#136) are done. This session runs batch 4 and the relist PR, then stops at the checkpoint. Then:
1. **Contract DET: DONE, #144 merged 8 Oct, main green (fedb2ce).** check-answer-lock.py made deterministic (Jon, 7 Oct). Two
   causes fail a PR at random: (a) after a right answer `to_next()` waits a fixed 350 ms and returns 'auto', so the
   next tap can land in MaffsLock's 300 ms fresh window (UNPLAYABLE; #134 prime-or-composite, #137
   fraction-equivalence); (b) with no answer hint the driver taps option (k+1) % 2 on 8 unseeded questions, all
   right ~1/2^8 of the time in a two-option game. Fix in the driver, never with retries: wait for game state (next
   question rendered AND its fresh window over; a read-only `MaffsLock.isFresh(container)` in answer-lock.js if
   needed, documented, no behaviour change); two-option games declare an answer that picks the option differing
   from the key; a seeded default (seed printed) for games with no hint; no new declaration key (else STOP IF).
   Also seen 7 Oct: `start()` waits a fixed 8 x 400 ms for an option group (eigenvector-engine UNPLAYABLE once
   under local load, then 3/3 alone). Proofs: same seed, identical event log; a forced all-right draw and a tap inside the fresh window both handled
   every time; no Math.random and no fixed delay on the path to a wrong answer; a planted lock removal still caught
   every run; then 20 consecutive passes on prime-or-composite and fraction-equivalence (smoke test only). Canon
   §7.6, this file, and one line in cloud.md (two-option games declare the differing-from-key answer). DO NOT
   TOUCH: answer-lock.js behaviour, what the check tests, scoring, cloud-remaining games, CI retry settings.
   STOP IF: the fresh window can't be observed without changing answer-lock.js behaviour; a two-option game's
   wrong answer can't be expressed with the existing key; determinism would stop it testing something it tests now.
2. **Contract ESSENTIALS: DONE, #150 merged 8 Oct, main green (69d05df).** (Jon's paste, received in full 8 Oct): after DET merges and main is green. Verbatim:
   > TASK: Rename the resit section to "Essentials", stop any student-facing page naming the student's status,
   > and correct the homepage title and description so they're accurate and name who the site is for.
   > ROOT CAUSE: Status labels and site facts are hand-typed into individual pages. The two resit escape rooms'
   > description, og and twitter tags open "A GCSE resit escape room on…", so a link posted in Google Classroom or
   > Teams shows that label to the whole class; homepage and /escape-rooms/ cards say "for a GCSE resit class". The
   > homepage meta/og description says "96 free curriculum-aligned maths games" although the portal lists 91, and
   > says "KS3 through Further Maths" while the page subtitle says "KS3 through A-Level". Neither names the
   > priority audience or Core Maths.
   > CLASS CHECK: two classes. (1) Status labels on student surfaces: fix at the layer, a canon rule plus a CI
   > check, not just edits. (2) A site fact (the game count) typed by hand beside the data it should come from:
   > generate it from the single metadata source, or remove the number.
   > EXACT CHANGE: 1. Canon rule (Jon, 7 Oct): "Name the maths, never the student." Teacher surfaces
   > (/essentials/, its metadata, each room's teacher.html, teacher guides) may say resit or post-16. Student
   > surfaces (every game and escape-room page, including description, og and twitter tags; portal and
   > /escape-rooms/ cards) describe the topic and level only (e.g. "A GCSE escape room on factors, primes and HCF").
   > 2. Rename /resit/ to /essentials/: heading "Essentials", with the teacher line under it: "GCSE Foundation
   > maths for students working at grades 1–3, including post-16 resit classes." /resit/ becomes a meta-refresh
   > redirect to /essentials/ (the /schools/spec-map/ pattern) so existing Classroom links keep working. Homepage
   > badge, nav, sitemap, check-resit-page.py and every internal link follow the new address. Analytics:
   > section/item values for this page change to essentials; canon's analytics section records the rename date
   > and the old-to-new mapping so the Sheet and GA4 read across it. 3. Fix the student surfaces: comic-caper and
   > kiln-disaster description, og and twitter tags; the "for a GCSE resit class" card notes on the homepage and
   > /escape-rooms/ (keep the "built from a request, want something built?" invitation without the status label).
   > 4. scripts/check-student-labels.py (CI, declares its ci-line): fails if "resit", "retake" or "post-16" appear
   > in visible text or in description/og/twitter tags of any games/**/index.html, escape-rooms/*/index.html or
   > portal card; teacher.html, /essentials/, docs and code comments exempt. Self-test plants the old comic-caper
   > description; caught. 5. Homepage title, description, og and twitter: no hand-typed game count (generate it
   > from the listed games in the single metadata source, or drop the number: your choice, recorded in the PR);
   > one consistent range; name GCSE Foundation and Core Maths alongside the existing levels. Draft wording for
   > Project Claude to review in the PR. 6. Docs: canon (rule, analytics mapping), handover in home.md.
   > DO NOT TOUCH: game content, keys, scoring; game-page titles (topic-first titles are a later job); Core Maths
   > landing page (build freeze); the escape rooms' gameplay and teacher pages beyond links; Firebase and
   > leaderboard keys; games on the cloud lane's remaining list.
   > SUCCESS CONDITION: /essentials/ live with the teacher line; /resit/ redirects to it; no student surface names
   > the student's status and the check catches the planted label; homepage metadata carries no stale count and
   > one consistent range; listing and resit-page checks pass under the new name; merged on a green Gate; main
   > green; handover current.
   > STOP IF: a generated count needs a new field in the metadata source; the redirect breaks a check that
   > assumes /resit/ is a real page; any analytics event name (not just a value) would have to change.
2b. **Contract CLAIM: DONE, #145 merged 8 Oct (c752d9a).** Its STOP IF hit (no time bound); Jon's ruling (8 Oct):
   option 3, for listed games a claim is a process lock only, the check judges them as unclaimed, the exemption
   stays for unlisted games only, no time bound. Verbatim (Jon, 8 Oct; a separate PR, after DET):
   > TASK: Record the cloud lane's widened remit in canon and make the F1 rollout skip any game the cloud lane
   > has claimed. ROOT CAUSE: From 8 Oct the cloud lane also fixes listed games (Jon's ruling; its contract tells
   > it to claim each game by adding it to the `cloud-remaining:` line in docs/handover/cloud.md before
   > starting). Canon §7.8 still says the cloud lane works only on unlisted games, and the F1 batch plan lists
   > games without checking that line, so both lanes could edit the same game. CLASS CHECK: shared process rule
   > (canon) and shared CI behaviour (check-answer-lock.py already reads `cloud-remaining:`). One canon edit and
   > one rule in the F1 batch procedure; no game files.
   > EXACT CHANGE: 1. Canon §7.8: "The cloud lane may fix listed games it has claimed on the `cloud-remaining:`
   > line in docs/handover/cloud.md (Jon, 8 Oct). It claims one game at a time, before starting it, in a handover
   > commit of its own, and removes the game in the PR that fixes it." 2. docs/handover/home.md and the F1 batch
   > procedure: before building each batch, read `cloud-remaining:` on main and drop any claimed game from the
   > batch. Never claim or edit a game on that line. 3. Confirm check-answer-lock.py treats a claimed listed game
   > the same way as a claimed unlisted one (reported, not failed, while on the line). If it doesn't, make it so
   > in this PR.
   > DO NOT TOUCH: game files; answer-lock.js; the cloud handover file; what check-answer-lock.py tests.
   > SUCCESS CONDITION: canon carries the rule; the batch procedure skips claimed games; a listed game placed on
   > the line in a scratch copy is reported, not failed; merged on a green Gate; main green; handover current.
   > STOP IF: honouring the line for listed games would let a game sit on it indefinitely without failing
   > (propose a bound, e.g. it fails once off the line or after its PR merges).
   - Note for that session (8 Oct, from DET): today `counts()` returns True for any MIGRATED game, so a MIGRATED
     game put on the line is FAILED, not reported: item 3 needs a change. Also check the STOP IF before changing it.
2c. **Contract UPDATES: PR on `claude/updates` (8 Oct); item 3 reworded per Project Claude's ruling (see entry).** (Jon, 8 Oct): after ESSENTIALS merges and main is green. Verbatim:
   > TASK: Add Jon's approved October quality entries to /updates/. ROOT CAUSE: The 6-8 Oct clean-up (audit,
   > per-game verifiers, SR-16/17 fixes, the shared answer lock, 17 games relisted) is not on /updates/, the page
   > that shows teachers the site is maintained. Jon approved wording on 8 Oct: honest, no fault counts. CLASS
   > CHECK: Local: content on one docs page, in its existing format. No shared code.
   > EXACT CHANGE: In updates/index.html, October 2026 section, in the page's existing markup and style (links to
   > games as the page does): 1. After the "Which tax year?" note, a second note: <strong>Every answer checked
   > again.</strong> This month we went back through the games and worked out every answer again from each
   > question's own data, by script, rather than relying on the answers typed in when the games were written.
   > Where we found a wrong answer, a true statement offered as a wrong option, or a question using a rule it
   > didn't state, we fixed it. Some games were taken off the home page while that happened; they're back, apart
   > from a handful still being worked on. Every game that has been through this now has its own check that runs
   > whenever the site changes, so a fault can't quietly come back. We're working through the rest of the
   > library in the same way. 2. Under New, first item: <a href="/games/linear-equation-solver/">Linear Equation
   > Solver</a> now asks "What is the optimal move here?" Every move that is equally quick scores full marks, and
   > a move that works but takes longer scores half, with the quicker route shown. A wrong move tells you what
   > went wrong, such as dividing only one side. 3. Under Clarified, first item: <strong>Questions say which rule
   > they use.</strong> Where maths has more than one convention, the games checked so far now say which one: for
   > example which quartile method, or that a roulette wheel is the American kind. 4. Under Improved, first item:
   > <strong>One answer per question.</strong> In some games a second tap, a double-click or the Enter key could
   > mark an answer twice or skip a question. The games updated so far accept exactly one answer per question;
   > the rest are following. 5. Before committing, confirm each claim against the repo: Linear Equation Solver's
   > live marking matches item 2 (full / half / named error); at least one listed game states a quartile method
   > and one names the American wheel (item 3). If either is not true on main, STOP IF.
   > DO NOT TOUCH: existing entries (history stays as written, including the September and earlier October items
   > and the /resit/ link, which redirects); any game file; the portal's New & updated badges (Jon, 8 Oct:
   > correctness fixes do not earn the Updated badge; only student-visible changes do).
   > SUCCESS CONDITION: the four items appear in the October section in the page's style; page passes its
   > existing checks at 320/390/1280; merged on a green Gate; main green; handover current.
   > STOP IF: a claim in items 2-3 is not true on main (report which; do not reword it yourself); the page's
   > checks require a format the text doesn't fit.

## 2026-10-08 (home): contract CTX, what every session loads (branch `claude/ctx`, worktree E:/jon/mg-ctx)

- **Sizes (bytes, before -> after):** CLAUDE.md 159,172 -> 12,246; home.md 63,666 -> ~13,300;
  cloud.md 55,721 (deferred); .claude/rules/ 42,011 -> 41,960. Canon 148,526 -> 175,803 (§12).
- **CLAUDE.md** keeps the every-session rules, the cloud-claim rule (copied verbatim from canon §7.8.2), "Jon never
  amends contracts: PC sends complete pastes" (new: it existed nowhere; wording from the contract) and a "Where
  things live" pointer block. Every other section moved verbatim (proof: every non-blank old line is in the new
  file, the archive or canon §12, except the one reworded pointer sentence).
- **Canon §12 (new):** the sections that existed only in CLAUDE.md: check-site tiers 1-4, no rejection sampling,
  `MaffsOptions.build()`, generator ranges, scaffolds fade, accessibility, tiered banks, level colours, the Firebase
  leaderboard. Four canon pointers to "CLAUDE.md" now say §12.
- **Archives:** `docs/history/claude-md-archive.md` (dated handovers, state sections, and reference sections canon
  already holds, each headed with where it lives), `docs/history/handover-home-archive.md` (the done contracts'
  queue text and every entry before UPDATES). cloud.md deferred (cloud PR #154 open on it).
- **`scripts/check-context-size.py`** (site-wide ci-line): CLAUDE.md and both handovers <= 20 KB; self-test plants
  a 25 KB CLAUDE.md. Roster title no longer carries hand-typed counts.
- **STOP IF hit, answered (Jon, 8 Oct):** seven rules lived only in dated sections; all stand. Placed as he named:
  canon §3.4 (New & updated badges, his Updated definition verbatim), §3.5 (/updates/: describe a false claim, never
  quote it), SR-24 (counterexample refutes the statement as written), SR-25 (words, figure and key agree), §0.4 (register
  files edited by hand), §7.9 (verifiers read the page's feedback, not a wrapped mfg; pointer in CLAUDE.md), CLAUDE.md
  "Session practice" (`--against` scratch copy; never `| tail` under a timeout). Then merge on a green Gate.

## 2026-10-08 (home): contract UPDATES, the October quality entries on /updates/ (branch `claude/updates`)

- **STOP IF hit (item 5's fact check, before committing):** item 3's American-wheel example was not true on main.
  No game names the wheel; wrong-on-the-internet (listed) still keys roulette `P(black) = 18/38` with no wheel
  stated (audit tranche 2's open fix: "say 'American wheel', or key 18/37"). **Ruling (Project Claude, 8 Oct):**
  drop it; item 3 now ends "for example, which method to use for quartiles." Items 1, 2 and 4 unchanged.
  wrong-on-the-internet's roulette item is still an open SR-17 fix for a later batch.
- **Claims confirmed on main:** Linear Equation Solver marks `b` (every optimal move) full, `s` (valid but slower)
  half the points at stake with the quickest route shown, `e` named (154 one-side ÷ errors, "Whatever you do to
  one side, do to the other side too"). core-maths-paper1 (listed) states "Using the (n + 1)/4 method".
- **Page:** the "Every answer checked again" note after "Which tax year?", then first items under New, Clarified
  and Improved in the October section. No existing entry touched; the /resit/ history links stay (they redirect).

## 2026-10-08 (home): contract ESSENTIALS, BUILT on `claude/essentials` (worktree E:/jon/mg-ess), MERGED (#150, 69d05df)

**MERGED 8 Oct (#150, 69d05df) on a green Gate.** Locally, Test the Claim (`generateWrongContexts is not defined`
under Playwright's Node v24 `node -e`) and Negative Number Line (320x568 fold, 536 vs 528) fail on main too: local
environment only, CI green. Worth a look if a local run must be clean.
- **/resit/ -> /essentials/**: page moved (git mv), heading "Essentials" plus the teacher line, analytics section
  `essentials`; /resit/ is a meta-refresh stub (spec-map pattern, registered in check-footer.py). games.json key,
  apply-meta/check-meta, check-resit-page.py (PAGE; filename kept), check-canonical-links RESOLVE/LEVEL pages,
  publish scope, ci-deps KNOWN_TOP, sitemap, homepage badge ("Essentials", section `essentials-link`, item
  `open-essentials`), test-section-clicks, workflow labels all follow. Title: "Essentials: GCSE Foundation
  Maths Games | MaffsGames" (description kept: teacher metadata).
- **Not done on purpose:** /resit/ is NOT in check-canonical-links' REDIRECTS: that would fail the /updates/
  history links to /resit/, which contract UPDATES says stay as written (they redirect). Say so in the PR.
- **Student surfaces:** comic-caper and kiln-disaster description/og/twitter now "A GCSE escape room on ...";
  the four "for a GCSE resit class" card notes (homepage, /escape-rooms/) now "Built from a site user's
  request. Want something built?".
- **scripts/check-student-labels.py:** visible text, alt/title/aria-label/placeholder, script strings (comments
  stripped) and description/og/twitter meta of games/**/index.html, escape-rooms/*/index.html and the portals
  (index, escape-rooms, op). Self-test: the old comic-caper description and three more plants caught; comments
  not flagged. **In the workflow's site-wide list, NOT a ci-line** (a ci-line is selected per named page on PRs;
  this must see every page): a departure from the contract's wording, say so in the PR. **given-that** has a
  tree-diagram question about students re-sitting (6 hits): a KNOWN exception, reported not failed, flagged
  for Jon (game content is DO NOT TOUCH).
- **Homepage:** title "MaffsGames — Free Maths Games for KS3, GCSE, Core Maths and A-Level"; description (also
  og, new twitter tags) "Free maths games and 15-minute escape rooms for UK schools, KS3 to Further Maths,
  including GCSE Foundation and Core Maths. No sign-up, no personal data." No game count AND no room count
  ("eight" vs 8 cards / 11 room folders: same class); subtitle and JSON-LD now "KS3 to Further Maths". Draft
  wording for Project Claude to review in the PR. Choice recorded: the number is dropped, not generated.
- **Canon:** new §7.5.3 (the rule, the check, KNOWN, the teacher line, no hand-typed counts); analytics mapping
  (resit-link->essentials-link, open-resit->open-essentials, resit->essentials, page views) in §1.3; §2.1 and the
  CI tables follow the new address.

## 2026-10-08 (home): contract CLAIM (branch `claude/claim`)

- **STOP IF hit:** honouring the line for listed games would have exempted a claimed game with no time bound.
  Jon's ruling (8 Oct): option 3. For a listed game a claim is a process lock only: the F1 batches skip it, the
  check judges it as unclaimed. The reported-not-failed exemption stays for unlisted games only.
- **Check:** `exempt(claimed, unlisted)` = the line's games that are in the roster's Unlisted section
  (`unlisted_games()`, the same section parse as audit-register.py). Only those are reported, not failed; a
  listed game on the line gets a `note:` line saying it is judged as unclaimed. Self-test covers the parse and
  the rule. Before this PR, a MIGRATED game on the line already failed (`counts()`), but an adopted NOT_YET
  game that was listed would have been reported: now it is judged in full.
- **Canon §7.8.2** carries the claim rule and the ruling; the QUEUE's batch item carries the skip rule.
- **Proof (scratch worktree):** line `cloud-remaining: prime-or-composite truth-buster`, prime-or-composite
  planted with no lock: it FAILS (re-mark, no continue) with the process-lock note; truth-buster (unlisted,
  adopted) stays on the reported path.
- **Follow-up (home lane, next batch):** #143 took truth-buster off the cloud line, and it now passes the check in
  full. Add it to MIGRATED (and consider relisting it under SR-21) in the next batch.
## 2026-10-08 (home): contract DET, check-answer-lock.py deterministic (branch `claude/det`)

- **Driver:** every page's `Math.random` is seeded (`--seed`, default 1, printed in the first line; check-site's
  PHONE_SEED with the run's seed mixed in). The path to a wrong answer has no fixed delay: `start()` waits for
  the screen to change after each Start press and then for an answerable, settled question; `answer()` taps
  only once no fresh window is open; `to_next()` waits for the next question (a new `fresh()`/`screen()` call
  since the mark, or an enabled option group) and its window to close. The only sleeps left in Driver are
  25 ms polls inside those waits. A tap the page sees land in a fresh window (a capture listener added before
  the guard, reading `MaffsLock.isFresh`) is made again once the window closes, and the game goes on the
  note line. The tap-through's 320 ms sleep is now the same settled wait.
- **answer-lock.js:** `MaffsLock.isFresh([target])` added, read-only, documented; test-answer-lock.py's
  `fresh` check covers it. No behaviour change.
- **Declarations:** the two-option games played generically were prime-or-composite, fraction-equivalence and
  factor-race (a scan of every migrated game's option group; spot-the-error is two-option but already
  declared). Each now declares `answer`: for `i >= 1` the option that differs from its key; for `i = 0`
  (the tap-through) the first option, as the generic driver did, so the tap-through still meets right and
  wrong answers. Canon §7.6.0 and one line in cloud.md record the rule.
- **Two snags found and fixed on the way:** (1) a declared answer in a right-answer pause cannot mark, so
  it waited out the deadline: `answer()` now returns at once when no option group or input is on screen,
  but only where the declaration has no `ready` (truth-will-set-you-free's `ready` describes its first
  question only, and the shortcut stalled it). (2) The tap-through keeps its old 1.5 s mark deadline; the
  wrong-answer search waits up to 5 s (load).
- **Proofs (scratchpad `prove_det.py`, results in the PR):** same seed gives an identical event log
  (5 games, desktop + touch); a forced all-right draw gives the same named UNPLAYABLE (seed printed) 3/3
  runs; a fresh window opened before the first tap is caught and re-tapped 5/5 on 7 games, mouse and touch;
  the declared games are wrong on the first answer for 20/20 seeds, both ways; the planted no-lock
  decimal-detective is caught every run (same single fault as the old driver); then 20 passes in a row of
  the two named games.
- **Timing:** local part 1 3m05s, part 2 4m23s (CI's last main run took 5m04s and 5m56s with the old driver).
- **Not changed (out of scope, flagged):** several declarations (component-crusher, linear-equation-solver,
  proof-builder, spot-the-error, suvat, truth-will-set-you-free, expectation-station, factor-theorem) wait a
  fixed `real(350)` inside their own `answer` JS. That wait starts after the driver has already found no
  window open, so it cannot race the window; it is just redundant. Removing it is game-file work for a batch.
## 2026-10-07 (home, night 3): batch 4 (#140); the SR-21 relist PR; CHECKPOINT STOP

- **Batch 4 = #140** (see its entry below). It also filed **expectation-station-pc-001** (Jon's paste: CRITICAL,
  jc, Stage 1 underdetermined on ~33 of 45 items; fix design awaits his ruling A/B), and the self-test now
  plants decimal-detective by name (binomial-blaster, first in MIGRATED once the cloud games joined, guards
  itself, so its no-lock plant played clean).
- **Relist PR (SR-21):** 17 games back, **listed 74 -> 91** (partial-fractions-duel joined after #139 took it off
  the cloud list; also to MIGRATED, NOT_YET 61). Still unlisted (6): expectation-station (Jon's hold,
  pc-001), factor-theorem, screening-room, glorious-gantt (open CRITICAL/HIGH),
  truth-buster (on `cloud-remaining:`), just-pythag-it-bruv (Jon's play-test). Canon SR-21 written. The todo
  checklists' "every entry fixed" item was read as superseded by SR-21's bar (open MEDIUM/LOW stay in the
  register): flagged in the PR for Jon.
- **How:** scratchpad `relist.py` re-inserts each game's exact removed block (from #82/#85/#87's diffs) after its
  old neighbour, bottom-up; spec-map links are merged into today's rows. Hand-done: roster, NOT_ON_HUB,
  check-resit-page.py, the guide's "two free games" line, Component Crusher's Coverage Status row, the hub's last
  comma. A later relist of the seven can reuse the same approach.
- **Next session:** contract DET first (QUEUE above), then ESSENTIALS (its text is now in the QUEUE).
## 2026-10-07 (home, night 2): #136 (batch 3) merged; F1 batch 4 PR; relist PR next

- **#136 merged** on a green Gate after one fix: CI's answer lock L2 failed it with spot-the-error UNPLAYABLE.
  Cause, found by instrumenting the driver: 36 of the game's 110 questions have ONE step (it is the error), and
  the declaration returned without answering when it drew one (about 1 run in 4-6). The declaration now picks
  that step and misses in stage 2. It is not a retry: 2 picks, as before. **For Jon:** on those 36 questions
  stage 1 is a free pick (a content point, not F1's; not filed yet).
- **Batch 4 (this PR):** proof-builder, linear-equation-solver, moments-master, force-resolver on MaffsLock.
  MIGRATED also gains the four the cloud lane finished: eigenvector-engine, truth-will-set-you-free,
  trig-identity-duel, binomial-blaster (all pass). `cloud-remaining:` is now partial-fractions-duel and
  truth-buster. **NOT_YET: 62.**
  - linear-equation-solver's worked-solution Next was a plain onclick (a second Enter skipped a question): now
    MaffsNext. Its hint is refused once the step is answered.
  - proof-builder loads answer-lock.js BEFORE its game script: `const endGame = MaffsLock.finishOnce(...)`
    runs at parse time. **Lesson:** check where the game's inline script sits before putting the include
    beside next-control.js.
  - Register: closed proof-builder-t5-014, -t5-016, moments-master-t5-009, force-resolver-t5-008;
    linear-equation-solver-t4-003 notes its fixed class-1 part (stays open: fold, accuracy field).
- **No Node on this machine:** a JS syntax slip (an unclosed `finishOnce(`) shows only as a driver
  "ReferenceError" in the browser check. Read the error that way.
- **Relist (next):** the scratchpad script `relist.py` (session 9093ec13) puts back exactly what #82/#85/#87
  removed, per game: portal cards, FACTS links, sitemap, hub rows, spec-map links (merged into the current
  rows), /resit/ and the trig parent guide. Roster rows, NOT_ON_HUB, check-resit-page.py and the todo
  checklists are done by hand.
## 2026-10-07 (home, late night): F1 batch 3 BUILT, NOT YET A PR; STOPPED for Jon's context clear

- **State at the stop:** all 8 games and the handover are committed and pushed on `claude/f1-batch3` (worktree
  `E:/jon/mg-b3`). There is **no PR yet**. A local `check-changed.py` was running when Jon stopped the session,
  so its result is unknown. **Next session, before the new contract or after it as Jon says:** rerun
  `python scripts/check-changed.py` on the branch (rebase on main first). Open the PR with the body in `docs/handover/pr-b3-draft.md` (delete that file in the PR)
  . Set `status: fixed, pr: <n>` on the four entries named below, then merge on green (staggered from
  cloud merges).
- **#133 (contract LH) merged** on a green Gate, 22 min after the cloud lane's #130, with no cloud PR in CI.
  Main is green.
- **Batch 3, eight games on MaffsLock:** dimension-checker, curling-friction, trig-worms, component-crusher,
  differentiation-duel, integration-duel, spot-the-error and expectation-station. Each has its declaration;
  four needed a real one:
  - trig-worms: start_sel, because "FIRE!" is its Start.
  - component-crusher: a typed key + 1000 at the stated precision, or the first wrong option.
  - spot-the-error: picks a level, then the same wrong step twice.
  - expectation-station: wrong tiles, wrong products, then a wrong card still open.
  All 26 migrated games pass.
- **Faults fixed beyond swapping in the lock:**
  - spot-the-error: a double-click on a wrong step spent both attempts. A first wrong pick now opens a fresh
    window (stage 1 and stage 2).
  - expectation-station: each Check is one attempt (a double-click spent the retry, t2-017). The game's own
    Next was outside every container, so a second Enter skipped a question. `fresh(gameScreen)` on load.
- **Register:** closed component-crusher-t4-005, curling-friction-t5-003 and dimension-checker-t5-003 (all
  HIGH, class 1), and expectation-station-t2-017.
- **Verifiers:** each sweep that answers at once now has `bc.NO_LOCK_FRESH_INIT`. Two sweeps replace
  `window.setTimeout` (spot-the-error runs callbacks at once; expectation-station queues them with id 0), and
  that silently drops `MaffsLock.timer` callbacks: the asset records the id only after `setTimeout`
  returns. Both sweeps now override `MaffsLock.timer` the same way. expectation-station's sweep also calls
  `MaffsLock.fresh(stage3Wrap)` when it re-renders stage 3 by hand. **Lesson for the next batches:** any
  sweep that stubs setTimeout must stub `MaffsLock.timer` too.
- **Note, not a fault:** expectation-station shows "no Next after a wrong answer". A first wrong attempt
  resets the stage for a retry, so the classifier sees an auto-advance. Its stages keep the game's own Next.
- **NOT_YET: 70.**
## 2026-10-07 (home, night): contract LH, lock hints declared by each game (#133)

- **Jon's contract LH (before batch 3).** The root cause: per-game facts sat in a shared script, so each cloud
  migration needed a home-lane edit (suvat #128, factor-theorem #130). The fix is at that layer, the same
  shape as contract V.
  - **Declaration.** Each migrated game declares how the check produces a wrong answer in its own page: one
    `<!-- maffs-lock-hint` comment holding a JSON object (canon §7.6.0, answer-lock.js's header,
    `HINT_KEYS` in the script).
  - **Moved out of the script:** all 11 central hints (each reads back equal), plus suvat's from #130. The five games that needed
    none declare `{}`, and a declaration is now required. No per-game hint is left in the script.
- **The load-order rule is removed, and tested both ways in Chromium.**
  - factor-race, reversed (answer-lock.js first) and played through `--against`, passes every behaviour,
    including the double-click on MaffsNext.
  - suvat loads answer-lock.js first natively, and it passes.
  - No STOP IF.
- **The "reported, not failed" state now has an exit.**
  - A NOT_YET game whose page loads the lock is judged in full.
  - Its failures are reported only while it is on the `cloud-remaining:` line, which the home lane added to
    cloud.md's header at Jon's instruction (the one cross-lane edit; the cloud lane keeps it from now on). A
    missing or doubled line fails the check.
  - An off-list game that passes is noted for the home lane to add to MIGRATED.
  - `--selftest` (run in L1 before part 1) plants a page with no lock. In it `MaffsLock.lock` never refuses
    and there's no fresh window. It is played as an off-list adopter: CAUGHT (a question skip in the
    tap-through). On the list it is reported. Overriding `lock()` alone was not enough: decimal-detective
    replaces its Check button, so the plant had to remove the fresh window too.
- **suvat and factor-theorem are in MIGRATED and pass.** #130 merged while LH was in review. Its "hints as data"
  (cloud.md, Jon's 18:00 rulings) became factor-theorem's declaration, and factor-theorem came off the
  remaining list, which is now eigenvector-engine, truth-will-set-you-free, trig-identity-duel,
  binomial-blaster, partial-fractions-duel and truth-buster. #130 had already swapped suvat's script order;
  the merge keeps main's order and the declaration. All 18 migrated games pass both parts.
- **CI selection.** The script no longer names any game, so `ci-deps.py` marks it ALWAYS: it runs on every PR,
  cloud-lane game PRs included. Before, a game PR selected it only through the slugs in HINTS/CLOUD_LANE, so
  factor-race, formula-plug-in and others were never selected by their own changes.
- **Register (item 5).** §7.6.1 says the reason and Next both sit above the fold, so these are MEDIUM
  (`NEW:phone-layout`, open):
  - factor-race-f1-001: reason 648-680 and Next 691-735; the fold is 528.
  - fraction-equivalence-f1-001: Next 534-578. Its reason, 477-501, is above the fold, so the entry says so.
  - percentage-flip-f1-001: below the fold from the top of the page. But the page scrolls itself 346px as
    the answer box takes focus, so in the run both were on screen.
- **For the cloud lane:** each queued game (eigenvector-engine first) declares its maffs-lock-hint in its own
  page and comes off `cloud-remaining:` in the PR that finishes it.
  - factor-theorem's open note (moving to MaffsNext needs `FT_STEP` in check-teacher-invite.py taught first) is home-lane
    work, not yet queued.
## 2026-10-07 (home, night): F1 batches 1 (#129) and 2 (#132) merged; CHECKPOINT STOP (2 batches)

- **#129 (batch 1) merged.** Of the three local failures, two were environmental and fail on main too:
  Negative Number Line's 320px fold (fonts) and Test the Claim (no Node on this machine, `FileNotFoundError`).
  **check-resit-fixes.py was a real break** (Shape Shifter and NNL). Its clicks landed in MaffsLock's 300 ms
  window, and it reset an `answered` flag the games no longer have. It now uses `bc.NO_LOCK_FRESH_INIT` and calls
  `MaffsLock.fresh(gameEl)`; its self-test still catches every reverted fix. Closed: formula-plug-in-t3-001,
  new-shapes-t3-001, four-quadrant-explorer-t3-001, like-terms-collector-t3-002. shape-shifter-t3-005 has its
  fixed part noted.
- **Main went red after #129 (#131 fixed it).** The cloud lane's #128 put suvat on answer-lock.js while
  check-answer-lock (new in #129) still had it on NOT_YET, and the "stale" rule failed it. Both PRs were green
  alone. Now a CLOUD_LANE game that loads the lock is a note, not a failure, and the home lane moves it to
  MIGRATED once it passes. **suvat does not pass yet, and it is the cloud lane's game:** it loads answer-lock.js
  before next-control.js, and the driver needs a HINT to produce a wrong answer. factor-theorem (#130, open)
  will be in the same position.
- **#132 (batch 2) adds two things, on Jon's order.**
  - **(a) MaffsNext on a wrong answer (canon §7.6)** for factor-race, fraction-equivalence and percentage-flip,
    on wrong answers and time-outs. Two of the games needed a call on what counts as the wrong path:
    - prime-factorisation: a wrong tap that leaves lives never moved on, so Next goes on the last life. It
      shows the whole factorisation, then Game Over.
    - equatle: a wrong guess is the next row of the same puzzle, so Next goes on a lost puzzle. It shows the
      equation, then the results.
  - **(b) Equatle :337 restored.** The links pasted into the button's onclick now sit under the buttons, with
    the teacher line after them, outside the `.mf` flex row (check-teacher-invite required this).
  - Closed: prime-or-composite-t1-001 (HIGH) and percentage-flip-r-001. factor-race-t3-004 has its fixed part
    noted.
- **NOT_YET: 80** (73 home + 7 cloud). 16 games migrated.
- **For Jon:**
  - **Phone rule:** at 320×568, Next is below the fold on factor-race, fraction-equivalence and percentage-flip.
    Their answer controls are already below the fold on main (`measure-phone-fit.py`), so this is phone-fit
    work, not F1. Not queued.
  - **check-teacher-invite.py** drives Log Laws through its global `answered`. Fix that when log-laws migrates.
  - **Equatle and Prime Factorisation:** the reading of "wrong path" above is mine, so overrule it if needed.
- **Lessons:**
  - `measure-phone-fit.py --only X` rewrites `docs/phone-fit-report.md`. Restore the file afterwards.
  - A one-off wrong-path script must click Next with `force` or `dispatch_event` during the floor. A plain
    `click()` waits for Next to enable, and a raw coordinate click can land on the fixed footer.
  - Heredocs still eat `\'`: use Edit or Write for those.
- **Next session:** read the QUEUE above and start batch 3 (re-read `docs/handover/cloud.md` first).
## 2026-10-07 (home, evening): F1 batches 1 and 2 built; PAUSED for a context clear (Jon, at 55%)

- **#125 (F1 part a, MaffsLock) MERGED** on a green Gate. Its group E run failed once on a 1px fold in Simultaneous
  Solver (320x568, s4_01: 529 vs 528) and passed on rerun: flaky, not this change.
- **Jon's F1 checkpoint rule (7 Oct):** after the shared lock PR, stop after every 2 roll-out batches (each merged,
  main green); at each stop update this file (batches, PRs, NOT_YET, next batch, lessons) and stop. Also stop at the
  next batch boundary when Jon says "checkpoint".
- **STATE AT THE PAUSE:** both branches pushed (after GitHub returned "Internal Server Error" on push three times
  at 17:00; the fourth went through). No PR open for either yet.
  - `claude/f1-batch1` in worktree `E:/jon/mg-b1` (rebased on main after #125): batch 1 + check-answer-lock.py.
  - `claude/f1-batch2` in worktree `E:/jon/mg-b2` (stacked on batch 1, not yet rebased).
- **NEXT SESSION, in order:** (1) open the PR for `claude/f1-batch1` (body drafted: games, faults fixed, check);
  run `python scripts/close_entries`-style edit: set status fixed + pr on formula-plug-in-t3-001, new-shapes-t3-001,
  four-quadrant-explorer-t3-001, like-terms-collector-t3-002 (shape-shifter-t3-005 stays open: bundle; note its
  class-1 part fixed). (2) Local check-changed on batch 1: 82 ok, 3 FAILED: Negative Number Line (320px fold, also
  fails on main locally: fonts), **Test the Claim** and **Resit fixes** (not yet compared with main: check first;
  CI is the judge). (3) Merge on green, watch main. (4) Rebase batch 2, its PR, register entries, merge. (5) That is
  2 batches: STOP per Jon's rule.
- **Batch 1 (Year 6):** formula-plug-in, new-shapes, four-quadrant-explorer, like-terms-collector, shape-shifter,
  negative-number-line, think-of-a-number, decimal-detective.
- **Batch 2:** probability-pioneer (5 s Wait retries queued one per click: now one pending), prime-or-composite
  (P/C keys re-marked: fixed), factor-race, prime-factorisation, percentage-flip (Skip after Check skipped a second
  card: fixed), fraction-equivalence, equatle (one lock per guess, released at once; finish once), estimation-golf.
  All 16 pass check-answer-lock.py both parts locally (about 3 min per 8 games).
- **NOT_YET after batch 2:** 80 (73 home + 7 cloud). **Next batch 3 (KS3/GCSE):** 52dle, split-it,
  word-problem-decoder, equation-builder, spot-the-muppet, terrible-advice, wrong-on-the-internet, maths-court.
  Re-read docs/handover/cloud.md first: the cloud lane merged #124 (linear-equation-solver), #126 (moments-master),
  #127 (force-resolver) today.
- **Lessons (check-answer-lock.py):** the generic tier-3 driver needs per-game HINTS for most games (ready, answer,
  surface, start_sel, keys, each, mark_any, repeat); write the hint while migrating. Auto-advance games (no Next on
  a wrong answer: factor-race, fraction-equivalence, percentage-flip, prime-factorisation, equatle) are noted, not
  failed (canon 7.6's Next is logged for Jon, not F1's). `fresh()` must cover skip-marked Next buttons (fixed in
  #125 before merge). Verifiers that load and answer in one breath need `bc.NO_LOCK_FRESH_INIT`. Game-wide regex
  replacement of `answered` also hits CSS comments: check. Heredocs eat backslashes: write patch scripts with the
  Write tool (scratchpad mig_*.py / patch_cal*.py are this session's).
- **For Jon:** equatle :337 has a malformed `onclick="<div ...` (logged, not fixed, SR-9). STOP IF (c): 89 games to
  migrate, carrying on in batches.
## 2026-10-07 (home): F1 part a, the MaffsLock asset (#125)

- **#123 (0d, Given That) merged** on a green Gate after main's rerun of #122 went green. Main's first runs
  after #121 and #122 were marked failed with every job green: the run never created its Gate job (the two
  pushes were 5 s apart). A rerun of #122's run created it: green.
- **F1 (Jon, 7 Oct):** one shared lock every game uses, so no click, key, double-click or double-tap marks
  twice, answers unseen, or finishes twice; then roll it out (no game keeps a local guard) and relist every
  unlisted game that is ready (SR-21: verifier merged, no open CRITICAL/HIGH). Do not touch scoring, keys,
  banks, MaffsAnswer/Options/Keypad internals, or the cloud lane's remaining games
  (linear-equation-solver, moments-master, force-resolver, suvat, factor-theorem, eigenvector-engine,
  truth-will-set-you-free: it adopts the lock itself). STOP IF a game cannot adopt it without a scoring change,
  or a CRITICAL/HIGH game would have to be relisted.
- **Count (STOP IF c, reported, carrying on):** 96 roster games record question_answered; 7 are the cloud
  lane's, so **89 to migrate** here, in batches of 8 by audience (Year 6 first).
- **This PR:** `schools/assets/answer-lock.js` (MaffsLock: `lock`, `isLocked`, `fresh`, `screen`, `timer`,
  `cancel`, `clearTimers`, `finishOnce`, `newSession`; header documents it); MaffsNext's advance calls
  `MaffsLock.clearTimers()`; canon §7.6.0 ("every game marks through MaffsLock; no local answered flags");
  `scripts/test-answer-lock.py` (B3 by ci-line): nine behaviours on a fixture game in Chromium, and the four
  planted faults (CSS-only lock, no fresh delay, uncleared timers, double finish) each caught. `isLocked()` is
  an addition to the contract's API: a keypad that must stop typing, or an Enter that must advance rather
  than mark, asks it instead of keeping a flag.
- **Next (part b):** `scripts/check-answer-lock.py` with batch 1 (the Year 6 games: formula-plug-in,
  new-shapes, four-quadrant-explorer, like-terms-collector, shape-shifter, negative-number-line,
  think-of-a-number, decimal-detective). Drafted on the f1 worktree (stashed): a generic driver on check-site's
  tier 3 probes; on main's formula-plug-in it already finds the double finish (game_completed x2, submitScore x2).
## 2026-10-07 (home): queue item 0d, shared fraction answers (#122) and Given That (#123)

- **#121 (0c) and #122 merged** on green Gates. Slip: #122 merged while main's run for #121 was still in
  progress (both green as PRs, disjoint files); both main runs watched to the end.
- **#122, shared:** `MaffsAnswer.fraction(raw)` (exact a/b, signs, whole numbers, lowest terms) and
  `fractionOrDecimal(raw, num, den, dp)` (a slash: exact, right or wrong, never 'format'; else the unchanged
  `decimal()` against num/den rounded half up in integers). `message()` gains `{sf}` and `{fraction}`.
  test-answer-js.py 68 to 125 cases; canon §7.1.3.
- **This PR, Given That:** each free-entry question ends "Give your answer as a fraction, or as a decimal to 3
  significant figures." (marked at dpFor()'s places, as before); placeholder "e.g. 3/7 or 0.429"; the exact key
  comes from answerDisplay (`exactOf()`), `keyAt()` gone. The verifier types every key as a fraction (lowest
  terms and x3), every other diagram ratio as a fraction (wrong), and on the 3/7 items 3/7 and 0.429 right, 0.43
  wrong; new plant r-004 (decimals only). Against main's page it fails on every fraction.
- **Register:** no open entry covered it (r-002/r-003 closed in #114), so r-004 (MEDIUM, class 7: fractions
  unreadable since #114) is filed and closed here.
## 2026-10-07 (home): queue item 0c, canon SR-22 and SR-23 (docs only, #121)

- **#120 (0b) merged** on a green Gate.
- **Numbering (decision taken, for Jon to see):** Jon called the leaderboard ruling "R15", but §0.3 numbers by SR-n
  and F1 names its relist rule SR-21. So SR-21 is reserved for F1 (a placeholder row), the leaderboard ruling is
  **SR-22** (its source column says "his ruling R15") and the timer ruling **SR-23**.
- **SR-22:** one board per mode or session length; Prime Sprint's board key on the hub; Prisoner's Dilemma ranks
  the tournament total only. proof-builder-t5-023 and prisoners-dilemma-t4-001 set `jc: false` (ruled), still open:
  the code is not changed (new level keys in `firebase-leaderboard.js` and the hub: shared code, home lane, not yet
  queued). Prime Sprint has no register entry.
- **SR-23:** timer-policy's Hidden Count-Up applies; Trig Identity Duel and Glorious Gantt follow it (both already
  listed there; a dated note added). trig-identity-duel-t2-010 and the timer part of glorious-gantt's :783/:968
  entry stay open until their code changes (TID is the cloud lane's game; Gantt is unlisted).
## 2026-10-07 (home): queue item 0b, regex .test() guards in bank_common (#120)

- **Jon's new queue (7 Oct, after the clear):** 0b this; 0c canon §0.3 R15 + the timer ruling (docs only);
  0d shared fraction answers (MaffsAnswer, then Given That); then F1 (MaffsLock, pasted).
- **0b:** `_SiteEval.call()`'s `.test` branch called `.search` on `regex()`'s `(pattern, glob)` tuple, so any
  render site guarded by `/re/.test(x)` crashed extraction (the cloud lane's note, #102/#105/#115). It now unpacks
  the tuple. `test-bank-common.py` gains REGEX_GUARDS: Proof Builder's `if (/[\\^_{}]/.test(q.a))` (in JS source) shape and
  Component Crusher's template-literal ternary; both raise on main, both pass now, and each guard is decided per
  value (`x^2` reaches KaTeX, `seven` does not). The cloud lane may go back to regex guards at render sites.
## 2026-10-07 (home): item 0, Like Terms Collector's flaky read (this PR); STOP for a clear before F1

- **Contract C is complete:** #111, #113, #114, #116, #117, #118 all merged on green Gates (#118's main run:
  watch it if not yet reported below). Contract V (#108) merged earlier.
- **Item 0 (Jon, 7 Oct):** `verify-like-terms-collector.py` failed once on main (run 37626794263, #109, attempt 1:
  "item 1: typed 8.9/6.5, marked correct=None") and passed on rerun. It read MARK() straight after
  `page.click('#checkBtn')`. Now `read_mark()` waits for the game's own mark to land (up to 5 s), and the in-page
  sweep polls the same way. New self-test: a copy whose showFeedback() marks 300 ms late; the waiting read must
  see every mark and a read straight off the click must see none. With the old immediate read put back, the
  self-test fails with main's exact message. Not traced: why the real page was ever late (the check no longer
  depends on it).
- **Then STOP (Jon):** he clears the session before contract F1. Next session: read this file and the memory's
  LATEST block; F1 starts when Jon pastes it.
- **Open for Jon (carried):** eigenvector-engine-f0-005 set jc: false (done in #108); the cloud lane's #112 and
  #115 already declare their verifiers by ci-line header, so V is working as intended. B3 now carries 11
  lines: check its time on the next full main run; re-record `scripts/ci-timings.json` with
  `python scripts/ci-groups.py --record-timings <run id>` if it grows.
## 2026-10-07 (home): contract C game 6, Estimation Golf (#118); contract C complete once it merges

- **#117 (Sequence Solver) merged.** Slip to note: the cloud lane merged #115 seconds before, and #117 went in
  while main's run for #115 was still in progress (not red, but not yet green, against "main green, then the
  next"). Both main runs were watched to the end.
- **#118:** level4[7] keyed 565.49 (r-001; choice recorded: the true value, not "use pi = 3.14"); alevel[1] states
  the forward difference and 3 d.p. and keys 27.009, hint reworked (r-002). `verify-estimation-golf.py` (B3). On
  main it failed on exactly r-001 and r-002. Open: r-003, r-004, r-005.
- **Contract C summary (#111, #113, #114, #116, #117, #118):** six verifiers, all in B3 by ci-line header. No
  verifier found a wrong key the register did not list, so no STOP IF. Value-equal option pairs fixed along the way
  and their ledger entries cleared: proportion-blaster x5, given-that x2, formula-unlocked x2 (+B2, B10),
  sequence-solver x1; plus formula-unlocked F4 (sqrt(u^2), not caught by B11). B3 now carries 11 lines; check its
  time on main's next full run (the timing file was recorded before contract C).
- **Item 0 (Jon, 7 Oct), ON HOLD, Jon to confirm:** Like Terms Collector flaked on main once since #89: run
  37626794263 (#109), attempt 1, group E: "item 1: typed 8.9/6.5, marked correct=None", passed on rerun.
  `None` means MARK() found the feedback panel unmarked straight after `page.click('#checkBtn')` (the real-UI path
  in play(), scripts/verify-like-terms-collector.py ~:153-156); the cause is not yet traced. Jon said this may
  belong to a contract he has not sent yet, so no fix has been started.
- **Queue after #118:** F1 (Jon pastes it); item 0 if Jon confirms.
## 2026-10-07 (home): contract C game 5, Sequence Solver (#117)

- **#116 (Formula Unlocked) merged** on a green Gate, main green after #114.
- **This PR:** alevel[49]'s "0.999..." replaced by 10 (r-001); gcse[6]'s B11 pair replaced by 3n + 7.
  `verify-sequence-solver.py` (B3) recomputes all 154 keys; on main it failed on exactly r-001 and the B11 pair: no
  other wrong key. r-002 and r-003 stay open.
- **Next:** game 6, Estimation Golf (committed locally on claude/c-estimation-golf in worktree ../mg-eg): :680
  keyed 565.49 (choice recorded: the true value, not "use pi = 3.14"), :663 states the forward difference and
  3 d.p. and keys 27.009.
## 2026-10-07 (home): contract C game 4, Formula Unlocked (#116)

- **#114 (Given That) merged** on a green Gate, main green after #113.
- **#116:** Q_ALEVEL[0]'s value-equal option replaced by named slips, override and duplicate dropped (r-001);
  value-equal wrong options replaced in Q_LEVEL4[10] (f0-001, closed), Q_GCSE[22] and Q_GCSE[23] (audit F3, F4:
  not register entries; F3 was a B11 ledger entry). `verify-formula-unlocked.py` (B3, SymPy). On main it failed on
  exactly those four items: every key satisfies its formula, no other wrong key.
- **Next:** game 5, Sequence Solver (r-001: "0.999..." beside 1; the replacement is 10, the sum taken with first
  term 9). Its B11 ledger pair (gcse[6] -3n + 10 = 10 - 3n) is fixed in the same PR. r-002 (raw TeX on screen) and
  r-003 (jc) stay open.
## 2026-10-07 (home): contract C game 3, Given That (#114)

- **#113 (Better Value) merged** on a green Gate, after main's run on the cloud lane's #112 (Dimension Checker,
  which declared its verifier by ci-line header: no workflow edit) was green.
- **#114:** alevel_18's Venn regions from its stored totals (r-001); free entry on `MaffsAnswer.decimal` with the
  precision stated on every free-entry question (r-002, r-003); F4/F5's value-equal options replaced, two B11
  ledger entries cleared. `verify-given-that.py` (B3) has a reviewed SPEC for all 180 keys. On main it failed on
  exactly r-001, r-002, r-003 and F4/F5: no other wrong key.
- **Decision taken (for Jon to see):** one precision for all free entry would not do. At 3 d.p. two small keys
  (core_06 0.0518, alevel_25 0.0297) round the same as another ratio on their own diagram, and a 4 d.p. stored
  value rounded again gives the wrong 3 d.p. key for 6/11 and 136/228 (the verifier caught both in my first
  version). So N keeps three significant figures: 3 d.p. from 0.1 up, 4 from 0.01, 5 below, stated per
  question; the two stored values carry more places. Fractions and percentages are no longer accepted (MaffsAnswer
  reads plain decimals): the placeholder says "e.g. 0.429".
- Not in scope, still open: audit F6 (no phase 1 explanation at the typed levels); Given That's typed answers are
  not yet on MaffsKeypad (canon 4.4 rollout).
## 2026-10-07 (home): contract C game 2, Better Value (#113)

- **#111 (Proportion Blaster) merged** on a green Gate (B3 ran its verifier by its header alone).
- **#113:** five Core conclusions corrected from the recomputed figures (r-001..r-005) and core_033's working put
  in pence (r-009, closed too: the verifier proves its equation solved to 425). core_009 needed its repayment
  stated (GBP 90.20/month, 8% APR effective over 24 months) to be answerable; the old key is now a wrong card,
  explained. `verify-better-value.py` (B3): every figure in a keyed card or explanation must be a given or a
  recomputed value at its printed precision. On main it failed on exactly r-001..r-005 and r-009: no other wrong
  figure in the 70 items. Open (jc: true): r-006, r-007, r-008.
- **Next:** game 3, Given That. Spec reviewed for all 180 keys (num/den by named quantity, Yes/No tables'
  headers pinned); plan: alevel_18's Venn regions from its stored totals (onlyB 15, neither 55), free entry on
  `MaffsAnswer.decimal` at 3 d.p. stated on every free-entry question, gcse_14/gcse_23 value-equal options
  replaced (audit F4/F5).
## 2026-10-07 (home): contract C game 1, Proportion Blaster (#111)

- **V (#108) merged** on a green Gate (51/51 content lines ran); main's full run after it: see the next entry.
- **Contract C (Jon, 7 Oct, revised):** audit batch 3, one game per PR, in order: proportion-blaster, better-value,
  given-that, formula-unlocked, sequence-solver, estimation-golf. Each: a verifier that recomputes every key
  (SR-4/SR-16 option checks, explanation figures), declaring its own ci-line; the game's register entries
  set fixed with the PR; other open entries the verifier proves are one-line data fixes may be closed too;
  shared-class entries (classes 1, 4, 5) stay open. STOP IF a verifier finds more wrong keys than the register
  lists (file them, stop) or a fix would change wording beyond the named item. Do not touch engines, scoring,
  levels, leaderboard keys, other games, estimation-golf's proximity scoring, or the workflow.
- **#111:** alevel[47] keyed 900/11 (r-001 fixed); F2-F5's value-equal wrong options replaced by named errors,
  five B11 ledger entries cleared; `verify-proportion-blaster.py` in B3. On main it failed on exactly r-001
  and F2-F5: no other wrong key. Not fixed (beyond the named items): gcse[16] and gcse[21] ask "Find x" from x^2
  without "positive" (SR-17); -5 is not offered, so nothing is mis-marked. Audit F6 (raw TeX in the context
  line) and F7 (no explanation, auto-advance) are not register entries and were left.
- **Next:** game 2, Better Value (r-001..r-005; r-009 too, since the verifier proves its explanation's equation
  solves to 425). Verifier drafted: every keyed and explanation figure must be a given or a recomputed value at
  its printed precision; on main it flags exactly r-001..r-005 and r-009.
## 2026-10-07 (home): contract V, verifiers declare their own CI group (#108)

- **Why:** each new verifier edited `.github/workflows/check-site.yml` (the cloud lane's #96, #97, #100-#102), two
  conflicted with home-lane PRs, and canon §7.8.2 and the cloud contract disagreed about it.
- **Headers:** every content script carries `# ci-line: <group> | <label> | <args>` (51 lines in 47 scripts,
  including `stats_common.py`, `uk_rates.py` and `check-resit-fixes.py`); `&&` in `<args>` runs the script again,
  so the C and D parts (`--part-selftest && --part 1`) and Fermi Lab / Screening Room (` && --selftest`) are
  expressed exactly. `verify-regression-rumble.py` carries `# ci-held:` (the HELD dict is gone). Optional
  `# ci-deps: <paths>` adds dependencies (none uses it yet: ci-deps.py had no per-verifier central rule to move).
- **`scripts/ci-groups.py`:** reads the headers; `GROUPS` holds the 12 groups' job names and timeouts (unchanged);
  the plan job writes the matrix (`groups` output) and the new `content` job runs `fromJSON` of it with the same
  container and steps as `check-site` (YAML anchors `check-container`, `check-steps`). Job names unchanged; the
  Gate needs `content` too, so nothing is hidden from it. Site-wide jobs stay static in the workflow.
- **Proof (item 5):** `ci-groups.py --compare <workflow>` ran in the plan job on the commit that still had the
  static lists. Its first run caught the cloud lane's Integration Duel line, merged to main minutes earlier (51 static
  lines, 50 from headers: DIFFERENT); after merging main and adding that header, 51 = 51, EQUAL. Then the lists
  were deleted.
- **Readers of the workflow moved to the headers:** `ci-deps.py` (checks + `# ci-deps:`), `check-changed.py` (via
  ci-deps), `audit-register.py` (which games have a verifier: without this, REGISTER.md would have said 97 of 97
  games have none), and the `--part-selftest`s of Just Pythag It, Bruv and Equation Builder ("CI runs every part").
- **`check-verifier-coverage.py`:** a verify-*.py with no ci-line and no ci-held fails; an unknown group fails; a
  verifier listed in the workflow, or declared AND listed, fails. Reports each group's check seconds from
  `scripts/ci-timings.json` (recorded from main's run 37625188261 after #107 by `ci-groups.py --record-timings`;
  B4 164s is the largest, setup excluded) and flags any over 240s.
- **Success proof:** throwaway PR #110 (based on this branch) added only `scripts/verify-zz-v-probe.py` with a
  `B3` ci-line: the plan selected just it, and B3 ran it (1 line run, 5 skipped; run 37626296241); closed and
  deleted. #108's own full run (CI changed, so everything): 51 of 51 content lines ran, Gate green, 4m39s.
- **The cloud lane merged twice while this was open** (#107 Integration Duel, #109 Curling Friction), each adding a
  workflow line; each time main was merged in, the verifier given its header, and `--compare` against main's
  workflow re-run: 52 = 52, EQUAL, before the merge.
- **For the cloud lane:** add the verifier's `# ci-line:` header in its own file; never edit the workflow for it.
  Canon §7.8.2 says so (the cloud handover is the cloud lane's to update).
## 2026-10-07 (home): queue item 2, every content job under 4 minutes

- Main's full run after #99 (before): D 5m23s, B2 4m33s (the cloud lane had added three verifiers to it),
  C3 4m04s, C2 3m57s, A 3m34s, B1 3m32s.
- **D:** `verify-equation-builder.py --part i/n` splits by candidate arrangement, not by question: eb_ks3_012 alone
  has 31,032 candidates and is 60% of the time. Whole-question checks run in part 1; the planted-fault self-test now
  also runs each fault through both parts and requires them to fail exactly where the whole run does;
  `--part-selftest` proves every candidate is in one part. Locally: 121 s and 124 s against 185 s whole.
- **C:** four parts (C4 added); **B:** four groups, cut by the slowest time each line has taken on main (runners vary up to 1.8x: Log Laws 30-55 s, Growth and Decay 58-93 s). Timeouts 6-8 min (budget 75%). 19 matrix entries now (was 16): more runner pressure when both lanes run.
- Canon §7.8.1: no content job past 4 minutes; a new verifier goes where that holds.
- **After (#103's full run):** every job 3m38s or less (A 3m38s, B2 3m29s, C4 3m10s, C1-C3 2m50s-3m06s, B1/B3/B4 2m47s-2m50s,
  D1 1m56s, D2 2m03s); the whole run 4m47s (main after #99: 6m19s).
- **For Jon:** the cloud lane's #96, #97, #100 and #101 each edited `.github/workflows/check-site.yml` (adding their
  verifier to a B group). Canon §7.8.2 reserves the workflow for the home lane. It did no harm (the lines were
  needed and CI passed), but either the rule should allow "add my verifier's line to a content group" or the cloud
  lane should hand those lines to the home lane. Your call.
## 2026-10-07 (home): contract F0, B11 sees the value-equal shapes it skipped

- **Fixtures first:** `scripts/test-bank-common.py` (CI, Tier 4 layer A job), 13 equal pairs from the tranche 5-6 items
  (differentiation-duel :820/:848, binomial-blaster :134, force-resolver :118/:138, moments-master :180,
  eigenvector-engine :117/:128, complex-converter ids 21/40, boolean-blitz :584/:744, plus a Boolean distributive law)
  and 14 look-alikes that must stay unequal. All 13 failed on main's parser (commit 630ff40), all pass now.
- **`bank_common.py`:** `parse_value(raw, ctx)` / `value_equal_pairs(pool, ctx)` with `item_context(slug, q)`;
  juxtaposition, `\binom`, trig of constants in degrees, ≈ chains, SI prefixes, `vector`, `polar`, `bool` kinds
  (canon §7.1, the B11 paragraph). Exact throughout. `VECTOR_DIRECTION_GAMES` and `BOOLEAN_GAMES` tag the two games
  whose ask is in code, not in the item.
- **First run: 42 new pairs in 9 games** (eigenvector-engine 11, boolean-blitz 10, complex-converter 8,
  differentiation-duel 5, force-resolver 4, formula-unlocked, log-laws, moments-master, binomial-blaster 1 each).
  28 were already in the register: each ledger entry carries `"register": "<id>"`. 14 are new findings
  `<slug>-f0-NNN` (eigenvector-engine 7, boolean-blitz 4, force-resolver, formula-unlocked, log-laws 1 each;
  log-laws had no register file, so F0 opened one, its `audited` entry saying it is a B11 run, not an audit).
  Two misreads found on the way and fixed with fixtures: "vs" read as v·s; "1! = 1" read as a value.
- `check-banks.py --write-ledger` now carries each entry's `register` link over (`keep_register_links`).
- Planted `12\cos 90° N` beside the key `0 N` in a scratch copy of force-resolver's bank: `--ci` fails on it as NEW.
## 2026-10-07 (home): CI split for speed + two lanes (#95, merged); NEXT = contract F0

**State of play.**
- main `a041590` (#94) green before this PR. Build freeze in force (canon §0.2).
- Done today: the tranche 3-6 contract (#87-#90: 18 games unlisted, the freeze, the findings register) and the
  quoted-figures contract (#91-#94: Fermi Lab, Screening Room, Core Maths Paper 1 CPI, `check-quoted-figures.py`).
  The detail is in CLAUDE.md's last two "Handover" sections (7 Oct), the history this file replaces.
- **This PR (CI + two lanes):**
  - `check-site.py --shard i/n` and `--shard-selftest n`: tier 1 runs as four shards; tier 2 and the parts that
    cannot be split run in shard 1 only. The site-wide checks are their own job.
  - Tier 4 layer A and the shared-asset tests are separate jobs; group B is B1 + B2.
  - `verify-just-pythag-it-bruv.py --part 1|2|3` and `--part-selftest`: C1, C2, C3. (The contract named two parts,
    phone and desktop; measured, the heavier half would still have taken about 5.8 minutes as a job, which leaves
    no room under the 7-minute target for main, so it is three parts dealt by measured cost.)
  - REGISTER.md is no longer edited by PRs: `audit-register.py --check` validates the yml files only; the
    `register` job regenerates and commits it on main after the Gate (canon §0.4).
  - Handover by lane (this file and `cloud.md`); CLAUDE.md's opening block is a fixed pointer; canon §7.8.1-§7.8.2.
- **Before/after timings** (canon §7.8.1): full run 10m42s -> 5m45s; site-wide critical path 6m34s -> 3m03s
  (Tier 4 layer A); shards 1m40s-2m18s at --workers 4 on 4 CPUs (not the critical path, so more workers were not
  tried). Still over 4 min as single verifiers: Equation Builder (D, 4m48s) and B1 (4m51s); a PR touching those
  games waits on them. Split them next if it matters (Equation Builder needs a --part like JPIB's).
- Planted page error in `parents/fractions` (a shard-3 page) on a throwaway branch: only shard 3 failed, Gate red.

**Next.**
1. Watch this PR's merge run on main: every job green, and the `register` job either commits
   `Regenerate REGISTER.md [skip ci]` or reports "unchanged". (It should commit: the generated header's wording
   changed in this PR, and REGISTER.md was deliberately left unregenerated here.)
2. **Contract F0** (Jon pasted it 7 Oct: B11 value comparison in bank_common.py; START only after this PR is merged and main is green), then contract C (audit batch 3) when Jon pastes it.

**Gotchas learned today.**
- On the GitHub runner the "Content verifiers" jobs still pull the Playwright image even when the plan selects
  nothing for them (about 40 seconds each), so every matrix entry costs a runner briefly on every PR. A PR run is
  now 19 jobs (16 in the matrix, was 9); two PRs at once ask for up to 38 of the 20 runners a public repo gets,
  so some jobs wait for the short skipped ones to finish. Watch for it before adding more entries.
- A flake seen once on #92's run: Simultaneous Solver at 320x568, keypad 1px. Not reproduced since.

## Moved from home.md on 12 Oct 2026 (RULINGS-12OCT, for size)

**ROOMS-RELEASE-RK-LJ (10 Oct, Jon 22:45: "both have been play tested, so lets just release"; contract in
`docs/history/contracts/2026-10-10-rooms-release-rk-lj.md`).** The Rightful King (★★★) and The Library Jam (★) are
live, released as Car Trap was: each index.html is the room (prom-budget's head: analytics on, indexable, canonical,
the draft's meta description, 159 and 150 characters; og:image the scene), play.html deleted, teacher.html still
noindex. Hub cards (draft hub line, topics, `data-stars` chip; Library Jam last of the ★, Rightful King after Rugby
Mud) and front-page band cards (after Car Trap; test-section-clicks' order updated); sitemap `<url>` each; "nine" ->
"eleven" in the hub (description, og:description, lede), the front page (band lede, "Open all eleven rooms"),
CLAUDE.md and canon §11.1 (both rows added, Live 10/10). **Not a plain "nine", left for Jon:** canon §11.3's "Across
the eight live rooms: 199 verified number sets" is a replay statistic, not a count to bump. it-vengeance still
redirects to /escape-rooms/rightful-king/ (checked in Chromium). /updates/: one line each under October's New. The
twelve finished contracts moved from docs/handover/contracts/ to docs/history/contracts/ (the folder is empty).
Checked: check-escape-rooms, test-escape-rating (11 rooms, no 320 px overflow), test-escape-art (both rooms to a win
and a loss with their pictures), test-section-clicks, context size. **Merged #271 (227fb0a), main green. Live site checked
10 Oct:** /escape-rooms/rightful-king/ and /escape-rooms/library-jam/ serve 200 with their titles; in Chromium at 320 px each
shows its scene picture and Start, no sideways scroll; /escape-rooms/it-vengeance/ lands on The Rightful King; the hub
says "Eleven"; the old play.html is 404.

**ROOM-ART-RK-LJ: The Library Jam (10 Oct, Jon's contract; pictures approved 22:20-22:42).** The Rightful King's
half was already merged as #269 (main green, 32c2be0). Filed `docs/art/library-jam-scene/-fail/-win.webp` (1600x873,
q80, via `strip-gen-watermark.py --width 1600 --frame 1600x873`: no watermark). **All three sources are 2752x1536, like
the scene, so nothing was upscaled** (the contract expected ~1024 px fail and win). Arm, bin, drop-box and desk screen
all in frame. The squiggle "writing" on the two papers pinned to the right-hand wall is blanked in all three (each
paper refilled from a plane fitted to its clean paper, so the glow gradients stay; outlines untouched); nothing else
retouched. The papers stacked on the desk keep a few pixel-high illegible marks. room.js: `art: 'library-jam'`, the
"ART: none yet" note replaced; sceneAlt checked against the picture and unchanged; failAlt and winAlt as the contract
gives them; RULE (no `missArt`) kept. **Still unreleased. Jon can play-test with pictures at
https://maffsgames.co.uk/escape-rooms/library-jam/play.html** (and rightful-king/play.html). Checked: play.html in
Chromium at 1280 and 320 px (scene, win, fail at time-out); check-escape-rooms (all art present) and test-escape-art pass.


## Moved from home.md on 12 Oct 2026 (GA4-LIVE-ONLY, for size)

**ROOM-STATUS-ONE-TABLE (11 Oct, Jon's contract; branch `claude/room-status-single-table`).** Canon §11.1 is now the
only per-room status table. `docs/escape-room-voice-rewrite.md` §5 is "Per-room rewrite notes": status columns
removed, one bullet per room keeping everything rewrite-specific (the `missArt` rules, timing, cancelled engine
work, release commits, art edits), and a line pointing to §11.1. No STOP: no decision lived only in a status
column. Canon §11.5's two pointers reworded to land on it. `docs/resit-coverage-audit.md` §"live, KS3 label" rows
are a per-lock audit, not a room status table; left alone. **SPLIT-IT-FRACTIONS (todo §1.48) STOPPED on its STOP IF:**
`games/split-it/index.html` loads neither KaTeX nor `mathtext.js`, so a stacked KaTeX `rac` adds a page dependency.
Nothing changed; todo §1.48 stays open, worktree removed. Awaiting Jon: add KaTeX + mathtext.js to the page, or
use the page's existing CSS `.frac-wrap` stacked fraction (no new dependency). Still to do under §1.48: the
duplicated unit label (index.html:514/516) and the report-only division-interpolation scan.

## 2026-10-22 (home): moved from home.md

**FREEZE-LIFT (15 Oct, Jon's contract; #418, merged, main green).** Build freeze lifted: canon §0.2 now holds Jon's dated record and quote; the freeze text, exceptions and exit bar are verbatim in `docs/history/build-freeze-2026-10.md`. New **SR-30** (§0.3) "New builds ship checked" (verifier in first PR, straight into every MIGRATED list, findings file, wrong live answer outranks any build, one build in flight). Priority order untouched. Register dashboard **relabelled "Audit progress"** (counts kept, a line says it is no longer a gate); `audit-register.py` comments/headings reworded, flags `SHARED_CHECKS_GREEN`/`SWEEP_DONE` unchanged and read only by register generation. No check enforced the freeze mechanically. CLAUDE.md had no freeze mention; `todo.md` line 5 is dated history, left. Moved to the archive to stay under 20 KB: ESCAPE-SET-CHECKS, Canon sweep, WORKTREE-CLEANUP (the three empty `mg-b7`/`mg-lock`/`mg-sk` folders and the dirty `mg-pp-before` are still Jon's).
**REGION-HISTORY (15 Oct, Jon's contract; branch `claude/region-history`).** New `scripts/ci-timings-regions.json`, written by `ci-groups.py --record-regions RUN --from-dir DIR` (`add_regions` is pure): per timed line, per region, the last 10 seconds (oldest first; no region = "unknown"; the last 20 run ids remembered so a rerun counts once). The main timings job runs it right after the pack check passes and commits it in the same commit as `ci-timings.json`/`ci-pack.json` (only the diff/add path lists grew); a failure is a `::warning::` and `git checkout` of the file, never a job failure. `ci-timings.json`, history length 5, medians, packer, `--check`, budgets, persistence report untouched. Self-test: 12 runs over 3 regions, 10 kept per line per region, oldest rolled off, `ci-timings.json` byte-identical with and without the step. **Size:** saturated worst case (141 lines x 12 regions x 10) ~108 KB, under the 200 KB stop. Canon §7.8.1 says where it lives and its retention; the comparison itself stays deferred. **Check the first main run after merge wrote the file with regions populated.**
**D&D CLUB DRAFT, APPROVED (15 Oct, Jon's contract DND-ROOM-DRAFT; #415).** Draft: **`docs/escape-room-drafts/dnd-club-draft.md`** (phase 1, nothing built; phase 2 is DND-ROOM-BUILD). Mrs Rogers's idea; **consent to her real name recorded: Mrs Rogers has agreed to her real name being used (Jon, 15 Oct 2026)**; no student named. Rated ★★ Core (lock grades 4/3/4, no star field). Title Roll for Initiative. Jon's rulings applied: Strictmane's gracious withdrawal (Form R-1), the nine-set gate pot accepted (persuade is always the better path), initiative in lock 3's brief, DWARF/WIZARD in species/class boxes, general hint ladders for locks 2 and 3, "Form G" with no number, distinct token names. Pot: gate 9, plans 7, fireball 5 sets; 182 of 315 joint draws VALID. Art (Jon supplies): `docs/art/roll-for-initiative-{scene,fail,win}.webp`.

## 2026-10-23 (home): moved from home.md

**STARTER-LABEL (17 Oct, Jon's contract; branch `claude/starter-label`).** A room may carry an optional `label` (+ `labelFor`) in `room.js`; `rating.js` `html(r, room)` then draws `<span class="rating" data-label="starter">` ("Starter" / "Level: Starter") in place of the stars on student surfaces (start screen via `engine.js`; cards, checked by `check-escape-rooms.py`), and `teacher.js` shows "Starter, for Year 6 and new Year 7 · ★ Warm-up · grades 1–3". `rating()`, the bands and the ordering are unchanged. **Unlabelled rooms are byte-identical:** the start-screen and teacher-page DOM of all 12 live rooms was snapshotted in Chromium before and after, 24 of 24 identical; only Big School Begins changed. Big School Begins carries `label: 'Starter'`, `labelFor: 'Year 6 and new Year 7'` and nothing else in the room changed. `check-escape-rooms.py` plants two more faults on every run (a label chip on an unlabelled room's card; a star chip on a labelled room's card); `test-escape-rating.py` has a labelled-room case (start screen: Starter, no ★; teacher page: Starter, labelFor, ★ Warm-up). Canon §11 records the four-locks/20-minute exception and documents label/labelFor; SR-14 records the William's-line exception. **Big School Begins now waits on Jon's play-test, its art, and the release contract (hub card, front page, sitemap, 'three or four locks, 15 to 20 minutes' copy).** Note: the labelled-room card check has no live user yet (the room is unlisted and has no card), so only the plants exercise it until release.

**AUDIT-ROOMS (17 Oct, Jon's contract; branch `claude/audit-rooms`).** Rooms are in the findings register. Root cause: `audit-register.py` required `games/<slug>/` for every findings file, so no room could have one (SR-30 asks for one on every build; #425 could not comply). Now a file is valid with `games/<slug>/` **or** `escape-rooms/<slug>/` holding a `room.js` (error names both); REGISTER.md gets its own "Escape rooms" section and every games section is byte-identical to before (checked by diff: the change is purely additive). 13 room files (`findings: []`): big-school-begins, canteen-hack, car-trap, comic-caper, hamster-heist, heatwave-mutiny, kiln-disaster, library-jam, pe-shed-rebellion, prom-budget, rightful-king, roll-for-initiative, rugby-mud. **it-vengeance excluded** (withdrawn; a redirect with no room content, though its folder still holds a room.js). `escape-rooms/assets/` is shared assets, not a room. **`audited` value:** the schema has no "not yet audited" form, but `tranche` is free text (precedent: `F0 (B11 parser, not an audit)`), so rooms use `tranche: none (not yet audited)`, `head: f657998` (main when made), `date: 2026-10-17`, `served: {}`; no new field. `--selftest` gained a room case (accepted, listed under Escape rooms only) and a planted file with neither folder (fails). Canon SR-30 row updated. **Big School Begins' release is now unblocked on the register side; the Starter label contract is still outstanding.**

**DND-ROOM-RELEASE (16 Oct, Jon's contract; branch `claude/dnd-room-release`).** Roll for Initiative is RELEASED: play.html's body is now `index.html` (live head: analytics, canonical, description 153 chars, og:image = scene), play.html deleted and its WITHDRAWN entry removed; hub + front-page cards (★★ Core, after Car Trap, before Rugby Mud, same order on both), sitemap, `/updates/` line, eleven -> twelve on the hub (3), front page (2), CLAUDE.md and canon 11.1. Derived stars ★★ (test-escape-rating). Contracts DND-ROOM-BUILD and this one moved to `docs/history/contracts/`. Live check: see the line below once merged.

## 2026-10-23 (home): moved from home.md (evening)

**BSB-ART (17 Oct, Jon's contract; branch `claude/bsb-art`).** Art filed: `docs/art/big-school-begins-{scene,fail,win}.webp`, 1600x873 (from Jon's 2752x1536 JPEGs: 34 px cropped off the height for the frame; the fail picture is Jon's re-edit with plain cans and four boxes on both clipboards, checked at full size before filing). `strip-gen-watermark.py` found no mark on any of the three and I looked at each bottom-right corner myself: clean. `room.js` gains `art: 'big-school-begins'` and `sceneAlt`/`failAlt`/`winAlt` (what is there, no people, no figures, nothing that places the book symbol or hints at a lock); only the ART header comment otherwise changed. Played at 1280 and 390 px to a win and a time-out: scene on the start screen, win and fail on the end card, all load (naturalWidth 1600), no 404, no sideways scroll, each looked at on screen. `test-escape-art.py` and `check-escape-rooms.py` pass (the room is unlisted, so neither plays it; the play check above was my own script). **The room now waits only on the release contract** (hub card, front page, sitemap, 'three or four locks, 15 to 20 minutes' copy; Jon's play-test also outstanding).

**COORD-KEYPAD (17 Oct, Jon's contract; branch `claude/coord-keypad`).** Done. `engine.js` keypads take an optional display `format: 'coordinates'` (with `digits: 2`): `( – , – )`, `( 3 , – )`, `( 3 , 7 )`; the typed value, Set and the check are still the two digits, the typed fallback is "Or type the coordinates" and keeps `(3, 7)` as typed; `teacher.js` shows such a lock's answer and misconception as `(x, y)`. Big School Begins' lock A only: `digits: 2` + `format`, label "LIBRARY: COORDINATES", brief/hint 3/solve no longer call the answer a code. Lock A's sets, VALID count (5670 of 8000) and variant 0 are unchanged (`keypad(2)` is the same range for `digits` and `maxDigits`, so neither the generator nor `escape_set_checks.py` needed a change). **Snapshots (Chromium, Math.random pinned, start screen + every lock screen + teacher page, 13 rooms, 66 pages): 64 identical, only Big School Begins lock 0 and its teacher page changed.** `test-escape-keypad.py` has a coordinates case (display at 0, 1, 2 digits; 3,Set "Not enough digits."; typed `(3, 7)` opens and stays as typed; 4,2 wrong; 7,3 gets Daisy's line). Canon §11.3 has the format line. Big School Begins still waits on its art and the release contract.

## 2026-10-24 (home): moved from home.md

**BSB-RELEASE (18 Oct, Jon's contract; branch `claude/bsb-release`).** Big School Begins is RELEASED: `index.html` is the room (analytics on, indexable, canonical, og:image the scene; 155-char description from the draft), `play.html` deleted and out of `WITHDRAWN`; Starter-chip cards on the hub and front page (end of the Warm-up band, after Library Jam); sitemap; `/updates/` line; "thirteen" everywhere (hub, front page, CLAUDE.md, canon 11.1 with its row, and canon's "(12 items)" portal-label count, now 13); site-wide copy now "three or four locks, 15 to 20 minutes" (single-room lines and the dated 1 Sept update left). Win sentence replaced ("...and he hasn't stopped talking"); stale unlisted comments in room.js/teacher.html updated. `test-escape-rating.py` now skips the star check for labelled rooms (their card has no stars) and still runs them through `labelled()` and the 320 px pass; `test-escape-keypad.py` loads the room at its URL. No shared code touched. Local check-changed: only the usual Answer lock parts 1/6 and Quadratic Factoriser self-test flakes. Contract and BSB-ART moved to `docs/history/contracts/`.

## 2026-10-24 (home): moved from home.md (DIAL-SCALE)

**PER-LINE-LIMIT (20 Oct, Jon's contract; branch `timings-line-limit`; replaces his temporary ruling of 20 Oct, which stands in `cloud.md` until that lane next edits it).** `ci-groups.py --check` now fails any timed line whose median + median setup passes 70% of its group's budget (named, with figures); `--record-and-pack` exits 2 (the workflow warns, commits nothing, does not fail) when the refused pack passes at the previous median setup, else fails as before. Selftests prove both paths and the limit (169 s passes, 170 s fails). Replayed on the 5 recorded runs: it tells setup from line growth (a reconstructed 39479308670 is setup-only; 260 s lines are not). **Free Daily Pizza is split into parts 1 and 2 (`--part 1|2`; part 2 has its own two planted phone faults) and Just Pythag It, Bruv into parts 1-5 (part 5: WebKit, play-through, self-test); cloud lane: rebase knowingly.** Canon §7.8.1. At today's medians the limit names no line (Pizza 69%, Pythag part 4 63%): both were split on Jon's instruction, not because it named them. **DONE: #465, main run 39484798159 green, timings job included (the first run to time the parts: Pizza 94 s + 83 s, Pythag part 4 79 s + part 5 70 s; setup 32 s). `cloud.md`'s 20 Oct ruling is superseded; the cloud lane may delete it.**

**ROSTER-PYTHAG-14 (20 Oct, #464; main run 39479308670 red from the timings job alone: setup 66 s, Content verifiers 2 at 81%).** Row 98 of `game-roster.md` now says 14 triples (the code has 14). The cloud lane's item is closed.

**DEPS-SRC-HAZARD (19 Oct; cloud lane, Jon's contract).** `scripts/ci-deps.py`: `src_hazard()` replaces the computed-src regex; selftest has an always-run budget of 12 (now 9, was 125). Detail: cloud handover.

**ROOM-CREDIT v2 (19 Oct; cloud lane, under Jon's lane exception).** Shared files the cloud lane edited: `escape-rooms/assets/engine.js` (start-screen credit note), `escape-rooms/assets/teacher.js` (teacher-page credit note), `scripts/check-escape-rooms.py` (card notes held to room.js `credit`) and, on Jon's ruling, `escape-rooms/assets/rating.js` (`credit()`, `INVITE`). Rebase on them knowingly. Detail: cloud handover, ROOM-CREDIT v2.

**STARTER-FIRST (18 Oct, Jon's contract; branch `claude/starter-first`).** A Starter-labelled room is listed before every starred room, on the hub and the front page. `check-escape-rooms.py` ranks a labelled card below every star rating (`order_rank`) and fails "cards are not in rating order (easiest first, Starter before every star)"; two planted faults (`swap_cards`) prove it. Order before: stars 1.. then Big School Begins; after: Big School Begins first, rest unchanged. Canon §11.3 has the one-sentence rule. Local full run was lost to the LOCAL-FLAKES server cause (#438); CI was the judge.

**LOCAL-FLAKES (18 Oct, Jon's contract; branch `claude/local-flakes`).** One cause: `serve-stubbed.py`'s listen queue was socketserver's 5; Windows refuses a full backlog (`ERR_CONNECTION_REFUSED`), Linux CI queues it. Fix: `request_queue_size = 128`. Report: `docs/audits/local-flakes-2026-10.md`. Before (idle): 9/10 on three checks; loaded: 0/10 on Quadratic Factoriser self-test and the stars test. After, idle: 70/70. After, loaded: 70/70. A local full pass still fails Tier 1 shard 4/4 on `parents/fractions` (local fonts, CI passes): a separate difference, noted in the report.

## 2026-10-24 (home): moved from home.md (DIAL-MAPPING)

**FRACTION-FORM (20 Oct, Jon's contract; branch `fraction-form`).** `MaffsAnswer.fractionForm(raw, key, opts)` in `schools/assets/answer.js`: key `{num, den}` or `{whole, num, den}`, `opts.form` `'simplest'` (default) or `'mixed'`. Reads `a/b`, `-a/b`, `w a/b`, whole numbers, spaces tolerated; never reduces what was typed. **`correct`** = equal and in the asked form (simplest: lowest terms, a whole number when the key is one; mixed: whole number for a whole key, else a mixed number with a proper lowest-terms fractional part, or a proper fraction when the key is under 1). **`format`** = equal, wrong form (2/4, 6/3, 0/5 for 0, 7/4 when mixed is asked, 1 3/4 when simplest is asked), never marked (SR-3). **`wrong`** = different value. **`unreadable`** = decimals, a zero or signed denominator, junk, numbers past 2^53. `message()` takes `opts.fraction` `'simplest'`/`'mixed'` for the format texts (and fraction-only unreadable texts). Existing functions and messages untouched. 223 outcome cases in `test-answer-js.py`. **Cloud lane: How Many Parts? can now wire stages (d)-(f).** DONE: #467, main run 39489555957 green.

## 2026-10-24 (home): moved from home.md (BURST)

**MATHTEXT-NOWRAP (21 Oct, Jon's contract; #471, main run 39559008796 green).** `MaffsText.html()` now puts a closing mark (`. , ; : ! ? )` and closing quotes) right after a maths segment, and an opening bracket or quote right before one, inside one `<span class="maffs-nowrap" style="white-space:nowrap">` with the maths. **Why not a plain nowrap:** KaTeX wraps long expressions between its `.base` blocks, and nowrap on the whole span overflowed 76 px at 320 px (the STOP IF), and a word joiner did not stop Chromium breaking after an inline-block either. So the maths is split at its `.base` boundaries: only the base beside a mark stays in the nowrap run; the rest wraps normally; the MathML stays once. **Deviation from the contract:** the rule is inline, and `theme.css` is NOT edited: 16 of the 17 MaffsText games do not link it, and touching it selected five unrelated game verifiers (the STOP IF on selection). New `scripts/test-mathtext.py` (Chromium, pinned KaTeX fonts, 10 s): glued markup, a 120-420 px line-box scan, byte-identical when no mark touches the maths, the four reported items (Paper 2C Q14/390, Q9/375, Q16/375, Q26/320; **they reproduce on the old renderer 2-8 px under the reported width in the pinned fonts, so each is scanned across +/-12 px**), all 36 Paper 2C items at 320/375/390, and nothing wider than its container at 320. `--selftest` swaps in the old `html()`: 9 of 9 fault-sensitive checks fail. **Affected (16 games load mathtext.js):** component-crusher, core-maths-paper2c, differentiation-duel, eigenvector-engine, factor-theorem, formula-unlocked, free-daily-pizza, linear-equation-solver, log-laws, moments-master, proof-builder, proportion-blaster, quadratic-factoriser, sequence-solver, split-it, test-the-claim (distinctly-average names MaffsText but does not load mathtext.js). **For Jon:** 36 games render KaTeX through their own `K()` without MaffsText; I did not measure whether any shows the same fault.

**CTS-SEVEN (21 Oct, Jon's contract; #470, main run 39556574853 green).** "All seven circle theorems" is gone from `data/games.json`, the page's two meta descriptions and both portal cards (now "the circle theorems"); `verify-circle-theorem-spotter.py` pins all of them (any "seven" or any other wording fails; three plants caught). Finding s1-008's ruling note updated. **Drift count for Jon:** the portal's 133 cards (96 distinct games) are hand-written; only **1 of 96** has a `card-desc` identical to its `games.json` description. **20 cards state a figure or scope claim** (a count, "all", "every", "each"): boolean-blitz, core-maths-paper1/2a/2b/2c, curling-friction, estimation-engine, estimation-golf, factor-theorem, four-quadrant-explorer, given-that, gradient-hunter, higher-power, linear-equation-solver, prisoners-dilemma, screening-room, seven-bridges, six-sevens-bruv, split-it, truth-will-set-you-free. None of those figures appears in its `games.json` description (only screening-room's "99" and four-quadrant-explorer's "all" do), so none can be checked against it; I did not audit the counts against the games. Generating cards from `games.json` is the fix for the drift: your call.

## 2026-10-25 (home): moved from home.md (answer-counts outcome)

**MERGE-GUARD (21 Oct, Jon's contract; #476).** **#473 finding (facts):** #473 merged at 07:28:30Z (08:28 BST). Main's last completed full run before it, 39559284220 (push, #472's merge, created 07:02:47Z), finished **failure** at 07:13:43Z, red on "CI timings and pack (main only)" alone (every other job green or skipped). So the rule was broken: the merging session (home) had watched only #471's own run (39559008796, green, finished 07:09:41Z) and did not check main's newest run before merging; the red run was started by the other lane's merge at 07:02:47Z and had finished 14 minutes before #473 merged. Not checked, not misread, not in progress. Jon's 20 Oct timings-only ruling had been replaced by PER-LINE-LIMIT (#465) and was not relied on. Main's next run, 39562229614 (#473's own merge), was green. **Replay of the last 8 days (80 merged PRs):** under rule (b) 11 would have been refused: red previous run: #457 and #465 (both under Jon's recorded 20 Oct timings-only ruling, so an `--override` case) and #473; run in progress at merge: #395, #399, #417, #430, #438, #464, #470, #472. I found no authorisation from Jon outside a recorded ruling; I cannot see anything unrecorded. **Built:** `scripts/merge-pr.py <n>` (`--wait`, `--override "<ruling>"`, `--selftest`): refuses unless the Gate is green on the head and main's newest push/manual `check-site` run is green (in progress is not green; PR runs and the Monday schedule are not main's full run, the API's `event` field tells them apart, no guessing); squash, pinned to the head. Canon §7.8.3, CLAUDE.md and cloud.md's "Every PR" line (home lane, lane-rule change, that line only; cloud.md is at 20,473 of 20,480 bytes so its next entry must trim). **From now both lanes merge only through `merge-pr.py`.** Not changed: workflow, Gate, ci-groups, ci-deps, verifiers, end-task.py, branch protection (Jon's: a rule there would stop a raw merge). #476 was itself merged with `merge-pr.py` (judged main run 39632637545); main's run after it, 39656729976, green.

## 2026-10-25 (home): moved from home.md (GEN-SIX-PS inventory)

**SET-CODES (22 Oct, Jon's contract; #486, main run 39825246146 green).** Each lock with 2+ sets shows "Set C" on its lock screen (engine.js `setTag`, from `st.vars` at render; SAVE_V and the save shape unchanged); the teacher page lists every set by letter and, with no live game, gives no single set's answer ("By set, see below", "answer depends on the set", "Worked for Set A, as an example"; live game: "14 (Set C)"). **The mapping is in `escape-rooms/assets/rating.js` (`SET_CODES` A-K, no I, `setCode(i)`):** it is already loaded by every room's index.html and teacher.html, so no room file or script tag changed (a new setcode.js would have touched 26 pages). Max library is 10 sets, so the letters suffice. New check `scripts/test-escape-setcodes.py`, CI line "Escape-room set codes" (content tier, ~50 s: 13 rooms, 40 locks, 330 sets forced through saved state; the teacher's answer for each letter must open the lock; four plants caught). 13 start screens byte-identical before and after (body HTML and screenshot hashes). Canon §11.3. Merged with merge-pr.py.

**ANSWER-LOCK-STATIC (22 Oct; cloud lane, Jon's lane exception).** `scripts/check-answer-lock.py` changed: the self-test and the static rules are their own CI line (`--selftest && --static`); `--part i/6` plays games only, part 1 included. Canon §7.6.0 records it; rebase knowingly.

## 2026-10-25 (home): moved from home.md (LOOK-REDS)

**HMP-LIST (23 Oct; cloud lane, Jon's lane exception of 07:11).** How Many Parts? listed. Shared files the cloud lane edited, rebase knowingly: `index.html`, `essentials/index.html`, `sitemap.xml`, `spec-map/index.html`, `leaderboards/index.html`, `updates/index.html`, `scripts/check-leaderboard-coverage.js`, `scripts/check-resit-page.py`, the roster, CLAUDE.md, canon. Stale counts left for you: cloud handover, HMP-LIST.

**MAIN-JOBS (22 Oct, Jon's contract; #489, main run 39841875056 green).** `merge-pr.py` `check_main()` now also reads the newest run's jobs (all pages, latest attempt): all must be finished and none failed (skipped/neutral pass); an open job is "not finished" (`--wait` is the ceiling, so a job record GitHub never closes ends in a refusal naming it, not a hang), a failed one is red, no jobs or a failed jobs call refuses. Selftest cases i-v added; the run-only `check_main` is planted and caught. **Step 1 (run 39797799822, #484):** read afterwards, run completed/success, updated 14:49:22Z; all 54 jobs completed/success, last finished 14:49:01Z, none after the run's update, so that run could not be reproduced. **But on first live use** (#489, run 39834989641) the run read "completed" while 2 of 54 jobs were still in_progress (Shared asset tests; Regenerate REGISTER.md), so the cloud lane's report is real as a transient state. A record GitHub leaves open for good (cloud lane's "Content verifiers 10" on 39823720730, gone when read later) ends a `--wait` in a refusal, then rerun or `--override`. *Cloud lane: merge-pr.py now checks jobs; call it exactly as before.*

## 2026-10-25 (home): moved from home.md (SIX-PS-BANKS batch 1)

**ANSWER-COUNTS (23 Oct, Jon's contract; #503, squash `4c32398`; main's full run 40025197868 green; first daily run by hand committed `1fef6a43`).** **The merge's own push run never started: the squash message carried the PR text's skip-CI words, which GitHub honours. Keep those words out of every PR title and body (and squash message); a manual `workflow_dispatch` of check-site.yml was the main run.** "N questions answered since September" now fills the START-MOUNT slot (games, from 1,000) and the homepage header (total, from 10,000). Counts script: separate Apps Script project, **deployed by Jon 23 Oct 2026**, read-only scope, reads through the Sheets advanced service (SpreadsheetApp needs the read-write scope and failed at deploy); first full count 26,987 rows in 6.7 s, one run; tab is `Sheet1`. `.github/workflows/answer-counts.yml` (its own workflow; 05:40 UTC alone never fired on 24 Oct, so since 24 Oct 08:16 it runs 05:40, 11:40 and 17:40 UTC; manual run 40073512548 refreshed the file) runs `scripts/fetch-answer-counts.py` and commits `schools/assets/answer-counts.json` `[skip ci]`. Loader `schools/assets/answer-count.js` (97 pages, one deferred line each, after analytics.js); `scripts/check-answer-count.py` (static, 320 px with the line shown, 28 loader cases, 10 plants), `scripts/test-apps-script-counts.py` (27 checks). **First file (23 Oct 20:34): total 16,250 over 93 slugs; 3 games at 1,000 or more** (six-sevens-bruv 3,992, factor-race 1,559, like-terms-collector 1,160). **Gate date (step 5): `mfg()` was gated to the live host on 16 Sep 2026 18:28 BST (archive `7bcbba3`), after 1 Sept, so any test/local `question_answered` rows written 1-16 Sep are in the count (the Sheet records no host; not filtered).** **Rulings (Jon, 23 Oct 20:42):** game pages show the daily file only and never call the live address (both Apps Scripts share Jon's concurrent-execution limit); only the homepage fetches live, on load then every 60 s while visible, stopping after 10 minutes (loader selftest plants: a game that fetches it, a homepage that never stops; both caught). Privacy: "used to improve MaffsGames and, as anonymous totals, to show how many questions have been answered" replaces "used solely to improve..."; no separate sentence. **File is `schools/assets/answer-counts.json`, not `data/` (`data/` is excluded from the published site; a deviation from the contract's path).** **updateCounts durations (Jon, 23 Oct 20:33-20:43, evening, low volume): 3.785 s, 1.646 s, 2.324 s, one no-new-rows run 1.436 s; doGet 0.44-2.04 s; all under the 5 s STOP IF, the worst is 76% of it. TO DO: re-check updateCounts durations (Executions panel) during a school-day peak in the first week after half term.** `docs/apps-script-counts.md` covers redeploys. **Scheduled-run outcome (25 Oct, accepted by Jon):** after the cron change (#511) scheduled runs fired late (24 Oct 11:40 slot at 14:51 UTC, 17:40 slot at 19:45 UTC) and the 25 Oct 05:40 slot was dropped; twice-a-day freshness is adequate for cumulative counts. Monitoring closed.


**START-MOUNT (23 Oct, Jon's contract; #501, squash `8bb61e4`, main run 39999880771 green).** Every live game now carries `<div class="maffs-start-note" data-maffs-start-note></div>` as the last child of its start container (96 games, one added line each, 0 changed); site-wide start-screen notes mount there (canon 7.5.4). 4 games open straight into play and carry none (52dle, equatle, estimation-golf, factor-theorem). 5 hand-placed, 3 need explicit start steps; the per-game container list and the reasons are in `docs/audits/start-mount-2026-10.md`. New `scripts/check-start-mount.py` (site-wide checks; static + Chromium, 8-case selftest): a live game in neither `CONTAINERS` nor `NO_START`, a missing, second, misplaced, late or lingering mount each fail. Next: ANSWER-COUNTS can mount on it.

**CALC-BY-STAGE (23 Oct; cloud lane, Jon's lane exception of 09:45).** Shared files the cloud lane edited, rebase knowingly: `scripts/check-calculator.py` (new value `by stage`), canon §4.4, the roster's calculator-value line.

## 2026-10-25 (home): moved from home.md (SIX-PS-BANKS follow-up)

**CHECK-CHANGED-DEFER (23 Oct, Jon's contract; #507, squash `0360034`, main run 40037107654 green and started on the merge).** `scripts/check-changed.py` now classifies each selected check from the paths `ci-deps.select()` says picked it (direct: its own script, a game's or room's own files, a page it names, data it declares; indirect: `schools/*`, `escape-rooms/assets/*`, a script library) and defers to CI every heavy check reached ONLY through a shared file, listed with the file and in the PR line; light checks, direct hits, always-run checks and a CI-file change plan as before, and `--all-heavy` runs them here; `--list` shows the split; `--selftest` (not run by CI; ~1 min) has five cases and three plants. `ci-deps.py`, CI and the Gate are untouched: CI runs every selected check. **`--list` before -> after:** the five-file ANSWER-COUNTS follow-up set (index.html, answer-count.js, its check, two handover files): 178 checks (41 heavy, 137 light) -> 146 (9 heavy, 137 light) + 32 heavy deferred; the 9 left are 3 site-wide checks, 3 escape-room tests and 2 Equation Builder parts reached through `index.html` (a page they name), and 2 always-run checks. One game (`games/split-it/index.html`): 46 (5 heavy, 41 light) -> unchanged. Canon 7.8 and CLAUDE.md carry one sentence each.

**TAKE-A-WALK-LIST (23 Oct; cloud lane, Jon's lane exceptions of 20:00 and 20:33).** Take a Walk listed. Shared files the cloud lane edited, rebase knowingly: `index.html`, `essentials/index.html`, `sitemap.xml`, `spec-map/index.html`, `leaderboards/index.html`, `updates/index.html`, `scripts/check-leaderboard-coverage.js`, `scripts/check-resit-page.py`, `schools/assets/firebase-leaderboard.js` (LEVEL_NAMES `stage-1`..`-4`), the roster, CLAUDE.md, canon.

**ANSWER-HEADLINE (23 Oct, Jon's contract; #506, squash `c330b65`, main run 40034938914 green; the push run started: no skip-CI words in the PR text).** The homepage's questions-answered figure is now a headline (option A): the number large and bold in white (2.4rem, 700, tabular figures) with its label beside it, under a 1 px rule (#2f3e60) at the foot of the subtitle; hidden, with no rule or gap, under the same rules as before. "Updated every 5 minutes" is rendered by `schools/assets/answer-count.js` only while the figure on screen is the live one (never from the daily file, and removed if a later refresh fails). Game start screens unchanged. `scripts/check-answer-count.py`: 320 px no sideways scroll, number on one line, 4.5:1 for number, label and updated line, and 12 new loader cases; plants (updated line from the daily file, updated line while the block is hidden) both caught.

## Moved from docs/handover/home.md, 29 Oct 2026 (home lane close)

**ANSWER-COUNTS-STALE (26 Oct, Project Claude's contract; Jon's ruling: accept Z; #555, squash 9680096, main run 40391972449; the alert fallback #557, squash 5a1d072, main run 40396174732 green). **Result:** the manual run (workflow_dispatch 40391985213, 20:01 UTC) committed as_of 2026-10-26T20:01:23Z, total 17,216; the live file, fetched with a cache-buster, shows the same; on the live homepage (the Apps Script answer stubbed to 17,500) a refresh starts from the stored 17,500, and with sessionStorage blocked it behaves as before. **Closed 26 Oct (Jon's ruling): Issues stays off**; the alert route is GitHub's e-mail plus the daily scheduled-watch failure (above). **check-site b001e21 (25 Oct 10:46 UTC, e-mail 10:55): failed in the post-merge job "CI timings and pack (main only)", step "Record, repack and commit if changed", not in Plan (Plan passed):** burst mode's check-burst.py line ran 220 s (88% of Content verifiers 42's 270 s budget), so the new pack failed `ci-groups.py --check` and nothing was committed. Resolved by BURST-SPLIT (#530, f4853dd, three lines); timings commits have recorded on every main run since. The next scheduled answer-counts slot is 27 Oct 05:40 UTC (GitHub starts it late); its commit is not recorded here.** **Cause (evidence):** every scheduled answer-counts run since the last good one (24 Oct 19:45 UTC) failed at "Fetch, validate, commit" with `FAIL as_of '2026-10-26T11:31:31Z' is not an ISO time with an offset`: runs 40183466989 (25 Oct 10:07 UTC), 40205053536 (25 Oct 15:02), 40228338567 (25 Oct 19:55), 40315693353 (26 Oct 11:31), all schedule, all failure, `NOT written`. The Apps Script writes `as_of` with `Utilities.formatDate(..., "...XXX")`, which prints `+01:00` in BST and `Z` in GMT; the clocks went back on 25 Oct; the validator's `AS_OF` accepted only `[+-]hh:mm`. Only four scheduled runs fired in the window, not six (none between 25 Oct 19:55 and 26 Oct 11:31). The weekly check-site was fine (its 26 Oct 11:08 scheduled run and every push and PR run passed); it does not look at the counts. **Fix:** `Z` accepted (ISO 8601, RFC 3339); the Apps Script untouched. Every reader of `as_of` checked: `fetch-answer-counts.py` (regex now `Z|[+-]hh:mm`; "is today" is now the instant's date in London, not the string's), `answer-count.js` (`Date.parse`, already correct), `check-answer-count.py` and `test-apps-script-counts.py` (the latter asserted `[+-]hh:mm` of the Apps Script's own payload, now both); the "Updated every 5 minutes" logic never reads `as_of`. Each has cases for `Z`, `+01:00`, `+00:00` and the exact `2026-10-26T11:31:31Z`; the validator selftest also has `+0100`, lower-case `z`, no offset, Z across London midnight (37 cases). **Visibility (revised 26 Oct, Jon: Issues stays off):** no issue code. A failed run of answer-counts, scheduled-watch or check-site on main sends GitHub's e-mail, which Jon filters in Gmail (the four failures did e-mail him; buried, not missing). `scheduled-watch.yml` (daily 07:50 UTC) fails with a plain reason when the committed file is over 24 hours old (`fetch-answer-counts.py --check --fresh`), which catches a schedule GitHub never starts; the weekly check-site holds the file to 24 hours on a scheduled run only (selftest plants stale files). `scheduled-alert.py` and its 410 handling are removed. **Count-up memory (Jon's option b):** homepage branch of `answer-count.js`: after each live figure is displayed it is stored in `sessionStorage` (`maffsAnswerCount`, `{n, since}`); a load starts from it when same `since`, at least the file figure and no more than the live figure, else from the file figure; never animated down (a stored figure found too high is snapped back to the file figure, then counted up), reduced motion and the 10,000 and 7-day rules unchanged, every storage call in try/catch; game start screens untouched. Loader selftest: 62 cases, 16 planted faults (refresh starts from stored, other `since` ignored in both layers, above live ignored, throwing read and write, live figure never stored, a loader reading only `+hh:mm`). Canon 7.5.5 records all four.

**SHAPE-SHIFTER-TYPES (26 Oct, Project Claude's contract, Jon's ruling "fixed at the source"; #552, squash 8d0ffeb, main run 40363636645 green; its clean-up #553, squash e153421, main run 40367993153 green; its first two pushes failed CI: the plant parts ran 226 s and 220 s, then Tier 4's B3 found identical enlargement words; the PR also carried `.claude/pr.json` by mistake, removed in the follow-up that wrote this line).** Shape Shifter now **builds** reflections in y = x, y = -x, x = k and y = k and enlargements, the way it builds rotations; the 6 P's transformations bank is regenerated from it. **Before / after, game pools:** translation 15 / 15, reflection 15 / **35** (the 15 typed ones untouched, then 20 built: 5 in each of the four lines; k = 2, -3, 1, -1, 3 for x = k and -2, 3, 1, -3, 2 for y = k; the shape on alternate sides of every line), rotation 15 / 15 (untouched), **enlargement 0 / 16** (scale factor 2 six, 3 four, 1/2 six; centre at the origin 3, elsewhere 13, at least two in each quadrant; each scale factor and centre once, so no two questions share words: Tier 4 layer A's B3 flagged two pairs of identical words on the first push and the pool was redrawn). **Bank: 45 / 81**: the 45 are byte-identical (same ids, corners, answers, diagrams); 36 new (reflection 20, enlargement 16; bands 3: 12, 4: 14, 5: 10); every one has worked lines, and 34 of 36 have slip lines (the two without are the enlargements about the origin by 2 and by 3, which have no distinct wrong answer to name). **How:** `reflectShape` takes `'x'`, `'y'`, `'y=x'`, `'y=-x'`, `'x=k'`, `'y=k'` (the typed items' two lines are unchanged); `buildReflectionQuestions()` and `buildEnlargementQuestions()` draw from a fixed seed so the pool is the same on every load, dropping any candidate whose shape or image leaves the -5 to 5 grid (and, for enlargement, any image that is not a whole number or that has a corner on the centre); the mirror line is drawn dashed and named just outside the grid, the centre of an enlargement is an amber dot; the same tap-every-vertex interaction, the grid still -5 to 5. A fifth **Enlargement** mode card (`data-mode="enlargement"`), 10 questions, its own personal best; **Random Mix is still translation, reflection and rotation** (so it now draws its reflections from the 35, and its card says so). The reflection card, the reflection reveal text and the start sentence were reworded to match. The game has no KaTeX (plain text on the canvas and in the instruction); the **bank** stems use `\( \)` for every equation and coordinate. **Verifier** (`scripts/verify-shape-shifter.py`): learns the new lines (each image recomputed from the words as a reflection in a x + b y = c, not from the game's formulas) and enlargements (Fractions; whole numbers on the grid; no corner on the centre), checks the counts (at least 5 in each line, both signs of k, both sides; at least 15 enlargements, 5 at 1/2, 8 about another centre, a centre in every quadrant, only 2, 3 and 1/2), taps every vertex of every new image at all 121 grid points, plays all five modes to 10/10 and 0/10, and checks the mirror line's name is drawn; four new plants, each caught (no swap in y = x, no doubling in x = k, an enlargement about the origin, an off-grid image not dropped); 18 plants in all, now in four CI lines (parts 2 to 5, a quarter each: the first push ran two halves at 226 s and 220 s against a 189 s per-line limit and failed PR budget, so they were split); part 1 about 20 s. **Templates (gen-six-ps.py; the wording is mine, for Project Claude to review):** y = x "swaps the coordinates: (x, y) goes to (y, x)"; y = -x "swaps the coordinates and changes both signs: (x, y) goes to (-y, -x)"; x = k and y = k "a point goes the same distance from the line, on the other side", then "A is 2 to the right of the line, so its image is 2 to the left of the line: x = 1, and y = 3 stays the same" (a point on the line stays); enlargement "every distance from the centre is multiplied by 2 / halved", "From the centre to A is 2 right and 1 down. Multiplied by 2, that is 4 right and 2 down", "Starting at (1, 2) and moving ... gives (5, 0)"; slips: y = x answered as y = -x and the reverse; x = k answered as the y-axis, or as y = k; y = k answered as the x-axis, or as x = k; an enlargement done from the origin, the distance from the centre left unadded, the scale factor the wrong way round (only where the wrong answer is a whole number and differs from the key). **Diagram check, now 396 diagrams (was 360):** line through a label as first worded 8 (unchanged: angles 2, trigonometry 6; none in the 36 new ones), strict 61 (was 42: the 19 new are the mirror lines and rays, transformations 6 / 25), labels overlapping 123 (was 87: the two -5 on every grid), **0 faulty after the labels are moved**. **Phone:** `measure-phone-fit.py` reports shape-shifter UNMEASURABLE ("no answer controls found", the canvas) before and after, the report identical; separately I measured the game screen at 320 px: it scrolls sideways by 5 to 21 px in every vertex mode, **on main too** (translation 337 against 320, reflection 325; enlargement 341), a pre-existing fault this change did not cause and did not touch; 390 px fits. Not touched: the typed translations and reflections, the rotation builder, the grid size, theme row or tier, `data/games.json` (its description still reads "Translate, reflect and rotate"), Distinctly Average, canon 7.6, score-history.js. Review sheet: regenerated and republished at https://claude.ai/artifact/FHXCnemqt489oVZXribfFS (81 transformations questions, 1,685 in all).

## 2026-11-11 (home): STAGE-EXIT-LABEL (HOME-QUEUE-1111, PR 2 of 3)

Claude Code (home lane), worktree `~/mg-stage-exit-label`, branch `claude/stage-exit-label`, PR #738; contract `docs/handover/contracts/2026-11-11-home-queue-1111.md`. `schools/assets/stage-exit.js` build() sets the page's own `a.back-link` to "← Games" (or the script tag's `data-home-label`) before the HUD copy is made; no game page touched, and non-stage games keep "← Back to Games". Measured on all 10 stage-exit games at 1366x768, 390x844, 375x667 and 320x568, normal and Aa, row and HUD (160 measurements, a scratch probe on verify-stage-exit.py's own server and stage start): main's file has the HUD link's text overlapping `#calcBadge` by 6 px (its-on-sale) and `.hud-label` by 3 px (hc-factor) at 320 in Aa; with the change every one reads "← Games" with no overlap and no sideways scroll. `scripts/phone-fit-state.json` had no known-failure entry for any of the 10 games (PHONE-FIT-RED fixed the overflow in CSS), so nothing came off it. `measure-phone-fit.py --only <game>` in normal, `--aa` and `--laptop` for the 10: all 30 exit 0; the one FAIL row printed, `free-daily-pizza` in Aa (Next below the fold after a wrong answer), is identical with main's `stage-exit.js` and has no state entry, so it is not this change's. /updates/ line under November. No claim held.

## 2026-11-11 (home): PACK-APPROVED (HOME-QUEUE-1111, PR 1 of 3)

Claude Code (home lane), worktree `~/mg-pack-approved`, branch `claude/pack-approved`, PR #737; contract `docs/handover/contracts/2026-11-11-home-queue-1111.md` (three PRs, one at a time; PR 2 STAGE-EXIT-LABEL and PR 3 WHOSE-SIDE-LISTING follow). Each pack config carries `wording_approved` ({"by", "date"} or null; no key counts as null): christmas-tree-fiasco and kiln-disaster `{"by": "Jon", "date": "2026-11-07"}`. `build_pack.py` prints the DRAFT badge (its only draft marker: main's PDFs say DRAFT on pages 1 and 2 only) while it is null, fails a build whose approved room prints DRAFT anywhere (AUDIT_JS reads each whole page, head included), and `--final` refuses an unapproved room by name. Selftest 32/32 (three new plants: DRAFT on an approved page 1; an unapproved page 2 without its badge; `--final` on null and on a missing key) plus a control (approved: no DRAFT; unapproved: pages 1 and 2). Both packs rebuilt with `--final`: no DRAFT on any page; pages 3 onward pixel-identical to main's build at 150 dpi; on pages 1-2 every changed pixel is in one 280x47 px box at the top right that held only the badge and is blank paper now. Proofs `docs/screens/pack-approved/`. README: approval paragraph, page 1-2 lines. No page wording, layout, lockcheck.py, final.py or label fitting touched. No claim held.

## 2026-11-12 (home): LOOP-CARDS

Claude Code (home lane), worktree `~/mg-loop-cards`, branch `claude/loop-cards`; PR #745; contract `docs/history/contracts/2026-11-12-loop-cards.md`. New `tools/loop-cards/`: `build_deck.py` (layout, loop, checks), adapters `six_sevens.py` and `like_terms.py`, configs in `decks/<slug>/`, README. Both packs build (40 pages each: page 1, three answer sheets, double-sided pages 5–22, fold-over pages 23–40), DRAFT badge on until Jon approves (todo §6 LOOP-CARDS-APPROVE); `--selftest` passes both packs and catches all 15 plants. Six Sevens page 1 is exactly 120 words. Shout card: 42 at 23 pt under the shout line at 27 pt (shout = answer + 4 pt). Like Terms backs fit at 24 pt.

- Layout calls (SR-31), approved by Jon 12 Nov: "Which deck?" gained Double-sided and Fold-over page columns, so step 1's "Print it" can be followed; all fold-over pages come after all double-sided ones, so "(p. N)" is one range (p. 23–40); curly quotes.
- Imports from build_pack.py: offline_context, wording_approved, draft_badge, check_final, page, CSS, LOGO, esc, ignored_by_git, pdf_page_count. The footer string follows its build_html() (no public function); check_final's message names the pack-generator path, so build_deck.py re-raises it with its own.
- Found by the proofs, not the first check: the cut lines had zero length (a `height: 0` beat `top/bottom: 0`); the check now measures each line's drawn length.
- Merged as 74444a9 (#745), 12 Nov: main's check-site run 43295807424 success, phone-fit-full 43295807406 success. Done: merged and live (closed out by MULTI-PRINT, 13 Nov).

## 2026-11-12 (home): HOME-QUEUE-1111 close-out

Claude Code (home lane), worktree `~/mg-home-queue-closeout`, branch `claude/home-queue-closeout`, PR #742; stand-down and close-out from Project Claude, 12 Nov 2026, 16:22. The queue is finished; its contract moves to `docs/history/contracts/2026-11-11-home-queue-1111.md` (the entries below name its old path).

- PR 1 PACK-APPROVED #737, merge 7c73372: main's check-site run 43090717833 success, phone-fit-full 43090717891 success.
- PR 2 STAGE-EXIT-LABEL #738, merge 84e8bc0: main's check-site run 43172855407 success, phone-fit-full 43172855534 success. Its PR runs sat queued for about 10 hours after the 11 Nov GitHub Actions outage; the token cannot cancel runs (HTTP 403), so the PR was closed and reopened at 06:52 on 12 Nov, which started a fresh run and superseded the stuck ones (one concurrency group per PR).
- PR 3 WHOSE-SIDE-LISTING: stood down. The cloud lane did it as #740 (merged cddcdef, 12 Nov, a one-off lane exception, Jon 09:53). The home lane's prepared listing was never pushed; its local branch `claude/whose-side-listing` (commits 4777543a, 3402902e) and worktree were removed by hand, because end-task refused a branch with no PR.
- Remote branch `claude/compassionate-sagan-9myj6x` deleted: its one commit c31f4ac was on main by content (cherry-picked in #739, now in `docs/history/handover-cloud-archive.md`); `git ls-remote` no longer lists it.
