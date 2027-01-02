# Game notes: what the roster used to say at length

Moved word for word from `docs/rules/game-roster.md` by RULES-MOVE PR 2 (2 Jan 2027), so that the roster, which every task that names a game reads, is short. Each game has its roster description as it stood before the cut (only those over 200 characters), and the dated listing bullets of the roster's Unlisted section that name it. Nothing here is a rule: the roster is the only copy of a game's level, topic, calculator and look sign-off.

## 3-gon-line-up (3-gon Line-up)

Roster description before the cut (word for word):

Congruent triangles as a police line-up: find the matching pair on squared paper (turned or reflected), then from marks not drawn accurately (SSS, SAS, ASA, RHS), name the rule that proves it (AAS answered as ASA; angles only and SSA are not enough), and judge the witness. Four stages × 12 (48 questions); every wrong choice a named error with its own line; every drawing and label from the generator. Jon's start picture. Signed off by Jon, 10 Dec 2026. Look signed off by Jon, 2026-12-10. Listed 10 Dec 2026 (contract THREE-GON-LIST).

Dated listing bullets (word for word):

- **Listed 10 Dec 2026 (contract THREE-GON-LIST):** `3-gon-line-up` (merged unlisted 28 Nov for Jon to play all four stages, contract 3-GON-LINE-UP-BUILD; Jon approved listing after playing it, 10 Dec 2026, 14:26, its retouched start picture, 15:15, and DI Polly Gon's lines, 14:33), now GCSE Games #118.

## 52dle (52-dle)

Roster description before the cut (word for word):

Number sense by deduction (rebuilt 20 Nov 2026, contract 52DLE-REBUILD): find a hidden number clue by clue (odd or even, prime, square, times tables, digit sum, last digit, between two numbers; at GCSE also cube, triangular and how many factors), six guesses a number. A wrong guess gets Higher or Lower, a closeness word scaled to the range and every revealed clue it breaks. Foundation (key `ks3`) 1 to 100, GCSE 1 to 1000. A run of five (scored out of 500, one board per level, `ks3` and `gcse`) and a daily of one number per level, the same for everyone (UK date), shared as a grid. 5 per run, generated from fixed clue ladders (`scripts/gen-52dle.py`: all 100 numbers at Foundation, 928 at GCSE). Each number is worth 100, less 20 a clue after the first and 10 a wrong guess. Verified by `scripts/verify-52dle.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered. Note: that sign-off is the old dark page's; the rebuild's light look waits for Jon.

## as-you-can-see (As You Can See)

Roster description before the cut (word for word):

Reading charts in five stages on the reading-charts bank (`schools/assets/reading-charts-generator.js`, 60 questions, fixed seed, every chart generated as data and drawn in SVG): pictograms (the key, half and quarter symbols), bar charts (scales in 2s, 5s and 10s, dual and stacked bars), line graphs and time series (including "can you tell between the points?"), scatter graphs (type of correlation, the line of best fit, outliers, correlation is not cause, estimating beyond the data) and "is this chart lying?" (a truncated axis, an uneven scale, pictures scaled both ways, 3D bars, missing labels). One level of content (keys `ks3`, `gcse`, no picker); five stages, picked one at a time, each its own mode and board (`stage-1`..`stage-5`): a stepped worked example, then 10 questions easiest first, then "Next: Stage N+1". Typed numbers are accepted within half a minor gridline (the accepted interval lives in the bank: MaffsAnswer has no value-with-tolerance match), multiple choice carries the reason for the correlation type, "you can't tell" and the stage-5 flaw. Named slips matched by value. No calculator. Start picture and look signed off by Jon, 2 Dec 2026. Look signed off by Jon, 2026-12-02.

Dated listing bullets (word for word):

- **Listed 2 Dec 2026 (contract AS-YOU-CAN-SEE-FIX-LIST):** `as-you-can-see` (merged unlisted 27 Oct for Jon to play, contract AS-YOU-CAN-SEE; Jon approved listing after playing all five stages, 2 Dec 2026, 18:50), now Resit Fluency Strand #107.

## bigger-bit (But They've Got a Bigger Bit!)

Roster description before the cut (word for word):

Inequalities in six stages, from a generator with a fixed seed (`schools/assets/inequality-gen.js`, 8 per session, every answer computed; contract BIGGER-BIT, 29 Dec 2026): 1 the symbol and the whole numbers that fit; 2 read an inequality off a number line, and draw one; 3 solve a one-sided inequality (the sign flips on a negative divide), then draw it; 4 solve a two-sided inequality, draw it, list the integers. Every stage opens with a worked example shown step by step; every step is a mark and a right step names its reason (SR-36). The line is `MaffsInequalityLine`; no clock, no lives, no personality lines yet (Jon's). Stages 5 and 6 (Higher): 5 two or three boundary lines (two points each from typed y values, solid or dashed, drawn by the game), then the region on the graph by a tap or a letter, the required region shaded and labelled R, marked by side not by tap; 6 quadratic inequalities (type the roots, drag along the x-axis from a root to draw where the answer is, tap each root open or filled, choose the written answer). Number lines and the x-axis are drawn by dragging, tapping or the keyboard (`verify-bigger-bit-draw.py`). Merged unlisted for Jon to play.

## boolean-blitz (Boolean Blitz)

Roster description before the cut (word for word):

Simplify Boolean algebra expressions using logic laws. Full step-by-step walkthroughs. A run is 10, 20 or all 42 questions, chosen on the start screen, each with its own leaderboard (`q10`, `q20`, `level4`) Look signed off by Jon, pre-2 Nov, grandfathered.

## bracket-factor (The Bracket Factor)

Roster description before the cut (word for word):

Expanding and factorising in six rounds, easiest first: single brackets, minus signs and x outside, factorising fully, double brackets, the sign grid (the signs of the brackets, marked on their own), and factorising x² + bx + c (a = 1). Typed answers in bracket-shaped boxes, written the way you would write them (MaffsExpr, with the Casio-style keys), marked by value, with the named slips and a worked line for every question. Talent-show theme: the three judges (Brenda, Dave and CALC) are introduced on the start screen and their cards light for a right answer. 6 questions a round, generated from `schools/assets/hc-factor-gen.js` (40 per round, fixed seed). One level (key `gcse`), one board per round 1-5 (round 6 has none yet: its key needs a label in a shared file). Look signed off by Jon, 2026-12-20. Listed 20 Dec 2026 (contract BRACKET-LIST).

Dated listing bullets (word for word):

- **Listed 20 Dec 2026 (contract BRACKET-LIST):** `bracket-factor` (renamed from The HC Factor, `hc-factor`, 18 Dec 2026, contract BRACKET-FACTOR; merged unlisted 27 Oct for Jon to play; the typed-answer keys and the judges' introduction added by BRACKET-INTRO-KEYS; Jon approved listing after playing it, 20 Dec 2026, 19:34; cover by Chat, #1203; `games/hc-factor/` stays a noindex forwarding page), now Resit Fluency Strand #103. Round 6 still has no board.

## cast-away (CAST Away)

Roster description before the cut (word for word):

Solving sin x = k, cos x = k and tan x = k for 0° ≤ x < 360° and 0° ≤ x ≤ 360°, with the CAST diagram and the graph side by side on every question, both lit with the solutions once it is answered. One level of content (keys `level3`, `alevel`, no picker); four stages, each its own mode and board (`stage-1`..`stage-4`), 10 a session, generated in the page from fixed pools: 1 read it off (standard values only: tap every crossing of y = k, then pick the angles; 70 questions, 25 equations by value), 2 where does it live (tap the quadrants on CAST, then pick the pair of forms; no axis values; 244), 3 the second angle (α given from the calculator, type every solution; 258), 4 solve it (type every solution, 1 d.p. where not whole, or press No solutions when k > 1 or k < −1; 290). Each wrong try names the mistake (a missed solution, another function's rule, the wrong sign, the calculator's negative angle, 360° when the interval stops before it, a value out of range); two wrong tries offer "Show me", the full working, waiting on Next. A point for each question right first time. "Watch one first": a six-step walkthrough each for sine, cosine and tangent, unscored. Typed answers marked by `MaffsAnswer`. Verified by `scripts/verify-cast-away.py` (in CI). Look signed off by Jon, 2026-11-10.

Dated listing bullets (word for word):

- **Listed 10 Nov 2026:** `cast-away` (merged unlisted 10 Nov for Jon to play, contract CAST-AWAY-BUILD; Jon approved it after playing it, 10 Nov 2026, 13:35–13:43; listed by the cloud lane under his one-off lane exception, 13:46), now A-Level Games #110.

## chart-interrogator (Chart Interrogator)

Roster description before the cut (word for word):

Two-phase diagram reading + structured comparison. 40 scenarios. Readings marked to a scale band capped below the nearest named wrong answer (canon §7.1.2), stem and leaf exactly; histogram Phase 2 asks "Is it the modal class?". Verified by `scripts/verify-chart-interrogator.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## curling-friction

Dated listing bullets (word for word):

- **Unlisted 4 Dec 2026 (Jon, 14:00, "this game is rubbish, is it unlisted? it should be if it is not"; 14:03, "lets remove it and we can deal with it later in the year."; canon SR-20; contract UNLIST-CURLING-FRICTION):** `curling-friction` (was A-Level #77), after Jon's play of it (poor graphics, the same picture for every question, no calculator, worked solutions without the working) and its answer count (4 since 1 Sep 2026). Its page stays live and indexed, with the correction notice. Relisting follows canon SR-21 after the rebuild (todo CURLING-FRICTION-REBUILD).

## d-by-dx-why (d by dx? Why?)

Roster description before the cut (word for word):

Differentiation and integration for Level 3 (EAL 004C). Stages 1-5 differentiate: power terms, roots and fractions rewritten as powers, sin and cos, e and ln, sums of terms. Stages 6-9 integrate, as differentiation backwards: power terms, fractions and roots, e to a power, sums of terms; a missing + C is a wrong answer. The variable changes (x, r, t, z) and each half has three wordings. Nine stages × 12 (108 questions), four options, every wrong option a named error with its own line. Every integration question has a check step before Next: differentiate the answer, three options, never scored; the check hides the question, its curve and the working until answered right (contract D-BY-DX-CHECK-FIX, 8 Dec 2026). The derivative table on screen, the Integrals table in stages 6-9; Pro hides it, own boards (stage-N, pro-stage-N). One level of content (key level3). A fixed bank (contracts D-BY-DX-BUILD, 26 Nov 2026, and D-BY-DX-INTEGRATE, 8 Dec 2026; `tools/d-by-dx-why/bank.py`); 8 a run, each option marked by dataset.val. Verified by `scripts/verify-d-by-dx-why.py` (in CI). Look signed off by Jon, 2026-12-10. Listed under A-Level, 10 Dec 2026 (contract LIST-TWO-DEC; Jon, 10 Dec 2026: a Level 3 section may follow).

Dated listing bullets (word for word):

- **Listed 10 Dec 2026 (contract LIST-TWO-DEC):** `d-by-dx-why` (merged unlisted 26 Nov for Jon to play, contract D-BY-DX-BUILD; integration added by D-BY-DX-INTEGRATE, 8 Dec; Jon approved launching it as it is, 10 Dec 2026, 12:50, and its look, 12:52; under A-Level for now, 13:05, a Level 3 section may follow; listed by the cloud lane), now A-Level Games #117.

## estimation-engine (Estimation Engine)

Roster description before the cut (word for word):

Estimate by rounding to 1 s.f. GCSE N14, rebuilt 5 Oct 2026 under SR-12: 45 questions in six groups (whole numbers, division, decimals under 1, three or four numbers, squares and roots, word problems); round each number, then estimate, a mark each, both marked by exact match (`MaffsAnswer`); the phone keypad is `MaffsKeypad`. 10 per game, at least one from each group, served easiest first. Verified by `scripts/verify-estimation-engine.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## estimation-golf (Estimation Golf)

Roster description before the cut (word for word):

Proximity scoring — accuracy determines ball distance. 9-hole par-based rounds. 40 questions each at Starter, Foundation and GCSE, 9 each at A-Level and Level 4; a reason after every swing. Verified by `scripts/verify-estimation-golf.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## factor-theorem

Dated listing bullets (word for word):

- **Relisted 9 Oct 2026 (contract DOCS-9OCT, canon SR-21):** `factor-theorem` back at A-Level #88, **A-Level only** (Jon, 9 Oct: a level that serves another level's items is not listed as that level; L4 removed). Its verifier is in CI and it has no open CRITICAL or HIGH (t5-016 and t5-017, MEDIUM, the test bank, stay open).

## fermi-lab (Fermi Lab)

Roster description before the cut (word for word):

Chain estimation. 100 questions (50 original + 50 Core tier), with Core follow-ups (direction and exam explanation) in place of the old stored eval fields. Core tier: everyday social contexts. No hints; conversions applied by the game. Look signed off by Jon, pre-2 Nov, grandfathered.

## free-daily-pizza (Free Daily Pizza)

Roster description before the cut (word for word):

Fraction, decimal and percentage equivalence. Four stages, all generated from parameters: benchmarks (90), wider set and simplifying (206), fraction or percentage of an amount (138), one quantity out of another (84). Four options, each distractor a named misconception; recurring decimals shown recurring, thirds of a percent as a stacked mixed number; every fraction on screen is stacked (KaTeX, or an HTML fallback). Wrong answers show the working, then a pizza, 100-square grid or bar drawn exactly. Practice 20/40: mixed-stage runs rank on `practice-q20`/`practice-q40`, single-stage runs rank nowhere (history only); a daily pizza of 3+3+2+2 questions, easiest first, seeded from the UK date (board `daily-YYYY-MM-DD`, not on the hub). Verified by `scripts/verify-free-daily-pizza.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## graph-sketcher

Dated listing bullets (word for word):

- **Unlisted 15 Nov 2026 (Jon, 10:29, "yes, unlist it please, it's no good as it is."; canon SR-20; contract UNLIST-GRAPH-SKETCHER):** `graph-sketcher` (was Core #71), after its completion figure (13 starts, 0 completions) and Jon's play of it. Its page carries `noindex` from 2 Dec 2026 (Jon; contract GRAPH-SKETCHER-NOINDEX, check-meta.py's NOINDEX); until then it had none. Relisting follows canon SR-21 after the redesign (todo GRAPH-SKETCHER-REDESIGN).

## how-many-parts (How Many Parts?)

Roster description before the cut (word for word):

The four operations with fractions, on one premise: the denominator says how many parts, and only parts of the same size can be added or taken away. All generated from parameters. Foundation (key `ks3`; restructured 22 Oct 2026, contract HMP-FOUNDATION-STAGES): five stages, one idea each, picked one at a time on the start screen, each its own mode and board (`foundation-s1`..`-s5`, Simultaneous Solver's pattern): 1 same bottom (429), 2 one bottom a multiple of the other (117), 3 different bottoms whose product is the lowest common denominator (96), 4 different bottoms with a smaller common one (76), 5 multiply (186). Each is a worked example, then 10 questions served easiest first (the common denominator, then an answer needing no simplifying before one that does; in stage 5 times a whole number first, then times a fraction, by the parts the answer is counted in); the results offer the next stage. Advanced (key `gcse`, one board): stages 1-6 in order, 4 a stage (24), each opened by a worked example. One chocolate bar per screen, drawn in SVG in warm browns (the second number striped, taken-away squares eaten; a slab for a fraction times a fraction; whole bars plus a part bar for mixed numbers), never before answering: it comes with its steps, one tap at a time on the question's own numbers and ending on the answer, in the worked example and after any wrong answer. Each stage offers or names only its own list of the errors students make there. In Advanced's numbering: stage 1 (same denominator) typed; stages 2-3 (one denominator a multiple of the other, different 172) four options, or three where fewer than three listed errors apply (22 and 27 questions). Stages 1 and 4-6 typed on `MaffsKeypad`, marked only by `MaffsAnswer.fractionForm`: 4 multiply, 5 divide ("how many quarters are in 3?", then a fraction by a fraction; 123), in simplest form; 6 mixed numbers, one of each operation (333), as a mixed number; an equal but unsimplified answer gets the format message (SR-3). A wrong answer: one line (a worked example for the first three listed errors, then a nudge), the bar and its steps, the correct sum, Next. Visible count-up, scored. Typed answers on the shared MaffsFractionInput: one box with / for a fraction, a whole-number box in stage 6 (contract HOW-MANY-PARTS-FRACTION, 9 Dec 2026). Verified by `scripts/verify-how-many-parts.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

Dated listing bullets (word for word):

- **Listed 23 Oct 2026 (contract HMP-LIST):** `how-many-parts` (merged unlisted 20 Oct for Jon to play, contract HOW-MANY-PARTS; Jon approved it after playing the rebuild, 23 Oct 2026), now Resit Fluency Strand #99.

## i-dropped-my-ice-cream (I Dropped My Ice Cream)

Roster description before the cut (word for word):

Circles, cones and solids, forwards from what is given: 8 stages at GCSE (96 questions) and 4 at Level 3 (48), a fixed bank (contract I-DROPPED-MY-ICE-CREAM, 18 Nov 2026): 1 circumference to radius; 2 circumference to (a) radius, (b) area; 3 cone volume from diameter and height; 4 a solid cone's (a) slant height, (b) total surface area; GCSE only (contract ICE-CREAM-GCSE, `docs/history/contracts/2026-12-29-ice-cream-gcse.md`; `tools/i-dropped-my-ice-cream/bank.py`): 5 cylinders (volume, total surface area), 6 arcs and sectors (arc length, then area or perimeter), 7 spheres and solid hemispheres (volume, surface area), 8 the whole ice cream, a cone with a hemisphere on top (total volume, and in half the items the outside area). A level picker (keys `gcse`, `level3`); 8 items a run from the stage's 12, no repeats. Jon's start picture and tagline. Every box typed to 1 d.p. (`MaffsAnswer.decimal`), box (b) marked against the full-accuracy answer, never the student's (a); Jon's line for each named slip (the diameter for the radius, rounding too early, the third left out, the slant height from the diameter, the curved surface only), a plain teaching line for the slips of Stages 5-8, then the answer and the working. Formulas in KaTeX: none for GCSE Stages 1-2, 5 and 6, the cone's for GCSE Stages 3-4, the sphere's two in Stage 7, the cone's and the sphere's in Stage 8, every stage's at Level 3. Every diagram drawn from its given values (cylinders, sectors and ice creams to their true ratios), the cone to the true ratio of height to diameter, the height's label clear of the slant edge. One board per level and stage (`<level>-stage-1`..`-stage-4`). Verified by `scripts/verify-i-dropped-my-ice-cream.py` (in CI). Unlisted (contract I-DROPPED-MY-ICE-CREAM, 18 Nov 2026).

Dated listing bullets (word for word):

- **New 18 Nov 2026 (contract I-DROPPED-MY-ICE-CREAM, cloud lane):** `i-dropped-my-ice-cream`, merged unlisted for Jon to play and use with his class by URL; it moves to another section when he lists it (todo ICE-CREAM-LIST).

## i-found-a-mark (I Found a Mark)

Roster description before the cut (word for word):

Method marks, never the answer: each exam-style question is broken into the steps a marker credits, and the student taps the calculations they could write down, banking a coin for each mark. Exam technique (AO3) across a growing range of GCSE topics; more question types are added over time. 5 per session, generated from `schools/assets/found-a-mark-templates.js`; every step computed by the template. One level (key `gcse`), one board: unaided method marks in a session (a step shown with help is never counted). Look signed off by Jon, pre-2 Nov, grandfathered.

Dated listing bullets (word for word):

- **Listed 30 Oct 2026:** `i-found-a-mark` (merged unlisted 27 Oct for Jon to play, contract FOUND-A-MARK; Jon approved it after playing it, 30 Oct 2026, 11:09), now Resit Fluency Strand #102.

## its-a-sine (It's a SINE!! / No it's not)

Roster description before the cut (word for word):

The sine and cosine rules, GCSE Higher, Level 3 and Level 4: 3 stages, 120 questions (40 per level), a fixed bank (contract SINE-NOT-SINE, 17 Nov 2026; Level 3 replaced by ITS-A-SINE-POLISH, 17 Nov 2026). Jon's start picture; four worked examples on the start screen, one per version, each opened from a wrong Stage 2 or 3 answer. A level picker (keys `gcse`, `level3`, `level4`); four modes, 10 items a run without repeats: 1 which rule (two buttons, "It's a SINE!!" in teal for the sine rule, "No it's not" in coral for the cosine rule, a line of reason from the pattern given), 2 which version (four forms in KaTeX: the side and angle versions of each rule), 3 solve it (typed to 1 d.p., marked by `MaffsAnswer`, with the working: the missing angle first where it is needed, 180° minus the angle between for forces and phasors), and All three (the three steps on every item). Level 3 is Jon's Level 3 assessment's two types only, components in mm: 20 cosine rule for a side (two sides and the angle between) and 20 sine rule for an angle (two sides and an angle opposite the longer, one triangle). Level 4 contexts: resultant forces and phasors, the triangle of forces, crank and connecting rod, surveying, frames. Every diagram drawn to its true shape in SVG, only the given values labelled, in the item's own length unit. One board per level and mode (`<level>-stage-1`..`-all-three`). Verified by `scripts/verify-its-a-sine.py` (in CI). Look signed off by Jon, 2026-11-17.

Dated listing bullets (word for word):

- **Listed 17 Nov 2026:** `its-a-sine` (merged unlisted 17 Nov for Jon to play, contract SINE-NOT-SINE; his Level 3 class played it; Jon approved listing at all three levels, 17 Nov 2026, 14:58; GCSE section, no /essentials/ card; listed by the cloud lane under his one-off lane exception), now GCSE Games #111.

## its-all-greek-to-me (It's All Greek to Me)

Roster description before the cut (word for word):

Formulas written with Greek letters, in three stages from a fixed bank (contract ITS-ALL-GREEK, 29 Dec 2026; `tools/its-all-greek-to-me/bank.py`, every answer computed): 1 substitute (48 items, typed to 3 s.f.), 2 rearrange (43, four options, each wrong one a named slip), 3 rearrange then solve (48, typed). A right value not written to 3 s.f. is left unmarked with a message. The start screen is the 24-letter Greek alphabet with names and how to say them; the letters with formulas open a panel. Each stage opens with a stepped worked example, then 10 questions easiest first; one board a stage (`stage-1`..`stage-3`). The page /greek-letters/ (written by `tools/its-all-greek-to-me/glossary.py`) lists every letter's formulas, linked both ways; it stays out of the sitemap and menus until the game is listed. Keys `level3`, `level4`, `alevel`, no picker. No clock on screen, `LINES` empty (Jon's). Light theme (canon §7.5: the dark palette is retired). Verified by `scripts/verify-its-all-greek-to-me.py` (in CI). Unlisted (contract ITS-ALL-GREEK, 29 Dec 2026).

## its-just-base-60-bruv (It's Just Base 60, Bruv)

Roster description before the cut (word for word):

Time: hours and minutes, the 12- and 24-hour clocks, durations, decimal hours. Four stages × 48 (192 questions), every wrong option a named error with its own line. One level of content (keys ks3, gcse). A fixed bank (contract BASE-60, 24 Nov 2026; `tools/its-just-base-60-bruv/bank.py`); 10 a run, four options, each marked by dataset.val; one board a stage (`stage-1`..`stage-4`). In Aa on a phone a wrong answer's feedback folds as on a short screen: the picture after Next, the spare options gone, and on a short screen the working behind a Working button (fold.css's phone fold, contract AA-PHONE-FOLD, 10 Dec 2026). Verified by `scripts/verify-its-just-base-60-bruv.py` (in CI). Look signed off by Jon, 2026-11-26.

