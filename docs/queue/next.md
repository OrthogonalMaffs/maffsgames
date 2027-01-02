# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## UPDATES-PLAIN: What's changed says what changed, never what the artwork looks like (lane: home; tier: Shared; one small PR; Project Claude, 2 Jan 2027)

Why: Jon, 1 Jan, 20:24, on the Prime or Composite entry: "not really the wording we should use". Yes to this wording and rule, 2 Jan, 07:58. Cause: the rule asks for plain words but not whose point of view, so each look PR described its own scenery.
When: after #1447 merges, because it adds lines to the same list. If #1447 is not in by 12:00 on 2 Jan, go first, and #1447 takes main in.
1. **/updates/, January, Changed.** Replace every 1 Jan entry about a game's look (the thirteen now there, and #1447's four) with the two below, game names linked, in this order. Keep the 1 Jan entries that are not about a look.
   - "**1 Jan 2027: A new look for these games.** Each one is now set somewhere that suits it. The questions and scoring are the same, and the Aa button still gives you the plain version: Prime or Composite, Factor Race, Some Thingies, Whose Side Are You On?, Maths Court, Bearing Blitz, Decimal Detective, Four Quadrant Explorer, 3-gon Line-up, It's Just Base 60, Bruv, Maffs It, Then Plot It, Bruv, Screening Room, It's on Sale!, The Bracket Factor and Seven Bridges." Add #1447's four games if they are live.
   - "**1 Jan 2027:** Every run of Seven Bridges now ends with Euler's original puzzle, the seven bridges of Königsberg. Once you've answered a puzzle, the map turns into a graph, so you can see the maths behind it."
