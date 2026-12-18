# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## In progress (home)

## MN-CORE: the level table, three new levels, shared voice and shared rekenrek (lane: home; tier: Shared; after HC-FACTOR-SIGNS, before ANSWER-AUDIT-WIDEN)

What: Jon, 16 Dec 2026, 16:27-17:49: a new strand for Reception to Year 2 (the NCETM's Mastering Number, at Iona's school), on a classroom touch screen; this builds its shared base. Four PRs, each reviewed by Project Claude.

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
MN-CORE. Home lane, Shared tier (shared assets, level infrastructure): four PRs in order, each stopping at Gate green for Project Claude's review in docs/queue/decisions.md ("#N approved"), then merged with merge-pr.py. From Project Claude, 16 Dec 2026; Jon approved the work 17:49 ("go for it please"). Spec: Jon's decisions for the Mastering Number strand (Reception to Year 2), first game "Lend Me a Fiver?" (contract LEND-ME-A-FIVER, cloud lane, after this merges).
Model: Sonnet, effort high (shared infrastructure; four PRs).
Main at drafting: fff59c5. Save this contract verbatim in docs/handover/contracts/ in the first commit.

TASK: Build the shared base for a Reception-to-Year-2 strand: one table of the site's levels with the three new levels reception, year1, year2; one shared on-device voice (MaffsSpeak) that Sums in Disguise and Some Thingies move onto; and one shared on-screen rekenrek (MaffsRekenrek).

ROOT CAUSE: (1) The site's level vocabulary is kept in at least eight separate copies (scripts/roster-levels.json; scripts/check-level-logged.py:42 SITE_LEVELS; scripts/check-theme.py:47-48 LIGHT_LEVELS/DARK_LEVELS; scripts/audit-register.py:103 LEVEL_RANK; scripts/check-meta.py:80; schools/assets/firebase-leaderboard.js:119 LEVEL_NAMES; leaderboards/index.html:539 allLevels), so adding a level means editing each by hand and a missed copy fails silently. (2) The read-aloud code is duplicated, identical, in games/sums-in-disguise/index.html (about lines 1133-1180) and games/some-thingies/index.html (about lines 1521-1570). (3) No shared rekenrek exists; every game in the new strand would need one.

CLASS CHECK: All three are architectural. (1) The same vocabulary repeated across many files is a bug class: fix it with one table and a check that every remaining copy agrees, then add the levels once. (2) The same code in two games: extract it to schools/assets/ and move both games onto it, behaviour unchanged. (3) A component every strand game will use goes in schools/assets/ from the start.

