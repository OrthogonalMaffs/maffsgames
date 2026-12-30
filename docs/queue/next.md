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


## BIGGER-BIT-LAST: five things before Jon plays it (lane: home; tier: Medium; next for home, before BIG-SCREENS batch 4 is widened; Project Claude, 30 Dec 2026)

Found by playing all six stages, right and wrong, at 2545x1273, 1190x1086, 1366x650 and 390x844 (136 steps at each size: no errors, no dead ends, squares of 22 px or more). All in games/bigger-bit/index.html.
1. **A wrong step always gives the right answer.** Stage 3's wrong first step names the slip ("An equals sign was typed") and then asks the student to draw an answer they have never been told: x \le 2 appears nowhere. Class: check every step of every stage. After a wrong step the feedback shows the slip, the working and the answer, and the next step's heading carries it ("You have x \le 2. Now draw it."), also after a right step.
2. **Stage 6 never shows its finished answer.** The last step, right, says only "That is the region written as inequalities." Show the inequality itself (x \le -4 or x \ge -3, as chosen), and keep the chosen part of the x-axis marked on the graph with its open or filled ends.
3. **The start picture is off the screen at every size**, below six stages, while Colin says "Look at the picture". From 900 px wide put the picture and Colin's line to the right of the opening text (that half of the card is empty), the whole picture visible, both slices and the sign. On a phone put a short version under the title if the first stage still shows on the first screen; if it does not fit, leave it below and move Colin's line to sit directly under the picture.
4. **Formulas never break across lines** in the question: "y \le -2x +" / "14." and a full stop alone on a line, in Stage 5 at 1366x650 and 390x844. Each inequality stays whole, its comma or full stop with it.
5. **Carry on stays on the screen** after a wrong drawing in Stage 4 at 1366x650 (28 px under the footer: the student's line and the right line are both there, with the spent buttons between them; hide the buttons), and after a right step in Stages 5 and 6 at 390x844 (4 to 34 px).
verify-bigger-bit.py checks 1 and 2 on what is visible, for every item.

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

- NUMBER-TOPUPS 3, component-crusher (30 Dec 2026)


## RTFQ-PAPER: the student's working looks like a student's exam answer (lane: cloud; tier: Shared, for the 48 rewritten questions; first for cloud, before RTFQ-PICTURE and RTFQ-FRIDAY; Project Claude, 30 Dec 2026)

Jon played Stage 3 (30 Dec, 09:47): "line 3 is not working, this is not a good question"; "why do the lines need numbers? why not just write the workings out like a student would"; "it should be written as if a student had submitted this as their answer". He approved the mock-up at 10:02: branch `art/rtfq-paper-mockup`, docs/art/mockups/rtfq-paper.png and .html. That branch is never merged: copy what is useful.

Root cause: the generator writes Stage 3 as one expression simplified line by line, which is an answer book's layout, not a student's. So the slip can be the answer line itself (8 of 48: all negative-subtract and adding-bottoms items), some first lines only copy the question, and nobody writes "3 × (60 ÷ (2 + 3))".

**The bank, Stage 3 (all 48 rewritten in rtfq-gen.js, same 12 mistakes, 4 of each)**
1. Each line is one short thing a student would write: "2 + 3 = 5", "60 ÷ 2 = 30", "3 × 30 = 90". Equations keep one equation a line. No line only repeats the question, and there are no nested brackets in the working.
2. Exactly one line holds the mistake. Every other line is correct in itself, or follows correctly from the line before.
3. At least one line of working comes after the mistake, so change the question where it needs another step: "Work out 3 × (6 − 10 − 8)." gives 6 − 10 = −4, then **−4 − 8 = 4**, then 3 × 4 = 12, answer 12. Three to five lines. Over the four items of each mistake it is not always on the same line, and over the stage no position holds more than half.
4. The final answer is a field of its own, written on the paper's answer line with its unit. It is not a line that can be tapped.
5. The reason names this item's own numbers, then the rule: "−4 − 8 = −12, not 4. Taking away from a negative goes further below zero." Fault to fix here: hours-and-minutes 2, 3 and 4 explain 30 minutes when the question has 15, 45 and 12.
6. No line of working ends in an ugly number a student would have stopped at (x = 37/3): choose numbers so the wrong answer looks believable.

**The page, Stages 2, 3 and 4 (one shared paper block, not three)**
- White exam paper: the printed question at the top, the student's working in handwriting on ruled lines, "Answer" with the dotted line at the bottom right. No line numbers, no boxes, no "line 3" in any wording. The paper is about as wide as the mock-up's (700 px at most), not the whole column.
- Handwriting is Patrick Hand (Google Fonts), a clear print hand, never joined up, 1.5rem or more. In Aa it is the Aa font. The working is a picture of handwriting, so it is not KaTeX: fractions are stacked, minus signs are real ones, letters and digits cannot be confused (x and ×, 1 and 7). Say so in one line of canon 7.1.1. Printed maths outside the working stays KaTeX.
- Stage 3 instruction: "Sam got this wrong. Tap the line where it goes wrong." Every line is a button, at least 44 px high and the full width of the ruling, with a visible hover and focus style, and nothing that hints which one.
- After the tap a hand-drawn red circle goes round the line with the mistake. On a wrong tap the student's own line is marked too, a dashed grey ring with the words "You tapped this", so the two are told apart without colour. Today the student's own tap is not shown at all.
- Step 2 keeps the paper on the screen, circled, with the answer box below it.
- Stages 2 and 4 use the same paper for the student's working; nothing there is tapped, and their questions do not change.
- A screen reader hears each line as its maths, and the circled one as "the mistake".

**A calculator in Stage 4** (Jon, 30 Dec, 10:22: "higher questions are going to need a calculator"). The stage tests reading, not 21.5 × 11.5 by hand.
- The game becomes `by stage` (canon 4.4), as take-a-walk and its-on-sale do it: Stages 1 to 3 "not allowed", Stage 4 "scientific", with the badges, the maffs-calc-stages map, the roster cell and the shared MaffsCalc beside Stage 4's answer box on step 2. The start screen's "no calculator" goes: the badges say it.
- Stage 4's questions do not change. An answer the calculator gives in another form still gets the format message, unmarked: a decimal typed for "in terms of π" is the misreading that item is about, so it stays marked as that slip.
- Stages 1 and 2 stay without one, so their six circle questions (`diameter`) must not need 3.14 × 9 × 9 by hand: each says "Use 3 as an estimate for π." in place of 3.14, with the answers, misread answers and working recomputed. The slip (the diameter used as the radius) is unchanged.
- With the calculator open, the question, the answer box and Check are on the first screen at the four sizes below.

Limits: apart from those six, Stages 1, 2 and 4's questions, all marks, scores, events and boards stay as they are. question_id: a rewritten item gets a new key.
Done when: verify-rtfq.py recomputes every line and checks rules 1 to 4 and 6 on all 48, with a plant for a mistake on the last line and one for two wrong lines; verify-rtfq-game.py taps every line of all 48 and finds both marks; Next and the answer box are on the first screen at 390x844, 1366x650, 1190x1086 and 2545x1273, in Aa too. The PR body prints all 48 in full (question, lines, answer, right answer, reason) and waits for "#N approved": Project Claude reads them all.

## RTFQ-PICTURE: Jon's picture on the start screen (lane: cloud; tier: Medium; straight after RTFQ-PAPER; Project Claude, 30 Dec 2026)

What: Jon supplied the picture on 30 Dec 2026 (08:22): an exam paper on a school desk, bits of it circled in red, one bit far too many times. Both sizes and the covers.json entry are on branch `art/rtfq-cover` (e591cb3f). Bring that commit into the task branch, unchanged.
- games/rtfq/index.html shows it on the start screen with the shared `start-art.css` and the same img markup as games/bigger-bit/index.html (600 and 1200 px files, width and height set). The alt text is the covers.json one.
- **It is seen without scrolling.** From 900 px wide it sits to the right of the opening text, inside the same card, the whole picture visible. On a phone it goes under the title only if the first stage button still shows on the first screen; if not, below the stages. (Bigger Bit's picture went below six stages and was off the screen at every size: BIGGER-BIT-LAST, 3.)
- The roster row's "there is no start picture" goes.
Limits: no question, wording, score or event changes. The voice is RTFQ-FRIDAY, below. The game stays unlisted, so no /updates/ line.
Done when: the picture and the first stage button are both on the first screen at 2545x1273, 1366x650 and 1190x1086, in Aa too, and the first stage button is at 390x844.

## RTFQ-FRIDAY: the game's voice, a horse who never reads the question (lane: cloud; tier: Medium; same PR as RTFQ-PICTURE if that has not been pushed, else straight after it; Project Claude, 30 Dec 2026)

What: Jon approved the character and every line below on 30 Dec 2026 (08:31). Use them word for word; they fill the empty `LINES`. He is a horse called Friday, very sure of himself, who always picks the least important thing in the question. Words only: he is never drawn.

**The riddle.** Start screen, one short block: "A man rides into town on Friday. He stays three nights, then leaves on Friday. How?" The results screen of every stage gives the answer: "The horse is called Friday." Until a stage has been finished on this device his lines are in quotation marks with no name; afterwards they are signed Friday. Tell "finished" from the page's own `rtfq_best_` keys and a flag held in the page: store nothing new. His name is nowhere else on the start screen, in the page's description or in the alt text.

**Lines and when each may be used**
| Where | Line | Only when |
|---|---|---|
| Start | I've read the title. How hard can it be? | |
| Step 1, stages 1, 2, 4 | I think THE is the most important word here. | "the" is a word of this question and not in its trap phrase |
| same | I've circled AND. Twice. | the same, for "and" |
| same | OF. It's always OF. | the same, for "of" |
| same | I've circled the full stop. They did say read the FULL question. | the question has a full stop |
| same | I've circled the question mark. That's the bit they're asking. | the question has a question mark |
| Step 1, stage 3 | I've circled the equals sign. It looked lonely. | the working shown has an = |
| same | I only check the last line. It's nearest the pen. | the first wrong line is not the last line |
| Any step | Reading between the lines, I think we should multiply both sides by zero. | the question gives an equation to solve |
| same | Reading between the lines, there's a gap. I've left mine blank to match. | |
| same | Reading between the lines, I think it's the horse again. | a stage has been finished on this device |
| Last step, right | You read ALL of it? There were loads of words. | |
| same | I'd have got that, if I'd read it. | |
| Last step, wrong | That's what I put. I'd worry about that. | |
| same | I had my answer before I saw the question. Saves time. | |
| Results, every question right first time | Every one right. Did you get a different question to me? | |
| Results, half the marks or more | "Some right, some wrong." I stopped reading after "some right". | |
| Results, under half | Try reading them again. I'm told it's different the second time. | |

**Rules**
1. A joke appears only after the step is marked, below the real reason and the working, never before or instead of them. Stage 1 asks which words matter, so an earlier "THE" would read as a hint.
2. He never names a word in the trap phrase ("the increase" rules out THE). Match whole words, in the question as the student sees it.
3. One joke a question at most, on step 1 for odd questions and the last step for even ones; no line twice in a run of eight.
4. He is told apart from the teaching at a glance: smaller, his own style, never in the green or red of a mark.
5. Next stays on the first screen wherever it is now. If a joke would push it off, that joke is left out. The first stage button stays on the first screen with the riddle and the picture: the riddle matters more than the start line, so drop the start line first.

Limits: no question, answer, mark, score or event changes. The game stays unlisted: no /updates/ line.
Done when: verify-rtfq-game.py plays all 192 items right and wrong and checks rules 1 to 3 on the visible text, and a planted "THE" on a question whose trap is "the increase" is caught. Roster and help-audit rows say what the start screen now has.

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
