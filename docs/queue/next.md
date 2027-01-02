# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 1 FEEDBACK-TEACHES (next batch of 8, one PR; Project Claude, 29 Dec 2026); 2 EXIT-CONTROL (next batch); 3 SCREEN-READER step 2 (next batch of 5-8 games off scripts/screen-reader-warn.json, the pages failing (b) or (c) first; no batch that needs the 45 draft diagram labels, which wait for Project Claude's review). BACK-LINK-CLASS is merged (#1275); ANALYTICS-FIELDS and QUESTION-ID-BUILD have nothing left that a night run can build (27 Dec 2026).
First (Jon, 29 Dec 2026): if a cloud session is already working, the run stops at once; the test is in the scheduled task. BIG-FIRST (decisions.md, 29 Dec) binds the run: no small PR merges while a big one is open. Rules: Small or Medium items only, from this list only. A batch item (FEEDBACK-TEACHES, EXIT-CONTROL, SCREEN-READER, ANALYTICS-FIELDS, QUESTION-ID-BUILD, AA-COMPACT) is claimed per batch, as EXIT-CONTROL's item says, and claimed slugs are skipped. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## In progress (home)

## CALC-SKILLS-2: Calculator Skills for the fx-83GT PLUS / 85GT PLUS and the fx-83GT X / 85GT X (lane: home; tier: Medium, one PR a pair; after TYPE-READY, before more driver gaps; Project Claude, 31 Dec 2026)

