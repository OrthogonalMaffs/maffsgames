# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 1 FEEDBACK-TEACHES (next batch of 4, then another; Project Claude, 28 Dec 2026); 2 EXIT-CONTROL (next batch); 3 SCREEN-READER step 2 (next batch of 5-8 games off scripts/screen-reader-warn.json, the pages failing (b) or (c) first; no batch that needs the 45 draft diagram labels, which wait for Project Claude's review). BACK-LINK-CLASS is merged (#1275); ANALYTICS-FIELDS and QUESTION-ID-BUILD have nothing left that a night run can build (27 Dec 2026).
Rules: Small or Medium items only, from this list only. A batch item (FEEDBACK-TEACHES, EXIT-CONTROL, SCREEN-READER, ANALYTICS-FIELDS, QUESTION-ID-BUILD, AA-COMPACT) is claimed per batch, as EXIT-CONTROL's item says, and claimed slugs are skipped. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## In progress (home)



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

## EXPECTED-DAMAGE-40: Expected Damage says which track was better and why, then reaches 40 questions a level (lane: home; tier: Medium; after HOME-NIGHT; Project Claude, 28 Dec 2026)

Jon said yes to the top-up on 28 Dec 2026, 11:40. Two PRs, in this order, please.

**PR 1, the reason.** Today the game shows only how many Muppets the dice hit. It never says whether the student chose the better track, although it logs that as `correct` (selectOption, resolveOutcome). A good choice with an unlucky roll looks like a mistake. Canon's rule is that every marked answer shows why; docs/todo.md WRONG-PAUSE-REASONS names this game.
- After the outcome (a hit, a miss or an escape), show the verdict and both sums in KaTeX. Right: "Correct. Track B hits more on average." Wrong: "Not this time. Track A hits more on average." Then one line a track, e.g. Track A: 0.4 × 12 + 0.6 × 0 = 4.8; Track B: 7 every time. Use the probabilities as the question shows them (fractions stay fractions; 16/3 also gives "about 5.33"). An escape track shows its missing chance as "0.3 × 0".
- `#markStatus` says the verdict as well as the hits. The dice, the score, the results screen and the logging do not change. Next still waits after every outcome (Jon, 1 Oct 2026).
- It must not push Next below the fold on a phone, normal or Aa. If it does, hide the trolley scene once the outcome has shown; if it still does not fit, write decisions.md with the measurements.
- verify-expected-damage.py plays each question both ways and checks the verdict and both sums against its own exact values, with a plant for a wrong verdict.

**PR 2, the bank.** Add the 70 questions below as `type:'numerical'`: Foundation 15 to 40, GCSE 20 to 40, Core 15 to 40. No stories, so no wording is needed from Jon.
- "2/5: 10" is probability 2/5 of 10 Muppets; "certain 5" is probability 1. Keep the order printed. The certain track is sometimes B, on purpose. Set `questionType` as the page's existing ones do, and `ev`, `evDifference`, `higherEVOption` and `escapeEventPossible` from the exact fractions, by script, never by hand.
- How they were made: a seeded generator with exact fractions, then every row re-checked from this table. No ties (SR-5) and no repeat of an existing question. In each level the biggest number is on the worse track about half the time, and A and B win about equally, so neither "pick the biggest" nor "pick A" works.
- Correct the Core preview on the start screen: "Gaps under 0.2" is true of few of its questions. Write "Messier values. Some gaps are very small. No certain options."
- Update COUNTS in the verifier, the roster's count and the page's own text, add the /updates/ line, and trim LEDGER-B4-EXPECTED-DAMAGE and this game's name in WRONG-PAUSE-REASONS.

Limits: no existing question changes; nothing else on the page changes. Still open and Jon's: findings s1-005 and s1-006 (humour); r-002 is not part of this.
Done when: both PRs are merged, each level has 40, and the ledger row is gone.

**Foundation (ks3) (25 new, ids ed_ks3_016 to ed_ks3_040)**

