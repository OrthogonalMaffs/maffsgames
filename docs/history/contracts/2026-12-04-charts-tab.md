CHARTS-TAB — home lane. Medium tier.

TASK: Move every Dashboard chart onto a new "Charts" tab, so Jon sees all six by switching tab instead of scrolling the Dashboard.

ROOT CAUSE: rebuildDashboard (docs/apps-script-endpoint.js :909) anchors each chart beside its own table on the Dashboard tab: Top Games at :993, Accuracy by Game at :1019, the four trend charts at :1089-1102 beside the 30-day table, about row 267. The charts Jon reads most are the furthest down a tab some 300 rows long, and rowBelowChart (:1135) pads the tables apart to make room for charts.

CLASS CHECK: Not a bug class; a layout change confined to one file. Every Dashboard chart is already built by one helper, dashChart (:1117), so the change goes there and to one new tab helper, not chart by chart: dashChart is given the sheet to draw on, and all six calls pass the Charts tab.

EXACT CHANGE (docs/apps-script-endpoint.js and scripts/test-apps-script-report.py only):
0. Close-out, first commit: record #997's merge (1eb3dc7, merge-pr.py, main runs check-site 47387532220, phone-fit-full 47387532282, pages 47387533308, main green 17:45 UTC) in docs/handover/home.md, and move docs/handover/contracts/2026-12-04-feedback-teaches-survey.md to docs/history/contracts/, per the standing close-out rule.
1. New constant CHARTS_TAB = 'Charts' beside TREND_TAB (:1144).
2. New function rptChartsTab(ss, dash): finds the tab with rptSheetNamed (:1216, safe when two runs overlap). Only when it has to make the tab, it puts it directly after the Dashboard tab (insertSheet with the name and dash.getIndex()); a tab that already exists is never moved, so Jon's tab order stands. If the overlap recovery path finds the tab, it uses it where it is. Each run removes every chart on it and clears it, as the Dashboard is. Tab colour as the Dashboard's.
3. Charts tab layout, fixed positions, independent of table lengths:
   - A1 holds one line: "Charts — rebuilt daily from the Dashboard and Trend data tabs. Tables and exact figures are on those tabs." Charts start below it.
   - Then the four trend charts in the same two-by-two grid as now (Games Started 30-day | Games Started 90-day; Questions Answered 30-day | Questions Answered 90-day), same sizes (TREND_CHART_W/H), colours, line widths and columns.
   - Directly below that grid: Top Games — Last 7 Days, with Accuracy by Game beside it, same sizes and options as now.
