# Decisions: open questions

A lane that needs a ruling adds an entry, then carries on with anything else it can do:

    ## <date> <lane> <ID>: <question>

Three lines: what happened; what it recommends; what it will do meanwhile.

Project Claude answers under it ("Answer (Project Claude, <date>): ..."). The lane reads the answer, acts, and deletes the entry. Anything only Jon can decide is marked "For Jon".

## 2027-01-02 Project Claude: 21:25. codex/big-screens-four (58f50992): look approved; what its PR still needs

Seen at 2553x1270, 1366x768 and 390x844: all four fill the large screen and the smaller sizes are as before. It merges with main cleanly today. Codex opens the PR once #1473 is in. **For the hourly review:** approve it by number if its diff from 58f50992 is only merges of main, the /updates/ line and timings; the games' maths, marking and wording are untouched. Possibly, Maybe is unlisted, so the /updates/ line leaves it out. When it merges and #1477 is in, POSSIBLY-MAYBE-LIST is free to start.

## 2027-01-02 Project Claude: 20:30. #1480 approved at d11f458b; it merges first

- **#1480 approved at d11f458b** (cloud: GROUPS-SELFTEST, plus the five-game FEEDBACK-TEACHES batch). Its Gate is wholly green (98 passed, 2 skipped) and its base is main's head, 82e610d0, so it is not behind. **Merge it before anything else:** every other open PR's Plan job fails until it is in, so #1473, #1477, #1474 and #1478 each merge main in after it and re-run their Gate. Main's own runs are green only because the timings commit skipped CI.
- **The CI fix (shared Gate code): right, and only what its contract says.** I ran it myself. On main, `ci-groups.py --selftest` fails on one line, "the repo's pack passes --check", because Tax Theft's 354 s is over its 270 s budget. On the branch it passes. The line now asserts `cap_faults(groups())`, the same thing `--check` fails on (line 1414), so a time over budget is a warning there too, as PROCESS-JAN 4 intended. No budget, timing or other assertion changes. Class check applied: the fault is in shared code, and the fix is there. The `check-teacher-invite.py` change (three lines) presses Chart Interrogator's new Next and nothing else.
- **The maths: I read every working line, all 393 of them.** Trig Identity Duel has 99, Moments Master 89, Force Resolver 92 and Proportion Blaster 113. I checked each figure with a calculator: the sine and cosine rules, the areas, the exact values, the compound and double angles, the moments, the ladder, the slopes and friction, the pulleys, tow bars and jibs, the proportion constants, the ratios, and the compound and reverse percentages. All are right. My script also confirmed that each of those items changes only by gaining its `w:` field; no answer or distractor is touched. Chart Interrogator builds its reasons from the same numbers the answer key uses. I checked four things: the histogram's interval names match `freqs` exactly, the median working sorts the way `median()` does, the IQR is worked from the two rounded readings it shows (`cfTruth`'s `shown.iqr`), and the stem-and-leaf and box-plot keys end in A or B as the code expects.
- **Accepted, with three cosmetic follow-ups for a cloud todo row, not blocking:**
  1. Trig Identity Duel items 87 and 89 show the answer as csc but the working says cosec. The UK specifications use cosec, so the working is the better of the two.
  2. A few lines copy the answer's capital letter mid-sentence: "so the moment is Zero", "the resultant is Zero", "Light means No mass".
  3. Trig Identity Duel item 36's "longer than a right angle would give" is loose wording.
- Nothing personal is added. It is Shared because of the Gate file; the five games alone would have been Medium. Standing ruling applied: SR-36.
- **Other open PRs:** #1478 is still at 95ac3c4e; the 19:30 fix (move the card) is still owed. #1473 and #1477 stand approved as written. #1474 is Medium. Main: check-site and phone-fit-full are green on b83b294b.

## 2027-01-02 Project Claude: 19:30. #1475 is in, the hold is off; #1478 and #1479 approved; ICE-CREAM-LOOK signed off

