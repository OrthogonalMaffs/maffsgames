# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## VOICE-INSTRUCTION: record Lend Me a Fiver's instruction line in the teacher's voice (lane: home; tier: Small; next home item when Jon is at his PC, todo 3.22)

What: Jon, 21 Dec 2026: the instruction "Push the beads, then press the tick." must be in the recorded voice, not the device voice. Do todo 3.22 as written: generate it as a teacher-mood line with tools/voice/generate.py, add it to the generator's strings, drop the exemption in verify-lend-me-a-fiver.py's check_lines. Jon signs in to Google for the tool and signs out after (the sign-out command as last time). One line, so the spend is pennies.

## UPDATES-DATE: an /updates/ line carries the date its PR merges (lane: home, owns AGENTS.md; tier: Small; next)

What: Jon, 21 Dec 2026, 17:12 ("both please"). Three PRs written on 20 Dec merged after midnight (#1197, #1198, #1200), so their /updates/ lines said 20 Dec and today's changes looked like yesterday's; Project Claude corrected the three dates by hand. Add one AGENTS.md rule (at most 300 bytes; reason and history in canon §12): "Before merge-pr.py, the merging agent sets the PR's /updates/ line to the UK date of the merge, keeping its month section right." If a small, local check can catch a line dated before the PR's own first commit, add it to check-updates-months.py with a planted fault; if not, say so in the PR. Done when: the rule is in, check-context-size.py passes, merged.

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


## XMAS-CARD: Jon's Christmas card on the home page until 1 January (lane: home; tier: Small; now, before other home items)

What: Jon, 20 Dec 2026, 16:25: "keep that on there until January 1st please. It can be a little card above essentials, not more than half the width of the current essentials one." (1) A small card on the home page (index.html) directly above the Essentials panel (the FEATURE PANELS block, around line 439), at most half the Essentials panel's width at every screen size (full width on a phone is fine only if half would be unreadable; then say so in the PR), in the portal's look (Outfit, white surface, navy and teal; no emoji). The card holds the heading "Merry Christmas from MaffsGames", the personal message and its sign-off, and a link "The Maths of Christmas →" to a new page /christmas/ holding the rest. (2) /christmas/ carries the whole text below, verbatim, in the site's page look, with noindex, and links to /games/fermi-lab/. (3) Both disappear on 1 January 2027 by themselves: the card renders only while the UK date is before 2027-01-01 (one date constant), and /christmas/ then shows one line, "Christmas is over. See you next year." with a link home. Add a docs/todo.md row XMAS-REMOVE (home, January 2027): delete the card, its date code and /christmas/ (dead code goes). No new data collection; no analytics events beyond the page's existing ones. A dated /updates/ line: "20 Dec 2026: a Christmas message on the home page, with the maths of the Twelve Days of Christmas."

Text (Jon's, approved 20 Dec 16:25; "**" marks bold; keep the line breaks):

Card:
Merry Christmas from MaffsGames
To every teacher who shared us with their department, and every student who answered a question they were dreading: thank you. Get some rest. The maths will still be here in January, and so will we.
Jon

/christmas/ page:
The Maths of Christmas: what did True Love actually send?
Each verse repeats every gift before it, so by day twelve you've received **364 gifts**, including **184 birds** and **12 pear trees**.
**What it costs.** An American bank prices the song every year. Buying all 364 gifts in 2026 comes to **$223,602.76**, about **£167,000**. The ten lords a-leaping are the dearest, at around $17,000 a set. They're not cheap to leap.
**Where you'd keep the birds.** Since 2024, anyone keeping birds in Great Britain must register them with the government's Animal and Plant Health Agency, even a single pet hen. You'd be filling in the form for 50 or more. The legal minimum for a free-range hen is 4 m² of outdoor space each. At that rate the 184 birds need **736 m²**, nearly three tennis courts. The swans would also like a lake.
**About those swans.** Wild mute swans are protected by law, so you can't just keep them. And the King can claim any unmarked mute swan on open water. Your 42 swans may be his.
**How heavy is a pear tree?** We couldn't find anyone who has weighed one, so we estimated it: a trunk about 40 cm across and 3 m tall, plus branches and roots, at roughly a tonne per cubic metre of fresh wood. That's **about a tonne a tree**, so **12 tonnes of pear tree** over the twelve days.
**How did it arrive?** The song was first printed in the 1780s, when a horse and cart might carry a tonne. That's a cart a day just for the trees, with the geese walking behind. Today you'd need a lorry, and a very patient driver.
How many carts, exactly? That's a Fermi question: break it into steps and estimate each one. [Try one in Fermi Lab →] (link to /games/fermi-lab/)

Done when: the card shows above Essentials at 1366 px and 375 px with screenshots in the PR; a test with the date set to 2027-01-01 shows no card and the closing line on /christmas/; phone fit and the home page checks pass; merged; Jon looks once on the live site.

## BRACKET-INTRO-KEYS: The Bracket Factor introduces its judges; Casio-style power keys (lane: home; tier: Shared; next, before The Bracket Factor is listed)

What: Jon, 20 Dec 2026, 15:34-15:36, after playing it. (1) The judges are never introduced: on the start screen show the three judge cards (as in play) with one line under each, Jon-approved, verbatim: BRENDA "Cries at everything. Especially brackets."; DAVE "Says 'mate' a lot. Knows his factors."; CALC "A calculator. Was told this was a singing contest." Fix the start text's out-of-date "with x² and brackets on the phone keypad" (the keys now show on every device). (2) The key row under MaffsExpr's box (schools/assets/expr-input.js, QKEYS) becomes x², x^□ (a power key: inserts ^ and leaves the cursor for the exponent, labelled as Casio does, x with a small box), ( and ); the x key goes (a keyboard types x). (3) Every power and algebra key, in that row and in MaffsKeypad's algebra row (schools/assets/keypad.js), looks like a Casio fx-83GT key: charcoal rounded key, white label, a slight raised edge; one shared style in the components, not per page. The phone keypad keeps its x key (it is the only way to type x there) and gains x^□. Update the squared-answer hint to "For x squared, press x² or type x^2." unchanged in meaning, adding the power key only if the hint would mislead.
Done when: verify-hc-factor (or its renamed verifier), the expr-input and keypad checks pass with a plant for the missing x^□ key; screenshots of the start screen and both key rows (1366 px and 375 px) in the PR; Project Claude approves (Shared); Jon looks once more, then lists it. No /updates/ line (unlisted).

## CLOUD-FOREGROUND: the cloud lane never leaves a PR waiting on a background watcher (lane: home, owns AGENTS.md; tier: Small; next)

What: Jon, 20 Dec 2026, 19:42 ("yes please"). Twice the cloud lane's background merge watcher stopped when its session went idle, and a green PR sat unmerged (#1166 lost 11 hours, with BEAD-NUDGE behind it). Add one AGENTS.md rule (at most 300 bytes; reason and history in canon §12): "The cloud lane watches every merge in the foreground (merge-pr.py --watch) and does not end a turn or go idle with its PR unmerged; a background watcher dies with an idle session." Done when: the rule is in, check-context-size.py passes, merged.

## CALC-SKILLS: a Calculator Skills section, phase 1 (Casio ClassWiz CW; Table mode, Statistics mode, set-up checks) (lane: home; tier: Medium, a new section and its own simulator; after SPEC-GAP-QUESTIONS, before more QUESTION-ID-BUILD batches)

What: Jon, 20 Dec 2026, 19:46-19:58: the next big build. "So many students don't own a scientific calculator, borrow one from the maths dept on exam day and don't know how to use it well"; Table mode and Statistics mode matter most on the calculator papers. A section, not one game: the student picks their calculator from a list, we talk them through using it, and link to Casio's official user guide (a link to Casio's own page, never a copy on our site: Casio's manual terms allow one printed copy for personal use only).
- No emulator: Casio's ClassWiz emulator is licensed per user on ClassPad.net, so it cannot be embedded or hosted. We build our own simplified on-screen calculator that responds only to the presses each walkthrough needs. Our own drawing: key labels and their positions in the grid so a student can find them on the real one, but no Casio logo, product photo or copy of Casio's artwork or casing.
- Page /calculator-skills/ (light theme, portal look): "Which calculator have you got?" with each model's name as printed on the case. Phase 1: fx-83GT CW and fx-85GT CW (one set, same keys). Phase 2 (a later item): fx-83GT X / fx-85GT X and the older fx-83GT PLUS / fx-85GT PLUS (still common in department boxes; Jon has an fx-85GT PLUS at home to check against, 20 Dec 2026). Jon checks the CW walkthroughs on an fx-85GT CW at college, so phase 1 is checked when term starts in January. Each model's page links to its official Casio guide (fx-83GT CW/85GT CW: https://support.casio.com/global/en/calc/manual/fx-83GTCW_85GTCW_en/). No fx-991 models (Jon, 20 Dec 2026: a £40 calculator resit students rarely have, and one he cannot check).
- A shared simulator schools/assets/calc-sim.js: a keypad and a simple screen; a walkthrough is data (steps of: what to press, the key it expects, what the screen should show, one plain line of why). A wrong key says "Not that one: look for ..." and highlights where it is; nothing is scored there.
- Phase 1 topics, each a walkthrough then practice:
  1 Set-up check before any calculator paper: Math input/output, degrees (the D at the top), and resetting the set-up a previous user left; how to tell radians are on.
  2 Table mode: a table of values for f(x) with Start, End and Step (links to Maffs It, Then Plot It); and f(x) and g(x) together.
  3 Statistics mode: mean and standard deviation of a list; then from a frequency table (turning the Frequency column on); reading x̄, n and Σx.
  Practice: 10 questions a topic from a generator with a fixed seed (at least 40 a topic), every answer computed: the student works it on the simulator (or their own calculator) and types the answer, marked by MaffsAnswer.
- Correctness: every key sequence and screen must match Casio's official manual for that model; each walkthrough cites the manual section it follows in a comment. Jon checks each walkthrough on a real calculator before the section is listed (it merges unlisted).
- Standard events (game_slug calculator-skills, mode = model + topic, question_id), no new collection.
Done when: merged unlisted (no /updates/ line till listed); a verifier checks every walkthrough's steps are complete and every practice answer is recomputed; phone fit passes (the keypad usable at 375 px); screenshots in the PR; a decisions.md line asking Jon to check each walkthrough on his own calculator, listing which models need checking.

Update (Jon, 21 Dec 2026): Jon has bought a second-hand fx-85GT X (the older ClassWiz, SHIFT SETUP menus), so phase 2's X walkthroughs can be checked at home as well as the CW at college in January.

## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)

## MAFFSEXPR-V2: MaffsExpr reads more letters and powers, ready for the next games; no other game adopts it yet (lane: home; tier: Shared; after GAME-WIDTH)

What: Jon, 16 Dec 2026, 19:39: "we build maffsexpr but we don't use it until HC is fully ready to launch". This widens the shared reader only; no game other than The HC Factor uses it until Jon lists The HC Factor.

```
MAFFSEXPR-V2. Home lane, Shared tier (schools/assets/expr-input.js is shared): stop at Gate green for Project Claude's review in decisions.md. After GAME-WIDTH. From Project Claude, 16 Dec 2026; Jon approved 19:39. Model: Sonnet, effort high.

TASK: Widen MaffsExpr so the next games can use it (Sequence Solver's nth term, Index Laws, Like Terms Collector): any lowercase letters, several letters in one answer, and whole-number powers including negative ones, with The HC Factor's behaviour unchanged and no other game adopting it.

ROOT CAUSE: MaffsExpr v1 (schools/assets/expr-input.js, header lines 15-18, MAXDEG = 3 at line 41, the letter refusal at line 107) reads one letter, powers up to 3 and whole-number coefficients, with a dense one-variable polynomial inside, so nth terms in n need only the existing option but Index Laws (x^7, 6x^7, a^-2 x a^5, from games/index-laws/index.html) and Like Terms Collector (3a + 2b) cannot be typed at all.

CLASS CHECK: Architectural: one shared reader widened in one place, with one representation (terms as letter-power maps) every game will share, rather than each game parsing its own answers.

EXACT CHANGE:
1. Inside: a sparse polynomial, a map from each monomial (letters with whole-number powers, negative allowed) to its whole-number coefficient, used for value comparison. v1's dense poly is still returned unchanged for a one-letter caller, so The HC Factor reads exactly what it reads today.
2. Options: mount(host, {letters: ['x'] (default) | ['n'] | ['a','b'] | 'any', maxPower: 3 (default) up to 12, negativePowers: false (default)}). Defaults reproduce v1 exactly. A letter not allowed still gets "Use x as the letter." (or the list, "Use a or b.").
3. Grammar additions, only when the options allow them: several letters and products of them (3ab, a^2b, 2xy); powers to maxPower; negative powers typed x^-2 or x^(-2) and read back as x^{-2}; implicit multiplication between letters. Decimals, division, fractional powers, roots and functions are still refused with a reason (they come with the game that needs them).
4. mark() forms: the v1 forms unchanged; new 'simplified' (one term per monomial, coefficients collected, each letter once per term with its powers added, any order of terms and of letters within a term), which Index Laws' "simplify" answers need. Value first, then form, exactly as v1.
5. Read-back TeX from the tree, letters in alphabetical order within a term, highest total power first.
6. scripts/test-expr-input.py: every v1 case unchanged and passing (The HC Factor's answers typed four ways each); new cases for each option and form (nth term 3n + 2 with letters ['n']; x^3 * x^4 -> x^7; 2x^2 * 3x^5 -> 6x^7; a^-2 * a^5 -> a^3 with negativePowers; 3a + 2b + a -> 4a + 2b); plants caught: a v1 caller seeing a letter it did not allow accepted; x^2 y read as x^(2y); a^-2 read as a^2; uncollected a + a accepted as 'simplified'.
7. Canon §12 MAFFSEXPR-V2 and the header comment updated. No /updates/ line (nothing a student sees changes).

DO NOT TOUCH: any game page, The HC Factor included (its behaviour must be identical); keypad.js (a letters keypad comes with the first game that needs it); docs/queue/ beyond the lane's own lines.

SUCCESS CONDITION: the test passes with every v1 case unchanged and every plant caught; The HC Factor's verifier and play-through pass untouched; Project Claude's approval in decisions.md; merged on green.

STOP IF: keeping v1's output identical for The HC Factor turns out impossible with the new inside (report what differs); a check still fails after your second fix; a push is refused.
```

Adoption (Jon, 19:39): Sequence Solver's nth term, Angle Ace's typed angle, Index Laws, The 6 P's and the number-box games are queued only after Jon lists The HC Factor.

## MAFFS-IT-PLOT-IT: build "Maffs It, Then Plot It, Bruv", merged unlisted (lane: cloud; tier: Medium, new game on shared parts; after BEAD-NUDGE and CALC-ELEVEN)

What: Jon's decisions, 1 Dec 2026, go-ahead 20 Dec 2026, 19:44 (todo row MAFFS-IT-PLOT-IT). AQA/Edexcel GCSE A12 (graphs of linear, quadratic, cubic and reciprocal functions) and A14 (real-life graphs). The resit skill: complete a table of values, plot the points, read the graph.
- Page: games/maffs-it-then-plot-it-bruv/index.html, light theme (levels KS3 and GCSE, keys ks3 and gcse, one level of content, no picker; the Bruv strand's pattern), the standard header and site bar, the large-screen layer from the start (canon §7.5.9). Graph drawn with the shared plot.js (schools/assets/plot.js), never a new plotter.
- Each question, three steps: (1) the table: 7 x-values (−3 to 3, or the reciprocal's set below) with 2 or 3 y-values given and the rest typed (MaffsKeypad on a phone, marked by MaffsAnswer as exact integers); (2) plot: tap the grid to place each point, snapped to grid intersections; each point checked against its table pair; a wrong point says which column; (3) the game then draws the line or curve through the points (never the student), and asks one question read from the graph, answered to within half a small square (the accepted interval stored in the bank, as As You Can See does).
- Stages, each its own mode and board (stage-1..stage-4), 6 a run, easiest first, from a generator with a fixed seed (schools/assets/plot-it-gen.js), at least 48 items a stage, every value computed:
  1 Straight lines: y = mx + c, m in ±1, ±2, ±3 (and ½ only where every table y is whole), c from −5 to 5. Read-offs: y at a given x, x at a given y, where it crosses the y-axis.
  2 Quadratics (Foundation): y = x², y = x² + c, y = x² + bx + c with roots or turning point at whole or half numbers, and y = −x² + c. Read-offs: the roots ("solve x² ... = 0"), the turning point, y at a half-number x.
  3 Higher: cubics (y = x³, y = x³ + c, y = x³ − kx with whole values on −3..3) and reciprocals y = k/x with k in 6, 12, −6, −12 and x in ±1, ±2, ±3, ±4, ±6 where whole (no x = 0; the table says why). Read-offs: y at a given x, x where y equals a value, and for k/x "what happens near x = 0?" as one of three options.
  4 Real life: taxi fares and phone plans (linear, with a fixed charge), conversion graphs (miles and km, pounds and euros, using exact stated rates), and a ball thrown up (h = 20t − 5t², t from 0 to 4). Read-offs in context with units.
- Named slips, each with its own line and the working: (−2)² taken as −4; −x² taken as (−x)²; m times a negative x with the sign lost; k/x with the sign lost for negative x; a point plotted as (y, x); a point one square out. Feedback shows the correct row of the table first (Jon's rule: the teaching line before any joke).
- Calculator: not allowed in every stage (the numbers are chosen for it); calc badge "not allowed".
- No clock; a point for each step right first time; the standard four events with question_id from the start; leaderboards per stage.
- Personality: none yet. Leave one LINES list empty for Jon to write after he plays it (build before lines, as d by dx).
- Verifier scripts/verify-maffs-it-then-plot-it-bruv.py (in CI): recomputes every table value, every read-off and its interval from the formula; planted faults for each named slip and a read-off interval that misses the true value.
Done when: merged unlisted (roster Unlisted section, no /updates/ line, not on the portal or /essentials/); verifier and phone fit pass (tapping points must work at 375 px: the grid's tap targets at least 44 px, scrolling the graph if needed rather than shrinking them); screenshots of each stage at 1366 px and 375 px in the PR; a decisions.md line with the link for Jon to play.

## POSSIBLY-MAYBE-PYTHAGORAS: Pythagoras the hamster's lines in Possibly, Maybe (lane: cloud; tier: Small; after MAFFS-IT-PLOT-IT)

What: Jon, 10 Dec 2026, wanted a character who is cute but gets everything wrong; chose Pythagoras the hamster (The Great Hamster Heist). Lines approved by Jon, 21 Dec 2026, 09:34, verbatim below. One line sits above the game's own "Correct." or named-slip line; the teaching line after it is unchanged. Right and wrong lines one at random, no repeat in a run. Words only (no picture) until Jon says otherwise. Done when the lines show as placed below on a phone and a laptop, Next still above the fold (phone-fit), and the verifier checks each line appears where it should. The game stays unlisted.
Start screen: Hello. I'm Pythagoras. I'm 142% sure I'm good at this.
Stage intros, above the worked example: 1 Probability goes from 0 to 1. I usually go to about 7. | 2 The chance I escape today is 0.9, so the chance I don't is 0.1. Somehow it keeps being the 0.1. | 3 I listed every outcome. Sunflower seed. That's the list. | 4 I spun a spinner 10 times. I'm expecting to win 11. | 5 I climbed a tree diagram once. Fell off at the second branch.
Right: I was 142% sure you'd get that. | Sixty per cent of the time, that works every time. | I'd give that a probability of 2. | Called it. Probably. | That's going in my cheek pouch. | Right! I knew that, eventually. | Even I got that one. Not first time, but even I.
Wrong: Ooh. I'd have said the same. That's bad news for you. | Don't worry. I've been wrong 0.7 times today already. | Not quite. Mine was wronger, if that helps. | Close. Hamster close. Which isn't very close. | I blame the spinner. Spinners are shifty. | Nearly. Have a seed and look at the working.
Results (out of 10): 10 Ten out of ten. I didn't work out the chance of that, but well done. | 7-9 Very good. Better than me, and I've been practising since lunch. | 4-6 Not bad. Have another go and I'll keep quiet. Probably. | 0-3 Tough stage. Same again? I'll hold the seeds.

## PERCENTAGE-FLIP-ART: Percentage Flip's cover shows two cards, not one sheet (lane: cloud; tier: Small)

What: redraw the cover so the two front cards are clearly two cards (an edge, a gap or an offset), in the new look's colours. Artwork only; the game is unchanged (docs/todo.md row PERCENTAGE-FLIP-ART). Unblocked 18 Dec 2026, 14:07: Jon approved the new picture (four separate cards on the table, filled a quarter, a half, three-quarters and full). It is on branch art/percentage-flip, sized: docs/art/covers/percentage-flip.webp (1200x630) and -600.webp, source at docs/art/percentage-flip/cover-source.png. Take those three files from the branch's head only (earlier commits on it hold a rejected picture), regenerate anything derived from the cover the way other covers are, and close the todo row.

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

## SPEC-LINKS: the spec map claims only what the games test (lane: home; tier: Small)

What: Jon, 20 Dec 2026, 13:15-13:16, from SPEC-CLAIM-AUDIT (docs/audits/spec-claim-audit-2026-12-20-sp1.md). In both spec-map pages (spec-map/index.html and schools/spec-map/index.html, or their one source if generated), and anywhere else the same claims are stored: remove Trig Worms and Trig Wars from A-Level E1–E7; remove Fraction Snap from GCSE N2; remove Probability Paradox from A-Level I1–I3; add Chart Interrogator (its A-Level level) to A-Level I1–I3. The GCSE G20–G21 links for Trig Worms and Trig Wars stay.
Done when: check-spec-mapping.py passes; the five changes are live; a /updates/ line ("The spec map now links only games that test each point."). Add a docs/todo.md row SAMPLING-GAME (idea, no lane yet): nothing on the site tests sampling (A-Level I1, also Core Maths); a short game, "how was this sample chosen, and what's wrong with it?", for Jon to consider.

## SPEC-GAP-QUESTIONS: six games gain the questions their spec links claim (lane: home; tier: Medium, one game a PR; after SPEC-LINKS)

What: Jon, 20 Dec 2026, 13:15: "add questions" where the game can carry the topic. Each game gets a new round or mode in its own style, at least 20 questions, every answer computed (fixed bank written by a generator script or generated in the page), checked by the game's verifier (add one where the game has none), wrong options named slips, explanations showing the working, KaTeX notation. Merged as part of the game; Jon plays each before its next listing review.
1. differentiation-duel (A-Level Q4): kinematics by calculus: given s(t) find v(t) or a(t), v or a at a given t, when the object is at rest; polynomial s(t) only.
2. suvat (A-Level Q4): "Does SUVAT apply?": constant or varying acceleration from a description or an a(t); when it varies, find v by integrating a(t) with an initial condition.
3. fraction-equivalence (GCSE N10–N11): the yes/no mechanic across forms: fraction against decimal or percentage (3/8 and 0.375; 2/5 and 40%; recurring 1/3 and 0.3 recurring shown properly), with near-miss pairs (3/8 and 0.38).
4. given-that (Core §3.9): expected frequency on its frequency trees and two-way tables: "of N people, how many would you expect to ...", whole-number answers.
5. normal-navigator (A-Level L1–L3): a hypothesis-testing stage for a normal mean: hypotheses (one- or two-tailed, the wording says which), the test statistic or the probability, compare with the significance level, conclusion in context. Calculator as the game has now.
6. probability-paradox (GCSE S4.3): in Fallacy Spotter, averages that mislead: a mean pulled by an outlier, median against mean, an average of averages; the student names the fallacy and the fairer average.
Done when: each PR's verifier passes with planted faults; the audit's NONE for that claim would now read FULL or PARTIAL; a /updates/ line per game; roster row question counts updated.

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
