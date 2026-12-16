# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## In progress (home)

## HC-FACTOR-SIGNS: The HC Factor's sign step says the words, the words lead, every game is balanced across the three sign cases, the one-apart trick is taught, and every round's bank is replayable (lane: either; tier: Medium; next for home, before MN-CORE)

What: Jon played The HC Factor round 6, 16 Dec 2026, 19:22-19:23. (A) "we use words. Both positive, both negative, one of each, the words need to take the focus more than the brackets." (B) "first 3 questions have all be negative C questions ... first 4 questions now": measured by Project Claude, round 6's bank (schools/assets/hc-factor-gen.js bank(6)) holds 23 one-of-each (c < 0), 9 both positive, 8 both negative; round 5's 22, 12, 6; rounds 5 and 6 have one kind each (STAGES, lines 189-190), so session() (line 319), which takes the kinds in turn, cannot balance them: the first three of a game are all c < 0 in 17% of games (20,000 simulated). Root cause of (B): the sign case is not a kind. Class: the shared generator, rounds 5 and 6 together.
1. hc-factor-gen.js: rounds 5 and 6 get three kinds, 'pos' (both positive), 'neg' (both negative), 'mix' (one of each); gen() makes a question of the asked case (choose the signs of p and r to fit, magnitudes random as now); the bank keeps at least 13 distinct of each (40 or more per round); session() then gives two of each in six, in a shuffled order. Board keys and marks unchanged.
2. Words: SIGN_OPTIONS (line 157) becomes ['Both positive', 'Both negative', 'One of each']; the reasons say the words (line 165 "so both +." / "so both −." become "so both positive." / "so both negative."; lines 175 and 177 "Two + signs ... both signs are −." / "Two − signs ... both signs are +." become "Two positive signs ... so both signs are negative." / "Two negative signs ... so both signs are positive.").
3. games/hc-factor/index.html: in each sign button the words come first and lead (bold, about 1.2rem, var(--text)); the bracket form follows, smaller and muted (lines 85-88; buildSigns about line 302 puts the name before the brackets).
4. scripts/verify-hc-factor.py: every bank meets 1's counts; every session of rounds 5 and 6 over many seeds has exactly two of each case; a planted unbalanced session is caught; strings it reads updated. The answer-lock play still taps by index.
5. The "one apart" trick (Jon, 19:24: "spotting the 1 difference between b and c is a trick we should highlight"). Round 6 (and the round 6 worked lines): when |b| and |c| differ by exactly 1, the two numbers are always 1 and |c| (no other factor pair of |c| can sum or differ to |c| +/- 1), so the feedback after the answer (right or wrong) and the worked lines add, as their first line: "Spot it: b and c are one apart (8 and 9), so the numbers are 1 and 9." with the question's own values in KaTeX, then the sign rule as now. Every round 6 question with a 1 or -1 as one of its numbers shows it; no other question does. verify-hc-factor.py checks both directions and a planted wrong trigger (a question with numbers 2 and 5 showing it) is caught.
6. Replayable banks, every round (Jon, 19:27: "this is a game that would be used a lot in lessons, this is a core skill for GCSE students"). Today every round's bank is a fixed 40 (BANK_SIZE, line 308) and a game takes 6, so two games in a row share a question about 64% of the time and a student has seen the round after about seven games. Each round's bank becomes the whole set of distinct questions its generator can make (round 1: 144; round 2: its three kinds, about 300; round 4: 171; rounds 5 and 6: 162 = 45 both positive + 45 both negative + 72 one of each), enumerated rather than sampled; where a round's set is larger than about 500 (round 3), at least 300 distinct, fixed seed. session() keeps taking the kinds in turn (and, in rounds 5 and 6, the three sign cases two each) and draws without repeats within a game. verify-hc-factor.py recomputes every question of every bank (all of them, not a sample) and states each bank's size; the 40 minimum stays the rule's floor. Board keys and marks unchanged.
Its width comes with GAME-WIDTH, not here. Unlisted: no /updates/ line.


## ANALYTICS-FIELDS: game_completed sends the rule's three fields (lane: either; tier: Small, in batches)

What: docs/todo.md row ANALYTICS-FIELDS. Jon ruled (14 Dec 2026): the rule wins: every game_completed sends score, questions_answered and questions_correct; 'accuracy' is dropped (the Sheet never stored it: docs/apps-script-endpoint.js:21). Fix the 52 games missing questions_correct in batches, and add a check so new games cannot omit it.


## QUESTION-ID-BUILD: a question_id on every question_answered, the 12 busiest pages first (lane: home; tier: Medium)