Dated listing bullets (word for word):

- **Listed 26 Nov 2026 (contract BASE-60-LIST):** `its-just-base-60-bruv` (merged unlisted 24 Nov for Jon to play, contract BASE-60; Jon approved listing, 26 Nov 2026, 13:36), now Resit Fluency Strand #116.

## its-on-sale (It's on Sale!)

Roster description before the cut (word for word):

Percentages with money in five stages, on the percentages-money bank: percentage of an amount, increase and decrease, percentage change, reverse percentages, interest and depreciation. Mr Dealz's shop (contract ITS-ON-SALE-GAME, 1 Dec 2026): Shop No. 52 through the year (summer sale, Black Friday, January sales, price rises), his Vegas fund and his van for Stage 5; Jon's shop-front picture with the sale posters' words drawn over it; Mr Dealz is never drawn, only his lines. Each stage: a stepped worked example, then 10 questions easiest first, each four price tags (percentages in Stage 3): the answer and three of the bank's named mistakes drawn at random, marked by data-val; his line, then the reason and the working after every answer. 10 per stage, from the bank `schools/assets/percentages-money-generator.js`, imported and never copied; the bank keeps every plausible named mistake, at least three. Stages 1-4 non-calculator (only the bank's friendly items, each with its "Try it with pen and paper" hint); Stage 5 scientific calculator, for its power key (contract ITS-ON-SALE-FIXES, 1 Dec 2026). One level (key `gcse`), one board per stage (stage-1..stage-5). Signed off by Jon, 10 Dec 2026. Look signed off by Jon, 2026-12-10.

Dated listing bullets (word for word):

- **Listed 10 Dec 2026 (contract LIST-TWO-DEC):** `its-on-sale` (merged unlisted 27 Oct for Jon to play, contract ITS-ON-SALE; rebuilt by ITS-ON-SALE-GAME and fixed by ITS-ON-SALE-FIXES, 1 Dec 2026; Jon approved listing after playing it, 10 Dec 2026, 14:02), now Resit Fluency Strand #106.

## just-pythag-it-bruv (Just Pythag It, Bruv)

Roster description before the cut (word for word):

Pythagoras' theorem, in the Essentials section (listed 8 Oct 2026 on Jon's approval). One level (key `ks3`, shown as "Foundation", SR-11), 20 per session, generated (round 1 from 14 triples and their sizes; rounds 2 and 3 generated), in three rounds: whole-number triangles (3-4-5, 5-12-13, 8-15-17, 7-24-25 and multiples; a 3-4-5 or 5-12-13 multiple gets "Spotted it?"), decimal answers to 1 d.p., then ladders, TV screens, ramps, fields and roofs in metric units. At least 12 of 20 find a shorter side, never three of a type in a row; every triangle drawn, right angle marked. Round 1 opens with a tap-the-hypotenuse step (no score, no event). Rounds 1-2 place the hypotenuse along the bottom, up a side and sloping both ways in every session, no position over 40%; the unknown side is "?" in round 1 and every label is styled alike. "Use a calculator." on every question, with the shared on-screen calculator (`MaffsCalc`, canon §4.4) under the answer box. The standard header (back link, Aa on the start screen); the triangle drawn at the card's full width. Typed answers (`MaffsAnswer`); adding instead of subtracting gets a worked example on the question's own numbers (first three per session), then a nudge. Visible count-up, scored. Verified by `scripts/verify-just-pythag-it-bruv.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

Dated listing bullets (word for word):

- **Listed and relisted 8 Oct 2026 (contract RELIST-3):** `just-pythag-it-bruv` (merged unlisted 4 Oct for Jon to play; Jon approved it after playing it, recorded 8 Oct 2026), now KS3 #98; `expectation-station` back at GCSE #59 (expectation-station-pc-001 fixed under Jon's ruling B, 40/40/40 bank) and `truth-buster` back at KS3 #17, both under canon SR-21.

## lend-me-a-fiver (Lend Me a Fiver?)

Roster description before the cut (word for word):

Number bonds on a rekenrek (two rows of ten beads), read aloud: the Rekencorn says each question on an on-device voice only, and a device with no voice says so on the start screen and shows each question in large text for an adult to read (contract LEND-ME-A-FIVER, 18 Dec 2026; shared parts `MaffsRekenrek` and `MaffsSpeak`, MN-CORE). 343 items in 17 stages from a fixed bank (`tools/lend-me-a-fiver/bank.py`, never recomputed in the page): Reception (72) R1 show a number, R2 how many are hiding, R3 how many (flashed 2 s), R4 one more or one less, R5 doubles, R6 odd or even; Year 1 (131) 1 five and ten with a few more, 2 make ten, 3 how many are hiding to ten, 4 show a number to 20, 5 two more and two less, 6 odd and even parts; Year 2 (140) 1 bonds to 10, 2 bonds to 20, 3 bridging ten (6 + 5), 4 taking away through ten, 5 the missing number through ten. Levels `reception`, `year1`, `year2` (picker); 5 questions a run, no repeats, easiest first, a star for each right first try (the unicorn star), no lives, no clock, no leaderboard, no board key. A wrong answer shows no buzzer: the rekenrek moves to the right arrangement while the voice says the structure. A Show me button (teacher) lays the answer out unscored. The Rekencorn's `LINES` are empty until Jon writes them. Verified by `scripts/verify-lend-me-a-fiver.py` (in CI). Unlisted (contract LEND-ME-A-FIVER, 18 Dec 2026).

## like-terms-collector (Like Terms Collector)

Roster description before the cut (word for word):

Light theme. Fruit-to-letters-to-full simplification. 45 questions. Stage 1-2 typed answers marked as exact whole numbers by `MaffsAnswer` (canon §7.1.3). Verified by `scripts/verify-like-terms-collector.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## log-laws (Log Laws)

