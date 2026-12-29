# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 1 FEEDBACK-TEACHES (next batch of 8, one PR; Project Claude, 29 Dec 2026); 2 EXIT-CONTROL (next batch); 3 SCREEN-READER step 2 (next batch of 5-8 games off scripts/screen-reader-warn.json, the pages failing (b) or (c) first; no batch that needs the 45 draft diagram labels, which wait for Project Claude's review). BACK-LINK-CLASS is merged (#1275); ANALYTICS-FIELDS and QUESTION-ID-BUILD have nothing left that a night run can build (27 Dec 2026).
First (Jon, 29 Dec 2026): if a cloud session is already working, the run stops at once; the test is in the scheduled task. BIG-FIRST (decisions.md, 29 Dec) binds the run: no small PR merges while a big one is open. Rules: Small or Medium items only, from this list only. A batch item (FEEDBACK-TEACHES, EXIT-CONTROL, SCREEN-READER, ANALYTICS-FIELDS, QUESTION-ID-BUILD, AA-COMPACT) is claimed per batch, as EXIT-CONTROL's item says, and claimed slugs are skipped. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## In progress (home)

- BIGGER-BIT PR 2, #1343 (29 Dec 2026)



## HOME-NIGHT: ruled home items that need nobody awake (lane: home; tier: as marked; after GAME-WIDTH PR 15; Project Claude, 27 Dec 2026)

What: each is a docs/todo.md row, ruled or purely mechanical. Read the row first and check it is still true today; if it is already done, trim the row and move on. One PR per line, in this order, never two that touch the same file:
0. **Shared announcer (Shared; Project Claude, 28 Dec 2026, SR-ANNOUNCE in decisions.md), next after the item in hand:** `schools/assets/announce.js` with `MaffsSay(text)`, and check-screen-reader.py counting a page that loads it as passing (a), with a plant. No game page changes in this PR.
1. **Portal (Small):** PORTAL-RESET-TRIGGER (Jon ruled 29 Sep 2026: a cleared search fires `reset`). No new field; analytics.md stops calling it reserved.
2. **Escape-room teacher pages (Shared, escape-rooms/assets/):** SCROLL-BOX-FOCUS and TEST-ESCAPE-RATING-UNHIDE, with KILN-FOLLOW-UPS (1) and (2) (Jon ruled 29 Sep 2026; plain wording, no jokes).
3. **Kiln lock (Medium):** KILN-FOLLOW-UPS (3), the floor on `a` in gen-escape-variants.py. Only that lock's variants may change; the room's verifier recomputes every answer. If the floor would change another room, stop and write decisions.md.
4. **Checks (Shared):** ROSTER-CELLS, CHECK-BANKS-ESCAPE, LEDGER-LINE-DRIFT and EXTRACT-BANKS-MISREAD. Each has a self-test plant. No check gets weaker: if a corrected count shows a real gap, it becomes a todo row, not an exception.
5. **Canon and rules text (Shared, docs only):** CANON-SEARCH-RULE, CANON-ROOM-ESCAPED, CANON-MONEY-ANSWERS, ANSWER-BOX-CANON, WHOSE-SIDE-TIMER-LINE, and AGENTS.md's start-up line gains the cancelled checkout once CHECKOUT-STALL has merged. Write what the code does today, checked against it.
Limits: no game's questions, marking or wording change; nothing Jon has not ruled.
Done when: each PR is merged and its todo rows are trimmed. Then see "When a lane's list is empty".

## BIGGER-BIT-FIXES: Jon's play notes on But They've Got a Bigger Bit! (lane: home; tier: Medium; before WALKED-ON-THE-BUS, or straight after it if that is already started; Project Claude, 29 Dec 2026)

