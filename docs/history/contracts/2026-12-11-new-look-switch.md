# NEW-LOOK-SWITCH (Project Claude, 11 Dec 2026), verbatim

NEW-LOOK-SWITCH. Cloud lane, in a fresh session. Tier: Shared. It works on its own branch, new-look-switch, cut from origin/new-look now, and merges into new-look after D3 (the home lane is joining D3 now). This task does not merge anything to main: that is Jon's "merge" of PR #1034 afterwards. Send: now. Checked against origin/new-look at b70fa9c on 11 Dec, 18:40.
From Project Claude. Jon, 11 Dec 2026, 18:30: "yes indeed, lets get them both rolling", for the switch-over preparation on the cloud lane alongside the next games batch on the home lane, so the new look can go live this weekend.
Recommended: Claude Code, Sonnet, medium effort.
Context: read docs/canon.md §3.1 (:405–415) and §7.5 to §7.5.2 (:1417–1540); read docs/todo.md's head (:1–30) for its row format; read schools/assets/theme.css's header and contrast table, site.css's token table (:1–90) and site-footer.css's header. Do not read games or pages.

TASK: Make PR #1034 ready for Jon's "merge".
- Canon describes the new look as built: one cream palette for every game, the new tokens and their measured contrast, site.css for the front pages, and an ink footer.
- docs/todo.md records the work left over from the build.
- main's changes since the freeze are merged into new-look.
- PR #1034's description summarises the switch-over for Jon.

