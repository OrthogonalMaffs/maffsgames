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

## 2026-12-21 (home): CALC-SKILLS 2 of 2 (branch claude/calc-skills-2)

- Table mode (f(x) table from a Start, End and Step; f(x) beside g(x)) and Statistics mode (mean and standard deviation of a list; from a frequency table) added to /calculator-skills/: four walkthroughs, banks of 95 and 80 generated questions (Fractions, nothing rounded until the end). Still unlisted, every walkthrough still verified:false.
- verify-calculator-skills.py recomputes every Table and Statistics answer from the printed question, checks the example numbers on each results screen, plays every topic at 375 px; 10 planted faults caught.
- Jon, January: check all six walkthroughs on the fx-85GT CW (the Table g(x) setting is one of them), then set verified:true, list, add the /updates/ line.

## 2026-12-21 (home): CALC-SKILLS 1 of 2 (branch claude/calc-skills-1)

- /calculator-skills/ (noindex, unlisted, off every list): pick fx-83GT CW / fx-85GT CW, then the Set-up check topic: two walkthroughs on our own drawn calculator (schools/assets/calc-sim.js, .css) and a practice round of 10 from a 96-question generated bank (calc-skills-data.js, page logic calc-skills.js). Table and Statistics are PR 2.
- Every walkthrough is verified:false with a note of what it assumes (key places, the SETTINGS key, the angle indicator are assumed: the guide shows keys as pictures). Jon checks each on his fx-85GT CW in January; only then set verified:true and list. verify-calculator-skills.py fails a listed page with an unverified walkthrough.
- Page is not a game: no roster row. Plumbing: check-publish-scope SITE, ci-deps KNOWN_TOP, site-nav HUBS. No /updates/ line till listed.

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

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 11 (branch claude/answer-audit-widen-11, Medium tier)

- New scripts/audit-computed.py (no API, no ci-line) reworks six banks by arithmetic: fraction-equivalence, negative-number-line, decimal-detective, estimation-engine, like-terms-collector, seven-bridges. 356 items, no fault. Report docs/audits/answer-audit-2026-12-20-b11.md. Audit spend unchanged, about $11.7.
- prime-or-composite and factor-race store no answer. 49 listed games remain unaudited.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 10 (branch claude/answer-audit-widen-10, Medium tier)

- audit-answers.py gained growth-and-decay and proof-builder (entries can now differ by bank variable, and walkthrough stages are one question each). Report docs/audits/answer-audit-2026-12-20-b10.md: 212 questions, all agree, $0.55; sums-in-disguise's 226 sums checked by arithmetic. Audit spend about $11.7 of the $90 cap.
- 57 listed games remain unaudited.

## 2026-12-20 (home): ANSWER-AUDIT-WIDEN batch 9 (branch claude/answer-audit-widen-9, Medium tier)

- audit-answers.py gained higher-power (card values) and test-the-claim (each marked step). Report docs/audits/answer-audit-2026-12-20-b9.md: 414 questions, $1.01; audit spend about $11.1 of the $90 cap.
- One finding, in decisions.md: four Test the Claim scenarios keyed one-tailed do not say which direction (N4 and P10 plainly; N7 and N11 only imply it). All other rows are rounding or prompt wording; the correlation keys were recomputed and are right. No bank changed.
- 60 listed games remain unaudited.

## 2026-12-19 (home): ANSWER-AUDIT-WIDEN batch 8 (branch claude/answer-audit-widen-8, Medium tier)

- audit-answers.py gained given-that (both phases; the table, Venn or tree written out; a new "mc_or_number" kind) and d-by-dx-why. Report docs/audits/answer-audit-2026-12-19-b8.md: 288 questions, $0.29, no fault (two DISAGREE rows were key precision, noted in the report).
- Audit spend about $10.1 of the $90 cap (9.2 before batch 7, then 0.57 and 0.29). 62 listed games remain unaudited (next: equation-builder, factor-theorem, higher-power, test-the-claim, then the smaller banks).

## 2026-12-19 (home): ANSWER-AUDIT-WIDEN batch 7 (branch claude/answer-audit-widen-7, Medium tier)

- audit-answers.py gained percentage-flip, boolean-blitz and expectation-station (E(X), and the interpretation as a second question through a new "also" entry). Report docs/audits/answer-audit-2026-12-19-b7.md: 402 questions, cost $0.57; audit spend about $11 of the $90 cap.
- One real lead: boolean-blitz QUESTIONS #24 offers "AB + BC" as a distractor to the key B(A + C), which is the same expression. In decisions.md; no bank changed. Two expectation-station UNCLEARs are only 4/3 and 5/3 against keys 1.33 and 1.67.
- 67 listed games were unaudited before this batch; 64 remain (large text banks first: d-by-dx-why, equation-builder, factor-theorem, given-that, higher-power, test-the-claim).

