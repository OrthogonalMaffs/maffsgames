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

## 2026-12-17 (home): MN-CORE PR 3, MAFFSSPEAK (branch claude/mn-core-3, Shared tier)

- schools/assets/speak.js: MaffsSpeak (init({button}), available, onChange, say, hush), extracted from the two identical copies in Sums in Disguise and Some Thingies with the rules unchanged. Both games load it, call init, and keep their own toRead(); their local hush()/speak() now call MaffsSpeak, so every call site is as before.
- Checked with a node stub of speechSynthesis (12 cases: remote-only voice hides the button and says nothing; en-GB, then English, then any local; re-pick on voiceschanged; onChange only on a change; say cancels first; pagehide hushes; no speechSynthesis at all). Not a CI check: the contract names none for this PR.
- No /updates/ line: what students see and hear is unchanged.
- Per Jon, no verifiers run locally.


## 2026-12-18 (home): QUESTION-ID-BUILD batch 4 (branch claude/question-id-build-4, Medium tier)

- 6 more pages off `scripts/question-id-warn.json` (now 67): formula-forge, formula-unlocked, maths-court, terrible-advice, word-problem-decoder (each `question_answered` carries `question_text` built from what the page shows for that question, read from the question held before marking, so a right and a wrong answer give the same id) and correlation-or-coincidence (a call-site `question_id: q.id`: every scenario already has its own id, A1, A2 and so on, the stable mechanism the survey prefers). terrible-advice's two calls and maths-court's two both carry it; word-problem-decoder holds the passage and phrase before `phraseIndex` moves on.
- Left on the list on purpose: complex-converter (the cloud lane's CALC-ELEVEN is changing it, and it has a sketch mode with a different question); wrong-on-the-internet (two stages per question).
- Checks run: check-question-id (53 sites name their question; selftest 12/12), check-warn-lists, and `node --check` on every inline script of the six pages. The per-game verifiers are left to the Gate.

## 2026-12-17 (home): QUESTION-ID-BUILD batch 3 (branch claude/question-id-build-3, Medium tier)

- 6 pages of the one menu-and-options template off `scripts/question-id-warn.json` (now 73): characteristic-quest, dimension-checker, eigenvalue-extractor, eigenvector-engine, scale-factor-scaling, unit-converter. Each `question_answered` now carries `question_text` built from the fields the page shows for that question (the prompt and its context or section, or the matrix and lambda for the two eigen games), read from the question held before marking, so a right and a wrong answer give the same id. analytics.js hashes it; the text is never sent. Nothing a student sees changes.
- Checks run: check-question-id (46 sites name their question; selftest 12/12), check-warn-lists. The per-game verifiers are left to the Gate.

## 2026-12-18 (home): QUESTION-ID-BUILD batch 5 (branch claude/question-id-build-5, Medium tier)

- 4 more pages off `scripts/question-id-warn.json` (now 69 on this branch's base): spot-the-muppet (who gives the advice | the advice, both calls), boolean-blitz (the expression), better-value (the scenario | the two options' labels) send `question_text`; equation-builder sends `question_id: currentQ.id` (every question has its own id; the stable mechanism).
- Checks run: check-question-id, check-warn-lists, `node --check` on each page's inline scripts. The per-game verifiers are left to the Gate.

## 2026-12-17 (home): MN-CORE PR 2, THREE LEVELS (branch claude/mn-core-2, Shared tier)

- reception, year1, year2 added to the one table of levels (youngest first; older orders +3), to the roster labels, to firebase-leaderboard.js LEVEL_NAMES and (as not-shown pills, with the reason) to check-level-table.py. Colours measured: --rec #be185d (white 6.04, on paper 5.65), --yr1 #0f766e (5.47, 5.13), --yr2 #a16207 (4.92, 4.61); canon section 3.1 and site.css carry them; section 4.5 names the levels; section 12 THREE-LEVELS.
- No filter chip, no game, no /updates/ line (nothing a student sees changes). Read from the table, so check-theme, check-level-logged and audit-register took the new levels with no edit.
- Per Jon, only check-level-table, check-theme and check-level-logged run locally.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-17 (home): ANALYTICS-FIELDS batch 6 (branch claude/analytics-fields-6, Small tier, from docs/queue/next.md)

- Six more games' `game_completed` send `questions_correct` in place of `accuracy`: graph-sketcher (G.correctIQs), growth-and-decay (G.correctSQs), suvat, tax-theft, trig-worms (their own correct counters) and percentage-flip (`correct`). NOT_YET 15 to 9: fermi-lab, glorious-gantt, higher-power, prime-factorisation, quadratic-factoriser, regression-rumble, stat-attack, test-the-claim, trig-wars (each needs a rule or a look: stat-attack and trig-wars count scenarios or shots, not questions).
- Fault of mine, fixed here: my #1120 merge left conflict markers in this file (HC-FACTOR-SIGNS and batch 5 entries); removed, both entries kept.
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.

## 2026-12-16 (home): MN-CORE PR 1, LEVELS-ONE-TABLE (branch claude/mn-core-1, Shared tier, from docs/queue/next.md)

- Contract saved verbatim: docs/handover/contracts/2026-12-16-mn-core.md. This is PR 1 of 4 (LEVELS-ONE-TABLE, THREE LEVELS, MAFFSSPEAK, MAFFSREKENREK); each stops at Gate green for Project Claude's "#N approved".
- scripts/roster-levels.json gains the one table `levels` (key, label, order, palette; l4 an alias of level4). check-level-logged.py, check-theme.py and audit-register.py read it. New scripts/check-level-table.py (CI, selftest with a planted missing key, a planted wrong label and a planted level in no copy) checks firebase-leaderboard.js LEVEL_NAMES and the hub's allLevels. Canon §12 LEVELS-ONE-TABLE lists the copies found and which stay (check-meta.py's teacher words, check-resit-page.py, check-ugh-stats.py, LEVEL_LABELS history).
- Two departures to look at: (1) the hub's pill list has no alevel2, level3 or l4 pill today; adding them would change what a student sees, so the check carries a PILLS_NOT_SHOWN list with the reason instead of failing (the contract says fail when a copy lacks a table level). (2) audit-register.py's LEVEL_RANK now also ranks L3 (7, after Further) where it ranked unknown (9): an ordering of the audit's own lists only.
- Per Jon (16 Dec), no verifiers run locally beyond check-level-table (--check and --selftest), check-level-logged (--check and --selftest) and check-theme.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): HC-FACTOR-SIGNS (branch claude/hc-factor-signs, Medium tier, from docs/queue/next.md)