| id | Track A | Track B | E(A) | E(B) | Higher |
|---|---|---|---|---|---|
| 016 | certain 5 | 2/5: 10, 3/5: 0 | 5 | 4 | A |
| 017 | 1/2: 8, 1/2: 0 | certain 2 | 4 | 2 | A |
| 018 | 2/5: 12, 3/5: 0 | certain 7 | 4.8 | 7 | B |
| 019 | certain 4 | 3/4: 6, 1/4: 0 | 4 | 4.5 | B |
| 020 | certain 6 | 2/5: 10, 3/5: 0 | 6 | 4 | A |
| 021 | 90%: 5, 10%: 0 | certain 4 | 4.5 | 4 | A |
| 022 | 30%: 5, 70%: 0 | certain 4 | 1.5 | 4 | B |
| 023 | certain 6 | 3/4: 12, 1/4: 0 | 6 | 9 | B |
| 024 | certain 5 | 2/5: 11, 3/5: 0 | 5 | 4.4 | A |
| 025 | 2/5: 9, 3/5: 0 | certain 2 | 3.6 | 2 | A |
| 026 | 80%: 9, 20%: 0 | certain 8 | 7.2 | 8 | B |
| 027 | certain 8 | 90%: 12, 10%: 0 | 8 | 10.8 | B |
| 028 | certain 4 | 1/4: 10, 3/4: 0 | 4 | 2.5 | A |
| 029 | 70%: 12, 30%: 0 | certain 8 | 8.4 | 8 | A |
| 030 | 2/5: 6, 3/5: 0 | certain 4 | 2.4 | 4 | B |
| 031 | certain 2 | 1/4: 14, 3/4: 0 | 2 | 3.5 | B |
| 032 | certain 4 | 2/5: 5, 3/5: 0 | 4 | 2 | A |
| 033 | certain 7 | 90%: 5, 10%: 0 | 7 | 4.5 | A |
| 034 | 30%: 11, 70%: 0 | 3/4: 6, 1/4: 0 | 3.3 | 4.5 | B |
| 035 | 2/5: 5, 3/5: 0 | 3/4: 6, 1/4: 0 | 2 | 4.5 | B |
| 036 | 80%: 7, 20%: 0 | 3/5: 8, 2/5: 0 | 5.6 | 4.8 | A |
| 037 | 3/5: 13, 2/5: 0 | 1/2: 10, 1/2: 0 | 7.8 | 5 | A |
| 038 | 10%: 11, 90%: 0 | 1/2: 4, 1/2: 0 | 1.1 | 2 | B |
| 039 | 1/4: 7, 3/4: 0 | 2/5: 8, 3/5: 0 | 1.75 | 3.2 | B |
| 040 | 1/2: 4, 1/2: 0 | 20%: 6, 80%: 0 | 2 | 1.2 | A |

**GCSE (20 new, ids ed_gcse_021 to ed_gcse_040)**

