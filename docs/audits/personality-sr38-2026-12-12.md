# Personality audit against SR-38, 12 Dec 2026 (re-graded on revised SR-38)

**Re-graded on 12 Dec 2026 against revised SR-38** (Jon, 12 Dec 2026, 20:07-20:11: personality means a game is not interchangeable, not that it is funny). The first audit (#1042, same day) graded LINES, SITUATION and HUMOUR and gave **HAS 14, THIN 20, NONE 53**; those counts are kept here for the record: tier 1 2/5/5, tier 2 3/2/12, tier 3 9/13/36 (HAS/THIN/NONE). The re-graded table below replaces the first audit's.

Task SR38-AUDIT, then SR38-REGRADE (cloud lane, read-only; main a53e5ab). Canon SR-38 now reads: a game whose roster levels include Year 6, KS3 or GCSE (Essentials included) must not feel interchangeable: it has at least one of **a world**, **a voice** or **a mechanic or look of its own**; humour is welcome but never the test. Rigour is never traded for personality, and SR-35 (phone first) still applies. No game, generator, bank, data file, script or roster was changed.

## Summary

- **87 games need a personality** (roster levels include Year 6, KS3 or GCSE, plus the whole Resit Fluency Strand). **31 games need none** (list at the end, unjudged). Regression Rumble (Withdrawn) is left out.
- **HAS 59, NONE 28** (59+28 = 87). THIN no longer exists: a game has at least one of the three or it has none.

| Tier | Games | HAS (new) | NONE (new) | Old HAS | Old THIN | Old NONE |
|---|---|---|---|---|---|---|
| 1 Essentials | 12 | 10 | 2 | 2 | 5 | 5 |
| 2 Year 6 / kids | 17 | 13 | 4 | 3 | 2 | 12 |
| 3 KS3 or GCSE | 58 | 36 | 22 | 9 | 13 | 36 |
| **All** | **87** | **59** | **28** | **14** | **20** | **53** |

26 of the 59 HAS rest on MECHANIC/LOOK alone, so most of the change from the first audit is the new part, read from the page code (nobody played the games).

## How each game was judged

Each page (`games/<slug>/index.html`) and any generator or bank its text or drawing comes from was read for identity only, never the maths. Three yes/no parts:

- **WORLD** (the old SITUATION reading): a setting or character the maths lives in as the game's premise (a court, a shop, a squirrel). A word-problem context in one stem, or a bare mechanic label, does not count.
- **VOICE** (the old LINES reading): prompts and feedback written for this game, not generic "Correct!" or neutral explanation. Humour is not the test; a joke alone counts only where the text is written in a distinct register. Re-checked where the old evidence was about humour.
- **MECHANIC/LOOK** (new): how the student answers or what they see belongs to this game (a chocolate bar eaten square by square, a grid turning gold, triangles in a line-up). The shared parts do not count: four option cards, MaffsKeypad and MaffsAnswer boxes, the shared results screen, the start picture, the cream theme, plain diagrams that illustrate a question.

Verdict: **HAS** = at least one of the three; **NONE** = none. Evidence is one verbatim line of 12 words or fewer (a quote), or, for a mechanic, a description of 20 words or fewer; every quote was checked mechanically against its source file. "generic feedback only" means nothing of the three was found.

Order: tier (1 Essentials = the roster's Resit Fluency Strand; 2 = levels include Year 6, or `"kids": true` in `data/games.json`; 3 = every other required game), then answers played (`schools/assets/answer-counts.json`, "games") highest first.

## The table

| Tier | Game | Slug | Status | Levels (roster) | Answers | WORLD | VOICE | MECHANIC/LOOK | Verdict | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 Essentials | Six Sevens, Bruv | `six-sevens-bruv` | listed | KS3, GCSE | 4,503 | no | no | yes | HAS | 12x12 grid whose squares turn gold as each fact is earned; misses return with a dot array |
| 1 Essentials | Free Daily Pizza | `free-daily-pizza` | listed | KS3, GCSE | 720 | no | no | yes | HAS | Pizza of equal slices (or 100-square) drawn as proof after wrong answers; daily pizza |
| 1 Essentials | I Found a Mark | `i-found-a-mark` | listed | GCSE | 218 | no | yes | yes | HAS | Tap the calculations a marker would credit; each earns a coin on the sofa |
| 1 Essentials | It's Just Base 60, Bruv | `its-just-base-60-bruv` | listed | KS3, GCSE | 133 | yes | yes | yes | HAS | "Cuckoo! The Babylonians would be proud." |
| 1 Essentials | How Many Parts? | `how-many-parts` | listed | KS3, GCSE | 93 | no | no | yes | HAS | A chocolate bar of squares, the taken-away squares eaten, steps tapped one at a time |
| 1 Essentials | As You Can See | `as-you-can-see` | listed | KS3, GCSE | 91 | no | no | no | NONE | generic feedback only |
| 1 Essentials | Who Ate All the Pies? | `who-ate-all-the-pies` | listed | GCSE | 69 | yes | no | yes | HAS | "Pie charts, from the stall on matchday." |
| 1 Essentials | Football Pitches per Squared Squirrel | `squared-squirrel` | listed | KS3, GCSE | 63 | no | yes | no | HAS | "Pick the unit, or that" |
| 1 Essentials | Y So Steep? | `y-so-steep` | listed | GCSE | 60 | no | no | no | NONE | generic feedback only |
| 1 Essentials | It's on Sale! | `its-on-sale` | listed | GCSE | 59 | yes | yes | yes | HAS | "Quick, before the queue builds up." |
| 1 Essentials | Venn Diagrams AGAIN? | `venn-diagrams-again` | listed | KS3, GCSE | 35 | no | no | yes | HAS | Place each prime into a Venn diagram with three buttons; divide-by-prime ladders |
| 1 Essentials | Take a Walk | `take-a-walk` | listed | KS3, GCSE | 30 | yes | no | yes | HAS | A figure walks the pitch edge, or stripes are mown as area fills |
| 2 Year 6 / kids | Like Terms Collector | `like-terms-collector` | listed | Year 6 | 3,643 | no | yes | no | HAS | "You just did algebra. Actual algebra." |
| 2 Year 6 / kids | Factor Race | `factor-race` | listed | Year 6, KS3 | 2,169 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Some Thingies | `some-thingies` | listed | Year 6 | 1,377 | yes | yes | yes | HAS | "The thingies have formed a fan club." |
| 2 Year 6 / kids | Think of a Number | `think-of-a-number` | listed | Year 6 | 1,055 | yes | no | no | HAS | "Professor Puzzler thinks of a number and gives you clues." |
| 2 Year 6 / kids | Negative Number Line | `negative-number-line` | listed | Year 6 | 806 | no | no | yes | HAS | Tap a spot on an SVG number line, or drag tiles into order |
| 2 Year 6 / kids | Estimation Golf | `estimation-golf` | listed | Year 6, KS3, GCSE, A-Level, L4 | 799 | yes | yes | yes | HAS | "Triple Bogey Machine — Back to the maths books." |
| 2 Year 6 / kids | Four Quadrant Explorer | `four-quadrant-explorer` | listed | Year 6 | 682 | no | no | yes | HAS | Tap points onto a four-quadrant canvas grid; complete shapes by plotting vertices |
| 2 Year 6 / kids | Formula Plug-In | `formula-plug-in` | listed | Year 6 | 645 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Percentage Flip | `percentage-flip` | listed | Year 6, KS3, GCSE | 490 | no | no | yes | HAS | Type an answer, then tap the 3D card to flip it and reveal |
| 2 Year 6 / kids | Fraction Snap | `fraction-equivalence` | listed | Year 6, KS3, GCSE | 485 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Sums in Disguise | `sums-in-disguise` | listed | Year 6 | 348 | yes | yes | yes | HAS | "Correct. The moustache is in tears." |
| 2 Year 6 / kids | Decimal Detective | `decimal-detective` | listed | Year 6 | 206 | yes | no | yes | HAS | "Five decimal suspects. Drag them into order, smallest to largest." |
| 2 Year 6 / kids | Prime Sprint | `prime-factorisation` | listed | Year 6, KS3, GCSE | 171 | no | no | yes | HAS | Build the target by tapping primes into a running product, three lives |
| 2 Year 6 / kids | Shape Shifter | `shape-shifter` | listed | Year 6 | 101 | no | no | yes | HAS | Tap where each vertex of the transformed shape should land on the grid |
| 2 Year 6 / kids | Probability Pioneer | `probability-pioneer` | listed | Year 6 | 92 | no | no | yes | HAS | Place events on a coloured 0 to 1 probability scale |
| 2 Year 6 / kids | Angle Ace | `angle-ace` | listed | Year 6, GCSE | 61 | no | no | yes | HAS | Find the angle, then pick the geometric reason, two phases per question |
| 2 Year 6 / kids | New Shapes | `new-shapes` | listed | Year 6 | 35 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Prime or Composite | `prime-or-composite` | listed | KS3, GCSE | 2,251 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Whose Side Are You On? | `whose-side-are-you-on` | listed | GCSE | 1,317 | no | yes | yes | HAS | "Personal space is overrated." |
| 3 KS3 or GCSE | Split It | `split-it` | listed | KS3, GCSE | 1,215 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Sequence Solver | `sequence-solver` | listed | KS3, GCSE, A-Level | 712 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Circle Theorem Spotter | `circle-theorem-spotter` | listed | GCSE | 634 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Index Laws | `index-laws` | listed | GCSE, A-Level | 575 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Correlation or Coincidence | `correlation-or-coincidence` | listed | GCSE, A-Level, Core | 548 | no | yes | yes | HAS | "Cheese builds bridges in your brain." |
| 3 KS3 or GCSE | Unit Converter | `unit-converter` | listed | GCSE, A-Level, L4 | 529 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Seven Bridges | `seven-bridges` | listed | KS3, GCSE, A-Level | 437 | yes | no | yes | HAS | Click vertices to trace a route crossing every edge once; IMPOSSIBLE button |
| 3 KS3 or GCSE | Trig Wars | `trig-wars` | listed | GCSE, A-Level | 437 | yes | yes | yes | HAS | "Nice arc. Wrong address." |
| 3 KS3 or GCSE | Formula Forge | `formula-forge` | listed | GCSE, A-Level, L4 | 373 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Prisoner's Dilemma | `prisoners-dilemma` | listed | KS3, GCSE, A-Level, Core | 364 | yes | yes | yes | HAS | "Trust no one, take everything" |
| 3 KS3 or GCSE | Surd Simplifier | `surd-simplifier` | listed | GCSE, A-Level | 334 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Standard Form Blitz | `standard-form-blitz` | listed | GCSE, A-Level | 328 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Given That | `given-that` | listed | GCSE, A-Level, Core, L4 | 219 | no | no | yes | HAS | Phase 2 fades data outside the given condition in table, Venn or tree |
| 3 KS3 or GCSE | Higher Power | `higher-power` | listed | KS3, GCSE, A-Level | 211 | no | no | yes | HAS | Flip-card Higher or Lower on constants, plus Pairs memory-matching grid |
| 3 KS3 or GCSE | Formula Unlocked | `formula-unlocked` | listed | GCSE, A-Level, L4 | 202 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Estimation Engine | `estimation-engine` | listed | GCSE | 198 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Graph Transformer | `graph-transformer` | listed | GCSE, A-Level | 172 | no | no | yes | HAS | Shift your blue curve onto the red target outline; fewest moves wins |
| 3 KS3 or GCSE | Terrible Advice | `terrible-advice` | listed | KS3, GCSE, Core | 169 | yes | yes | yes | HAS | "I have a certificate in this, you know." |
| 3 KS3 or GCSE | Linear Equation Solver | `linear-equation-solver` | listed | GCSE | 164 | no | no | yes | HAS | Pick the move, not the answer; equation updates line by line |
| 3 KS3 or GCSE | Truth Buster | `truth-buster` | listed | KS3, GCSE, A-Level | 146 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Maths Court | `maths-court` | listed | KS3, GCSE, Core | 146 | yes | yes | yes | HAS | "I learned maths from a calculator" |
| 3 KS3 or GCSE | Distinctly Average | `distinctly-average` | listed | KS3, GCSE | 136 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Wrong on the Internet | `wrong-on-the-internet` | listed | KS3, GCSE, Core | 126 | yes | yes | yes | HAS | "@ActualMathsTeacher" |
| 3 KS3 or GCSE | Quadratic Factoriser | `quadratic-factoriser` | listed | GCSE | 125 | no | no | yes | HAS | Fill the two brackets (x + ?)(x + ?) by picking numbers |
| 3 KS3 or GCSE | I Dropped My Ice Cream | `i-dropped-my-ice-cream` | unlisted | GCSE, L3 | 125 | yes | yes | yes | HAS | "save your rounding energy bruv" |
| 3 KS3 or GCSE | Bearing Blitz | `bearing-blitz` | listed | GCSE | 120 | yes | yes | yes | HAS | "Hull integrity compromised!" |
| 3 KS3 or GCSE | Equatle | `equatle` | listed | KS3, GCSE | 109 | no | no | yes | HAS | Wordle-style 8-character equation guessing with coloured tiles |
| 3 KS3 or GCSE | Word Problem Decoder | `word-problem-decoder` | listed | KS3, GCSE | 100 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Spot the Muppet | `spot-the-muppet` | listed | KS3, GCSE, Core | 99 | yes | yes | yes | HAS | "Statistical Wellness Practitioner (Honorary Doctorate, Unaccredited)" |
| 3 KS3 or GCSE | Spot the Error | `spot-the-error` | listed | KS3, GCSE, L4 | 96 | no | no | yes | HAS | Tap the faulty step in worked working, then the misread phrase in the problem |
| 3 KS3 or GCSE | Expected Damage | `expected-damage` | listed | KS3, GCSE, Core | 83 | yes | yes | yes | HAS | "Every single Muppet on the track has sprinted off to catch it." |
| 3 KS3 or GCSE | Fermi Lab | `fermi-lab` | listed | KS3, GCSE, A-Level, L4, Core | 79 | no | no | yes | HAS | Chain of estimate steps, each lit green, amber or red |
| 3 KS3 or GCSE | It's a SINE!! / No it's not | `its-a-sine` | listed | GCSE, L3, L4 | 75 | no | yes | yes | HAS | "No it's not" |
| 3 KS3 or GCSE | Simultaneous Solver | `simultaneous-solver` | listed | GCSE, A-Level | 59 | no | no | yes | HAS | Multiplier boxes against labelled equations (1) and (2), elimination step by step |
| 3 KS3 or GCSE | Just Pythag It, Bruv | `just-pythag-it-bruv` | listed | KS3 | 57 | no | yes | yes | HAS | "Spotted it?" |
| 3 KS3 or GCSE | Modular Battle | `modular-battle` | listed | GCSE | 53 | no | no | yes | HAS | Dot grid in groups of n with red leftover dots as the remainder |
| 3 KS3 or GCSE | 52-dle | `52dle` | listed | KS3, GCSE | 44 | no | yes | yes | HAS | Guess a hidden number clue by clue with Higher or Lower |
| 3 KS3 or GCSE | Better Value | `better-value` | listed | GCSE, Core | 40 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Probability Paradox | `probability-paradox` | listed | GCSE, Core | 39 | no | yes | yes | HAS | Predict, then watch a live simulation of 1,000 trials |
| 3 KS3 or GCSE | Chart Interrogator | `chart-interrogator` | listed | GCSE, A-Level, Core, L4 | 35 | no | no | yes | HAS | Build comparison sentences from dropdowns beside back-to-back charts |
| 3 KS3 or GCSE | 3-gon Line-up | `3-gon-line-up` | listed | GCSE | 33 | yes | yes | yes | HAS | "Our witness was also certain last week, about a hexagon." |
| 3 KS3 or GCSE | Equation Builder | `equation-builder` | listed | KS3, GCSE, L4 | 23 | no | no | yes | HAS | Build equation from tiles into dashed empty slots |
| 3 KS3 or GCSE | Coordinate Geometry Dash | `coordinate-geometry-dash` | listed | GCSE, A-Level | 23 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | But It's Only Half the Size! | `scale-factor-scaling` | listed | GCSE, A-Level, L4 | 21 | no | yes | no | HAS | "A herd of goats plays tug of war with a tea towel" |
| 3 KS3 or GCSE | Possibly, Maybe | `possibly-maybe` | unlisted | KS3, GCSE | 20 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Proportion Blaster | `proportion-blaster` | listed | GCSE, A-Level | 11 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Trig Identity Duel | `trig-identity-duel` | listed | GCSE, A-Level | 11 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Screening Room | `screening-room` | listed | GCSE, A-Level, Core, L4 | 9 | no | no | yes | HAS | grid of person icons coloured true/false positives, drawn for each scenario |
| 3 KS3 or GCSE | The HC Factor | `hc-factor` | unlisted | GCSE | 5 | yes | yes | yes | HAS | "You're through to the next round!" |
| 3 KS3 or GCSE | Trig Worms | `trig-worms` | listed | GCSE, A-Level | 3 | yes | no | yes | HAS | "Your worm has a cannon." |
| 3 KS3 or GCSE | Component Crusher | `component-crusher` | listed | GCSE, A-Level, L4 | 2 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Expectation Station | `expectation-station` | listed | GCSE, Core, A-Level | 2 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Gradient Hunter | `gradient-hunter` | listed | GCSE, Core, A-Level | 1 | no | no | yes | HAS | student clicks two points on a canvas graph to form a chord |
| 3 KS3 or GCSE | Constructions Lab | `constructions-lab` | listed | KS3, GCSE | 0 | no | no | yes | HAS | virtual compass and ruler drawn on a canvas |
| 3 KS3 or GCSE | MaffsCards | `maffscards` | listed | KS3 | 0 | yes | yes | yes | HAS | "Marvin is having a quiet sit-down." |
| 3 KS3 or GCSE | Stat Attack | `stat-attack` | listed | GCSE, Core, L4 | 0 | no | no | no | NONE | generic feedback only |

## NONE games, tiers 1 and 2 (answer order)

| Game | Slug | Answers | What the student sees |
|---|---|---|---|
| As You Can See | `as-you-can-see` | 91 | Ordinary pictograms, bar, line and scatter charts with typed or chosen answers; humour only in start-screen newspaper gag. |
| Y So Steep? | `y-so-steep` | 60 | Typed m and c in boxes; shared plotter shows line with rise/run triangle; neutral feedback. |
| Factor Race | `factor-race` | 2,169 | Two number cards, tap the one with more factors; racing cars only in start picture. |
| Formula Plug-In | `formula-plug-in` | 645 | Formula card, values line, keypad; plain Correct! and KaTeX working |
| Fraction Snap | `fraction-equivalence` | 485 | Yes/No buttons with shrinking timer bar and streak; plain Correct!/Too slow! |
| New Shapes | `new-shapes` | 35 | Ordinary labelled shape diagrams, keypad answer, plain Correct! and working |

## Notes and caveats

- **Method.** Six read-only reviewers each re-read about 15 pages against the revised rubric, given the first audit's flags to re-check; every verdict follows from its three flags and every quote was checked against its source file by script. Reviewers judged mechanic/look from the page code and did not play the games; no game was marked UNREAD. The tier 2 NONE calls were spot-checked by hand.
- **Weak HAS calls** (the reviewers' own flags, overturn if you read them as too thin): `free-daily-pizza` (only the pizza-slice and 100-square pictures shown after a wrong answer), `like-terms-collector` (narrator lines at stage transitions; the fruit-stall setting is stage 1 only), `probability-pioneer` (coloured scale in stage 1 only), `prime-or-composite` is NONE but borderline (6/7 intro, streak dots), `higher-power` (card flip and Pairs grid), `just-pythag-it-bruv` (tap-the-hypotenuse step and one line), `simultaneous-solver` and `spot-the-error` (mechanic calls from code), `screening-room`, `gradient-hunter` and `constructions-lab` (HAS on canvas or icon-array mechanics: the first audit had them NONE or THIN). Borderline NONE: `as-you-can-see` (its only voice is the start-screen gag, which the start-picture exclusion removes), `component-crusher`, `stat-attack`, `estimation-engine`, `formula-unlocked`.
- **Not run as Jon's test.** The ruling's test is "would a student know which game they are in from a screenshot of a question"; the reviewers read code, not screenshots. A screenshot pass over the 28 NONE games and the weak HAS calls would settle them.
- **Roster levels vs pages.** `quadratic-factoriser` declares sub-levels `gcse`, `higher` and `formula` where the roster says GCSE; all are GCSE, so it stays required. Nothing else contradicts a page.
- **Shared lines.** `spot-the-muppet` and `terrible-advice` share characters and lines (Beverley Mossgrove, Gerald Fitch, Dr Venn).
- **Squared Squirrel's quote** is a literal fragment of a line the page builds at run time ("N squirrels? Pick the unit, or that's what the examiner will read.").
- **Tier 2 includes games whose levels are Year 6 plus higher ones** (Estimation Golf, Percentage Flip, Fraction Snap, Prime Sprint, Angle Ace): they serve Year 6, so SR-38 applies.
- **Known gaps from the first audit:** `unit-converter` and `formula-plug-in` are both still NONE.

## Games that need no personality (31, unjudged)

Roster levels are only A-Level, A-Level Year 2, Further, Core, L3 or L4 (judged on correctness and scaffolding; personality optional). Slugs:

`core-maths-paper1`, `core-maths-paper2a`, `core-maths-paper2b`, `core-maths-paper2c`, `tax-theft`, `growth-and-decay`, `test-the-claim`, `differentiation-duel`, `integration-duel`, `suvat`, `force-resolver`, `moments-master`, `log-laws`, `binomial-blaster`, `partial-fractions-duel`, `proof-builder`, `normal-navigator`, `dimension-checker`, `factor-theorem`, `boolean-blitz`, `truth-will-set-you-free`, `cast-away`, `d-by-dx-why`, `complex-converter`, `matrix-crunch`, `characteristic-quest`, `eigenvalue-extractor`, `eigenvector-engine`, `graph-sketcher`, `glorious-gantt`, `curling-friction`