Roster description before the cut (word for word):

45 questions across 7 categories. Solve mode — apply the laws: 501 equations solved step by step in six stages (aˣ = b; a^{kx} and a^{x+k}; base e and capacitor discharge; quotient law; product law with the invalid root rejected; two bases). SymPy-verified (`scripts/verify-log-laws.py`, in CI). L3 = EAL Level 3 Engineering Look signed off by Jon, pre-2 Nov, grandfathered.

## maffs-it-then-plot-it-bruv (Maffs It, Then Plot It, Bruv)

Roster description before the cut (word for word):

Tables of values and graphs in four stages, from a generator with a fixed seed (`schools/assets/plot-it-gen.js`, every value computed): 1 straight lines, 2 quadratics (Foundation), 3 cubics and y = k over x (Higher), 4 real life (taxi fares, phone plans, a ball thrown up). Each question is three steps, a mark each: complete a table of values (typed y-values, `MaffsAnswer.exact`), plot every point by tapping the grid (snapped to the crossings, each checked against its table pair), then the game draws the curve and asks one question read from it, answered within half a small square (the accepted interval is stored in the bank). Every wrong table cell or point is a named slip with its own line ((−2)² taken as −4, −x² taken as (−x)², the sign lost, a point plotted as (y, x), a point one square out). A tall graph scrolls and is never drawn under 22 px a square. One level of content (keys `ks3`, `gcse`, no picker); 6 questions a run, at least 48 items a stage, one board a stage (`stage-1`..`stage-4`). No clock; the personality is Jon's to write (`LINES` is empty). Verified by `scripts/verify-maffs-it-then-plot-it-bruv.py` (in CI). Look signed off by Jon, 2026-12-27. Listed 27 Dec 2026 (contract PLOT-IT-LIST).

