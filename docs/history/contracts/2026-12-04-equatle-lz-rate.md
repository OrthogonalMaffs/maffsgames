EQUATLE-LZ-RATE. Cloud lane A. Tier: Small: merge on green with merge-pr.py (no hold); Project Claude reviews after merge. Send: now (WEBKIT-SMOKE #1000 squash-merged as ad391d1; main run 47402242555 GREEN). Branch from origin/main (165483e or later). Home lane: FIRST-ANSWER (#1001: schools/assets/analytics.js, docs/apps-script-endpoint.js, scripts/test-apps-script-report.py, scripts/check-first-answer.py, docs/canon.md) is waiting for merge. No shared files except docs/handover/*.md and docs/todo.md (keep both sides when merging main in). check-first-answer.py plays Equatle: do not edit it; if it fails on your branch, STOP.
From Project Claude; Jon, 4 Dec 2026 18:02 ("when I built it I wanted the occasional puzzle which used a leading zero (04), but as I've played it with students it seem to happen the majority of times ... It should be possible not inevitable"), 18:06 ("1 in 10 seems reasonable, both free play and daily use please.").
Recommended: Claude Code, Sonnet, medium effort. One game's target pick and its own verifier; the bank and the marking are unchanged.

TASK: Make Equatle's target a puzzle with a leading zero 1 time in 10, in the daily puzzle and in Free Play, without removing any equation from the bank.

ROOT CAUSE: Shown (Project Claude ran getBank() from games/equatle/index.html:420-577 at c7b09e5 in Node; lines unchanged at 165483e): 9,630 of the 23,399 bank equations (41.2%) contain a number written with a leading zero (4,113 on the left side, 6,116 in the answer, 599 both), and dailyTarget() (:620-625) and freeTarget() (:626-634) pick uniformly from the whole bank, so 41% of targets have one (151 of 2026's 365 dailies). Two sources: the padding helpers p2/p3 (:426-427) give every short answer a leading zero (70.4% of '=' at index 4 entries, e.g. D+DD=0DD), and the deliberate 0D loops (:463-476, :489-510, :553-566) add whole families the size of the ordinary ones. Nothing weights the pick.

CLASS CHECK: Local. The bank generator and the pick belong to Equatle alone (no other page calls getBank/dailyTarget/freeTarget: grep shows only games/free-daily-pizza's unrelated element id "dailyTarget"). The fix is in this page's pick, not in the bank: every equation stays reachable, which is Jon's "possible, not inevitable".

EXACT CHANGE:
0. Close-out of WEBKIT-SMOKE (#1000) in your first commit, per AGENTS.md's cloud close-out rule (docs/handover/contracts/2026-12-04-webkit-smoke.md to docs/history/contracts/; lane A's cloud.md entry: squash commit ad391d1, merge route merge-pr.py, main's runs on ad391d1 confirmed with gh api (check-site 47402242555 and its phone-fit-full and pages runs); if any is red or unconfirmable, STOP before step 1). In the same commit save this contract verbatim as docs/handover/contracts/2026-12-04-equatle-lz-rate.md.
1. games/equatle/index.html:
   a. One constant near CONFIG (:599): LZ_RATE = 0.1, commented "share of targets with a leading zero (Jon, 4 Dec 2026: 1 in 10)".
   b. A leading-zero test: an equation has one when any number token in it (a maximal run of digits) has length >= 2 and starts with '0'. Split the bank once, after getBank(), into two arrays in bank order: the entries with one and the entries without. Cache them as the bank is cached.
   c. dailyTarget(): same seed (yyyymmdd) and same srng; first draw r1 chooses the pool (r1 < LZ_RATE: leading-zero pool, else the other); second draw r2 picks pool[Math.min(pool.length - 1, Math.floor(r2 * pool.length))] (srng can return exactly 1).
   d. freeTarget(): Math.random() < LZ_RATE chooses the pool; the existing history rule (eq_hist, last 50, fall back when 10 or fewer remain) then applies within that pool. No other change to it.
   e. The comment block :404-418 gets one line saying how often a leading-zero target is picked and where the rate is set.
   Nothing else on the page changes. How to Play's leading-zero line (:329) stays: leading zeros remain legal guesses.
2. scripts/verify-equatle.py:
   a. daily_ref (:153): recompute as in 1c (two draws of the same generator; the pools split here independently by the rule in 1b, written in Python, bank order kept). The 34 dates check stays, against the new reference.
   b. New bank checks: the two pools partition the bank exactly (sizes add up, no entry in both), and the page's own split equals this file's.
   c. New Free Play check: 5,000 calls of freeTarget() with eq_hist removed before each call; the leading-zero share must be between 8% and 12% (expected 10%, standard error 0.42 points). Also report the daily share over every date of 2027 (expected about 37 of 365), as information only, not asserted.
   d. Update the docstring and the ci-shards header line's description to say the rate is checked.
   e. Two new PLANTS (:901): the daily pick reverted to uniform over the whole bank (must fail 2a), and LZ_RATE set to 0.4 (must fail 2c). Both must be caught.
3. docs/todo.md: none unless a row names this; if one does, close it.
4. Lane A's cloud.md entry; merge on green.

DO NOT TOUCH: the bank generator (getBank's loops, p2/p3, add(), the bank shuffle and its seed 20250101); validate(), states(), checkHard() and the marking; How to Play's text; the puzzle number (pnum, finding equatle-t2-002 stays open); the result-of-0 finding (equatle-t2-001); leaderboards and Firebase; analytics; every other game; shared assets; scripts/check-first-answer.py and the WebKit smoke check; Gate registration lines and timings files; docs/audits/REGISTER.md (generated); the home lane's files.

SUCCESS CONDITION: WEBKIT-SMOKE closed out; verify-equatle.py passes on the page, including the new pool, daily and Free Play checks, and both new plants are caught; Free Play's measured leading-zero share is 8-12%; the 2027 daily share is reported in the PR and cloud.md; every equation in the bank is still a possible target; the Gate (including WebKit smoke and, once merged, check-first-answer) is green; merged on green; cloud.md entry written.

STOP IF: WEBKIT-SMOKE's main runs are red or unconfirmable; the two pools do not partition the bank; any existing Equatle check other than the daily-pick reference would need changing or loosening to pass (report the check and its message); the change needs a shared file; the measured Free Play share is outside 8-12% with the code as specified (report it, do not tune the rate).

AMENDMENT 1 (Jon, 4 Dec 2026, answering the lane's stop: step 1c as written gave leading-zero dailies in whole months, all of Feb-Apr 2027, because the first draw from consecutive yyyymmdd seeds rises almost linearly):
"Option 1: discard draw 1, draw 2 chooses the pool, draw 3 the entry. Also add to verify-equatle.py a daily spread check over every date of 2026 to 2029 (each year 25 to 50 leading-zero days, no run of more than 4 in a row; report the counts), and a third plant that takes the pool from draw 1, which that check must catch."
