# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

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


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)

## EXPR-KEYS: the algebra keys under MaffsExpr's box on every device, not only touch (lane: either; tier: Shared; before The Bracket Factor is listed, ahead of MAFFSEXPR-V2)

What: Jon, 18 Dec 2026, 19:51, playing The Bracket Factor round 4 on a laptop: "how is the student supposed to know that you press shift 6 to get a power?" On a non-touch screen schools/assets/expr-input.js shows no keys, so a power needs the hidden ^ (Shift+6). A class fix in the shared component.
Change (expr-input.js only, plus its test and canon):
1. A short key row under the box on every device: x (the game's variable), x², (, ). A key inserts at the cursor and keeps focus in the box; x² inserts "x²" (the parser already reads ², line 92). On touch screens the existing MaffsKeypad keys stay as they are (no second row there).
2. A hint line under the box, shown only when the question's target has a power of 2 or more: "For x squared, press x² or type x^2." (the variable's letter in place of x).
3. "x2" stays unaccepted (not standard notation); no other parser change.
Done when: scripts/test-expr-input.py covers the keys (insert at cursor, focus kept, x² parses as x^2) and the hint's show and hide; the row fits a phone at 375 px and the large-screen layer; The Bracket Factor's checks pass; canon's MaffsExpr entry says the keys show everywhere.
Limits: MaffsExpr's grammar and marking unchanged; no page changes beyond what the component draws.

## BRACKET-JUDGES: the three judges speak in The Bracket Factor (lane: either; tier: Small; before listing)

