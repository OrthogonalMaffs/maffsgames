DAILY-RECORD (Project Claude, Mon 30 Nov 2026 10:20; re-checked against main 07da94b at 21:58). Cloud lane. Tier: Medium (one game page, its daily-result script and its verifier; no workflow change): merge on green with merge-pr.py.
Send: now (the cloud lane is free: VENN-DIAGRAMS-AGAIN-BUILD, #953, merged as ae9fa2d).
Recommended: Claude Code, Sonnet, effort medium. A history kept in the file the workflow already writes, one line of figures on the page, and the verifier's checks.
Jon, 30 Nov 2026 09:59-10:03: an ongoing count on MaffsCards of his win percentage and average number of rounds, with IQR and other figures once the sample is decent; average over his wins only; the extra figures from 20 deals; shown under the line about his latest play.

TASK: Keep a history of Jon's Today's deal results and show his running record on MaffsCards' Today's deal panel, directly under his latest-play line: deals played, won, win percentage and average rounds to win; from 20 deals, also the median and IQR of his winning rounds, his best game and his longest winning streak.

ROOT CAUSE: New feature; the gap is shown. scripts/set-maffscards-daily.py writes one record to games/maffscards/daily.json and overwrites it each day (write(), line 122), so no history exists and the page (games/maffscards/index.html, renderDaily from line 870) can show only today's result. The past results survive only in git: the committed versions of daily.json give, last version per date, 26 Nov lost 19, 27 Nov won 15, 29 Nov won 10, 30 Nov won 12 (28 Nov not played; 25 Nov all nulls).

CLASS CHECK: Local: one game's daily file and its panel. The history goes into the same file the maffscards-daily workflow already commits (daily.json gains a "history" field), so the workflow, the Creator sheet's Apps Script and their inputs do not change. The figures are computed in the page from that one history; nothing is stored twice.

EXACT CHANGE:
1. First commit: your lane's standing close-out of VENN-DIAGRAMS-AGAIN-BUILD (#953: merged as ae9fa2d; merge-pr.py's last line, main's check-site, phone-fit-full and pages run IDs, each confirmed from GitHub Actions), with its contract and amendment (docs/handover/contracts/2026-11-29-venn-diagrams-again-build.md and 2026-11-29-venn-diagrams-again-build-amendment-1.md) moved to docs/history/contracts/. In the same commit, save this contract verbatim as docs/handover/contracts/<date>-daily-record.md.
   Also delete the remote branch art/3-gon-line-up-start (git push origin --delete art/3-gon-line-up-start): its picture is on main since #950 (games/3-gon-line-up/assets/start.webp, sha256 d45f9b11…096c; confirm before deleting), and Jon approved its removal on 30 Nov 2026 at 12:23. Record it in cloud.md.

2. The data: games/maffscards/daily.json gains "history": a list of {"date": "YYYY-MM-DD", "result": "won" or "lost", "rounds": n}, one per date, in date order. Today's fields (date, result, rounds, line) stay exactly as they are.
   - Backfill: build the history from git (git log -p --follow games/maffscards/daily.json on your base): for each date, the last committed version's result and rounds; skip all-null versions. On main 07da94b that is exactly the four results in ROOT CAUSE; if main has a newer result by the time you start, include it and say so.

3. scripts/set-maffscards-daily.py:
   - When it writes a valid result, it reads the existing file's history (missing or unreadable: an empty list), replaces any entry with the same date (a corrected result for a day replaces it, as 29 Nov's three submissions did), adds today's, sorts by date and writes it with the record. A refused input still writes nothing.
   - check_file(): the file holds date, result, rounds, line and history; history is a list sorted by date with no date twice, each entry valid by the same rules as a record (result won or lost, rounds in range); when today's fields are not null, history's entry for that date equals them. The all-nulls file now carries "history": [].
   - --selftest gains: a second result for the same date replaces the first (one entry, the new values); a new date is added in order; a refused input leaves history untouched; a file without history (the old shape) gains a one-entry history; --check fails a history with a date twice, out of order, a bad result, rounds out of range, and a today that disagrees with its history entry.
   - The docstring says what history holds and why (DAILY-RECORD, Jon 30 Nov 2026).

