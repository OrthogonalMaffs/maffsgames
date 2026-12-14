# Next: the ordered work list

Each item is a title line, then a plain-English brief of about ten lines (what to do, why, done when, limits):

    ## <ID>: <one line> (lane: home|cloud|either; tier: Small|Medium|Shared)

A lane takes the first item for its lane and, in the same direct commit, moves it under "## In progress (<lane>)". It deletes the item from this file when its PR merges.

## In progress (home)

## In progress (cloud)

## FQE-PANEL: Four Quadrant Explorer's answers, feedback and Next on the grid (lane: home; tier: Medium)

What: in `games/four-quadrant-explorer/`, put the read question's four answer buttons, and after any answer the feedback line and Next, in one panel laid over the grid, on whichever edge (top or bottom; bottom if both are clear) does not cover the answer. Size the grid to the screen's height as well as its width (never under 260 px). A wrong plot keeps "The correct position was (x, y)." and adds the first matching line: swapped x and y: "You went up before you went along. x comes first: along the corridor, then up the stairs."; both signs flipped: "Both signs flipped. Negative x is left of 0, negative y is below it."; x sign only: "Right distance, wrong way along. Negative x is left of 0, positive x is right."; y sign only: "Right distance, wrong way up. Negative y is below 0, positive y is above."; anything else: "Start at (0, 0): go along to x first, then up or down to y." Jon wrote these lines; use them word for word.
Logging: every question_answered gets `question_id` ("plot:x,y", "read:x,y" or "shape:x,y") and `detail` ("tap:a,b" for a tap, "pick:" + the option's text for a read answer). Take the game off `scripts/question-id-warn.json`. Add the item to the privacy page's list: "In games where you tap a grid or pick an answer, which point was tapped or which answer was picked. Nothing typed is ever sent." Jon approved this collection on 14 Dec 2026.
Why: a Year 6 class (East Kilbride) uses it now; Next and two of the four read answers sit below the screen on a phone and on a laptop, and a wrong plot says nothing about the slip.
Done when: at 320x568, 375x667, 390x844 (normal and Aa) and 1280x720, 1366x768 the answers, feedback and Next are on screen on every question in all three banks; the verifier checks that, the five slip lines and the two log fields; the laptop known-failure entry is gone; a line on /updates/.
Limits: banks, marking, scoring, drawing and leaderboard unchanged; read and shape feedback wording unchanged. The phone-fit tool only measures the first question and does not fail a phone Next: say so in the PR, do not change the tool here.

## EQUATLE-LB-DATE: Equatle's daily leaderboard date from the UK day (lane: home; tier: Small)

What: `games/equatle/index.html:1029` writes the daily leaderboard's date label from the device's date. Take it from `MaffsDay` (schools/assets/uk-day.js), as the rest of Equatle's daily now is.
Why: UK-DAY (#1064) moved the puzzle to the UK day; a device in another time zone still shows the wrong date over the board.
Done when: the label matches the UK date at any device time zone; a case in Equatle's verifier (or check-site's clock scan) catches a device-date label.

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

## NEW-LOOK-REST: the remaining games on the cream look, in batches (lane: cloud; tier: Medium)

What: carry on NEW-LOOK-REST from where it paused (game 21 of 63, probability-pioneer). Open PRs first for the branches already pushed, Fermi Lab first (DAILY-FERMI waits on it), then the rest 4-5 games to a PR, still one game a commit. Check each game on the phone and laptop sizes as the contract says, and let phone-fit on the PR judge it.
Done when: every game listed under NOT_YET in scripts/check-theme.py is migrated, or listed in decisions.md with why not.

## LAPTOP-START-FOUR: Start on screen on a laptop for four games (lane: cloud; tier: Small)

What: factor-race, like-terms-collector, formula-forge and free-daily-pizza each have their start picture above Start, so Start sits below the fold at 1280x720 or 1366x768 (docs/todo.md rows LAPTOP-START-*). Move each picture below Start as the other games do (canon §7.5.4), one game a commit, one PR; drop each game's laptop known-failure entry as it passes.

## PERCENTAGE-FLIP-ART: Percentage Flip's cover shows two cards, not one sheet (lane: cloud; tier: Small)

What: redraw the cover so the two front cards are clearly two cards (an edge, a gap or an offset), in the new look's colours. Artwork only; the game is unchanged (docs/todo.md row PERCENTAGE-FLIP-ART).

## LB-LEVELS: level tags on the leaderboard hub for every game (lane: cloud; tier: Small)

What: the hub shows no level tags for probability-paradox and bearing-blitz. Find where the hub reads a game's levels and why these two come out empty; fix it at that source so every game is read the same way, and add the case to scripts/check-leaderboard-coverage.js (docs/todo.md row LB-LEVELS). If the fix is in a shared file under schools/assets/, it is the home lane's: write decisions.md.
