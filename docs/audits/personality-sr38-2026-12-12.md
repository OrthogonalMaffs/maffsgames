# Personality audit against SR-38, 12 Dec 2026

Task SR38-AUDIT (cloud lane, read-only; main eb998ee). Canon SR-38: a game whose roster levels include Year 6, KS3 or GCSE (Essentials included) has a personality: "its own lines, a situation, humour in Jon's voice". Rigour is never traded for personality, and SR-35 (phone first) still applies. No game, generator, bank, roster or canon file was changed.

## Summary

- **87 games need a personality** (roster levels include Year 6, KS3 or GCSE, plus the whole Resit Fluency Strand). **31 games need none** (list at the end, unjudged). The roster has 118 numbered rows outside Withdrawn; Regression Rumble (Withdrawn) is left out.
- **HAS 14, THIN 20, NONE 53** (14+20+53 = 87).

| Tier | Games | HAS | THIN | NONE |
|---|---|---|---|---|
| 1 Essentials | 12 | 2 | 5 | 5 |
| 2 Year 6 / kids | 17 | 3 | 2 | 12 |
| 3 KS3 or GCSE | 58 | 9 | 13 | 36 |
| **All** | **87** | **14** | **20** | **53** |

Only 2 of the 12 Essentials games have all three parts; in the Year 6 tier the weakest are the highest-played (like-terms-collector 3,643 answers, factor-race 2,169: both NONE).

## How each game was judged

Each page (`games/<slug>/index.html`) and any generator or bank its text comes from was read for its own text only, not the maths or the look. Three yes/no parts, one rubric for every game:

- **LINES**: written lines with a voice of their own (a character or narrator speaking, bespoke quips in feedback, results or intro). Neutral explanation, "Correct!", "Try again" and plain praise do not count.
- **SITUATION**: a setting, character or story the play sits in as the game's premise (a court, a shop, a squirrel). A word-problem context in one stem does not count; nor does a bare mechanic label.
- **HUMOUR**: something deliberately funny or warm: jokes, absurd names or scenarios, comic characters, wry asides.

Verdict: **HAS** = all three; **THIN** = one or two; **NONE** = none. Evidence is a verbatim line of 12 words or fewer; every quoted line was checked mechanically against its source file (all found). "generic feedback only" means no line of voice was found. The count is strict by design: a game with one quip in a transition screen is NONE or THIN, not HAS.

