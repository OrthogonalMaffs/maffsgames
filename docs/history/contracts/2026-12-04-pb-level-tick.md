PB-LEVEL-TICK. Cloud lane B (the session that built PROPORTION-TOPIC, #988). Tier: Small: merge on green with merge-pr.py (no hold). Send: now (#988 squash-merged as e1b963e; merge-pr.py's last line "main e1b963e run 47319026736: GREEN"). Branch from origin/main (d205afe or later). Lane A may be running GRAVITY-RULE; no shared files except docs/handover/cloud.md (your own entry; keep both sides when merging main in).
From Project Claude's review of #988, 4 Dec 2026 10:33-10:35; Jon, 10:35 ("yes please"), 10:53 (the Start-fold part dropped after his GA4 data: 320 x 568 is 3 of 3,990 users).
Recommended: Claude Code, Sonnet, medium effort. One page: the selected level shown by more than colour.

TASK: On Proportion Blaster's start screen, show the selected level by a tick and aria-pressed, as #988's topic buttons already do.

ROOT CAUSE: Shown (main d205afe): games/proportion-blaster/index.html:42 styles .level-btn.active by colour alone; :44 gives only .topic-btn.active a tick (content '\2713\00a0'); the level buttons (:119 onwards) carry no aria-pressed, while the topic buttons (:123-124) do.

CLASS CHECK: Local to this page's start screen. The same colour-only selected state may exist in other grandfathered games; do not fix them here: add a docs/todo.md row "SELECTED-NOT-COLOUR" (sweep for option/level buttons whose selected state is colour only), naming Proportion Blaster as fixed.

EXACT CHANGE:
0. Close-out of PROPORTION-TOPIC (#988) in your first commit, per AGENTS.md's cloud close-out rule: move docs/handover/contracts/2026-12-04-proportion-topic.md to docs/history/contracts/; record in your cloud.md entry: #988 squash-merged as e1b963e by merge-pr.py, exit 0; main runs check-site 47319026736 and its phone-fit-full and pages runs on e1b963e (confirm each with gh api); its Record line as #988's lane reported it.
1. Level buttons: the selected level shows the same tick as the selected topic (extend the :44 rule to .level-btn.active) and every level button carries aria-pressed true/false, kept in step when the level changes by click or by ?level=.
2. scripts/verify-proportion-blaster.py: assert the tick and aria-pressed on the selected level after a click and after ?level=alevel; a plant caught: the level tick or aria-pressed missing.
3. docs/todo.md: the SELECTED-NOT-COLOUR row. No /updates/ line.
4. cloud.md entry; merge on green with merge-pr.py (merge origin/main in first if main has gained checks).

DO NOT TOUCH: the start screen's spacing and description (the 320 x 568 Start fold is not being worked on); the bank, tags, draw, ?topic= and ?level= behaviour, boards and labels; schools/assets/; other games; Gate registration lines and timings files; lane A's files (games/force-resolver, games/curling-friction, games/moments-master, games/suvat, canon).

SUCCESS CONDITION: The selected level shown by tick and aria-pressed; verifier passes with the plant caught; todo row written; PROPORTION-TOPIC closed out; merged on green; cloud.md entry written.

STOP IF: #988's main runs are red or unconfirmable; the change needs a shared file.
