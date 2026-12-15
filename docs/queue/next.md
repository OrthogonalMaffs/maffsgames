# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## In progress (home)

## EQUATLE-LB-DATE: Equatle's daily leaderboard date from the UK day (lane: home; tier: Small)

What: `games/equatle/index.html:1029` writes the daily leaderboard's date label from the device's date. Take it from `MaffsDay` (schools/assets/uk-day.js), as the rest of Equatle's daily now is.
Why: UK-DAY (#1064) moved the puzzle to the UK day; a device in another time zone still shows the wrong date over the board.
Done when: the label matches the UK date at any device time zone; a case in Equatle's verifier (or check-site's clock scan) catches a device-date label.

## FQE-PANEL: Four Quadrant Explorer's answers, feedback and Next on the grid (lane: home; tier: Medium)

What: in `games/four-quadrant-explorer/`, put the read question's four answer buttons, and after any answer the feedback line and Next, in one panel laid over the grid, on whichever edge (top or bottom; bottom if both are clear) does not cover the answer. Size the grid to the screen's height as well as its width (never under 260 px). A wrong plot keeps "The correct position was (x, y)." and adds the first matching line: swapped x and y: "You went up before you went along. x comes first: along the corridor, then up the stairs."; both signs flipped: "Both signs flipped. Negative x is left of 0, negative y is below it."; x sign only: "Right distance, wrong way along. Negative x is left of 0, positive x is right."; y sign only: "Right distance, wrong way up. Negative y is below 0, positive y is above."; anything else: "Start at (0, 0): go along to x first, then up or down to y." Jon wrote these lines; use them word for word.
Logging: every question_answered gets `question_id` ("plot:x,y", "read:x,y" or "shape:x,y") and `detail` ("tap:a,b" for a tap, "pick:" + the option's text for a read answer). Take the game off `scripts/question-id-warn.json`. Add the item to the privacy page's list: "In games where you tap a grid or pick an answer, which point was tapped or which answer was picked. Nothing typed is ever sent." Jon approved this collection on 14 Dec 2026.
Why: a Year 6 class (East Kilbride) uses it now; Next and two of the four read answers sit below the screen on a phone and on a laptop, and a wrong plot says nothing about the slip.
Done when: at 320x568, 375x667, 390x844 (normal and Aa) and 1280x720, 1366x768 the answers, feedback and Next are on screen on every question in all three banks; the verifier checks that, the five slip lines and the two log fields; the laptop known-failure entry is gone; a line on /updates/.
Limits: banks, marking, scoring, drawing and leaderboard unchanged; read and shape feedback wording unchanged. The phone-fit tool only measures the first question and does not fail a phone Next: say so in the PR, do not change the tool here.

## In progress (cloud)

## NEW-LOOK-REST: the remaining games on the cream look, in batches (lane: cloud; tier: Medium)

What: carry on NEW-LOOK-REST from where it paused (game 21 of 63, probability-pioneer). Open PRs first for the branches already pushed, Fermi Lab first (DAILY-FERMI waits on it), then the rest 4-5 games to a PR, still one game a commit. Check each game on the phone and laptop sizes as the contract says, and let phone-fit on the PR judge it.
Done when: every game listed under NOT_YET in scripts/check-theme.py is migrated, or listed in decisions.md with why not.

## END-TASK-CLOSED: the clean-up script accepts a superseded pull request (lane: home; tier: Small)

What: `scripts/end-task.py` refuses a branch whose pull request is closed, not merged, so its folder stays for ever (claude/lane-flow, #1066, carried into #1068). Let it also clean up a closed PR when its body or a comment names the PR that replaced it and that PR has merged; it still keeps its copy of data/audit/ and dist-packs/ first. Then clean up claude/lane-flow.
Done when: the selftest covers merged (as now), closed-and-replaced (cleans up) and closed with no replacement (still refuses).

## DAILY-FERMI: a daily Fermi question, sixth tile on the Daily view (lane: home; tier: Medium; take it only once cloud's Fermi Lab new-look PR has merged)

What: one Core-tier Fermi Lab question a day, the same for everyone, chosen by the UK day with `MaffsDay`, with its two-step follow-up (how an assumption changes the answer, the extra mark). A daily leaderboard ranked by how close the estimate is, using the "within ×N" factor the game already shows (to 1 d.p., smaller is better); ties broken by follow-up marks, then by who answered first; only a device's first attempt each day counts. A tile on the home page's Daily view.
Why: Jon's decisions, 13-14 Dec 2026: a starter for a Core Maths lesson.
Limits: the questions come from the Core bank as it stands; no new wording in Jon's voice (write decisions.md if a line is needed). If the leaderboard needs a Firebase rules change, it follows AGENTS.md's emulator rule and stops for Jon to deploy.

## CI-SPEED: main checks only what the pull request checked, and one full check every night (lane: cloud; tier: Shared; take it only after #1067 has merged)

What: today every push to main re-runs every check (about 6 runner-hours), even after a one-game PR whose Gate ran that game's checks minutes before. Make main's run check what the merged PR's Gate checked (the same plan from ci-deps.py), and add a scheduled full run every night that reports red by email as main's runs do. Docs-only pushes run no content checks.
Why: Jon, 14 Dec 2026: "a daily check (overnight) is an acceptable compromise, 1 day of a fault is not the end of the world."
Shared tier: Project Claude adds the seven-field contract under this item before the cloud lane reaches it.

## LAPTOP-START-FOUR: Start on screen on a laptop for four games (lane: cloud; tier: Small)

What: factor-race, like-terms-collector, formula-forge and free-daily-pizza each have their start picture above Start, so Start sits below the fold at 1280x720 or 1366x768 (docs/todo.md rows LAPTOP-START-*). Move each picture below Start as the other games do (canon §7.5.4), one game a commit, one PR; drop each game's laptop known-failure entry as it passes.

## PERCENTAGE-FLIP-ART: Percentage Flip's cover shows two cards, not one sheet (lane: cloud; tier: Small)

What: redraw the cover so the two front cards are clearly two cards (an edge, a gap or an offset), in the new look's colours. Artwork only; the game is unchanged (docs/todo.md row PERCENTAGE-FLIP-ART).

## LB-LEVELS: level tags on the leaderboard hub for every game (lane: cloud; tier: Small)

What: the hub shows no level tags for probability-paradox and bearing-blitz. Find where the hub reads a game's levels and why these two come out empty; fix it at that source so every game is read the same way, and add the case to scripts/check-leaderboard-coverage.js (docs/todo.md row LB-LEVELS). If the fix is in a shared file under schools/assets/, it is the home lane's: write decisions.md.

## ANALYTICS-RETRY-RULE: write the logging rules Jon has already ruled into the analytics rules file (lane: home; tier: Small)

What: `.claude/rules/analytics.md` gains a short section stating, as Jon ruled (13-14 Nov 2026; docs/todo.md row ANALYTICS-RETRY-RULE has the wording and sources): one question_answered per question, correct = right first time, attempts = tries; a multi-part step marked as a whole is one question (Chart Interrogator's Phase 2); "Completed" means ended, not won; and which count the Dashboard uses where a game sends more question_answered than its questions_answered. Docs only; no game or script changes. Move the row to todo-done.

## LOCAL-BROWSER-PIN: local layout measurements use CI's Playwright version, or defer to the Gate (lane: home; tier: Small)

What: docs/todo.md row LOCAL-BROWSER-PIN. A small helper (scripts/, not a Gate file) that compares the installed Playwright with requirements-ci.txt's pin and prints either "matches" or "differs: local fold figures are a guide only, the PR's phone-fit is the judge". The measuring scripts call it once at the start and print its line. One AGENTS.md line (under 300 bytes, reason in canon §12) pointing to it. When the pinned browser cannot be downloaded, the helper says so and the lane relies on the Gate.

## AA-PHONE-FOLD-ADOPT: the 30 games failing Aa on a phone adopt fold.css's Aa phone component (lane: cloud; tier: Medium)

What: canon §7.6.1 and docs/history/contracts/2026-12-10-aa-phone-fold.md: fold.css has an opt-in component (`maffs-fb-pic`, `maffs-spare` in `maffs-fb-open`, `maffs-fb-more`) that folds feedback away in Aa on a phone; It's Just Base 60, Bruv is its first adopter and the pattern. Adopt it in the 30 games on scripts/phone-fit-state.json known-failures "aa", Year 6, KS3 and GCSE games first (think-of-a-number, negative-number-line, better-value, terrible-advice, spot-the-muppet, wrong-on-the-internet, maths-court, equation-builder, word-problem-decoder, circle-theorem-spotter, quadratic-factoriser, probability-paradox, ...), 3-5 games a PR, one game a commit.
Each game: add the classes to its own feedback picture, spare options and secondary working; never hide the reason line or the answer; remove the game's Aa known-failure entries that now pass (lists only shrink); where an entry still fails, keep it with its new, lower figure from CI and say why in the PR.
Clash rule: a game still on NOT_YET in scripts/check-theme.py gets this in the same PR as its new look (NEW-LOOK-REST), not separately. fold.css itself is shared: if a game needs a change to it, write decisions.md and skip that game.
Done when: the "aa" known-failures list is empty or each remaining entry is explained in decisions.md.

## FERMI-RESULTS-FOLD: Fermi Lab's results Next above the phone fold (lane: cloud; tier: Small; after Fermi Lab's new-look PR)

What: on the results screen Next ends at 1012, 928 and 825 px at 320x568, 375x667 and 390x844 (Jon, 1 Oct 2026: above it). Fold or reorder the results so Next is on screen at those sizes in normal mode, without removing the estimate, the "within ×N" factor or the follow-up. DAILY-FERMI builds on this screen, so do it before the home lane takes DAILY-FERMI.

## GOLF-HEADER: Estimation Golf's header and scorecard on a phone (lane: cloud; tier: Small)

What: docs/todo.md row GOLF-HEADER: the compact header on a phone (fold.css's compact header, canon §7.5.7) and the scorecard footer's cells matched to its header's columns; phone fit in normal and Aa. Leave GOLF-START-ART (the start screen) alone: it waits for a decision.

## BETTER-VALUE-AA-SIDEWAYS: Better Value scrolls sideways in Aa at 320x568 (lane: either; tier: Small)

What: docs/todo.md row BETTER-VALUE-AA-SIDEWAYS. Trace it with phone-fit's own driver (the state a scripted pass doesn't reach), fix the overflow in the game, and take its entry off phone-fit-state.json's sideways/aa.

## D-BY-DX-AA-MEASURE: d by dx? Why?'s large-screen measurement finishes, so it gets its start picture (lane: either; tier: Small)

What: docs/todo.md row D-BY-DX-AA-MEASURE. Find why question 2 of pro-stage-9 in Aa at 1280x801 is "not marked" (the driver or the game), fix it, take the game off PARKED in scripts/apply-start-art.py, and run the write, the re-measure and apply-large-screen.py. If the game's marking is at fault, that is a correctness fix: say so first in the PR.

## MODULAR-BATTLE-PRESS-ALL: Modular Battle's verifier presses every option, as it claims (lane: either; tier: Small)

What: docs/todo.md row MODULAR-BATTLE-PRESS-ALL: press by value (the values read in the k = -1 call) so every option, the right one included, is pressed once per deal. Read verify-matrix-crunch.py (~108-114) and verify-boolean-blitz.py (~276-285) for the same shape and fix them in the same PR if they have it.

## PRIME-OR-COMPOSITE-START: Prime or Composite gets a start container and its cover (lane: cloud; tier: Small; once it is on the new look)

What: docs/todo.md row PRIME-OR-COMPOSITE-START, as written there. It is the most-played game with no identity (SR38-GAPS: 2,251), so its cover matters.

## FEEDBACK-FIND: a type-to-find box on the feedback page's game list (lane: cloud; tier: Small)

What: docs/todo.md row FEEDBACK-FIND: use schools/assets/search.js's matching and SYNONYMS as they are (never a second copy); the list filters as you type and says when nothing matches. If search.js needs a change to be reused, that is the home lane's: write decisions.md.

## When a lane's list is empty

Take the first "either" item not in progress. If none is left, write one line in decisions.md ("<lane> list empty") and stop: Project Claude refills the list.
