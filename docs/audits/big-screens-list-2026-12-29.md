# BIG-SCREENS: the list (first PR; home lane, 29 Dec 2026)

Survey of every folder under `games/` on main at the time of writing, for the BIG-SCREENS contract (`docs/queue/next.md`): which pages already use the shared column (`data-game-width` on `<html>`), which load the classroom-screen layer (`large-screen.js`), and why a page that has neither is left out. Order: answers recorded so far (`schools/assets/answer-counts.json`, as of 29 Dec 2026), most played first. Generated from the files by a one-off script; the numbers are the repository's, not typed by hand.

## Totals

- 125 game folders. Done (width and layer): **8**. To do: **95** (of which 32 lack the shared width and 80 lack the layer). Pointer-held pages that already have the width, or take only the width now (status `held`, `width only`): **9**. Exceptions kept on their own width: **10**. Out (forwarding, withdrawn, not a roster game): **3**.
- Done when `check-large-screen.py`'s NOT_YET holds only the exceptions listed here.

## The list

| # | Game | Answers | Width | Layer | Status | Why not / note |
|---|---|---|---|---|---|---|
| 1 | `six-sevens-bruv` | 4849 | yes | yes | done | |
| 2 | `like-terms-collector` | 3865 | yes | yes | done |  |
| 3 | `factor-race` | 2429 | yes | yes | done |  |
| 4 | `prime-or-composite` | 2392 | yes | yes | done | |
| 5 | `some-thingies` | 1635 | no | yes | left alone | the width change moves its breakpoints, so the layer needs a re-measure; its measure runs over 40 minutes. Left as it was; own PR.|
| 6 | `whose-side-are-you-on` | 1341 | no | held | width only | reads the pointer (2 reads of clientX/pageX): held until a measured test or MaffsLargeScreen.toPage() (LARGE-SCREEN-POINTER) |
| 7 | `split-it` | 1225 | yes | yes | done | |
| 8 | `think-of-a-number` | 1131 | yes | yes | done | |
| 9 | `four-quadrant-explorer` | 1016 | no | held | width only | reads the pointer (2 reads of clientX/pageX): held until a measured test or MaffsLargeScreen.toPage() (LARGE-SCREEN-POINTER) |
| 10 | `estimation-golf` | 863 | yes | no | width only | width taken; the layer is not measured: the driver cannot get a wrong answer marked on level 4 (question 10), a route to be added first.|
| 11 | `free-daily-pizza` | 826 | yes | yes | done | |
| 12 | `negative-number-line` | 812 | yes | held | width only | reads the pointer (mouse and touch on the number line): held until a measured pointer test; width taken with real presses shown at 1366x768 and 390x844 (10 of 10 landed on the target).|
| 13 | `sequence-solver` | 714 | yes | yes | done | |
| 14 | `formula-plug-in` | 647 | yes | yes | done | |
| 15 | `circle-theorem-spotter` | 635 | yes | yes | done | |
| 16 | `index-laws` | 579 | yes | yes | done | |
| 17 | `correlation-or-coincidence` | 559 | yes | yes | done | |
| 18 | `unit-converter` | 530 | yes | yes | done | |
| 19 | `tax-theft` | 514 | yes | no | width only | the layer is not measured: a wrong amount repeats the step, so the driver never reaches the results screen (60 questions); the route needs a way to finish a session before it can be measured.|
| 20 | `percentage-flip` | 509 | yes | yes | done | |
| 21 | `fraction-equivalence` | 485 | yes | yes | done | |
| 22 | `seven-bridges` | 468 | no | no | exception | on its own width (todo GAME-WIDTH-SEVEN-BRIDGES) |
| 23 | `trig-wars` | 437 | yes | no | width only | width taken (its battlefield grid was already 1100 px); the layer is not measured: the measure ran over 75 minutes without finishing; own PR with a lighter route.|
| 24 | `d-by-dx-why` | 417 | no | yes | exception | already has its own wide design (a 1060 px column, 1240 px in a run) larger than the shared column; left on it, own PR.|
| 25 | `formula-forge` | 401 | yes | yes | done | |
| 26 | `sums-in-disguise` | 400 | yes | yes | done | |
| 27 | `equatle` | 369 | yes | yes | done | |
| 28 | `prisoners-dilemma` | 364 | yes | no | width only | the layer is not measured: the measure ran over 40 minutes without finishing; own PR with a lighter route.|
| 29 | `surd-simplifier` | 342 | yes | yes | done |  |
| 30 | `standard-form-blitz` | 328 | yes | yes | done | |
| 31 | `i-found-a-mark` | 255 | yes | no | width only | the layer is not measured: some questions show no answer controls to the driver (11 of 12 sessions end early), so a route is needed first.|
| 32 | `core-maths-paper1` | 244 | yes | yes | done |  |
| 33 | `formula-unlocked` | 220 | yes | yes | done | |
| 34 | `given-that` | 219 | no | no | exception | its tree labels are SVG text scaling with the column and its short-laptop screen is 1200 px (GAME-WIDTH, Project Claude: no page-level override of the token; labels stay 11 px or more, measured at 1366x768 and 1280x720, normal and Aa) |
| 35 | `higher-power` | 211 | no | yes | exception | sizes its own column from its pairs grid (--pairs-wide); left on it, own PR.|
| 36 | `decimal-detective` | 209 | yes | held | held | reads the pointer (8 reads of clientX/pageX): held until a measured test or MaffsLargeScreen.toPage() (LARGE-SCREEN-POINTER) |
| 37 | `estimation-engine` | 199 | yes | yes | done | |
| 38 | `graph-transformer` | 198 | yes | yes | done | |
| 39 | `prime-factorisation` | 179 | yes | yes | done | |
| 40 | `integration-duel` | 169 | yes | yes | done | |
| 41 | `terrible-advice` | 169 | yes | yes | done | |
| 42 | `linear-equation-solver` | 166 | yes | yes | done | |
| 43 | `as-you-can-see` | 157 | no | yes | exception | its charts cap at 340 px by reading the container |
| 44 | `cast-away` | 157 | yes | held | held | reads the pointer (1 reads of clientX/pageX): held until a measured test or MaffsLargeScreen.toPage() (LARGE-SCREEN-POINTER) |
| 45 | `core-maths-paper2b` | 151 | yes | no | width only | the layer is not on: it needs 895 px (1089 in Aa) at 1280x720, so at 1920x955 it is served at zoom 1 and check-calc-dock cannot test the zoomed dock ("the layer has not zoomed the page"); a ruling on that check is its own PR.|
| 46 | `maths-court` | 149 | yes | yes | done | |
| 47 | `truth-buster` | 146 | yes | no | width only | the layer is not measured: the driver cannot get past a question or two in a session ("no answer controls found" after a wrong answer; the lock-hint route did not fix it); own PR.|
| 48 | `distinctly-average` | 136 | yes | yes | done | |
| 49 | `fermi-lab` | 136 | yes | yes | done | a ROUTES entry (the chain is marked on the results screen, Next goes through the follow-up of a direction, an explanation and its Next, then the end screen): 120 sessions played to the end, need 1127 px (1326 in Aa). |
| 50 | `wrong-on-the-internet` | 134 | yes | no | width only | the layer is not measured: each question is two stages, each retried until right, so the driver (a wrong answer every time) never finishes a question; own PR with a route.|
| 51 | `its-just-base-60-bruv` | 133 | yes | yes | done | |
| 52 | `bearing-blitz` | 130 | yes | yes | done | reads the pointer; real presses land right on a laptop (mouse, 10 of 10) and a phone (touch, 10 of 10), and at each classroom zoom in the check|
| 53 | `quadratic-factoriser` | 128 | yes | yes | done | |
| 54 | `i-dropped-my-ice-cream` | 125 | yes | yes | done | |
| 55 | `3-gon-line-up` | 118 | yes | yes | done | |
| 56 | `angle-ace` | 117 | yes | yes | done | |
| 57 | `word-problem-decoder` | 111 | yes | yes | done | |
| 58 | `differentiation-duel` | 108 | yes | yes | done | |
| 59 | `shape-shifter` | 101 | yes | held | width only | reads the pointer; on the shared width now, real presses land right in all three modes (translation, reflection, rotation: 6 of 6 each) by mouse at 1366x768 and by touch at 390x844; the layer stays held until a measure can press on it.|
| 60 | `spot-the-muppet` | 99 | yes | yes | done | |
| 61 | `how-many-parts` | 97 | yes | yes | done | |
| 62 | `proof-builder` | 96 | yes | yes | done | |
| 63 | `spot-the-error` | 96 | yes | no | width only | the layer is not measured: the driver cannot start the game (its levels start it directly, the lock-hint route did not fix it); own PR.|
| 64 | `probability-pioneer` | 92 | yes | no | width only | the layer is not measured: the driver cannot get a second question marked (the scale, choice and true/false stages; the lock-hint route did not fix it); own PR.|
| 65 | `expected-damage` | 83 | yes | yes | done | |
| 66 | `its-a-sine` | 75 | yes | yes | done | |
| 67 | `growth-and-decay` | 69 | yes | yes | done | |
| 68 | `who-ate-all-the-pies` | 69 | no | no | exception | its charts cap at 340 px by reading the container |
| 69 | `core-maths-paper2a` | 67 | yes | no | width only | the layer is not on: it needs 1231 px (1408 in Aa) at 1280x720, so at 1920x955 it is served at zoom 1 and check-calc-dock cannot test the zoomed dock (the same as core-maths-paper2b); a ruling on that check is its own PR.|
| 70 | `squared-squirrel` | 63 | yes | yes | done | |
| 71 | `eigenvector-engine` | 62 | yes | yes | done | |
| 72 | `y-so-steep` | 61 | no | yes | exception | redesign (todo LARGE-SCREEN-ROLLOUT names it) |
| 73 | `52dle` | 59 | yes | yes | done | |
| 74 | `its-on-sale` | 59 | yes | yes | done |  |
| 75 | `simultaneous-solver` | 59 | yes | yes | done | |
| 76 | `venn-diagrams-again` | 58 | yes | yes | exception | redesign (todo LARGE-SCREEN-ROLLOUT names it) |
| 77 | `just-pythag-it-bruv` | 57 | yes | held | held | reads the pointer (1 reads of clientX/pageX): held until a measured test or MaffsLargeScreen.toPage() (LARGE-SCREEN-POINTER) |
| 78 | `modular-battle` | 53 | yes | no | width only | the layer is not measured: a session runs past 60 questions with no results screen in the driver (a longer route is still running); own PR.|
| 79 | `scale-factor-scaling` | 47 | yes | no | width only | the shared width is on; the layer waits: scripts/check-site-nav.py uses this page as its title-goes fixture at 1920x1080, where the layer zooms it and the name label overlaps the back link (a ruling on that shared check is its own PR).|
| 80 | `probability-paradox` | 45 | yes | yes | done | |
| 81 | `matrix-crunch` | 44 | yes | yes | done | |
| 82 | `better-value` | 40 | yes | yes | done | |
| 83 | `take-a-walk` | 40 | no | no | exception | on its own width (todo GAME-WIDTH-TAKE-A-WALK) |
| 84 | `complex-converter` | 39 | no | held | width only | reads the pointer (1 reads of clientX/pageX): held until a measured test or MaffsLargeScreen.toPage() (LARGE-SCREEN-POINTER) |
| 85 | `coordinate-geometry-dash` | 36 | yes | yes | done | |
| 86 | `lend-me-a-fiver` | 36 | no | held | todo |  |
| 87 | `chart-interrogator` | 35 | no | no | todo | not touched: scripts/check-site-nav.py uses this page as its full-width (no margin) fixture, so the shared width and layer wait for a ruling on that shared check, its own PR.|
| 88 | `new-shapes` | 35 | yes | no | width only | the layer is not measured: the driver cannot get its first answer marked (the page has no lock-hint to play it); own PR.|
| 89 | `boolean-blitz` | 33 | no | no | todo | not touched: the measuring driver needs the Aa toggle (#a11yToggle) and the page has none, and scripts/check-site-nav.py uses it as its no-back-link fixture; own PR.|
| 90 | `force-resolver` | 33 | yes | yes | done | |
| 91 | `suvat` | 33 | yes | no | width only | the layer is not measured: the driver cannot get its first answer marked (its lock-hint play is a long multi-step route); own PR.|
| 92 | `bigger-bit` | 29 | yes | yes | done |  |
| 93 | `equation-builder` | 27 | yes | yes | done | |
| 94 | `hc-factor` | 24 | no | no | out | forwarding page (now bracket-factor) |
| 95 | `log-laws` | 23 | yes | yes | done | |
| 96 | `possibly-maybe` | 20 | no | no | exception | its charts cap at 340 px by reading the container |
| 97 | `binomial-blaster` | 19 | yes | yes | done | |
| 98 | `maffs-it-then-plot-it-bruv` | 18 | no | held | todo |  |
| 99 | `normal-navigator` | 17 | yes | yes | done | |
| 100 | `bracket-factor` | 12 | yes | yes | done |  |
| 101 | `the-perfect-prank` | 12 | no | held | out | not a roster game |
| 102 | `proportion-blaster` | 11 | yes | yes | done | |
| 103 | `trig-identity-duel` | 11 | yes | yes | done | |
| 104 | `curling-friction` | 9 | no | no | exception | no theme.css, so no shared width rule to adopt |
| 105 | `factor-theorem` | 9 | yes | yes | done | its Aa toggle is #a11yBtn (a ROUTES "aa"): 12 sessions played to the end, need 1111 px (1268 in Aa). |
| 106 | `screening-room` | 9 | yes | yes | done | |
| 107 | `truth-will-set-you-free` | 9 | yes | no | width only | the layer is not measured: the driver cannot get its second answer marked; own PR.|
| 108 | `trig-worms` | 7 | yes | yes | done | |
| 109 | `core-maths-paper2c` | 4 | yes | no | width only | not measured: a calculator game like core-maths-paper2a/2b, which need more height than 1920x955 zooms to, so check-calc-dock cannot test the zoomed dock; a ruling on that check is its own PR.|
| 110 | `eigenvalue-extractor` | 3 | yes | yes | done | |
| 111 | `test-the-claim` | 3 | yes | yes | done | |
| 112 | `component-crusher` | 2 | no | no | todo | not touched: the layer is not measured (the driver cannot get its fifth answer marked), so the width waits with it; own PR.|
| 113 | `expectation-station` | 2 | yes | no | width only | the layer is not measured: the driver does not finish a session (a measure ran over an hour, with answers not marked); own PR.|
| 114 | `dimension-checker` | 1 | yes | yes | done | |
| 115 | `gradient-hunter` | 1 | yes | yes | done | pointer page, now drawn by the shared plotter (PLOT-MIGRATE): real presses on points A and B land right on the shared width, A then B taken 8 of 8 by mouse at 1366x768 and 2545x1300 and by touch at 390x844, and a press 60 px off the point refused 8 of 8 each time.|
| 116 | `characteristic-quest` | 0 | yes | yes | done | |
| 117 | `constructions-lab` | 0 | no | held | width only | reads the pointer (6 reads of clientX/pageX): held until a measured test or MaffsLargeScreen.toPage() (LARGE-SCREEN-POINTER) |
| 118 | `glorious-gantt` | 0 | no | no | todo | not touched: the layer is not measured (the driver finds nothing to answer with at question 1, a planning game rather than a question bank), so the width waits with it; own PR.|
| 119 | `graph-sketcher` | 0 | no | held | exception | waits for its redesign (Sept 2027) |
| 120 | `maffscards` | 0 | no | yes | todo |  |
| 121 | `moments-master` | 0 | yes | yes | done | |
| 122 | `partial-fractions-duel` | 0 | yes | yes | done | |
| 123 | `regression-rumble` | 0 | yes | no | out | withdrawn 30 Sep 2026 |
| 124 | `rtfq` | 0 | yes | yes | done |  |
| 125 | `stat-attack` | 0 | yes | no | width only | the layer is not measured: the driver finds no answer controls at question 7 of level 4; own PR.|

## The batches

Medium tier, about 8 games a PR, in the order above, skipping the exceptions and the pages that are out, and any page named in an open FEEDBACK-TEACHES claim or PR (it is visited after that merges, so it is measured once). Each page takes whichever it lacks: the shared width, and the layer (a page marked `width only` or `held` takes only the width, since it reads the pointer); joining the layer means `MIGRATED`, `measure-large-screen.py` for both needs and `apply-large-screen.py`. Nothing about questions, marking or behaviour. A page that breaks at the wider width in a way its own CSS cannot absorb stays as it is and is added to the exceptions above.

1. `six-sevens-bruv`, `prime-or-composite`, `some-thingies`, `whose-side-are-you-on`, `split-it`, `think-of-a-number`, `four-quadrant-explorer`, `estimation-golf`
2. `free-daily-pizza`, `negative-number-line`, `sequence-solver`, `formula-plug-in`, `circle-theorem-spotter`, `index-laws`, `correlation-or-coincidence`, `unit-converter`
3. `tax-theft`, `percentage-flip`, `fraction-equivalence`, `trig-wars`, `d-by-dx-why`, `formula-forge`, `sums-in-disguise`, `equatle`
4. `prisoners-dilemma`, `standard-form-blitz`, `i-found-a-mark`, `formula-unlocked`, `higher-power`, `estimation-engine`, `graph-transformer`, `prime-factorisation`
5. `integration-duel`, `terrible-advice`, `linear-equation-solver`, `core-maths-paper2b`, `maths-court`, `truth-buster`, `distinctly-average`, `fermi-lab`
6. `wrong-on-the-internet`, `its-just-base-60-bruv`, `bearing-blitz`, `quadratic-factoriser`, `i-dropped-my-ice-cream`, `3-gon-line-up`, `angle-ace`, `word-problem-decoder`
7. `differentiation-duel`, `shape-shifter`, `spot-the-muppet`, `how-many-parts`, `proof-builder`, `spot-the-error`, `probability-pioneer`, `expected-damage`
8. `its-a-sine`, `growth-and-decay`, `core-maths-paper2a`, `squared-squirrel`, `eigenvector-engine`, `52dle`, `simultaneous-solver`, `modular-battle`
9. `scale-factor-scaling`, `probability-paradox`, `matrix-crunch`, `better-value`, `complex-converter`, `coordinate-geometry-dash`, `lend-me-a-fiver`, `chart-interrogator`
10. `new-shapes`, `boolean-blitz`, `force-resolver`, `suvat`, `equation-builder`, `log-laws`, `binomial-blaster`, `maffs-it-then-plot-it-bruv`
11. `normal-navigator`, `proportion-blaster`, `trig-identity-duel`, `factor-theorem`, `screening-room`, `truth-will-set-you-free`, `trig-worms`, `core-maths-paper2c`
12. `eigenvalue-extractor`, `test-the-claim`, `component-crusher`, `expectation-station`, `dimension-checker`, `gradient-hunter`, `characteristic-quest`, `constructions-lab`
13. `glorious-gantt`, `maffscards`, `moments-master`, `partial-fractions-duel`, `stat-attack`