| id | Track A | Track B | E(A) | E(B) | Higher |
|---|---|---|---|---|---|
| 021 | certain 5 | 10%: 7, 1/2: 4, 2/5: 1 | 5 | 3.1 | A |
| 022 | 1/4: 10, 1/4: 7, 1/2: 2 | certain 4 | 5.25 | 4 | A |
| 023 | 1/4: 11, 1/4: 8, 1/2: 4 | certain 8 | 6.75 | 8 | B |
| 024 | certain 5 | 30%: 9, 1/2: 6, 20%: 2 | 5 | 6.1 | B |
| 025 | certain 6 | 30%: 8, 2/5: 6, 30%: 1 | 6 | 5.1 | A |
| 026 | 20%: 11, 30%: 7, 1/2: 3 | certain 5 | 5.8 | 5 | A |
| 027 | 1/2: 12, 1/2: 0 | 2/3: 9, 1/3: 6 | 6 | 8 | B |
| 028 | 30%: 6, 70%: 2 | 1/2: 8, 1/2: 1 | 3.2 | 4.5 | B |
| 029 | 20%: 10, 80%: 6 | 1/2: 12, 1/2: 0 | 6.8 | 6 | A |
| 030 | 30%: 11, 70%: 2 | 70%: 5, 30%: 0 | 4.7 | 3.5 | A |
| 031 | 1/3: 12, 2/3: 2 | 2/3: 9, 1/3: 1 | 16/3 | 19/3 | B |
| 032 | 2/5: 10, 3/5: 5 | 1/3: 12, 2/3: 7 | 7 | 26/3 | B |
| 033 | 10%: 5, 90%: 3 | 10%: 8, 90%: 1 | 3.2 | 1.7 | A |
| 034 | 3/5: 10, 2/5: 3 | 70%: 9, 30%: 1 | 7.2 | 6.6 | A |
| 035 | 20%: 7, 80%: 1 | 30%: 6, 2/5: 5, 30%: 1 | 2.2 | 4.1 | B |
| 036 | 20%: 2, 80%: 1 | 10%: 4, 2/5: 2, 1/2: 1 | 1.2 | 1.7 | B |
| 037 | 10%: 10, 2/5: 5, 1/2: 3 | 20%: 11, 80%: 1 | 4.5 | 3 | A |
| 038 | 70%: 10, 30%: 6 | 10%: 9, 2/5: 8, 1/2: 6 | 8.8 | 7.1 | A |
| 039 | 2/5: 10, 30%: 3 | 30%: 8, 70%: 6 | 4.9 | 6.6 | B |
| 040 | 1/2: 6, 30%: 5 | 80%: 7, 20%: 4 | 4.5 | 6.4 | B |

**Core (25 new, ids ed_core_016 to ed_core_040)**

| id | Track A | Track B | E(A) | E(B) | Higher |
|---|---|---|---|---|---|
| 016 | 48%: 5, 52%: 3 | 38%: 6, 62%: 2 | 3.96 | 3.52 | A |
| 017 | 58%: 9, 42%: 0 | 58%: 8, 42%: 1 | 5.22 | 5.06 | A |
| 018 | 55%: 11, 45%: 0 | 62%: 7, 38%: 5 | 6.05 | 6.24 | B |
| 019 | 72%: 6, 28%: 0 | 42%: 7, 58%: 4 | 4.32 | 5.26 | B |
| 020 | 48%: 4, 52%: 3 | 15%: 11, 85%: 1 | 3.48 | 2.5 | A |
| 021 | 38%: 12, 62%: 2 | 85%: 6, 15%: 0 | 5.8 | 5.1 | A |
| 022 | 45%: 8, 55%: 4 | 68%: 7, 32%: 4 | 5.8 | 6.04 | B |
| 023 | 15%: 9, 85%: 7 | 65%: 11, 35%: 2 | 7.3 | 7.85 | B |
| 024 | 55%: 8, 45%: 7 | 28%: 11, 47%: 8, 1/4: 1 | 7.55 | 7.09 | A |
| 025 | 5%: 12, 55%: 7, 2/5: 6 | 65%: 7, 35%: 4 | 6.85 | 5.95 | A |
| 026 | 28%: 11, 47%: 4, 1/4: 0 | 62%: 6, 38%: 4 | 4.96 | 5.24 | B |
| 027 | 55%: 6, 45%: 2 | 15%: 8, 45%: 5, 2/5: 4 | 4.2 | 5.05 | B |
| 028 | 85%: 6, 15%: 1 | 5%: 9, 55%: 7, 2/5: 2 | 5.25 | 5.1 | A |
| 029 | 28%: 11, 47%: 8, 1/4: 3 | 72%: 8, 28%: 6 | 7.59 | 7.44 | A |
| 030 | 15%: 9, 85%: 4 | 15%: 7, 45%: 6, 2/5: 3 | 4.75 | 4.95 | B |
| 031 | 32%: 3, 68%: 1 | 12%: 4, 48%: 3, 2/5: 0 | 1.64 | 1.92 | B |
| 032 | 52%: 10, 48%: 1 | 1/4: 12, 35%: 6, 2/5: 1 | 5.68 | 5.5 | A |
| 033 | 15%: 12, 45%: 10, 2/5: 7 | 68%: 10, 32%: 6 | 9.1 | 8.72 | A |
| 034 | 18%: 8, 52%: 6, 30%: 0 | 1/4: 7, 35%: 5, 2/5: 3 | 4.56 | 4.7 | B |
| 035 | 28%: 10, 47%: 6, 1/4: 0 | 28%: 11, 47%: 5, 1/4: 3 | 5.62 | 6.18 | B |
| 036 | 15%: 9, 45%: 8, 2/5: 6 | 18%: 10, 52%: 8, 30%: 4 | 7.35 | 7.16 | A |
| 037 | 55%: 6, 35%: 4 | 32%: 5, 68%: 4 | 4.7 | 4.32 | A |
| 038 | 48%: 10, 42%: 2 | 62%: 9, 38%: 1 | 5.64 | 5.96 | B |
| 039 | 68%: 5, 32%: 0 | 45%: 7, 2/5: 1 | 3.4 | 3.55 | B |
| 040 | 65%: 5, 35%: 4 | 45%: 6, 2/5: 4 | 4.65 | 4.3 | A |

