# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## OVERNIGHT: work a cloud session may do while no one is awake (kept by Project Claude; Jon, 22 Dec 2026, 11:20)

A scheduled cloud session ("MaffsGames overnight lane", 00:41 and 03:41 UK, from 23 Dec 2026) works down this list. A daytime lane may take these too; whoever starts an item first owns it.
Order: 0 RUN-START (added 23 Dec, Jon's email, 07:50); 1 PERCENTAGE-FLIP-ART; 2 AA-PHONE-FOLD-ADOPT (next batch of 3-5 games); 3 EXIT-CONTROL (next batch); 4 ANALYTICS-FIELDS (next batch); 5 EMAIL-ANSWERS-SPLIT; 6 TEST-ASSETS-LOCAL; 7 QUESTION-ID-BUILD (the pages left on scripts/question-id-warn.json; overnight lane exception, home's item).
Rules: Small or Medium items only, from this list only. Skip an item that has an open PR, a claude/ branch for it pushed in the last 24 hours, or a line under "In progress". Never a Shared item, nothing that needs Jon (listing or unlisting, wording in his voice, sign-ins, deploys, art he has not approved, data, money). A STOP IF, a decisions.md stop or the same failure after two fixes: write decisions.md, leave the branch, take the next item. Merge only with merge-pr.py --watch in the foreground; resolve a red main before new work. Each finished item leaves this list (the batch items stay until done) and gets its todo row trimmed as AGENTS.md says. End every run with one docs/handover/cloud.md entry: what merged, what stopped and why, the Record line.


## NUDGE-PHONE: Lend Me a Fiver's nudge never comes on Jon's phone (lane: cloud; tier: Shared, speak.js; after LMAF-PHONE)

