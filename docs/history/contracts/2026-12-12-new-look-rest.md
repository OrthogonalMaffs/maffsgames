NEW-LOOK-REST. Home lane, after /clear. Send: now. The cloud lane is running MEASURE-ERRORS (scripts/measure-phone-fit.py, check-contrast.py, survey-tap-targets.py, docs/handover/cloud.md, docs/history/contracts/); nothing below touches those files. Drafted against main at 45ec1bb, 12 Dec 2026, 14:05.
From Project Claude. Jon, 12 Dec 2026, 13:56: "yes lets get the rest looking all creamy please". Work through the whole list without pausing between games; Jon checks them later from the links.
Recommended: Claude Code, Sonnet, medium effort (the same per-game method as NEW-LOOK-D1 to D4, repeated).
Context: read scripts/check-theme.py's docstring and lists, schools/assets/theme.css's light tokens, and games/unit-converter/index.html :1-70 as the worked example. Read each game only as far as its styles and the places its colours are drawn.

Hello, and thank you. The new look went live this morning (PR #1034, e9e49bf). 49 games are cream; 65 still wear the old look beside them.

TASK: Move every game still on check-theme.py's NOT_YET list (two excepted, below) onto the shared theme in cream, one game per PR to main, in order of answers played, merging each yourself on green with scripts/merge-pr.py and carrying on to the next without waiting for Jon.

ROOT CAUSE: Shown on 45ec1bb. scripts/check-theme.py lists 65 games on NOT_YET (from :138). They style themselves in the old look, so since the switch-over they sit beside 49 cream games on the live site. todo row NEW-LOOK-REST owns this, with this method: one game per PR, never by sweep, in order of answers played, own hues deepened to pass on cream, phone fit re-measured in normal and Aa mode.

CLASS CHECK: Local, per game. The shared route (theme.css plus MIGRATED) already exists and is proven on 49 games; canon says migration is per game, never by sweep. Nothing shared changes. A fault found in a shared file is reported, not fixed here.

THE ORDER: schools/assets/answer-counts.json "games" counts, highest first, among the slugs on NOT_YET when you start. At 45ec1bb the first twelve are: core-maths-paper1 228, given-that 219, higher-power 211, decimal-detective 206, formula-unlocked 202, graph-transformer 172, terrible-advice 169, linear-equation-solver 164, core-maths-paper2b 150, truth-buster 146, maths-court 146, wrong-on-the-internet 126. Compute the full order once at the start and write it into docs/handover/home.md. Ties: alphabetical.
EXCEPTED (leave on NOT_YET, untouched): graph-sketcher (GRAPH-SKETCHER-REDESIGN) and curling-friction (CURLING-FRICTION-REBUILD). Both are unlisted and due a full rebuild, so the rebuild brings them to cream.

EXACT CHANGE:
0. Pull main. Save this contract verbatim to docs/handover/contracts/2026-12-12-new-look-rest.md. In docs/handover/home.md, add the order and a progress line updated after every merge (game, PR, merge commit). After a /clear, read that line and carry on from the next game.
For each game, on its own branch from current main (new-look-rest-<slug>):
1. Link THEME_LINK, set data-theme="light", remove the game's own Google Fonts links, and point font-family at the theme tokens.
2. Delete the base-token definitions and map game-local names onto the base tokens. Where a game's script reads an old name, keep it as a local alias of the base token.
3. Keep every hue the game has, deepened to pass on cream:
   - text at 4.5:1;
   - meaningful lines, edges, fills and icons at 3:1;
   - --on-<name> tokens for text on filled controls;
   - tints by color-mix;
   - no hex outside :root, and no new hues;
   - canvas colours read from tokens through getComputedStyle, with no logic change.
4. Move the game from NOT_YET to MIGRATED. check-theme.py and check-contrast.py --only <slug> must pass.
5. Large-screen games (data/large-screen.json): re-measure with measure-large-screen.py --only and apply-large-screen.py; never hand-edit the data.
6. Run measure-phone-fit.py --only <slug> in normal and --aa mode, and compare with the untouched page:
   - Normal mode must not change.
   - If Aa no longer fits, tighten only that game's Aa rules.
   - A known-failure entry the check calls stale may be removed (lists only shrink).
7. Keep any colour a verifier hard-codes, if it still passes, and report it.
8. Commit with the old -> new map and ratios in the message. Run the personal-details scan on added lines, and open the PR to main.
9. Merge on green with scripts/merge-pr.py. While a PR's Gate runs you may start the next game's branch. Rebase it on main after the merge. A check-theme.py list clash resolves as: every migrated slug in MIGRATED, none left in NOT_YET.
10. When the list is done (or every remaining game is skipped), close out in docs/handover/home.md: short, and pointing to the per-game PRs. Report to Jon:
   - the games done, with PR numbers;
   - the games skipped and why;
   - any verifier-held colours;
   - each game's live link, https://maffsgames.co.uk/games/<slug>/, so he can play them later.

DO NOT TOUCH:
- each game's questions, answers, explanations, lines, behaviour, timings, layout outside its own Aa phone rules, leaderboards and analytics;
- the two excepted games, and games already on MIGRATED;
- theme.css, site.css, index.html, engine.css and every shared stylesheet;
- check-theme.py's rules (only its two lists change), and every check's logic;
- scripts/measure-phone-fit.py, check-contrast.py, survey-tap-targets.py, docs/handover/cloud.md and docs/history/contracts/ (the cloud lane's MEASURE-ERRORS);
- canon and AGENTS.md;
- Gate registration lines and timings files.

SUCCESS CONDITION:
- Every NOT_YET game except the two excepted ones and any skipped ones is in MIGRATED, cream, with its own hues kept and every pair measured.
- Each game is merged to main in its own PR, with main's runs green.
- home.md carries the order, the progress and the close-out.
- Jon has the links.

STOP IF, per game (skip that game, leave it on NOT_YET, record why in home.md and the report, and carry on with the next):
- a colour cannot pass within its own hue;
- passing a check needs a change to a game's behaviour, text or layout beyond its own Aa phone rules;
- a canvas game needs logic changes;
- a check still fails after your second fix (the standing rule).
STOP IF, whole task (report and wait):
- three games in a row are skipped. Something shared is wrong;
- main's runs go red after one of your merges;
- a failure appears in a check MEASURE-ERRORS is changing (contrast, phone fit). It may come from the cloud lane's work, so report it and don't patch the check;
- a push is refused (never force);
- anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies.

Thank you very much.

Closed: 16 Dec 2026, batches #1114, #1117, #1118, #1119, #1121 and batch 6 (cloud lane); graph-sketcher and curling-friction stay on NOT_YET by exception.