2. **Fixed:** "**1 Jan 2027:** In Maths Court, the "Exit game" button is easier to read."
3. **2 Jan, Changed.** One entry in place of the separate ones about working after a right answer: "**2 Jan 2027:** These games now show you the working after a right answer too, and wait until you press Next:" and then every such game, linked. Keep Probability Pioneer's own entry, and Tax Theft's second sentence as its own entry. A later PR of the same kind on the same day adds its games to this entry.
4. **Some Thingies, 2 Jan:** "**2 Jan 2027:** In Some Thingies, the pictures in Stage 4 are bigger on a big screen."
5. **The rule.** In AGENTS.md's existing /updates/ bullet (not a new one): say what changed for the person playing or teaching, in one or two sentences; never describe the artwork; the same kind of change on the same day shares one entry. Reason in canon §12. Keep AGENTS.md under its warning size.
6. **docs/rules/project-claude.md, Design:** it still says games above GCSE are dark and the portal is white and navy. Make both match canon §7.5: one cream palette for every game (Jon, 11 Dec 2026), and the front pages from site.css.
Limits: no other month, no game page. Every claim in an entry stays true of the live game.
Done when: check-updates-months.py and check-context-size.py pass, and every game named links to its page.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 1 FEEDBACK-TEACHES (next batch of 8, one PR; Project Claude, 29 Dec 2026); 2 EXIT-CONTROL (next batch); 3 SCREEN-READER step 2 (next batch of 5-8 games off scripts/screen-reader-warn.json, the pages failing (b) or (c) first; no batch that needs the 45 draft diagram labels, which wait for Project Claude's review). BACK-LINK-CLASS is merged (#1275); ANALYTICS-FIELDS and QUESTION-ID-BUILD have nothing left that a night run can build (27 Dec 2026).
First (Jon, 29 Dec 2026): if a cloud session is already working, the run stops at once; the test is in the scheduled task. BIG-FIRST (decisions.md, 29 Dec) binds the run: no small PR merges while a big one is open. Rules: Small or Medium items only, from this list only. A batch item (FEEDBACK-TEACHES, EXIT-CONTROL, SCREEN-READER, ANALYTICS-FIELDS, QUESTION-ID-BUILD, AA-COMPACT) is claimed per batch, as EXIT-CONTROL's item says, and claimed slugs are skipped. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## In progress (home)

## TYPE-READY: when it is time to type, the cursor is already in the box (lane: home; tier: Shared for PR 1, Medium for PR 2; before CALC-SKILLS-2; Project Claude, 31 Dec 2026)

Why: Jon, playing RTFQ (listed), 31 Dec, 16:20: "having to click into the answer box for part 2 of a question is not required. this should automatically happen"; the same in But What If He Walked ON the Bus? at 16:04. On a computer, a typed step appears and nothing is focused, so the student has to click before typing.
Class: each game does this itself or forgets to. Pages that take a typed answer and have no focus() call: rtfq, walked-on-the-bus, its-all-greek-to-me, quadratic-factoriser, fermi-lab, gradient-hunter, growth-and-decay, stat-attack. Others have one call and may miss a later step. So the rule goes in the shared code.
PR 1 (Shared): MaffsKeypad.mount(), which MaffsCalc also uses, puts the cursor in its first target once the step is on screen, only with a mouse or trackpad (on touch it stays as now: read-only, never focused, no system keyboard). preventScroll, so the page never jumps. Not if the box is hidden, disabled or already answered, and never taken from a box the student is already typing in. The Enter or click that opened the step must not mark it. RTFQ's second step is right in all four stages, its fraction boxes and Stage 4's calculator included.
PR 2 (Medium): the pages above that do not use the shared keypad, and any page the check finds.
Check (in PR 1): the answer-lock driver already plays every game; where a step is waiting for typing on a mouse device, document.activeElement is one of its boxes. A warn list for PR 2's pages that only shrinks; a plant.
Limits: no marking, wording or layout changes. A box that is optional, or a table where the student chooses the box, is not focused for them.
Done when: both are merged and the warn list is gone; an /updates/ line for the listed games.

## CALC-SKILLS-2: Calculator Skills for the fx-83GT PLUS / 85GT PLUS and the fx-83GT X / 85GT X (lane: home; tier: Medium, one PR a pair; after TYPE-READY, before more driver gaps; Project Claude, 31 Dec 2026)

Why: a big build Jon asked for (20 Dec 2026) and phase 2 of docs/todo.md's CALC-SKILLS row. /calculator-skills/ is live but unlisted, and has only the CW pair, whose calculator is at college until term starts. Jon has the fx-85GT PLUS at home and has bought an fx-85GT X, so these are the ones he can check now.
What: PR 1 the PLUS pair, PR 2 the X pair. Each gets its own entry in MODELS (schools/assets/calc-skills-data.js), its own drawn key layout in calc-sim.js (make LAYOUT per model, one simulator, never a second copy), and the same six walkthroughs as the CW: set-up check, clearing a previous user's settings, a table for f(x), f(x) with g(x), a list, a frequency table. If a model has no such feature, leave that walkthrough out and say so in the PR; never invent keys. The practice questions are shared, not copied.
Correctness: every press and screen follows Casio's official UK guide for that model, named in `source`, with a link to Casio's own page. If the guide cannot be reached, stop and write decisions.md; do not write key presses from memory. `verified:false` until Jon has pressed every key.
For Jon, with each PR: a short plain checklist, one line per press and what the screen should show, that he can tick off at the calculator.
Limits: unlisted; no Casio logo, photo or casing; no fx-991 models; the CW walkthroughs unchanged.
Done when: both are merged, the checklists are in docs/queue/decisions.md, and the todo row says what is left (Jon's checks, then listing).

## SETTINGS-FIVE: the five most-played plain games get a place of their own (lane: home, by exception; tier: Medium, one game a PR; its first game, like-terms-collector, straight after TYPE-READY so Jon can judge a finished one; the other four after CALC-SKILLS-2's first PR and before GREEK-LINES; the driver-gap batches fill gaps and never go ahead of any of these; Project Claude, 31 Dec 2026)

Why: Jon, 31 Dec, 19:20: "alot of the stuff that is played by the core audience needs a feel of its own please ... lets build it please". Mock-ups: branch art/five-settings-mockup, docs/art/mockups/five-settings.png and .html (?k=1 to 5); reference only. BUS-REPLAY item 12's rules hold for each: real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next in place, CSS and inline SVG in the page, start and results screens carry it too.
In this order:
1. **like-terms-collector: a market stall** (?k=1). Green awning, chalk sign, the sum on a price board, a crate for each kind with its answer box on the label. Before the answer a crate shows one fruit only, so nobody can count or be misled by a drawing; after a right answer it may fill with the true number. In the later stages the crates carry the letters.
2. **prime-or-composite: the door of a members' club** (?k=2). A neon sign, an arched door, the number on it, a red rope, two big buttons that still say PRIME and COMPOSITE. No alcohol, no people, nothing about age. Also one line of wording left by #1408: with one prime tried (5 and 7) it reads "none of 2 goes into 7"; make it "2 does not go into 7, and 3 × 3 is already more than 7".
3. **factor-race: a race track** (?k=3). Two lanes, two cars of the same size and shape carrying the numbers, start and finish, both cars facing the finish line (Jon, 31 Dec, 19:24); the timer is a row of start lights that go out, with its text alternative kept. After the answer the right car crosses the line, under a second. Before it, nothing about the cars differs but colour and number.
4. **some-thingies: the picnic** (?k=4). Grass, a tartan rug, plates; the real thingies, not the mock-up's. Plates never wrap under each other's edges at phone size; Stages 2 to 4 sit on the same rug. The kid look (#kids) keeps its own colours and gets the same rug.
5. **whose-side-are-you-on: a skate park wall** (?k=5). Brick, a pale painted panel, the triangle in thick spray-paint strokes with the same colours and the same solid, dashed and dotted lines, a skateboard below. No drips or extra marks on the triangle.
New words on screen, agreed by Jon (31 Dec, 19:24; decisions.md), verbatim: "Sort the stall. How many of each?" (Like Terms), "PRIMES ONLY" (the neon sign), "On the list. Let it in." (the prime button's second line), "Not tonight." (the composite button's). Any other new line goes to him first.
Limits: no question, answer, scoring, timing or board changes.
Done when: all five are merged and Project Claude has played each at a computer's and a phone's size.

## SCENES-THREE: three games are played inside a painted scene (lane: home, by exception; tier: Medium; after SETTINGS-FIVE and once #1407 has merged; one PR; Project Claude, 31 Dec 2026)

Why: Jon, 31 Dec, 19:55, approved the scenes and the mock-up of all three on the real pages: branch art/painted-scenes-mockup, docs/art/mockups/painted-scenes.png (reference only, never merge). The rules of BUS-REPLAY item 12 hold (real controls and headings kept, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next do not move, start and results screens carry it too), with one difference: the scene is a picture file, /docs/art/scenes/<slug>.webp (1600 x 900), and <slug>-phone.webp (800 x 1400) on a narrow, tall screen.
The scene, one shared rule for all three (start-art.css's pattern: one small stylesheet in schools/assets/, the slug from the page), so a fourth game costs a line:
- It fills the space between the top bar and the footer, fixed behind the page; the page scrolls over it. Only the file for that shape of screen is fetched. It is decoration: nothing for a screen reader, no wait for it before play, and a plain colour of the scene's middle behind it if it does not load.
- No words sit straight on the picture: everything a student reads is on a solid card, feedback, reasons and a greyed button included (a see-through button on wood cannot be read).
- Aa: no picture, the page as it is today.
The games:
1. **maths-court:** the dispute and the three arguments are cream papers with a dark wood edge on the judge's bench. Also a live fault to fix here: in play "← Exit game" is #5e5347 on the navy bar, 1.54 to 1 (stage-exit.css's muted colour). Local, not shared: all 112 pages that load stage-exit were measured on 31 Dec and this is the only one under 4.5, being the only dark bar. Set it to the bar's own light text colour, for hover too.
2. **bearing-blitz:** a solid pale face behind the compass, with a brass rim outside its marks; the marks, needle and tap area are unchanged. The Fire button stays where it is.
3. **decimal-detective:** the question and the suspects are papers held by a red pin; the pin is drawn, never part of the tap or drag area, and never touches a decimal point. All three question types and "Smallest to Largest" sit on paper.
Limits: no question, answer, wording, scoring or board changes. The two scene files a game uses add at most 150 KB to a visit.
Done when: merged, and Project Claude has played all three at a computer's and a phone's size.

## BEARING-RETRY: a missed ship comes back later, and the answer cannot be copied (lane: home; tier: Small; after #1422 has merged; Project Claude, 1 Jan 2027)

Why: Jon, 1 Jan, playing Bearing Blitz: after a miss the true line shows, the needle can be dragged onto it, and the same ship is next, so a copied shot is right. Confirmed: a copied shot scored 200 ("0° off", the GOAT line), more than an honest shot 2° off (100), and logged correct:true. He agreed the version below (09:18).
Root cause: the needle takes drags whenever the game screen is up, and nextTarget() reads `bearings[sunkCount]`, so a miss repeats the same target at once. Local: no other game sets an answer by dragging over its own revealed answer (say in the PR if you find one).
What:
1. From Fire until the next ship is on screen the needle does not move (mouse, touch, and a drag already begun before Fire).
2. A miss costs its life as now. The missed bearing goes back in the line-up, three ships later, or last if fewer than three are left. If it is the only one left it is next, by rule 3.
3. After a miss the needle goes back to north. On every ship, if the needle would start within 15° of the target it starts at south or north instead, whichever is further away, so no ship is hit without aiming.
4. A returned ship is a shot like any other: full points, its own `question_answered`, no change to fields. 20 ships still finish the game; a missed one is not counted until it is hit.
5. Start screen: "After a miss you get the same target again." becomes "Miss one and it comes back later." (Jon agreed the words.)
Done when: a test misses on purpose, drags during the feedback (needle unmoved), meets a different ship next with the needle at north, and meets the missed one three ships later; each of the three rules has a plant; one /updates/ line; merged.
Limits: no change to tolerance, points, lives, boards or the reasons.

## SETTINGS-FIVE-2: five more games get a place of their own (lane: home, by exception; tier: Medium, one game a PR; after SCENES-THREE; Project Claude, 31 Dec 2026)

Why: Jon approved the mock-ups, 31 Dec, 20:03: branch art/next-five-mockup, docs/art/mockups/next-five.png, with the drawing code and CSS used beside it (next-five-scenes.txt, next-five-css.txt); reference only, never merge. They were drawn over the real pages, so sizes are close, not exact. BUS-REPLAY item 12's rules hold for each: real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next in place, CSS and inline SVG in the page, start and results screens carry it too. No words sit straight on the scene; the scene is hidden from screen readers and never takes a tap. No new words on any screen.
In this order:
1. **four-quadrant-explorer: a treasure map at sea.** Parchment grid in a double border, sea with islands, a ship and a compass rose. Nothing is ever drawn on or touching the grid, where it could look like a point to tap; the canvas's own lines and labels keep their contrast on parchment.
2. **3-gon-line-up: a police line-up.** Grey banded wall, spotlights, each triangle on its own card, the question and feedback on a clipboard. No height marks or numbers on the wall. The triangles' drawings do not change, nor does any stage's "not drawn accurately" note.
3. **its-on-sale: Mr Dealz's shop front.** Awning, brick, green window frame; the four answers are price tags (the hole on the right, clear of the number); unsold stock on a shelf below with no prices or words. Stage 3's percentages sit on the same tags. The Non-calculator badge goes on the stage label's row, clear of the awning and the question.
4. **its-just-base-60-bruv: a clockmaker's wall.** The question in a wooden frame. Every clock on the wall is stopped at ten past ten, in every question, so none can hint at an answer; if a question's own answer is 10:10 or 22:10 the wall clocks have no hands for it. The cuckoo clock and what it does are unchanged.
5. **maffs-it-then-plot-it-bruv: the conspiracy corkboard.** Table and question on lined paper, graph on plain paper, red pins, red string from the table to the graph. String and pins never cross the words, the table, the axes or the plotting area, and never move with the pointer. On a phone, one paper with two pins.
Limits: no question, answer, wording, scoring or board changes.
Done when: all five are merged and Project Claude has played each at a computer's and a phone's size.

## SETTINGS-THREE: real bridges, a cinema and a talent show (lane: home, by exception; tier: Medium, one game a PR; after SETTINGS-FIVE-2; Project Claude, 31 Dec 2026)

Why: Jon, 31 Dec, 20:11 ("7 bridges needs to actually be bridges not just boring lines") and 20:59, approving the mock-ups: branch art/three-more-mockup, docs/art/mockups/three-more.png, drawing code beside it (three-more-drawing.txt); reference only, never merge. BUS-REPLAY item 12's rules hold for each: real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next in place, CSS and inline SVG in the page, start and results screens carry it too. The scene is hidden from screen readers and takes no taps.
In this order:
1. **seven-bridges: islands and bridges.** Water behind, a bank with houses down each side on a wide screen. Every vertex is an island (its letter stays on a disc, the current one gold), every edge a bridge; a crossed bridge turns gold with footprints, so colour is not the only sign. The vertex buttons, their keyboard use and the edge clicks stay as they are.
   - **The picture must not lie.** Where two bridges cross on the drawing, one passes whole over the other: no join, no corner, nothing that looks like a turning. An island never covers or touches a bridge that does not stop there. Some GCSE and A-Level layouts bring an edge within 28 px of a vertex it does not join (4 and 7 puzzles under 64 px), so the island's size comes from the puzzle's own clearances, never one fixed size; verify-seven-bridges.py measures the island and the bridge's full width, with a plant. If an island would be too small to tap (44 px), move that layout's vertices, never its edges.
   - **After marking, the map becomes the graph:** islands shrink to dots and bridges to lines, in place, under a second (at once under reduced motion), and the reason is read beside that. It is Euler's idea: only the connections matter. The solution shown after a wrong "Impossible" is drawn on the graph.
   - **Words.** While playing: bridges and islands ("3 of 7 bridges" for "3/7 edges"; the how-to; Hint 1: "Count the bridges at each island. How many islands have an odd number?"; Hint 2 the same words). After marking and in Hint 3: edges, vertices and degree, as now. Screen-reader names follow the same split. Hint 1 today says "Count the lines".
   - **Euler's own puzzle is missing.** None of the 75 is Koenigsberg (one vertex of degree 5, three of degree 3; seven edges: A-C twice, B-C twice, C-D, A-D, B-D; four odd vertices, so impossible). Add it to each level's bank and deal it as the tenth and last puzzle of every run (nine shuffled from the rest). It has its own line after marking, in plain words: "These are the seven bridges of Königsberg. In 1736 Euler proved nobody could cross them all exactly once." The verifier recomputes it and checks it is dealt last.
2. **screening-room: a small cinema.** The whole game is on the big screen: curtains at the sides, rows of seats below, dark room; no people. Nothing medical in the scene: about half the GCSE questions are not medical and some A-Level ones are about serious illness. The icon grid and working are on the same screen. On a phone the screen's frame is thin and the seats show only below the content.
3. **bracket-factor: the stage.** Small. The start screen's curtains, two spotlights and a microphone behind the play and results screens, and a taller judges' panel (it may not push the answer box, Check or Next off a phone; if it would, the panel keeps today's height there). Jon's lines, the judges, the YES cards and the keys are untouched.
Limits: apart from the words and the one puzzle above, no question, answer, wording, scoring or board changes. One /updates/ line for Seven Bridges.
Done when: all three are merged and Project Claude has played each at a computer's and a phone's size.

## SCENES-EIGHT: eight more games are played inside a painted scene (Codex builds all eight; the second four on one branch, codex/scenes-batch-2, one PR, Shared; after SCENES-THREE; Project Claude, 1 Jan 2027)

Why: Jon, 1 Jan, 10:01 and 10:38, approved ChatGPT's eight scenes (#1427) and the mock-ups of them on the real pages. The scenes: docs/art/scenes/<slug>.webp (1600 x 900) and <slug>-phone.webp (800 x 1400). The ideas and where the cards sit: branch art/next-eight-mockup (next-eight-css.txt holds the card CSS used).
Each uses schools/assets/scene.css exactly as SCENES-THREE's three games do (one colour, two pictures, one line in each list; body data-scene), placed at the centre bottom so the detail along the foot is never cropped. SCENES-THREE's rules hold: every word a student reads on a solid card, feedback and greyed buttons included; Aa plain; nothing moves; site bar, top bar, answer box, Check and Next where they are; contrast 4.5 to 1; start and results screens carry it too. No new words.
- **Codex:** squared-squirrel (#1431) and free-daily-pizza (#1432), both built and look approved. Then (Jon, 1 Jan, 11:12) take-a-walk (the site bar's game name in light text; the scene never behind or touching the pitch diagram), then expectation-station (the table's empty cells solid). Home leaves all four alone.
- **Codex, second batch (Jon, 2 Jan, 10:01; was home's), in this order:** terrible-advice (the progress line and "1 / 10" on solid card colour), who-ate-all-the-pies, as-you-can-see (the game's own title as the newspaper's masthead above the card, a real heading already on the page moved or repeated for the eye only; if it costs the fold on a phone, leave it out there), y-so-steep (the picture flipped left to right on a computer, so the bike and sign are not behind the graph; its question and graph become two cards, the grid itself untouched).
- **Second batch, learned from the first:** start from codex/scenes-batch at 4b7e58d4, one commit a game. Every new colour is a named variable in that page's `:root`, with no name that scene.css sets. Any text with no card of its own in play (the game's title, the site bar's name) gets a solid backing: check-contrast.py measures it against the page, not the picture. A page whose `@media` sizes or heights change is re-measured with measure-large-screen.py in the same commit. Looked at, asked, right and wrong, at 2553x1270, 1366x768 and 390x844. No screenshots in the repo. Take main in only after #1447 has merged. One dated /updates/ entry for all four, in UPDATES-PLAIN's wording.
- A card's new style never overrides a right, wrong, chosen, used or greyed state: each shows as it does on main (1 Jan, #1434).
- A scene never sits behind, touches or can be mistaken for a diagram, graph or picture the question asks about.
Limits: no question, answer, wording, scoring or board changes.
Done when: each has "#N look approved" from Project Claude and is merged in a batch.

## START-ART-WHOLE: a start picture is shown whole, never cropped (Codex; tier: Shared; its own commit on codex/scenes-batch, after the four scenes; Project Claude, 1 Jan 2027)

Why: Jon, 1 Jan, 16:51: Prime or Composite's 12 oranges lose their top row, and the picture is the maths (5 in one row, 12 in 3 by 4). Yes to this change 17:06; it replaces the "cropped from the centre" half of his 12 Dec ruling, and the height caps stay. Cause: the picture fills the full width under a height cap, and object-fit: cover trims the rest. Measured at 1905x914: 90 of 110 games cropped, many to under half. The wider column on big screens made it worse.
- schools/assets/start-art.css: in the main .start-art rule, width:100% becomes width:auto, object-fit and object-position go, and justify-self:center;align-self:center are added. In the phone and short-screen rules, object-fit and object-position go and max-height stays. Correct the header comments.
- The same change in the 14 games with their own copy of the rule, short-screen line included: 3-gon-line-up, estimation-golf, factor-race, formula-forge, free-daily-pizza, i-dropped-my-ice-cream, its-a-sine, its-just-base-60-bruv, just-pythag-it-bruv, like-terms-collector, six-sevens-bruv, squared-squirrel, sums-in-disguise, take-a-walk (free-daily-pizza's laptop rule crops too). Change only a rule that says object-fit: cover; leave contain rules alone.
- scripts/apply-start-art.py --check fails on object-fit: cover in any .start-art rule, in start-art.css or a game page, with a planted fault in its --selftest.
- Canon 7.5.4's start-picture paragraph: one sentence, shown whole, never cropped (Jon, 1 Jan 2027).
- One /updates/ line under Changed.
Limits: no height cap raised, no picture file changed, Start and everything else on the start screen stay where they are.
Done when: at 1905x914, 1366x768, 1280x600 and 390x844 every start picture shows whole and undistorted, none taller than before. Tried on a copy by Project Claude: the shared rule alone does it for every game without its own copy.

## BIG-SCREENS: every remaining game uses the shared width and the classroom-screen layer (lane: home; tier: Shared for the first PR, then Medium, about 8 games a PR; after TERRIBLE-ADVICE-CORE, in turn with BIGGER-BIT; Project Claude, 28 Dec 2026)

Priority: as FEEDBACK-TEACHES. What: two half-finished rollouts done together, one visit per game: GAME-WIDTH below (43 pages have no `data-game-width` on 28 Dec) and docs/todo.md row LARGE-SCREEN-ROLLOUT (24 of the 123 game folders load large-screen.js). It replaces the rest of GAME-WIDTH's PR 2 onward; GAME-WIDTH's rules and its list of surveyed exceptions still bind.
- First PR: the list. For each game: width yes or no, layer yes or no, and why not (pointer-placed pages stay held under LARGE-SCREEN-POINTER; retired, withdrawn and forwarding pages are out). Order by answers since September, most played first.
- **take-a-walk, expectation-station and who-ate-all-the-pies lead the next batch** (Project Claude, 1 Jan 2027, 20:40): with their new scenes, at Jon's full screen (2553x1270) the game is a small card in a very large field, because none of the three has the layer. After codex/scenes-batch and codex/scenes-batch-2 have merged.
- Then batches. Skip a game named in an open FEEDBACK-TEACHES claim or PR; come back to it after that merges, so it is measured once.
- Ruling on the row's open point: a measurement is current only for the layout it measured. A PR that changes a page's layout re-measures that page in the same PR.
- Both needs measured (normal and Aa), every stage that starts, by measure-large-screen.py; never typed by hand.
Limits: no game's questions, marking or behaviour. A page that breaks at the wider width in a way its own CSS cannot absorb stays as it is and is listed.
Done when: check-large-screen.py's NOT_YET holds only listed exceptions.

## GAME-WIDTH: the width rules that BIG-SCREENS still works to (not an item to take)

One column rule in schools/assets/theme.css decides a game's width; a page's own width override goes. Reading text stays near 70ch; answer buttons and grids may use the full column. No questions, marking, logging or behaviour change. data/large-screen.json is written by scripts/measure-large-screen.py, never by hand. A page that breaks at the wider width in a way its own CSS cannot absorb stays as it is and is listed.

Left on their own width so far (surveyed exceptions, 24 Dec 2026): Given That (its tree-diagram labels are SVG text that scales with the column, `.tree-branch-label` 12px; its short-laptop `#gameScreen` is 1200px, wider than the shared 1100px. Project Claude: no page-level override of the token; when its turn comes the labels stay at 11px or more on the shared column, measured by verify-given-that.py at 1366x768 and 1280x720, normal and Aa). core-maths-paper1 joined the column in #1281 (after the measure fix, #1276) and core-maths-paper2c is in #1284 (its unsteady card was its own `.screen` shrinking to the question; fixed on the page). Still on their own width: seven-bridges (todo GAME-WIDTH-SEVEN-BRIDGES), take-a-walk (todo GAME-WIDTH-TAKE-A-WALK), curling-friction (no theme.css), and as-you-can-see, possibly-maybe and who-ate-all-the-pies (their charts cap at 340px by reading the container).

## CLOUD ORDER (Project Claude, 1 Jan 2027, 11:10)

The bus (#1411), then PROCESS-JAN, then the items below in the order their titles give. FEEDBACK-TEACHES batches while a PR waits; then NUMBER-TOPUPS, KEYPAD-LAST, EXIT-CONTROL. SCREEN-READER keeps for January.

## In progress (cloud)



## PROCESS-JAN: fewer waits and fewer false stops (lane: cloud, Gate files; tier: Shared; straight after BUS-REPLAY merges, before BIGGER-BIT-LOOK; one PR for 1 to 3, a second for 4; Project Claude, 1 Jan 2027)

Why: Jon, 1 Jan, 09:58 and 10:38. Measured 21 Dec to 1 Jan: 193 merges each waited for a 19-minute main run (about 61 hours); of 50 re-run check-site runs 41 passed unchanged; about 63 of 145 failed or re-run runs were not a fault in the work; on the night of 31 Dec one racing self-test and then a guard nobody could satisfy stopped every merge from 23:24.
1. **The guard's dead end.** newest_merge() passes over a skip-marker commit whose files are all under docs/ and not a published page or a file any check reads (today docs/queue/ only), and the refusal stops advising a manual run that can only run on main's head. Case: 6e4755c with queue-only commits on top.
2. **A main run still going does not hold the next merge; a red one does.** check_main() answers "going" as allowed when the merge before it was itself judged green on its own Gate. check_fresh() and the overlap rule are unchanged, so a merge that touched what this PR's checks read still sends it back. At most 3 unjudged merges on main at once. When a main run goes red, merging stops for everyone as now, and the output names every merge since the last green.
3. **One more try, inside the run.** A content verifier, answer-lock, site-wide or phone-fit line that fails is run once more in the same job. Passing the second time passes, with a ::warning and a line in the timings record (script, line, run). Failing twice fails. A planted fault must still fail. The nightly's summary lists the lines that needed a second try; the same line twice in seven days becomes a todo row, fixed before any new check is written. Never for a fault in a question's maths: those scripts are deterministic, so name them and leave them out (a second try that passes there is itself a fault).
4. **Warnings, not reds:** a line or group over its time budget (PR budget, per-line limit, 80% rule) warns on a PR and is fixed from the nightly's list; a hard timeout still fails. Pinned fonts and KaTeX changed upstream: warn on the nightly and open one todo row; never red main.
Limits: no check of a question's maths, an answer key, privacy or personal details gets weaker. STOP and ask in decisions.md if 2 cannot keep check_fresh's protection.
Done when: merged, and the first week's figures (second tries, merges that did not wait) are in the handover.

## BIGGER-BIT-REPLAY: what Jon finds on his replay (lane: cloud; tier: Medium; next for cloud, after the branches already waiting to go up; one PR; re-read this entry before the final push, as he is still playing; Project Claude, 31 Dec 2026)

games/bigger-bit/index.html, and for 3 the shared inequality-gen.js, whose only page is this game (check that first).
Items 1 to 5 merged in #1409. Item 6 is what is left.
6. **Draw the answer by dragging, in Stage 6 and on every number line** (off hold; replaces the earlier item 6). Jon, 31 Dec, 08:06, on Stage 6 step 2: "took me too long to figure this out, students won't figure it out at all"; 08:23: "why not click the point and drag, like they're doing an arrow? it's embedding the skills they need to draw on a number line". So the same move works in Stages 2, 3, 4 and 6. It may be its own PR after 1 to 5 (Shared, as it changes inequality-line.js; this game is that file's only page).
   **a. The number line (MaffsInequalityLine, draw mode).** Press on a number and drag. The circle lands on the number pressed; the bar follows the finger; let go at or past the last number and it is an arrow; let go on another number and that is the second end. Tapping, the buttons and the arrow keys all stay. A drag shorter than half a step is a tap. Stage instructions say it first: "Press on the number and drag the arrow the way it goes."
   **b. Stage 6 has one question a step, four steps** (roots; where; ends; write it), a mark each:
   - Step 2: "Where is x² + 5x + 4 ≥ 0? Press on a root and drag along the x-axis." Under it: "The curve is above the axis where it is positive, below where it is negative." Dragging from a root draws a thick bar along the axis, live, and the curve above or below that stretch thickens with it. Outwards past the root it becomes an arrow to the edge of the graph; inwards it joins the other root; dragged on past the other root it carries on as an arrow, because a student may think that. "Outside the roots" is two drags. Tapping a bar takes it off; Clear takes off all. The bars map onto today's `parts` [0, 1, 2], so the marking and its slips do not change.
   - Step 3: "Are −4 and −1 part of the answer? Tap each circle: open or filled." Each root is a dashed circle with "?" until tapped: nothing is filled before the student chooses. This is today's `ends`, marked on its own.
   - Step 4: "Which one says that?", today's four options, the finished drawing still on the graph.
   - The seven buttons go. During step 2 the roots are small plain dots with a 44 px target.
   **c. Everyone can do it.** No step needs a drag (WCAG 2.5.7): tap a root, then tap the side, does the same. Keyboard: Tab to a root, left or right arrow draws or takes off that way, Enter or Space changes the circle in step 3. Names: "root −4", then "arrow left from −4" and so on in the live line. Only the strip along the axis stops a phone from scrolling; the rest of the graph scrolls the page as usual.
   **d. The worked examples of Stages 2, 3, 4 and 6 show the drag happening,** still (no movement) under reduced motion.
   Look: branch-free mock-up seen by Jon for steps 2 to 4 (bar and curve in one purple, "?" circles); numbers on the x-axis as in 5, moved off the curve where they would sit on it.
   Verifier: all 48 Stage 6 items and every drawn item of Stages 2 to 4 answered by real pointer drags at 390x844 and 1366x650, by tap alone, and by keyboard alone, right and with each named slip. Plants: a drag that starts one number out; an arrow stored as a second end.
   Leaderboard: Stage 6 now has 32 marks, not 24. The game is unlisted and has no public board yet: check, and say so in the PR.
Limits: no question changes. Stage 5 changes its order and Stage 6 gains a step (and its mark); nothing else about marks, scores or events moves.

## BUS-REPLAY: what Jon found playing But What If He Walked ON the Bus? (lane: cloud; tier: Medium; after BIGGER-BIT-REPLAY items 1 to 5 go up, before its item 6; one PR; re-read this entry before the final push, as he is still playing; Project Claude, 31 Dec 2026)

Page: games/walked-on-the-bus/index.html. All seen live or in the code today.
1. **Stage 1 gives the answer away (Jon, 16:03: "why are we highlighting the answer ?").** nextQuestion() sets `R.hl` to the answer's box before anything is typed (:343), so all 48 questions outline it. Nothing is outlined while the student is answering. Outline the box only once the answer is marked, right or wrong, where it helps. The game's verifier fails if any box carries `hl` while state is 'asking', with a plant.
2. **Type in the table box itself (Jon, 16:04: "clicking the box you want to type in should automatically accept the answer, you should not then have to click into the answer text box so type").** Stages 2 and 3: the tapped box becomes the input, focused, so the next key typed goes in it; Enter or Check marks it. The separate answer box under the table goes. On a phone the shared keypad types into the tapped box. Tapping another empty box moves there; the number typed in the first is cleared, not marked. Its accessible name says the row and column, as the button's does now. A two- or three-digit number must fit without the column moving.
3. **Stages 1 and 4** (TYPE-READY, home, does this in the shared keypad: if it has merged, only check it works here; if not, leave it to that item)**: the cursor is already in the answer box** when the question appears, with a mouse and keyboard; on touch the keypad's first box is already active, so leave that alone.
4. **Stage 3, a fact given as a fraction or percentage:** after it is placed, the table does not show which box is being filled ("Work out the number for the box you chose", and nothing is marked). With item 2 that box is the open input.
5. **Stage 3 says the same sum twice** when that number is wrong ("Work out the fraction of the number: A third of 75 = 75 ÷ 3 = 25." then "A third of 75 = 75 ÷ 3 = 25."). doWork(): the first line says what to do ("A third means divide by 3."; for a percentage, "25% means 25 out of every 100."), the second shows the sum.
6. **Stage 4 quotes words the question does not say.** The probability questions read "One of the students is picked at random", but the feedback is: The question says "one is picked at random from everyone asked". Quote the question's own words exactly, then the reason ("so it could be anyone: out of everyone, 67."). The verifier checks that every `says` is in its own question, ignoring capitals, with a plant.
7. **The table on a computer: bigger, and every box the same size** (Jon, 16:05: "on a big screen there is no reason to have boxes of different sizes, make Day and Total wider please"). Every number column, Total included, is one width, set by the widest heading in that table, and every row one height, in all four stages. The width does not change when a box is opened or filled. Headings at least 16 px and numbers at least 20 px, the table growing to suit. On a phone, equal widths too wherever the whole table still fits without scrolling sideways; where it does not, today's widths stay. The row-name column may be wider.
8. **Stage 4 repeats the fraction** (Jon, 16:07: "that second bit adds nothing when the answer cannot be simpified"). doTyped()'s `how` reads "19 out of 126, which is 19/126". Say who the numbers count instead, in the table's own words: "19 evening trains ran late, out of 126 trains." Then, only when the fraction can be simplified, the simplest form: "18/126 = 1/7 in its simplest form." When it cannot, nothing more. Same rule for a wrong answer, where the fallback slip and the working also print the same sentence twice: the slip names the mistake, and the working gives the answer once. Also doPick()'s working after a wrong total. The verifier reads every Stage 4 line on all 48 items, right and wrong, and fails if one fraction appears twice in a message, with a plant.
9. **The start picture** (Jon approved it, 31 Dec, 16:19). First merge #1405 (Art: the cover, docs/art/covers/ only): take it out of draft by REST, then merge-pr.py. Then put it on the start screen as the shared start picture, the way rtfq and bigger-bit carry theirs, with the alt text from its covers.json entry; on a phone it steps aside before it costs the first stage buttons (canon SR-35). It is the home page card too when Jon lists the game.
10. **The what-ifs** (Jon, 31 Dec, 16:21 to 16:23). `LINES` gets these, verbatim, keyed by the question's context id. The voice is the lad who always asks "but what if". One line a question at most, after the question is finished, right or wrong, set apart from the maths feedback and shown the way RTFQ shows Friday's; on a phone it steps aside before Next does (SR-35). Only a line from the question's own context; no repeat in a round until that context's lines run out, then none.
   - lunch: "What if he ate his packed lunch at break and then had school dinners?" / "What if he ate someone else's packed lunch?"
   - lunch, only when the table has a No lunch column: "What about Ramadan?" always with the game's reply on the next line: "Good question, for once. He'd go in No lunch." The reply is never dropped; if there is no room for both, show neither.
   - travel: "But what if he walked ON the bus?" / "What if his mum drove the bus?" / "What if he cycled, but his bike was in the car?"
   - tickets: "But he supports Spurs, so can you consider him a real data point?" / "What if he paid at the door, but it was the wrong door?"
   - phone: "What if it's an iPhone, but his nan thinks it's a Samsung?" / "What if he only has the case?"
   - pets: "What if the dog was raised by cats?" / "What if it's next door's cat, but it's always round ours?"
   - sport: "What if he plays football, but really badly?" / "What if he's only there for the oranges?"
   - trains: "What if it was on time, but yesterday's time?" / "What if the train was on time and I was late?"
   - course: "What if he does the evening course, but in summer, when it's still light?" / "What if he turns 25 halfway through the question?"
11. **A wrong step costs one mark, not the question** (Jon, 16:25: "they shouldn't lose the entire question for 1 error"). Stages 2, 3 and 4, as rtfq and bigger-bit already do. settle() closes the question and revealAll() fills the whole table on any slip. Instead: the feedback says what went wrong and shows that step's working, only that step's box is filled (outlined, so it is clear which), and Next carries on from there.
   - Stage 2: the missed box gets its number; the others stay for the student.
   - Stage 3: a fact put in the wrong box goes in its right one, and the reason says why; a fraction or percentage fact still has its number to work out. A wrong number fills that box alone.
   - Stage 4: after the wrong total, the student is told the right one and still gives the fraction or percentage.
   - No mark for a step got wrong, and no second try at it. One question_answered per question, sent at its end, correct only if every step was right first time. "Right first time" counts whole questions, as now.
   - The table is never filled in by the game beyond the step just marked. The verifier plays each stage with one wrong step first, in the middle and last, and checks the question still reaches its end, with a plant.
12. **The game is played in a station** (Jon approved the mock-up, 31 Dec, 18:10: "this simple change actually makes the game individual"). The mock-up: branch art/bus-station-mockup, docs/art/mockups/bus-station.png and .html (?k=1, 2, 3); reference only, never merged. Its CSS may be reused.
   - The wall is station tiles with a green band; the platform edge runs along the bottom, on Stage 2 with the words MIND THE GAPS.
   - The table is a departures board hung from the ceiling: near-black, split-flap numbers, totals in yellow, its topic at the top left (TRAINS, LUNCH, PETS). It is still the real HTML table of item 2 with its headers. An empty box is a dashed yellow outline; the open one is white with dark figures. The clock in the mock-up's corner is decoration and could be read as data: leave it out.
   - The question, the answer box, Check, the feedback and Next are on a train ticket under the board. The what-if is a speech bubble; the lad is never drawn.
   - A number just filled in flips over once, under half a second; none under reduced motion, and the number is there without it (NEXT-VISIBLE).
   - Stage 3's facts sit beside the board where there is room and under it on a phone, as tickets to tap; Stage 4's totals are tickets too. Same look on the start and results screens, Jon's picture kept. If Stage 3 cannot keep the board and its facts in reach of each other on a phone, stop and write decisions.md with a screenshot.
   - Aa: no wall, flaps or ticket shapes, a plain table on a plain page. Text contrast at least 4.5 to 1 everywhere. The site bar, the top bar and Next's place do not move; phone-fit as now.
   - CSS in the page only: no new image, font or shared file. Four more games get settings alongside it, each in its own page; home takes out what they share once all five are merged.
Limits: no question, number or answer changes; no jokes beyond item 10's.
Done when: merged, and Project Claude has played all four stages by mouse and keyboard and at phone size.

## GREEK-LINES: the puns, and four faults, and the temple look, in It's All Greek to Me (lane: home, by exception; tier: Medium; after SETTINGS-FIVE; one PR; re-read before the final push, as Jon has not played it yet; Project Claude, 31 Dec 2026)

Page: games/its-all-greek-to-me/index.html; bank from tools/its-all-greek-to-me/bank.py. Jon, 31 Dec, 16:44 to 16:46: puns on the Greek letters are the plan; he approved these.
1. **`LINES`, verbatim, keyed by formula** (several rest on what the letter means there, so never by letter alone). At most one a question, after it is marked, right or wrong, apart from the maths feedback and shown as RTFQ shows Friday's; on a phone it steps aside before Next does (SR-35). No repeat in a round. A formula not listed has no line.
   - arc, sector: "Theta? Oh, I think I saw Les Mis there."
   - angf: "According to my friend Mr Thagoras… you know… first name Pie."
   - tang, centa, angacc: "Omega-sh, is that the time?"
   - stress, young: "What the sigma? Force over area." (never the words "sigma male")
   - expand: "Thinks he's an alpha. Just swells up when he's heated." or "You play the hand you're delta."
   - trans: "That's good, but you could do beta."
   - shear: "My gamma makes a lovely roast. My gampa just watches."
   - capac: "I had an epsilon of toast. It was a very small piece."
   - effic: "Who had the last biscuit? I eta it."
   - wave: "Mary had a little lambda. Its fleece was a wavelength."
   - frict: "What did the Greek cow say? Exactly."
   - density, pressure: "Rho, rho, rho your boat, gently down the density."
   - torque: "Tau many cooks spoil the torque."
   - flux: "Phi, fo, fum. I smell the flux of an Englishman."
   The tagline stays: "When normal letters are not cool enough for your equation" is Jon's (21 Dec).
2. **Stage 3's working never shows the numbers.** On all 48 it goes from the rearranged formula straight to the answer (f = v/λ, then f = 800 Hz); `sub` is null for the stage. Add the substituted line, as Stage 1 has: f = 2400 ÷ 3. Written by bank.py, recomputed by the verifier, with a plant.
3. **"Easiest first" ignores unit changes.** `HARD` ranks by formula alone, so a transistor question needing μA to mA can open Stage 1. A question with a `convert` counts one harder; the first two of a run never need a conversion, wherever the deck has two without.
4. **The worked example shows an empty dashed box** at the top (`#formula` is emptied, not hidden). Hide it when empty.
5. **The start screen at 1366 x 768 hides Stage 3 and half of Stage 2** below the alphabet. Keep the whole alphabet grid; all three stage buttons show without scrolling at that size (the letters eight across, or the stages in one row). Phones unchanged.
6. **The game is played in a temple** (Jon approved the mock-up, 31 Dec, 19:14): the rules of BUS-REPLAY item 12 hold (real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next do not move, CSS and inline SVG in the page only, start and results screens carry it too). Mock-up: branch art/four-settings-mockup, docs/art/mockups/four-settings.png and .html (?k=3). The formula is carved on a stone tablet between two columns, under a pediment and a Greek key border, sky and sand behind; the question, the answer box, the feedback and Next are on the tablet, the pun under the working. The formula stays KaTeX, in stone colours, never a picture of one. The alphabet on the start screen is tiles of the same stone. The calculator opens where it does now.
Limits: no question, value or answer changes; no start picture (Jon, 21 Dec: the alphabet is enough). The cursor in the answer box is TYPE-READY's.
Done when: merged, and Project Claude has played all three stages.

## BIGGER-BIT-LOOK: But They've Got a Bigger Bit! is played at the party table (lane: cloud; tier: Medium; after BIGGER-BIT-REPLAY has merged, item 6 included; one PR; Project Claude, 31 Dec 2026)

Jon approved the mock-up, 31 Dec, 19:14: the rules of BUS-REPLAY item 12 hold (real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next do not move, CSS and inline SVG in the page only, start and results screens carry it too). Mock-up: branch art/four-settings-mockup, docs/art/mockups/four-settings.png and .html (?k=1).
- A pale gingham cloth, bunting under the top bar, the question and working on a napkin.
- In Stages 2 to 4 the number line the student uses is a cake: ticks in chocolate on the icing, the numbers on a plain white board under it, a filled cherry for "included", an empty ring of icing for "not included" (different in shape, not only colour), a jam arrow. This is a skin on MaffsInequalityLine: its dragging, tapping, keyboard, names and marking are unchanged. If the skin needs a hook in the shared file, that hook is its own Shared PR.
- After every cake line is marked, right or wrong, the same answer is drawn as the plain exam number line beside or under it, with filled and open circles, so students know it in the exam.
- Stages 5 and 6 keep the ordinary graph and x-axis, on the napkin.
Limits: no question, answer or wording changes; Colin's lines and the picture kept.
Done when: merged, and Project Claude has played all six stages.

## ICE-CREAM-LOOK: I Dropped My Ice Cream is played in the parlour (lane: home, by exception; tier: Medium; after GREEK-LINES; one PR; Project Claude, 31 Dec 2026)

Jon approved the mock-up, 31 Dec, 19:14: the rules of BUS-REPLAY item 12 hold (real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next do not move, CSS and inline SVG in the page only, start and results screens carry it too). Mock-up: branch art/four-settings-mockup, docs/art/mockups/four-settings.png and .html (?k=2).
- A striped awning under the top bar, pale parlour stripes, a counter along the bottom; the question, diagram, formulas, answer box and feedback are on one chalkboard in a wooden frame, the formulas set out like a menu in KaTeX.
- Every diagram redrawn in chalk colours from the same values and to the same true ratios. A cone that is an ice cream has its scoop and wafer; a pipe, tin or lampshade does not. Labels stay clear of the lines.
Limits: no question, value, answer or wording changes; Jon's picture and lines kept. Which formulas show at which stage is unchanged.
Done when: merged, and Project Claude has played every stage at both levels.

## POSSIBLY-DAFT: sillier questions, and more of them, in Possibly, Maybe (lane: cloud; tier: Medium; after BIGGER-BIT-LOOK; one PR; Project Claude, 31 Dec 2026)

Why: Jon, 31 Dec, 17:56: "we can definitely make the 0 probability questions a bit more fun"; he approved the questions and lines below at 17:59. Page games/possibly-maybe/, bank schools/assets/probability-generator.js. Unlisted.
1. **Thirteen new Stage 1 questions, verbatim.** Two or three in every round of ten, never all with the answer 0: at least one of each round's is not 0. Typed, matched by value, so 0, 0/8 and 0% all count as 0.
   Answer 0:
   - "A spinner is spun in a classroom in Cardiff. What's the probability it lands in Newcastle?"
   - "An ordinary dice is rolled. What's the probability it shows the king of hearts?"
   - "A coin is flipped. What's the probability it lands on Wednesday?"
   - "A bag has 5 red counters and 3 blue counters. What's the probability you pull out a badger?"
   - "A month is picked at random. What's the probability it has 32 days?"
   - "50 raffle tickets are sold. Dave forgot to buy one. What's the probability Dave wins?"
   - "Two dice are rolled. What's the probability the total is 1?"
   Answer 1:
   - "A bag has 6 sausage rolls in it and nothing else. What's the probability you pull out a sausage roll?"
   - "A day of the week is picked at random. What's the probability it ends in Y?"
   - "An ordinary dice is rolled. What's the probability it shows less than 7?"
   Neither:
   - "A bag has 3 sausage rolls and 1 badger in it. You pull one out without looking. What's the probability it's the badger?" 1/4
   - "A spinner has 4 equal sections: Newcastle, Cardiff, Leeds and Tuesday. What's the probability it lands on Newcastle?" 1/4
   - "A card is picked from an ordinary pack of 52. What's the probability it's the king of hearts?" 1/52
   Each has its own one-line reason in plain words ("There is no badger in the bag, so 0 out of 8: impossible."), and its dice, spinner, coin, card or bag drawn. The bags that hold no badger show none; nothing in a drawing gives the answer in words.
2. **Pythagoras, verbatim, each only after its own question:** the Cardiff spinner, "I'd say 50/50. Either it's Newcastle or it isn't."; the badger that is in the bag, "I've met that badger. I'd say 100%."; the raffle, "Dave always wins. I'm Dave's accountant." They sit apart from the maths, which is always right.
3. **Remove the event "The next baby born is a girl or a boy" (marked certain).** It is not certain: some babies are born intersex. Replace it in EVENTS with "A day of the week picked at random ends in Y", certain, and never deal that with its twin in item 1.
4. **More questions.** The bank has 12 a stage and a round takes 10, so a second round is nearly the first again. At least 40 a stage from the generators that are there, every answer recomputed by scripts/verify-possibly-maybe.py.
5. **The feedback teaches the question, not the stage.** After a slip with no named line, all of a stage's questions show the same general sentences (Stage 3: "List every outcome, counting 2 then 3 and 3 then 2 separately..." under "6 x 3 = 18"). Say the right answer first, then that question's own reason; the general sentences go.
6. **Draw it.** A question about a dice, spinner, coin, bag or cards shows one in every stage, with alt text; a question about a bus or the weather need not.
7. **The game is played in Pythagoras's cage** (Jon approved the mock-up, 31 Dec, 19:14): the rules of BUS-REPLAY item 12 hold (real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next do not move, CSS and inline SVG in the page only, start and results screens carry it too). Mock-up: branch art/four-settings-mockup, docs/art/mockups/four-settings.png and .html (?k=4). Bars behind, sawdust along the bottom, a name plate, the question on a card pegged to the bars. Every spinner in the game is drawn as his exercise wheel, the pointer always inside a section, never on a line. He is never drawn. The Newcastle, Cardiff, Leeds and Tuesday question begins "Pythagoras's wheel has 4 equal sections:" in place of "A spinner has 4 equal sections:"; every other question keeps its words.
Limits: his other lines unchanged; unlisted.
Done when: merged, and Project Claude has played all five stages.

## PICNIC-PARK: Some Thingies' picnic gets a park, and bigger plates (lane: home, by exception; tier: Medium; after LIKE-TERMS-NEXT, before RULES-MOVE; one PR; Project Claude, 1 Jan 2027)

Why: Jon, 1 Jan, 19:17, at his full screen (2553x1270) and half of it (1259x1222): "thats big ol' swath of green". Yes to the mock-up, 19:21: branch art/picnic-park, docs/art/mockups/picnic-park.png and picnic-park-svg.txt (rough; draw it better).
1. **Plates.** In Stage 4 the thingies stop at 18 px (`FACT_FULL`) however much room there is. Let them grow to 44 px, by the window's width, still shrinking by the same loop so that Next stays above the fold. The crowd rule (the picture never changes the crowd's size) holds: check questions 11 and later.
2. **The park.** Hills, trees, a fence, a path, a picnic basket and a football behind every stage and the start and results screens, as flat inline SVG fixed to the foot of the window above the footer, in the thingies' own style. Nothing in it can be counted as part of a question: no thingies, plates, fruit, or rows of one object.
3. The horizon meets the hills at every shape of window, with no tree cut off by the sky (the mock-up has that fault). Objects never sit half behind a card's edge; on a phone or a short window, leave out those with no room.
Limits: no question, option, word, mark, score or board changes. Text only on the cream cards. Nothing moves. Aa plain. #kids gets the same park. Colours in `:root`.
Done when: played on all four stages, asked, right and wrong, at 2553x1270, 1259x1222, 1366x768 and 390x844, Next in view on each; check-large-screen --static passes; "#N look approved".
**From now on a look is checked at 2553x1270 as well as 1366x768 and 390x844** (Jon's monitor; the picnic was approved without it).

## RULES-MOVE: files nobody asked for stop loading into every session (lane: home; tier: Shared; two PRs; after batches 1 to 3 have merged, and behind any game PR; Jon, 1 Jan 2027, 11:12)

TASK: Stop Claude Code loading about 100 KB (some 25,000 tokens) of rules files at the start of every session.
ROOT CAUSE: Claude Code loads every file in .claude/rules/ at launch. AGENTS.md's trigger table already says to read these only when a task needs them, but the folder they sit in overrides that. The roster is 75 KB of it: about 52 KB of long descriptions and 9 KB of listing history.
CLASS CHECK: Architectural. The cause is the folder, not any one file, and the roster's path is written out separately in about 30 scripts. So all five files move, and the path gets one home. Do not use `paths:` frontmatter instead: there are public reports of it being ignored.
EXACT CHANGE:
- PR 1 (move only, no wording lost): git mv game-roster, analytics, timer-policy, help-audit and project-claude from .claude/rules/ to docs/rules/. One shared constant for the roster's path (bank_common.py, which several checks already import); every Python script uses it, and the JavaScript one is updated by hand. Update AGENTS.md's trigger table, CLAUDE.md (project-claude.md no longer loads beside it), canon's pointers, and any CI dependency or timing file that names the old paths. This item may touch those Gate files: the exception is given here.
- PR 2 (slim the roster): each row keeps its number, name, slug, levels, topics, calculator, look sign-off and a description of at most 200 characters, question count included. The long text moves word for word, by slug, to docs/history/game-notes.md, and so do the dated listing bullets.
DO NOT TOUCH: any game page; any fact about a game; what any check tests. No new check (the 1 February rule).
SUCCESS CONDITION: .claude/rules/ is empty or gone; a fresh Claude Code session's `/context` no longer lists the five files; docs/rules/game-roster.md is under 25 KB; every script that read the roster passes its self-test; the Gate is green. Put the before and after sizes in the PR.
STOP IF: a check reads a fact that would move out of a row (keep that fact in the row and say so; stop only if it cannot stay short); anything outside the repo turns out to need the old path; the same failure comes back after two fixes.
When PR 1 merges, say so in decisions.md: Project Claude's own instructions and scheduled tasks name the old roster path and need changing the same day.

## SETTINGS: every new game is played somewhere (lane: home; tier: Small; docs only; any gap; Project Claude, 31 Dec 2026)

Why: Jon, 31 Dec, 17:52: the recent games are "all very samey looking"; 18:10: "we need to do something like this for the recent games which all look very generic." Sixteen games built since October, put side by side, share one cream page, white card and beige buttons; most have a start picture with a setting that disappears when play starts.
Change: canon §7.5 gains a rule: a game's brief names its setting (where it is played, normally its start picture's), the play screen carries it, and Jon approves a mock-up before the look is built. What never changes between games: the site bar, the top bar, the answer box, Check, Next and their places; Aa is plain; contrast 4.5 to 1. A todo row SETTINGS lists the games still to do; each waits for Jon's yes to its own mock-up from Project Claude. No lane designs a setting itself.
Games: bigger-bit, i-dropped-my-ice-cream, its-all-greek-to-me, possibly-maybe, 3-gon-line-up, bracket-factor, who-ate-all-the-pies, its-on-sale, y-so-steep, maffs-it-then-plot-it-bruv, as-you-can-see, its-just-base-60-bruv, venn-diagrams-again, i-found-a-mark, cast-away, its-a-sine, d-by-dx-why, whose-side-are-you-on; rtfq Stage 1.

## FEEDBACK-TEACHES: every marked answer says why, in the 57 games that failed the survey (lane: cloud, and OVERNIGHT; tier: Medium, in batches of 4; after ESTIMATION-GOLF-40, taken in turn with STAT-ATTACK-40 and CLOUD-RULED; Project Claude, 28 Dec 2026)

Priority: Jon wants the bigger jobs done before 4 Jan 2027 (28 Dec 2026, 18:34).
What: SR-36 (Jon, 1 Dec 2026): after a wrong answer, the mistake named where the game knows it, then the working; after a right answer, one or two lines of reason, never just "Correct" or the answer again. `docs/audits/feedback-teaches-survey-2026-12-04.md` ranks the 57 listed games that fail, most answered first, with Jon's three rulings (a reason one tap away does not count).
- Take the next 4 in rank order. Play each first: the survey is from 4 Dec, and a game that passes now is ticked off with no change. Skip estimation-golf and expected-damage (their own items). Skip any game in an open PR of either lane.
- Claim a batch as EXIT-CONTROL's item says: `FEEDBACK-TEACHES claim <date time>: <slugs>`.
- The line is computed from the question's own numbers wherever the bank holds them. Where an item needs a written reason, write it plain: short sentences, a method, no jokes. Jon's own lines, characters and comebacks are never changed or moved; the teaching line goes first and his line stays.
- If the games in a batch share a template (the timed multiple-choice one has at least 4 on the list), fix the template once.
- Every new line's sums are recomputed by that game's verifier, on every item of the bank, both right and wrong; a plant with one wrong figure is caught.
- Next still fits the fold after a wrong answer (phone fit decides). The time a pause lasts is the student's: Next, never a timer.
- **Right answers wait too** (Jon, 29 Dec, 11:24 and 11:27, after a right answer in Bigger Bit went before he could read it). In any game that gives a reason, working or picture after a right answer, a finished question stays on the screen until the student presses Next, and on a right answer Next works at once (no 3-second floor). A right step in the middle of a question may move on by itself after 3 seconds or on a tap.
  - Quick by design, unchanged: the recall games on timer-policy.md's countdown list (Factor Race, Prime or Composite, Fraction Snap, Percentage Flip, Modular Battle) and Six Sevens, Bruv.
  - It covers every other game, not only the 57: a game that already passes the survey but moves on by itself after a right answer (a search on 29 Dec found timers of 0.8 to 1.2 s in at least 20 places) joins the list after them, in the same batches. The first PR writes that list into the survey file, checked by opening each page. It replaces Decimal Detective's "a right answer moves on by itself" (15 Nov 2026).
  - One way to do it: a right-answer Next in the shared `MaffsNext` if it has none (that PR is Shared tier), never a new button in each page. Next after a right answer fits the first screen on a phone, as after a wrong one, and Enter presses it. Scores, clocks and events do not change: a visible clock stops while feedback shows.
- This also closes docs/todo.md row WRONG-PAUSE-REASONS as its games are reached. One /updates/ line per PR, naming its games.
Limits: no question, option, key, score or event changes. If a worked reason shows a key is wrong, stop on that game and write decisions.md.
Done when: all 57 pass, and the survey file has a dated line saying so.
Progress: batch 1 (cloud overnight, 29 Dec 2026): factor-race, like-terms-collector and negative-number-line pass. split-it and six-sevens-bruv wait for a ruling (decisions.md, 29 Dec 2026): take them only once it is answered. Batch 2 (cloud overnight, 29 Dec 2026, #1339): free-daily-pizza, four-quadrant-explorer, sequence-solver and circle-theorem-spotter pass. Next in rank order: unit-converter, tax-theft, percentage-flip, seven-bridges (then trig-wars; formula-forge, surd-simplifier and standard-form-blitz share circle-theorem-spotter's timed-MC page shape).

## NUMBER-TOPUPS: eight number-only games reach 40 a level (lane: cloud; tier: Shared, for the bank review only; one game a PR; after ITS-ALL-GREEK, or whenever every other cloud item is waiting; Project Claude, 28 Dec 2026)

What: the LEDGER-B4 rows for moments-master (Level 4), force-resolver (Level 4), component-crusher, growth-and-decay, matrix-crunch, eigenvalue-extractor, eigenvector-engine and characteristic-quest, in that order. No jokes are involved: these are numbers in contexts.
- New items use only the question shapes, diagrams and wording patterns the level already has, with new numbers and ordinary contexts, made by a small script with a fixed seed kept beside the verifier.
- Harder is allowed only by the numbers. Answers stay as tidy as the present ones: whole eigenvalues, answers to the accuracy the page asks for, forces and lengths a real object could have.
- No two items in a level share both shape and numbers; no new item repeats an old one. Wrong options are the page's present named slips, each different from the answer.
- The verifier recomputes every new item from its givens and requires 40 a level.
- Each PR prints its new items in full (question, answer, wrong options) and waits for "#N approved": Project Claude reads them all.
Limits: no present item changes. If a level's shapes cannot make 40 without repeating themselves, stop at what is honest and say so in decisions.md.
Done when: each game's LEDGER-B4 row is closed.

## KEYPAD-LAST: the last typed-answer games take the shared keypad (lane: cloud; tier: Medium, 2 games a PR; after FEEDBACK-TEACHES' first four batches; Project Claude, 28 Dec 2026)

What: docs/todo.md row 3.21 (Jon, 4 Oct 2026: one shared keypad, MaffsKeypad). Checked 1 Jan: 6 of its games still do not load keypad.js: 52dle, chart-interrogator, factor-theorem, fermi-lab, given-that, screening-room. (estimation-golf after its own item; glorious-gantt with its rebuild; tax-theft already loads it: check it is used, then take it off the row.)
Limits: marking stays with MaffsAnswer exactly as it is; a game whose boxes take something the keypad cannot type (an inequality, a word) says so in the PR and keeps its box for that. Phone fit measured with the keypad open, normal and Aa.
Done when: the row lists only glorious-gantt.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

Claim first (Jon's lanes collided twice, 24 Dec 2026): before building a batch, push a docs/queue/-only commit adding one line under "## In progress (cloud)" or "(home)": `EXIT-CONTROL claim <date time>: <slugs>`; skip every slug another claim names; remove your line when the batch merges. A claim older than 6 hours with no open PR is void. What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Small batches)

What: Jon, 18 Dec 2026, 16:50 (docs/todo.md row SCREEN-READER; canon 7.6.3). The check is in (scripts/check-screen-reader.py, warn list scripts/screen-reader-warn.json). Fix in batches of 5-8 games a Small PR, easiest first (start with the 31 pages that fail (b) or (c), then the live regions), removing each from the warn list; where games share the shape, fix the shared asset once. Limits: no spoken audio added; no visual change except focus outlines where missing; the maths is never simplified. Claim each batch first.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