EXACT CHANGE:
PR 1, LEVELS-ONE-TABLE (no behaviour change):
a. scripts/roster-levels.json gains a "levels" object: for each site level key (year6, ks3, gcse, alevel, alevel2, core, further, level3, level4, plus the alias l4 marked as an alias of level4), its display label as the site shows it today, its order (youngest first) and its palette ("light" for every level: Jon's 11 Dec 2026 ruling that every game is light). Its _comment says it is the one table of site levels.
b. The Python copies that mean "the site's levels" read the table instead of keeping their own: check-level-logged.py SITE_LEVELS (plus 'all'), check-theme.py LIGHT_LEVELS/DARK_LEVELS (by roster label), audit-register.py LEVEL_RANK. Read each file first: a map whose meaning differs (check-resit-page.py's Essentials labels "Starter"/"Foundation"; check-ugh-stats.py's 'higher'; check-meta.py's meta-description strings where they differ from display labels) stays as it is and is listed in the PR with the reason.
c. Runtime copies that cannot read JSON stay, and a new check, scripts/check-level-table.py (in CI, --selftest with a planted missing key and a planted wrong label, both caught), fails when any of them lacks a table level or names it differently: firebase-leaderboard.js LEVEL_NAMES (its board keys such as q20 are ignored), leaderboards/index.html allLevels. firebase-leaderboard.js LEVEL_LABELS (about line 199) is frozen history ("as it stood when levelKey was added") and is NOT changed or checked.
d. Canon §12 LEVELS-ONE-TABLE (reason, the copies found and which now read the table); AGENTS.md unchanged.
PR 2, THREE LEVELS:
e. The table gains reception ("Reception"), year1 ("Year 1"), year2 ("Year 2"), youngest first, palette light; roster-levels.json "labels" gains "reception", "year 1", "year 2". The runtime copies in c gain them (the check now enforces it). No filter chips on index.html and no games yet: chips come with the first listed game (Jon's call at listing).
f. Canon §3.1 (Level Filter System) gives each a level colour that passes AA on the cream page (measured, as site.css's table); canon §4.5 (MaffsLevel) names them where it lists levels.
PR 3, MAFFSSPEAK:
g. schools/assets/speak.js, MaffsSpeak, extracted from the two games' code with its rules unchanged: only a voice whose localService is true (made on the device; nothing sent or stored); en-GB first, then any English, then any local voice; re-picked on voiceschanged; hushed on pagehide. API: MaffsSpeak.init({button}) shows the button only when a voice exists; MaffsSpeak.available(); MaffsSpeak.onChange(fn) (called when the answer to available() changes); MaffsSpeak.say(text); MaffsSpeak.hush().
h. games/sums-in-disguise and games/some-thingies load it and lose their copies; every toRead() and each speaker button keeps its behaviour exactly.
PR 4, MAFFSREKENREK:
i. schools/assets/rekenrek.js (+ rekenrek.css), MaffsRekenrek, inline SVG, no dependencies: two rows of ten beads, each row beads 1-5 red, 6-10 white (colours from site.css tokens, AA against the frame), rows clearly separated; the frame scales to its container (the game gives it the space between header and footer).
j. State: each row has a value v (0-10) meaning beads 1..v are on the left; beads start on the right (v = 0). Tap (or drag ending on) bead i of a row: if i > v then v = i, else v = i - 1. One push, never one bead at a time. Bead moves animate (under 300 ms; none with prefers-reduced-motion).
k. Every bead's tap area is at least 44 px tall and as wide as the bead pitch allows (extended vertically on narrow screens). Works with touch, mouse and pen.
l. API: create(el, {rows: 1|2, interactive}); set(top, bottom); get() -> {top, bottom, total}; onChange(fn); cover(row, from, to) and uncover() (a cloth over beads, for "how many are hiding?"); flash(top, bottom, ms) (show then hide, for subitising); lock()/unlock(); pairs(n) (show n as pairs: top ceil(n/2), bottom floor(n/2)).
m. scripts/verify-rekenrek.py (in CI): drives the component in the site's pinned Playwright browser on a fixture page under scripts/fixtures/ (not a public page): every tap from every state gives the rule in j; set/get round-trip 0..20; tap areas at least 44 px at 1920x1080, 1366x768 and 375x667; --selftest with a planted fault (a tap that moves one bead) caught.
n. Each PR adds its own canon §12 entry; none adds a /updates/ line (nothing a student sees changes, except that PR 3 must not change what they see).

DO NOT TOUCH:
- firebase-leaderboard.js LEVEL_LABELS and anything stored in Firebase; any leaderboard board key.
- index.html filter chips; the roster's game rows; games other than sums-in-disguise and some-thingies (and those only for PR 3).
- What any check tests beyond reading the table; canon §0; docs/queue/ beyond the lane's own claim, ready-for-review and delete lines; the cloud lane's in-flight work.

SUCCESS CONDITION:
- One table of site levels; check-level-table.py in CI with its plants caught; the three new levels in it and in every runtime copy.
- Sums in Disguise and Some Thingies speak exactly as before (same voice rule; button hidden with no local voice), from schools/assets/speak.js.
- MaffsRekenrek and verify-rekenrek.py merged with the tap rule proved; each PR approved by Project Claude and merged on green.

STOP IF:
- A copy of the level list turns out to be stored data or a board key (changing it would move scores or analytics): leave it, list it, ask in decisions.md.
- Moving a game onto MaffsSpeak would change what it says or when its button shows.
- A check still fails after your second fix (the standing rule); a push is refused (never force).
```


## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)

## REGRESSION-RUMBLE-DATA: regenerate its scenarios so r, the sums and the scatter always agree (lane: cloud; tier: Medium)

What: regression-rumble is withdrawn (todo §1.26): its verifier finds 62 faults in 37 of 40 scenarios. Jon ruled (14 Dec 2026): generate each scenario's points (a fixed seed per scenario, keeping its context, n, rough slope and strength), then compute r, the sums, the regression line and every answer from those points, never stored separately. The verifier recomputes everything from the points. It stays withdrawn: relisting is canon SR-21 after this, and Jon plays it first (write decisions.md when it is green).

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

What: Jon, 17 Dec 2026, 16:40: "do them all if we have the credits we might as well use them please". The Console shows $98.84 of API credit, auto-reload off, a new $100 on 4 Jan 2027. Run on the same machinery as scripts/audit-answers.py (its key handling, its raw-results folder under data/audit/, its report under docs/audits/), Sonnet first and Opus only on what Sonnet flags, through the Batch API where the script can (half price). One shared cap for ANSWER-AUDIT-WIDEN and all four: $60 in total; print the estimate before each run and stop and report in decisions.md if the next run would pass the cap. Every audit is report-only: findings go in its docs/audits/ report and a summary in decisions.md for Project Claude; nothing in a bank, a page or the spec map changes in these PRs. A finding is a lead, not a verdict. Order:
1. FEEDBACK-AUDIT: for every listed game with a bank, check that each item's worked working, named-slip lines and Why text agree with the marked answer and with each other (a right answer beside a wrong explanation is the fault sought). Same game list and field map as the answer audit.
2. READING-AUDIT: for the Essentials and resit-strand games and the Year 6 games, every question and feedback line: flag sentences above roughly a Year 6 reading age, rare words, and long setups that hide the maths; suggest a shorter wording for each (Jon approves wording; nothing is changed).
3. SPEC-CLAIM-AUDIT: for each listed game, compare the specification points the site claims for it (the spec map and the game's own page) with its questions, and list over-claims (a point claimed with no question that tests it) and clear omissions.
4. DIAGRAM-LABEL-AUDIT: every drawn diagram (SVG) in listed games: does it have an accessible label, and does the label say what the picture shows? Static pages read directly; generated diagrams sampled from the bank or generator.
Done when: each audit has its report and decisions.md summary, the total spend is recorded in each report, and the cap held.
Limits: the key never printed, logged or committed; no new data collection (the audits read the repo only); no paid run beyond the cap without Jon.

## REKENCORN-LINES: the Rekencorn's lines and voice in Lend Me a Fiver? (lane: cloud; tier: Shared, for the speak.js part; after #1150 merges)

What: Jon wrote and approved the lines (18 Dec 2026, 11:01-11:06). Put them in games/lend-me-a-fiver's LINES exactly as below (spoken by the device voice, so the wording is final: no changes to punctuation). Use `encourage` too: one line, in order, as each run of the game starts (before its first question). The Rekencorn speaks in a character voice: give MaffsSpeak.say an optional second argument {pitch, rate} (schools/assets/speak.js; defaults unchanged, so sums-in-disguise and some-thingies sound the same) and speak every LINES line at pitch 1.15, rate 0.9, the question and the working as now. Say the maths first, then the line, as two utterances so the voices change between them.
praise:
- High five! I have hooves, so it's more of a high clonk.
- Extra sparkles for that answer. Well counted!
- My horn just went glittery. That was brilliant.
- Five red beads. Five white beads. One clever you.
- That's right! I'm doing a happy hop.
- You counted that like a champion unicorn.
- Spot on. That's going in my sparkle jar.
- Yes! You know your fives. Fives are my favourite number.
- Correct! Even my tail is impressed.
- That's right! Can I borrow a fiver now? No? Fair enough.
- Brilliant. Give me five. Give me ten!
- You're a bead-counting superstar.
soft:
- Nearly! Let's count the beads together.
- Not quite. Count the red beads first.
- Let's look again. Five red, then count on.
- Close! Find the five, then count the rest.
- That's OK. I once counted my own hooves by mistake.
- Not this time. The beads will help us.
encourage:
- Ready? Let's count some beads.
- Here comes another one. You've got this.
- Take your time. Unicorns are never in a hurry.
- Slower but correct wins over fast and wrong, every time.
Note: the page says "Well done! " before the working on a right answer; keep it (no praise line repeats it). With no voice on the device, the lines are not shown (the start screen's note covers that), as now.
Done when: the lines are in, encourage plays at each run's start, the Rekencorn's lines use pitch 1.15 and rate 0.9 on a voice that supports them, speak.js's other callers are unchanged (their verifiers pass), and verify-lend-me-a-fiver checks that every LINES line is one of the above, verbatim.
Limits: no other wording changes; nothing sent or stored; still unlisted.

## EMAIL-ANSWERS-SPLIT: the daily email's "Questions answered" matches the Dashboard (lane: either; tier: Small)

What: Jon, 18 Dec 2026, 11:42-11:43. The daily email (docs/apps-script-endpoint.js, the OVERVIEW block, "Questions answered: " + answers.length, about line 421) counts every question_answered row, escape-room tries and Trig Wars shots included; the Dashboard's Daily Activity counts only question and puzzle games (rptCountsAnswers, line 165). Jon saw the two disagree on an escape-room-heavy day.
Change: in the email, "Questions answered" counts only rows whose kind passes rptCountsAnswers (the same rptKind lookup the Dashboard uses; no slug list), and two new lines follow it: "Escape-room attempts: N" (kind room) and, only when non-zero, "Trig Wars shots: N" (kind shot, by kind, not by slug). Nothing else in the email or the Dashboard changes.
Done when: on the same day's rows, the email's "Questions answered" equals the Dashboard's Daily Activity figure for that date; a test or the script's own self-check (whichever the file already uses) covers the three counts; the PR says that Jon must redeploy the Apps Script for it to take effect (he already owes a redeploy for the answer counts, so one redeploy covers both).
Limits: no new data collected; no change to doPost or the sheet's columns.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