## 2026-12-19 (home): FERMI-NO-HINTS (branch claude/fermi-no-hints)

- Contract saved verbatim: docs/handover/contracts/2026-12-19-fermi-no-hints.md. A to H are built.
- Project Claude, 19 Dec 20:00: the unit-word rule now fails only "<unit> in a/an/1 ..." or "<unit> per <unit>"; eq_phone_charges has a Given of 7 years; kitchen tiles keeps 6.25 and its prompt states it.
- Title and description (Project Claude): data/games.json "title_level" (check-meta.py holds it to the roster's levels) gives "... – Core Maths"; the description is the generated one.
- audit-answers.py no longer sends hints and now sends each item's conversion rows.
- The only "hint" left in the page is the maffs-lock-hint marker, which check-answer-lock.py reads.
- Next: merge on a green Gate with scripts/merge-pr.py; then ANSWER-AUDIT-WIDEN, API-AUDITS, API-AUDITS-2 (Jon's order, decisions.md).

## 2026-12-19 (home): VOICE-FILES (branch claude/voice-files, Shared tier)

- 481 recorded lines (10.2 MB) under games/lend-me-a-fiver/voice/ from tools/voice/generate.py; speak.js plays them when a page passes a manifest, device voice otherwise. Canon section 12 VOICE-FILES.
- Gemini voices refused the API key (403), so the run used Jon's gcloud sign-in (installed at ~/google-cloud-sdk); the sign-in is to be revoked after the run.
- Jon, 19 Dec 19:07: the encourage line the API refuses ("Take your time. ...") keeps its first recording, noted in the script and manifest; "You got 1 stars." is now "You got 1 star." and recorded.
- Stops at Gate green for Project Claude's approval. Jon still has to play Reception on PC and phone, and to run the gcloud sign-out.

## 2026-12-18 (home): GAME-WIDTH PR 1, the rule and The HC Factor as the pilot (branch claude/game-width-1, Shared tier)

- Contract saved verbatim: docs/handover/contracts/2026-12-18-game-width.md. PR 1 of the contract's PRs; it stops at Gate green for Project Claude's "#N approved", and Jon looks at The HC Factor before PR 2.
- schools/assets/theme.css gains the one game column behind `<html data-game-width>`: `--game-width` min(1100px, 100%), the container and panel rules, reading text capped at `--reading-measure` (70ch) on the left edge. The HC Factor opts in and loses its `.container` 720px and `.panel` 600px. scripts/check-game-width.py (CI; four page plants and a theme.css plant) holds theme.css to the rule and every opted-in page to setting no width of its own. Canon 7.5.10 and 12 GAME-WIDTH.
- Choice the contract left open, for review: the rule is opt-in per page (an attribute), not on every `.container`, because a rule on every `.container` would have widened 118 pages at once with their phone fits and large-screen needs unmeasured (canon 7.5.1: migration is per game). The cost: the last migration PR must make "every MIGRATED page opts in or is a listed exception" a check; that is not in PR 1.
- Reading text is left-aligned, not centred: centred paragraphs under the left-aligned "How it goes" label looked like two columns (seen in screenshots at 1366x768, 1920x1080 and 375x667 before and after).
- data/large-screen.json: scripts/measure-large-screen.py --only bracket-factor after the rename (local browser matches the pin): need 445, need_aa 530 (re-measured on the merged page; was 422/469 before the rename) (the wider column wraps less); apply-large-screen.py wrote the tag. Run locally: check-game-width --check and --selftest, check-theme, check-large-screen --static, check-publish-scope. The per-game verifiers and phone-fit are left to the Gate.
- No /updates/ line (the contract puts it on PR 2 only).

## 2026-12-17 (home): MN-CORE PR 4, MAFFSREKENREK (branch claude/mn-core-4, Shared tier)

- schools/assets/rekenrek.js and rekenrek.css: MaffsRekenrek as the contract's i to l (tap rule, API, 44 px tap areas, 220 ms slide, none under reduced motion). scripts/fixtures/rekenrek.html and scripts/verify-rekenrek.py (m; ci-line `--selftest && --check`) with five plants. Canon section 12 MAFFSREKENREK.
- Choices the contract left open, for review: onChange fires for a person's taps and drags, not for set() (so a game can call set() from its own handler); flash() clears to 0 when it ends and is locked meanwhile; cover(row, from, to) covers beads from..to at their current positions and follows them when the row moves; the colours are --tomato and --white on --ink (4.94:1 and 16.62:1 from site.css's table).
- I ran verify-rekenrek.py --check and --selftest locally, once each (one new component's own verifier, not a verifier set); both pass.
- No /updates/ line: no game uses it yet.

