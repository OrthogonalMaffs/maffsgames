UGH-PLANT-FIXED (Project Claude, Sun 13 Dec 2026, 21:00). Hello, and thank you for stopping exactly where step 4 said, please.
Model: Sonnet, effort medium (one plant made independent of live data, plus a short survey).
LANE: home. START: now, before #1054. One PR, branched from current origin/main. Tier: Small.
JON'S OVERRIDE (written and dated, for this PR only): "Jon, 13 Dec 2026, 20:56: override for UGH-PLANT-FIXED only. Main is red solely because check-ugh-stats.py's plant 'a GCSE game as game 2' depends on the live answer counts; this PR fixes it." Use it exactly as: python -X utf8 scripts/merge-pr.py <n> --override "Jon, 13 Dec 2026, 20:56: override for UGH-PLANT-FIXED only; main red solely from check-ugh-stats.py's data-dependent plant, which this PR fixes" --watch. It waives only the red-main check: this PR's own Gate must be green. It does not cover #1054 or any other PR.

TASK: Make check-ugh-stats.py's selftest plant "a GCSE game as game 2" bite whatever the live answer counts say, so main goes green and stays green; report any other plant with the same weakness.

ROOT CAUSE: The plant (scripts/check-ugh-stats.py:1075-1077) removes small(k) from the game-2 filter in ugh-stats/half-our-games/index.html:257 and expects QUIZ to fail. It is run against the repo's own schools/assets/answer-counts.json. The list at :257 is sorted fewest answers first, so the plant only bites when, without the filter, a non-small (e.g. GCSE) game would sort first. The counts update every few minutes, and with the 20:20 counts the plant passes ("passed, but must fail", run 49159381239). With 9f49c65's counts the same selftest passes 13/13. #1053 is not involved.

CLASS CHECK: Yes, a class: a selftest plant whose result depends on data that changes without a code change can turn main red at random. Fix it where it lives for this plant (give the plant its own fixed counts), and survey the rest of the class (report only).

EXACT CHANGE: 1. Give the plant "a GCSE game as game 2" a fixed COUNTS entry so it fails on today's counts and on 9f49c65's. 2. Check every other plant run against "the repo's files" for the same dependence; fix any in the same way; list each in the PR body. 3. Survey only: other selftests that read auto-recorded files inside a plant, listed in the PR body and docs/handover/home.md. 4. Docstring: one sentence that plants never depend on live counts. 5. Merge with the override; watch main's run on the merge commit; then merge #1054 (no override) and carry on from bearing-blitz, one game at a time.

DO NOT TOUCH: ugh-stats/ pages and data files; schools/assets/answer-counts.json; merge-pr.py; .github/workflows/; any other script beyond reading it; the override for any other PR.

SUCCESS CONDITION: check-ugh-stats.py --selftest passes 13/13 on current main's counts and on 9f49c65's; the PR merges with the override; main's run on its merge commit is green; #1054 then merges without an override; the survey list is in the PR body and home.md.

STOP IF: main's run after this merge is red for any other reason; the plant cannot be made to bite with a fixed COUNTS entry alone; any check fails twice with the same reading after a fix.