- Rounds 5 and 6 of The HC Factor: the sign case is now the kind (`pos`, `neg`, `mix`), so a game of six has exactly two of each (the first three used to be all c < 0 in 17% of games). The sign options and every reason say "positive" and "negative" instead of + and -, and the words lead on each sign button (bold, 1.2rem), the brackets follow smaller and muted.
- Every round's bank is now the whole set of distinct questions its generator can make, enumerated by key with a fixed seed: 144, 306, 300 (round 3 has more than 500), 171, 162, 162 (45 both positive, 45 both negative, 72 one of each). Board keys and marks unchanged.
- The one-apart line (round 6), for the 34 questions with a 1 or -1 among their numbers, states the true rule (Project Claude's answer, 16 Dec): c < 0 and b one less than c: "Spot it: c is negative and b is one less than c (8 and 9, ignoring the signs), so the numbers are 1 and 9."; c > 0 and b one more than c: "Spot it: b is one more than c (10 and 9), so the numbers are 1 and 9." It is the first worked line and leads the final feedback. The two x² ± 5x + 6 questions (numbers 2 and 3) show Jon's warning instead, first: "Careful: 5 and 6 are one apart, but here the numbers are 2 and 3, not 1 and 6. Check: ..." (negatives in the check for x² - 5x + 6). My first reading of the brief's rule was wrong for those two; the decisions entry is answered and deleted.
- scripts/verify-hc-factor.py: bank sizes (and each size printed), sign cases from the printed roots (45/45/72), two of each in every session, the words, the trick and the warning in both directions with the exact lines; five new plants (a sign case named with + and -, the trick on the 5, 6 case, the warning on every |b| = 5 question, the line's direction reversed, an unbalanced round).
- Fault of mine, fixed in the PR: the verifier's old "a session of one kind only" check reads a question's kind from its key prefix, and rounds 5 and 6 keys all start "fac", so the Gate's Content verifiers failed it; rounds 5 and 6 are now judged by the sign-case check (two of each per session) alone. Per Jon (16 Dec) I did not run the verifier; I ran only its per-question checks over all 1,245 bank questions from a node dump (0 findings), the case counts and sessions (45/45/72, two of each), and the three new plants (all caught). The Gate runs the rest; the larger banks make the verifier's marking probes about 8 times more numerous, so its time per shard is the thing to watch.
- Unlisted game: no /updates/ line.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-16 (home): ANALYTICS-FIELDS batch 5 (branch claude/analytics-fields-5, Small tier, from docs/queue/next.md)

- Eleven more games' `game_completed` send `questions_correct` in place of `accuracy`: matrix-crunch, partial-fractions-duel, proof-builder, proportion-blaster, sequence-solver, standard-form-blitz, surd-simplifier and trig-identity-duel (correctCount); normal-navigator, scale-factor-scaling and unit-converter (correctN). NOT_YET 26 to 15.
- Left on NOT_YET: fermi-lab (green steps, not questions), higher-power (streak mode, no count), prime-factorisation (its `accuracy` is questions reached over total, not right answers: needs a look at which variable counts right ones), and the games with bigger or unlisted pages (glorious-gantt, graph-sketcher, growth-and-decay, quadratic-factoriser, regression-rumble, stat-attack, suvat, tax-theft, test-the-claim, trig-wars, trig-worms, percentage-flip).
- Per Jon (16 Dec), the per-game verifiers are left to the Gate. check-analytics-fields --check and --selftest pass.

## 2026-12-16 (home): OP-CLAIM (branch claude/op-claim, Small tier, from docs/queue/next.md)

- /op/: the "Why OP for Secondary?" card no longer says what "the biggest predictor" of struggling in Year 7 is; it now says Year 7 builds on a few things from Year 6 (negative numbers, the first steps of algebra, substituting into formulae, decimals) and that the games practise those. The summer banner's "30 minutes a week ... will make a genuine difference on day one" was a second unsourced claim, so it now only says the games cover topics Year 7 builds on and can be played as often as you like. The calendar emoji is removed (the only emoji on the page; grep for emoji characters and numeric entities found no other). One /updates/ line.
- Left as written: "built to be safe for school networks" (a design statement the site's own checks back: no sign-up, no third-party scripts); the card subtitles that describe each game.
- Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-18 (home): ANSWER-AUDIT-WIDEN batch 4 (branch claude/answer-audit-widen-4r, Medium tier)

- `scripts/audit-answers.py` FIELD_MAP gained formula-forge, formula-unlocked and complex-converter (context line, formula or given number, the subject or form asked for; the keys, hints, steps and the bank's re/im/r/arg fields never sent). Run on Jon's replacement key: 312 questions, Sonnet agreed on all 312, no pass 2. Report docs/audits/answer-audit-2026-12-18.md. Cost $0.31 (Sonnet batch, 34,358 output tokens). Spend under the shared $60 cap so far, audits only: about $1.3. Nothing in any bank changes.
- The earlier 401 was the revoked key; Jon replaced it on 18 Dec and nothing else was tried.

## 2026-12-18 (home): API-AUDITS 1, FEEDBACK-AUDIT (report only; nothing in a bank or page changed)

- New `scripts/audit-feedback.py` (no ci-line; needs Jon's key; `--selftest`, `--dry-run`, `--tag`). It reuses audit-answers.py's key handling, Batch API, cost cap and field map, and sends each question, the marked answer and the labelled feedback (every field FIELD_MAP strips: working, steps, hints, named slips, explanations). Reply is FINAL: OK or FAULT; pass 2 (Opus) on pass 1's faults. A fault is a lead, not a verdict.
- Run: 32 games, 2,127 questions; 2,097 OK or resolved by Opus, 7 faults left, 0 unclear, 0 error. Cost $4.28 (pass 1 $3.76, pass 2 $0.51). Audit spend so far about $9.2 of the $60 cap. Report: docs/audits/feedback-audit-2026-12-18-fb1.md. Not covered: 137 drawn questions, 8 differentiation-duel items with no feedback field, and the generator games (their working is not in the banks).
- The seven leads, for triage (each could be a fair reading; read the game before changing anything): core-maths-paper2c core #34 (working says "Both Yes answers are right" but one is marked); fermi-lab core #0 ("An estimate is a whole number, never a decimal" is false) and gcse #9 (2,500 km2 does not follow from the hint's 60 km circle, which gives about 2,830); probability-paradox #11 (feedback says 1/3 and 1/2 both accepted, marks only 1/3; mentions a simulation); screening-room gcse #17 (stem says "real" where it means spam; raw {pos} {tp} placeholders in the explanation field); truth-buster tier1 #13 (counterexample "1/10  2" looks garbled, maybe a lost "<"); wrong-on-the-internet ks3 #3 ("applies to multiplication only" excludes division and subtracting a negative).
- Also resolved by Opus but worth a look in bulk: wrong-on-the-internet 17, screening-room 12, fermi-lab 10, maths-court 9 (Sonnet flagged, Opus cleared).