Why: a big build Jon asked for (20 Dec 2026) and phase 2 of docs/todo.md's CALC-SKILLS row. /calculator-skills/ is live but unlisted, and has only the CW pair, whose calculator is at college until term starts. Jon has the fx-85GT PLUS at home and has bought an fx-85GT X, so these are the ones he can check now.
What: PR 1 the PLUS pair, PR 2 the X pair. Each gets its own entry in MODELS (schools/assets/calc-skills-data.js), its own drawn key layout in calc-sim.js (make LAYOUT per model, one simulator, never a second copy), and the same six walkthroughs as the CW: set-up check, clearing a previous user's settings, a table for f(x), f(x) with g(x), a list, a frequency table. If a model has no such feature, leave that walkthrough out and say so in the PR; never invent keys. The practice questions are shared, not copied.
Correctness: every press and screen follows Casio's official UK guide for that model, named in `source`, with a link to Casio's own page. If the guide cannot be reached, stop and write decisions.md; do not write key presses from memory. `verified:false` until Jon has pressed every key.
For Jon, with each PR: a short plain checklist, one line per press and what the screen should show, that he can tick off at the calculator.
Limits: unlisted; no Casio logo, photo or casing; no fx-991 models; the CW walkthroughs unchanged.
Done when: both are merged, the checklists are in docs/queue/decisions.md, and the todo row says what is left (Jon's checks, then listing).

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

## BIG-SCREENS: every remaining game uses the shared width and the classroom-screen layer (lane: home; tier: Shared for the first PR, then Medium, about 8 games a PR; after TERRIBLE-ADVICE-CORE, in turn with BIGGER-BIT; Project Claude, 28 Dec 2026)

Priority: as FEEDBACK-TEACHES. What: two half-finished rollouts done together, one visit per game: GAME-WIDTH below (43 pages have no `data-game-width` on 28 Dec) and docs/todo.md row LARGE-SCREEN-ROLLOUT (24 of the 123 game folders load large-screen.js). It replaces the rest of GAME-WIDTH's PR 2 onward; GAME-WIDTH's rules and its list of surveyed exceptions still bind.
- First PR: the list. For each game: width yes or no, layer yes or no, and why not (pointer-placed pages stay held under LARGE-SCREEN-POINTER; retired, withdrawn and forwarding pages are out). Order by answers since September, most played first.
- **Codex has the next four (Jon, 2 Jan, 15:57): take-a-walk, who-ate-all-the-pies, possibly-maybe, then expectation-station**, on branch codex/big-screens-four from codex/scenes-batch-2 at cacb2d55, one commit a game, one PR (Medium; home merges on green once #1473 is in). At 2553x1270 each is a small card in a large field. The zoom layer only, each game keeping its own width, as as-you-can-see and y-so-steep do. Each leaves NOT_YET for MIGRATED, with a ROUTES entry where the driver needs one, then measure-large-screen.py and apply-large-screen.py. One game measured at a time (Jon's PC is short of memory). expectation-station's driver has never finished a session: it needs a route first, and comes out of the batch after two tries. `ci-groups.py --check` stays at 250 groups or fewer (a warning from 241 is expected; 256 is GitHub's cap). Home and cloud leave these four pages and check-large-screen.py's lists alone until it merges.
- Then batches. Skip a game named in an open FEEDBACK-TEACHES claim or PR; come back to it after that merges, so it is measured once.
- Ruling on the row's open point: a measurement is current only for the layout it measured. A PR that changes a page's layout re-measures that page in the same PR.
- Both needs measured (normal and Aa), every stage that starts, by measure-large-screen.py; never typed by hand.
Limits: no game's questions, marking or behaviour. A page that breaks at the wider width in a way its own CSS cannot absorb stays as it is and is listed.
Done when: check-large-screen.py's NOT_YET holds only listed exceptions.

## GAME-WIDTH: the width rules that BIG-SCREENS still works to (not an item to take)

One column rule in schools/assets/theme.css decides a game's width; a page's own width override goes. Reading text stays near 70ch; answer buttons and grids may use the full column. No questions, marking, logging or behaviour change. data/large-screen.json is written by scripts/measure-large-screen.py, never by hand. A page that breaks at the wider width in a way its own CSS cannot absorb stays as it is and is listed.

Left on their own width so far (surveyed exceptions, 24 Dec 2026): Given That (its tree-diagram labels are SVG text that scales with the column, `.tree-branch-label` 12px; its short-laptop `#gameScreen` is 1200px, wider than the shared 1100px. Project Claude: no page-level override of the token; when its turn comes the labels stay at 11px or more on the shared column, measured by verify-given-that.py at 1366x768 and 1280x720, normal and Aa). core-maths-paper1 joined the column in #1281 (after the measure fix, #1276) and core-maths-paper2c is in #1284 (its unsteady card was its own `.screen` shrinking to the question; fixed on the page). Still on their own width: seven-bridges (todo GAME-WIDTH-SEVEN-BRIDGES), take-a-walk (todo GAME-WIDTH-TAKE-A-WALK), curling-friction (no theme.css), and as-you-can-see, possibly-maybe and who-ate-all-the-pies (their charts cap at 340px by reading the container).

## CHECK-DIET: the checks cost what they are worth (lane: cloud, Gate files; tier: Shared; next, before the next FEEDBACK-TEACHES batch; two PRs; replaces CHECK-ROOM-2; Project Claude, 2 Jan 2027)

Why: Jon, 2 Jan, 16:00: "audit and see which ones don't add value, lets cut this list in half if we can (more if possible)". Measured 2 Jan, from ci-timings.json, a week of runs, and every failed run since 21 December (139):
- A one-game PR starts about 99 jobs at the median; #1466 (Angle Ace) started 153, 467 machine minutes. Of the 281 minutes its content lines cost, 262 are check-large-screen.py and check-answer-lock.py playing every other game. phone-fit already plays only the changed games; these never learned to. Tier 3 plays every game on every PR too (41 minutes).
- check-large-screen.py is 232 of the 593 content minutes, 669 units. Its 15 failed runs since 21 December: about half were the instant `--static` list check; the whole-session units found two Next buttons 11 and 14 px low. measure-large-screen.py already plays those sessions when a page joins or changes.
- In the 52 other scripts that record units (313 minutes): 132 are plants and self-tests, 116 are the same screens replayed at more sizes, and 64 are play and maths.

**PR 1: test what changed.**
1. check-large-screen.py, check-answer-lock.py and check-site.py's tier 3 take the changed games on a PR and on a push to main, by phone-fit-full's own rule and code (ci-deps.py's is_shared and phone_fit_games): a game's own files, its bank, its verifier or its own entry in data/large-screen.json select that game; a shared file selects the games that load it; the check itself, or a shared file every game loads, selects all. The nightly still plays every game.
2. check-large-screen.py's browser units become: one per game in Chromium, normal and Aa, at 2560x1310 (start screen, first question, Next after a wrong answer, the zoom it expects); Firefox and WebKit only for the games on POINTER_VERIFIED. The session units and the other sizes go. `--static` stays as it is, every game, every PR.

**PR 2: prove a test when the test changes.**
3. Plants and self-tests run when that script, or a module it imports, changes; not when a game does, and not nightly. One shared switch in bank_common.py or ci-groups.py, not an edit to each script's logic. A new script's plants run in the PR that adds it.
4. Screen-size replays in a verifier keep two sizes, 360x640 and 1366x768, normal and Aa, unless the page has its own layout rule at another size, which keeps that size. phone-fit measures the rest.
5. A change to docs/rules/game-roster.md selects the games whose rows changed and the checks that read the whole roster, not every verifier.

**Never cut:** recomputing a question's maths, answer keys, marking, leaderboards, privacy, personal details, publish scope, content safety. Each such unit that runs today still runs when its game, bank or verifier changes, and nightly. List in the PR every unit retired, by script, with its minutes.
Proof, in each PR: planted changes to one game, one shared asset, one bank and the roster select what they should and nothing that should not be missed; then real figures before and after for #1466's file list and for everything selected. Aim: a one-game PR at 30 jobs or fewer; the full content set at 250 machine minutes or fewer and 110 groups or fewer.
Limit, accepted: a fault in a game the PR did not touch is found by the nightly, not by the PR. Of seven game failures this check named since 21 December, five were in games the PR touched and two were not.

## BIGGER-BIT-LIST, then POSSIBLY-MAYBE-LIST: two games go on the site (lane: home; tier: Shared, one PR each; Project Claude, 2 Jan 2027)

Jon played both and said yes, 2 Jan, 17:05: "Bigger bit is also much better, I'm happy for that to be listed also. Please list both."

What, for each: the same files as RTFQ-LIST (#1385, ab5ac34d8), so nothing is missed: portal card with the New badge, sitemap, leaderboard hub (every stage board, out of NOT_ON_HUB), spec map, the roster row moved out of Unlisted with "Look signed off by Jon, 2027-01-02." and the counts, the scripts' unlisted lists, the todo row, and an /updates/ line dated the UK date of the merge. If /essentials/ has a topic section it belongs in, a card there too (Bigger Bit's stages 1 to 4 are Foundation; 5 and 6 are Higher, and the card says so). No change to questions, lines, scores or events.

1. **BIGGER-BIT-LIST: now, before ICE-CREAM-LOOK.** GCSE, Algebra. Cover: the one it shows (docs/art/covers/bigger-bit.webp). Card line: "Someone got the bigger slice. Prove it." Spec map: inequalities only, the rows its six stages truly practise, named in the PR for Project Claude to check. Calculator: whatever the page declares; if it declares none, the row stays untagged.
2. **POSSIBLY-MAYBE-LIST: waits for two things.** Codex's large-screen PR (codex/big-screens-four) merged, because Jon said it "needs to be bigger"; and its cover, which does not exist yet (every listed game has one; the prompt is with Jon). KS3 and GCSE, Statistics, no calculator. The cover also becomes its start picture, as Bigger Bit's did. Card line: "Pythagoras the hamster is 142% sure he's good at this." Spec map: probability only, rows named in the PR.

## HOME ORDER (Project Claude, 2 Jan 2027, 15:50)

1. GREEK-LINES. 2. BIGGER-BIT-LIST. 3. ICE-CREAM-LOOK. 4. POSSIBLY-MAYBE-LIST once its two waits are over. 5. BIG-SCREENS after Codex's four. CALC-SKILLS-2 has only the PLUS pair left, which waits for Casio's guide from Jon.
An ID named in an entry and not listed in this file (TYPE-READY, SETTINGS-FIVE, SCENES-THREE, BUS-REPLAY and so on) is finished; its text is in this file's history at 9b63429f.

## CLOUD ORDER (Project Claude, 2 Jan 2027, 15:50)

CHECK-DIET, then FEEDBACK-TEACHES batches, NUMBER-TOPUPS, EXIT-CONTROL, SCREEN-READER.

## In progress (cloud)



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

## ICE-CREAM-LOOK: I Dropped My Ice Cream is played in the parlour (lane: home, by exception; tier: Medium; after GREEK-LINES; one PR; Project Claude, 31 Dec 2026)

Jon approved the mock-up, 31 Dec, 19:14: the rules of BUS-REPLAY item 12 hold (real controls and headings kept, Aa plain, contrast 4.5 to 1, no movement under reduced motion, site bar, top bar and Next do not move, CSS and inline SVG in the page only, start and results screens carry it too). Mock-up: branch art/four-settings-mockup, docs/art/mockups/four-settings.png and .html (?k=2).
- A striped awning under the top bar, pale parlour stripes, a counter along the bottom; the question, diagram, formulas, answer box and feedback are on one chalkboard in a wooden frame, the formulas set out like a menu in KaTeX.
- Every diagram redrawn in chalk colours from the same values and to the same true ratios. A cone that is an ice cream has its scoop and wafer; a pipe, tin or lampshade does not. Labels stay clear of the lines.
Limits: no question, value, answer or wording changes; Jon's picture and lines kept. Which formulas show at which stage is unchanged.
Done when: merged, and Project Claude has played every stage at both levels.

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