Dated listing bullets (word for word):

- **Listed 27 Dec 2026 (contract PLOT-IT-LIST):** `maffs-it-then-plot-it-bruv` (merged unlisted 22 Dec for Jon to play, contract MAFFS-IT-PLOT-IT; Jon played it and approved listing, 27 Dec 2026, 19:13 ("maffs it, is working as it should. please list"); cover by Chat, #1220; his personality lines (`LINES`) are still empty), now Resit Fluency Strand #121.

## maffscards (MaffsCards)

Roster description before the cut (word for word):

A compare-and-win number card game against Marvin, the computer: the printed MaffsCards deck online (contract MAFFSCARDS-GAME, 20 Nov 2026). Each card is a number with six values, read from `games/maffscards/cards.json` (written by `tools/maffscards/gen.py`, never recomputed): sum of factors, largest prime factor, Roman numeral length, distance to the nearest square (lowest wins), superpowers and times in pi's first 1,000 digits. Deck: main 32 or all 48; first to 10 rounds won, or the entire deck (capped at 100 rounds); Marvin easy (his card's best category 30% of the time, otherwise at random) or hard (60%), tuned so a typical student wins about two in three on easy and a little under half on hard (MARVIN-BALANCE, 25 Nov 2026). A tap highlights a value, a second tap plays it; each reveal shows both values, how each is worked out and one of Marvin's lines (Jon's, verbatim, never repeated in a game). 32 or 48 cards, a fixed deck. One level (key `ks3`); four boards for first-to-10 wins (`main-easy`, `main-hard`, `all48-easy`, `all48-hard`), the rounds taken, fewest best. Challenge a friend (MAFFSCARDS-CHALLENGE, 25 Nov 2026): a 6-character code or ?c= link gives two students the same settings, deal and Marvin; challenge games are not on the leaderboard and carry challenge: true. Today's deal (DAILY-DEAL, 25 Nov 2026): the same main-deck, first-to-10, Hard deal for everyone each UK day, off the board, with Jon's result and a line read from games/maffscards/daily.json, which the maffscards-daily workflow writes from his Creator sheet. Look signed off by Jon, 2026-11-24.