Order: tier (1 Essentials = the roster's Resit Fluency Strand; 2 = levels include Year 6, or `"kids": true` in `data/games.json`; 3 = every other required game), then answers played (`schools/assets/answer-counts.json`, "games") highest first.

## The table

| Tier | Game | Slug | Status | Levels (roster) | Answers | LINES | SITUATION | HUMOUR | Verdict | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 Essentials | Six Sevens, Bruv | `six-sevens-bruv` | listed | KS3, GCSE | 4,503 | no | no | no | NONE | generic feedback only |
| 1 Essentials | Free Daily Pizza | `free-daily-pizza` | listed | KS3, GCSE | 720 | no | no | no | NONE | generic feedback only |
| 1 Essentials | I Found a Mark | `i-found-a-mark` | listed | GCSE | 218 | no | yes | no | THIN | "You don't need the answer. You need the next step." |
| 1 Essentials | It's Just Base 60, Bruv | `its-just-base-60-bruv` | listed | KS3, GCSE | 133 | yes | yes | yes | HAS | "Cuckoo! The Babylonians would be proud." |
| 1 Essentials | How Many Parts? | `how-many-parts` | listed | KS3, GCSE | 93 | no | no | no | NONE | generic feedback only |
| 1 Essentials | As You Can See | `as-you-can-see` | listed | KS3, GCSE | 91 | yes | no | yes | THIN | "Source: trust me" |
| 1 Essentials | Who Ate All the Pies? | `who-ate-all-the-pies` | listed | GCSE | 69 | no | yes | no | THIN | "Pie charts, from the stall on matchday." |
| 1 Essentials | Football Pitches per Squared Squirrel | `squared-squirrel` | listed | KS3, GCSE | 63 | yes | no | yes | THIN | "football pitches per squared squirrel is football pitches" |
| 1 Essentials | Y So Steep? | `y-so-steep` | listed | GCSE | 60 | no | no | no | NONE | generic feedback only |
| 1 Essentials | It's on Sale! | `its-on-sale` | listed | GCSE | 59 | yes | yes | yes | HAS | "Quick, before the queue builds up. (There is no queue.)" |
| 1 Essentials | Venn Diagrams AGAIN? | `venn-diagrams-again` | listed | KS3, GCSE | 35 | no | no | no | NONE | generic feedback only |
| 1 Essentials | Take a Walk | `take-a-walk` | listed | KS3, GCSE | 30 | no | yes | no | THIN | "Are we walking around the outside, or covering every blade of grass?" |
| 2 Year 6 / kids | Like Terms Collector | `like-terms-collector` | listed | Year 6 | 3,643 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Factor Race | `factor-race` | listed | Year 6, KS3 | 2,169 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Some Thingies | `some-thingies` | listed | Year 6 | 1,377 | yes | yes | yes | HAS | "Someone's selling hot dogs." |
| 2 Year 6 / kids | Think of a Number | `think-of-a-number` | listed | Year 6 | 1,055 | no | yes | no | THIN | "Professor Puzzler thinks of a number and gives you clues." |
| 2 Year 6 / kids | Negative Number Line | `negative-number-line` | listed | Year 6 | 806 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Estimation Golf | `estimation-golf` | listed | Year 6, KS3, GCSE, A-Level, L4 | 799 | yes | yes | yes | HAS | "Triple Bogey Machine — Back to the maths books." |
| 2 Year 6 / kids | Four Quadrant Explorer | `four-quadrant-explorer` | listed | Year 6 | 682 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Formula Plug-In | `formula-plug-in` | listed | Year 6 | 645 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Percentage Flip | `percentage-flip` | listed | Year 6, KS3, GCSE | 490 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Fraction Snap | `fraction-equivalence` | listed | Year 6, KS3, GCSE | 485 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Sums in Disguise | `sums-in-disguise` | listed | Year 6 | 348 | yes | yes | yes | HAS | "Correct. The moustache is in tears." |
| 2 Year 6 / kids | Decimal Detective | `decimal-detective` | listed | Year 6 | 206 | no | yes | no | THIN | "Five decimal suspects. Drag them into order, smallest to largest." |
| 2 Year 6 / kids | Prime Sprint | `prime-factorisation` | listed | Year 6, KS3, GCSE | 171 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Shape Shifter | `shape-shifter` | listed | Year 6 | 101 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Probability Pioneer | `probability-pioneer` | listed | Year 6 | 92 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | Angle Ace | `angle-ace` | listed | Year 6, GCSE | 61 | no | no | no | NONE | generic feedback only |
| 2 Year 6 / kids | New Shapes | `new-shapes` | listed | Year 6 | 35 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Prime or Composite | `prime-or-composite` | listed | KS3, GCSE | 2,251 | yes | no | yes | THIN | "That's the entire game. Sort them before the timer runs out" |
| 3 KS3 or GCSE | Whose Side Are You On? | `whose-side-are-you-on` | listed | GCSE | 1,317 | yes | no | yes | THIN | "Personal space is overrated." |
| 3 KS3 or GCSE | Split It | `split-it` | listed | KS3, GCSE | 1,215 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Sequence Solver | `sequence-solver` | listed | KS3, GCSE, A-Level | 712 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Circle Theorem Spotter | `circle-theorem-spotter` | listed | GCSE | 634 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Index Laws | `index-laws` | listed | GCSE, A-Level | 575 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Correlation or Coincidence | `correlation-or-coincidence` | listed | GCSE, A-Level, Core | 548 | yes | no | yes | THIN | "Cheese builds bridges in your brain." |
| 3 KS3 or GCSE | Unit Converter | `unit-converter` | listed | GCSE, A-Level, L4 | 529 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Seven Bridges | `seven-bridges` | listed | KS3, GCSE, A-Level | 437 | no | yes | no | THIN | "Can you cross every bridge exactly once?" |
| 3 KS3 or GCSE | Trig Wars | `trig-wars` | listed | GCSE, A-Level | 437 | yes | yes | yes | HAS | "Nice arc. Wrong address." |
| 3 KS3 or GCSE | Formula Forge | `formula-forge` | listed | GCSE, A-Level, L4 | 373 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Prisoner's Dilemma | `prisoners-dilemma` | listed | KS3, GCSE, A-Level, Core | 364 | no | yes | yes | THIN | "Trust no one, take everything" |
| 3 KS3 or GCSE | Surd Simplifier | `surd-simplifier` | listed | GCSE, A-Level | 334 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Standard Form Blitz | `standard-form-blitz` | listed | GCSE, A-Level | 328 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Given That | `given-that` | listed | GCSE, A-Level, Core, L4 | 219 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Higher Power | `higher-power` | listed | KS3, GCSE, A-Level | 211 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Formula Unlocked | `formula-unlocked` | listed | GCSE, A-Level, L4 | 202 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Estimation Engine | `estimation-engine` | listed | GCSE | 198 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Graph Transformer | `graph-transformer` | listed | GCSE, A-Level | 172 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Terrible Advice | `terrible-advice` | listed | KS3, GCSE, Core | 169 | yes | yes | yes | HAS | "I have a certificate in this, you know." |
| 3 KS3 or GCSE | Linear Equation Solver | `linear-equation-solver` | listed | GCSE | 164 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Truth Buster | `truth-buster` | listed | KS3, GCSE, A-Level | 146 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Maths Court | `maths-court` | listed | KS3, GCSE, Core | 146 | yes | yes | yes | HAS | "I learned maths from a calculator" |
| 3 KS3 or GCSE | Distinctly Average | `distinctly-average` | listed | KS3, GCSE | 136 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Wrong on the Internet | `wrong-on-the-internet` | listed | KS3, GCSE, Core | 126 | yes | yes | yes | HAS | "@ActualMathsTeacher" |
| 3 KS3 or GCSE | Quadratic Factoriser | `quadratic-factoriser` | listed | GCSE | 125 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | I Dropped My Ice Cream | `i-dropped-my-ice-cream` | unlisted | GCSE, L3 | 125 | yes | yes | yes | HAS | "save your rounding energy bruv, too soon, too soon." |
| 3 KS3 or GCSE | Bearing Blitz | `bearing-blitz` | listed | GCSE | 120 | yes | yes | no | THIN | "Hull integrity compromised!" |
| 3 KS3 or GCSE | Equatle | `equatle` | listed | KS3, GCSE | 109 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Word Problem Decoder | `word-problem-decoder` | listed | KS3, GCSE | 100 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Spot the Muppet | `spot-the-muppet` | listed | KS3, GCSE, Core | 99 | yes | yes | yes | HAS | "Statistical Wellness Practitioner (Honorary Doctorate, Unaccredited)" |
| 3 KS3 or GCSE | Spot the Error | `spot-the-error` | listed | KS3, GCSE, L4 | 96 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Expected Damage | `expected-damage` | listed | KS3, GCSE, Core | 83 | yes | yes | yes | HAS | "Every single Muppet on the track has sprinted off to catch it." |
| 3 KS3 or GCSE | Fermi Lab | `fermi-lab` | listed | KS3, GCSE, A-Level, L4, Core | 79 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | It's a SINE!! / No it's not | `its-a-sine` | listed | GCSE, L3, L4 | 75 | no | no | yes | THIN | "No it's not" |
| 3 KS3 or GCSE | Simultaneous Solver | `simultaneous-solver` | listed | GCSE, A-Level | 59 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Just Pythag It, Bruv | `just-pythag-it-bruv` | listed | KS3 | 57 | no | no | yes | THIN | "Spotted it?" |
| 3 KS3 or GCSE | Modular Battle | `modular-battle` | listed | GCSE | 53 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | 52-dle | `52dle` | listed | KS3, GCSE | 44 | yes | no | yes | THIN | "The answer to life, the universe, and everything." |
| 3 KS3 or GCSE | Better Value | `better-value` | listed | GCSE, Core | 40 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Probability Paradox | `probability-paradox` | listed | GCSE, Core | 39 | yes | no | no | THIN | "Your intuition is wrong. Let the simulation prove it." |
| 3 KS3 or GCSE | Chart Interrogator | `chart-interrogator` | listed | GCSE, A-Level, Core, L4 | 35 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | 3-gon Line-up | `3-gon-line-up` | listed | GCSE | 33 | yes | yes | yes | HAS | "Our witness was also certain last week, about a hexagon." |
| 3 KS3 or GCSE | Equation Builder | `equation-builder` | listed | KS3, GCSE, L4 | 23 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Coordinate Geometry Dash | `coordinate-geometry-dash` | listed | GCSE, A-Level | 23 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | But It's Only Half the Size! | `scale-factor-scaling` | listed | GCSE, A-Level, L4 | 21 | no | no | yes | THIN | "for a horse with a sweet tooth" |
| 3 KS3 or GCSE | Possibly, Maybe | `possibly-maybe` | unlisted | KS3, GCSE | 20 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Proportion Blaster | `proportion-blaster` | listed | GCSE, A-Level | 11 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Trig Identity Duel | `trig-identity-duel` | listed | GCSE, A-Level | 11 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Screening Room | `screening-room` | listed | GCSE, A-Level, Core, L4 | 9 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | The HC Factor | `hc-factor` | unlisted | GCSE | 5 | no | yes | no | THIN | "You're through to the next round!" |
| 3 KS3 or GCSE | Trig Worms | `trig-worms` | listed | GCSE, A-Level | 3 | no | yes | no | THIN | "Your worm has a cannon." |
| 3 KS3 or GCSE | Component Crusher | `component-crusher` | listed | GCSE, A-Level, L4 | 2 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Expectation Station | `expectation-station` | listed | GCSE, Core, A-Level | 2 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Gradient Hunter | `gradient-hunter` | listed | GCSE, Core, A-Level | 1 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | Constructions Lab | `constructions-lab` | listed | KS3, GCSE | 0 | no | no | no | NONE | generic feedback only |
| 3 KS3 or GCSE | MaffsCards | `maffscards` | listed | KS3 | 0 | yes | yes | yes | HAS | "Marvin is having a quiet sit-down." |
| 3 KS3 or GCSE | Stat Attack | `stat-attack` | listed | GCSE, Core, L4 | 0 | no | no | no | NONE | generic feedback only |

## What the THIN and NONE games lack (tiers 1 and 2)

| Game | Verdict | Missing |
|---|---|---|
| `six-sevens-bruv` | NONE | all three; only the title has attitude |
| `free-daily-pizza` | NONE | all three; pizza is only the picture used for fractions |
| `i-found-a-mark` | THIN | own lines and humour; sofa and coin conceit only |
| `how-many-parts` | NONE | all three; chocolate bar is a model, not a world |
| `as-you-can-see` | THIN | situation; feedback lines are neutral |
| `who-ate-all-the-pies` | THIN | own lines and humour |
| `squared-squirrel` | THIN | situation (squirrels removed from questions); lines limited to the no-unit message |
| `y-so-steep` | NONE | all three; mountain road is only the start picture |
| `venn-diagrams-again` | NONE | all three; title groan only |
| `take-a-walk` | THIN | own lines and humour; feedback is neutral explanation |
| `like-terms-collector` | NONE | all three; fruit stall is stage 1 only |
| `factor-race` | NONE | all three; racing is only the start picture |
| `think-of-a-number` | THIN | character only introduces; feedback is neutral working, no voice or humour |
| `negative-number-line` | NONE | all three |
| `four-quadrant-explorer` | NONE | all three |
| `formula-plug-in` | NONE | all three |
| `percentage-flip` | NONE | all three |
| `fraction-equivalence` | NONE | all three |
| `decimal-detective` | THIN | detective theme is labels only; feedback lines have no voice or jokes |
| `prime-factorisation` | NONE | all three (one 'No more training wheels!' transition only) |
| `shape-shifter` | NONE | all three |
| `probability-pioneer` | NONE | all three |
| `angle-ace` | NONE | all three |
| `new-shapes` | NONE | all three |

## Notes and caveats

- **Method.** Six reviewers each read about 15 pages against the rubric above; the three-part flags, verdicts and quotes were then checked by script (every verdict follows from its flags; every quote is found verbatim in its file). Tier 1 and 2 results were spot-checked by hand (Free Daily Pizza, Six Sevens, Factor Race, Like Terms Collector carry no voice beyond their titles). Unrechecked: the tier 3 NONE calls rest on the reviewers' reading.
- **Borderline calls** (reviewers' own flags): `squared-squirrel` has no situation because the squirrels were removed from the questions (#512) and survive in the title and start art; `how-many-parts` counts its chocolate bar as a representation, not a world; `as-you-can-see` has lines and humour in its start-picture gags but neutral feedback; `prime-factorisation` has one "No more training wheels!" transition and is NONE; `whose-side-are-you-on`, `seven-bridges`, `prisoners-dilemma`, `52dle`, `its-a-sine`, `just-pythag-it-bruv` and `scale-factor-scaling` were read strictly. A looser reading would move some NONE to THIN; none of the Essentials or Year 6 NONEs is close to a HAS.
- **Skimmed.** `expectation-station` (178 KB page) was read for voice only, not in full; its NONE is a finding that no voice was found.
- **Roster levels vs pages.** One note, nothing contradictory: `quadratic-factoriser` declares sub-levels `gcse`, `higher` and `formula` where the roster says GCSE; all are GCSE, so it stays required. No game was unread. (STOP IF thresholds: more than 5 mismatches, more than 10 unread: neither reached.)
- **Shared lines.** `spot-the-muppet` and `terrible-advice` share characters and lines (Beverley Mossgrove, Gerald Fitch, Dr Venn), so their HAS is one writer's work, not two.
- **Tier 2 includes levels Year 6 plus higher ones** (Estimation Golf, Percentage Flip, Fraction Snap, Prime Sprint, Angle Ace): they serve Year 6, so SR-38 applies.
- **Known gaps confirmed:** `unit-converter` and `formula-plug-in` are both NONE.

## Games that need no personality (31, unjudged)

Roster levels are only A-Level, A-Level Year 2, Further, Core, L3 or L4. Slugs:

`core-maths-paper1`, `core-maths-paper2a`, `core-maths-paper2b`, `core-maths-paper2c`, `tax-theft`, `growth-and-decay`, `test-the-claim`, `differentiation-duel`, `integration-duel`, `suvat`, `force-resolver`, `moments-master`, `log-laws`, `binomial-blaster`, `partial-fractions-duel`, `proof-builder`, `normal-navigator`, `dimension-checker`, `factor-theorem`, `boolean-blitz`, `truth-will-set-you-free`, `cast-away`, `d-by-dx-why`, `complex-converter`, `matrix-crunch`, `characteristic-quest`, `eigenvalue-extractor`, `eigenvector-engine`, `graph-sketcher`, `glorious-gantt`, `curling-friction`