What: Jon approved the judges and their lines, 18 Dec 2026, 19:55. Today the three cards say "JUDGE" and nobody speaks.
Change (games/bracket-factor only):
1. The cards read BRENDA, DAVE and CALC.
2. After each answer one judge speaks: their card lights (as now, on a right answer) and their line appears in a small speech bubble under the panel, in place of the plain "Correct" or "Not quite" line; the worked line and the question stay where they are. Picked at random among that judge's lines for the case, never the same line twice in a row. On a wrong answer the bubble comes from the judge whose card stays dark.
3. Lines, verbatim (Jon's approval):
   Right: Brenda "I'm not crying. You're crying." / "Your nan would be so proud." Dave "That's a yes from me." / "Smashed it, mate." CALC "BEEP. CORRECT." / "THIS UNIT APPROVES."
   Wrong: Brenda "Oh love. Nearly." Dave "It's a no. For now." CALC "DOES NOT COMPUTE."
4. The results screen gives the round's verdict: all right "THREE YESES. You're going to the live shows!"; most right (more than half) "Two yeses. You're through to the next round."; otherwise "The judges have spoken: have another go. The public loves a comeback."
5. The bubble is in the page's live region, so a screen reader reads it with the marking.
Done when: the lines appear exactly as above, the bubble fits a phone at 375 px in Aa without pushing Next below the fold (phone-fit passes), the verifier checks every line is one of these, verbatim.
Limits: no change to questions, marking, rounds or the start screen.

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

## CALC-ELEVEN: complex-converter's calculator (lane: cloud; tier: Small; waits on Jon's answer in decisions.md)

What: ten of the eleven games are tagged and merged (#1132, 17 Dec 2026). Left: complex-converter, which has its own penalised "Calculator (-25 pts)" hint. Decisions.md (17 Dec) holds the question; recommended: remove the hint and tag it scientific. Do nothing until Jon or Project Claude answers there.

## PERCENTAGE-FLIP-ART: Percentage Flip's cover shows two cards, not one sheet (lane: cloud; tier: Small)

What: redraw the cover so the two front cards are clearly two cards (an edge, a gap or an offset), in the new look's colours. Artwork only; the game is unchanged (docs/todo.md row PERCENTAGE-FLIP-ART). Unblocked 18 Dec 2026, 14:07: Jon approved the new picture (four separate cards on the table, filled a quarter, a half, three-quarters and full). It is on branch art/percentage-flip, sized: docs/art/covers/percentage-flip.webp (1200x630) and -600.webp, source at docs/art/percentage-flip/cover-source.png. Take those three files from the branch's head only (earlier commits on it hold a rejected picture), regenerate anything derived from the cover the way other covers are, and close the todo row.

## AA-PHONE-FOLD-ADOPT: the 30 games failing Aa on a phone adopt fold.css's Aa phone component (lane: cloud; tier: Medium)

What: canon §7.6.1 and docs/history/contracts/2026-12-10-aa-phone-fold.md: fold.css has an opt-in component (`maffs-fb-pic`, `maffs-spare` in `maffs-fb-open`, `maffs-fb-more`) that folds feedback away in Aa on a phone; It's Just Base 60, Bruv is its first adopter and the pattern. Adopt it in the 30 games on scripts/phone-fit-state.json known-failures "aa", Year 6, KS3 and GCSE games first (think-of-a-number, negative-number-line, better-value, terrible-advice, spot-the-muppet, wrong-on-the-internet, maths-court, equation-builder, word-problem-decoder, circle-theorem-spotter, quadratic-factoriser, probability-paradox, ...), 3-5 games a PR, one game a commit.
Each game: add the classes to its own feedback picture, spare options and secondary working; never hide the reason line or the answer; remove the game's Aa known-failure entries that now pass (lists only shrink); where an entry still fails, keep it with its new, lower figure from CI and say why in the PR.
Clash rule: a game still on NOT_YET in scripts/check-theme.py gets this in the same PR as its new look (NEW-LOOK-REST), not separately. fold.css itself is shared: if a game needs a change to it, write decisions.md and skip that game.
Done when: the "aa" known-failures list is empty or each remaining entry is explained in decisions.md.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## ANSWER-AUDIT-WIDEN: the answer audit on the remaining listed games (lane: home; tier: Medium)

What: Jon ruled (14 Dec 2026): run the 29 Nov answer audit (docs/audits/answer-audit-2026-11-29.md, its method and scripts) on the remaining listed games with banks, a few games a PR. Any disagreement or unclear answer goes in decisions.md for Project Claude first; nothing in a bank changes in these PRs.

## API-AUDITS: four more audits on the API credit, after ANSWER-AUDIT-WIDEN (lane: home; tier: Medium, one PR each)

What: Jon, 17 Dec 2026, 16:40: "do them all if we have the credits we might as well use them please". The Console shows $98.84 of API credit, auto-reload off, a new $100 on 4 Jan 2027. Run on the same machinery as scripts/audit-answers.py (its key handling, its raw-results folder under data/audit/, its report under docs/audits/), Sonnet first and Opus only on what Sonnet flags, through the Batch API where the script can (half price). One shared cap for ANSWER-AUDIT-WIDEN, these four and API-AUDITS-2: $90 in total (raised from $60, Jon, 18 Dec 2026); print the estimate before each run and stop and report in decisions.md if the next run would pass the cap. Every audit is report-only: findings go in its docs/audits/ report and a summary in decisions.md for Project Claude; nothing in a bank, a page or the spec map changes in these PRs. A finding is a lead, not a verdict. Order:
1. FEEDBACK-AUDIT: for every listed game with a bank, check that each item's worked working, named-slip lines and Why text agree with the marked answer and with each other (a right answer beside a wrong explanation is the fault sought). Same game list and field map as the answer audit.
2. READING-AUDIT: for the Essentials and resit-strand games and the Year 6 games, every question and feedback line: flag sentences above roughly a Year 6 reading age, rare words, and long setups that hide the maths; suggest a shorter wording for each (Jon approves wording; nothing is changed).
3. SPEC-CLAIM-AUDIT: for each listed game, compare the specification points the site claims for it (the spec map and the game's own page) with its questions, and list over-claims (a point claimed with no question that tests it) and clear omissions.
4. DIAGRAM-LABEL-AUDIT: every drawn diagram (SVG) in listed games: does it have an accessible label, and does the label say what the picture shows? Static pages read directly; generated diagrams sampled from the bank or generator.
Done when: each audit has its report and decisions.md summary, the total spend is recorded in each report, and the cap held.
Limits: the key never printed, logged or committed; no new data collection (the audits read the repo only); no paid run beyond the cap without Jon.

## EMAIL-ANSWERS-SPLIT: the daily email's "Questions answered" matches the Dashboard (lane: either; tier: Small)

What: Jon, 18 Dec 2026, 11:42-11:43. The daily email (docs/apps-script-endpoint.js, the OVERVIEW block, "Questions answered: " + answers.length, about line 421) counts every question_answered row, escape-room tries and Trig Wars shots included; the Dashboard's Daily Activity counts only question and puzzle games (rptCountsAnswers, line 165). Jon saw the two disagree on an escape-room-heavy day.
Change: in the email, "Questions answered" counts only rows whose kind passes rptCountsAnswers (the same rptKind lookup the Dashboard uses; no slug list), and two new lines follow it: "Escape-room attempts: N" (kind room) and, only when non-zero, "Trig Wars shots: N" (kind shot, by kind, not by slug). Nothing else in the email or the Dashboard changes.
Done when: on the same day's rows, the email's "Questions answered" equals the Dashboard's Daily Activity figure for that date; a test or the script's own self-check (whichever the file already uses) covers the three counts; the PR says that Jon must redeploy the Apps Script for it to take effect (he already owes a redeploy for the answer counts, so one redeploy covers both).
Limits: no new data collected; no change to doPost or the sheet's columns.

## VOICE-FILES: Lend Me a Fiver? speaks from recorded audio files, not the device voice (lane: home; tier: Shared; after GAME-WIDTH PR 1)

What: Jon, 18 Dec 2026, 13:59-14:47: the device voice is "awful, no passion at all"; he chose Google Cloud Text-to-Speech, Gemini-TTS, after hearing it. Set up by Jon the same day: Google Cloud project `maffsgames` (billing linked, a GBP 5 alert-only budget "MaffsGames Voice"), Cloud Text-to-Speech API enabled, an API key restricted to that API only, stored at ~/.config/maffs/google-tts-key (mode 600, outside the repo). Cost: Lend Me a Fiver? has 452 distinct spoken strings (about 10,800 characters) plus the 22 Rekencorn lines; at Google's published rate this is well under GBP 1.
Voice (Jon's choices): model Gemini 3.1 Flash TTS (the console's name; use the API's matching model id, and say in the PR which id), language en-GB, the mood given as the style prompt. Two voices (Jon, 18 Dec 14:52): the teacher (questions, feedback, "Well done!") is Pulcherrima; the Rekencorn (every LINES line) is Umbriel, and each Rekencorn mood below ends with Jon's words " He is from Devon in England, give him a slight accent please". The Rekencorn is a he: change the page's comments that call the Rekencorn she. Moods:
- questions, feedback ("That's 3."), "Well done!": "A warm, friendly, patient teacher reading a maths question clearly to a four-year-old" (Jon, 14:47).
- Rekencorn praise lines: "An excited unicorn, upon receiving a correct answer in a quiz" (Jon, 14:31).
- Rekencorn soft lines: "A kind, gentle unicorn encouraging a four-year-old who has just got an answer wrong" (Jon approved after hearing it, 18 Dec 14:50).
- Rekencorn encourage lines: "A cheerful unicorn getting a four-year-old ready for the next question" (draft; Jon to confirm).
Build:
1. tools/voice/generate.py: reads every distinct string the game can speak (bank say and fb, "Well done!", LINES) with its mood, calls the API with the key read only from that file (never printed, logged or committed; refused unless mode 600 and outside the repo, as scripts/audit-answers.py does), writes one compressed audio file per string (Opus or MP3 at speech quality) under games/lend-me-a-fiver/voice/, and a manifest voice/index.json mapping each exact string and mood to its file. --dry-run first: prints the count, characters and estimated cost; Jon sees it before the paid run. Re-running regenerates only strings whose text, mood, voice or model changed (the manifest records them). Keep the files small; report the total size.
2. MaffsSpeak (schools/assets/speak.js) gains an optional audio path: MaffsSpeak.init({manifest: url}); say(text, opts) plays the manifest's file for that text and mood when there is one, else the device voice exactly as now (sums-in-disguise and some-thingies unchanged: they pass no manifest). Queue and hush apply to audio as to speech. With audio available, the start screen's no-voice note and large-text fallback do not show; with neither audio nor a voice, they do, as now.
3. The game passes its manifest and the mood per call. A missing or failed file falls back to the device voice for that line, silently.
4. verify-lend-me-a-fiver: every string the bank and LINES can speak has a manifest entry and an existing file; the manifest's text matches exactly; no orphan files.
Done when: Jon has played Reception and heard the voice on his PC and his phone; the checks pass; the dry run's figures and the real run's spend are in the PR.
Limits: nothing is sent from a player's device (files are static, served with the page); no new data collected; the key never leaves Jon's PC; no change to the wording of any line or question. Stop if the API refuses the key or the model id, or the dry run's estimate exceeds GBP 3.

## FEEDBACK-FIXES-1: four wrong explanations found by the feedback audit (lane: cloud; tier: Small; correctness, ahead of other Small work)

What: the feedback audit (#1159, docs/audits/feedback-audit-2026-12-18-fb1.md) found four explanations that teach something false; Project Claude checked each against the page (decisions.md, 18 Dec). Wording below is Project Claude's, plain explanation text (not Jon's jokes); change only these lines.
1. fermi-lab, core item 0 (getting ready for school), answerNote: replace "An estimate is a whole number, never a decimal." with "The 45 minutes is only a guess, so round to a sensible size: about 110 hours."
2. fermi-lab, gcse item 9 (M25): the area must follow the hint (a circle about 60 km across). Make the note "A circle 60 km across has radius 30 km, so its area is about π × 30² ≈ 2,800 km². 1,000,000 m² ÷ 7,000 m² ≈ 143 pitches per km², and 2,800 × 143 ≈ 400,000 pitches." and the marked answer 400,000 (keep the game's own estimate tolerance as it is for this item). If a verifier pins 357,000, update it.
3. screening-room: the shared prompt (index.html:892) "what percentage are real?" becomes "what percentage really have the condition?" with each scenario's condition word where the bank has one (spam item: "what percentage really are spam?"); a class fix in the one prompt line, not per item. Check every scenario reads the right way round.
4. wrong-on-the-internet ks3 index 3: "The rule \"two negatives make a positive\" applies to multiplication only." becomes "The rule \"two negatives make a positive\" is for multiplying and dividing, not adding."
Done when: the four lines read as above, each game's verifier passes, a /updates/ line ("Corrected four explanations in Fermi Lab, Screening Room and Wrong on the Internet.").
Limits: no other wording; no change to marking except item 2's answer.

## API-AUDITS-2: what the first audits could not reach (lane: home; tier: Medium, one PR each; after API-AUDITS)

What: Jon, 18 Dec 2026, 16:45-16:50 ("every tool given to those struggling students to succeed without dumbing down the maths"). Same machinery, rules and shared $90 cap as API-AUDITS; report-only; findings to decisions.md for Project Claude. First fix the two audit-script faults found on 18 Dec (decisions.md: send every accepted answer; never strip plain text as HTML).
1. GENERATOR-AUDIT: the ~30 games whose questions are generated in the page (no bank). Run each generator (node, its own seed handling) to capture about 100 questions per game with answer, options and working, and send them through the answer audit and the feedback audit. Say per game how the sample was drawn.
2. DRAWING-AUDIT: the questions skipped for drawings (137 so far, plus the generators' drawings): render each question's picture with the page's own drawing code, headless, and send image and text: does the picture match the question's numbers, are labels on the right parts, is it drawn to the stated sizes where the page claims to be.
3. DISTRACTOR-AUDIT: for every multiple-choice item, is any option marked wrong also correct, or correct on a reasonable reading? (The answer audit checks the marked answer only.)
4. DIAGRAM-LABELS-DRAFT: for each diagram the DIAGRAM-LABEL-AUDIT finds unlabelled or wrongly labelled, draft the accessible label (what the picture shows, in plain words, never the answer); drafts go in the report for review, not into pages.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Shared for the check, Small batches for fixes)

What: Jon, 18 Dec 2026, 16:50. Visually impaired students use their own screen readers (VoiceOver, TalkBack, NVDA, JAWS); the site must work with them, not add its own voice. On 18 Dec only 45 of 121 game pages had an aria-live region, so on the rest a screen-reader user hears nothing when an answer is marked.
1. A new check, scripts/check-screen-reader.py (in CI, with a warn-list of pages not yet fixed that only shrinks): each game page has (a) a polite live region that receives the marking feedback ("Correct", "Not quite" and the reason), (b) an accessible name on every button and input, (c) every answer control reachable and usable by keyboard (a real button or input, or role plus tabindex plus Enter/Space handling), (d) KaTeX left on its default output, so MathML is present (no output:'html'). Selftest plants for each.
2. Fix in batches of 5-8 games a Small PR, easiest first, removing each from the warn list. Where games share the shape, fix the shared asset once.
3. canon §7.6 gains the rule with this date.
Limits: no spoken audio added for this; no visual change except focus outlines where missing; the maths is never simplified.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