Dated listing bullets (word for word):

- **Listed 24 Nov 2026:** `maffscards` (merged unlisted 20 Nov for Jon to play, contract MAFFSCARDS-GAME; Jon approved listing, 24 Nov 2026, 21:32; KS3 section, no /essentials/ card; listed by the home lane), now KS3 Games #114.

## possibly-maybe (Possibly, Maybe)

Roster description before the cut (word for word):

Foundation probability in five stages on the probability bank (`schools/assets/probability-generator.js`, at least 40 questions a stage, every answer computed; thirteen of Stage 1's are Jon's approved wording, and each round has two or three of them; the game is played in Pythagoras's cage): the scale (words to numbers, fraction, decimal or percentage, nothing outside 0 to 1), not and the missing one (P(not A) = 1 - P(A), tables that sum to 1, x and 2x), listing outcomes (sample spaces, dice and spinners, the product rule for menus), expected and relative frequency (probability x trials, the more reliable estimate, is the dice fair, the gambler's fallacy) and tree diagrams (multiply along, add between, "at least one" as 1 - P(none)). One level of content (keys `ks3`, `gcse`, no picker); five stages, each its own mode and board (`stage-1`..`stage-5`): a stepped worked example, then 10 questions easiest first, then "Next: Stage N+1". Fractions are typed in two boxes (the new shared `MaffsFractionInput`, `schools/assets/fraction-input.js`, extracted from The 6 P's page), matched by value, so 2/4 equals 1/2 unless the question asks for the simplest form; decimals and whole numbers typed; multiple choice for words, fairness and the gambler's fallacy. Named slips matched by value. No calculator. Pythagoras the hamster's lines (contract POSSIBLY-MAYBE-PYTHAGORAS, 22 Dec 2026; Jon's words, 21 Dec): a start line, a stage intro above each worked example, one right or wrong line above the game's own feedback line (dealt without repeats in a run), a results line by marks; words only, no picture. Unlisted (contract POSSIBLY-MAYBE, 27 Oct 2026).

