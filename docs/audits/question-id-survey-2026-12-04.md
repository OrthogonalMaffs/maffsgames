# Question-id survey, 4 December 2026 (QUESTION-ID-SURVEY)

Cloud lane B, contract `docs/handover/contracts/2026-12-04-question-id-survey.md`. Measured on main 541bab9. Report only: no page, asset, script or check changed.

## 1. Summary

- **Today 16 game pages name their question, carrying 3,788 of the 37,827 answers the Sheet holds since 1 September (10.0%).** 15 send their own `question_id`, 1 (`sequence-solver`) sends `question_text`. `scripts/question-id-warn.json` lists the other 103 call-site files, the same 103 this survey finds.
- **182 `question_answered` calls in 118 files**: 177 in 116 roster game pages, 2 in `games/the-perfect-prank/index.html`, 1 in `the-6-ps/index.html`, 2 in `escape-rooms/assets/engine.js`. Every one passes an object literal, so every one could be classified; none is left over.
- **Of the 97 question games that send neither, the question's text is on screen as text in 85** (69 hold it in one or several elements, 23,615 answers, 62.4% of all; 16 mark several steps on one stem, 1,487 answers, 3.9%). **In 11 (2,559 answers, 6.8%) the screen text does not identify the question**: a canvas, an SVG or the answer cards carry it. One (`glorious-gantt`, unlisted, 0 answers) the driver could not start.
- **No shared layer can find the stem without one edit per page.** The 85 pages use 42 different selectors for it; the largest family (`#context`/`#question` + `#prompt` inside `div.q-card`) is 18 games and 1,916 answers. So "the shared layer, not 100 call-site edits" is half right: hashing, normalising, decoding and checking are shared; saying where the stem is, or which item it is, is a per-page line either way (section 5).
- **41 of the 97 already hold an item id or key in the page** (a grep, section 3's last column; 9,338 answers), and so does The 6 P's (`the-6-ps/index.html:1060`, 378 answers). For these, passing `question_id` is one line at the call site and needs no decoder work beyond a lookup.
- **Volume, not coverage, is the binding limit.** Over the three months, 11 of the 85 static-bank question games average 10 or more answers per bank item (13,064 answers); the median game has 75 answers and about 1 answer per item. The daily email's list needs 10 attempts on one id in one day (`docs/apps-script-endpoint.js:112`, `:218`). Whatever is built, the list will be filled by about a dozen games (section 4.3).
- **The Aa share per game can be shown from the Sheet as it is** (section 6): column `aa` exists and is filled on `game_started`; the report does not read it yet.

## 2. Method

1. **Call sites (static).** Every `<name>('question_answered', { ... })` call in `games/*/index.html`, `the-6-ps/index.html` and `escape-rooms/assets/engine.js` was read to its closing bracket and classed by whether its object names `question_id`, `question_text` or neither. The callers are `mfg` (154), `ev` (25), `track` (2) and `event` (1); `ev`, `track` and `event` pass their object to `window.mfg` unchanged (`games/cast-away/index.html:327`, `escape-rooms/assets/engine.js:271-275`, `the-6-ps/index.html:726-728`).
2. **Kind.** `data/games.json` `"answer_kind"`: `shot` for two games (`data/games.json:610`, `:852`), absent (so `question`) for the other 116; a room is any slug starting `escape-` (`docs/apps-script-endpoint.js:150-151`).
3. **Bank.** `python -X utf8 scripts/extract-banks.py` on main 541bab9: 118 games, 79 bank (live), 8 bank (read from source, the bank is inside an IIFE), 31 generator, 0 parse errors. Its rule: a bank is a top-level SCREAMING_CASE array whose items are mostly question-like (`scripts/extract-banks.py:18-36`); a game it calls a generator may still have a small fixed item space (`six-sevens-bruv`: 78 facts).
4. **Stem at answer time (Chromium).** Each roster game with a `question_answered` call was played at its first roster level by `scripts/check-answer-lock.py`'s own `Driver` (seed 1, its init scripts and offline network, its `maffs-lock-hint`), up to 8 answers. A wrapper on `window.mfg` recorded, inside each `question_answered` call, every visible element with an id or class outside buttons, links, header, footer and SVG: its selector, its text with each `.katex` replaced by its `<annotation>` TeX source, and how many `.katex` it held with and without an annotation. The stem was then chosen by eye from those records (the element whose text changes with the question and holds no answer control). The harness lived in the session's scratchpad and is not in the repo (the contract's DO NOT TOUCH covers `scripts/`).
5. **Limits of step 4.** One level, one seed, first mode only. The driver gave 8 answers in 80 games, 2 to 7 in 14, 1 in 21 and none in 1 (`glorious-gantt`); the Samples column says which. With one sample, "the text is distinct per question" is not shown. The record is taken when the game calls `mfg`, which is after some games have already drawn the answer into the stem (section 5.4).
6. **Answers.** `schools/assets/answer-counts.json`, `as_of` 2026-12-04T09:17:38Z, `since` 2026-09-01, total 37,827: `question_answered` rows per `game_slug` (canon §7.5.5).

## 3. Per-game table

Columns. **Sends**: what the calls name, and each call's line in `games/<slug>/index.html`. **Bank**: `extract-banks.py`'s reading. **Stem at answer time**: the selector(s). **KaTeX**: whether the stem holds KaTeX (`part`: some of its renders carry no TeX annotation). **Stem verdict**: `one element`; `several elements` (two or more, or a wrapper that also holds other text); `stem + step` (several answers are marked on one stem, so an id needs the step too); `needs an item id` (the screen text does not identify the question); `no question`. **Samples**: answers recorded by the harness. **Decodes today**: whether an id can be turned back into its question now.

| Game | Section | Kind | Answers | Sends (line) | Bank | Stem at answer time | KaTeX | Stem verdict | Samples | Decodes today | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `sequence-solver` | KS3 | question | 632 | `question_text`: :383 | static | #seq + #prompt (in div.q-card) | no | several elements | 8 | yes | #prompt alone repeats (4 texts in 8) |
| `estimation-golf` | KS3 | question | 749 | neither: :845 | static | #questionText | no | one element | 8 | no |  |
| `factor-race` | KS3 | question | 2153 | neither: :395 | static | #cardA + #cardB | no | several elements | 2 | no | each card also shows its factor count once answered |
| `prime-factorisation` | KS3 | question | 167 | neither: :354, :394 | generated | the number inside #targetBox | no | several elements | 8 | no | #targetBox also holds the running product |
| `prime-or-composite` | KS3 | question | 2216 | neither: :414 | static | the number inside #arena (it has no id or class of its own) | no | several elements | 8 | no | #arena also holds the round label and, once answered, #number-hint |
| `percentage-flip` | KS3 | question | 466 | neither: :477 | static | div.card-face.card-front | no | one element | 8 | no | KaTeX is on the back of the card (the working) only |
| `fraction-equivalence` | KS3 | question | 483 | neither: :391 | static | #frac1 + #frac2 (in div.fractions-row) | yes | several elements | 8 | no |  |
| `equatle` | KS3 | question | 97 | neither: :733 | generated | none: the question is the hidden equation | no | needs an item id | 6 | no | #grid holds the guesses |
| `52dle` | KS3 | question | 41 | `question_id`: :1551 | generated | none: the question is the hidden number | no | needs an item id | 1 | by hand (the id holds the number) | #clues holds the clues revealed so far |
| `constructions-lab` | KS3 | question | 0 | no `question_answered` call | static | none | no | no question | 0 | no |  |
| `split-it` | KS3 | question | 1151 | neither: :611, :627, :632, :658 | generated | div.q-prompt | no | one element | 8 | no |  |
| `word-problem-decoder` | KS3 | question | 81 | neither: :805 | static | #questionCard | no | one element | 8 | no | page holds 110 `id:` literals |
| `equation-builder` | KS3 | question | 11 | neither: :651, :661 | static | #questionCard | no | one element | 8 | no | page holds `currentQ.id` |
| `spot-the-error` | KS3 | question | 79 | neither: :468, :481, :521, :535 | static | #questionCard | no | stem + step | 2 | no | two stages; 2 answers, 1 question in the sample; page holds 125 `id:` literals |
| `gradient-hunter` | KS3 | question | 1 | neither: :968, :1094 | static | div.context-text (in #contextArea) | no | one element | 8 | no | the graph is a canvas; the text was distinct 8 of 8; page holds 45 `id:` literals |
| `truth-buster` | KS3 | question | 146 | neither: :473 | static | #statementText | no | one element | 1 | no | page holds 60 `id:` literals |
| `spot-the-muppet` | KS3 | question | 92 | neither: :669, :717 | static | #speechBubble | no | one element | 8 | no | page holds 120 `id:` literals |
| `terrible-advice` | KS3 | question | 169 | neither: :581, :604 | static | #speechBubble | no | one element | 8 | no | page holds 50 `id:` literals |
| `wrong-on-the-internet` | KS3 | question | 126 | neither: :1029, :1043, :1111, :1125 | static | div.numblr-text (in #numblrPost) | no | stem + step | 8 | no | two stages: 8 answers, 4 posts; page holds 45 `id:` literals |
| `maths-court` | KS3 | question | 146 | neither: :789, :799 | static | #problemText | no | stem + step | 2 | no | 2 answers, 1 dispute in the sample; page holds 45 `id:` literals |
| `expected-damage` | KS3 | question | 81 | neither: :837 | static | #descA + #outcomesA + #descB + #outcomesB | no | several elements | 1 | no | page holds 50 `id:` literals |
| `negative-number-line` | KS3 | question | 789 | neither: :983 | static | div.place-prompt (Place It type) | no | needs an item id | 2 | no | the other two types put their numbers on the line or in cards |
| `think-of-a-number` | KS3 | question | 1026 | neither: :683 | static | #puzzleSteps | no | one element | 8 | no | page holds 50 `id:` literals |
| `formula-plug-in` | KS3 | question | 645 | neither: :552 | static | div.formula-card | yes | several elements | 8 | no | formula (KaTeX), values and #questionPrompt; page holds 50 `id:` literals |
| `decimal-detective` | KS3 | question | 205 | neither: :998 | static | #questionPrompt | no | needs an item id | 8 | no | 6 texts in 8: the numbers are in the answer cards, in shuffled order |
| `four-quadrant-explorer` | KS3 | question | 682 | neither: :601, :628, :673, :692 | static | #promptBar | no | needs an item id | 8 | no | 5 texts in 8: a read-off question has its point on the canvas only |
| `like-terms-collector` | KS3 | question | 3585 | neither: :472, :490 | static | #questionText | no | one element | 5 | no |  |
| `probability-pioneer` | KS3 | question | 92 | neither: :584, :662, :737 | static | #scaleEventText (stage 1) | no | one element | 1 | no |  |
| `shape-shifter` | KS3 | question | 98 | neither: :1081, :1109 | static | #instructionBar | no | needs an item id | 8 | no | 7 texts in 8: the shape is on the canvas |
| `new-shapes` | KS3 | question | 35 | neither: :960 | static | div.formula-card | yes | several elements | 8 | no | page holds 120 `id:` literals |
| `higher-power` | KS3 | question | 156 | neither: :645 | static | #leftCard + #rightCard | yes | several elements | 8 | no | a card shows its value once answered; page holds 125 `id:` literals |
| `prisoners-dilemma` | KS3 | question | 363 | neither: :701 | static | none: a round has no question | no | no question | 8 | no | correct is null (docs/apps-script-endpoint.js:115-117); page holds 28 `id:` literals |
| `seven-bridges` | KS3 | question | 424 | neither: :810 | static | none: the puzzle is a drawn graph | no | needs an item id | 8 | no | #puzzleCounter is a position |
| `distinctly-average` | KS3 | question | 132 | neither: :1464 | generated | #qPrompt + #qData | no | several elements | 8 | no | #qPrompt alone repeats (3 texts in 8) |
| `just-pythag-it-bruv` | KS3 | question | 57 | neither: :1138 | generated | #prompt + the labels in #fig | no | needs an item id | 8 | no | #prompt repeats (2 texts in 8); the lengths are SVG labels; page holds `Q.key` |
| `sums-in-disguise` | KS3 | question | 337 | `question_id`: :1075 | static (read from source) | #sum | yes | one element | 1 | by hand (the id is the bank's own) |  |
| `maffscards` | KS3 | question | 0 | no `question_answered` call | generated | none | no | no question | 0 | no |  |
| `some-thingies` | KS3 | question | 1212 | `question_id`: :1448 | static (read from source) | #prompt | no | needs an item id | 1 | by hand (the id is the bank's own) | "How many thingies?": the picture carries the question |
| `index-laws` | GCSE | question | 507 | neither: :779 | generated | #qText | yes | one element | 8 | no |  |
| `quadratic-factoriser` | GCSE | question | 122 | neither: :1326, :1649, :1654, :1729, :1839 | generated | #quadratic | yes | one element | 8 | no |  |
| `trig-wars` | GCSE | shot | 420 | neither: :962 | generated | none: a shot | no | no question | 3 | no |  |
| `trig-worms` | GCSE | question | 3 | neither: :593 | generated | #qText | no | one element | 8 | no |  |
| `modular-battle` | GCSE | question | 51 | neither: :299, :307 | generated | #qText | no | one element | 8 | no |  |
| `surd-simplifier` | GCSE | question | 322 | neither: :447 | static | #question + #prompt (in div.q-card) | yes | several elements | 8 | no |  |
| `proportion-blaster` | GCSE | question | 11 | neither: :341 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no |  |
| `trig-identity-duel` | GCSE | question | 11 | neither: :295 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no |  |
| `standard-form-blitz` | GCSE | question | 317 | neither: :340 | static | #question + #prompt (in div.q-card) | yes | several elements | 8 | no |  |
| `simultaneous-solver` | GCSE | question | 59 | neither: :1187, :1272, :1383 | static | #system | yes | stem + step | 8 | no | stages 2 to 4 mark several steps of one system |
| `circle-theorem-spotter` | GCSE | question | 632 | neither: :586 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no | the diagram is an SVG; the text was distinct 8 of 8 |
| `probability-paradox` | GCSE | question | 34 | neither: :560 | static | #scenario + #question (in div.q-card) | no | several elements | 8 | no |  |
| `angle-ace` | GCSE | question | 61 | neither: :754, :771, :799 | static | #prompt | no | needs an item id | 8 | no | 5 texts in 8 ("Find angle x"): the diagram carries the question; two phases |
| `coordinate-geometry-dash` | GCSE | question | 15 | neither: :444 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no |  |
| `graph-transformer` | GCSE | question | 160 | neither: :800, :835 | generated | #eqTarget | yes | one element | 8 | no |  |
| `formula-unlocked` | GCSE | question | 202 | neither: :740 | static | #formulaDisplay + #targetDisplay | yes | several elements | 8 | no |  |
| `bearing-blitz` | GCSE | shot | 113 | neither: :286, :294 | generated | none: a shot | no | no question | 8 | no |  |
| `scale-factor-scaling` | GCSE | question | 21 | neither: :219 | static | #prompt | no | one element | 8 | no |  |
| `unit-converter` | GCSE | question | 527 | neither: :253 | static | #prompt | no | one element | 8 | no |  |
| `formula-forge` | GCSE | question | 360 | neither: :531 | static | #formula + #target (in div.q-card) | yes | several elements | 2 | no |  |
| `correlation-or-coincidence` | GCSE | question | 424 | neither: :596 | static | #labelX + #labelY (in #fig) | no | several elements | 8 | no | page holds `currentQ.id`, `q.id` |
| `chart-interrogator` | GCSE | question | 35 | neither: :978, :997, :1233 | static | #diagramTitle | no | needs an item id | 8 | no | 8 answers, 5 indexes, 2 titles: the chart and the phase carry the question; page holds `q.key` |
| `component-crusher` | GCSE | question | 1 | neither: :806, :823, :836 | static | #scenarioBox + div.sq-prompt | part | stem + step | 3 | no | sub-questions; 1 of 2 KaTeX renders in the prompt has no TeX annotation; page holds 45 `id:` literals |
| `expectation-station` | GCSE | question | 2 | neither: :819, :1004, :1128 | static | #contextText | no | stem + step | 6 | no | 6 answers on one context: three stages; page holds 120 `id:` literals |
| `better-value` | GCSE | question | 40 | neither: :1663 | static | #scenarioText | no | one element | 1 | no | page holds 90 `id:` literals |
| `given-that` | GCSE | question | 171 | neither: :1240, :1256, :1274, :1306, :1320 | static (read from source) | #dataVis + #questionText | no | stem + step | 8 | no | 8 answers, 4 scenarios; page holds `q.id` |
| `screening-room` | GCSE | question | 9 | neither: :727, :1024 | static | div.question-card | no | stem + step | 8 | no | 8 answers, 4 scenarios; page holds 70 `id:` literals |
| `estimation-engine` | GCSE | question | 198 | neither: :487 | static | #question | yes | one element | 8 | no |  |
| `linear-equation-solver` | GCSE | question | 164 | neither: :695 | static | the first div.work-line in #workCard | yes | stem + step | 8 | no | #workCard grows with each step; page holds `currentQ.id` |
| `whose-side-are-you-on` | GCSE | question | 534 | `question_id`: :855 | generated | #ask + the figure | yes | needs an item id | 8 | by hand (the id is the bank's own) | #ask repeats (2 texts in 8) |
| `its-a-sine` | GCSE | question | 75 | `question_id`: :1045 | static (read from source) | #ask + the labels in #fig | no | needs an item id | 1 | by hand (the id is the bank's own) | the given values are SVG labels; three steps on an item in All three |
| `core-maths-paper1` | Core | question | 210 | `question_id`: :807 | static | #qStem | no | one element | 8 | by hand (the id is the bank's own) |  |
| `core-maths-paper2a` | Core | question | 67 | `question_id`: :617 | static | #qStem | no | one element | 8 | by hand (the id is the bank's own) |  |
| `core-maths-paper2b` | Core | question | 150 | `question_id`: :571 | static | #qStem | no | one element | 8 | by hand (the id is the bank's own) |  |
| `core-maths-paper2c` | Core | question | 4 | `question_id`: :591 | static | #qStem | yes | one element | 8 | by hand (the id is the bank's own) |  |
| `tax-theft` | Core | question | 472 | neither: :1106, :1147 | generated | div.payslip + #stepInstruction | no | stem + step | 8 | no | 8 answers, 5 steps of one payslip |
| `stat-attack` | Core | question | 0 | neither: :1369 | static | #scenarioTitle + #scenarioContext + div.q-prompt | no | stem + step | 1 | no | steps on one table; page holds 36 `id:` literals |
| `growth-and-decay` | Core | question | 48 | neither: :829, :836, :849, :855 | static | the scenario (span.katex-display) + div.sq-prompt | yes | stem + step | 3 | no | sub-questions; page holds 45 `id:` literals |
| `test-the-claim` | Core | question | 3 | neither: :2010, :2014 | static | #scenarioPanel | yes | stem + step | 4 | no | six steps a scenario; page holds 48 `id:` literals |
| `differentiation-duel` | A-Level | question | 104 | neither: :956 | static | #qText | yes | one element | 8 | no |  |
| `integration-duel` | A-Level | question | 110 | neither: :982 | generated | #qText | yes | one element | 8 | no |  |
| `suvat` | A-Level | question | 23 | neither: :878, :993 | static | #scenario | no | one element | 8 | no |  |
| `curling-friction` | A-Level | question | 4 | neither: :292 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no |  |
| `force-resolver` | A-Level | question | 28 | neither: :239 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no |  |
| `moments-master` | A-Level | question | 0 | neither: :220 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no |  |
| `log-laws` | A-Level | question | 16 | neither: :1063, :1900 | static | #qText | yes | one element | 8 | no | Solve mode marks steps (not sampled); page holds `cur.id`, `it.id` |
| `binomial-blaster` | A-Level | question | 7 | neither: :252 | static | #question + #prompt (in div.q-card) | yes | several elements | 8 | no |  |
| `partial-fractions-duel` | A-Level | question | 0 | neither: :172 | static | #question + #prompt (in div.q-card) | yes | several elements | 8 | no |  |
| `proof-builder` | A-Level | question | 74 | neither: :441, :536, :570, :614 | static | #statement + #prompt (in div.q-card) | no | several elements | 8 | no | first mode only sampled |
| `normal-navigator` | A-Level | question | 17 | neither: :373 | static | #context + #prompt (in div.q-card) | no | several elements | 8 | no |  |
| `fermi-lab` | A-Level | question | 67 | neither: :675 | static | #questionText | no | one element | 1 | no | page holds 65 `id:` literals |
| `dimension-checker` | A-Level | question | 1 | neither: :153 | static | #prompt | no | one element | 8 | no |  |
| `factor-theorem` | A-Level | question | 9 | neither: :1158, :1371 | static | div.q-prompt | part | one element | 1 | no | 2 of 4 KaTeX renders in the prompt have no TeX annotation; page holds `q.id` |
| `boolean-blitz` | A-Level | question | 26 | neither: :941 | static | #questionExpr | yes | one element | 8 | no |  |
| `truth-will-set-you-free` | A-Level | question | 6 | neither: :814 | static | p.scenario-text | no | stem + step | 1 | no | a table of cells on one scenario |
| `cast-away` | A-Level | question | 143 | `question_id`: :1081 | generated | #ask | yes | stem + step | 1 | by hand (the id is the bank's own) | stages 1 and 2 mark two steps on a question |
| `complex-converter` | Further | question | 24 | neither: :925, :936, :1276 | static | #rGiven + #rTarget | yes | several elements | 1 | no | first mode only sampled; page holds `q.id` |
| `matrix-crunch` | Further | question | 22 | neither: :355, :362, :376, :387 | static | #matrix + #prompt (in div.q-card) | yes | several elements | 8 | no |  |
| `characteristic-quest` | Further | question | 0 | neither: :156 | static | #matrixDisplay + div.prompt (in div.q-card) | yes | several elements | 8 | no |  |
| `eigenvalue-extractor` | Further | question | 2 | neither: :155 | static | #eqDisplay | yes | one element | 8 | no |  |
| `eigenvector-engine` | Further | question | 62 | neither: :166 | static | #matDisplay + #prompt (in div.q-card) | yes | several elements | 8 | no |  |
| `six-sevens-bruv` | Resit | question | 4407 | neither: :839 | generated | #qline | no | one element | 8 | no | #qline shows the answer once marked ("4×10=40"); page holds `q.key` |
| `free-daily-pizza` | Resit | question | 699 | neither: :1096 | generated | #prompt | yes | one element | 8 | no | page holds `it.id`, `item.id` |
| `how-many-parts` | Resit | question | 92 | neither: :1583 | generated | #prompt | yes | one element | 8 | no | page holds 44 `id:` literals |
| `take-a-walk` | Resit | question | 29 | neither: :1332 | generated | #qtext + the labels in #figure | no | needs an item id | 8 | no | 7 texts in 8: the lengths are SVG labels; page holds `q.id`, `q.key` |
| `squared-squirrel` | Resit | question | 63 | neither: :930, :1026 | generated | #qtext | no | one element | 8 | no | page holds `q.id`, `q.key` |
| `its-just-base-60-bruv` | Resit | question | 111 | `question_id`: :846 | static (read from source) | #ask | no | one element | 8 | by hand (the id is the bank's own) |  |
| `i-found-a-mark` | Resit | question | 201 | neither: :482 | generated | #qtext | no | stem + step | 3 | no | 3 answers, 1 question: a mark a step |
| `who-ate-all-the-pies` | Resit | question | 57 | neither: :558 | generated | #qtext | yes | one element | 1 | no | the chart is an SVG; page holds `Q.key` |
| `venn-diagrams-again` | Resit | question | 23 | `question_id`: :1018 | generated | #ask | no | one element | 8 | by hand (the id is the bank's own) |  |
| `as-you-can-see` | Resit | question | 82 | neither: :691 | generated | #qtext | no | needs an item id | 1 | no | the chart (SVG) carries the data; page holds `Q.key` |
| `graph-sketcher` | unlisted | question | 0 | neither: :1136 | static | the scenario + div.q-prompt | yes | stem + step | 3 | no | sub-questions; page holds 45 `id:` literals |
| `glorious-gantt` | unlisted | question | 0 | neither: :969 | static | not sampled: the driver cannot start it | ? | not sampled | 0 | no | page holds 241 `id:` literals |
| `hc-factor` | unlisted | question | 3 | neither: :347 | generated | #qtext | yes | one element | 1 | no |  |
| `y-so-steep` | unlisted | question | 35 | neither: :649 | generated | #qtext | yes | one element | 1 | no | page holds `q.key` |
| `its-on-sale` | unlisted | question | 59 | neither: :512 | generated | #qtext | no | one element | 1 | no |  |
| `possibly-maybe` | unlisted | question | 10 | neither: :494 | generated | #qtext | no | one element | 1 | no | page holds `Q.key` |
| `i-dropped-my-ice-cream` | unlisted | question | 125 | `question_id`: :639 | static (read from source) | #ask | no | one element | 1 | by hand (the id is the bank's own) | box (a) and (b) on one item in stages 2 and 4 |
| `d-by-dx-why` | unlisted | question | 92 | `question_id`: :635 | static (read from source) | #ask | yes | one element | 8 | by hand (the id is the bank's own) |  |
| `3-gon-line-up` | unlisted | question | 32 | `question_id`: :650 | static (read from source) | #ask | no | needs an item id | 8 | by hand (the id is the bank's own) | #ask repeats (1 text in 8): the drawings carry the question |
| `regression-rumble` | withdrawn | question | 0 | no `question_answered` call | not read | holding page | no | no question | 0 | no |  |

`decode-question-ids.py` has one recipe, `sequence-solver` (`scripts/decode-question-ids.py:57-64`). The 15 own-id games have no decoder: 4 build the id from the bank position (`core-maths-paper1`'s `questionId`, `games/core-maths-paper1/index.html:679`), 1 from the number itself (`games/52dle/index.html:1552`), 10 pass the bank item's own `Q.id`, read by hand from the page or its `tools/<slug>/bank.py`.

### Not in the roster's numbered rows

| Page | Kind | Answers | Sends (line) | Stem | Notes |
|---|---|---|---|---|---|
| `the-6-ps/index.html` | question (not in `data/games.json` "games"; the report counts it as a question game) | 378 | neither: :1105 | `#qStem` (`the-6-ps/index.html:244`), not sampled | the item id is already on the page (`$('play').dataset.qid = q.id`, `:1060`); the call sends the topic in `filter_value` only |
| `games/the-perfect-prank/index.html` | the escape-room prototype (canon §11); its slug does not start `escape-`, so the report counts it as a question game | 7 | neither: :566, :579 | a lock, not a question | `question_index` is the count of open locks |
| `escape-rooms/assets/engine.js` (14 live rooms and `it-vengeance`) | room | 5,097 | neither: :804, :814 | a lock | each call already names its lock in `detail` (`detail: l.id`); the report measures rooms by escapes and attempts per lock (`docs/apps-script-endpoint.js:105`, `:175-185`) |

Rooms' answers: `big-school-begins` 1000, `canteen-hack` 196, `car-trap` 165, `christmas-tree-fiasco` 25, `comic-caper` 685, `hamster-heist` 718, `heatwave-mutiny` 213, `it-vengeance` 23, `kiln-disaster` 869, `library-jam` 233, `pe-shed-rebellion` 305, `prom-budget` 168, `rightful-king` 186, `roll-for-initiative` 50, `rugby-mud` 261.

## 4. Totals

### 4.1 Reach, by answers since 1 September (37,827)

| Group | Games | Answers | Share |
|---|---|---|---|
| Covered today (sends `question_id` or `question_text`) | 16 | 3,788 | 10.0% |
| Sends neither; stem is text in one element | 39 | 14,981 | 39.6% |
| Sends neither; stem is text in several elements | 30 | 8,634 | 22.8% |
| Sends neither; stem + step | 16 | 1,487 | 3.9% |
| Sends neither; needs an item id (screen text does not identify the question) | 11 | 2,559 | 6.8% |
| Sends neither; not sampled (`glorious-gantt`, unlisted) | 1 | 0 | 0.0% |
| The 6 P's (sends neither; item id on the page) | 1 | 378 | 1.0% |
| Not applicable: shot (`trig-wars`, `bearing-blitz`) | 2 | 533 | 1.4% |
| Not applicable: no question (`prisoners-dilemma`, `correct: null`) | 1 | 363 | 1.0% |
| Not applicable: rooms (the engine) and `the-perfect-prank` | 16 | 5,104 | 13.5% |
| No `question_answered` call (`constructions-lab`, `maffscards`; `regression-rumble` withdrawn) | 3 | 0 | 0.0% |
| **Total** | | **37,827** | **100%** |

So a stem-element mechanism could reach 69 games and 23,615 answers (62.4%) as it stands, 85 games and 25,102 (66.4%) if it also carries a step, and never the 11 games and 2,559 answers (6.8%) whose question is drawn, not written. With today's 10.0% and The 6 P's 1.0%, the ceiling for question ids of any kind is 84.1% of answers; the other 15.9% is shots, rooms and Prisoner's Dilemma.

### 4.2 The 97 that send neither, by bank

| Stem verdict | Static bank | Generated | Holds an item id or key already |
|---|---|---|---|
| one element (39; 14,981) | 23; 7,452 | 16; 7,529 | 18; 7,021 |
| several elements (30; 8,634) | 28; 8,335 | 2; 299 | 6; 1,365 |
| stem + step (16; 1,487) | 14; 814 | 2; 673 | 12; 749 |
| needs an item id (11; 2,559) | 7; 2,294 | 4; 265 | 4; 203 |
| not sampled (1; 0) | 1; 0 | 0 | 1; 0 |
| **All (97; 27,661)** | **73; 18,895** | **24; 8,766** | **41; 9,338** |

Each cell is games; answers. "Generated" is the group the contract calls "coverable only per item": their stems hash like any other, but no reading of the source can list their questions, so only a decoder that runs the page can name an id. Of the 8,766, `six-sevens-bruv` is 4,407 (78 facts) and `split-it` 1,151 (procedural).

KaTeX: of the 85 with a text stem, 33 hold KaTeX in it (5,040 answers), 50 none (20,052), and 2 (`component-crusher`, `factor-theorem`; 10 answers) have renders with no TeX annotation. Every other KaTeX stem sampled carried an annotation on every render.

### 4.3 Where 10 attempts a question is reachable

For the 85 question games with a static bank, answers since 1 September over the bank's distinct items (items from `extract-banks.py`, every level together; approximate, since a staged game marks more than once per item and `differentiation-duel`'s bank is 8 rules):

| Answers per item, three months | Games | Answers |
|---|---|---|
| 10 or more | 11 | 13,064 |
| 5 or more | 15 | 14,585 |
| 2 or more | 30 | 19,252 |
| 1 or more | 43 | 20,862 |

The 11: `like-terms-collector` (89.6), `factor-race` (53.8), `prime-or-composite` (33.6), `negative-number-line` (26.3), `think-of-a-number` (20.5), `four-quadrant-explorer` (15.2), `estimation-golf` (13.1), `differentiation-duel` (13.0), `formula-plug-in` (12.9), `circle-theorem-spotter` (11.5), `fraction-equivalence` (10.5). None of them sends an id today. Among generated games, `six-sevens-bruv` is 4,407 answers over 78 facts (56.5). The median static-bank game has 75 answers and 1.0 per item.

The email's "Hardest Questions" is yesterday's rows at 10 attempts an id (`docs/apps-script-endpoint.js:112`, `:218`, `:236`); the Dashboard's table is 7 days (`:1025`). At about 400 answers a day site-wide, a difficulty index (under 0.3, over 0.8) on 10 attempts is a rough signal for about a dozen games and unavailable for the rest whatever is built: a three-month or all-time window per id would be needed, which is a report change, not an analytics one.

## 5. Design assessment (on paper; nothing built)

### 5.1 What the survey rules out

- **A stem reader with no per-page line.** There is no shared selector: 42 different ones across 85 pages. A selector table inside `analytics.js` would be 85 entries of page knowledge in a shared file, silently stale when a page changes. A heuristic exists already, `scripts/audit-served.py`'s prompt rule (`scripts/audit-served.py:51-55`: walk up from the option group to the first ancestor with visible text, dropping score, timer and counter text), and its own docstring states it over- and under-counts (`:60-63`); that is acceptable for an audit and not for an id that must stay the same for months.
- **Hashing rendered KaTeX.** A `.katex` element's `textContent` is the MathML text followed by the HTML glyph text; it changes with KaTeX's version and options. The annotation (the TeX the page passed) is the stable source, and it was present on every stem sampled except in two games.
- **A static decoder for everything.** 24 of the 97 (8,766 answers) are generated; and for static banks whose stem is built by a formatter, a Python recipe must re-implement the formatter (as `sequence-solver`'s does for a join, `scripts/decode-question-ids.py:60-63`).

### 5.2 The mechanism that fits the measurements

One shared layer, two per-page declarations, chosen by what the page has:

**A. `question_id` at the call site where the page already holds an item id or key** (41 games and The 6 P's: 9,716 answers; plus the 11 "needs an item id" games, of which 4 are in the 41, where it is the only option). One line per call. Stable under wording fixes, which is what a difficulty history needs: a hashed stem changes its id when a typo is fixed. Cost: the line, and a decoder entry that is a lookup. For a staged game the id is `<item>:<step>`, as the rooms' `detail` does for hints (`lock:step`, `docs/apps-script-endpoint.js:38-39`).

**B. A marked stem for the rest** (`data-maffs-stem` on the element, or on each of several elements, read in document order and joined): `analytics.js`, when a `question_answered` call passes neither id nor text, reads the marked elements, replaces each `.katex` with its annotation text, and passes the result to the existing `questionHash` (`schools/assets/analytics.js:57-69`). No call site changes; one attribute per stem element. From section 4.2 this reaches the 49 games with a text stem and no id in the page (39 + 30 + 16 = 85, less the 36 of them that hold an id; 15,967 answers), or all 85 (25,102 answers) if A is not used.

Counted against the survey: A alone, on the 49 pages where it applies or is forced, covers 12,072 answers (41 games 9,338; The 6 P's 378; the 7 drawn-question games with no id yet, 2,356, which first need an id added). B alone covers 23,615 to 25,102. A where an id exists and B elsewhere covers every question game: 84.1% of all answers including today's.

A blunt ranking by value: the 11 games of section 4.3 and `six-sevens-bruv` are 17,471 answers, 46% of the total, and are the only places a 10-attempt index means much. Three of the 12 hold an id or key already (`six-sevens-bruv`, `think-of-a-number`, `formula-plug-in`), two are drawn and need one (`negative-number-line`, `four-quadrant-explorer`), and seven have a text stem. A first build on those 12 pages would deliver most of what the report can use; the other 85 can follow the warn list (`scripts/question-id-warn.json`, shrink-only) at no extra design cost.

### 5.3 The decoder

- **Static banks, own id (A):** extend `decode-question-ids.py` with a generic "bank item by id or position" reader on `bank_common` (it already reads a bank from source, `scripts/decode-question-ids.py:67-86`). No browser. Cost: small, shared.
- **Hashed stems (B) and generated banks:** a Chromium decoder that plays the game and records (id, stem) pairs is feasible: this survey's harness did it. Its limits, measured: the answer-lock driver reached 8 answers in 80 of 115 games and stalled after 1 in 21 (it is built to reach one wrong answer, not to play a round); `audit-served.py`, which plays to saturation, left 24 of 66 levels UNMEASURED (`docs/audits/served-2026-11.md:9-10`). So "harvest every pair for every game" is the expensive, unreliable form. The cheap form is **decode on demand**: the report lists at most 15 ids a day (`docs/apps-script-endpoint.js:218`); for each, play that game and level with new seeds until the id is seen. Expected sessions are about bank size over session length. A procedural generator's id may never recur; there the stem hash is the wrong grain and the id should be the template or type (`split-it`'s six modes), which is option A.
- The decoder's hash must stay equal to `analytics.js`'s, as `check-question-id.py` already proves for `sequence-solver` (`scripts/check-question-id.py:22-29`); B adds the KaTeX-to-annotation step to both sides and to that check.

### 5.4 Risks

1. **The stem changes before `mfg` is called.** Sampled at answer time, the candidate stem already held answer-dependent text in `factor-race`, `prime-or-composite`, `prime-factorisation`, `higher-power`, `six-sevens-bruv` (`#qline` reads "4×10=40"), `linear-equation-solver` and `percentage-flip` (9,729 answers together). A hash of that differs by the answer given. The mark must sit on an element that holds the stem only, and a check must prove it: the same id for a right and a wrong answer to the same question. This was not measured here (the harness answered once per question).
2. **Typed text.** `analytics.js` promises `question_text` is "never anything a student typed" (`schools/assets/analytics.js:53`), `check-question-id.py` fails a `question_text` that reads `.value` (`scripts/check-question-id.py:17`), and the privacy page says "Answers a student types are never sent" (`privacy/index.html:149`). An input's value is not in `textContent`, so a DOM read does not pick it up, but a page that echoes the typed answer into the stem element would feed it to the hash. Still never sent as text; but the static guard cannot see it, so the right-and-wrong check in risk 1 is also the privacy guard.
3. **Wording fixes break the history** for hashed ids (B), not for own ids (A).
4. **Collisions.** 32-bit FNV-1a over a few hundred stems per game is safe within a game (the report keys on slug, level and id, `docs/apps-script-endpoint.js:198`); the decoder already exits 1 on one (`scripts/decode-question-ids.py:17`).
5. **Stems that repeat by design** (`sequence-solver`'s `#prompt`, `distinctly-average`'s `#qPrompt`): marking the prompt alone merges questions. The check should fail a game whose sampled ids are fewer than its sampled questions.
6. **Gate cost.** B's check has to play every marked page in Chromium; the answer-lock play is 11 shards today (`scripts/check-answer-lock.py:3`). Riding on that play (one more assertion per game) costs less than a new line.

### 5.5 Privacy

No change is expected and none was found: under A and B the Sheet and GA4 receive what they receive now from the 16 games, a `question_id` that is the game's own label or `h` plus 8 hex digits; the text is not sent (`schools/assets/analytics.js:54`, `:72-80`). The privacy page already says "Which question was asked, as an anonymous code" (`privacy/index.html:149`). The one way this could become wrong is risk 2. Sending the stem text itself instead of its hash would remove the decoder entirely, and is new collection: Jon's decision, not assumed here.

## 6. Aa share per game in the daily report

**Yes, from the columns as documented, with no change to the Sheet or to analytics.** `EXPECTED_HEADERS` ends with `aa` (`docs/apps-script-endpoint.js:47-50`): on `game_started` only, `true` when the Aa font was on, `false` when the page has an Aa toggle and it was off, blank on a page with no toggle; `doPost` writes it (`:72`); `analytics.js` sets it (`schools/assets/analytics.js:84-97`, `:152-156`). Rows before the 22 November redeploy (2026-11-22-a) are blank. The report reads `game_started` rows already (`:179`, `:298`, `:579`) and reads no `aa` anywhere: no `col['aa']` exists in the file.

What it would take (an Apps Script change and Jon's redeploy; not done here):

- In the pass that counts starts per game, for each `game_started` row read `String(x[col['aa']])` as `rptMarked` reads `correct` (`:155-161`): `'true'` adds to on and to known, `'false'` to known, anything else to neither. Share = on / known. A page with no toggle then has no share, not 0%.
- A threshold, as the other tables have (`RPT_MIN_GAME_ANSWERS` 30, `:111`): yesterday's starts per game are too few for a share; the 7-day window the Dashboard uses fits better.
- A guard for a Sheet without the column, as `question_id` has (`col['question_id'] === undefined`, `:195`).
- Rooms: a returning visit sends `game_started` with `detail` "resumed" (`:568-579`); count fresh starts only, or one student is counted once per visit.
- A test in `scripts/test-apps-script-report.py`, and the mirror's `SCRIPT_VERSION`.

What it would measure: the font's state at the moment a game starts, per start, not per student (no student is identified). A student who turns Aa on after starting is counted off for that game.

## 7. Decided for you, and open

- **No line added to `docs/audits/REGISTER.md`.** The contract asks for one; the file is generated by `scripts/audit-register.py` from the findings files, lists findings and not audit reports, and "No PR edits REGISTER.md" (`scripts/audit-register.py:25-26`; the file's first line). Main's regeneration would remove a hand-added line. This report is in `docs/audits/` beside the others.
- **Unlisted games are in the table** (9 rows, 356 answers), marked `unlisted`: they send events from their URLs.
- **Not measured:** levels and modes beyond the first; whether a stem's text is identical for a right and a wrong answer (risk 1); the 21 one-sample games' distinctness; `glorious-gantt`.
- **For Project Claude:** whether the build is A-then-B (recommended above), and whether it starts with the 12 high-volume pages; whether the report gains a longer window per id (section 4.3), without which most games never reach 10 attempts.