Why: Jon is playing it now (29 Dec, 10:57, Stage 1, a window 2545 px wide). More notes may be added here while he plays: read this entry again before opening the PR.
1. **The question shows its answer.** Stage 1's `s ? 40` keeps its `?` after marking (`symbolControl`, games/bigger-bit/index.html). Once the answer is marked, right or wrong, the correct symbol takes the place of the `?` in the question, in the right-answer colour and with a spoken name, so the line reads `s < 40`. Hold a right answer long enough to see it.
2. **Too much empty cream on a big screen.** Cause: the page is on the large-screen layer but `data-pointer="held"`, so it never scales up. Its two pointer reads (`nearest()` in schools/assets/inequality-line.js, the graph tap in the page) are fractions of the element's own box, so zoom should cancel, as in Bearing Blitz. Prove it with a measured test under zoom for both (line and graph) in check-large-screen.py, then put the page on POINTER_VERIFIED. maffs-it-then-plot-it-bruv is held too: if its tap is read the same way, measure and release it in the same PR. negative-number-line is a different fault (LARGE-SCREEN-POINTER) and stays held.
   Scaling alone leaves Stage 1's symbol question small, since nothing is drawn on it: also give that question larger type and larger symbol buttons where the window has room. Phones unchanged.
3. **Double full stop.** Context stems end in a full stop and the page adds another ("the number of sweets.. Which symbol"). Fix it where the stem is made or joined, once, and have verify-bigger-bit.py fail on ".." in any question text.
4. **Wording.** "A team needs under 12 players" does not make sense: use "A team has". In every context stem the letter is set as maths, like the letter in the line below it.
5. **Start picture.** Jon supplied it and is happy with it (29 Dec, 11:01): two slices of cake with a biscuit > between them. The files are on branch `art/bigger-bit-cover` (docs/art/covers/bigger-bit.webp, bigger-bit-600.webp and the covers.json entry). Take those three into this PR (named exception to the art lane's folder) and put the picture on the start screen as the other games do, Start still on the first screen on a laptop and a phone. Never crop or mirror it so the sign is lost or turned round: the open side faces the big slice. If the art lane opens its own PR for bigger-bit, do not merge both: this one stands.
6. **Jon's lines (approved 29 Dec, 11:05; use them word for word).** Fill `LINES`; the speaker is Colin, who got the small slice (words only, no drawing of him). Same pattern as Pythagoras in Possibly, Maybe: right and wrong lines are dealt without repeats in a run, one a question, above the game's own reason or slip line, which never changes and always shows. A right answer's joke shows once, on the question's last step, held long enough to read both. On a phone the reason and Next stay on the screen; if they do not fit, the joke is what goes.
   - Start: Look at the picture. Look at it. Mine's the one on the right.
   - Stage intros, above the worked example:
     - 1: The open side faces the bigger slice. It has never once faced me.
     - 2: A filled circle means you can have that number. An open one means you can look but not touch. Like that cake.
     - 3: Divide by a negative and the sign turns round. It's the only way I'm ever getting the big slice.
     - 4: More than a crumb, less than a slice. That's not a question, that's my birthday.
     - 5: Draw the line. Stay on your side of it. That's how we share a sofa now.
     - 6: Find where the curve crosses the line. I know where my brother crossed the line. It was at the cake.
   - Right: You can cut the next cake. | Correct. I'm keeping that as evidence. | Right. See how easy it is to be fair? | Extra icing on your slice for that answer. | Finally, someone who can tell which bit's bigger. | Correct. Best news I've had since the cake came out.
   - Wrong: Not quite. Have a crumb and look at the working. I've got one spare. | Not that one. I'm not angry. I'm saving that for whoever cut the cake. | No, but it's still a fairer mistake than that slice. | Not this time. We've both been let down today. | Nope. Take your time. My slice only took one bite.
   - Results, by questions right first time out of 8: 8: Eight out of eight. You got the whole cake. I'm fine about it. | 5 to 7: Most of the cake. That's more than I got. | 3 or 4: About half. Do you know what I'd do for half? | 0 to 2: A sliver. I know the feeling. Same again?
7. **Stage 3's worked example is the wrong question** (Jon, 29 Dec, 11:06: it ends on x > 11/2). Cause: `exampleItem(3)` takes the first two-step item in the bank, whatever its answer, and that is the hardest of them (d 10.5). Choose on purpose, for every stage: the example is an easy item with whole-number answers, picked by its properties and not by its place in the bank, and verify-bigger-bit.py checks it.
   - Stage 3 shows two, one after the other: `2x + 6 < 20`, giving x < 7; then `-4x \ge 20`, giving x \le -5, because the sign turning round is what the stage is about.
   - Every step in Stages 3 and 4 says what was done, in words, beside the line: "Take 6 from both sides", "Divide both sides by -4: the sign turns round". The first step no longer repeats the question.
   - The example is not dealt in the run that follows it.
8. **The main button is unreadable under the mouse** (his screenshot: "Show the next step", white on pale blue). Cause: `.btn:hover:not(:disabled)` outranks `.btn.solid`, so the solid button keeps white text on the pale hover colour. Give `.btn.solid` its own hover that keeps its background. Fix every page with the same pair of rules in this PR (grep `.btn:hover:not(:disabled)`), and check the contrast while hovering, not only at rest.
9. **The worked examples draw nothing** (Jon, 29 Dec, 11:06: "why is it not being drawn ?"). `exampleFor()` builds text steps only, so Stage 2 says "Read this number line" with no line on the page, Stages 3 and 4 say "draw it" and never do, and Stages 5 and 6 talk about a graph that is not there. Every example shows the picture its questions use, from the same shared parts (`MaffsInequalityLine`, `MaffsPlot`), never a second drawing routine:
   - Stage 2: the number line is there from the start, above the steps.
   - Stages 3 and 4: the last steps draw the answer on the line in order: the circle (open or filled, with the reason), then the arrow or the joining line. Stage 4 then marks the whole numbers.
   - Stage 5: each boundary line appears with its own step (dashed or solid), then the region is shaded and labelled R.
   - Stage 6: the curve is there from the start; the roots, then the part of the x-axis, are marked as their steps appear.
   - One idea a step: today's last line in Stage 3 packs the sign, the circle and the rule for every circle into one sentence. "11/2" in a sentence is set as maths too.
   - verify-bigger-bit.py fails if a finished example in Stages 2 to 6 has no drawing, or if what is drawn is not the example's answer. The PR shows a screenshot of each finished example at 1366x650 and 390x844, the button still on the screen.
10. **Fractions are typed as proper fractions** (Jon, 29 Dec, 11:16: "it's fine to have halves, but we need to allow proper fractions to be entered". This replaces an earlier note here that took the halves out: the five half answers STAY, nothing in the bank changes). Stage 3's number box shows `3/2` in a line. Use the shared `MaffsFractionInput` (schools/assets/fraction-input.js: one box that splits into top over bottom when `/` is pressed, signed, as Y So Steep does), with the keypad's fraction key working in it on a phone and `/` on a keyboard. Never a second fraction box.
   - The box is the same on every question, so it never gives away which answers are fractions.
   - Any equal value counts, as now: 3/2, 6/4 and 1.5 for 3/2. The shared box refuses a decimal point by design, and 1.5 is a right answer to an inequality, so it needs an opt-in decimal mode in fraction-input.js; every page that does not ask for it behaves exactly as today. That change makes the PR Shared tier.
   - The same fraction is stacked wherever the answer is written back: the question, the slip line, the working, and the number line's label.
   - Stages 1, 2 and 4 have whole-number answers only and keep the plain box.
11. **Remove "Put x on the right"** (Jon, 11:16, asked if it is needed). It is not: every answer can be written with x first, no question asks for x on the right, and only four of Stage 3's 48 naturally end that way (3x < 4x - 2, x - 4 < 3x - 18, 5x - 3 < 6x - 3, 4x \le 8x - 24). Take out the button, `swappable`, `xFirst` and their styles and verifier steps. For those four, the working shows the turn as its own line with its reason: "2 < x is the same as x > 2: the open side still faces x".
12. **Stage 5's bank: 27 of its 48 questions are poor and must be replaced** (Project Claude, 29 Dec, from Jon's screenshot of the example at 11:17). The marking is right; the questions are not good questions.
   - In 25, one inequality (or two) does nothing: `x \ge 0 and x \ge 3 and y \le -4`, `y > -1 and y > 3`, `y \ge 0 and y \ge 2 and y > 5`. That is 18 of the 24 three-line questions. A run of eight holds 4 or 5 of these 27 on average.
   - In 4, the region is a sliver with no whole-number point inside it clear of the edges of the grid, so there is nothing to test: `y > 2 and x < -5`, `x \ge 5 and x + y \le 5` (today's worked example).
   - Cause: the generator accepts any set of lines whose region has area 4 or more; nothing asks each line to matter (the spec never said so). Fix it in inequality-gen.js where the region is accepted, not by hand-picking: (a) taking away any one inequality makes the region in the window bigger by at least 4 squares; (b) the region is at least 8 squares; (c) it holds a whole-number point that is not on a line or on the edge of the grid; (d) two inequalities on the same letter alone are allowed only as a band (2 < y < 4). Every rule in the spec still holds: 48 items, both windows, solid and dashed mixed, at least 16 regions without the origin.
   - verify-bigger-bit.py recomputes (a) to (d) from the lines itself, with a plant for each. The PR body lists all 48 questions with their region letter and test point: the PR is Shared tier and Project Claude reads every one before it merges.
13. **Stage 5's worked example** becomes `x > 1 and x + y \le 5`: one dashed line, one solid, drawn as item 9 says. It tests a named point in full: "Test (2, 1): is 2 > 1? Yes. Is 2 + 1 \le 5? Yes. So that part is R." (x + y = 5 goes through (0, 5) and (5, 0)). "The right side of every line" goes, here and in the marking line (`reasonFor`, region): it reads as the right-hand side. Say "the side where the inequality is true".
14. **Stage 5 does not say what to do, and one wrong tap ends the question** (Jon, 29 Dec, 11:19, on x \le 4 and x \le 1: "I have no idea how to make the lines appear ... it automatically coloured the wrong bit and called it wrong, the instructions for the plot needs to be in the example and also on this screen"). Three causes in games/bigger-bit/index.html: the step says only "Is the line solid or dashed?" and never which line; choosing Solid or Dashed is what draws the line, and nothing says so; and a wrong Dashed ends the question, so the game shades the answer itself and the student never picks a region.
   - **Say which line, on the screen, every time.** Each line's steps are headed by it: "Line 1 of 2: x \le 4. Its boundary is x = 4." Then the instruction: "Is the boundary part of the answer? Choose and the game draws it." The two buttons show what they mean (their little lines slope, so they never hint at up or across): a short solid line with "Solid: \le or \ge, included" and a short dashed one with "Dashed: < or >, not included".
   - **The line is on the graph while it is being asked about**, faint and plain, once the student has drawn it (item 15), and turns solid or dashed when chosen. It is never drawn before that. The inequality being worked on is picked out in the question.
   - **The region step says how:** "Tap the part of the graph where both are true, or choose its letter. Then press Confirm." ("all three" with three lines.)
   - **A wrong step does not end the question.** Stages 3 to 6, every question of more than one step: say what went wrong, put the right version on the graph or the line, and carry on to the next step with a "Carry on" button. The missed mark stays missed, "right first time" stays lost, and the question still sends one question_answered (correct: false). The full working and Next come after the last step. The game never shades R or draws the final answer before the student has had their go.
   - **The message is about this line and this choice**, never both cases at once: "You chose dashed. x \le 1 includes 1 itself, so the line is solid." It replaces `dashSlip`.
   - The test point in the working is a point well inside the region, never a corner of the grid ((-6, -6) today).
   - The worked example (items 9 and 13) shows this same screen being used: the same headings, the choice being made, the line changing, the tap, the shading. Stage 6's example and steps get the same treatment: what to type, what appears, what to tap.
   - All of it fits a phone: the instruction and the buttons on the screen with the graph at 390x844.
   - verify-bigger-bit.py plays a run with a wrong choice at each kind of step and checks the question goes on to its last step and logs once.
15. **The student draws every line in Stage 5, and can get it wrong** (Jon, 29 Dec, 11:19: "how does it know whether I wanted a vertical or a horizontal line ? we should allow the students to get this wrong, it's an important lesson"; 11:21: "drawing the correct line is important"). Today a tap on the graph only chooses the region. For x = a and y = b the game draws the line itself; for a sloping line the student types two y values and the game plots them. One way replaces both, for every line:
   - "Tap two points on the line y = x - 1." Any two crossings on the line are right. Taps snap to the crossings; the first point can be tapped again to take it off. The second tap draws the line right across the grid, plain and faint, whatever line it makes; then Check. A mark for each line drawn, then the solid or dashed step (item 14). The typed y values (`pts`, `ptsControl`) go.
   - Help on the step for a sloping line, always there: "Pick an x, work out y, tap that point." The instruction for x = a and y = b never says up, down, across, vertical or horizontal: that is what is being tested.
   - The tap works as in Maffs It, Then Plot It, Bruv (its `crossing()` and `onTap()`), but that page has no keyboard way in and this step needs one: with the graph focused, the arrow keys move a visible marker one crossing at a time, Enter or Space places or takes off a point, and each move is read out ("3, 4").
   - Named slips, each its own message, worked out from the points tapped. x = a, y = b: the other way round ("Your line is y = 4: every point on it is 4 up. On x = 4 every point has an x of 4, so it goes up and down through 4 on the x-axis."); the sign lost; both. Sloping: the point tapped as (y, x); the slope the wrong way; the constant's sign lost; otherwise the wrong point is named and tested: "(2, 3) is not on y = x - 1: when x is 2, y is 2 - 1 = 1."
   - **The drawn line says its own equation** (Jon, 11:22: "it should tell them the equation of the line they have drawn, in red if it's wrong and in green if it's correct"). Check writes the line's equation beside it, in KaTeX, line and equation in the site's wrong red or right green, with a cross or a tick so colour is never the only sign: "Your line: y = 4 ✗" or "Your line: x = 4 ✓". The equation is worked out from the two points, never taken from the question: x = a, y = b, or the same form as the line asked for (y = mx + c, or ax + by = c in lowest whole numbers), fractions stacked. Before Check the line has no equation and no red or green, or the student could redraw it until it turned green. It is read out too, and never covers a point, a tick label or the other line's equation. The green goes back to the line's own colour at the solid or dashed step.
   - **Tapping a drawn line offers to delete it** (Jon, 11:22: "clicking on the line again brings up a decision to delete the line so they can fix mistakes"). A tap on the line, or on either of its points, asks beside it: "Delete this line?" with Delete and Keep. Delete clears the line and its points, ready to draw again. A "Delete line" button does the same, for the keyboard and for anyone who does not think to tap. The tap area is at least 44 px across; with a line drawn, a tap elsewhere on the grid does nothing. A line already marked right cannot be deleted.
     - Before Check, deleting is free, as often as they like.
     - After a wrong Check, the line stays red with its equation and the slip message, and the student deletes it and has one more go. The step's mark and "right first time" are gone, but they fix it themselves. The "Carry on" of item 14 is not offered for this step until then.
     - Wrong twice: the second line stays red and the right one is drawn beside it in green, each with its equation; then Carry on, with only the right line left.
     - Still one question_answered for the question, correct: false.
   - The bank: every sloping line passes through at least three crossings inside the grid; at least 12 lines x = a and 12 y = b across the 48, a run of eight always meets both, and at least 8 of them have a negative number.
   - The worked example (item 13, x > 1 and x + y \le 5) shows two points being tapped for each line, (1, 0) and (1, 3), then (0, 5) and (5, 0), and says why each line goes that way.
   - verify-bigger-bit.py recomputes each slip from the points and plants a swapped one.
16. **The region letters look like open circles** (Jon's screenshot, 11:21). A, B, C and D each hang off a hollow ring, which in this game means "not included", and they look like points to be plotted. Show the letter alone, larger, in the middle of its region, no ring. The graph's y label also sits on the instruction line: clear it.
   - **R never sits on a letter** (Jon, 11:24: "the R was placed directly over the letter you choose, please be careful of this it adds confusion"). Cause: the letters and the R are both put at the middle of the region, and nothing takes the letter away when R is drawn (`drawLetters()`, `afterRight()`, `revealWrong()`). R takes the place of that region's letter. After a right answer the other letters go too; after a wrong one they stay, so the message about the region they chose still makes sense.
   - The rule for the whole graph: no two labels ever overlap (letters, R, line equations, tick labels, points), in Stages 5 and 6 and in the examples. verify-bigger-bit.py measures the label boxes on every Stage 5 and 6 question, before and after marking, at 1366x650 and 390x844, with a plant that puts R back on a letter.
17. **A finished question waits for the student** (Jon, 29 Dec, 11:24: "it didn't stay on the screen long enough for me to take a screenshot, so give them more than a second to look at the answer"). A right answer moves on by itself after `HOLD_MS`, 2000 ms (line 962), too short to read the reason and look at the graph. In every stage, after the last step of a question, right or wrong, the finished picture, the reason and Colin's line stay until the student presses Next; on a right answer Next works at once, no wait. A right step in the middle of a question holds for 3 seconds, or until the student taps "Carry on", whichever is sooner. verify-bigger-bit.py checks that a right last step is still on the screen 10 seconds later. This replaces the hold in item 6, and item 1's "hold long enough to see it".
18. **Stage 5's working tests numbers the student has never seen** (Project Claude, from Jon's screenshot, 11:26: y < -4, y \le -3x + 20, x > -3). Testing (-2, -6) in y \le -3x + 20 is written "-12 \le 20 is true". That is 3x + y \le 20, a rearrangement the game never shows. Cause: `workLines()` (line 462) tests `A x + B y` against `C` for every line; the generator's `sides()` (inequality-gen.js:423-426) already gives the two sides in the question's own form and the slip line uses it. Use that one function for both. It affects all 13 y = mx + c lines.
   - Show the substitution, not just the result: "y \le -3x + 20: is -6 \le -3(-2) + 20 = 26? Yes."
   - Pair each inequality with its boundary and its test on the graph's own colours, one block a line, instead of all the boundaries and then all the tests: shorter, and it fits a phone.
   - A wrong region's message names the letter they chose and why: "You chose D. Test a point in D, (-2, -3): is y < -4? -3 is not less than -4, so D is not it." The test point is marked on the graph while the message shows.
   - verify-bigger-bit.py checks that both sides of every test shown equal the question's own two sides at that point, with a plant that puts the rearranged form back.
Done when: merged; a screenshot of Stage 1 before and after marking at 2560x1310, 1366x650 and 390x844 is in the PR; one line in decisions.md says it is ready for Jon to play again. Still unlisted.

## WALKED-ON-THE-BUS: the two-way tables game (lane: home; tier: Medium; after BIGGER-BIT; Project Claude, 28 Dec 2026)

What: build `docs/queue/bus-spec.md`, which is the whole brief. Unlisted; no jokes written for Jon; no start picture until he gives one. The PR also moves the spec to docs/history/ and updates its line in docs/todo.md.
Done when: merged, main green, and one line in decisions.md says it is ready for Jon to play.

## BIG-SCREENS: every remaining game uses the shared width and the classroom-screen layer (lane: home; tier: Shared for the first PR, then Medium, about 8 games a PR; after TERRIBLE-ADVICE-CORE, in turn with BIGGER-BIT; Project Claude, 28 Dec 2026)

Priority: as FEEDBACK-TEACHES. What: two half-finished rollouts done together, one visit per game: GAME-WIDTH below (43 pages have no `data-game-width` on 28 Dec) and docs/todo.md row LARGE-SCREEN-ROLLOUT (24 of the 123 game folders load large-screen.js). It replaces the rest of GAME-WIDTH's PR 2 onward; GAME-WIDTH's rules and its list of surveyed exceptions still bind.
- First PR: the list. For each game: width yes or no, layer yes or no, and why not (pointer-placed pages stay held under LARGE-SCREEN-POINTER; retired, withdrawn and forwarding pages are out). Order by answers since September, most played first.
- Then batches. Skip a game named in an open FEEDBACK-TEACHES claim or PR; come back to it after that merges, so it is measured once.
- Ruling on the row's open point: a measurement is current only for the layout it measured. A PR that changes a page's layout re-measures that page in the same PR.
- Both needs measured (normal and Aa), every stage that starts, by measure-large-screen.py; never typed by hand.
Limits: no game's questions, marking or behaviour. A page that breaks at the wider width in a way its own CSS cannot absorb stays as it is and is listed.
Done when: check-large-screen.py's NOT_YET holds only listed exceptions.

## PLOT-MIGRATE: Graph Transformer and Gradient Hunter draw with the shared plotter (lane: home; tier: Medium, one game a PR; after BIGGER-BIT PR 1, which changes plot.js; Project Claude, 28 Dec 2026)

What: docs/todo.md row PLOT-MIGRATE (Jon, 27 Nov 2026): where these pages only draw, they draw with schools/assets/plot.js; tapping and dragging stay in the page. y-so-steep is already on it; graph-sketcher waits for its redesign (Sept 2027).
Limits: every graph shows the same curve, window and marks as before: the verifier compares the drawn curve with the item's own function at 20 points on every item. If plot.js lacks something, it is added to plot.js, not worked round in the page.
Done when: both are merged and neither has its own axis or curve drawing.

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

Left on their own width so far (surveyed exceptions, 24 Dec 2026): Given That (its tree-diagram labels are SVG text that scales with the column, `.tree-branch-label` 12px; its short-laptop `#gameScreen` is 1200px, wider than the shared 1100px. Project Claude: no page-level override of the token; when its turn comes the labels stay at 11px or more on the shared column, measured by verify-given-that.py at 1366x768 and 1280x720, normal and Aa). core-maths-paper1 joined the column in #1281 (after the measure fix, #1276) and core-maths-paper2c is in #1284 (its unsteady card was its own `.screen` shrinking to the question; fixed on the page). Still on their own width: seven-bridges (todo GAME-WIDTH-SEVEN-BRIDGES), take-a-walk (todo GAME-WIDTH-TAKE-A-WALK), curling-friction (no theme.css), and as-you-can-see, possibly-maybe and who-ate-all-the-pies (their charts cap at 340px by reading the container).

## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## CLOUD ORDER (Project Claude, 29 Dec 2026, 08:20; replaces every "after ..." in the cloud items below until 3 Jan)

1 RTFQ PR 1 (the bank); 2 GATE-CHECKOUT-TIMEOUT, its PR opened only once #1343 has merged; 3 FEEDBACK-TEACHES batches while a PR waits; 4 RTFQ PR 2; 5 ICE-CREAM-GCSE; 6 ITS-ALL-GREEK; 7 NUMBER-TOPUPS; 8 KEYPAD-LAST; 9 SCREEN-READER and EXIT-CONTROL. New games first: they are what has to be finished by 3 Jan. SCREEN-READER keeps for January.

## In progress (cloud)

- ITS-ALL-GREEK PR 1 (29 Dec 2026)
- RTFQ PR 2 (29 Dec 2026)


## GATE-CHECKOUT-TIMEOUT: a slow checkout is stopped and retried, not left to eat the job (lane: cloud; tier: Shared, Gate files; straight after CLOUD-RULED's BOOLEAN-BLITZ-LENGTH, before RTFQ; Project Claude, 29 Dec 2026)

What: docs/todo.md row GATE-CHECKOUT-TIMEOUT. Main went red on a checkout that fetched for 14 to 19 minutes on 28-29 Dec (runs 52307812396, 52354803385, 52406434499, 52434443854); each stopped both lanes until a re-run. Do it at the shared layer, once for every `actions/checkout` in the workflows: a step time limit well under the job's, then one retry of the checkout.
- merge-pr.py makes its one start-up rerun of a run whose only failure is that timed-out checkout, and tells it apart from a checkout that failed for the PR's own reasons by what the log says, not by the conclusion alone. Selftest plants for both.
- Measure first: the slowest normal checkout in the last 50 Gate runs sets the limit, with room; write the figure in the PR body.
Limits: no check's own work changes; no other job's time limit. AGENTS.md's start-up line is home's: write the wording in decisions.md for home's HOME-NIGHT item 5.
Done when: merged, main green, and the todo row moved to todo-done.

## RTFQ: Read The Full Question (lane: cloud; tier: PR 1 Shared, PR 2 Medium; after STAT-ATTACK-GCSE; Project Claude, 28 Dec 2026)

What: build `docs/queue/rtfq-spec.md`, which is the whole brief. PR 1 is the bank and waits for "#N approved"; while it waits, take FEEDBACK-TEACHES batches. Unlisted; no jokes written for Jon.
Done when: both are merged, main green, and one line in decisions.md says it is ready for Jon to play.

## ICE-CREAM-GCSE: four more GCSE stages for I Dropped My Ice Cream (lane: cloud; tier: Medium; after RTFQ; Project Claude, 28 Dec 2026)

What: build `docs/queue/ice-cream-gcse-spec.md`, which is the whole brief. The game stays unlisted.
Done when: merged, main green, and one line in decisions.md says it is ready for Jon to play.

## ITS-ALL-GREEK: It's All Greek to Me, and the Greek letters page (lane: cloud; tier: Medium, two PRs; after ICE-CREAM-GCSE; Project Claude, 28 Dec 2026)

What: build `docs/queue/greek-spec.md`, which is the whole brief. Unlisted; the page stays out of the sitemap and the menus until Jon lists the game.
Done when: both are merged, main green, and one line in decisions.md says it is ready for Jon to play.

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

What: docs/todo.md row 3.21 (Jon, 4 Oct 2026: one shared keypad, MaffsKeypad). Checked 28 Dec: 8 of its games still do not load keypad.js: 52dle, chart-interrogator, factor-theorem, fermi-lab, given-that, like-terms-collector, percentage-flip, screening-room. (estimation-golf after its own item; glorious-gantt with its rebuild; tax-theft already loads it: check it is used, then take it off the row.)
Limits: marking stays with MaffsAnswer exactly as it is; a game whose boxes take something the keypad cannot type (an inequality, a word) says so in the PR and keeps its box for that. Phone fit measured with the keypad open, normal and Aa.
Done when: the row lists only glorious-gantt.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

Claim first (Jon's lanes collided twice, 24 Dec 2026): before building a batch, push a docs/queue/-only commit adding one line under "## In progress (cloud)" or "(home)": `EXIT-CONTROL claim <date time>: <slugs>`; skip every slug another claim names; remove your line when the batch merges. A claim older than 6 hours with no open PR is void. What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Small batches)

What: Jon, 18 Dec 2026, 16:50 (docs/todo.md row SCREEN-READER; canon 7.6.3). The check is in (scripts/check-screen-reader.py, warn list scripts/screen-reader-warn.json). Fix in batches of 5-8 games a Small PR, easiest first (start with the 31 pages that fail (b) or (c), then the live regions), removing each from the warn list; where games share the shape, fix the shared asset once. Limits: no spoken audio added; no visual change except focus outlines where missing; the maths is never simplified. Claim each batch first.

## SCORE-KEY: the leaderboards page says what the ticker's colours mean (lane: home; tier: Small; bundle it with UPDATES-LINES (1); Project Claude, 29 Dec 2026)

What: Jon, 29 Dec 2026, 08:48: nothing on the site explains HIGH SCORE and WEEKLY BEST. A short key at the top of leaderboards/index.html, above the game cards, in the ticker's own look (index.html's `.high-score` yellow and `.weekly-best` blue on the same dark band, so each colour passes contrast), as real text:
- HIGH SCORE: the best score ever for that game and stage.
- WEEKLY BEST: the best in the last 7 days, but not the best ever.
- No badge: a recent score. "best" shows the one to beat.
Limits: the ticker itself does not change; the colours come from one place if both pages can share them; nothing below the key moves off a phone's first screen more than the key's own height.
Done when: merged, with an /updates/ line. BIG-FIRST applies: it goes in with other small work.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
