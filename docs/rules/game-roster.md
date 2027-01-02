# MaffsGames — Complete Game Roster

Long descriptions and the dated listing bullets live in `docs/history/game-notes.md`, by slug (RULES-MOVE, 2 Jan 2027). A description here that ends in … is cut: the whole text is there. A description is at most 200 characters, its question count kept.

**Look sign-off** (LOOK-STAGE, Jon, 2 Nov 2026): append `Look signed off by Jon, YYYY-MM-DD.`
to the game's Description after Jon approves its look. Existing listed games except Who Ate All the Pies?
record `Look signed off by Jon, pre-2 Nov, grandfathered.` under Jon's retrospective approval.
`scripts/check-look-signoff.py` checks every listed section.

**Calculator** (last column, canon §4.4): `required`, `scientific`, `not allowed`, `optional`, `untagged` or `by stage`
(a staged game whose stages differ; its page declares each stage's value, canon §4.4). A game's
tag shows as the shared `.calc-badge` (`schools/assets/theme.css`) on its start screen; `untagged`
shows nothing. Every game is `untagged` until it is tagged in its own PR. A `required` or `scientific` game also loads the
shared on-screen calculator (`scientific`: with its scientific keys) (`schools/assets/calculator.js`); `scripts/check-calculator.py` keeps the two in step.

**Question counts** (DOCS-SMALL, Jon, 8 Oct 2026): a game that generates its questions each session says "N per
session, generated"; a game with a fixed bank gives its bank size. A count that says neither is read as a bank.

## KS3 Games (38)
| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| 1 | Sequence Solver | `sequence-solver` | KS3, GCSE, A-Level | Algebra | Tiered rebuild. KS3 (50q), GCSE (45q), A-Level (59q) — nth term, geometric, sigma, recurrence Look signed off by Jon, pre-2 Nov, grandfathered. | optional |
| 2 | Estimation Golf | `estimation-golf` | Year 6, KS3, GCSE, A-Level, L4 | Number, Statistics | Proximity scoring — accuracy determines ball distance. 9-hole par-based rounds. 40 questions each at Starter, Foundation and GCSE, 9 each at A-Level and Level 4; a reason after every swing… Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 4 | Factor Race | `factor-race` | Year 6, KS3 | Number | Two-card comparison — tap the one with more factors Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 5 | Prime Sprint | `prime-factorisation` | Year 6, KS3, GCSE | Number | Multiply-up from 1 to build prime factorisation. 3 lives, product hidden after Q3 Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 6 | Prime or Composite | `prime-or-composite` | KS3, GCSE | Number | Rapid number classification. Two levels (contract PRIME-OR-COMPOSITE-FOUNDATION, 17 Dec 2026): Foundation (key `ks3`, the default) is every whole number from 2 to 100, 40 dealt a game… Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 7 | Percentage Flip | `percentage-flip` | Year 6, KS3, GCSE | Number | Card flip, guess the percentage Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 8 | Fraction Snap | `fraction-equivalence` | Year 6, KS3, GCSE | Number | Equivalent fraction yes/no speed game, plus 34 GCSE decimal and percentage pairs (practice) Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 9 | Equatle | `equatle` | KS3, GCSE | Number, Reasoning | Wordle-style equation guessing Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 10 | 52-dle | `52dle` | KS3, GCSE | Number, Reasoning | Number sense by deduction (rebuilt 20 Nov 2026, contract 52DLE-REBUILD): find a hidden number clue by clue (odd or even, prime, square, times tables, digit sum, last digit, between two numbers… Look signed off by Jon, pre-2 Nov, grandfathered. Note: that sign-off is the old dark page's; the rebuild's light look waits for Jon. | untagged |
| 11 | Constructions Lab | `constructions-lab` | KS3, GCSE | Geometry | Virtual compass and ruler. 10 tasks: bisectors, loci, 60 angles Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 12 | Split It | `split-it` | KS3, GCSE | Number | Six-mode ratio practice: simplify, equivalent, divide, fractions, scale, unitary. Procedural generation Look signed off by Jon, pre-2 Nov, grandfathered. | optional |
| 13 | Word Problem Decoder | `word-problem-decoder` | KS3, GCSE | All Topics | Word Problem suite 1/3. Identify the maths topic. 110 questions (v2 bank) Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 14 | Equation Builder | `equation-builder` | KS3, GCSE, L4 | Algebra | Word Problem suite 2/3. Slot-and-tile equation building. 120 questions (v2 bank) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 15 | Spot the Error | `spot-the-error` | KS3, GCSE, L4 | All Topics | Word Problem suite 3/3. Two-stage error analysis. 125 questions (v2 bank) Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 16 | Gradient Hunter | `gradient-hunter` | GCSE, Core, A-Level | Applied, Statistics | Canvas graphs, click-to-find-gradient. 45 questions. Core Maths S3.11 Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 17 | Truth Buster | `truth-buster` | KS3, GCSE, A-Level | Algebra, Number, Geometry, Statistics | Always true or not? 60 questions across 3 tiers with Learn More links. Four picks (contract TRUTH-BUSTER-LEVELS, 17 Dec 2026): Foundation (KS3 and GCSE, tier 1), A-Level… Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 18 | Spot the Muppet | `spot-the-muppet` | KS3, GCSE, Core | Number, Algebra, Statistics | Light theme. Comedy characters give wrong advice. 50 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 19 | Terrible Advice | `terrible-advice` | KS3, GCSE, Core | Number, Algebra, Statistics | Light theme. Financial advisors, nearly all wrong. 120 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 20 | Wrong on the Internet | `wrong-on-the-internet` | KS3, GCSE, Core | Number, Algebra, Statistics | Numblr social media posts. Two-stage. 45 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 21 | Maths Court | `maths-court` | KS3, GCSE, Core | Algebra, Number, Statistics, Geometry | Dark courtroom. Three arguments, gavel animation. 45 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 22 | Expected Damage | `expected-damage` | KS3, GCSE, Core | Statistics | Calculator trolley. Expected value with escape events. 120 questions Look signed off by Jon, pre-2 Nov, grandfathered. | optional |
| 23 | Negative Number Line | `negative-number-line` | Year 6 | Number | Place/order/calculate on -10 to 10 number line. 45 questions; a wrong answer in Order Them and Calculate hides the spent controls so Next fits a phone (contract NNL-PHONE-NEXT, 9 Dec 2026) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 24 | Think of a Number | `think-of-a-number` | Year 6 | Algebra | "I think of a number" puzzles. Undo working. 50 questions Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 25 | Formula Plug-In | `formula-plug-in` | Year 6 | Algebra | Substitute values into formulae. KaTeX. 50 questions Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 26 | Decimal Detective | `decimal-detective` | Year 6, KS3 | Number | Order/round/place decimals. 45 questions Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 27 | Four Quadrant Explorer | `four-quadrant-explorer` | Year 6 | Geometry | Canvas 4-quadrant coordinate grid. 45 questions Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 28 | Like Terms Collector | `like-terms-collector` | Year 6, KS3 | Algebra | Light theme. Fruit-to-letters-to-full simplification. 45 questions. Stage 1-2 typed answers marked as exact whole numbers by `MaffsAnswer` (canon §7.1.3)… Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 29 | Probability Pioneer | `probability-pioneer` | Year 6, KS3 | Statistics | Scale-to-calculate-to-true/false. 45 questions Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 30 | Shape Shifter | `shape-shifter` | Year 6, KS3 | Geometry | 4 selectable modes (Translation, Reflection, Rotation, Random Mix), 10 questions each Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 31 | New Shapes | `new-shapes` | Year 6, KS3 | Geometry | Parallelogram/trapezium/prism. CSS diagrams. 120 questions Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 32 | Higher Power | `higher-power` | KS3, GCSE, A-Level | Number, Algebra | Mathematical constants Higher or Lower + Pairs matching Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 33 | Prisoner's Dilemma | `prisoners-dilemma` | KS3, GCSE, A-Level, Core | Statistics, Applied, Reasoning | Iterated prisoner's dilemma against computer opponents. Game theory Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 34 | Seven Bridges | `seven-bridges` | KS3, GCSE, A-Level | Geometry, Reasoning | Euler's bridge puzzle. Trace paths, spot impossible graphs, discover the rule Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 35 | Distinctly Average | `distinctly-average` | KS3, GCSE | Statistics | Mean, median, mode and range on ungrouped data. KS3 whole-number sets with a stepped median scaffold; GCSE adds frequency tables, missing-value and set-comparison questions Look signed off by Jon, pre-2 Nov, grandfathered. | optional |
| 98 | Just Pythag It, Bruv | `just-pythag-it-bruv` | KS3 | Geometry | Pythagoras' theorem, in the Essentials section (listed 8 Oct 2026 on Jon's approval). One level (key `ks3`, shown as "Foundation", SR-11), 20 per session, generated… Look signed off by Jon, pre-2 Nov, grandfathered. | required |
| 113 | Sums in Disguise | `sums-in-disguise` | Year 6 | Number | Adding within 100 with a known fact (4 + 2 = 6, so 44 + 2 = 46): 5 stages, 226 questions; two looks (#kids). A fixed bank (contract SUMS-IN-DISGUISE, 18 Nov 2026): 1 The Moustache (ones… Look signed off by Jon, 2026-11-24. | not allowed |
| 114 | MaffsCards | `maffscards` | KS3 | Number | A compare-and-win number card game against Marvin, the computer: the printed MaffsCards deck online (contract MAFFSCARDS-GAME, 20 Nov 2026). Each card is a number with six values… (48 cards) Look signed off by Jon, 2026-11-24. | untagged |
| 115 | Some Thingies | `some-thingies` | Year 6 | Number | Multiplication as equal groups, repeated addition, arrays and facts: 4 stages × 2 modes, 369 questions; two looks (#kids). A fixed bank (contract SOME-THINGIES, 21 Nov 2026… Look signed off by Jon, 2026-11-24. | not allowed |

## GCSE Games (32)
| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| 36 | Index Laws | `index-laws` | GCSE, A-Level | Algebra | 6 index rules, 45 questions, KaTeX rendered Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 37 | Quadratic Factoriser | `quadratic-factoriser` | GCSE | Algebra | Three levels: GCSE (a=1) factorising, GCSE Higher (a>1) with a fading AC-method tutorial, and the quadratic formula. Enumerated pools, SymPy-verified (`scripts/verify-quadratic-factoriser.py`) Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 38 | Trig Wars | `trig-wars` | GCSE, A-Level | Geometry | Artillery projectile game — set angle + power Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 39 | Trig Worms | `trig-worms` | GCSE, A-Level | Geometry | Cannon aiming using SOH CAH TOA Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 40 | Modular Battle | `modular-battle` | GCSE | Number | 90-second remainder drill with dot grid visuals Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 41 | Surd Simplifier | `surd-simplifier` | GCSE, A-Level | Number, Algebra | 50+50 questions. Simplify surds, rationalise denominators Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 42 | Proportion Blaster | `proportion-blaster` | GCSE, A-Level | Number, Algebra | 58+55 questions. Direct/inverse proportion, ratio sharing. A topic choice at both levels (contract PROPORTION-TOPIC, 4 Dec 2026): Proportion (42 GCSE, 43 A-Level questions) or Mix… Look signed off by Jon, pre-2 Nov, grandfathered. | optional |
| 43 | Trig Identity Duel | `trig-identity-duel` | GCSE, A-Level | Geometry | 50+49 questions. Exact values, sine/cosine rules Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 44 | Standard Form Blitz | `standard-form-blitz` | GCSE, A-Level | Number | 50+50 questions. Convert, multiply, divide Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 45 | Simultaneous Solver | `simultaneous-solver` | GCSE, A-Level | Algebra | Elimination, staged (Jon, 6 Oct 2026). Foundation (key `gcse`, shown as "Foundation"), four stages, each a mode with its own leaderboard (`foundation-s1`..`-s4`): 1 scale… (10 problems) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 46 | Circle Theorem Spotter | `circle-theorem-spotter` | GCSE | Geometry | 55 questions. All 7 circle theorems Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 47 | Probability Paradox | `probability-paradox` | GCSE, Core | Statistics | Three modes: Paradox Predictor, Conditional Calculator, Fallacy Spotter, which also asks 22 averages items (outlier, total, groups; 4 of its 12 a round) Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 48 | Angle Ace | `angle-ace` | Year 6, GCSE | Geometry | Two-phase: find the angle then name the geometric reason. Year 6 bank: 40q Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 49 | Coordinate Geometry Dash | `coordinate-geometry-dash` | GCSE, A-Level | Geometry | Interactive canvas with plotted points, lines, circles Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 50 | Graph Transformer | `graph-transformer` | GCSE, A-Level | Algebra, Geometry | Apply translations, reflections, stretches to match target curve Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 51 | Formula Unlocked | `formula-unlocked` | GCSE, A-Level, L4 | Algebra | Make the subject — four stages with hint system Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 52 | Bearing Blitz | `bearing-blitz` | GCSE | Geometry | Submarine game — set bearing by eye, fire at targets Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 53 | But It's Only Half the Size! | `scale-factor-scaling` | GCSE, A-Level, L4 | Geometry, Number | Length/area/volume scaling: k, k squared, k cubed Look signed off by Jon, pre-2 Nov, grandfathered. | required |
| 54 | Unit Converter | `unit-converter` | GCSE, A-Level, L4 | Number | Length, area, volume unit conversions Look signed off by Jon, pre-2 Nov, grandfathered. | required |
| 55 | Formula Forge | `formula-forge` | GCSE, A-Level, L4 | Algebra | Rearrange formulae — four progressive stages Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 56 | Correlation or Coincidence | `correlation-or-coincidence` | GCSE, A-Level, Core | Statistics | Correlation and causation: one causes the other, something else causes both, or coincidence (42 items, rebuilt 4 Oct 2026) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 57 | Chart Interrogator | `chart-interrogator` | GCSE, A-Level, Core, L4 | Statistics | Two-phase diagram reading + structured comparison. 40 scenarios. Readings marked to a scale band capped below the nearest named wrong answer (canon §7.1.2), stem and leaf exactly… Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 58 | Component Crusher | `component-crusher` | GCSE, A-Level, L4 | Algebra, Mechanics | Vectors: column notation, i/j/k, magnitude, scalar product, angles, 3D at L4. 120 scenarios Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 59 | Expectation Station | `expectation-station` | GCSE, Core, A-Level | Statistics | 3-stage: table-to-calculate E(X)-to-interpret. 120 questions (40 per level); Stage 1 states a relation, so every table has one completion. Core Maths S3.9 Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 60 | Better Value | `better-value` | GCSE, Core | Number, Applied | Cost-benefit comparison. GCSE 40, Core 50 questions. Core Maths S3.10 Look signed off by Jon, pre-2 Nov, grandfathered. | required |
| 61 | Given That | `given-that` | GCSE, A-Level, Core, L4 | Statistics | Conditional probability with two-way tables, Venn diagrams, frequency trees, plus 24 Core expected-frequency asks (practice) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 62 | Screening Room | `screening-room` | GCSE, A-Level, Core, L4 | Statistics | False positives and base-rate effect with visual icon arrays Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 3 | Estimation Engine | `estimation-engine` | GCSE | Number | Estimate by rounding to 1 s.f. GCSE N14, rebuilt 5 Oct 2026 under SR-12: 45 questions in six groups (whole numbers, division, decimals under 1, three or four numbers, squares and roots… Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 63 | Linear Equation Solver | `linear-equation-solver` | GCSE | Algebra | Solve one- and two-step equations by choosing the inverse operation at each step. 141 questions across 10 shapes: unknown either side, brackets, negative and fractional Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 109 | Whose Side Are You On? | `whose-side-are-you-on` | GCSE | Geometry | Labelling a right-angled triangle's sides from the marked angle, the step before SOHCAHTOA, in four stages (stage 5, calculating, is a later contract): tap the side; build the fraction; name it sin… Look signed off by Jon, 2026-11-11. | untagged |
| 111 | It's a SINE!! / No it's not | `its-a-sine` | GCSE, L3, L4 | Geometry | The sine and cosine rules, GCSE Higher, Level 3 and Level 4: 3 stages, 120 questions (40 per level), a fixed bank (contract SINE-NOT-SINE, 17 Nov 2026; Level 3 replaced by ITS-A-SINE-POLISH… Look signed off by Jon, 2026-11-17. | by stage |
| 118 | 3-gon Line-up | `3-gon-line-up` | GCSE | Geometry | Congruent triangles as a police line-up: find the matching pair on squared paper (turned or reflected), then from marks not drawn accurately (SSS, SAS, ASA, RHS)… (48 questions) Look signed off by Jon, 2026-12-10. Listed 10 Dec 2026 (contract THREE-GON-LIST). | not allowed |

## Core Maths Games (8)
| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| 64 | Core Maths Paper 1 Practice | `core-maths-paper1` | Core | Statistics, Applied | 36 exam-style MC questions. S3.1 Analysis of Data + S3.2 Personal Finance. SVG histograms, box plot, stem-and-leaf Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 65 | Core Maths Paper 2A Practice | `core-maths-paper2a` | Core | Statistics | 36 exam-style MC questions. S3.4 Critical Analysis, S3.5 Normal Distribution, S3.6 Confidence Intervals, S3.7 Correlation & Regression Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 66 | Core Maths Paper 2B Practice | `core-maths-paper2b` | Core | Statistics, Applied | 36 exam-style MC questions. S3.4 Critical Analysis, S3.9 Expectation and Probability, S3.10 Cost-Benefit and Risk Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 67 | Core Maths Paper 2C Practice | `core-maths-paper2c` | Core | Statistics, Applied | 36 exam-style MC questions. S3.4 Critical Analysis, S3.11 Graphical Methods, S3.12 Rates of Change, S3.13 Exponential Functions Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 68 | Tax Theft | `tax-theft` | Core | Applied | Guided payslip calculator. Income tax, NI, take-home pay. AQA 1350 S3.2 Look signed off by Jon, pre-2 Nov, grandfathered. | required |
| 69 | Stat Attack | `stat-attack` | GCSE, Core, L4 | Statistics | Grouped frequency tables: modal class, median class and mean, with SD at Core and Level 4 (GCSE stops at the mean, with midpoint and fx steps first). 120 scenarios, 40 a level (GCSE, Core, Level 4) Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 70 | Growth and Decay | `growth-and-decay` | Core, A-Level, L4 | Statistics, Applied | Exponential modelling. 120 scenarios Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 73 | Test the Claim | `test-the-claim` | A-Level, L4 | Statistics | Six-step hypothesis testing: Binomial, Poisson, Normal, Correlation. 48 questions Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |

## A-Level Games (17)
| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| 74 | Differentiation Duel | `differentiation-duel` | A-Level, L4 | Calculus | 45+53 questions, plus 24 A-Level kinematics (practice round) Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 75 | Integration Duel | `integration-duel` | A-Level, L4 | Calculus | 45+45 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 76 | SUVAT Selector | `suvat` | A-Level, L4 | Mechanics | Three-phase. A-Level (50q) + L4 (8q), plus 24 "Does SUVAT apply?" (A-Level practice) Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 78 | Force Resolver | `force-resolver` | A-Level, L4 | Mechanics | 52+40 questions Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 79 | Moments Master | `moments-master` | A-Level, L4 | Mechanics | 50+40 questions Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 80 | Log Laws | `log-laws` | A-Level, L3, L4 | Algebra | 45 questions across 7 categories. Solve mode — apply the laws: 501 equations solved step by step in six stages (aˣ = b; a^{kx} and a^{x+k}; base e and capacitor discharge; quotient law… Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 81 | Binomial Blaster | `binomial-blaster` | A-Level, A-Level Year 2 | Algebra, Statistics | 50+50 questions Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 82 | Partial Fractions Duel | `partial-fractions-duel` | A-Level, L4 | Algebra | 50 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 83 | Proof Builder | `proof-builder` | A-Level, Further | Reasoning | Three modes Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 84 | Normal Navigator | `normal-navigator` | A-Level, L4, Core | Statistics | 47 questions (one bank shared by all three levels; read from the live bank 1 Oct 2026), plus 22 A-Level hypothesis tests (practice) Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 85 | Fermi Lab | `fermi-lab` | Core, KS3, GCSE, A-Level, L4 | Statistics, Reasoning | Chain estimation. 100 questions (50 original + 50 Core tier), with Core follow-ups (direction and exam explanation) in place of the old stored eval fields. Core tier: everyday social contexts… Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 86 | Dimension Checker | `dimension-checker` | L4 | Mechanics | Dimensional analysis Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 88 | Factor Theorem | `factor-theorem` | A-Level | Algebra | Learn + Practice resource. 4 examples, 40 practice, 10 test. Exam vocab tooltips Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 89 | Boolean Blitz | `boolean-blitz` | L4 | Algebra, Applied | Simplify Boolean algebra expressions using logic laws. Full step-by-step walkthroughs. A run is 10, 20 or all 42 questions, chosen on the start screen, each with its own leaderboard (`q10`, `q20`… Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 90 | The Truth Will Set You Free | `truth-will-set-you-free` | L4 | Algebra, Applied | Build truth tables from engineering scenarios and match Boolean expressions. 32 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 110 | CAST Away | `cast-away` | L3, A-Level | Algebra, Geometry | Solving sin x = k, cos x = k and tan x = k for 0° ≤ x < 360° and 0° ≤ x ≤ 360°, with the CAST diagram and the graph side by side on every question… (70 questions) Look signed off by Jon, 2026-11-10. | by stage |
| 117 | d by dx? Why? | `d-by-dx-why` | L3, A-Level | Calculus | Differentiation and integration for Level 3 (EAL 004C). Stages 1-5 differentiate: power terms, roots and fractions rewritten as powers, sin and cos, e and ln, sums of terms… (108 questions) Look signed off by Jon, 2026-12-10. Listed under A-Level, 10 Dec 2026 (contract LIST-TWO-DEC; Jon, 10 Dec 2026: a Level 3 section may follow). | not allowed |

## Further Maths Games (5)
| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| 91 | Complex Converter | `complex-converter` | Further, L4 | Algebra | Three modes Look signed off by Jon, pre-2 Nov, grandfathered. | scientific |
| 92 | Matrix Crunch | `matrix-crunch` | Further, L4 | Algebra | 3-stage progression, 40 questions a level Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 93 | Characteristic Quest | `characteristic-quest` | Further, L4 | Algebra | Eigenvectors trilogy part 1, 40 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 94 | Eigenvalue Extractor | `eigenvalue-extractor` | Further, L4 | Algebra | Eigenvectors trilogy part 2, 40 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 95 | Eigenvector Engine | `eigenvector-engine` | Further, L4 | Algebra | Eigenvectors trilogy part 3, 40 questions Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |

## Resit Fluency Strand (15)
Adult register, as every game now is (canon §7.5, Jon's ruling 2 Oct 2026, which grew from this strand's ruling of 30 Sep 2026); palette from the levels below. Listed on the portal under the levels shown, and on `/op/`.

| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| 96 | Six Sevens, Bruv | `six-sevens-bruv` | KS3, GCSE | Number | Times-tables recall, 1 to 12. Typed answers, no multiple choice. 78 facts (commutative pairs are one fact), lit gold on a 12×12 grid kept per student on the device… (5 questions) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 97 | Free Daily Pizza | `free-daily-pizza` | KS3, GCSE | Number | Fraction, decimal and percentage equivalence. Four stages, all generated from parameters: benchmarks (90), wider set and simplifying (206), fraction or percentage of an amount (138)… (2 questions) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 99 | How Many Parts? | `how-many-parts` | KS3, GCSE | Number | The four operations with fractions, on one premise: the denominator says how many parts, and only parts of the same size can be added or taken away. All generated from parameters… (10 questions) Look signed off by Jon, pre-2 Nov, grandfathered. | not allowed |
| 100 | Take a Walk | `take-a-walk` | KS3, GCSE | Geometry | Perimeter and area on sports pitches: "Are we walking around the outside, or are we covering every blade of grass?" Every shape drawn to scale on a grid, its lengths labelled… (10 questions) Look signed off by Jon, pre-2 Nov, grandfathered. | by stage |
| 101 | Football Pitches per Squared Squirrel | `squared-squirrel` | KS3, GCSE | Number, Applied | Compound measures on one idea: the units tell you what to do; per means divide. One level of content (keys `ks3`, `gcse`, no picker); five stages, picked one at a time… (10 questions) Look signed off by Jon, pre-2 Nov, grandfathered. | by stage |
| 116 | It's Just Base 60, Bruv | `its-just-base-60-bruv` | KS3, GCSE | Number, Applied | Time: hours and minutes, the 12- and 24-hour clocks, durations, decimal hours. Four stages × 48 (192 questions), every wrong option a named error with its own line. One level of content (keys ks3… Look signed off by Jon, 2026-11-26. | not allowed |

| 102 | I Found a Mark | `i-found-a-mark` | GCSE | Number, Algebra, Geometry | Method marks, never the answer: each exam-style question is broken into the steps a marker credits, and the student taps the calculations they could write down… (5 per session) Look signed off by Jon, pre-2 Nov, grandfathered. | untagged |
| 105 | Who Ate All the Pies? | `who-ate-all-the-pies` | GCSE | Statistics | Pie charts on matchday pie sales, in five stages on the pie-charts bank (`schools/assets/pie-chart-generator.js`, the same file the 6 P's bank is generated from)… (10 questions) Look signed off by Jon, 2026-11-03. | optional |
| 104 | Y So Steep? | `y-so-steep` | GCSE | Algebra | The equation of a straight line in six stages, Foundation then Higher: read m and c from y = mx + c, spot them on a grid, rearrange (fractions: one box that splits with /… (6 questions) Look signed off by Jon, 2026-12-06. | not allowed |
| 119 | Venn Diagrams AGAIN? | `venn-diagrams-again` | KS3, GCSE | Number | HCF and LCM by prime-factor Venn diagrams in seven stages (rebuilt 2 Dec 2026, contract VENN-DIAGRAMS-AGAIN-REBUILD): 1 fill the Venn from each number's index form… (336 questions) Look signed off by Jon, 2026-12-02. | by stage |
| 107 | As You Can See | `as-you-can-see` | KS3, GCSE | Statistics | Reading charts in five stages on the reading-charts bank (`schools/assets/reading-charts-generator.js`, 60 questions, fixed seed, every chart generated as data and drawn in SVG): pictograms… Look signed off by Jon, 2026-12-02. | not allowed |
| 106 | It's on Sale! | `its-on-sale` | GCSE | Number | Percentages with money in five stages, on the percentages-money bank: percentage of an amount, increase and decrease, percentage change, reverse percentages… (10 questions) Look signed off by Jon, 2026-12-10. | by stage |
| 103 | The Bracket Factor | `bracket-factor` | GCSE | Algebra | Expanding and factorising in six rounds, easiest first: single brackets, minus signs and x outside, factorising fully, double brackets, the sign grid (the signs of the brackets… (6 questions) Look signed off by Jon, 2026-12-20. Listed 20 Dec 2026 (contract BRACKET-LIST). | not allowed |
| 121 | Maffs It, Then Plot It, Bruv | `maffs-it-then-plot-it-bruv` | KS3, GCSE | Algebra | Tables of values and graphs in four stages, from a generator with a fixed seed (`schools/assets/plot-it-gen.js`, every value computed): 1 straight lines, 2 quadratics (Foundation)… (6 questions) Look signed off by Jon, 2026-12-27. Listed 27 Dec 2026 (contract PLOT-IT-LIST). | not allowed |
| 123 | RTFQ: Read The Full Question | `rtfq` | KS3, GCSE | Number | Reading the question, in four stages of 48 items (192), from a generator with a fixed seed (`schools/assets/rtfq-gen.js`): 1 tap the words that change the answer, then type it… Look signed off by Jon, 2026-12-30. Listed 31 Dec 2026 (contract RTFQ-LIST). | by stage |

## Unlisted (9)
Live at their URLs, and off the portal, `/resit/`, the sitemap, the spec map and the leaderboard hub (`NOT_ON_HUB` in `scripts/check-leaderboard-coverage.js`). Each is a numbered row so every roster parser reads it: the theme check, tier 1's level loads and the bank tools. On relisting a row moves back to the section it came from.

| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| 71 | Graph Sketcher | `graph-sketcher` | Core, A-Level, L4 | Statistics, Applied | Table completion, curve drawing, graph interpretation. 45 scenarios Look signed off by Jon, pre-2 Nov, grandfathered. Note: unlisted 15 Nov 2026 by Jon, redesign: todo GRAPH-SKETCHER-REDESIGN. | untagged |
| 72 | Glorious Gantt Game | `glorious-gantt` | Core, L4 | Applied | CPA: forward/backward pass, critical path, floats, Gantt charts. 15 scenarios | untagged |
| 77 | Curling Friction | `curling-friction` | A-Level, L4 | Mechanics | 57+20 questions Look signed off by Jon, pre-2 Nov, grandfathered. Note: unlisted 4 Dec 2026 by Jon, rebuild later in 2026-27: todo CURLING-FRICTION-REBUILD. | untagged |
| 108 | Possibly, Maybe | `possibly-maybe` | KS3, GCSE | Statistics | Foundation probability in five stages on the probability bank (`schools/assets/probability-generator.js`, at least 40 questions a stage, every answer computed… | not allowed |
| 112 | I Dropped My Ice Cream | `i-dropped-my-ice-cream` | GCSE, L3 | Geometry | Circles, cones and solids, forwards from what is given: 8 stages at GCSE (96 questions) and 4 at Level 3 (48), a fixed bank (contract I-DROPPED-MY-ICE-CREAM, 18 Nov 2026): 1 circumference to radius… | scientific |
| 120 | Lend Me a Fiver? | `lend-me-a-fiver` | Reception, Year 1, Year 2 | Number | Number bonds on a rekenrek (two rows of ten beads), read aloud: the Rekencorn says each question on an on-device voice only… (343 items) | not allowed |
| 122 | But They've Got a Bigger Bit! | `bigger-bit` | GCSE | Algebra | Inequalities in six stages, from a generator with a fixed seed (`schools/assets/inequality-gen.js`, 8 per session, every answer computed; contract BIGGER-BIT, 29 Dec 2026)… | untagged |
| 125 | But What If He Walked ON the Bus? | `walked-on-the-bus` | KS3, GCSE | Statistics | Two-way tables in four stages of 48 items (192), from a generator with a fixed seed (`schools/assets/two-way-gen.js`, 8 per session, every total and answer computed; contract WALKED-ON-THE-BUS… | not allowed |
| 124 | It's All Greek to Me | `its-all-greek-to-me` | L3, L4, A-Level | Algebra, Applied | Formulas written with Greek letters, in three stages from a fixed bank (contract ITS-ALL-GREEK, 29 Dec 2026; `tools/its-all-greek-to-me/bank.py`, every answer computed): 1 substitute (48 items… | scientific |

## Withdrawn (1)
Kept at its URL behind a `noindex` holding page, off the portal and the sitemap, nothing deleted (canon §11.5). The `—` in the # column keeps it out of every roster parser; row numbers are not reused.

| # | Game | Slug | Levels | Topics | Description | Calculator |
|---|------|------|--------|--------|-------------|---|
| — | Regression Rumble | `regression-rumble` | Core, A-Level, L4 | Statistics | Scatter diagrams, regression. 40 scenarios — **withdrawn 30 Sep 2026** pending its rebuild (todo §1.26); holding page at the URL, the game kept as `games/regression-rumble/_withdrawn.html` | untagged |