ROOT CAUSE: Shown on b70fa9c. The branch changes the site's look, but canon still describes the old one:
- §7.5 (:1444–1450): "A light or a dark palette, set by the rule below", with A-Level/Core/L3/L4 games dark (Jon's 2 Oct ruling). Jon reversed this on 11 Dec 2026 (09:44, "yes change the rule"): every game is light/cream. check-theme.py's palette() already gives light for every level (C1b).
- §7.5 (:1466–1495): the old light (--bg #f8fafc, --text #1a2744) and dark palettes. theme.css now holds the cream set and its measured table (C1).
- §7.5 (:1471–1473): "The light palette sits beside the portal: white surfaces, navy #1a2744 text … The portal keeps its own stylesheet". The front pages now share schools/assets/site.css (tasks A, B1, B2).
- §7.5.2 (:1526): "a fixed navy (#1a2744) bar". The footer is now ink #211c19 (B1). Its height and markup are unchanged.
- §3.1 (:405–415): the level colours. site.css darkened them for contrast (task A); canon must match site.css.
AGENTS.md and CLAUDE.md name no palette (checked), so they need no change.

CLASS CHECK: Architectural. Canon is the single description of the platform; the change is made once, where it lives, by updating the sections that describe the look rather than adding a note beside them. It records Jon's dated rulings as canon does. The leftover work goes in the single backlog (docs/todo.md), not in a handover.

EXACT CHANGE:
0. Pull. Create new-look-switch from origin/new-look, and save this contract verbatim to docs/handover/contracts/2026-12-11-new-look-switch.md.
1. canon §7.5:
   - replace the palette rule with: every game takes data-theme="light" (Jon's ruling, 11 Dec 2026, reversing 2 Oct). Keep the derivation note that palette() in check-theme.py is the only copy, and that an unknown level still fails CI;
   - replace both token and contrast tables with theme.css's cream table, copied from theme.css with its measurement date;
   - replace the "portal keeps its own stylesheet" sentence: the front pages share schools/assets/site.css (its tokens: paper, white, cream, ink, muted, line, line-strong, yellow, tomato, teal and the level colours), and games use theme.css;
   - keep "Each game keeps its own --accent" and add: a game's own colours are deepened within their hue to pass on cream (text 4.5:1, meaningful graphics 3:1), as tasks C1b, C1c and D1–D3 did;
   - keep the age-neutral wording rules, the no-emoji-in-h1 rule, SR-38 and the child-look paragraph unchanged.
2. canon §7.5.1: keep it; add that the NOT_YET games keep their own look until each is migrated, in the order of answers played. State how many are left on new-look when you write it, and say they are listed in check-theme.py.
3. canon §7.5.2: the bar is ink #211c19 with paper links; nothing else changes.
4. canon §3.1: the level colours become site.css's values, with their contrast as site.css records it.
5. docs/todo.md: add one row per item below, in the file's own format, in the section its priority puts it. Each item is Jon's decision or a finding from the build; quote nothing personal.
   - NEW-LOOK-REST: the games still on NOT_YET, migrated per game in order of answers played, as D1–D3 did.
   - SR38-AUDIT: list every game whose levels require a personality (SR-38) and mark which have one. Order by priority audience (grade 1–3 and Foundation first). Known gaps: unit-converter and formula-plug-in. Jon: "VERY dull, we have some work to do when we unfreeze", 11 Dec.
   - DAILY-TWO: two more daily games, so the home page's Daily view fills a 3×2 grid: Fermi Lab's daily question (Jon: "a good starter for a core maths lesson") and a daily maths brain teaser card, with 60 original teasers to start (Jon, 11 Dec).
   - FEEDBACK-FIND: a type-to-find box on the feedback page's game list, using the shared search rule (Jon, 11 Dec).
   - INVITE-SELFTEST: check-teacher-invite.py's selftest plants faults into estimation-golf's literal --ink/--cream names. Plant into a test copy instead, then drop Golf's two alias tokens.
   - FQE-POINT: verify-four-quadrant-explorer.py hard-codes the point pixel #6366f1. Read the colour from the token instead.
   - GOLF-HEADER: Estimation Golf's spaced-capitals header block takes about a sixth of a phone screen. Golf's scorecard footer also has 5 cells under a 4-column header.
   - LB-LEVELS: leaderboards shows no level tags for probability-paradox and bearing-blitz. Find where it reads levels.
   - MOST-PLAYED-28D: the home page's Most played uses all-time counts. A 28-day version needs the counts Apps Script to return recent per-game counts (Jon redeploys).
   - SEARCH-MINING: use filter_applied's search text with n=0 to add real misspellings and other names to search.js's SYNONYMS.
   - PERCENTAGE-FLIP-ART: the cover's front two cards read as one sheet; redraw them as distinct cards.
6. Merge origin/main into new-look-switch. Main has only correctness fixes since the freeze. Report each conflict and how you resolved it. If a conflict touches a game's maths or a check's rule, stop and report instead.
7. After the home lane has merged D3 into new-look (docs/handover/home.md records it, or origin/new-look contains new-look-d3-clean's head): merge origin/new-look into new-look-switch, push, fast-forward new-look to it, and push. Then wait for PR #1034's Gate (pending counts as running).
8. Update PR #1034's description: what the switch-over changes (look, finder, search, rooms, pages, migrated games and the answer share they cover); what stays old (the NOT_YET games); and that it needs Jon's "merge". Report: the commits, the Gate result, the conflicts from step 6, and the new NOT_YET count. Close-out in docs/handover/cloud.md, kept short.

DO NOT TOUCH:
- check-theme.py (it already holds the rule);
- any game, room, page or stylesheet;
- canon outside §3.1 and §7.5–§7.5.2;
- AGENTS.md and CLAUDE.md;
- Gate registration lines and timings files;
- main (no merge: Jon merges #1034).

SUCCESS CONDITION:
- Canon §3.1 and §7.5–§7.5.2 describe the site as built on new-look, with Jon's 11 Dec ruling recorded.
- The eleven todo rows are in.
- main's changes are merged in.
- new-look carries this after D3, and PR #1034's Gate is green.
- PR #1034's description is ready for Jon.

STOP IF:
- a main-merge conflict touches a game's maths or a check's rule;
- canon elsewhere contradicts the new look in a way that needs more than §3.1/§7.5–§7.5.2 (report the lines);
- D3 has not reached new-look (wait at step 7);
- a check still fails after your second fix (the standing rule);
- a push is refused (never force);
- anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies.
Thank you.
