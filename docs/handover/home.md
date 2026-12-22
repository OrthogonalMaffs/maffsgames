# Handover: home lane

**Queue (cross-lane facts; never archived)**

- Read docs/queue/next.md and decisions.md at the start of every task (LANE-FLOW trial, 14 Dec 2026).

- PHONE-SCROLL (Small; Project Claude, 10 Nov 05:55, Amendments 1-3): merged as a594c8f (#721) under Jon's one-off ruling of 10 Nov 07:05; main run 42772678182 GREEN (89/89 jobs; phone-fit-full 42772678203 green). Entry below.

- DOCS-BUNDLE (Docs; Project Claude, 9 Nov 19:10, Amendments 1-2): merged as 10d3167.

- WHOSE-SIDE: the cloud lane owns the game until stage 5; timer-policy.md's line is `docs/todo.md` row WHOSE-SIDE-TIMER-LINE. DONE lines moved to docs/history/handover-home-archive.md, 8 Nov.

- One lane at a time: AGENTS.md, Lane ownership (rule e, BACKLOG-ONE).

- DONE queue: docs/history/handover-home-archive.md

- how-many-parts: `docs/todo.md` row HOW-MANY-PARTS-FRACTION (§3)

- Cloud owns Gate files and docs/handover/cloud.md; home does not edit them. GATE-FIX #634 merged as 16c40530; incorporated here by merge dd370c69. GATE-RESUME #630–#632 and root-image removal #633 are merged.

## 2026-12-22 (home): UPDATES-DATE: an /updates/ line carries its merge's UK date

AGENTS.md has the rule (150 bytes; check-context-size passes); reason and the no-check decision in canon §12 UPDATES-DATE (the merge day is in the future when checks run and CI's shallow checkout has no reliable first-commit date, so a check could only guess). check-updates-months already rejects a line outside its month.

## 2026-12-22 (home): BRACKET-LIST: The Bracket Factor is listed (Resit Fluency Strand #103)

#1203's cover merged first (2d95ecb). The roster row moved from Unlisted to the Resit Fluency Strand ("Look signed off by Jon, 2026-12-20. Listed 20 Dec 2026 (contract BRACKET-LIST)", description updated for the typed MaffsExpr answers and the judges' introduction); portal card (GCSE, Algebra, New badge 2026-12-20, hero count 113), start picture (the cover, written by apply-start-art.py), sitemap, spec map (A4), leaderboard hub (rounds 1-5; round 6 still has no board), audit-register and check-theme notes, and the /updates/ line dated the merge's UK day. test-ticker-links and check-leaderboard-coverage's selftest used The Bracket Factor as their "unlisted game": they now use hc-factor and possibly-maybe. games/hc-factor/ stays a noindex forwarding page. NO /essentials/ card yet: that page's filter reads the roster's Calculator field, which is untagged for this game (a tag adds a badge to the game, in its own PR); Project Claude to rule on the tag, then the card (markup ready: data-topic algebra, spec A4, One level, after Like Terms Collector, plus the check-resit-page SUITE entry).

## 2026-12-22 (home): VOICE-INSTRUCTION: Lend Me a Fiver's instruction line is recorded

"Push the beads, then press the tick." is now a teacher-mood recording (914383f1fef284e3.mp3, one line, under a penny, Jon signed in and out of Google for it); tools/voice/generate.py's strings() includes it and voice/index.json names it. verify-lend-me-a-fiver.py's exemption comment is gone and its timing test now releases two recordings and leaves the instruction playing. No wording changed. Jon is signed out (credentials revoked).

## 2026-12-22 (home): WELLINGTON-ROOM, Don't Melt the Wellington merges UNLISTED (branch claude/wellington-room)

- Contract saved at docs/handover/contracts/2026-12-21-wellington-room.md. New room escape-rooms/dont-melt-the-wellington/ (room.js, index.html, teacher.html), the three pictures from origin/art/dont-melt-the-wellington (checked: no lettering, no people; the art branch is left for Jon), docs/lock-bank-batch14.txt, the three locks in gen-escape-variants.py and escape_set_checks.py (check_wellington), variants.json regenerated (9 mushroom sets, 7 oven, 10 timer; the other rooms' libraries unchanged), canon §11.1 row, sitemap, hub card, /updates/ line, data/games.json rooms entry, schools/assets/launch-dates.json line (check-ugh-stats fails a room without one), docs/audits/findings/dont-melt-the-wellington.yml.
- Results: check-escape-rooms 470 of 630 joint draws VALID, rating ★ Warm-up; check-lock-bank, check-meta, check-canon-rooms, test-escape-{dial,keypad,setcodes,rating,art,credit,analytics,order,times,format} pass. Played end to end at 390x844 and 1280x800 (every lock's miss and second miss, then the answer, then the win screen): no sideways scroll, no unfilled token, the teacher page fits at 390.
- Where the build departs from the contract's text, and why: (1) the draft's &deg; and &rsquo; in the keypad label and the win and fail alt texts are written as real characters (° and ’), because the engine escapes those slots and would print the entity; no wording changed. (2) Room meta (title, description) follows data/games.json, which check-meta enforces: search_phrase "Recipe Maths", topics "scaling a recipe, temperature conversion and cooking times" (the checker lowercases a capital mid-phrase, so "Celsius to Fahrenheit" cannot go there); the premise copy is on the hub card. (3) No front-page card: check-escape-rooms allows exactly three, one per star band, so the room is counted ("15 escape rooms", the band's count, lede and button) but not featured. (4) Lock ids: wellington-scale-mushrooms, wellington-oven-temperature, wellington-bake-time. The /updates/ line is dated 21 Dec; change it if the merge lands later.
- Open (superseded, see the unlisted entry line): Project Claude's "#N approved", then a decisions.md line with the preview link for Jon to play; merge on his word. tools/pack-generator is untouched (a pack is a later item).
- Unlisted shape (Jon via Project Claude, 22 Dec): noindex on index.html and teacher.html, no hub card, front-page card, sitemap url or /updates/ line; counts stay 14; canon row "Unlisted"; scripts/check-canon-rooms.py now knows Unlisted (no hub card, page noindex; 3 selftest plants). The lock mu rule is b > a. WELLINGTON-LIST (after Jon plays it) has its markup in the contract file's last amendment; the listed files are at 425256f.

## 2026-12-21 (home): QUESTION-ID-BUILD batch 9 (branch claude/question-id-batch-9)

- Nine more pages name their question (13 to 4 on the warn list). question_id: glorious-gantt (scenario id + node, e.g. CM_A1:e3), graph-sketcher (scenario id + question number), tax-theft (step id + the salary shown), the-perfect-prank (lock id), truth-will-set-you-free (index in the question library), who-ate-all-the-pies (stage:slot, the template), the-6-ps (its bank question id). question_text (hashed, never sent): trig-worms (the stem as shown), y-so-steep (the generator's item key + step id, because keys can pass 40 characters and Stage 2's stems repeat).
- Left on the warn list, with reasons: trig-wars (a question is a shot; the only text would be the student's angle and power), prisoners-dilemma (a round has no question), just-pythag-it-bruv (rounds 1-2 print no stem or id), escape-rooms/assets/engine.js.
- verify-who-ate-all-the-pies.py allows question_id; verify-y-so-steep.py allows question_id and question_text.
- play-answer-paths.py cannot play glorious-gantt, the-perfect-prank or who-ate-all-the-pies (same unedited); y-so-steep also times out (not tested unedited).

## 2026-12-21 (home): CALC-SKILLS 2 of 2 (branch claude/calc-skills-2)

- Table mode (f(x) table from a Start, End and Step; f(x) beside g(x)) and Statistics mode (mean and standard deviation of a list; from a frequency table) added to /calculator-skills/: four walkthroughs, banks of 95 and 80 generated questions (Fractions, nothing rounded until the end). Still unlisted, every walkthrough still verified:false.
- verify-calculator-skills.py recomputes every Table and Statistics answer from the printed question, checks the example numbers on each results screen, plays every topic at 375 px; 10 planted faults caught.
- Jon, January: check all six walkthroughs on the fx-85GT CW (the Table g(x) setting is one of them), then set verified:true, list, add the /updates/ line.

## 2026-12-21 (home): CALC-SKILLS 1 of 2 (branch claude/calc-skills-1)

- /calculator-skills/ (noindex, unlisted, off every list): pick fx-83GT CW / fx-85GT CW, then the Set-up check topic: two walkthroughs on our own drawn calculator (schools/assets/calc-sim.js, .css) and a practice round of 10 from a 96-question generated bank (calc-skills-data.js, page logic calc-skills.js). Table and Statistics are PR 2.
- Every walkthrough is verified:false with a note of what it assumes (key places, the SETTINGS key, the angle indicator are assumed: the guide shows keys as pictures). Jon checks each on his fx-85GT CW in January; only then set verified:true and list. verify-calculator-skills.py fails a listed page with an unverified walkthrough.
- Page is not a game: no roster row. Plumbing: check-publish-scope SITE, ci-deps KNOWN_TOP, site-nav HUBS. No /updates/ line till listed.



## 2026-12-21 (home): ROSTER-ROWS (branch claude/roster-rows)

- Probability Paradox's row names its 22 averages items and Normal Navigator's its 22 hypothesis tests (owed since #1198 and #1200 left the roster edit out for the Some Thingies timing unit, fixed in #1202). Fraction Snap's and Given That's rows were updated in their own PRs.

## 2026-12-21 (home): QUESTION-ID-BUILD batch 8 (branch claude/question-id-batch-8)

- Eleven more games name their question (24 to 13 on the warn list). question_id: as-you-can-see (stage:slot, the template), fermi-lab (its bank id), normal-navigator (index in the fixed bank), probability-paradox (mode letter + bank index; averages items a<i>), probability-pioneer (s1-, s2-, s3- + index), proof-builder (c/s/i + index; induction :stage, :done), shape-shifter (mode + index). question_text: split-it (the generated stem), squared-squirrel (the stem), suvat (the scenario, plus the step's prompt for Does SUVAT apply?), take-a-walk (its own long id, hashed in full as question_text so it is not cut at 40).
- Left on the warn list: prisoners-dilemma (a strategy round has no question), just-pythag-it-bruv, glorious-gantt, graph-sketcher, the-6-ps, escape-rooms engine, and the games below.
- verify-as-you-can-see.py allows question_id. play-answer-paths.py cannot finish squared-squirrel, take-a-walk or fermi-lab (time out, also unedited).

## 2026-12-21 (home): QUESTION-ID-BUILD batch 7 (branch claude/question-id-batch-7)

- Twelve more games name their question and come off the warn list (36 to 24). question_id: chart-interrogator (scenario id:question key, :cmp), complex-converter (bank id; sniper prefixed s), free-daily-pizza, graph-transformer (base:target transform), log-laws solve mode, matrix-crunch (section:index), possibly-maybe (stage:slot, the template not the drawn numbers), prime-factorisation (the number). question_text (the stem): equatle (the day's target equation: the puzzle, not a student answer), log-laws laws mode, modular-battle, percentage-flip, quadratic-factoriser.
- verify-possibly-maybe.py allows question_id. play-answer-paths.py cannot play log-laws solve stage 2 (driver error, same on main) or possibly-maybe (times out, also unedited).

## 2026-12-21 (home): QUESTION-ID-BUILD batch 6 (branch claude/question-id-batch-6)

- Eleven games name their question in question_answered and come off the warn list: question_id (the bank's own id) in expected-damage, factor-theorem (p<n> practice, T<n> test), given-that (id:1, id:2, id:ef<n>), higher-power (the two cards' ids), angle-ace (index in the level bank:part), distinctly-average, how-many-parts (its own content id); question_text (the stem as shown, hashed) in bearing-blitz (the printed target bearing, a random draw), decimal-detective, i-found-a-mark, its-on-sale. just-pythag-it-bruv left on the warn list: rounds 1 and 2 print no stem or id (the numbers are in the diagram), so any id would merge questions.
- verify-i-found-a-mark.py and verify-its-on-sale.py allow question_text now. play-answer-paths.py cannot play expected-damage (stuck at the session end), how-many-parts or its-on-sale (driver errors) on main either: found, not fixed (see decisions.md).

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 5 (branch claude/spec-gap-normal)

- Normal Navigator: A-Level hypothesis-test practice round (22 scenarios, hypotheses, probability, conclusion). scripts/gen-normal-hypothesis.py writes HT_BANK; verify-normal-navigator.py recomputes it (5 plants). Practice only: nothing sent.

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 6 (branch claude/spec-gap-paradox)

- Fallacy Spotter: 22 items on averages that mislead (outlier, median against mean, average of averages), with a named slip per wrong option; 4 of the 12 in a round. scripts/gen-paradox-averages.py writes them; verify-probability-paradox.py recomputes them (5 plants).

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 4 of 6, Given That (branch claude/spec-gap-given)

- Core 3.9: 24 expected-frequency asks on the Core tables and trees, 10 a round, practice only. The verifier holds its own answer per wording. Next: normal-navigator.

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 3 of 6, Fraction Snap (branch claude/spec-gap-frac)

- GCSE N10: 34 fraction against decimal or percentage pairs, recurring shown with dots, near misses (3/8 and 0.38); practice only. Verifier recomputes each with Fraction. Next: given-that.

## 2026-12-20 (home): CLOUD-FOREGROUND (branch claude/cloud-foreground)

- AGENTS.md: the cloud lane watches every merge in the foreground (canon §12).

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 2 of 6, SUVAT Selector (branch claude/spec-gap-suvat)

- A-Level Q4: 24 "Does SUVAT apply?" items (scripts/gen-suvat-apply.py), 10 a round (5 with a velocity by integration), practice only; verifier integrates each a(t) again. Next: fraction-equivalence.

## 2026-12-20 (home): SPEC-GAP-QUESTIONS 1 of 6, Differentiation Duel (branch claude/spec-gap-diff)

- A-Level Q4: 24 kinematics items (scripts/gen-differentiation-kinematics.py), 14 a round, each wrong option a named slip; verifier reworks them from the displayed s(t). Practice round: no leaderboard or best score. Next: suvat.

## 2026-12-20 (home): BRACKET-INTRO-KEYS (branch claude/bracket-intro-keys), Shared, waits for approval

- Judge cards and Jon's lines on the start screen; MaffsExpr's row is x squared, power, ( and ); keypad gains the power key, + moves beside 0; Casio look (.maffs-casio in calculator.css). The game stays unlisted: no /updates/ line.

## 2026-12-20 (home): XMAS-CARD (branch claude/xmas-card)

- Card above Essentials and /christmas/ (noindex), both off from 1 Jan 2027 UK date (christmas/xmas.js). XMAS-REMOVE row in todo. Jon to look once on the live site.

## 2026-12-20 (home): the answer-path check (branch claude/answer-paths)

- `python -X utf8 scripts/play-answer-paths.py --changed` (or `--game SLUG`): run it in every batch PR that edits answer paths, before the next QUESTION-ID batch; `--selftest` plants a missing Next and a throwing handler. Put its NOT REACHED and NOT PLAYED lines in the PR and play those by hand or name the verifier that does.
- Re-run over #1181, #1182 and #1184's 17 games: all pass. Simultaneous Solver stages 4 and 5 are not driven by it; its verifier passes. Some outcomes were not reached (mostly a right answer in choice games, since options are chosen blind).

## 2026-12-20 (home): SPEC-LINKS (branch claude/spec-links)

- Trig Worms and Trig Wars off A-Level E1–E7, Fraction Snap off GCSE N2, Probability Paradox off A-Level I1–I3, Chart Interrogator (A-Level) added there. schools/spec-map is a forwarding page, so one file. SAMPLING-GAME row in todo.

## 2026-12-20 (home): content rulings from the audits (branch claude/content-rulings)

- Project Claude, 20 Dec: better-value core_044 yearly saving 600.12; higher-power 2^32 wording; distinctly-average divide message for mean questions; test-the-claim 12 Poisson items offer X = n instead of mu = n, with its own slip line; word-problem-decoder two phrases also accept Forming Expressions; equation-builder eb_l4_023 accepts the summand after the limits. Lesson recorded: docs/history/lessons-growth-and-decay-2026-12-20.md.

## 2026-12-20 (home): URGENT, unlisted games off /updates/ (branch claude/updates-unlisted)

- Jon, 13:56. Removed the lines naming Lend Me a Fiver? (19 Dec) and The Bracket Factor (15 Dec). check-updates-months.py fails any line naming a never-listed Unlisted game; AGENTS.md and canon say the line waits for listing.

## 2026-12-20 (home): GAME-WIDTH PR 2, 11 games on the shared width (branch claude/game-width-2, Shared tier)

- The plainest MIGRATED games (one .container, no canvas, drawings or position reads): correlation-or-coincidence, estimation-engine, simultaneous-solver, surd-simplifier, standard-form-blitz, linear-equation-solver, partial-fractions-duel, characteristic-quest, eigenvalue-extractor, eigenvector-engine, matrix-crunch. Each gains data-game-width and loses its own column width. /updates/ line added; data/large-screen.json remeasured.
- Left on their own width (contract's STOP IF): unit-converter, scale-factor-scaling, sequence-solver, formula-unlocked. At 1100px the calculator can no longer dock beside the card at 1366 or 1440 (Gate, "Calculator docks"). Calculator games need their own rule in theme.css before they can join.
- Stops at Gate green for Project Claude's "#N approved". Later batches: game-area and screen pages need the rule to cover those classes, a choice for review.

## 2026-12-20 (home): QUESTION-ID-BUILD batch 5, six games (branch claude/question-id-5)

- component-crusher (item id and sub-question), seven-bridges, simultaneous-solver (stage 5 holds its item in fq; its verifier caught q.id there), expectation-station, new-shapes, screening-room. Every name in each call checked to be in scope. Off the warn list; nothing a student sees.

## 2026-12-20 (home): Growth and Decay stuck after a wrong multiple-choice answer (branch claude/growth-decay-mcq)

- My fault in #1182: checkMCQ's wrong-answer question_id named sqNum, which that function does not have, so it threw before MaffsNext mounted. Fixed to q.id+'-mcq'; reproduced before and after. The verifier never takes that path. Rule for the question_id batches: play a right and a wrong answer at every edited call site, not only run the verifiers.

## 2026-12-20 (home): QUESTION-ID-BUILD batch 4, nine games (branch claude/question-id-4)

- question_id at the call site, from the bank's own item id: estimation-engine, linear-equation-solver, stat-attack, test-the-claim, gradient-hunter, growth-and-decay (the sub-question added), wrong-on-the-internet, truth-buster, spot-the-error. Off scripts/question-id-warn.json. No new field, nothing a student sees. chart-interrogator left: its comparison question has no item id.

## 2026-12-20 (home): ANALYTICS-FIELDS batch 7 (branch claude/analytics-fields-7)

- prime-factorisation (new cleanCount: numbers with no wrong tap), quadratic-factoriser, stat-attack and test-the-claim send questions_correct; accuracy dropped. NOT_YET is 4: fermi-lab, higher-power and trig-wars need a ruling on what "correct" counts; glorious-gantt (unlisted) logs several answers a question and waits for GANTT-REBUILD.

## 2026-12-20 (home): API-AUDITS-2, DISTRACTOR, GENERATOR and DRAWING (report only)

- New scripts/audit-distractors.py, capture-generators.py and audit-generators.py. Two things for a ruling, in decisions.md (mu/lambda in Test the Claim; a Distinctly Average feedback line). Spend on all of today's audits about $38 of the $90.
- Traps: data/banks is a local copy and goes stale after a page change (rerun extract-banks first); a screen scrape must say which item a right/wrong mark belongs to (a bare mark gave five false faults).

## 2026-12-20 (home): API-AUDITS 3 and 4, SPEC-CLAIM and DIAGRAM-LABEL (report only)

- New scripts/audit-spec.py and audit-diagrams.py. Spec: 10 claims nothing tests, 80 partly, 71 unlinked points ($3.60). Diagrams: 45 findings in 29 games, each with a draft label ($3.24), which also covers API-AUDITS-2 item 4. In decisions.md; nothing changed.

## 2026-12-20 (home): API-AUDITS 2, READING-AUDIT (report only)

- New scripts/audit-reading.py: 27 resit, Essentials and Year 6 games, the bank's and the page's own sentences; Sonnet flags, Opus re-reads. 32 lines kept, reading-audit-2026-12-20-rd1.md, $0.44 with a discarded first run. Jon approves any wording; nothing changed.
- Limit: page sentences are read from source, so a sentence assembled from fragments is read in pieces.

## 2026-12-20 (home): API-AUDITS 1, second FEEDBACK-AUDIT run (report only)

- 2,071 questions on the games added since 18 Dec, $6.51 with the Higher Power rerun. Two real wording faults (Better Value's yearly saving, Higher Power's 32-bit line) and 12 Spot the Error phrase items; reports feedback-audit-2026-12-20-fb2*.md. No bank changed.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 16; audit-script faults fixed

- word-problem-decoder 114 and component-crusher 104 solved ($0.41 with a rerun). Two arguable decoder phrases, in decisions.md.
- Fixed: the audit no longer strips plain text such as "1/10 < 1/2" as a tag, and the feedback audit sends every accepted answer.
- Every bank with stored answers is now audited. Left: generated games (GENERATOR-AUDIT) and drawn questions (DRAWING-AUDIT).

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 15

- simultaneous-solver, i-dropped-my-ice-cream, estimation-golf solved ($0.33); five banks by computation.
- No new fault. glorious-gantt's open findings (6 Oct, unlisted) confirmed. No bank changed.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 14

- better-value 90, circle-theorem-spotter 55, equation-builder 120 solved; gradient-hunter 45 and stat-attack 36 by computation. $0.43.
- One lead (Equation Builder's sigma order), in decisions.md. No bank changed.

## 2026-12-20 (home): Test the Claim direction wording; Boolean Blitz lead withdrawn

- N4, N7, N11 and P10 now state the direction, in Project Claude's words; keys unchanged.
- Batch 7's Boolean Blitz lead was wrong: the page marks AB + BC right beside B(A + C) (Jon, 9 Oct; verify-boolean-blitz.py requires it). No change to that bank. Check a page's marking before reporting an equal distractor.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 13 (branch claude/answer-audit-widen-13, Medium tier)

- audit-answers.py gained factor-theorem (a typed "expression" kind, order of factors ignored) and truth-will-set-you-free; audit-computed.py gained truth tables and expected-damage. Report docs/audits/answer-audit-2026-12-20-b13.md: no fault; $0.21, audit spend about $12.7 of the $90 cap.
- 42 listed games remain unaudited.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 12 (branch claude/answer-audit-widen-12, Medium tier)

- audit-answers.py gained suvat, probability-pioneer, spot-the-error and correlation-or-coincidence. Report docs/audits/answer-audit-2026-12-20-b12.md: 451 questions, $0.80; audit spend about $12.5 of the $90 cap.
- One finding, in decisions.md: Spot the Error's stage 2 key is debatable on 30 of 125 problems. All stage 1 answers agree. No bank changed. 45 listed games remain unaudited.