Dated listing bullets (word for word):

- **New 27 Oct 2026 (contract POSSIBLY-MAYBE, build lane):** `possibly-maybe`, merged unlisted for Jon to play; it moves to another section when he lists it.

## prime-or-composite (Prime or Composite)

Roster description before the cut (word for word):

Rapid number classification. Two levels (contract PRIME-OR-COMPOSITE-FOUNDATION, 17 Dec 2026): Foundation (key `ks3`, the default) is every whole number from 2 to 100, 40 dealt a game, with its own leaderboard (`ks3`); GCSE (key `gcse`) is the full 66-number bank to 9,973 on the board it has always had (`all`). The start screen offers both. On /essentials/ as "Opens at: Foundation". Verified by `scripts/verify-prime-or-composite.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## proportion-blaster (Proportion Blaster)

Roster description before the cut (word for word):

58+55 questions. Direct/inverse proportion, ratio sharing. A topic choice at both levels (contract PROPORTION-TOPIC, 4 Dec 2026): Proportion (42 GCSE, 43 A-Level questions) or Mix (the whole level bank, with ratio and percentage questions); `?topic=proportion` or `?topic=mix`. Mix keeps the boards `gcse` and `alevel`; Proportion has `gcse-proportion` and `alevel-proportion`. Verified by `scripts/verify-proportion-blaster.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## rtfq (RTFQ: Read The Full Question)

Roster description before the cut (word for word):