What: Jon, 22 Dec 2026, 16:07, Android phone, Chrome: "the nudge didn't happen on the phone" (it works on desktop: #1199). The nudge is armed with MaffsSpeak.whenQuiet(5000, ...), which waits for speaking() to be false for 5 s in a row. speaking() (schools/assets/speak.js:160-164) is true while `playing` or `pending` or the browser's own speechSynthesis.speaking/pending is true. Two likely ways it never goes false on a phone: Chrome on Android is known to leave speechSynthesis.speaking true after speech has ended, and a recording whose `ended` event does not fire leaves `playing` true; either keeps whenQuiet waiting for ever (the fail-safe Project Claude approved in #1199, now hiding the feature).
Root cause class: shared code (speak.js) trusting state it does not own. Fix there: speaking() reports only MaffsSpeak's own work: `playing` is cleared on ended, pause, error, and by a timer of the clip's duration plus 1 s; the device voice counts only for MaffsSpeak's own utterance in flight, cleared on end or error or after a cap (text length based, at most 15 s), never the global synth.speaking. Add `?voice-debug` (no data sent or stored): a small on-screen line showing speaking(), playing, pending and the device-voice flag, so Jon can see on his phone which one sticks if it happens again.
Done when: the verifier plants (a) a synth.speaking stuck true and (b) a recording that never fires ended, and the nudge still comes 5 s after the line's real end in both; the #1199 checks still pass (no nudge while speaking, none during a tap); Gate green; Project Claude's "#N approved"; Jon hears the nudge on his phone.

## RUN-START: every new run logs game_started (Equatle showed 1 start, 16 completed: "1600%") (lane: cloud; tier: Medium; OVERNIGHT 0)

What: Jon, 23 Dec 2026, 07:50, the daily email: "equatle — 1 starts, 16 completed (1600%)". Cause found: games/equatle/index.html sends game_started only on page load (line 1077); nextFree() (line 905, the free-play "Next Puzzle" button) starts a new puzzle without game_started and without setting _ggAbandoned, while every finished puzzle sends game_completed (line 760). So one visit of 16 puzzles logs 1 start and 16 completions, and abandons after the first are lost.
Class check: any game with a second-run path (Next puzzle, Play again, Retry, a new stage from the results screen) that resets the run without game_started has the same fault. Sweep every game page (and shared run helpers) for those paths; fix each found the same way: the new run sends game_started with the same fields as the first (slug, level, mode) and re-arms the abandon flag. List every game checked and every fix in the PR.
Also add a static or browser check that fails a page where a run can start without game_started (the lane chooses the method; a plant for Equatle's old nextFree). The email's matching guard (never print over 100%; flag a game with more completions than starts as a data fault) goes in docs/apps-script-endpoint.js with the next Apps Script redeploy Jon owes (with EMAIL-ANSWERS-SPLIT): add it to that item, code only.
Done when: Equatle and every other fixed game log one game_started per run in a browser test of two runs; the check and its plant pass; the Apps Script guard is in the file; Gate green. /updates/ line only if a student sees a change (none expected). Data before the fix stays as it is: the report's Equatle starts are undercounted until then.

## REKENREK-FLAKE: verify-rekenrek.py leaves a flash timer running into the next check (lane: home; tier: Small; first, it reds main's full run)

What: main's full run 51221843428 failed on `verify-rekenrek.py --selftest` ("plant missed: a nudge that outlives a press") with no code change since the green run. Root cause (read, not proved): the enders step (line 223) calls `rk.flash(2, 2, 1)` without awaiting it; its timer ends with `api.set(0, 0)`, `set()` calls `stopNudge()`, and on a slow runner that lands after line 248's `rk.nudge(0)`, so the planted run reads [10, 0].
Class check: every unawaited flash (or other timed call) in the verifier that a later step can collide with; fix each by awaiting it or clearing it (`rk.set(0, 0)` after the flash ends) before the next step. Not rekenrek.js: the component is right (a tap during a flash is ignored, a set after it ends the nudge by design).
Done when: no timed call is left running between steps; a selftest with an artificial delay on flash's timer (e.g. a plant that slows setTimeout) still catches its plant; Gate green.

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

## AA-PHONE-FOLD-ADOPT: the 30 games failing Aa on a phone adopt fold.css's Aa phone component (lane: cloud; tier: Medium)

What: canon §7.6.1 and docs/history/contracts/2026-12-10-aa-phone-fold.md: fold.css has an opt-in component (`maffs-fb-pic`, `maffs-spare` in `maffs-fb-open`, `maffs-fb-more`) that folds feedback away in Aa on a phone; It's Just Base 60, Bruv is its first adopter and the pattern. Adopt it in the 30 games on scripts/phone-fit-state.json known-failures "aa", Year 6, KS3 and GCSE games first (think-of-a-number, negative-number-line, better-value, terrible-advice, spot-the-muppet, wrong-on-the-internet, maths-court, equation-builder, word-problem-decoder, circle-theorem-spotter, quadratic-factoriser, probability-paradox, ...), 3-5 games a PR, one game a commit.
Each game: add the classes to its own feedback picture, spare options and secondary working; never hide the reason line or the answer; remove the game's Aa known-failure entries that now pass (lists only shrink); where an entry still fails, keep it with its new, lower figure from CI and say why in the PR.
Clash rule: a game still on NOT_YET in scripts/check-theme.py gets this in the same PR as its new look (NEW-LOOK-REST), not separately. fold.css itself is shared: if a game needs a change to it, write decisions.md and skip that game.
Done when: the "aa" known-failures list is empty or each remaining entry is explained in decisions.md.

## TEST-ASSETS-LOCAL: the checks load KaTeX and the fonts from pinned copies in the repo, kept current by a check (lane: cloud, Gate files; tier: Medium; after AA-PHONE-FOLD-ADOPT)

What: Jon, 21 Dec 2026, 19:38 ("yes queue the load from repo, although we need to ensure that file is kept current"). Follows #1210: Tier 3's ERR_CONNECTION_CLOSED came from an outside file, and Just Pythag It's width fault showed only when the fonts arrived late. Checks that fetch KaTeX and Google Fonts from the internet fail on wobbles we do not control and hide timing faults by chance.
- Copies for the checks only, never served to users: the live pages keep loading KaTeX from jsdelivr and the fonts from Google, unchanged. Put the copies in one folder outside the site (for example tests/vendor/), with a manifest listing each file's source URL, version and SHA-256.
- KaTeX: every page loads katex@0.16.9 (341 references today). Vendor that exact version from npm (katex@0.16.9: katex.min.css, katex.min.js, auto-render, the fonts folder). In every browser check (Tier 1, Tier 3, phone fit, the verifiers' shared page helper), route requests to cdn.jsdelivr.net/npm/katex@<v>/ to the copy (Playwright page.route), in the one shared helper, not per script.
- Fonts: Outfit and JetBrains Mono, every weight any page asks for (today 400 to 800 Outfit, 400 to 700 JetBrains Mono; 5 different css2 URLs). Route fonts.googleapis.com/css2 to a local stylesheet built from the copies, and fonts.gstatic.com to the files. Take the files from Google itself if the lane can reach it; otherwise from the @fontsource packages on npm (the same upstream fonts), saying which in the PR.
- Kept current (Jon's condition), three ways: (1) a check fails if any page references a KaTeX version that is not the vendored one, or more than one version, so a KaTeX upgrade must update the copy in the same PR; (2) a check fails if any page asks Google for a family or weight the copy does not hold, naming it; (3) the nightly full run fetches the live KaTeX and Google files named in the manifest and compares hashes; on a difference it fails naming the file and the one command that refreshes it (a script, scripts/vendor-test-assets.py, which rewrites the copies and the manifest). Upstream unreachable in the nightly is a WARN, not a failure.
- With the copies in place, an outside request a page still makes is reported by URL; Tier 3's WARN from #1210 stays for anything else external.
Done when: the browser checks make no request to jsdelivr, googleapis or gstatic for KaTeX or the fonts (a check counts them); the three keep-current checks each have a plant they catch (a page with katex@0.16.8; a page asking for Outfit 900; a manifest hash altered); Gate and main green; the PR says how much the copies add to the repo. Limits: Gate files and the new folder only; no change to any page the public sees.

## EXIT-CONTROL: a way back to the game's start during play (lane: either; tier: Small, in batches)

What: docs/todo.md row IN-PLAY-EXIT-GAP and docs/audits/in-play-exit-gap-2026-11.md (89 games). Jon ruled (14 Dec 2026): the shared stage-exit control (schools/assets/stage-exit.js, as the Core Maths papers and the stage games use it) on every game, Essentials and the most-played first, 4-6 games a PR. A change to stage-exit.js itself is the home lane's.

## EMAIL-ANSWERS-SPLIT: the daily email's "Questions answered" matches the Dashboard (lane: either; tier: Small)

What: Jon, 18 Dec 2026, 11:42-11:43. The daily email (docs/apps-script-endpoint.js, the OVERVIEW block, "Questions answered: " + answers.length, about line 421) counts every question_answered row, escape-room tries and Trig Wars shots included; the Dashboard's Daily Activity counts only question and puzzle games (rptCountsAnswers, line 165). Jon saw the two disagree on an escape-room-heavy day.
Change: in the email, "Questions answered" counts only rows whose kind passes rptCountsAnswers (the same rptKind lookup the Dashboard uses; no slug list), and two new lines follow it: "Escape-room attempts: N" (kind room) and, only when non-zero, "Trig Wars shots: N" (kind shot, by kind, not by slug). Nothing else in the email or the Dashboard changes.
Done when: on the same day's rows, the email's "Questions answered" equals the Dashboard's Daily Activity figure for that date; a test or the script's own self-check (whichever the file already uses) covers the three counts; the PR says that Jon must redeploy the Apps Script for it to take effect (he already owes a redeploy for the answer counts, so one redeploy covers both).
Limits: no new data collected; no change to doPost or the sheet's columns.

## SCREEN-READER: every game usable with a screen reader and a keyboard (lane: cloud; tier: Shared for the check, Small batches for fixes)

What: Jon, 18 Dec 2026, 16:50. Visually impaired students use their own screen readers (VoiceOver, TalkBack, NVDA, JAWS); the site must work with them, not add its own voice. On 18 Dec only 45 of 121 game pages had an aria-live region, so on the rest a screen-reader user hears nothing when an answer is marked.
1. A new check, scripts/check-screen-reader.py (in CI, with a warn-list of pages not yet fixed that only shrinks): each game page has (a) a polite live region that receives the marking feedback ("Correct", "Not quite" and the reason), (b) an accessible name on every button and input, (c) every answer control reachable and usable by keyboard (a real button or input, or role plus tabindex plus Enter/Space handling), (d) KaTeX left on its default output, so MathML is present (no output:'html'). Selftest plants for each.
2. Fix in batches of 5-8 games a Small PR, easiest first, removing each from the warn list. Where games share the shape, fix the shared asset once.
3. canon §7.6 gains the rule with this date.
Limits: no spoken audio added for this; no visual change except focus outlines where missing; the maths is never simplified.

## UPDATES-LINES: two lines owed on /updates/ (lane: home; tier: Small)

What: Jon, 15 Dec 2026: changes students and teachers see get a line. (1) Now: a 15 Dec 2026 line for YEAR6-KS3-TAGS (#1081): Probability Pioneer, Like Terms Collector, New Shapes, Shape Shifter and Decimal Detective are now also under KS3. (2) Only after Jon has redeployed the counts Apps Script and the live counts file carries `recent` (the MOST-PLAYED-28D entry in decisions.md): a line dated that day, "Most played on the home page now shows what classes have played in the last 28 days." (1) DONE in #1090 (15 Dec 2026); only (2) remains. Rule for every lane from now: a PR that changes what a student or teacher sees adds its line in the same PR (AGENTS.md).

## WELLINGTON-LIST: list "Don't Melt the Wellington" (lane: home; tier: Shared; WAITS for Jon to play the unlisted room and say list it)

What: the room is merged unlisted (#1213) at /escape-rooms/dont-melt-the-wellington/. When Jon has played it and says list it: hub card, front-page card, sitemap url, /updates/ line, canon §11.1 State to Live, counts 15. Markup is in the last amendment of docs/handover/contracts/2026-12-21-wellington-room.md (listed versions at 425256f on claude/wellington-room). Do not start before Jon's go-ahead.

## GANTT-REBUILD: Glorious Gantt rebuilt with a verifier, then relisted (lane: either; tier: Medium; LAST: take only when it is the only item left for your lane)

What: Jon, 16 Dec 2026, 09:28: rebuild it, but only "when we're bored and have literally nothing to do"; it matters from September 2027. Unlisted since 6 Oct 2026 (todo 1.71) with 13 open findings in docs/audits/findings/glorious-gantt.yml (1 CRITICAL: node-time keys contradict the drawn network in Level 4 mode A; 7 HIGH) and no verifier; the page carries its correction notice. Before building, write "GANTT-REBUILD starting" in decisions.md: Project Claude writes the spec (generated networks whose times, critical path and floats are computed, never typed) and the seven-field contract first. Relisting stays Jon's (the 1.71 checklist).

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
