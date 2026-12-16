NEW-LOOK-REST-CLOUD. Cloud lane. Send: now (the home lane is idle until Jon is home; nothing else is running). Drafted against main at ea73420, 14 Dec 2026, 08:55.
From Project Claude. Jon, 12 Dec 2026, 13:56: "yes lets get the rest looking all creamy please". The home lane did 13 of 63 and stopped after #1054; the cloud lane carries on from game 14. Work through the list without pausing between games; Jon checks them later from the links.
Recommended: Claude Code, Sonnet, medium effort (the same per-game method as the 13 already merged, repeated).
Context: read docs/handover/contracts/2026-12-12-new-look-rest.md (the method; this contract changes only the lane, the starting point and where progress is kept), scripts/check-theme.py's docstring and lists, schools/assets/theme.css's light tokens, and games/unit-converter/index.html :1-70 as the worked example. Read each game only as far as its styles and the places its colours are drawn.

Hello, and thank you. Please take over the cream migration from the home lane.

TASK: Close out #1055, then move every game left on check-theme.py's NOT_YET list (two excepted) onto the shared theme in cream, one game per PR to main, in the order already written in docs/handover/home.md, merging each yourself on green with scripts/merge-pr.py and carrying on to the next without waiting for Jon.

ROOT CAUSE: Shown on ea73420. scripts/check-theme.py's NOT_YET list (from :151) holds 52 games, 50 of them due for migration; they style themselves in the old look and sit beside the cream games on the live site. todo row NEW-LOOK-REST (docs/todo.md:137) owns this. The home lane's progress line (docs/handover/home.md, NEW-LOOK-REST entry) records 12 merged plus quadratic-factoriser in flight; quadratic-factoriser merged as 3ee138d (#1054) and is in MIGRATED (check-theme.py:149). The home lane is not available while Jon is at work.

CLASS CHECK: Local, per game. The shared route (theme.css plus MIGRATED) exists and is proven on every migrated game; canon says migration is per game, never by sweep. Nothing shared changes. A fault found in a shared file is reported, not fixed here.

THE ORDER: the list in docs/handover/home.md's NEW-LOOK-REST entry ("Order"), from bearing-blitz onwards: bearing-blitz, integration-duel, differentiation-duel, shape-shifter, word-problem-decoder, ... stat-attack. Use that order as written; do not recompute it from today's counts (they have moved since; keeping one order avoids two lists).
EXCEPTED (leave on NOT_YET, untouched): graph-sketcher (GRAPH-SKETCHER-REDESIGN) and curling-friction (CURLING-FRICTION-REBUILD).

EXACT CHANGE:
0. Close-out, first commit, on the first game's branch (standing rule of 10 Nov): move docs/handover/contracts/2026-12-13-fermi-arrow.md to docs/history/contracts/; in docs/handover/cloud.md's FERMI-ARROW entry record the merge (#1055, ab6a260, merge-pr.py) and main's run IDs on ab6a260 with their results, looked up with gh api. Save this contract verbatim to docs/handover/contracts/2026-12-14-new-look-rest-cloud.md in the same commit.
1. In docs/handover/cloud.md add a NEW-LOOK-REST entry (newest first): "taken over from the home lane at game 14, Jon 14 Dec; order as in home.md", and a Progress line (game, PR, merge commit, main's run result) updated after every merge. A fresh cloud session reads that line and carries on from the next game. Do not edit docs/handover/home.md (the home lane's file).
For each game, on its own branch from current main (claude/new-look-rest-<slug>):
2. Link THEME_LINK, set data-theme="light", remove the game's own Google Fonts links, and point font-family at the theme tokens.
3. Delete the base-token definitions and map game-local names onto the base tokens. Where a game's script reads an old name, keep it as a local alias of the base token.
4. Keep every hue the game has, deepened to pass on cream:
   - text at 4.5:1;
   - meaningful lines, edges, fills and icons at 3:1;
   - --on-<name> tokens for text on filled controls;
   - tints by color-mix;
   - no hex outside :root, and no new hues;
   - canvas colours read from tokens through getComputedStyle, with no logic change.
5. Move the game from NOT_YET to MIGRATED (comment "# migrated <date> (contract NEW-LOOK-REST)", as at :149). check-theme.py and check-contrast.py --only <slug> must pass.
6. Large-screen games (data/large-screen.json): re-measure with measure-large-screen.py --only and apply-large-screen.py; never hand-edit the data.
7. Run measure-phone-fit.py --only <slug> in normal and --aa mode with playwright 1.63.0 (requirements-ci.txt:5), and compare with the untouched page:
   - Normal mode must not change.
   - If Aa no longer fits, tighten only that game's Aa rules.
   - A known-failure entry the check calls stale may be removed (lists only shrink).
   - Where the container's result and the Gate's differ, the Gate decides.
8. Keep any colour a verifier hard-codes, if it still passes, and report it.
9. Commit with the old -> new map and ratios in the message. Run the personal-details scan on added lines, and open the PR to main.
10. Merge on green with python scripts/merge-pr.py <n> --watch --wait 3600, and watch main's run on the merge commit. While a PR's Gate runs you may start the next game's branch; rebase it on main after the merge. A check-theme.py list clash resolves as: every migrated slug in MIGRATED, none left in NOT_YET.
11. When the list is done (or every remaining game is skipped), in the last game's PR: move both contract files (2026-12-12-new-look-rest.md and 2026-12-14-new-look-rest-cloud.md) to docs/history/contracts/, and apply TODO-TRIM to row NEW-LOOK-REST (the whole row to docs/history/todo-done.md if nothing is owed; otherwise the row rewritten to the skipped games only). Close out in cloud.md: short, pointing to the per-game PRs. Report to Jon:
   - the games done, with PR numbers;
   - the games skipped and why;
   - any verifier-held colours;
   - each game's live link, https://maffsgames.co.uk/games/<slug>/, so he can play them later.

DO NOT TOUCH:
- each game's questions, answers, explanations, lines, behaviour, timings, layout outside its own Aa phone rules, leaderboards and analytics;
- the two excepted games, and games already on MIGRATED;
- theme.css, site.css, index.html, engine.css and every shared stylesheet in schools/assets/;
- check-theme.py's rules (only its two lists change), and every check's logic;
- docs/handover/home.md (the home lane's file);
- docs/todo.md, except row NEW-LOOK-REST in step 11;
- canon and AGENTS.md;
- Gate registration lines and timings files.

SUCCESS CONDITION:
- #1055 closed out in the first commit (contract moved, merge and main's runs recorded).
- Every NOT_YET game except the two excepted ones and any skipped ones is in MIGRATED, cream, with its own hues kept and every pair measured.
- Each game merged to main in its own PR, with main's runs green.
- cloud.md carries the takeover, the progress line and the close-out; both contracts in history; row NEW-LOOK-REST trimmed.
- Jon has the links.

STOP IF, per game (skip that game, leave it on NOT_YET, record why in cloud.md and the report, and carry on with the next):
- a colour cannot pass within its own hue;
- passing a check needs a change to a game's behaviour, text or layout beyond its own Aa phone rules;
- a canvas game needs logic changes;
- a check still fails after your second fix (the standing rule).
STOP IF, whole task (report and wait):
- main's run on ab6a260 is red, or cannot be confirmed with gh api (before any game's work);
- a claude/new-look-rest-* branch or open PR from the home lane exists for a game you are about to start: skip to the next game and report it;
- three games in a row are skipped: something shared is wrong;
- main's runs go red after one of your merges;
- a push is refused (never force);
- anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies.

Thank you very much.

Closed: 16 Dec 2026, batches #1114, #1117, #1118, #1119, #1121 and batch 6 (cloud lane); graph-sketcher and curling-friction stay on NOT_YET by exception.