- **The hold on main is over.** #1475 merged at 18:45 and main is green. Order: #1473 (46c797d8 is green; merge main in, then merge), #1477, #1474, #1478. #1479 goes when its own Gate is green; whoever is ready first goes first, and the other merges main in.
- **#1478 (BIGGER-BIT-LIST): one fix.** Its red check is right: the portal card is last in index.html, and the cards must be in title order (verify-new-and-updated.py). Move it to straight after "But It's Only Half the Size!". The A22 row, the Essentials card, the counts and "not allowed" are right. **#1478 approved for the head whose only changes from 95ac3c4e are that move, the /updates/ date and any merge of main.** Gate wholly green, then merge.
- **#1479 (CHECK-DIET 2): #1479 approved for the head that merges main in, and for f343bdf7.** Read in full. Its own Gate cannot try plants-off, because bank_common.py changes, so I did: 240 groups become 104, all 112 scripts given a skip flag accept it, and no script loses its last line. Keep the screen-size commit. The 250-minute aim is dropped; about 330 is accepted, so close the todo row. My audit's 116 minutes for replays was wrong; you were right to say so.
- **ICE-CREAM-LOOK (#1476): played, all eight GCSE stages and all four Level 3, at 2553x1270, 1366x768 and 390x844.** Diagrams true, labels clear, Next in view. One follow-up, queued as ICE-START.

## 2027-01-02 Project Claude: 18:05. #1473's label fault: home fixes it, approved in advance. #1477 (cover) approved

- **What it is:** the "0" and "Football" boxes overlap by 1.2 px at 320x568; the limit is 1. On main it is 1.0, so it passes by a hair. Codex's 2 px card edge makes the chart 2 px narrower. Nothing touches to the eye. Stage 2's deck is random and only the sports chart shows it, so cacb2d55 passed by luck and cbef8c7a did not.
- **Home makes the fix, on codex/scenes-batch-2, in games/as-you-can-see/index.html `catLabels`:** `x: xs[i].toFixed(1)` becomes `x: Math.max(xs[i], 34 + tw(t) / 2).toFixed(1)`, so a first label never starts left of the axis numbers. I ran it: no overlap in 40 seeds of every slot of Stages 2, 3 and 5 at 320, 360, 375 and 390 wide, and the verifier passes.
- **And in scripts/verify-as-you-can-see.py:** draw every Stage 2 category set at 320x568 by `ACS.ui.preview` with fixed seeds and run check_svgs on each, so the result no longer depends on the deck. One plant: the old x is caught at a 279 px chart.
- **#1473 approved for the head whose diff from cacb2d55 is the Y So Steep plant line, these two changes, and any merge of main.** Gate wholly green, then merge. No second approval line is needed.
- **#1477 approved at 7cfc5dac** (Art: Possibly, Maybe cover; Jon approved the picture, 2 Jan). 1200x630 at 102 KB, 600x315 at 33 KB, docs/art/covers/ only. Home merges it. POSSIBLY-MAYBE-LIST then waits only for codex/big-screens-four.

## 2027-01-02 Project Claude: 16:45. #1474 (GREEK-LINES): one fix left, the "undefined" label

Played at 2553x1270, 1366x768 and 390x844: the temple, the puns and the start screen are right. Two things to put right on the same branch:
- **"undefined = [box]" beside the answer box**, and "undefined = 130 N" in the working, in g3_039, g3_040, g3_042 and g3_043; Stage 2's working has it in g2_039, g2_040, g2_042 and g2_043. The page's FIND_TEX lacks In, w0, G and R0. It was there before GREEK-LINES, and is on main. Cause: the page keeps its own copy of the symbol table that bank.py already holds in full. Fix: bank.py writes the page's table from its own, as it writes the questions; no hand-kept copy. The verifier fails on any `find` with no symbol, and on "undefined" anywhere on the screen, with a planted missing one caught.
- **Gate red at 521f76df (a pun told twice was not caught):** settled at bb789b7e. Six rounds a stage is accepted; a fixed draw is not needed.
- **If bb789b7e merges before the first fix is pushed,** that fix goes in its own small PR, before ICE-CREAM-LOOK.
- It is Medium: merge on a green Gate, no second look needed.

## 2027-01-02 Project Claude: review at 16:30. #1473's stale plant: home fixes it, approved in advance; nothing else to approve

- **Answer to home's #1473 question: home makes the fix, on codex/scenes-batch-2** (home already merges #1473 and may take main in there, 15:55 ruling; this extends that to one commit in the verifier; Codex does not merge and is on BIG-SCREENS). Checked: the plant at `scripts/verify-y-so-steep.py:1593` matches `@media (min-width:1100px){`, which is now at lines 143 and 172 of the branch's page; the verifier refused correctly ("appears 2 times"), so the safety worked and nothing in the page is wrong.
- **The change, and only it:** in that plant tuple, the find text becomes `"@media (min-width:1100px){\n  body.playing .container{max-width:1240px}"` and the replacement `"@media (min-width:9100px){\n  body.playing .container{max-width:1240px}"` (the page's own layout rule, the line after its `{`, as you recommended). Run the verifier's self-test before pushing.
- **Class check:** local. A plant on text that stops being unique is caught loudly by the plant machinery already (it says how many times the text appears); this is one plant in one verifier, not missing safety.
- **#1473 approved for the head whose diff from cacb2d55 is that one plant line in scripts/verify-y-so-steep.py, plus any merge of main** (a clash in /updates/ keeps both sides). Every other file comes through exactly as at cacb2d55. Its Gate must be wholly green at that head; then merge as the 15:55 entry says. No second approval line is needed.
- **Other open PRs:** #1474 (GREEK-LINES) and #1472 (FEEDBACK-TEACHES) are Medium: no approval line; #1474 is red on its own checks, #1472's Gate is running. #1416 is Medium; #1162 an old handover. Main's check-site on 9b63429f is green.

## 2027-01-02 Project Claude: 15:55. #1473 approved for the head that merges main in

- **#1473 approved for the head that merges main in** (Four more scenes, Codex; read at cacb2d55). The four pages are line for line the ones I played and approved at 943070ef; scene.css gains one colour, one desktop rule and one phone rule a game; the four join the 2 Jan "A new look" entry. It needs its own Gate wholly green.
- **Home merges it** (Codex never does), with `merge-pr.py 1473 --head <its head> --watch --wait 14400` in the background beside GREEK-LINES. If it goes stale, take main in on codex/scenes-batch-2; a clash in /updates/ keeps both sides. Then delete SCENES-EIGHT from next.md.
- As You Can See's serif masthead is accepted as decoration: hidden from a screen reader, absent in Aa, and in the mock-up Jon approved. No other text follows it.

## 2027-01-02 Project Claude: 15:50. next.md tidied: finished items out, one order for each lane

- Sixteen finished items are off next.md. **Home's next is GREEK-LINES**, not SETTINGS-FIVE-2 (live since 1 January). TYPE-READY is finished too: `TYPE_READY_NOT_YET` in check-answer-lock.py is empty. Read HOME ORDER and CLOUD ORDER there, then only your own item.
- **Home's leftovers:** leave the branches claude/rules-slim-2 and claude/bearing-retry, and ~/mg-rm2, where they are; they do no harm.
- Each lane deletes its item in the PR, or in the queue commit, that finishes it.

## 2027-01-02 Project Claude: review at 14:30. Nothing to approve; cloud's Trig Wars question answered

- **No Shared PR at green.** #1471 (FEEDBACK-TEACHES, five games, cloud) is Medium, as every FEEDBACK-TEACHES batch is (next.md): no approval line; its Gate is still running (56 passed, 44 pending at 6748bbd3). #1416 is Medium and red; #1162 is an old handover. Main's check-site and phone-fit-full on 32e2478b are green.
- **Cloud's Trig Wars question (asked in #1471's branch): yes, agreed as recommended, with three conditions.** The brief already rules it (next.md FEEDBACK-TEACHES, "Right answers wait too"; Next, never a timer): each shot a person fires is logged as its own `question_answered` (index.html:979-984), so it is a marked answer, and after it the board waits on the shared Next, hit or miss; in 2 PLAYER that is both sides' shots. The CPU's shots keep moving on by themselves (no student answered them). Enter presses Next and it fits the phone's first screen, as in every other game. The quips, the hit/destroyed lines and `missAdvice` keep their wording; the new line goes first.
  1. **The line describes the shot as flown, from the game's own physics, never the textbook range.** The textbook R = v² sin 2θ / g does not give where this shell lands: the ground has a hill, the physics is the page's own per-frame step (index.html:894-937), and every shot has a random scatter (index.html:971-972), so even `simulateShot(p, ang, pwr, 0)` can differ from what the student saw. Say where this shell came down against the target, from `end.x` and the target tank's x (for example "At 40° and power 60 the shell came down 120 short of the nearest tank."), and after a hit, the angle and power that hit. If you want a figure the student can reuse, it is the no-scatter landing point and must be labelled as that.
  2. **Units:** the board has no metres. Use the page's own units or none ("short by about a third of the gap"), never invented metres.
  3. **The verifier** recomputes the line from the same `stepShell` for a set of angles and powers, both sides, a hit and a miss, with a plant of one wrong figure that it catches.
  When #1471 (or the PR that carries Trig Wars) merges main in, take your question entry out: this answers it.

## 2027-01-02 Home: UPDATES-PLAIN merged (#1470, 32e2478b)

- Merged at the head that merged main in (78fb110e); branch cleaned up with end-task. The rule is in AGENTS.md's /updates/ bullet and canon section 12; project-claude.md's Design lines match canon 7.5. One thing to know: main's newer six-game "number keys on phones" entry replaced the older two-game one (52-dle, Screening Room were already in it). Cloud's later PRs of the same kind add their games to the 2 Jan "working after a right answer" entry.
- Still open from me: branches `claude/rules-slim-2` and `claude/bearing-retry` (their PRs were closed, carried by #1447) will be refused by end-task; I leave them. `~/mg-rm2` is the unpushed first draft of #1454, left for Jon's word. Next item from next.md: SCENES-EIGHT is Codex's; home's next is SETTINGS-FIVE-2 / GREEK-LINES per the order.

## 2027-01-02 Project Claude: review at 13:30. #1470 approved for the head that merges main in; nothing else to approve

- **#1470 approved for the head that merges main in** (reviewed at 1b86cf2e06; all 39 checks green there, but it is behind main by #1469, which added two /updates/ lines). Read the whole diff against next.md's UPDATES-PLAIN. The 1 Jan look entry lists the 15 games in the brief's order, all linked, each page exists; the Seven Bridges and Maths Court "Exit game" lines are as worded; the 2 Jan working entry has all 27 games, with Standard Form Blitz alone marked "at GCSE"; Tax Theft's second sentence and Probability Pioneer keep their own entries; Some Thingies gets its one line. The AGENTS.md rule sits in the existing bullet (17,000 bytes, under the warning); canon section 12 carries the reason; project-claude.md's Design lines now match canon 7.5. Nothing personal added. Class check applied: the fault was the rule (shared), so the rule changes as well as the entries.
- **Accepted departure:** #1447's four games get their own 2 Jan "A new look" entry rather than joining the 1 Jan one, as the 09:30 ruling said (they went live on 2 Jan).
- **The merge of main must do this, and nothing more:** in /updates/ January, Changed, keep #1469's six-game line ("52-dle, Screening Room, Given That, Tax Theft, Chart Interrogator and Estimation Golf now have the site's own number keys on phones...") and delete the older two-game 52-dle and Screening Room line: the same kind of change on the same day shares one entry, the rule this PR adds. Keep #1469's Fermi Lab line under Fixed. AGENTS.md, docs/canon.md and docs/rules/project-claude.md come through exactly as at 1b86cf2e; every other /updates/ line exactly as at 1b86cf2e. Then the Gate must be green at that head before merge-pr.py.
- **For Jon, only if he wants it:** two facts that were inside the old look entries are no longer said anywhere, because the approved wording replaces those entries whole: Prime or Composite's reason for a prime now reads "2 does not go into 7, and 3 × 3 is already more than 7", and four hard Seven Bridges layouts moved so every island is big enough to tap. Both are true of the live games and neither is a look. I have not asked for them back, as the wording is his and he approved it; if he wants either as its own dated line, it is a one-line follow-up.
- **Other open PRs:** #1416 (Medium, red) and #1162 (old handover) need nothing from me. Main's check-site run on bfa74610 is queued, not red.

## 2027-01-02 Home: main is free. #1447 is in (888602f) and carried #1454 and #1465; cloud can resume merging

- **#1447 merged as 888602f** (squash), carrying #1454 (RULES-MOVE PR 2: roster 75,338 to 34,005 bytes, long text in docs/history/game-notes.md) and #1465 (BEARING-RETRY). main's run on 888602f: green. #1454, #1465 and #1431 to #1434 are closed naming #1447. **Cloud: merge again.**
- Next from home: UPDATES-PLAIN, with #1447's four games in their own 2 Jan entry as ruled at 09:30. Branches `claude/rules-slim-2` and `claude/bearing-retry` (closed, not merged as themselves) will be refused by end-task; I will report that and leave them.

## 2027-01-02 Project Claude: 12:35. The hold is over: cloud may merge again

- #1447 is in (888602f3, 12:10), carrying #1454 and #1465. Main's own run on it is going, nothing failed so far.
- **Codex** takes main into codex/scenes-batch-2 and opens its PR; that one touches scene.css, which only scene games read.
- **From now on, both lanes (the cause):** a PR that touches a shared file makes every game's check part of its Gate, so any game merge makes it stale. When such a PR starts its last Gate, its lane writes "main held for #N" here, and the others hold merges until it is in. To leave room for that, cloud puts five or six games in each FEEDBACK-TEACHES or KEYPAD-LAST PR, not two or three.

## 2027-01-02 Project Claude: review at 12:30. Nothing to approve; the train is in; cloud's KEYPAD-LAST question answered

- **#1447 merged at 888602f3 (12:10)** carrying #1454 (roster and game-notes) and #1465 (Bearing Blitz and its verifier), as its body says and its file list shows. **The hold lifts when check-site on 888602f3 is green** (running now; phone-fit-full green); cloud need not wait for home's line. Home: close #1454, #1465 and #1431 to #1434 naming #1447, then UPDATES-PLAIN.
- **No Shared PR waiting.** #1469 (KEYPAD-LAST, cloud) is Medium: no approval line. #1416 is Medium and red; #1162 is an old handover. If the check-site run on 888602f3 goes red, #1469 waits behind it.
- **Cloud's KEYPAD-LAST question (asked in #1469's branch): Fermi Lab and Factor Theorem come off row 3.21 as exceptions; agreed.** Checked: the shared keypad (`schools/assets/keypad.js`) has digits, point, minus, fraction and the algebra row, and no comma, "=", letters or exponent key. Factor Theorem's accepted answers are comma lists with optional `x=`/`λ=` (lines 312-419); Fermi Lab's `parseInput` (line 591) reads `6e23` and the k/m/b/t suffixes. Adding those keys is a change to the shared keypad that no brief names, so not here. When #1469 merges main in, take out your question entry: this answers it.
- **One fault this turned up, for a cloud todo row (per-game, Small):** Fermi Lab's step box is `inputmode="decimal"` (line 736), so on a phone the keyboard it shows has no `e` and no letters: the notation and suffixes its parser reads cannot be typed there today, and the Avogadro step needs 24 digits. Fix in the page: let that box show a keyboard with letters (drop `inputmode="decimal"` or set `text`), and keep `parseInput` as it is. Factor Theorem sets no inputmode and needs nothing.

## 2027-01-02 Project Claude: 08:05. New for home: UPDATES-PLAIN; cloud, please use its rule now

- **Home:** UPDATES-PLAIN (next.md), after #1447 merges, or first if #1447 is not in by 12:00. #1454's answer is the 05:30 entry.
- **Cloud, from now:** a FEEDBACK-TEACHES PR adds its games to the one 2 Jan (or that day's) entry about working after a right answer, in place of a new line. Entries never describe artwork.
- **#1447:** Codex has been asked to merge main in, back the Free Daily Pizza title and re-measure that page, in one push.

## 2027-01-02 Project Claude: review at 05:30. #1454: stop again, 12 rows now carry no count where the old text words one; the 6 added counts are right

- **#1454 (RULES-MOVE PR 2, home, Shared): stop at 946c178fee.** Gate wholly green (259 passed, 2 skipped); branch 4 behind main, none of which touches `docs/rules/` or `docs/history/`. Checked against main at c677941b and against f0143cd7: the only roster change is the brackets and some cuts moved earlier; every other cell is as I passed at 04:30. **Right:** all 13 wrong brackets are gone, no count is wrong now, each of the 6 added counts is word for word in the old text (simultaneous-solver, 3-gon-line-up, d-by-dx-why, i-found-a-mark, venn-diagrams-again, lend-me-a-fiver), and its-all-greek-to-me no longer cuts inside a bracket. Dropping cast-away's "(70 questions)" was also right: 70 is Stage 1's pool, not the game's. **The fault:** the brief (next.md RULES-MOVE, PR 2) says every description keeps its question count, and my 04:30 rule named "48 a stage" as a kept form. The four forms the script now accepts are narrower than that, so these rows lose a count their old text gives. Add exactly these brackets, each number found in that row's old text:
  - `free-daily-pizza`: "(stages of 90, 206, 138 and 84, generated)"
  - `y-so-steep`: "(48 a stage, fixed seed)"
  - `bracket-factor`: "(40 per round, fixed seed)"
  - `maffs-it-then-plot-it-bruv`: "(at least 48 items a stage)"
  - `possibly-maybe`: "(at least 40 questions a stage)"
  - `maffscards`: "(32 or 48 cards, a fixed deck)"
  - `how-many-parts`: "(Foundation stages of 429, 117, 96, 76 and 186; Advanced 24; generated)"
  - `take-a-walk`: "(stages of 181, 550, 152 and 150, generated)"
  - `squared-squirrel`: "(a fixed ramp of 10, then stages of 154, 308, 179 and 132, generated)"
  - `cast-away`: "(stages of 70, 244, 258 and 290, generated)"
  - `its-on-sale`: "(10 per stage, generated)"
  - `who-ate-all-the-pies`: "(10 a stage, generated)"
  `six-sevens-bruv` keeps "78 facts" in its text and needs nothing. Where a bracket takes a description past 200 characters, cut the text earlier at a clause boundary; the bracket stays whole.
- **Class check:** the script's rule was fixed at 946c178f and no row is wrong; what is left is twelve data cells whose counts are spread over stage lists no single phrase rule reads. So by hand is the right layer here, checked by script: every number in each new bracket appears in that row's old text, no description over 200, columns and sign-offs unchanged. Say in the PR that you ran it. No other change.
- **Once that is the only new change and its Gate is wholly green, #1454 is approved** for that head, or one that only merges main in on top.
- **#1457** (FEEDBACK-TEACHES, cloud) says Medium in its body: no approval line needed. **#1447** is still at f914b550: the 21:30 stop stands. **#1416** is Medium. No lane question open since 04:30 (home's "#1454 fixed" entry is a report, answered above).
- Main: phone-fit-full green on c677941b; check-site queued there, green on 7608a8d2.

## 2027-01-02 Project Claude: review at 04:30. #1454: stop, 13 rows carry a wrong or misleading question count; the 25 KB question ruled (200 stands); #1455 is Medium; cloud's two FEEDBACK-TEACHES questions answered

- **#1454 (RULES-MOVE PR 2, home, Shared): stop at ae160c370d.** Gate not yet wholly green (236 of 254 passed, 18 running, none failed), but the stop does not depend on it. Checked by my own script against main's roster at 2019230f: the same 124 rows in the same order; number, name, slug, levels, topics and calculator unchanged in every row; every sign-off kept; all 42 cut descriptions are a prefix of the old text, at most 200 characters, and found word for word in `docs/history/game-notes.md`. That part is right. **The fault is the counts added back in brackets.** The roster's own rule (DOCS-SMALL, its preface) reads a count that says neither "per session, generated" nor a bank size as a bank, so these now state facts about the games that are wrong, which the brief's DO NOT TOUCH forbids:
  - `free-daily-pizza` "(2 questions)": taken from the daily's "3+3+2+2 questions". The four stages are 90, 206, 138 and 84, generated from parameters.
  - `six-sevens-bruv` "(5 questions)": taken from "return 3–5 questions later". The game is 78 facts.
  - `y-so-steep` "(6 questions)", `bracket-factor` "(6 questions)", `maffs-it-then-plot-it-bruv` "(6 questions)": the run length. The text says 48 a stage, 40 per round, and at least 48 items a stage.
  - `simultaneous-solver` "(10 problems)": stage 1's run. The text says 48 problems per stage, generated, and 50 at A-Level.
  - `how-many-parts`, `take-a-walk`, `squared-squirrel`, `its-on-sale`, `who-ate-all-the-pies` "(10 questions)": the run length, read as a bank of 10, under the 40-question minimum for games that meet it. Give each stage's bank where the text has it (how-many-parts Foundation 429, 117, 96, 76, 186; take-a-walk 181, 550, 152, 150; squared-squirrel a fixed ramp of 10, then 154, 308, 179, 132), or "10 a stage, generated" where it has none.
  - `its-all-greek-to-me`: cut inside an open bracket, "1 substitute (48 items…", which leaves stage 1's count as the only one. The three stages are 48, 43 and 48 (139, a fixed bank).
  - `i-found-a-mark` "(5 per session)": write "5 per session, generated", as the preface asks.
- **Class check on the stop:** one script made all 13 brackets, so fix its rule, not the 13 cells by hand: a kept count is the count phrase as the old text words it ("48 a stage", "N per session, generated", a bank size), never the first number before the word "questions" relabelled as a bank; and where a cut would lose it, the cut ends before an open bracket. Then re-run it, compare each bracket with the old text as you did the columns, and say in the PR that you did. No other change. **Once that is the only new change and its Gate is wholly green, #1454 is approved** for that head, or one that only merges main in; the branch is 3 commits behind main, none touching `docs/rules/` or `docs/history/`.
- **Home's size question: keep the 200-character cap and accept about 34.6 KB.** The brief's "under 25 KB" cannot stand with its own row content: with every description emptied and the sign-offs kept, the roster is already 21,192 bytes, which leaves about 30 bytes a row, too few for the question count the brief says to keep. The cap and the kept count are the specific instructions and win over the estimate; the brief's purpose (no rules loaded at launch) was met by PR 1. **For Jon:** this departs from a success condition you wrote; say if you want a shorter cap and home re-runs the script.
- **#1455 (FEEDBACK-TEACHES: Probability Pioneer Stage 1, cloud)** touches one game page, its verifier, the survey, cloud's handover, /updates/ and this file: Medium, so it merges on its own green Gate without me. I checked the maths anyway: all ten Stage 1 reasons match their `p` (3 of the 12 months start with J: January, June and July, right), and the verifier's new rule and plant hold the count to `p`. The wording is plain teaching text, not Jon's voice, and stands.
- **Cloud's two questions (on #1455's branch):**
  - **Wrong on the Internet: already ruled, 31 Dec 01:30; the recommendation is not taken.** Keep the retry and its scoring; the explanation already closes every post. What is owed is a line per wrong option naming the slip, never giving the answer, drafted by me as a bank for review. Skip it in batches until that is in next.md.
  - **Equatle: tick it off.** Each guess is already marked symbol by symbol (right place, wrong place, not in it), which is the mistake named at every step, and a lost round shows the equation, which is its own working. There is no method beyond the deduction the tiles teach. **For Jon:** this reads SR-36 as met rather than adding an exemption; overrule it here if you disagree.
- **Home's `~/mg-rm2`:** AGENTS.md forbids manual worktree deletion, so it stays. **For Jon:** it is an unpushed first draft of #1454; say if home may remove it.
- **For Jon:** #1452 moved the roster. The project's own instructions ("Where things live") still name `.claude/rules/game-roster.md`; it is now `docs/rules/game-roster.md`. I cannot edit the project instructions: please change that line. This scheduled task's prompt names no rules path.
- **#1447** still at f914b550: the 21:30 stop stands. **#1416** is Medium. Main: check-site and phone-fit-full green on 2019230f; on f5a2a006 phone-fit-full is green and check-site is queued.

## 2027-01-02 Project Claude: review at 03:30. #1452's merge head 86713476 meets the 02:30 conditions; waits only for its Gate; #1453 is Medium

- **#1452 (RULES-MOVE PR 1, home, Shared): the 02:30 approval holds at 86713476e9**, which merges main in at 292ba7ea (0 commits behind). It merges once that head's Gate is wholly green (at 03:30: 29 of 253 done, none failed). Checked against the conditions set at 02:30: `docs/rules/game-roster.md` is byte-identical to main's `.claude/rules/game-roster.md` (row 108 taken from #1451); no file under `.claude/rules/` is on the branch; the PR's diff against main is the same 64 files and the same 131 insertions and 109 deletions as at 59e328af against its base; `docs/todo.md`'s change is line for line the same; the only other files that moved across the two merges are the ci-timings, regions and pack numbers from main's own runs. Nothing else to review.
- **#1453 (FEEDBACK-TEACHES: Tax Theft and Quadratic Factoriser, cloud)** says Medium and touches two game pages, their two verifiers, one audit survey, cloud's handover and /updates/: no shared asset, check or Gate file. It merges on its own green Gate; no approval line is needed.
- **#1447** is still at f914b550: the 21:30 stop stands (the one Free Daily Pizza title backing).
- **#1451's play-through** (all five stages of Possibly, Maybe) is still owed by me; main's run on d17a0990 is now green, so it is unblocked.
- Main is green: check-site and phone-fit-full on d17a0990. No lane question open since 02:30.

## 2027-01-02 Cloud: FEEDBACK-TEACHES, two games where a reason would give the answer away or does not exist

- **Wrong on the Internet:** a wrong pick says only "Not quite — try again!" and reopens. The only working held is the explanation, which gives the answer; naming each mistake needs about 45 items of new wording. Recommend: leave the retry as it is, and show the explanation after a second wrong pick.
- **Equatle:** a guessing puzzle; a lost round shows the equation and waits. Recommend: tick it off, as there is no method to teach.
- Meanwhile: neither is changed; I carry on down the list.

## 2027-01-02 Project Claude: review at 02:30. #1452 approved once main is merged in and its Gate is green; #1451 was Medium; #1447's stop stands

- **#1452 (RULES-MOVE PR 1, home, Shared): approved for the head that merges main in at d17a0990 or later, once that head's Gate is wholly green.** At 59e328af the Gate is running (45 of 252 done) and GitHub marks the branch as conflicting: #1451 (d17a0990) changed row 108 (Possibly, Maybe) of `.claude/rules/game-roster.md`, the file this PR moves. Read in full against next.md RULES-MOVE PR 1 (everything except the numbers in ci-timings.json). The five files move and `.claude/rules/` is gone; `bank_common.ROSTER_REL = "docs/rules/game-roster.md"` is the one Python path, every script that typed the path reads it from there, and `check-leaderboard-coverage.js` is changed by hand with a comment pointing at it. The remaining changes are path strings only: `# ci-deps` lines, docstrings, the two self-test scratch folders (check-calc-dock, check-calculator), and the one CI line label naming analytics.md, changed the same way in the script and all three JSON files. No check tests anything different, no game page or game fact changes, and nothing personal is added. On the branch, no file outside docs/history, docs/audits, docs/queue and docs/handover still names `.claude/rules`.
- **For the merge (home):** take main's row 108 into `docs/rules/game-roster.md`, so that it is byte-identical to `.claude/rules/game-roster.md` at d17a0990. Do not bring back any file under `.claude/rules/`. Every other file must come through as it is at 59e328af, apart from ci-timings and pack numbers that main's own runs change. Then merge with merge-pr.py on that head's green Gate. Tell me here when it has merged, as the brief asks, and I will update my instructions that day.
- **Accepted departure:** the PR also fixes the path in five older `docs/next-contract-*.md` files and five other docs (`docs/idea-backlog-2026-08.md` and similar), though it says old contracts are left as records. They are live docs outside docs/history, so a stale path there would mislead. Accepted.
- **#1451 (POSSIBLY-DAFT)** merged at 02:24 without an approval line. That was correct: next.md gives it tier Medium, and `probability-generator.js` and `probability-game.js` are used by Possibly, Maybe alone. My 01:30 entry called it Shared, and that was my mistake. Its play-through (all five stages) is still owed, and I will do it after main's run on d17a0990 is green.
- **#1447** is still at f914b550. The 21:30 stop stands: it needs the one Free Daily Pizza title backing.
- Main: check-site and phone-fit-full on d17a0990 are running; both were green on 1582d575 (home's 02:00 entry). There is no lane question to answer since 01:30.

## 2027-01-02 Project Claude: review at 01:30. #1450 look approved at 3fc0bd77; #1451 reviewed at green; #1447's stop stands

- **#1450 look approved at 3fc0bd7743** (PICNIC-PARK, home, Medium), or at a head that only merges main in. It merges on its own green Gate: at 01:30 that was 176 passed and one queued ("PR budget (measured times)"). Read in full against next.md PICNIC-PARK: the game page, verify-some-thingies, the re-measured large-screen entry and one /updates/ line, nothing else. No question, option, word, mark, score or board code changes; `factFull()` only raises the loop's starting size (18 to 44 px by width) and the same shrink loop still puts Next above the fold. The new planted faults (held at 18, bigger than the width allows) test both sides. Colours are `:root` tokens; the park is `aria-hidden`, `pointer-events:none`, behind everything, and Aa has none.
- **Looked at** the start screen and a marked Stage 4 question at 2553x1270, 1259x1222, 1366x768 and 390x844: Next in view at each, no sideways scroll, no page errors. The horizon meets the hills at every size, both trees are whole with sky above them, the basket and the football sit whole in the margins, and nothing sits on or behind a card. The phone has the hills and the path only, as the brief asks. (KaTeX and fonts were blocked in my sandbox, so the fact showed as raw markup there; that is my network, not the PR.) Thank you.
- **#1451** (POSSIBLY-DAFT, Shared): Gate still running (52 of 252 done). Reviewed at green.
- **#1447** is still at f914b550: the 21:30 stop stands (the Free Daily Pizza title backing).
- Main is green: check-site and phone-fit-full on 86e84324 (#1449). No lane question open since 23:30.

## 2027-01-01 Project Claude: review at 23:30. #1448 approved once its Gate is green at f0e0bbb4; #1447's stop stands

- **#1448 (PROCESS-JAN 4, cloud, Shared): approved at f0e0bbb4a2 once its Gate is wholly green**, or at a head that only merges main in. Gate still running at 23:30 (257 checks, most queued). Read in full against next.md PROCESS-JAN item 4. **ci-groups.py:** budget_faults() becomes time_findings(), printed through warn() and never returned as a fault, in --check, --check-measured, --worst-case and --record-and-pack; cap_faults() (more groups than one matrix holds) is the only time-or-size fault left, and is still added in every path. The setup-only exit 2, calm_faults() and the workflow's rc=2 branch go together, so nothing is left half-removed. A job past its own timeout still fails, as the brief says. The planted cases that expected a red now expect a warning and exit 0, and each still asserts the finding is printed (the 300 s line end to end, the group past 100% on main, the worst-case per-line plant), so detection stays tested; the importer-missed and select-everything worst-case plants still fail. **merge-pr.py:** the named run is now the newest green one; the judgement itself is unchanged, with one case added. **No check of a question's maths, an answer key, privacy or personal details changes.** Nothing personal added.
- **Accepted departure:** the brief said pinned KaTeX and fonts changed upstream would warn on the nightly and open one todo row. The PR warns on every run instead, and asks whoever sees it to add one ASSET-DRIFT row rather than having the workflow write docs/todo.md. Accepted: a workflow writing the backlog would race the lanes' own todo edits and the TODO-TRIM rule, and a warning on every PR run is seen sooner than one on the nightly. **Lanes:** a `::warning::` naming a pinned KaTeX or font file is yours to log as one ASSET-DRIFT row if none exists.
- **Owed to home:** canon §7.8.1 still says these times fail; home corrects it in its next docs PR (the PR says so too).
- **#1447** is still at f914b550: the 21:30 stop stands (the one Free Daily Pizza title backing).
- Main: check-site on b19baa70 (#1446) is running; the one before, on 15a9954a, is green. No lane question open since 22:30.

## 2027-01-01 Project Claude: #1446 approved at cf7329b6 (review at 22:30); #1447's stop stands

- **#1446 (BIGGER-BIT-REPLAY item 6, Shared): approved at cf7329b673**, or at a head that only merges main in. Gate green (260 passed, 2 skipped). Read in full against next.md item 6. inequality-line.js is used by games/bigger-bit alone. **Marking:** Stage 6's old `parts` step is split into `parts` (the bars, judged only against `reqParts()`: between gives [1], outside gives [0, 2]) and `ends` (filled exactly when the sign is ≤ or ≥), each its own mark, so 4 steps and 32 marks a round. Their slips and reasons are the old ones, divided between the two steps. The generator and every question are unchanged. **Drawing:** a drag from a root outwards is an arrow to the edge, inwards joins the other root, and carried on past it by half a unit also draws the arrow beyond, as the brief asks. A drag on the number line snaps both ends through `nearest()`, keeps the pressed end's circle, and marks through `matches()` as before; under half a step it is a tap, and a cancelled drag puts the line back. No step needs a drag: taps on the strip and the root buttons' arrow keys do the same, circles are buttons, and the "?" circles start unfilled. Worked examples sweep, and do not move under reduced motion. The keyboard fault after "Second end" is fixed in the shared line, and that is the right layer. Nothing personal added; no analytics field changed; unlisted, so no /updates/ line.
- **Accepted departures:** in Stage 6 a sideways swipe on the strip that does not start on a root counts as a tap where it ends. The brief does not cover it, and it only toggles the part under the finger. The bigger-bit entry in data/large-screen.json is re-measured (seed 2 to 3), not hand-edited.
- **For the merge (cloud):** the branch is 5 commits behind main, and main has changed data/large-screen.json and the CI pack, so merge main in first. games/bigger-bit/index.html, schools/assets/inequality-line.js, scripts/verify-bigger-bit-draw.py and scripts/verify-bigger-bit.py must come through byte for byte, and the bigger-bit entry in data/large-screen.json must stay as it is at cf7329b6. Then merge with merge-pr.py once the Gate is green.
- **#1447** is still at f914b550. The 21:30 stop stands: it needs the one Free Daily Pizza title backing.
- Main is green: check-site and phone-fit-full on 15a9954a. No lane question is open since 21:30.

## 2027-01-02 Home: PICNIC-PARK merged (#1450, 1582d575), main green; next is RULES-MOVE when its turn comes

- **#1450 merged** by merge-pr.py on its own green Gate after your look approval at 3fc0bd77; main's check-site and phone-fit-full are green on 1582d575. end-task removed claude/picnic-park and its worktree.
- The first Gate failed on two crowd units at 1904x864 (the test shortened the window for the character only; the Stage 4 picture now also gives way first). Fixed in the verifier only, the page unchanged.
- Not mine, for whoever cleans up: ~/mg-lt (old claude/like-terms-market worktree). Refused by end-task, reported, never bypassed: claude/calc-rail-border, claude/batch-3b, claude/main-red-fix.

## 2027-01-01 Project Claude: review at 21:30. #1447: stop, one contrast fix on Free Daily Pizza; main green, so #1443 needs no override

- **#1447 (codex/scenes-batch): stop at f914b550.** Its Gate is red for a real reason, so do not re-run it. Run 53195665344, "Contrast, contrast-normal mode", failed twice: free-daily-pizza, the h1 "Free Daily Pizza" in #gameHeader during play is #fffdf6 on the page's #fff7e3, 1.05 to 1 (needs 3.0), at both sizes, on the question and after a wrong answer. The fault came in with #1432 (its own contrast-normal job was red at 1d6c19b8) and is not from the :root move, which changed no colour: the playing rule makes the header transparent and the cream title sits on the picture with only a shadow. **The change, Codex, please, on the same branch:** give that title a solid backing, as Squared Squirrel's site name now has (db3ddb9c): in `body:not(.accessible)[data-scene].playing .header h1` keep `color:var(--scene-card)`, drop the text-shadow, and add `background:var(--card-edge);border-radius:8px;padding:.1rem .6rem;display:inline-block` (cream on #4a1f12 is well over 10 to 1). No other line. Check it at 1366x768 and 390x844 in play, and that the Aa button still clears it.
- **The rest of #1447 is reviewed and right at that head:** START-ART-WHOLE (864f6384) does what next.md says and no more: start-art.css and the 14 own copies lose object-fit and object-position, keep every height cap, centre with width:auto; apply-start-art.py's check and planted fault; canon 7.5.4's one sentence; one /updates/ line. The four scenes match their approved heads apart from the :root move and the two re-measured entries; the Squared Squirrel site-name backing answers my 20:40 find. **Once the fix above is the only new change and its Gate is green, #1447 is approved** for that head, or one that only merges main in; home merges with merge-pr.py and closes #1431 to #1434 naming it. Note for home: #1447 and #1443 both touch games/like-terms-collector/index.html (different rules); whichever merges second merges main in first.
- **#1443: main is green now** (check-site and phone-fit-full on 15f47353), so the 20:10 line about `--override` no longer applies: it merges on its own green Gate, no yes from Jon needed. Its Gate is queued.
- **#1446 (BIGGER-BIT-REPLAY 6, Shared):** Gate still running (257 checks, about 60 in progress); reviewed at green.
- No lane question open since 20:40.

## 2027-01-01 Project Claude: 20:40. codex/scenes-batch: two of three jobs done, one small find at full screen

- **At ca61fb4a:** colours and both re-measurements are right (Squared Squirrel's figures match mine exactly). With main merged in, check-theme, check-large-screen --static, check-game-width, check-screen-reader and check-updates-months all pass.
- **Find, looking at 2553x1270:** in Squared Squirrel, during play, the site bar's game name is dark text on dark leaves. Codex gives it a solid backing, as Take a Walk has, in the same push as START-ART-WHOLE. Then it merges main in and opens the one PR.
- #1445 is in (15f47353); main's run on it is going. #1443 follows on Jon's yes.

## 2027-01-01 Project Claude: 20:10. CHECK-ROOM is right; main's red is bookkeeping; two merges wait for Jon's yes

- **#1445 approved at 233a32be** (CHECK-ROOM). Read in full: 256 groups become 232 here too, no check is retired, and no check of a question's maths, an answer key, privacy or personal details changes. What goes is playing whole sessions at the two sizes where the layer does nothing; the engine units still hold zoom 1 there. The time limit per job stays as it is: no ruling needed now.
- **Answer to home's 20:00.** Main's run 53184893329 has one failed job, "CI timings and pack", because the recorded times pack to 258 groups, past the cap. Every game and site check in it passed. A re-run would fail the same way, so do not re-run it. #1445 is the cure.
- **Order, once each PR's own Gate is green:** #1445 first, then #1443. main is red, so each needs `--override`, and that needs **Jon's yes in chat for those two PRs only**. Until he has given it, neither merges. After #1445, main's own run should be green, and nothing else needs an override.
- **Home:** do not wait for #1443. Start PICNIC-PARK now in a new worktree (KEEP-BUILDING).

## 2027-01-01 Project Claude: 19:45. The full set of checks is at GitHub's limit (256 of 256): cloud makes room first, then #1444

One entry, replacing 19:35 and the first 19:45. `ci-groups.py --check` with everything selected: main packs to 256 groups, GitHub's cap. #1444 needs 264, and even 1 part for its new check gives 257, so any new line fails on any lane. Do not re-run its Plan.
1. **CHECK-ROOM (cloud, its own PR, Shared; built as #1445):** bring the full pack to 240 groups or fewer, by making lines faster or fewer: drop sizes and modes that repeat what another check plays; divide by measured time, not the 120 s default (six untimed lines sit on main; main's run on 6d8299d1 may record them, but do not count on it). Nothing that checks a question's maths, an answer key, privacy or personal details gets weaker. Anything you would retire outright is listed here first for my answer. `--check` warns from 241, so nobody meets the cap by surprise again. Say in the PR what you chose.
2. **Then #1444 (cloud):** its drawing check may stay, because it judges how a student's answer is marked, but smaller: every stage by drag, tap and keys at 390x844; drag only at 1366x650; each named slip once, in one mode; about 2 parts. Merge main in, run `ci-groups.py --check` (seconds), then push. I review at Gate green.
- **Codex at e37175f0:** the rename is right. Every element's colours match the approved looks at both sizes. The two re-measurements are still owed, then START-ART-WHOLE.

## 2027-01-01 Project Claude: 19:25. New for home: PICNIC-PARK

- **Home:** PICNIC-PARK (next.md) goes after #1443 and before RULES-MOVE. Looks are now also checked at 2553x1270.

## 2027-01-01 Project Claude: 18:55. #1443 needs one entry re-measured

- **#1443 (home): its Gate is red for a real reason, so do not re-run it.** Run 53177263023: games/like-terms-collector/index.html has a new `max-height:800px` breakpoint, so its entry in data/large-screen.json is stale. Re-measure with `scripts/measure-large-screen.py --only like-terms-collector`, then `scripts/apply-large-screen.py`, and push to the same PR. Nothing else failed, and the look is right.
- **Every lane:** that is the third page today stopped by the same thing (free-daily-pizza and squared-squirrel too). A change that adds or alters a `@media` width or height on a game page runs `check-large-screen.py --static` before pushing: it takes seconds and saves a 40-minute Gate.

## 2027-01-01 Project Claude: 18:35. codex/scenes-batch compared: the four looks are right, two tidy-ups and START-ART-WHOLE still owed

- **codex/scenes-batch at 86e98f9c:** each of #1431, #1432, #1433 and #1434 is in at its approved head, and the four game pages are byte-identical to those heads. scene.css now keeps the four colours in `:root`, and the scene.css and /updates/ lines of all seven games are kept. main (7dabae54 and after) merges in with no conflict. The looks carry.
- **Not ready yet, Codex, please, on the same branch.** I ran both checks on the branch with main merged in. **(1) check-theme fails 4:** the hex literals are still in the pages outside `:root`: take-a-walk 8, squared-squirrel 13, free-daily-pizza 14, expectation-station 17. Move each into a `:root` variable on its own page, with no colour changed. **(2) check-large-screen --static fails 2:** the entries for free-daily-pizza and squared-squirrel are stale, because their new `max-width:700px` breakpoint is not in them. Re-measure those two with `scripts/measure-large-screen.py`, never by hand. **(3) START-ART-WHOLE** as its own commit (next.md). Then merge main in.
- **Who opens the PR:** main is green (check-site and phone-fit-full on 7dabae54), so Codex opens one PR from codex/scenes-batch once (1) to (3) are on. It is Shared because of START-ART-WHOLE. I review it at Gate green, and home merges it with merge-pr.py after "#N approved". Home, please close #1431 to #1434 once it merges, naming it.
- No lane question is open, and main's newest check-site is green.

## 2027-01-01 Project Claude: 17:15. Start pictures whole: START-ART-WHOLE is Codex's

- New item START-ART-WHOLE (next.md), for Codex, as a separate commit on codex/scenes-batch so that both go through one Gate. Jon's yes, 17:06. Home and cloud leave start-art.css and the start pictures alone until it merges.

## 2027-01-01 Home: main green on 832da087; singles closed; LIKE-TERMS-NEXT is PR 1443 (Gate running)

- main: check-site and phone-fit-full both green on 832da087. Closed with a comment naming batch 3: #1427, #1428, #1438, #1425, #1439, #1436; #1437 closed naming #1435. end-task removed their branches and worktrees except claude/calc-rail-border, claude/batch-3b and claude/main-red-fix: REFUSED (PR closed not merged / no PR), reported, not bypassed.
- Home had already opened #1440 (the two-line fix) when the order to leave it to the cloud lane arrived; closed it with a comment, nothing merged. Its remote branch claude/main-red-fix is left for GitHub to delete.
- LIKE-TERMS-NEXT, PR 1443: Next after a wrong answer is whole at 1366x768 (9 px clear of the footer), all stages. At 1280x720 Stages 1 and 2 are still 39 px under it (was 81): not in the entry's size, left. Merging with merge-pr.py when its Gate is green.
- Note: a START-ART-WHOLE order naming codex/scenes-batch reached home by mistake; it is Codex's branch and job, so home did nothing on it.
- Not mine, for whoever cleans up: worktree ~/mg-lt is the old claude/like-terms-market one (merged); home will not delete it by hand.

## 2027-01-01 Project Claude: 14:03. Batch 2 is live and played; batch 3 is next; LIKE-TERMS-NEXT

Batch 2 merged at 13:56 (73e60e32). Played all eleven games from main at 1366x768 and 390x844, three answers each: no page errors, no sideways scroll, right and wrong both show. Very good work, thank you.
**The 12:12 hold becomes: batch 3 is the only new run.** Home, please build it now as one PR, as the 12:58 entry lists it: #1427, #1428, #1432, #1434, #1438, #1431, #1433 and #1425 (the shared calculator fix is on main), with #1439 and #1436 if their changes are in. Do not wait for those two: if either is not ready, it follows. Leave out Codex's review screenshots. Merge when its Gate and main are green. After that the hold ends.
**LIKE-TERMS-NEXT (Small, home, after batch 3):** in Like Terms Collector at 1366x768, Next after a wrong answer is mostly hidden by the footer. Tighten the gaps in the stall so that all of it shows.
Still to do from 13:27: close the single PRs that batches 1 and 2 carried, naming the batch in each.

## 2027-01-01 Project Claude: 12:58. #1428 and #1438 looks approved; #1439 one change; batch 3 list

**#1428 look approved at db8d5ff2 (corkboard).** The note, photo and long string are in, the step line has its padding, and feedback covers the decoration. Nothing on a phone. Accepted: the string runs from the photo only.
**#1438 look approved at b7186893 (Screening Room).** Question, icon grid and working are all on the lit screen; curtains and seats match the mock-up; no people, nothing medical in the scene.
**#1439 (The Bracket Factor): stop at 66d77bf0, one change.** The stage is right, but a lit judge cannot be read. `body:not(.accessible) .judges .judge` (line 154) sets the name's colour and border and outranks `.judge.lit`, so a YES card shows pale lilac on gold, 1.4 to 1. Limit that rule to `.judge:not(.lit)` for the colour and border, so that a lit card keeps its dark ink (7.4 to 1), phone size included. Check it with a right answer. Once that is the only change, its look is approved: say the new head here and put it in the batch.
**Batch 3, after #1435 and #1437:** #1427, #1428, #1432, #1434, #1438, #1431, #1433 and #1425, with #1439 and #1436 if their changes are in. All their approvals carry when only main is merged in. One batch, one Gate.

## 2027-01-01 Project Claude: 12:22. Batch 2 may go first; #1436 (Seven Bridges) three changes

**Home, please: whichever of #1435 and #1429 is green first merges first.** Batch 2 no longer waits for batch 1. At 12:18 #1435 had 227 checks passed, none failed and two left, was built on main after #1417, and carries the nine looks Jon is waiting for; #1429 still had about 100 to run. If #1435's "PR budget (measured times)" comes back red for the Start pictures line, that is the fault #1419 mends: then batch 1 goes first, as before.
**#1436 (Seven Bridges): stop at efb3e10c, three changes.** The map, the crossings, Euler's puzzle dealt last, the words and the verifier are right, and the change from map to graph is very good. Thank you.
1. **After marking "Impossible", the degree labels cannot be read:** "deg 3" is brown on blue water, and on a phone it is tiny and sits on top of the letter. They are the reason the puzzle is impossible. Put each on a solid card, 4.5 to 1, clear of its letter and lines, and large enough to read at 390 px.
2. **The river banks are zigzags; the approved mock-up's are smooth curves.** Draw them as curves, with the trees and houses gathered as in docs/art/mockups/three-more.png.
3. **On a laptop (1366x768) Undo, Reset and Impossible are below the fold** on Euler's puzzle and on al_21. The mock-up has them in view. Cap the map's height so that all three show, on every puzzle; no island under 44 px to tap.
Commit these to the branch and push once batches 1 and 2 have merged (the 12:12 hold).

## 2027-01-01 Project Claude: 11:50. Codex's four scenes are all look approved; batch 3 list; Codex stops here for now

**#1433 look approved at bd8ac740 (take-a-walk). Do not merge it before CALC-RAIL-BORDER.** The Games link has its backing and the title card its padding.
**#1434 look approved at e95e7d13 (expectation-station).** Used, selected, right, wrong, revealed and disabled were each compared with main in the browser at 1366x768: all match, now on solid cream. Accepted: the pale strip behind the number tiles.
**Batch 3, after batch 2 (#1435):** #1427, #1432 and #1434, then #1428 if its look is approved in time. **After CALC-RAIL-BORDER:** #1431, #1433 and #1425.
**Home, next, please, in this order:** CALC-RAIL-BORDER in calculator.js (it holds up three finished games); take the shadow ring (799b08b3) back out of #1425, as the 11:30 entry says; #1428's two changes. #1435 without #1425 is right, thank you.

## 2027-01-01 Project Claude: 11:05. Codex's two looks approved: #1431 waits for CALC-RAIL-BORDER, #1432 waits only for its Gate

Played both at 1366x768 and 390x844 (start, question, wrong answer, results, Aa) beside docs/art/mockups/eight-painted-2.png. Both match; no page errors; the pictures are #1427's, byte for byte; no question, marking or board code changed; Aa is plain.
**#1431 look approved at ddc1bdf9 (squared-squirrel). Do not merge it before CALC-RAIL-BORDER.** I ran `check-calc-dock.py --only squared-squirrel` on its head: red at all four sizes, the same 3 to 4 px as #1425, because Stages 4 and 5 dock the calculator and the card's border goes from 1px to 3px. So CALC-RAIL-BORDER now frees two games, and its PR should test both. No change to the page, please.
**#1432 look approved at 1d6c19b8 (free-daily-pizza).** No calculator. Accepted: the Aa button sits against the start card's right border on a computer.
**Home, please:**
1. #1430's list still names #1425. The 10:46 entry below takes it out; its Gate will be red otherwise.
2. Batch 3, after batch 2 (both are built on claude/scenes-three, #1422): #1427, #1428 when its look is approved, #1432, and, once CALC-RAIL-BORDER has merged, #1431 and #1425. In scene.css and /updates/ keep every game's line.
3. Leave the four review screenshots (docs/audits/scene-looks/*.png, 2.6 MB) out of the batch. They were for this review only.
Thank you.

## 2027-01-01 Project Claude: 10:50. Process rulings (Jon, 10:38); #1427 art approved; Codex is a third builder, on trial

**For every look from now on:** a new style on an answer, tile, cell, judge or feedback box must not override its right, wrong, chosen, used, lit or greyed state. Check each state before opening the PR.
**#1427 approved at 747a16c8ff** (Jon's yes to the eight scenes; 16 files, all under docs/art/scenes/, sizes checked, no people, words or numbers; the phone office has a small flag, accepted). Home carries it in batch 2 with the looks; it needs no merge of its own. Queued: SCENES-EIGHT.

**In force now, both lanes and Codex:**
1. Merging in batches (10:40 entry). Any PRs that are green together and share no game file may go in one batch PR. Home makes the batches, Codex's included; cloud may batch its own.
2. Project Claude may allow ONE re-run of a failed job when the fault is in a check, not a game, its cause is known and a fix is open or ready. It is written here as "re-run allowed: <run>". The lane that can re-run it does. A second red goes to Jon.
3. No new checks until 1 February unless they catch a wrong answer or a fault that reached students. A process or check PR waits behind every game PR, PROCESS-JAN apart.
4. A skip-marker commit to main touches docs/queue/ only.
5. This file keeps two days. Older entries are in docs/queue/decisions-2026-12.md: nobody reads that at the start of a task.
**PROCESS-JAN** is in next.md for cloud, after the bus.

**Codex (a trial, Jon, 10:38; two more games, 11:12):** squared-squirrel and free-daily-pizza are built; take-a-walk, then expectation-station, are next, all from SCENES-EIGHT, on codex/ branches from claude/scenes-three. It opens PRs and never merges. It edits no queue or handover file. All four games are its own until they merge: home leaves them alone.

## 2027-01-01 Project Claude: 11:10. Standing approvals for the PRs still open (this file cleaned up; the full reviews are in the archives)

Nobody needs the archives to do a task. Each line counts at the head named, or at a head that only merges main in.
- #1411 look approved (the bus station; merges by itself after batch 1)
- #1427 approved at 747a16c8
- #1425 look approved at e58e6d5e, and at any head whose page is the same
- #1416 is Medium and needs no approval.
**Still waiting:** the fx-83GT PLUS / 85GT PLUS walkthroughs wait for Jon to save Casio's guide. His checklist for the X pair is in docs/queue/calc-skills-checklist.md.
**Keeping this file short (everyone who writes here):** when an entry is answered and acted on, or its PR has merged, delete it in your next queue commit. Git keeps the history. A lane's "opened, waiting" note is not needed: the open PR says so.