What: docs/todo.md row QUESTION-ID-BUILD and docs/audits/question-id-survey-2026-12-04.md §5. Jon approved (14 Dec 2026). First PR: the 12 high-volume pages (§5.2). A call-site id where the page already holds an item id; a marked stem (data-maffs-stem) read by analytics.js where not. Each game comes off scripts/question-id-warn.json. No new field beyond question_id (the privacy page already lists "which question was asked"). Then the rest in batches as later items.

## In progress (cloud)

## NEW-LOOK-REST: the remaining games on the cream look, in batches (lane: cloud; tier: Medium)

Added 16 Dec 2026 (Jon, GAME-WIDTH): once GAME-WIDTH's PR 1 has merged (the shared width rule in theme.css), each game you migrate drops its own .container/.panel width override and takes the shared rule, in the same commit.

What: carry on NEW-LOOK-REST from where it paused (game 21 of 63, probability-pioneer). Open PRs first for the branches already pushed (Fermi Lab is already migrated, check-theme.py:157, and DAILY-FERMI merged in #1086: nothing waits on it), then the rest 4-5 games to a PR, still one game a commit. Check each game on the phone and laptop sizes as the contract says, and let phone-fit on the PR judge it.
Done when: every game listed under NOT_YET in scripts/check-theme.py is migrated, or listed in decisions.md with why not.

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

## LEND-ME-A-FIVER: the first Mastering Number game, merged unlisted (lane: cloud; tier: Medium; as soon as MN-CORE has merged, before the next NEW-LOOK-REST batch)

What: Jon, 16 Dec 2026: "it directly impacts my daughter's education so we're doing it". Waits for MN-CORE's four PRs; then the cloud lane takes it between NEW-LOOK-REST batches.

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
LEND-ME-A-FIVER. Cloud lane, Medium tier (a new game, merged UNLISTED for Jon to play; listing stays Jon's). Send after MN-CORE's four PRs have merged (it uses MaffsRekenrek, MaffsSpeak and the levels reception, year1, year2). From Project Claude, 16 Dec 2026; Jon approved the work 17:49.
Model: Sonnet, effort high (new game; correctness of a generated bank).
Save this contract verbatim in docs/handover/contracts/ in the first commit.

TASK: Build "Lend Me a Fiver?", the first game of the Mastering Number strand (Reception, Year 1, Year 2): number composition, bonds and bridging through 10 on the shared rekenrek, questions spoken, played mainly on a classroom interactive touch screen with the whole class and then at home; merged unlisted.

ROOT CAUSE: Iona's school teaches number through the NCETM's Mastering Number programme (Reception to Year 2) on a rekenrek; MaffsGames has nothing below Year 6. Jon (16 Dec 2026) chose a new strand, a digital rekenrek, spoken questions, and this game first.

CLASS CHECK: Local: a new game page on shared components (MaffsRekenrek, MaffsSpeak, MaffsLevel, analytics) that MN-CORE built; nothing shared is changed here. If a shared component lacks something this game needs, STOP (below): it goes into the component, not into this page.

EXACT CHANGE:
1. games/lend-me-a-fiver/index.html, one page, light theme, the standard site header and footer. The rekenrek fills the space between them (16:9 landscape is the main layout; it must read from the back of a classroom: very large beads and numerals). Everything a child taps (bead rows, number track, buttons) sits in the lower two-thirds of the screen; the top holds the question picture and the stars. On a portrait phone a small turn-sideways picture shows (no words) and the game stays playable. The playing screen is built from layers, so it fits any screen shape (Jon, 16 Dec 2026, 18:17-18:24): the wall (cream, #fff7e3) and a wooden floor drawn by the page's CSS; MaffsRekenrek (its own frame) in the middle; the Rekencorn (docs/art/lend-me-a-fiver/rekencorn.png) beside the rekenrek on its left on landscape screens, above it and smaller on portrait; the window (window.png) pinned top-left and the bookshelf (bookshelf.png) pinned bottom-right, each shown only when it fits without overlapping the rekenrek, the Rekencorn or any tap target. Trim each layer's empty transparent margins and export webp in two sizes. No fixed full-scene picture in play (docs/art/lend-me-a-fiver/scene-empty-frame.png stays as a reference only).
2. Start screen: the title "Lend Me a Fiver?"; three big level buttons (Reception, Year 1, Year 2) each with a small rekenrek picture; then that level's stages as big buttons. The line "Follows the progression of the NCETM's Mastering Number programme." and, for teachers, "Use it on the classroom screen during the session, or for practice at home." No other claim about the programme; the game never calls itself Mastering Number.
3. Voice through MaffsSpeak only (local device voices, nothing sent). Every question and every feedback line is spoken; a big speaker button (picture, no words) says it again. If MaffsSpeak.available() is false, the start screen tells the adult: "This device can't read the questions aloud. Each question will appear in large text for you to read to your child, or try another device." In play the question shows in large text and the speaker button shows a cross. Nothing the child must read.
4. Answers: (A) set the rekenrek (MaffsRekenrek's one-push rule) then a big tick button; (B) tap a big numeral on a number track (0-5, 0-10 or 0-20 as the stage needs), never a keypad. Answers are matched by value (dataset.val), never by text. A teacher's "Show me" button (small, top corner) lays out the right arrangement without scoring, for class discussion.
5. Runs: 5 questions a run, drawn from the stage's items with no repeat until all are used; easiest first within a run. A right first try earns a star: the unicorn star picture (below), five slots along the top, earned ones in colour, the rest greyed (CSS filter, same image). No lives, no clock shown, logged or scored, no leaderboard and no board key. After 5: the stars, "Play again" and "Next stage".
6. Wrong answer: no buzzer, no red cross. The rekenrek moves to the right arrangement while the voice says the structure (lines below), then Next. The same item is not re-asked in that run.
7. The items, generated by tools/lend-me-a-fiver/bank.py into games/lend-me-a-fiver/bank.json (committed); every item is listed exhaustively, so each stage's bank is the complete set:
   (Stage keys, used as mode: reception r1..r6, Year 1 y1s1..y1s6, Year 2 y2s1..y2s5, in the order below.)
   RECEPTION (72): R1 Show me n, n=1..10, (A) one row for 1..10: 10. R2 How many are hiding? whole w=2..5, hidden h=1..w (the whole is said and shown, a cloth covers h beads at the right of the pushed group), answer h on track 0-5: 14. R3 How many? subitise: n=1..5 on one row, and n=2..5 split a+b across the rows with a,b>=1 (10 splits), flashed 2 s, answer on track 0-5: 15. R4 One more / one less: one more than n for n=1..9, one less than n for n=2..10, (A): 18. R5 Doubles: a and a, a=1..5, one row each, "How many altogether?" on track 0-10: 5. R6 Odd or even: n=1..10 shown with pairs(n), two picture buttons (beads all in pairs / one bead on its own): 10.
   YEAR 1 (131): y1s1 Five and a bit, ten and a bit: show me n for n=6..9 (one row) and 11..19 (top row full): 13. y1s2 Make 10: the top row shows p (p=0..10); push the rest of the row and tap how many you pushed (A then B): 11. y1s3 How many are hiding? w=6..10, h=1..w, track 0-10: 40. y1s4 Odd or even, n=1..20 with pairs(n): 20. y1s5 Two more, two less (the next or previous number of the same kind): two more than n, n=1..18; two less than n, n=3..20; (A): 36. y1s6 Odd and even parts: even w in {4,6,8,10}, make w with two even parts, and with two odd parts; odd w in {5,7,9}, make w with one odd and one even part; top row one part, bottom row the other, any correct split accepted: 11.
   YEAR 2 (140): y2s1 Bonds to 10: "p and what make 10?" p=0..10, track 0-10: 11. y2s2 Bonds to 20: p=0..20, track 0-20: 21. (y2s1 and y2s2 are separate stage buttons: Jon, Year 2 has the option of bonds to 10 or 20.) y2s3 Bridging, adding a+b with a,b in 2..9 and a+b>=11: the rekenrek shows a; push to fill the top row, then the rest on the bottom row; tap the total on track 0-20 (A then B): 36. y2s4 Bridging, taking away c-b, the inverses of y2s3 (c=a+b, answer a): take beads back to 10, then the rest: 36. y2s5 Missing number a+?=c for the y2s3 pairs, answer b on track 0-20: 36. (Totals: Reception 72, Year 1 131, Year 2 140; all above the 40-question rule; no exemption: Jon, 17:26.)
8. The character is the Rekencorn (Jon, 16 Dec 2026, 18:00): the unicorn on the stars, shown on screen (the full-body layer, item 1) beside the question and the feedback, and it is the one who speaks. Its own lines (praise, encouragement, a soft line after a wrong answer) live in one LINES table in the page, empty until Jon writes or approves them: with LINES empty it says only the maths lines below; a line from LINES is spoken AFTER the maths line, never instead of it (Jon, 14 Dec 2026: jokes never at the expense of the teaching). The game is built so filling LINES needs no other change. Spoken lines (maths): Questions: "Show me N." "How many are hiding?" (after "Here are W.") "How many?" "Show me one more than N." "Show me one less than N." "How many altogether?" "Is N odd or even?" "Show me two more than N." "Make W with two even parts." / "with two odd parts" / "with an odd part and an even part" "P and what make 10?" (or 20) "A add B." "C take away B." "A and what make C?". Feedback (right or wrong, after the beads show the answer): for 6..9 "N is five and K more."; for 11..19 "N is ten and K more."; doubles "A and A make 2A."; odd/even "N is even: every bead has a partner." / "N is odd: one bead is on its own."; bonds "P and Q make 10." (or 20); bridging "A and B: A and K make ten, and R more make C." with K and R the bridging parts; taking away "C take away B: take R to get to ten, then K more, leaves A."; otherwise "That's N." Right first try adds "Well done!" before the line.
9. Analytics via mfg(): the four standard events; game_slug 'lend-me-a-fiver'; level = MaffsLevel.resolve({slug:'lend-me-a-fiver', levels:['reception','year1','year2'], fallback:'reception'}); mode = the stage key (r1..r6, y1s1..y1s6, y2s1..y2s5); one question_answered per question (correct = right first try, attempts); game_completed at the end of a run (score = stars). No new data.
10. The art, from branch origin/art/lend-me-a-fiver (commit 206754f, which holds every file named here; bring each file onto your branch with git checkout origin/art/lend-me-a-fiver -- <path>): (a) docs/art/lend-me-a-fiver/unicorn-star.png, the star and the Rekencorn: keep it as the source and add games/lend-me-a-fiver/assets/star-256.webp and star-96.webp (transparent); (b) the cover, docs/art/covers/lend-me-a-fiver.webp (1200x630) and docs/art/covers/lend-me-a-fiver-600.webp, already in the site's cover format (bead counts checked by Project Claude and Jon), with its source docs/art/lend-me-a-fiver/cover-source.png. The game uses the cover as its start picture through scripts/apply-start-art.py like every other game (below Start); no PARKED entry.
11. scripts/verify-lend-me-a-fiver.py (in CI): regenerates the bank and compares it with bank.json; recomputes every item's answer from the bead model (counts per stage as in 7; every hidden count within the whole; every bonds pair sums to 10 or 20; every bridging item crosses 10 with the stated parts; every pairs(n) odd/even right); drives the page in the pinned browser for one run per stage (right and wrong answers, stars counted); --selftest with planted faults (a wrong bond, a bridging item that does not cross 10, a miscounted star) each caught.
12. Roster: a row in the Unlisted section (Levels "Reception, Year 1, Year 2"; Topics Number; calculator "not allowed"; description in the roster's style, with the counts and "Unlisted (contract LEND-ME-A-FIVER)"). Timer policy: the No Timer list. Help audit: the start-screen line. canon §4.3 or the coverage check's NOT_ON_HUB as unlisted games need. No /updates/ line (unlisted). docs/handover/cloud.md entry.

DO NOT TOUCH:
- schools/assets/ (MaffsRekenrek, MaffsSpeak and the level table are MN-CORE's; a missing feature is a STOP, not a local patch); index.html, /class/, the portal and the sitemap (the game stays unlisted; listing and the filter chips are Jon's call later); any leaderboard file; other games; canon §0.

SUCCESS CONDITION:
- Merged unlisted at /games/lend-me-a-fiver/; bank.json with Reception 72, Year 1 131, Year 2 140 items, every answer recomputed by the verifier in CI with its plants caught; the Gate (phone-fit included) green.
- Jon can play every stage of every level on a large landscape screen, a laptop and a phone; with no device voice the large-text path shows.

STOP IF:
- MaffsRekenrek or MaffsSpeak lacks something this game needs: write it in decisions.md for a change to the shared component; do not work around it in the page.
- Any wording beyond the maths lines in 8 is needed (Jon's voice: the Rekencorn's LINES stay empty until Jon supplies them); any item's maths is unclear.
- A check still fails after your second fix (the standing rule); a push is refused (never force).
```

## PHONE-OVERFLOW-THREE: Tax Theft, Component Crusher and Gradient Hunter stop scrolling sideways on a 320px phone (lane: cloud; tier: Small)

What: Jon, 16 Dec 2026, 18:28; the same shape as PHONE-OVERFLOW-TWO (#1112). Three LISTED games still overflow 320px at their start screens (scripts/checker-allowlist.json tier1_phone_overflow): tax-theft 484px (div.input-panel; div.payslip-panel), component-crusher 334px (div.canvas-panel; div.right-panel), gradient-hunter 327px (canvas#graphCanvas). Fix each page's own layout (panels stack, canvas scales to its container keeping its aspect ratio), keep every control reachable and the drawing readable at 320x568, remove each allowlist entry and its phone-fit-state entries in the PR that fixes it, and rewrite todo §3.9 (TODO-TRIM). Cloud lane because component-crusher and gradient-hunter are still in NOT_YET: fix those two inside their NEW-LOOK-REST batch (one PR, no second touch of the page); tax-theft (already migrated) can go any time. A /updates/ line for each. glorious-gantt's entry stays (unlisted; GANTT-REBUILD).

## FLAKE-UPLOAD: merge-pr.py re-runs an artifact-upload timeout once by itself (lane: cloud; tier: Shared; next small item between NEW-LOOK-REST batches)

What: Jon's review, 16 Dec 2026: #1109's Gate failed only because a Tier 3 shard's artifact upload timed out (its play-through passed, 36 PASS, 0 FAIL); merge-pr.py's one automatic rerun covers only start-up steps, so the home lane re-ran by hand, which AGENTS.md does not allow.

```
FLAKE-UPLOAD. Cloud lane, Shared tier (merge-pr.py is a Gate file): stop at Gate green for Project Claude's review in decisions.md. From Project Claude, 16 Dec 2026; Jon approved 19:17. Model: Sonnet, effort medium.

TASK: Let merge-pr.py's one automatic rerun also cover a job whose only failed step is an artifact upload, when every step before it passed.

ROOT CAUSE: startup_failure() (scripts/merge-pr.py, near line 869) reruns only when the failed step is one of STARTUP_STEPS (line 862: Set up job, Initialize containers, the pip install). An actions/upload-artifact timeout after a passing test step is the same kind of infrastructure failure but is judged red, so a lane must rerun by hand (16 Dec, #1109).

CLASS CHECK: Architectural: the flake rule lives in one function used by every merge; widen it there, not by a lane's habit.

EXACT CHANGE: startup_failure() (renamed only if its callers are updated in the same PR) also accepts a failed job whose first unsuccessful step uses actions/upload-artifact (identify it by the step's name as the workflow sets it; read .github/workflows to find the exact names) AND whose earlier steps all succeeded. Same one-rerun limit, same "flake: re-ran ..." line naming the step. Selftest: an upload failure after passing steps → rerun; an upload failure after a failed test step → red; a second upload failure → red; plant: the rule ignoring earlier steps, caught. Canon §7.8.3 one sentence and §12 FLAKE-UPLOAD.

DO NOT TOUCH: any other merge rule (MERGE-GUARD, SMART-GUARD, phone-fit), the workflows, docs/queue/.

SUCCESS CONDITION: selftest passes with its plant caught; a PR whose only failure is an upload timeout merges after one automatic rerun; Project Claude's approval in decisions.md; merged on green.

STOP IF: the upload step names cannot be read reliably from the run's jobs API; a check still fails after your second fix; a push is refused.
```

## GOLF-HEADER: Estimation Golf's ball goes in the hole, and its header, scorecard and a start screen (lane: cloud; tier: Small; take it between NEW-LOOK-REST batches, right after FLAKE-UPLOAD: a live game's picture contradicts its score)

What: docs/todo.md rows GOLF-HEADER and GOLF-START-ART: the compact header on a phone (fold.css's compact header, canon §7.5.7) and the scorecard footer's cells matched to its header's columns; phone fit in normal and Aa. Jon ruled GOLF-START-ART (14 Dec 2026): Golf gets a start screen holding its unused assets/start.webp, then comes out of PARKED in scripts/apply-start-art.py. Equatle and Factor Theorem stay as they are (live boards, no cover): take them off that row.

Added 16 Dec 2026 (Jon, 19:28, playing it: "hole in one, but the ball stays outside the hole? makes no sense, this is like curling friction all over again"). The ball can never reach the cup: line 876 sets its distance as 0.12 + proximity * 0.82 (at most 94% of the way, even at 0% error), and moveBall() (line 921) stops the ball's left edge at 50px from the fairway's right end while the cup (.hole-cup, about line 380) sits 22-37px from it; the ball also rides 6px above the ground (.ball bottom:6px) while the cup is at ground level. Fix (local to this page): read the cup's position from the DOM; give each scoring band (BANDS, line 730) its own resting distance from the cup, monotonic: Hole in One sinks into the cup (the ball ends centred on it and drops in), Eagle on the lip, Birdie just short, then Par, Bogey, Double, Triple each further back; never past the cup. The picture must agree with the score on every band, on a phone, a laptop and a large screen. A check that plays one shot per band and asserts the ball's final position against the cup (in the game's verifier or the play-through). A /updates/ line.

## CALC-ELEVEN: eleven games get the calculator they need (lane: cloud; tier: Small; between NEW-LOOK-REST batches, after GOLF-HEADER)

What: Jon, 16 Dec 2026, 21:41-21:42, playing SUVAT Selector: "why on earth does this game not have a calc?". 58 of 112 listed games are still "untagged" in the roster's Calculator column (canon §4.4), so they load no calculator. Jon approved these tags: scientific for suvat, normal-navigator, test-the-claim, binomial-blaster, core-maths-paper1, core-maths-paper2a, core-maths-paper2b, trig-worms, component-crusher, complex-converter; required for tax-theft. For each: the roster cell, the start-screen badge and calculator.js + keypad.js loaded and mounted (keys: 'scientific' where scientific), placed where the student needs it while answering (under the answer box, as Just Pythag It, Bruv), as scripts/check-calculator.py requires; phone-fit in normal and Aa with the calculator open. normal-navigator, binomial-blaster and complex-converter are still in NOT_YET: do those three inside their NEW-LOOK-REST batch (one touch of each page). One /updates/ line naming the games. The other 47 untagged games wait for Jon's approval of Project Claude's proposals (a later item).

## PER-PAGE-DEPS: a merge to one game stops sending every other game's PR back (lane: cloud; tier: Shared; after NEW-LOOK-REST)

What: Jon, 16 Dec 2026, 09:05, after SMART-GUARD (#1096). SMART-GUARD passes a PR over docs and queue merges, but any game merge still sends every other game's PR back: about 21 selective verifiers read every game page (fermi-lab vs equatle share 21 on ci-deps at eb67568), and most look at each page by itself. Declare, per check and audited by reading it, which ones judge each page alone, and let merge-pr.py's (a'') ignore another page's change for those only.

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
PER-PAGE-DEPS. Cloud lane, Shared tier (ci-deps.py and merge-pr.py are Gate files): stop at Gate green for Project Claude's review in docs/queue/decisions.md. After NEW-LOOK-REST. From Project Claude, 16 Dec 2026; Jon approved the item, 16 Dec 09:05.

TASK: Let a check declare that it judges each page by itself, and let merge-pr.py's (a'') count another game's or room's own files as unread by such a check, so one game's merge no longer makes every other game's PR stale.

ROOT CAUSE: ci-deps.py's dependency map (dependency_map(), scripts/ci-deps.py:377) records only which files a check reads, not whether its finding on one page can depend on another page. overlap_gate() (scripts/merge-pr.py:698) must therefore treat any shared check that reads both the PR's page and the merge's page as stale. SMART-GUARD's review (16 Dec) refused to assume per-page behaviour inside the guard (_own_game, removed) because the checks had not been audited.

CLASS CHECK: Architectural: the fact belongs to each check, declared in its own header and carried by the one map every consumer reads (the Plan and merge-pr.py), not hard-coded in the guard.

EXACT CHANGE:
1. A new "# ci-deps:" token, per-page (beside any-page, scripts/ci-deps.py:74), parsed by ci-groups' header reader; dependency_map() adds "per_page": True|False to each entry. The token only narrows merge staleness; selection by the Plan is unchanged.
2. Audit every check that reads more than one game or room page (the selective verifiers a game page selects, and the always-run checks), by reading its code. Declare per-page only where its finding on page X provably uses nothing from another game's or room's own files (no counts across pages, no uniqueness, no comparison, no totals, no listing). Anything doubtful stays undeclared. Write the audit as a table in the PR body: check, per-page yes/no, the line that decides it.
3. merge-pr.py overlap_gate(): for a check with per_page True, a merged file under games/<slug>/ or escape-rooms/<room>/ (not escape-rooms/assets/) counts only when that slug or room is one the PR itself changes. Everything else in SMART-GUARD stands: shared assets, CI files, unknown paths, run_all, unreadable reads, phone-fit.
4. Selftest: ci-deps: the token parsed, an undeclared script is per_page False. merge-pr smart_cases: a one-game PR and a merge to another game's page, all shared checks per-page: the Gate stands; the same with one shared check not per-page: stale, naming it; a per-page check and a merge to the PR's own game: stale; a per-page check and a shared asset: stale. Plants, each caught: the per_page flag ignored (always strict is not a plant; always lenient is: every check treated as per-page); a cross-page check (check-meta's duplicate-title test, scripts/check-meta.py:351-354, or the one the audit finds) wrongly declared per-page is caught by a case.
5. Canon §7.8.3 one sentence and §12 PER-PAGE-DEPS (the reason, the audit's counts); AGENTS.md unchanged unless its MERGE-GUARD line becomes untrue.

DO NOT TOUCH:
- What any check tests or how the Plan selects verifiers; phone-fit's rule; the nightly run; games, shared assets, canon §0, docs/queue/.

SUCCESS CONDITION:
- The audit table lists every check named in 2, with yes/no and the deciding line;
- after merge, a one-game PR whose Gate started before another game's merge merges without re-running when every shared check it ran is per-page, and the log names the merge passed over;
- the selftests pass with their plants; the Gate on this PR is green.

STOP IF:
- a check's per-page status cannot be settled by reading it: leave it undeclared and list it; stop only if that leaves fewer than half of the 21 shared verifiers declared (then report the list for a decision);
- the rule would pass a PR whose checks compare pages (any declared check found to read across pages);
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```

## LAPTOP-START-FOUR: Start on screen on a laptop for three games (lane: cloud; tier: Small)

What: (free-daily-pizza is already off the laptop known-failures in scripts/phone-fit-state.json, Project Claude 16 Dec: its row LAPTOP-START-FREE-DAILY-PIZZA moves to done in TODO-S1-TIDY.) factor-race, like-terms-collector and formula-forge each have their start picture above Start, so Start sits below the fold at 1280x720 or 1366x768 (docs/todo.md rows LAPTOP-START-*). Move each picture below Start as the other games do (canon §7.5.4), one game a commit, one PR; drop each game's laptop known-failure entry as it passes.

## PERCENTAGE-FLIP-ART: Percentage Flip's cover shows two cards, not one sheet (lane: cloud; tier: Small)

What: redraw the cover so the two front cards are clearly two cards (an edge, a gap or an offset), in the new look's colours. Artwork only; the game is unchanged (docs/todo.md row PERCENTAGE-FLIP-ART).

## LB-LEVELS: level tags on the leaderboard hub for every game (lane: cloud; tier: Small)

What: the hub shows no level tags for probability-paradox and bearing-blitz. Find where the hub reads a game's levels and why these two come out empty; fix it at that source so every game is read the same way, and add the case to scripts/check-leaderboard-coverage.js (docs/todo.md row LB-LEVELS). If the fix is in a shared file under schools/assets/, it is the home lane's: write decisions.md.

## AA-PHONE-FOLD-ADOPT: the 30 games failing Aa on a phone adopt fold.css's Aa phone component (lane: cloud; tier: Medium)

What: canon §7.6.1 and docs/history/contracts/2026-12-10-aa-phone-fold.md: fold.css has an opt-in component (`maffs-fb-pic`, `maffs-spare` in `maffs-fb-open`, `maffs-fb-more`) that folds feedback away in Aa on a phone; It's Just Base 60, Bruv is its first adopter and the pattern. Adopt it in the 30 games on scripts/phone-fit-state.json known-failures "aa", Year 6, KS3 and GCSE games first (think-of-a-number, negative-number-line, better-value, terrible-advice, spot-the-muppet, wrong-on-the-internet, maths-court, equation-builder, word-problem-decoder, circle-theorem-spotter, quadratic-factoriser, probability-paradox, ...), 3-5 games a PR, one game a commit.
Each game: add the classes to its own feedback picture, spare options and secondary working; never hide the reason line or the answer; remove the game's Aa known-failure entries that now pass (lists only shrink); where an entry still fails, keep it with its new, lower figure from CI and say why in the PR.
Clash rule: a game still on NOT_YET in scripts/check-theme.py gets this in the same PR as its new look (NEW-LOOK-REST), not separately. fold.css itself is shared: if a game needs a change to it, write decisions.md and skip that game.
Done when: the "aa" known-failures list is empty or each remaining entry is explained in decisions.md.

## BETTER-VALUE-AA-SIDEWAYS: Better Value scrolls sideways in Aa at 320x568 (lane: either; tier: Small)

What: docs/todo.md row BETTER-VALUE-AA-SIDEWAYS. Trace it with phone-fit's own driver (the state a scripted pass doesn't reach), fix the overflow in the game, and take its entry off phone-fit-state.json's sideways/aa.

## D-BY-DX-AA-MEASURE: d by dx? Why?'s large-screen measurement finishes, so it gets its start picture (lane: either; tier: Small)

What: docs/todo.md row D-BY-DX-AA-MEASURE. Find why question 2 of pro-stage-9 in Aa at 1280x801 is "not marked" (the driver or the game), fix it, take the game off PARKED in scripts/apply-start-art.py, and run the write, the re-measure and apply-large-screen.py. If the game's marking is at fault, that is a correctness fix: say so first in the PR.

## PRIME-OR-COMPOSITE-START: Prime or Composite gets a start container and its cover (lane: cloud; tier: Small; once it is on the new look)

What: docs/todo.md row PRIME-OR-COMPOSITE-START, as written there. It is the most-played game with no identity (SR38-GAPS: 2,251), so its cover matters.

## FEEDBACK-FIND: a type-to-find box on the feedback page's game list (lane: cloud; tier: Small)

What: docs/todo.md row FEEDBACK-FIND: use schools/assets/search.js's matching and SYNONYMS as they are (never a second copy); the list filters as you type and says when nothing matches. If search.js needs a change to be reused, that is the home lane's: write decisions.md.

## REGRESSION-RUMBLE-DATA: regenerate its scenarios so r, the sums and the scatter always agree (lane: cloud; tier: Medium)

What: regression-rumble is withdrawn (todo §1.26): its verifier finds 62 faults in 37 of 40 scenarios. Jon ruled (14 Dec 2026): generate each scenario's points (a fixed seed per scenario, keeping its context, n, rough slope and strength), then compute r, the sums, the regression line and every answer from those points, never stored separately. The verifier recomputes everything from the points. It stays withdrawn: relisting is canon SR-21 after this, and Jon plays it first (write decisions.md when it is green).

## TRUTH-BUSTER-LEVELS: Truth Buster gets a level picker (lane: cloud; tier: Medium)

What: Jon ruled (14 Dec 2026): sessions by level, KS3/GCSE, A-Level and Beyond the curriculum, each with its own leaderboard, and a Mixed option kept (today's session, logged as level 'all' as now). Each statement's tier is in its bank; a level's session draws only its tier. Logged level is the resolved level (R10).

## BEST-KEY-PER-LEVEL: one personal best per level in six games (lane: cloud; tier: Small)

What: docs/todo.md row BEST-KEY-PER-LEVEL (percentage-flip, prime-factorisation, factor-race, index-laws, log-laws, trig-worms). Jon ruled (14 Dec 2026): a best per level ('<key>_' + level, fraction-equivalence's pattern), and a student's existing shared best is carried over once to the level they last played (if the game stores it; else the game's default level), then the old key is left alone. One PR, one game a commit.

## PRIME-OR-COMPOSITE-FOUNDATION: a Foundation level, 2 to 100, then Essentials (lane: cloud; tier: Medium; with PRIME-OR-COMPOSITE-START)

What: docs/todo.md row 3.17. Jon ruled (14 Dec 2026): a Foundation level with numbers 2 to 100; then add the game to SUITE in scripts/check-resit-page.py and a card on /essentials/ in the same PR. Own leaderboard for the new level. Do it with PRIME-OR-COMPOSITE-START.

## MONEY-UNITS: show the money unit at the answer box (lane: cloud; tier: Small)

What: docs/todo.md row MONEY-THOUSANDS. Jon ruled (14 Dec 2026): the number asked for is unchanged, and the unit shows at the box: '£ [ ] k' for thousands, '£ [ ] ×100' or the game's own '(£100s)' wording beside it for hundreds, '[ ] p' for pence. The games and items are listed in the row; the escape rooms (shared engine.js) are the home lane's: write decisions.md for those.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## ANSWER-AUDIT-WIDEN: the answer audit on the remaining listed games (lane: home; tier: Medium)

What: Jon ruled (14 Dec 2026): run the 29 Nov answer audit (docs/audits/answer-audit-2026-11-29.md, its method and scripts) on the remaining listed games with banks, a few games a PR. Any disagreement or unclear answer goes in decisions.md for Project Claude first; nothing in a bank changes in these PRs.

## SIX-SEVENS-GOLD: the lit cells on Six Sevens, Bruv's grid pop again (lane: cloud; tier: Small)

What: Jon, 15 Dec 2026: "gold on cream doesn't give us the pop we once had on the grid". games/six-sevens-bruv/index.html:70 lights a learned fact with --gold-soft (a 14% tint), which nearly vanishes on cream. Make a lit cell a solid fill: background var(--gold-hi) (#e8b84b), text var(--on-gold), border var(--gold-ink); keep the flash keyframes (:72) ending on the new fill, not the tint. Check contrast with check-contrast.py --only six-sevens-bruv (text at 4.5:1, the cell edge against cream at 3:1) and phone fit as usual. Nothing else in the game changes. Then send Jon the link to look.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