Reading the question, in four stages of 48 items (192), from a generator with a fixed seed (`schools/assets/rtfq-gen.js`): 1 tap the words that change the answer, then type it; 2 a student's working, right arithmetic but a misread question: choose what they missed, then type the right answer; 3 tap the first wrong line of a student's working, then type the answer; 4 Higher misreadings, the same two steps. A mark for each step right first time; one question_answered per item; 8 a run, easiest first, one board a stage (`stage-1`..`stage-4`). No clock or lives; Stages 2 to 4 show the student's working as handwriting on an exam paper (RTFQ-PAPER), the Stage 3 mistake ringed in red; Stage 4 has the shared scientific calculator; Jon's start picture on the start screen, with a riddle (RTFQ-PICTURE, 30 Dec 2026). Its voice is Friday, a horse never drawn and not named until a stage has been finished: one line at most a question, after marking, never naming a word of the trap phrase (`LINES`, Jon's words; RTFQ-FRIDAY). Verified by `scripts/verify-rtfq.py` and `scripts/verify-rtfq-game.py` (in CI). Look signed off by Jon, 2026-12-30. Listed 31 Dec 2026 (contract RTFQ-LIST).

Dated listing bullets (word for word):

- **Listed 31 Dec 2026 (contract RTFQ-LIST):** `rtfq` (merged unlisted 29 Dec for Jon to play, contract RTFQ; Jon played it and approved listing, 30 Dec 2026, 21:38), now Resit Fluency Strand #123.

## screening-room

Dated listing bullets (word for word):

- **Relisted 9 Oct 2026 (contract RELIST-SR, canon SR-21):** `screening-room` back at GCSE #62 (tranche 4; its verifier in CI, no open CRITICAL or HIGH; t4-014 MEDIUM and t4-017 LOW stay open in the register).

## simultaneous-solver (Simultaneous Solver)

Roster description before the cut (word for word):

Elimination, staged (Jon, 6 Oct 2026). Foundation (key `gcse`, shown as "Foundation"), four stages, each a mode with its own leaderboard (`foundation-s1`..`-s4`): 1 scale (the game names the letter; two multipliers, 10 problems), 2 + add or subtract and the combined equation (8), 3 + solve and substitute back (6), 4 the whole problem, the student choosing the letter (6). Typed on MaffsKeypad; any valid step scores and the neatest is shown (SR-13); a wrong step shows the reason (the doubled letter, the working term by term) and waits for Next. 48 problems per stage, generated by `scripts/gen-simultaneous.py`; at least two-thirds of Stages 2-4 involve negatives. A-Level: 50 linear and line-with-curve or circle systems, four options (board `alevel` kept). Verified by `scripts/verify-simultaneous-solver.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## six-sevens-bruv (Six Sevens, Bruv)

Roster description before the cut (word for word):

Times-tables recall, 1 to 12. Typed answers, no multiple choice. 78 facts (commutative pairs are one fact), lit gold on a 12×12 grid kept per student on the device (`schools/assets/progress.js`). Misses return 3–5 questions later with a full array and a derived-fact hint. Verified by `scripts/verify-six-sevens.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

## some-thingies (Some Thingies)

Roster description before the cut (word for word):

Multiplication as equal groups, repeated addition, arrays and facts: 4 stages × 2 modes, 369 questions; two looks (#kids). A fixed bank (contract SOME-THINGIES, 21 Nov 2026; `tools/some-thingies/bank.py`): Main is the 2, 5 and 10 times tables (Year 2), Pro the 3, 4 and 8 (Year 3). 1 Plates (g plates of n thingies, inline SVG; the total), 2 Adding (n + n + ...: how many lots, then the total; or g groups of n: the matching sum), 3 Arrays (r rows of c thingies, a colour per column, a gap after the 5th row and column; questions 1-4 ask the rows and the number in each row first, 5-7 the number in each row; after marking the array turns round, r × c = c × r), 4 Facts (a × b = ? and ? × b = product, multipliers 1 to 12; a thingy in glasses beside each question; after marking, the fact as plates). One level (key `year6`, shown as "Starter", SR-11); at least 10 questions a run, then winner stays on until the first wrong answer or End (scores above 10), items dealt with no repeat until all are used; four options (three for how many lots), every option marked by dataset.val; one line from LINES, then the worked maths in KaTeX. Read aloud on an on-device voice only, as Sums in Disguise. The kid look (`#kids`; `#kids/<name>` greets the class; the rule is MaffsKids, `schools/assets/kids-look.js`, and the game is on the class page /class/, CLASS-PAGE) is the same page, bank, marking and boards; the fragment is never sent or stored. One board per mode and stage (`stage-1`..`stage-4`, `pro-stage-1`..`pro-stage-4`). Verified by `scripts/verify-some-thingies.py` (in CI). Look signed off by Jon, 2026-11-24.

Dated listing bullets (word for word):

- **Listed 24 Nov 2026:** `some-thingies` (merged unlisted 21 Nov for Jon to play both modes in both looks, contract SOME-THINGIES; Jon approved listing, 24 Nov 2026, 21:32; KS3 section, no /essentials/ card; listed by the home lane), now KS3 Games #115.

## squared-squirrel (Football Pitches per Squared Squirrel)

Roster description before the cut (word for word):

Compound measures on one idea: the units tell you what to do; per means divide. One level of content (keys `ks3`, `gcse`, no picker); five stages, picked one at a time, each its own mode and board (`stage-1`..`stage-5`). 1 Read the unit: a fixed ramp of 10, the same order every time (a worked example on "per", then nine three-option questions on mph, £/kg, km/h, m², cm³, g/cm³ and people/km², then 12 miles in 3 hours typed); exempt from the 40-question rule as a fixed ramp (Jon's ruling, contract FOOTBALL-PITCHES); a wrong first try on questions 1-3 is tried again, the mark kept. Stages 2-5 generated from parameters, real contexts only (the nonsense-unit questions removed 24 Oct 2026, #512): 2 find the rate (speed, density, pressure, price; 154); 3 use the rate, multiply or divide as the units say (308); 4 units that don't match: hours and minutes, m/s and km/h (179); 5 mixed and backwards: compare two rates, work back from a total (132). Stages 2-3 whole numbers, non-calculator; 4-5 to 1 d.p. (money to the penny). Each a worked example (one step a tap), then 10 questions easiest first. Typed on `MaffsKeypad` (the calculator in Stages 4-5), the unit picked from buttons; marked by `MaffsAnswer`. No unit chosen gets "42 squirrels? Pick the unit, or that's what the examiner will read.", bold in the accent on its own line under the unit buttons, the buttons outlined; the right number with the wrong unit gets the unit message; neither is marked (SR-3). A wrong answer: one line on the named slip (a worked line for the first three, then a nudge), the working, the answer and Next; every hint points at the unit, never a formula drawing. Visible count-up, scored. Verified by `scripts/verify-squared-squirrel.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

Dated listing bullets (word for word):

- **Listed 24 Oct 2026:** `squared-squirrel` (merged unlisted 23 Oct for Jon to play, contract FOOTBALL-PITCHES; Jon approved it after playing all five stages with its real-units and spacing fixes, #512 and #514, 24 Oct 2026, 19:02), now Resit Fluency Strand #101.

## sums-in-disguise (Sums in Disguise)

Roster description before the cut (word for word):

Adding within 100 with a known fact (4 + 2 = 6, so 44 + 2 = 46): 5 stages, 226 questions; two looks (#kids). A fixed bank (contract SUMS-IN-DISGUISE, 18 Nov 2026): 1 The Moustache (ones, no crossing; 50), 2 The Glasses (tens; 36), 3 The Wig (ones and tens, Peek allowed; 50), 4 The Duck (which big sum is the little fact in disguise; 40), 5 The Top Hat (crossing a ten; 50). Stages 1, 2 and 5 show the sum as base-10 blocks: the tens go into the disguise, the ones are added, in Stage 5 ten ones are exchanged for a ten into the hat (provisional), and the tens are put back before the answer (SUMS-IN-DISGUISE-ART Amendment 3). One level (key `year6`, shown as "Starter", SR-11), no picker; 10 a run, no repeats. Each big sum wears its stage's disguise (inline SVG): taken off, the tens leave on its tag and the little sum shows, answered on tiles (0 to 10; 0 to 20 in Stage 5, no score), then the disguise goes back on and the big sum is answered from four options (three sums in Stage 4), every option marked by dataset.val. Every decoy is a named slip; the disguise speaks one line ("Aha..."), then the working stacked in KaTeX with the tens highlighted. Amendment 1 (Jon, 18 Nov 2026), for weak readers: every question is the sum and "= ?"; the kid lines are 6 words or fewer; a pointing hand on question 1 of a kid run; a Read aloud button that speaks on tap with an on-device voice only (hidden without one), nothing sent or stored. A big 67 after marking whenever a 6 and a 7 both appear. The kid look (`#kids`; `#kids/<name>` greets the class; the rule is MaffsKids, `schools/assets/kids-look.js`, and the game is on the class page /class/, CLASS-PAGE) is the same page, bank, marking and boards; the fragment is never sent or stored. One board a stage (`stage-1`..`stage-5`). Verified by `scripts/verify-sums-in-disguise.py` (in CI). Look signed off by Jon, 2026-11-24.

Dated listing bullets (word for word):

- **Listed 24 Nov 2026:** `sums-in-disguise` (merged unlisted 18 Nov for Jon to play in both looks, contract SUMS-IN-DISGUISE; Jon approved listing, 24 Nov 2026, 21:32; KS3 section, no /essentials/ card; listed by the home lane), now KS3 Games #113.

## take-a-walk (Take a Walk)

Roster description before the cut (word for word):

Perimeter and area on sports pitches: "Are we walking around the outside, or are we covering every blade of grass?" Every shape drawn to scale on a grid, its lengths labelled; a small figure walks the edge with a distance counter (perimeter), or the grass is mown in stripes as the squares fill in (area). One level of content (keys `ks3`, `gcse`, no picker; Free Daily Pizza's pattern); four stages, picked one at a time, each its own mode and board (`stage-1`..`stage-4`), all generated from parameters: 1 squares, rectangles, then L shapes, every length given, walk or cover chosen first (181); 2 compound rectangles, one length missing (550); 3 triangles, then compound shapes with triangles, two missing (152); 4 circles, semicircles and parallelograms, then T shapes with a semicircle, three missing, answers to 1 d.p. (150). Each a worked example (one step a tap), then 10 questions easiest first (working backwards last, then fewest parts, then smallest numbers); the first with a missing length opens with "Click the side with missing information." Typed on `MaffsKeypad` with the unit from m or m², marked by `MaffsAnswer`; the right number with the wrong unit gets the unit message (SR-3). A wrong answer replays the picture on its numbers, a line on the named slip (a worked line for the first three, then a nudge), the working and Next. Visible count-up, scored. Verified by `scripts/verify-take-a-walk.py` (in CI) Look signed off by Jon, pre-2 Nov, grandfathered.

Dated listing bullets (word for word):

- **Listed 23 Oct 2026 (contract TAKE-A-WALK-LIST):** `take-a-walk` (merged unlisted 23 Oct for Jon to play, contract TAKE-A-WALK; Jon approved it after playing it with its range and drawing fixes, #497 and #499, 23 Oct 2026), now Resit Fluency Strand #100.

## truth-buster (Truth Buster)

Roster description before the cut (word for word):

Always true or not? 60 questions across 3 tiers with Learn More links. Four picks (contract TRUTH-BUSTER-LEVELS, 17 Dec 2026): Foundation (KS3 and GCSE, tier 1), A-Level (tier 2) and Beyond the curriculum (tier 3), 10 questions each, and Mixed (7, 7 and 6). One board per pick (`foundation`, `alevel`, `beyond`, `all`); Foundation logs the level it was opened at, A-Level and Beyond log `alevel` (Beyond with mode `beyond`), Mixed `all` Look signed off by Jon, pre-2 Nov, grandfathered.

## venn-diagrams-again (Venn Diagrams AGAIN?)

Roster description before the cut (word for word):

HCF and LCM by prime-factor Venn diagrams in seven stages (rebuilt 2 Dec 2026, contract VENN-DIAGRAMS-AGAIN-REBUILD): 1 fill the Venn from each number's index form, placing each prime with three buttons (the first number only, both, the second only), the student making the pairs in the middle; 2 read the HCF, then the LCM, off a filled one; 3 the same with bigger numbers and a calculator; 4 from scratch (a divide-by-a-prime ladder, the Venn, then the HCF and the LCM, the three steps shown as a route); 5 from scratch with bigger numbers and a calculator; 6 a word problem with its filled Venn: choose HCF or LCM, then work it out; 7 Higher: numbers in index form, pick the powers, then work out the value with a scientific calculator (two numbers, and three). Small numbers (12 to 100, LCM at most 360) in the non-calculator stages. Seven stages × 48 (336 questions) from MaffsHcfLcm.venn; every wrong answer a named slip with its own line; one board a stage (`stage-1`..`stage-7`). Verified by `scripts/verify-venn-diagrams-again.py` (in CI). Rebuilt 2 Dec 2026 (#972). Look signed off by Jon, 2026-12-02.

Dated listing bullets (word for word):

- **Listed 2 Dec 2026 (contract VENN-LIST):** `venn-diagrams-again` (merged unlisted 29 Nov for Jon to play, contract VENN-DIAGRAMS-AGAIN-BUILD; rebuilt 2 Dec, contract VENN-DIAGRAMS-AGAIN-REBUILD, #972; Jon approved listing after playing the rebuild, 2 Dec 2026, 19:42), now Resit Fluency Strand #119; its questions come from schools/assets/hcf-lcm-gen.js (MaffsHcfLcm.venn), the HCF and LCM topic's one source (Jon, 29 Nov 2026).

## walked-on-the-bus (But What If He Walked ON the Bus?)

Roster description before the cut (word for word):

Two-way tables in four stages of 48 items (192), from a generator with a fixed seed (`schools/assets/two-way-gen.js`, 8 per session, every total and answer computed; contract WALKED-ON-THE-BUS, 29 Dec 2026): 1 read one number off a full table (cell, row total, column total, grand total); 2 fill the empty boxes of a 2 x 2, 2 x 3 or 3 x 3 table, any box that can be worked out now, one step at a time; 3 build the table from five or six sentences (tap a fact, tap its box; at least 12 items give a fraction or percentage), then finish it; 4 pick which total it is out of, then type the fraction or percentage (half are 'picked at random', half 'what fraction of the girls'). A mark for each step right first time; one `question_answered` per item; one board a stage (`stage-1`..`stage-4`). The table is a real HTML table with headers and 44 px cells. One level of content (keys `ks3`, `gcse`); `LINES` is empty (Jon's), no start picture yet. Verified by `scripts/verify-two-way.py` (in CI). Unlisted (contract WALKED-ON-THE-BUS, 29 Dec 2026).

## who-ate-all-the-pies (Who Ate All the Pies?)

Roster description before the cut (word for word):

Pie charts on matchday pie sales, in five stages on the pie-charts bank (`schools/assets/pie-chart-generator.js`, the same file the 6 P's bank is generated from): read a slice as a fraction, find the amount from the angle and the total, draw the chart from a frequency table (the chart builds itself from the typed angles, so a wrong angle visibly fails to close the circle), can you tell, and work backwards to the total. A worked example, then 10 questions easiest first, each stage. Typed answers marked by value, the bank's named slips as feedback. One level (key `gcse`), one board a stage (stage-1 to stage-5). Look signed off by Jon, 2026-11-03.

Dated listing bullets (word for word):

- **Listed 30 Oct 2026:** `who-ate-all-the-pies` (merged unlisted 27 Oct for Jon to play, contract WHO-ATE-ALL-THE-PIES; Jon approved it after playing it, 30 Oct 2026, 11:09), now Resit Fluency Strand #105.

## whose-side-are-you-on (Whose Side Are You On?)

Roster description before the cut (word for word):

Labelling a right-angled triangle's sides from the marked angle, the step before SOHCAHTOA, in four stages (stage 5, calculating, is a later contract): tap the side; build the fraction; name it sin, cos or tan and back; which function, from one side known and one wanted. Every triangle generated, turned and reflected every way, HYP vermilion solid, OPP blue dashed, ADJ green dotted. Streak, no lives; a visible count-up feeds the score and never marks wrong. Answers by dataset.val; recomputed from the geometry by scripts/verify-whose-side-are-you-on.py. Look signed off by Jon, 2026-11-11.

Dated listing bullets (word for word):

- **Listed 12 Nov 2026:** `whose-side-are-you-on` (merged unlisted 5 Nov for Jon to play, contract WHOSE-SIDE; Jon approved listing 10 Nov 2026, 13:35, and signed off its look after playing all four stages, 11 Nov 2026, 18:21; GCSE with an /essentials/ card, 18:23; listed by the cloud lane under his one-off lane exception, 12 Nov 09:53), now GCSE Games #109.

## y-so-steep (Y So Steep?)

Roster description before the cut (word for word):

The equation of a straight line in six stages, Foundation then Higher: read m and c from y = mx + c, spot them on a grid, rearrange (fractions: one box that splits with /, FRACTION-SPLIT), two points, a point and a gradient, parallel and perpendicular. Typed m and c in two boxes on the phone keypad, long questions split into marked steps (gradient, then c, then the equation), the named slips (run over rise, sign on a falling line, the x-intercept read as c, c from a wrong substitution, perpendicular not negated or not reciprocated). 6 questions a stage, generated from `schools/assets/y-so-steep-gen.js` (48 a stage, fixed seed). One level (key `gcse`), one board per stage, stage-1..stage-6. Signed off by Jon, 6 Dec 2026. Look signed off by Jon, 2026-12-06.

Dated listing bullets (word for word):

- **Listed 6 Dec 2026 (contract Y-SO-STEEP-LIST):** `y-so-steep` (merged unlisted 27 Oct for Jon to play, contract Y-SO-STEEP; its fractions by FRACTION-SPLIT, #1007; Jon approved listing after playing it live, 6 Dec 2026, 16:41), now Resit Fluency Strand #104.

## (several games)

Dated listing bullets (word for word):

- Unlisted 6 Oct 2026 (Jon's rulings on audit tranches 3-6, 20:30; canon SR-20) for faults found by the tranche 3-6 audits (`docs/audits/`), still unlisted: `glorious-gantt` (was Core #72), tranche 4. Relisted under canon SR-21 (verifier merged, no open CRITICAL or HIGH; todo §1.58-§1.75). Their pages are unchanged (no `noindex`), so existing links, Google Classroom links and search results still work.
- **Relisted 7 Oct 2026 (canon SR-21, contract F1):** spot-the-error, trig-worms, trig-identity-duel, component-crusher, linear-equation-solver, differentiation-duel, integration-duel, suvat, curling-friction, force-resolver, moments-master, binomial-blaster, partial-fractions-duel, proof-builder, dimension-checker, truth-will-set-you-free and eigenvector-engine, each back in the section it came from.
