# But What If He Walked ON the Bus? Two-way tables (spec, Project Claude, 28 Dec 2026)

Jon's decisions (28 Nov, 21 Dec 2026): two-way tables get a game of their own; the name is his. Slug `walked-on-the-bus`. Keys `ks3`, `gcse`, one level of content, no picker. DfE S2 and P6; P9 (conditional, Higher) belongs to Given That. Light theme. Merged unlisted.

## Every stage
48 items or more from a seeded generator (`schools/assets/two-way-gen.js`): 2 × 2, 2 × 3 and 3 × 3 tables with totals; every cell a whole number from 2 to 60; every total right by construction. Contexts: travel to college, lunch choice, phone type, sport, pets, tickets, trains on time or late, day or evening course. The first item of every Stage 1 run is walk, bus and car. No year groups. 8 a run, easiest first; one board a stage. No clock, no calculator. Typed on MaffsKeypad, whole numbers by MaffsAnswer.exact, fractions through MaffsFractionInput in any equal form. A mark for each step right first time; after a wrong one the slip, the working and Next.
`LINES` is empty: the lad who asks "but what if..." is Jon's to write. No start picture until he gives one.

## Stages
1. **Read it.** A full table. One number asked for in words ("How many girls take the bus?", "How many people walk?", "How many were asked altogether?"). Slips: the row total for the cell; the column total for the cell; the right column in the wrong row.
2. **Fill the gaps.** 3 to 5 empty cells. The student may fill any cell that can be worked out now; one that cannot be yet says which other cell it needs, and is not marked. Slips: added the total in with the parts; added where it should be taken away; row and column mixed. Every item has exactly one completion, and a route that needs one step at a time.
3. **Build it from words.** Five or six sentences ("55 students were asked. 28 were boys. 12 boys walked. 11 girls took the bus..."). The student puts each number in its cell (tap a number, tap a cell), then works out the rest. At least 12 items give a fraction or a percentage instead of a number ("A quarter of the 48 adults..."). Slips: a total put in a cell; the right number in the wrong row.
4. **Use it.** The student reads the question, picks which total it is out of (the row, the column or the grand total, three buttons showing their numbers), then types the fraction or percentage. Half are "one person is picked at random: what is the probability they are a girl who walks?" and half "what fraction of the girls walk?". Slips: the grand total used for "of the girls"; the row used for the whole group; the fraction upside down. Percentages come out whole.

A sentence such as "of the girls" is the point of Stage 4: the feedback always repeats the words that say which total.

## Shared parts and layout
The table is a real HTML table with row and column headers, so a screen reader can read it. At 320 px a 3 × 3 with totals must fit without sideways scrolling: labels are at most 9 letters. Cells are at least 44 px tall.

## Verifier
Recomputes every table from its given cells alone, proves one completion, and checks every sentence against the finished table. Every slip differs from the answer and from the other slips. Plants: a total off by one; a table with two completions; a Stage 4 key out of the wrong total; a slip equal to the answer.
One PR, Medium, with the whole bank printed in the PR. Second PR only if the first review asks for one.
