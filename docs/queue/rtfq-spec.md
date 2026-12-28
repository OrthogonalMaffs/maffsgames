# RTFQ: Read The Full Question (spec, Project Claude, 28 Dec 2026)

Jon's decisions (15 Nov, 21 Dec 2026): a game of its own, never a mode of Word Problem Decoder; the name is always given with "Read The Full Question"; for Essentials, KS3 and GCSE; it holds the exam's "what did the student do wrong?" questions: spot the mistake, then answer correctly. Slug `rtfq`, title "RTFQ: Read The Full Question". Keys `ks3`, `gcse`, one level of content, no picker. Light theme. Merged unlisted: listing is Jon's.

What makes it different from the site's other spot-the-mistake games: the student always works out the right answer and types it, and most mistakes come from not reading the question.

## Every stage
48 items or more from a generator with a fixed seed (`schools/assets/rtfq-gen.js`, no DOM); 8 a run, easiest first, no two of one template in a run; one board a stage. No clock, no lives, no calculator. A mark for each step right first time; one `question_answered` per item. Answers typed (MaffsKeypad, MaffsAnswer, MaffsFractionInput), matched by value. After any wrong step: the slip in one line, the working, Next. After a right one: one line of reason.
Student names in the questions are ordinary first names, drawn from a list, never the same twice in a run. The question's own words are plain. `LINES` stays empty for Jon; no start picture until he gives one.

## Stage 1: Find the words
A word problem. The student taps the words that change the answer (3 to 5 phrases are tappable, each a button at least 44 px tall, in the sentence, reachable by keyboard; one is the trap). Then they type the answer. If the typed answer is the misreader's, the feedback says so: "79 is how many altogether. The question asks how many MORE."

## Stage 2: What did they do wrong? (misreading)
The question, and a student's working and answer. The arithmetic is right; the question was misread. Step 1: choose what they missed, from four (the true one, and three other phrases from the same question). Step 2: type the correct answer.

Stages 1 and 2 use these 16 templates, 3 or more items each, with new numbers and contexts in each stage:

| Trap | Shape | Right | Misread |
|---|---|---|---|
| how many more | 48 adults, 31 children | 17 | 79 |
| not | 5 red, 3 blue, 4 green: P(not red) | 7/12 | 5/12 |
| each, twice over | 4 boxes, 6 rows in each, 5 in each row | 120 | 30 |
| significant figures | 0.04683 to 2 s.f. | 0.047 | 0.05 (2 d.p.) |
| mixed units | 2 m by 40 cm, area in cm² | 8000 | 80 |
| the increase, not the new price | £80 goes up 15%: find the increase | £12 | £92 |
| diameter given | circle, diameter 10 cm, π = 3.14, area | 78.5 | 314 |
| perimeter, not area | 9 cm by 5 cm | 28 | 45 |
| change | 3 at £4.35, paid with £20 | £6.95 | £13.05 |
| there and back | 35 miles each way, 5 days | 350 | 175 |
| the difference in a ratio | £40 shared 3 : 5, how much more | £10 | £25 (the bigger share) |
| the fraction left | 2/5 spent, 1/4 saved, the rest left | 7/20 | 13/20 |
| one fixed charge | 4 at £7, delivery £5 for the order | £33 | £48 |
| simplest form | 18 out of 24 as a fraction in its simplest form | 3/4 | 18/24 |
| whole ones only | 130 people, coaches of 48: how many coaches | 3 | 2 |
| the one that joins later | 6 people, mean 5; one more scores 12: the new mean | 6 | 5 |

The "simplest form" item uses MaffsAnswer.fractionForm: 18/24 is right in value and gets the format message, not a wrong mark; in Stage 2 it is a fine mistake to find.

## Stage 3: Which line went wrong? (method)
A question and a student's working in 3 or 4 numbered lines. Step 1: tap the first line that is wrong. Step 2: type the correct answer. 12 slips, 4 or more items each: adding before multiplying; −3 − 5 = 2; (−4)² = −16; adding the bottoms of fractions; expanding only the first term in a bracket; moving a term without changing its sign; 5% taken as 0.5; a triangle's area without halving; the mean divided by the wrong count; 1 h 30 min taken as 1.3 hours; angles in a triangle summed to 360°; a ratio share divided by one part instead of the total.
Exactly one line is the first wrong one; every line after it follows correctly from it. The right line is highlighted before step 2.

## Stage 4: Higher
Stage 2's two steps. 8 templates, 6 items each:
| Trap | Shape | Right | Misread |
|---|---|---|---|
| the original price | £64 after 20% off | £80 | £76.80 (20% added back) |
| without replacement | 4 red of 9, two taken and kept: P(both red) | 1/6 | 16/81 |
| percentage change of the original | 200 to 250 | 25% | 20% |
| both solutions | x² = 5x + 14 | 7 and −2 | 7 only |
| leave in terms of π | circle, radius 6 cm, area | 36π | 113.1 |
| a bound, not the rounded value | 8 cm and 4 cm, nearest cm: greatest possible area | 38.25 | 32 |
| give the coordinates | where y = 2x + 1 meets y = x + 4 | (3, 7) | x = 3 only |
| area scale factor | lengths in the ratio 2 : 5, area of the small one 36 cm² | 225 | 90 |
Fractions in the without-replacement item are typed in any equal form. "Both solutions" and coordinates have two boxes; the misread answer fills one, so in step 2 an empty second box gets a prompt, not a mark.

## Verifier and approval
Recomputes every right and misread answer from the item's own numbers, with separate code, and requires them to differ and the misread one to be the value the named misreading gives. Checks that every sentence is grammatical with its numbers (singular and plural), that each trap phrase appears once in its question, and that Stage 3's wrong line is the first false one. Plants: misread equal to right; the trap phrase missing; a second wrong line; a doubled answer of x² = 5x + 14 accepted with one box.
PR 1: the generator, the bank and its verifier. The bank is printed in full in the PR (question, trap, right, misread) and waits for "#N approved": Project Claude reads every item. PR 2: the game. PR 3 moves this file to docs/history/.