4. The page, games/maffscards/index.html:
   - A new <p class="dd-record" id="ddRecord" hidden></p> directly after <p id="ddRounds" hidden></p> in the Today's deal panel, in the panel's own text style; set with textContent only.
   - From JON.history (missing or not a list: hide the line; skip any entry that fails jonToday's own checks on result and rounds), with n = deals played and w = deals won:
     - n = 0: hidden.
     - Line 1, always when n >= 1: "Jon's record: played n, won w (P%)" and, when w >= 1, ", average R rounds to win" then "."; P = round(100 w / n) to a whole number (half up); R = the mean of the winning rounds to 1 decimal place, shown without a trailing ".0" (12.3; 12). Example from the backfill: "Jon's record: played 4, won 3 (75%), average 12.3 rounds to win."
     - From n >= 20, a second sentence in the same paragraph: "Winning rounds: median M, IQR I (Q1 to Q3). Best: B rounds. Longest winning streak: S." M, Q1, Q3 from the winning rounds sorted; Q1 and Q3 are the medians of the lower and upper halves, the median itself left out of both halves when the count is odd (the method taught for GCSE); I = Q3 - Q1. Each shown to 1 decimal place without a trailing ".0". B = the fewest rounds in a win. S = the most deals won in a row in date order; a day not played neither breaks nor adds to a streak. With fewer than 4 wins among 20+ deals, leave the second sentence out.
   - The line shows on every day, played or not (it is history, not today's result). fitArt() keeps working as it does: the record line is part of the panel it measures, on no-result days too.
   - Fetch nothing new: history arrives in daily.json.
   - No analytics, no storage, nothing sent.

5. scripts/verify-maffscards.py:
   - Recompute every figure in 4 in Python from the history, independently of the page, and compare with the rendered #ddRecord text, using the page's file hook (MC.daily.file) for: no history (hidden); the backfill's four results (exactly the example line); 0 wins of 3 deals (no average); 20 deals with 15 wins (both sentences), 21 deals with 16 wins (an odd count of winning rounds, so the median is left out of both halves), and 20 deals with 3 wins (no second sentence).
   - Streaks: a case where an unplayed day falls between two wins (the streak continues) and one where a loss breaks it.
   - dailyfit: the record line with both sentences, under a 240-character line and the rounds, stays within the existing fold rules at 320x568 and 375x667, normal and Aa (the panel's Play button and the controls fitArt keeps above the fold).
   - Plants that must FAIL: a loss's rounds counted in the average; the percentage truncated instead of rounded (2 of 3 shown as 66%); the median included in both halves for an odd count; a date counted twice; an unplayed day breaking a streak.
   - The pinned stand-in files gain "history".

6. /updates/: one dated line, in plain words: "<strong><a href=\"/games/maffscards/\">MaffsCards</a>:</strong> Today's deal now shows Jon's running record against Marvin: deals played, won and his average rounds to win, with more figures once he has played 20."
   Privacy: these are Jon's own results, already shown on the page day by day; nothing about players is collected. Do not change the privacy page.

7. docs/handover/cloud.md entry. Merge on green with python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600; record its last line and main's run IDs.

DO NOT TOUCH: .github/workflows/maffscards-daily.yml; docs/apps-script-creator.md and the Creator sheet; today's fields in daily.json and how the page shows them (ddStatus, ddRounds, dayLine, dailyResult); the game, its rules, Marvin, the cards, the leaderboard and its analytics; every other game; schools/assets/; docs/todo.md; docs/handover/home.md (the home lane's SURD-SIMPLIFY-FULLY may be in flight). Never --force.

SUCCESS CONDITION: daily.json carries the backfilled history and set-maffscards-daily.py keeps it (replace by date, refused input writes nothing, --check judges it); the panel shows "Jon's record: played 4, won 3 (75%), average 12.3 rounds to win." from the backfill (or the same figures with any newer result), and both sentences correctly from 20 deals; the verifier recomputes every figure independently, catches all five plants and keeps the dailyfit rules; /updates/ has its line; the #953 close-out is in the first commit; merged with merge-pr.py; main green.

STOP IF: (0) main's games/3-gon-line-up/assets/start.webp does not have sha256 d45f9b1157f29b88cb496149f64c16e2f29d420f4d392fdaacfddd3fbb80096c: do not delete the art branch; report. (1) git history of daily.json gives results for 26-30 Nov other than those in ROOT CAUSE: report what it gives. (2) The record line cannot fit within dailyfit's rules at any size without shrinking text or the art below ART_FLOOR: report the figures. (3) Keeping the history needs a change to the workflow, its inputs or the Creator sheet. (4) A check still fails after your second fix (standing rule). (5) main is red when you come to merge: report it; never --override. (6) merge-pr.py can't reach GitHub, or a push is refused (never force). (7) Anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies: report it under "Decided for you", and never use it to override a STOP IF.
