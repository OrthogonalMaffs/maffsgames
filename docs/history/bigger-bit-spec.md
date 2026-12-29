# "But They've Got a Bigger Bit!": the inequalities game (spec, Project Claude, 28 Dec 2026)

Scope and name: Jon, 2 and 20 Dec 2026 (docs/todo.md row INEQUALITIES-GAME). Set notation is a later version. Slug `bigger-bit`. Level key `gcse`. DfE A3, A22 (one variable and the number line are Foundation; two variables, quadratics and the graph are Higher). It is merged unlisted: listing is Jon's, after he has played it.

## For every stage
- Six stages, picked one at a time, each its own mode and board (`stage-1` to `stage-6`), as Maffs It, Then Plot It, Bruv does it. Stages 5 and 6 carry the word Higher. 48 or more items a stage from one generator with a fixed seed, `schools/assets/inequality-gen.js` (no DOM); 8 questions a run, easiest first, no repeats.
- A stepped worked example opens each stage. No clock, no lives. Calculator: not allowed.
- A mark for each step right first time. One `question_answered` per question: `correct` is every step right first time.
- After a wrong step: the named slip in one line, then the working, then Next. After a right one: a short reason (SR-36).
- Multiple choice only where it is said below. All other answers are typed on MaffsKeypad (with < > ≤ ≥ as buttons) or placed on the drawing.
- Correct answers are computed by the generator, and recomputed by the verifier from each item's own numbers with separate code.
- Personality lines go in `LINES`, left empty: they are Jon's. The maths feedback is plain and complete without them. The start picture is also Jon's; until it arrives the start screen has none.

## Stage 1: Which bit's bigger? (symbols, and listing integers)
- 16 items: put <, >, ≤ or ≥ into a statement in words ("x is at least 5"; "fewer than 8 people"), chosen from the four symbols.
- 32 items: "List the integers that satisfy −2 < x ≤ 3". The student taps the integers on a strip that runs at least 2 past each end; 3 to 7 integers in the answer; at least half cross zero; all four mixes of < and ≤ at the two ends.
- Slips: a strict end included; an "or equal to" end left out; zero missed; the symbol reversed; "at least" read as <, "at most" read as >.

## Stage 2: On the line (reading and drawing)
- 24 items read: a drawn number line, type the inequality (symbol by button, number typed). 24 items draw: the inequality given, draw it. One-sided and two-sided in each.
- Drawing: tap the line to place an end (it snaps to the integers), tap the circle or press a button to make it open or filled, then choose left, right or a second end. Nothing is marked until Check.
- Slips: the circle the wrong way round; the arrow the wrong way; the end one out; one end missing.

## Stage 3: Sort it out (solving, one-sided)
- Solve, then draw the answer on the line. Typed as symbol and value; `3 < x` is accepted for `x > 3`.
- Shapes, in order: x + a < b; ax ≥ b; ax + b < c; a(x + b) > c; x on both sides; a negative x term (16 of the 48). Integer answers, and halves in at most 8.
- Slips: the sign not flipped after dividing by a negative; the sign flipped when nothing negative was divided by; an equals sign typed for the symbol; only the first term in the bracket multiplied; a term moved without changing its sign.
- The working for a negative x term shows both routes: divide by the negative and flip, or add the x term to both sides. Then one value is tested in the original inequality.

## Stage 4: Stuck in the middle (solving, two-sided)
- For example −5 < 2x + 1 ≤ 9: solve (two ends typed, two symbols chosen), draw it, list the integers. At most 8 items have a negative x term.
- Slips: the operation done to one part only; the symbols swapped between the ends; Stage 1's listing slips.

## Stage 5: Claim your bit (Higher: regions on a graph)
- Two boundary lines, then three, each a whole-number line that crosses the grid: x = a, y = b, y = mx + c, x + y = k, ax + by = k. Axes −6 to 6, or 0 to 10.
- For each line: (1) give two points on it by filling in two y values (x = a and y = b skip this); (2) solid or dashed. The game then draws it. Lines already drawn stay.
- Then the region: the student taps inside the part they want. That whole part is highlighted, and they confirm. The REQUIRED region is shaded and labelled R, never the unwanted side (Jon, 20 Dec).
- Marked by which side of each line the part is on, never by where the tap landed. A tap within a quarter of a square of a line asks for a tap clear of the line and is not marked.
- Every part also has a letter and a button, so it can be chosen without a tap and by keyboard.
- A wrong region names the inequality it breaks and tests a whole-number point inside that region: "(0, 0): is 0 > 2(0) + 3? No, so this side isn't it." The test point is never on a line.
- Every required region holds at least one whole-number point strictly inside it and lies at least partly inside the window; no three lines meet at one point. In at least 16 items the origin is NOT in the region, so "pick the side with (0, 0)" is not a way to win.
- Slips: solid for < or dashed for ≤; the wrong side of one line (named); a y value wrong at a negative x.

## Stage 6: The curvy bit (Higher: quadratic inequalities)
- x² + bx + c with whole-number roots, plus x² < k; 8 items with −x². Half between the roots, half outside.
- Steps: (1) type the two roots; the game draws the parabola; (2) tap the part or parts of the x-axis wanted, open or filled ends chosen; (3) choose the answer from four ways of writing it.
- The wrong choices are named slips: −2 ≥ x ≥ 3 written as one statement (no number does both); between for outside, and the reverse; x < ±3; the strict and "or equal to" signs swapped.

## Shared parts
- `schools/assets/inequality-line.js` (new): draws a number line with open and filled ends, arrows and a joining bar; takes taps, arrow keys and ◀ ▶ buttons. Every placement is marked by the existing `MaffsNumberLine.placementCorrect`, snapped: no second marking rule. Touch targets are 44 px.
- `schools/assets/plot.js`: today it draws curves, points and segments, and has no shading. Add one call, a filled polygon under the curves, with a tone and a pattern so the region never relies on colour alone. Every page already on plot.js draws exactly as before, and its verifier passes unchanged.
- Region geometry (cutting the window by the lines, sides, test points) lives in the generator, with no DOM.

## Three PRs
1. Shared parts and the generator, with a verifier that checks all six banks (Shared tier: Project Claude approves).
2. The game with Stages 1 to 4, unlisted, joined to every shared check from the start (SR-30).
3. Stages 5 and 6.

Verifier plants, each caught: a flipped sign left unflipped in a key; a circle's fill swapped; a listed integer missing; a region's side swapped; a test point on a line; three lines through one point; "outside" keyed as "between"; a slip whose value equals the answer.