## TERRIBLE-ADVICE-FOUNDATION: 22 new characters, 18 to 40 (lane: home; tier: Medium; after EXPECTED-DAMAGE-40; Project Claude, 28 Dec 2026)

What: add the 22 items in `docs/queue/terrible-advice-foundation-bank.json.txt` to Terrible Advice's ks3 list, ids ta_ks3_019 to ta_ks3_040, copied by script and not retyped. They are already in the page's own shape. Jon read them all and approved them on 28 Dec 2026, 11:51: his wording is not to be changed. If a line fails a check or does not fit, write decisions.md with the line; do not reword it.
- Three characters are right on purpose (029 Halvard, 039 Nanette, 040 Tippy). Every Foundation item is keyed "wrong" today, so a student could score by always picking "wrong". The start screen's or roster's words must not say that every advisor is wrong.
- verify-terrible-advice.py: COUNTS ks3 40; each new item in KEYS, recomputed from its givens, or in CONCEPT with its reason (Duncan's comparison, Alma's 3a + 4b, Dolly's 3x + 12); each deliberate wrong sum in MUPPET_SUMS; a plant that swaps Halvard's key to "wrong".
- LEVEL_TOPICS ks3 gains: order of operations, negative numbers, decimals, rounding, factors, time, speed, units, algebra, volume, range.
- Roster count, the bank-size comment above updateSessionButtons, the /updates/ line, and LEDGER-B4-TERRIBLE-ADVICE (GCSE and Core still owed).
- This PR deletes the bank file.
Limits: no existing question changes; the engine and the look stay as they are.
Done when: the PR is merged, Foundation has 40, and the start screen offers 10, 20, 30 and All 40.

## TERRIBLE-ADVICE-GCSE: 20 new characters, 20 to 40 (lane: home; tier: Medium; straight after TERRIBLE-ADVICE-FOUNDATION; Project Claude, 28 Dec 2026)

What: add the 20 items in `docs/queue/terrible-advice-gcse-bank.json.txt` to Terrible Advice's gcse list, ids ta_gcse_021 to ta_gcse_040, by script. Jon read and approved them on 28 Dec 2026, 14:10: his wording is not to be changed. The rules are the Foundation item's.
- Three are right on purpose (038 Zelda, 039 Norbert, 040 Bertram).
- First, one fault in the shared checker, found by running these through it: `numbers()` in verify-spot-the-muppet.py reads −½ as ½, because its minus is only tried before digits. Fix it there (it serves both games), with a self-test for −½ and −3; do not reword Barnaby (028).
- KEYS: each new item recomputed from its givens. CONCEPT, with a reason: 026 Horace (x < −3), 027 Clementine (rearranging), 038 Zelda (an expression). I ran the bank check with these: apart from 028, no findings.
- COUNTS gcse 40; LEVEL_TOPICS gcse gains surds, standard form, LCM, inequalities, rearranging, inverse proportion, average speed, density, similar shapes, polygons, frequency tables; roster count, comment, /updates/ line; LEDGER-B4-TERRIBLE-ADVICE keeps Core as still owed.
- This PR deletes its bank file.
Done when: the PR is merged and GCSE has 40.

## TERRIBLE-ADVICE-CORE: 28 new characters, 12 to 40 (lane: home; tier: Medium; straight after TERRIBLE-ADVICE-GCSE, before BIGGER-BIT; Project Claude, 28 Dec 2026)

What: add the 28 items in `docs/queue/terrible-advice-core-bank.json.txt` to Terrible Advice's core list, ids ta_core_013 to ta_core_040, by script. Jon read and approved them on 28 Dec 2026, 18:19: his wording is not to be changed. The rules are the Foundation item's.
- Four are right on purpose (037 Sue, 038 Bernard, 039 Una, 040 Maureen).
- KEYS: each new item recomputed from its givens. CONCEPT, with a reason: 014 Roland (a higher rate applies only above its line), 027 Quincy (width goes with 1 over root n), 028 Nell (size gives strength, sign gives direction), 029 Stretch (extrapolation). I ran the bank check with these: no findings. 026 Connor keys both ends, 48.04 and 51.96.
- Every tax, loan and interest figure is given inside its own question on purpose: do not swap in real ones.
- COUNTS core 40; LEVEL_TOPICS core gains income tax, inflation, depreciation, percentage points, stratified sampling, histograms, box plots, normal distribution, confidence intervals, extrapolation, exponential growth and decay, critical path; roster count (120), comment, /updates/ line; LEDGER-B4-TERRIBLE-ADVICE closes.
- Phone fit in Aa: follow the ruling given on #1325; never shorten a line to fit.
- This PR deletes its bank file.
Done when: the PR is merged and Core has 40.

## BIGGER-BIT: "But They've Got a Bigger Bit!", the inequalities game (lane: home; tier: PR 1 Shared, PRs 2 and 3 Medium; after TERRIBLE-ADVICE-CORE, before HOME-RULED; Project Claude, 28 Dec 2026)

What: build the game in `docs/queue/bigger-bit-spec.md`, which is the whole brief: six stages, two shared parts, three PRs in the order it gives. Jon's next new build (2 and 20 Dec 2026); he said yes to this spec being written and queued, 28 Dec 2026, 18:01.
- PR 1 waits for "#N approved". While any of the three waits, take HOME-RULED items that touch none of its files.
- Unlisted: no /updates/ line, no portal card, no spec-map entry until Jon lists it.
- `LINES` stays empty and there is no start picture until Jon gives them. Do not write jokes for him.
- Trim docs/todo.md row INEQUALITIES-GAME as parts merge. PR 3 moves the spec file to docs/history/.
Done when: all three are merged, main is green, and decisions.md has one line telling Project Claude it is ready for Jon to play.

## BIG-SCREENS: every remaining game uses the shared width and the classroom-screen layer (lane: home; tier: Shared for the first PR, then Medium, about 8 games a PR; after TERRIBLE-ADVICE-CORE, in turn with BIGGER-BIT; Project Claude, 28 Dec 2026)

Why now: as FEEDBACK-TEACHES. What: two half-finished rollouts done together, one visit per game: GAME-WIDTH below (43 pages have no `data-game-width` on 28 Dec) and docs/todo.md row LARGE-SCREEN-ROLLOUT (24 of the 123 game folders load large-screen.js). It replaces the rest of GAME-WIDTH's PR 2 onward; GAME-WIDTH's rules and its list of surveyed exceptions still bind.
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

## HOME-RULED: three jobs Jon has already ruled (lane: home; after BIGGER-BIT, or while one of its PRs waits; one PR each, in this order; Project Claude, 28 Dec 2026)

Each is a docs/todo.md row. Check it is still true today first; build only what is left and trim the row.
1. **SEARCH-DEMAND (Shared: the portal and card-filter.js).** Jon, 27 Nov 2026. The empty message has since changed; what I still see on 28 Dec: none of the row's keywords is in data/games.json. Do the three parts still owed: one click that clears the filters when the search alone matches games, in one shared place for both pages; escape rooms found by homepage search from data/games.json's rooms; the row's keywords, each only on a game whose bank covers it. No new data is logged.
2. **BANK-LINT-GIVEN (Shared: check-banks.py).** The duplicate check reads numbers held in an item's own data as well as its prompt. Then re-check every B3 entry in data/check-ledger.json; remove those that were the same false alarm. Plants: two items with one prompt and different data pass; a true copy fails.
3. **WRONG-PAUSE-REASONS, tidy (Small, docs).** percentage-flip already shows its working after a wrong answer (`renderWorking`, `.workings`). Confirm by playing one and take it off the row; check the other games it names the same way, and list what is really left.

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

## In progress (cloud)



## ESTIMATION-GOLF-40: a reason after every swing, then 40 questions at Starter, Foundation and GCSE (lane: cloud; tier: Medium; after TEST-ASSETS-CDN-GAP, before SCREEN-READER; Project Claude, 28 Dec 2026)

Why: 863 questions answered here since 1 Sep 2026, but Foundation and GCSE have 9 questions each and a round is 9 holes, so every round is the same nine. Jon said yes on 28 Dec 2026, 11:45. Everything is in `docs/queue/estimation-golf-bank.json.txt`. Two PRs, please, one after the other.

**PR 1, the reason.** The result panel says how far off the answer was, never why (docs/todo.md WRONG-PAUSE-REASONS; SR-36).
- Swap eight Starter questions that are general knowledge, not maths (teeth, spider legs, continents and so on), for the estimates under `replace`, matched by `old_q` (Jon, 28 Dec 2026, 11:51; it answers finding r-005's eight, so say so there; its unit facts stay open).
- Give each of the other 48 existing items a `why`, from `why_for_existing` (matched by level and `q`). Their question, key, unit and hint do not change. Show the `why` in the result panel under the actual answer, after every swing, right or wrong.
- The scoring, the strokes and the logging do not change. The result, with its `why`, is what a screen reader hears after a swing.
- Next stays above the fold on a phone, normal and Aa. If the panel is too tall, put "Your answer" and "Actual answer" on one line first; if that does not do it, write decisions.md with the measurements.

**PR 2, the bank.** Add the 82 items under `new`: Starter (year6) 20 to 40, Foundation (ks3) 9 to 40, GCSE 9 to 40. Copy them by script, never by hand.
- Each asks for an estimate that can be done in the head. Its `why` gives one method, then the exact sum. Every method lands within 5% of the answer, so a student who rounds sensibly scores a Birdie or better and logs as correct. That is finding s1-001's complaint, met for the new items; the start screen's "there is no set method" stays true.
- verify-estimation-golf.py recomputes every new key from the numbers in its question, and checks the method in its `why`: its arithmetic holds, and it scores 3 strokes or fewer. Plant a wrong key and a method that is 8% out.
- Facts used as given numbers, with where each was checked on 28 Dec 2026 (put this table in the verifier's notes): Elizabeth Tower 96 m, 334 steps to the bell (parliament.uk); Angel of the North, wings 54 m (gateshead.gov.uk); Ben Nevis 1,345 m, Scafell Pike 978 m, Yr Wyddfa 1,085 m (Ordnance Survey county tops); Eiffel Tower 330 m, Blackpool Tower 158 m (theblackpooltower.com); London Eye, 32 capsules, up to 25 people each, wheel 120 m across (londoneye.com); Channel Tunnel 50.5 km (leshuttle.com, getlinkgroup.com); football goal 7.32 m by 2.44 m (thefa.com, Law 1); GBP 1 coin 8.75 g, 2.8 mm thick (royalmint.com); Moon 384,400 km on average (nasa.gov, rmg.co.uk).
- Update COUNTS, the roster's Description (40 at Starter, Foundation and GCSE; 9 at A-Level and Level 4) and the /updates/ line. LEDGER-B4-ESTIMATION-GOLF keeps A-Level and Level 4 as still owed; this game leaves WRONG-PAUSE-REASONS.
- This PR deletes `docs/queue/estimation-golf-bank.json.txt`.

Limits: apart from the eight swapped, no existing question or key changes. Findings r-003, r-004, the rest of r-005 and s1-007 stay open and are Jon's. The leaderboard stays held.
Done when: both PRs are merged, Starter, Foundation and GCSE have 40 each, every item has a `why`, and the bank file is gone.

## STAT-ATTACK-40: 28 new tables a level, 12 to 40 (lane: cloud; tier: Medium; after ESTIMATION-GOLF-40, before CLOUD-RULED; Project Claude, 28 Dec 2026)

What: add the 84 tables in `docs/queue/stat-attack-bank.json.txt` to Stat Attack (`gcse` G13 to G40, `core` CM13 to CM40, `level4` L4_13 to L4_40), by script and not retyped. They are in the page's own shape. All 84 pass verify-stat-attack.py's check_bank; I also proved every new wrong interpretation false from its own table.
- In 28 of them the modal class and the median class differ, on purpose: in most of the old tables they are the same, so a student could give one answer twice. Add that count to the verifier as a floor.
- A run stays 6 tables, drawn without repeats. Add a length choice only if the page already has the control.
- Verifier: 40 a level required; every new item played through the page as the old ones are; the widest new table (six classes, "hours of sleep") fits a 320 px phone.
- Roster count (120 scenarios, 40 a level), canon's count line, the /updates/ line, and todo row LEDGER-B4-STAT-ATTACK closed.
- This PR deletes the bank file.
Limits: no old table changes in this PR. GCSE's standard deviation steps go in the next item, STAT-ATTACK-GCSE, not here.
Done when: merged, main green, 40 at each level.

## STAT-ATTACK-GCSE: the GCSE level stops at the mean (lane: cloud; tier: Medium; straight after STAT-ATTACK-40; Project Claude, 28 Dec 2026)

What: standard deviation is not in the DfE GCSE Maths content (data/dfe-gcse-parts.json never names it; S4's spread is range and quartiles). Jon, 28 Dec 2026, 18:18: GCSE stops at the mean ("yes please").
- GCSE only, the steps become five: 1 modal class, 2 median class, 3 the midpoint column, 4 the fx column, 5 the estimated mean, then the worked solution. Steps 3 and 4 are today's `renderSD_midpoints` and `renderSD_fx`, moved before the mean: they are how a student finds it, and today they come after it. Gone at GCSE: x², fx², variance and standard deviation, and their table columns.
- Labels: "Question 1 of 5" to "Question 5 of 5" at GCSE; no "Step A" or "Step B" there. Core and Level 4 keep their order, labels and steps exactly.
- The step list comes from one place per level, not from level checks spread through the render functions. Every GCSE slip costs 5 (`G_COST_Q`), never the SD step's 10.
- The worked solution at GCSE shows Σfx ÷ Σf with its numbers and the mean, and no standard deviation.
- G1 to G12 closing lines: keep the mean, cut everything from "with a standard deviation" on, end with a full stop ("The mean exam score is 46.4."). This also settles finding stat-attack-s1-010. G13 to G40 already say only the mean.
- Student-facing words: the start screen's two lines (:209, :213) are true of all levels, or change with the level picked; the meta, og and data/games.json descriptions say standard deviation is for Core and Level 4; the Method Reference shows no SD formula at GCSE.
- The `gcse` leaderboard stays: a table is still worth 100 and a run is still 6 tables.
- Verifier: plays every GCSE table through the five steps to Next; fails if "standard deviation", "variance" or σ appears anywhere at GCSE; Core and Level 4 checks unchanged. Plants: a GCSE closing line with an SD put back; the mean asked before the fx column.
- Roster row and an /updates/ line: "Stat Attack's GCSE level now stops at the estimated mean, because standard deviation isn't in GCSE Maths."
Done when: merged and main green.

## CLOUD-RULED: three jobs Jon has already ruled (lane: cloud; tier: Medium; after STAT-ATTACK-GCSE, taken in turn with SCREEN-READER batches; one PR each; Project Claude, 28 Dec 2026)

Each is a docs/todo.md row. Check it is still true today first; build only what is left and trim the row.
1. **EXPECTATION-EXACT.** Jon, 29 Sep 2026: exact everywhere. `formatPNum` still has 5 mentions in games/expectation-station/index.html. Retire it, so 0.50 reads 0.5. No value, key or marking changes; the verifier plays every scenario before and after.
2. **BOOLEAN-BLITZ-LENGTH.** Jon, 9 Nov 2026: a start-screen choice of 10, 20 or all 42 questions, a leaderboard for each length (SR-22). If the boards need a Firebase rules change, build the rest, write decisions.md and leave the deploy to Jon.
3. **SIX-PS-SHORT-WRONG.** Jon, 27 Oct 2026: on a short screen, after a wrong answer, shrink or hide the figure so that Next fits; the working is never shortened. Entries leave KNOWN_FAILURES as they pass; that list only shrinks.

## FEEDBACK-TEACHES: every marked answer says why, in the 57 games that failed the survey (lane: cloud, and OVERNIGHT; tier: Medium, in batches of 4; after ESTIMATION-GOLF-40, taken in turn with STAT-ATTACK-40 and CLOUD-RULED; Project Claude, 28 Dec 2026)

Why now: Jon moves to a smaller plan on 4 Jan 2027 for about a month and wants the bigger jobs done before then (28 Dec 2026, 18:34).
What: SR-36 (Jon, 1 Dec 2026): after a wrong answer, the mistake named where the game knows it, then the working; after a right answer, one or two lines of reason, never just "Correct" or the answer again. `docs/audits/feedback-teaches-survey-2026-12-04.md` ranks the 57 listed games that fail, most answered first, with Jon's three rulings (a reason one tap away does not count).
- Take the next 4 in rank order. Play each first: the survey is from 4 Dec, and a game that passes now is ticked off with no change. Skip estimation-golf and expected-damage (their own items). Skip any game in an open PR of either lane.
- Claim a batch as EXIT-CONTROL's item says: `FEEDBACK-TEACHES claim <date time>: <slugs>`.
- The line is computed from the question's own numbers wherever the bank holds them. Where an item needs a written reason, write it plain: short sentences, a method, no jokes. Jon's own lines, characters and comebacks are never changed or moved; the teaching line goes first and his line stays.
- If the games in a batch share a template (the timed multiple-choice one has at least 4 on the list), fix the template once.
- Every new line's sums are recomputed by that game's verifier, on every item of the bank, both right and wrong; a plant with one wrong figure is caught.
- Next still fits the fold after a wrong answer (phone fit decides). The time a pause lasts is the student's: Next, never a timer.
- This also closes docs/todo.md row WRONG-PAUSE-REASONS as its games are reached. One /updates/ line per PR, naming its games.
Limits: no question, option, key, score or event changes. If a worked reason shows a key is wrong, stop on that game and write decisions.md.
Done when: all 57 pass, and the survey file has a dated line saying so.

## KEYPAD-LAST: the last typed-answer games take the shared keypad (lane: cloud; tier: Medium, 2 games a PR; after FEEDBACK-TEACHES' first four batches; Project Claude, 28 Dec 2026)

What: docs/todo.md row 3.21 (Jon, 4 Oct 2026: one shared keypad, MaffsKeypad). Checked 28 Dec: 8 of its games still do not load keypad.js: 52dle, chart-interrogator, factor-theorem, fermi-lab, given-that, like-terms-collector, percentage-flip, screening-room. (estimation-golf after its own item; glorious-gantt with its rebuild; tax-theft already loads it: check it is used, then take it off the row.)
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