4. Chart data ranges unchanged: they still point at the Dashboard tables and the Trend data tab (cross-tab ranges, as the 90-day charts already do).
5. The Dashboard keeps every table and loses every chart: remove the rowBelowChart padding that existed only for charts, so sections sit one blank row apart. Delete rowBelowChart and any constant left unused (no dead code).
6. dashChart takes the sheet to draw on; newChart( still appears once in the file.
7. Bump SCRIPT_VERSION to 2026-12-04-c (or the next free letter that day).
8. scripts/test-apps-script-report.py: the fake spreadsheet records which sheet each chart is inserted on and the index a tab is made at. Add checks: all six charts on Charts and none on Dashboard; a missing Charts tab is made at the index after Dashboard; an existing one is not moved; an overlapping run (the existing racing fixture) still completes. Keep every existing check passing, changing only those that assert chart positions on the Dashboard.

DO NOT TOUCH: the email report and its content; sendDailyReport's order (email first, then dashboard); table contents, headings and number formats; the Trend data tab; chart titles, colours, sizes and options; GA4 sections; doPost, doGet beyond SCRIPT_VERSION, and the Sheet's columns; any game or site file; Firebase. Do not delete, recreate or reorder any existing tab.

SUCCESS CONDITION: test-apps-script-report.py passes with the new checks; Gate green; merged via merge-pr.py (Medium tier). The report ends with Jon's live steps, written for him to take one at a time: in Code.gs press Ctrl+A then Delete so the editor is empty, paste the raw file once, set REPORT_EMAIL on line 15, save with no error; run testDashboard once and note its time; check a Charts tab sits after Dashboard with six charts and the Dashboard has none; Deploy > Manage deployments > pencil on the existing deployment > Version: New version > Deploy (never New deployment); open the /exec URL and check it shows the new SCRIPT_VERSION.

STOP IF: a chart's data cannot be referenced from another tab; the test harness cannot tell which sheet a chart sits on without a rewrite; the change needs any file other than the two named plus the close-out files; anything would delete, recreate or move an existing tab.

---

CHARTS-TAB (Amendment 1) — home lane. Medium tier.

TASK: Move every Dashboard chart onto a new "Charts" tab, so Jon sees all six by switching tab instead of scrolling the Dashboard; and make the Dashboard say so when a 7-day answer table is empty, in the same words as the email.

ROOT CAUSE: (1) rebuildDashboard (docs/apps-script-endpoint.js :909) anchors each chart beside its own table on the Dashboard tab: Top Games at :993, Accuracy by Game at :1019, the four trend charts at :1089-1102 beside the 30-day table, about row 267. The charts Jon reads most are the furthest down a tab some 300 rows long, and rowBelowChart (:1135) pads the tables apart to make room for charts. (2) The email's empty-state lines are written inline in rptEmailText (:245 games, :250 hardest, :257 rooms) and never reach the Dashboard, so an empty Dashboard table shows only its header (Hardest Questions, 4 Dec: header, then the decode line, no rows, no explanation). The Dashboard also prints the decode line unconditionally (:1039) where the email prints it only with rows (:255). The comment at :228 says these lines are shared so the two say the same thing; these three are not.

CLASS CHECK: (1) Not a bug class: a layout change, and every Dashboard chart is already built by one helper, dashChart (:1117), so the change goes there and to one new tab helper, not chart by chart. (2) Is a bug class: the same gap (empty-state line in the email only) appears in three sections (Accuracy by Game, Hardest Questions, Escape Rooms). Fix at the shared layer: one line function per section beside rptKindsLine/rptShotsLine (:229-234), called by both rptEmailText and rebuildDashboard, not three Dashboard patches.

EXACT CHANGE (docs/apps-script-endpoint.js and scripts/test-apps-script-report.py only):
0. Close-out, first commit: record #997's merge (1eb3dc7, merge-pr.py, main runs check-site 47387532220, phone-fit-full 47387532282, pages 47387533308, main green 17:45 UTC) in docs/handover/home.md, and move docs/handover/contracts/2026-12-04-feedback-teaches-survey.md to docs/history/contracts/, per the standing close-out rule.
1. New constant CHARTS_TAB = 'Charts' beside TREND_TAB (:1144).
2. New function rptChartsTab(ss, dash): finds the tab with rptSheetNamed (:1216, safe when two runs overlap). Only when it has to make the tab, it puts it directly after the Dashboard tab (insertSheet with the name and dash.getIndex()); a tab that already exists is never moved, so Jon's tab order stands. If the overlap recovery path finds the tab, it uses it where it is. Each run removes every chart on it and clears it, as the Dashboard is. Tab colour as the Dashboard's.
3. Charts tab layout, fixed positions, independent of table lengths:
   - A1 holds one line: "Charts — rebuilt daily from the Dashboard and Trend data tabs. Tables and exact figures are on those tabs." Charts start below it.
   - Then the four trend charts in the same two-by-two grid as now (Games Started 30-day | Games Started 90-day; Questions Answered 30-day | Questions Answered 90-day), same sizes (TREND_CHART_W/H), colours, line widths and columns.
   - Directly below that grid: Top Games — Last 7 Days, with Accuracy by Game beside it, same sizes and options as now. A chart skipped for want of data (the existing guards at :992 and :1016) leaves its slot empty; nothing else moves.
4. Chart data ranges unchanged: they still point at the Dashboard tables and the Trend data tab (cross-tab ranges, as the 90-day charts already do).
5. The Dashboard keeps every table and loses every chart: remove the rowBelowChart padding that existed only for charts, so sections sit one blank row apart. Delete rowBelowChart and any constant left unused (no dead code).
6. dashChart takes the sheet to draw on; newChart( still appears once in the file.
7. Empty-state lines, shared: add rptGamesEmptyLine(rep), rptHardestEmptyLine(rep), rptRoomsEmptyLine(rep) and rptDecodeLine(rep) beside rptShotsLine (:232). Each returns its current email text ('None reached ' + RPT_MIN_GAME_ANSWERS + ' answers.', 'None reached ' + RPT_MIN_QUESTION_ATTEMPTS + ' attempts.', 'None played.', 'Decode an id: python scripts/decode-question-ids.py <game> --id <id>') when it applies, and '' otherwise (decode line: only when rep.hardest has rows). rptEmailText (:245, :250, :255, :257) and rebuildDashboard's three tables (:1008, :1034-1039, :953) both use them; the Dashboard writes a non-empty line with rptLine (:408) where the rows would be. The email's text is unchanged.
8. Bump SCRIPT_VERSION to 2026-12-04-c (or the next free letter that day).
9. scripts/test-apps-script-report.py: the fake spreadsheet records which sheet each chart is inserted on and the index a tab is made at. Add checks: all six charts on Charts and none on Dashboard; a missing Charts tab is made at the index after Dashboard; an existing one is not moved; an overlapping run (the existing racing fixture) still completes; with no question ids, no question games and no rooms in the week, the Dashboard shows each empty-state line and no decode line, and the email text is byte-identical to before the change for the same fixture. Keep every existing check passing, changing only those that assert chart positions on the Dashboard.

DO NOT TOUCH: the email report's wording and order; sendDailyReport's order (email first, then dashboard); table contents with rows, headings and number formats; the Trend data tab; chart titles, colours, sizes and options; GA4 sections and their own "None this week." lines (:659, :698, :802); doPost, doGet beyond SCRIPT_VERSION, and the Sheet's columns; RPT_MIN_* thresholds; any game or site file; Firebase. Do not delete, recreate or reorder any existing tab.

SUCCESS CONDITION: test-apps-script-report.py passes with the new checks; Gate green; merged via merge-pr.py (Medium tier). The report ends with Jon's live steps, written for him to take one at a time: in Code.gs press Ctrl+A then Delete so the editor is empty, paste the raw file once, set REPORT_EMAIL on line 15, save with no error; run testDashboard once and note its time; check a Charts tab sits after Dashboard with six charts, the Dashboard has none, and Hardest Questions reads "None reached 10 attempts." if still empty; Deploy > Manage deployments > pencil on the existing deployment > Version: New version > Deploy (never New deployment); open the /exec URL and check it shows the new SCRIPT_VERSION.

STOP IF: a chart's data cannot be referenced from another tab; the test harness cannot tell which sheet a chart sits on without a rewrite; the email text would change for any fixture; the change needs any file other than the two named plus the close-out files; anything would delete, recreate or move an existing tab.
