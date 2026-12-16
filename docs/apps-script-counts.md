# Answer counts: creating and deploying the counts script (Jon)

For the "N questions answered since September" lines (contract ANSWER-COUNTS, 23 Oct 2026).

**This is a new, separate Apps Script project.** Do not paste it into the analytics project (`docs/apps-script-endpoint.js`):
the point is that counting can never slow the script that records events. It only reads the Sheet, through the
**Google Sheets advanced service** (not `SpreadsheetApp`, which needs the read-and-write permission). It asks for one
permission, read-only access to your spreadsheets (Google words it "See and download your spreadsheets").
**If Google asks for anything else, stop and tell Claude which permission it named.**

Files in this repo that you paste from: `docs/apps-script-counts.js` (the code) and
`docs/apps-script-counts.appsscript.json` (the settings). Nothing in either is secret.

## 1. Get the Sheet's id

1. Open the Sheet called **MaffsGames Events** in Google Drive.
2. Look at the address bar: `https://docs.google.com/spreadsheets/d/`**`LONG_ID_HERE`**`/edit`.
3. Copy the long id between `/d/` and `/edit`.

## 2. Create the project

1. Go to <https://script.google.com> and click **New project**.
2. Click the title ("Untitled project") and rename it **MaffsGames Answer Counts**.
3. In the editor, select everything in `Code.gs` and delete it.
4. Open `docs/apps-script-counts.js` from the repo, copy all of it, and paste it into `Code.gs`.
5. Find the line `const SHEET_ID = 'PASTE_THE_SHEET_ID_HERE';` and replace the text inside the quotes with the id from step 1.
   Also check the next line, `const SHEET_NAME = 'Sheet1';`: it is the name of the **tab** at the bottom of the Sheet (the file is called
   MaffsGames Events, but its tab is `Sheet1`). If the tab has another name, put that name in the quotes.
6. Click **Save** (the disk icon).

## 3. Set the permissions and time zone (the settings file)

1. Click the **gear icon** (Project Settings) in the left column.
2. Tick **Show "appsscript.json" manifest file in editor**.
3. Click **Editor** (the `<>` icon), then click `appsscript.json` in the file list.
4. Select everything in it, delete it, and paste the whole of `docs/apps-script-counts.appsscript.json`.
   (It lists the read-only permission and switches on the Sheets service.)
5. Click **Save**.
6. **Check the Sheets service is on:** click `Code.gs`, then the **+** next to **Services** in the left column. If
   **Google Sheets API** is already listed there, do nothing. If it is not, choose **Google Sheets API**, set the
   version to **v4**, leave the identifier as `Sheets`, and click **Add**. (The settings file normally does this for you;
   the symptom of it being off is `ReferenceError: Sheets is not defined`.)

## 4. Count the school year so far (the first run)

1. In the editor, click `Code.gs`. In the function drop-down at the top choose **backfill** and click **Run**.
2. Google asks you to review permissions: **Review permissions**, choose your account, then **Advanced** →
   **Go to MaffsGames Answer Counts (unsafe)** → **Allow**. (It says "unsafe" only because you wrote the script yourself.)
   The only permission listed should be the read-only one ("See and download your spreadsheets").
   If you already granted it earlier, Google may not ask again. If the run then fails with a permissions message, click
   the **clock icon → Executions** and tell Claude the exact text.
   (Some accounts also ask to switch on the Google Sheets API in the project's Google Cloud project: **Enable** it.)
3. When it finishes, look at the **Execution log** at the bottom. The last line reads like
   `read 48210 rows in 31204 ms; last row 53901 of 53901; caught up: true`.
4. If it says `caught up: false`, click **Run** again (it carries on from where it stopped) until it says `true`.
5. **Write down for Claude:** the total number of rows and how long the first run took. (If the whole first count needed
   more than one run, say so: that is a stop condition in the contract and Claude will re-plan.)
6. Choose **preview** in the function drop-down and **Run**. The log shows the figures the site would get:
   `{"as_of":"…","since":"2026-09-01","total":…,"games":{…}}`.

## 5. Keep it up to date (a trigger, made in the editor, not in code)

1. Click the **clock icon** (Triggers) in the left column, then **Add Trigger** (bottom right).
2. Choose function **updateCounts**; deployment **Head**; event source **Time-driven**; type **Minutes timer**;
   interval **Every 5 minutes**. Click **Save**.
3. Later, open **Executions** (left column) and look at the **Duration** of an `updateCounts` run: it should be a few
   seconds at most. **Write down one duration for Claude.**

## 6. Deploy it as a web address

1. Click **Deploy** (top right) → **New deployment**.
2. Click the gear next to "Select type" → **Web app**.
3. Description: `answer counts`. **Execute as: Me.** **Who has access: Anyone.** (Anyone, because visitors' browsers
   fetch it; it returns only totals per game, nothing else.)
4. Click **Deploy**, authorise if asked, and **copy the Web app URL**. It ends in `/exec`.

## 7. Check it

1. Open the `/exec` URL in a private window. You should see JSON beginning `{"as_of":"…","since":"2026-09-01","total":…`.
2. Add `?version=1` to the address: it should show `{"version":"2026-10-23-a"}`. That is how you tell which code is live.

## 8. Tell Claude

Send: **the `/exec` URL**, the **row count and time of the first full count** (step 4), and **one `updateCounts` duration**
(step 5). Claude fills the URL into the loader and the daily job, and carries on.

## Changing the code later

Edit `Code.gs`, **Save**, then **Deploy** → **Manage deployments** → the pencil → **Version: New version** → **Deploy**.
The address stays the same. Bump `SCRIPT_VERSION` when you do, so `?version=1` shows the change landed.

## What it counts (so the page's claim is true)

- Rows whose `event` is `question_answered`, grouped by `game_slug`, for the school year: from 1 September (Europe/London)
  to the next 1 September, when the counts restart on their own.
- The event's time is the browser's `client_ts` when it is within a day of the row's arrival time, otherwise the arrival time.
- Your own play on the live site is counted. Nothing is filtered.
- `total` is the sum of every game's count, including the escape rooms (their slugs begin `escape-`).
- If a run is cut off by Google's time limit it saves its place and the next run carries on. While the first count is
  unfinished the address returns `"as_of": null`, and the site shows nothing rather than part of a count.
- The Sheet is read through the Sheets API, so a timestamp cell Sheets has turned into a date is read on the spreadsheet's
  own time zone, and a cell left as text is read as the ISO time it holds. Both give the same instant.
- Reset (only if the numbers ever look wrong): run **resetCounts**, then **backfill** until it says `caught up: true`.

## Stats (14 Nov 2026)

For the "Ugh, stats" pages (contract UGH-STATS-DATA). The same project, the same web address and the same read-only
permission; nothing new is collected. The script's one pass over the Sheet now also tallies `game_started` rows, and
`<exec URL>?stats=1` answers the figures the pages chart. Without `?stats=1` the address answers exactly as before.

### Redeploy (about ten minutes, in one sitting)

1. In the Apps Script editor, open `Code.gs` and **copy your `SHEET_ID` line** somewhere (and the `SHEET_NAME` line, if you changed it).
2. Select everything in `Code.gs`, delete it, and paste the whole of `docs/apps-script-counts.js` from the repo.
3. Put your `SHEET_ID` back in the `const SHEET_ID = '…';` line (and `SHEET_NAME`, if yours is not `Sheet1`). Click **Save**.
4. **Deploy** → **Manage deployments** → the pencil on the existing deployment → **Version: New version** → **Deploy**.
   Do not make a new deployment: the address must not change. It asks for no new permission (the GA4 tab is in the same
   spreadsheet). **If Google asks for any other permission, stop and tell Claude which one it named.**
5. In the function drop-down choose **resetCounts** and click **Run**. Then choose **backfill** and click **Run**, again
   if needed, until the log's last line says `caught up: true`. The stored counts were made before the script tallied
   starts, so everything is counted again from the start. (The script also does this by itself the first time it runs and
   finds counts with no start tallies beside them; running the two by hand makes it happen now, while you are watching.)
6. **Until backfill says `caught up: true`, the answer counts on the site are hidden**: the address answers
   `"as_of": null` meanwhile, and the site shows nothing rather than a part-count. That is typically a few minutes. The
   file on the site is not touched by this; only the homepage's live figure waits.
7. Check it, in a private window:
   - `<exec URL>?version=1` shows `{"version":"2026-11-14-a"}`.
   - `<exec URL>` shows the counts as before: `{"as_of":"…","since":"2026-09-01","total":…,"games":{…}}`.
   - `<exec URL>?stats=1` shows `{"as_of":"…","daily":[…30 dates…],"levels":[…],"hours":{"weekday":[…],"weekend":[…]},"countries":[…]}`.
     If it shows `{"error":"…"}` instead, send Claude the text: it names the fault (the usual one is the
     **GA4 country daily** tab missing or days behind; `docs/ga4-country-setup.md`). The answer counts are not affected by it.
   - Or, in the editor, run **previewStats**: the log shows the same figures without the 60-second cache.

The next run of the `answer-counts` workflow (05:40, 11:40 and 17:40 UTC, or **Run workflow** by hand) then commits
`schools/assets/ugh-stats.json` beside `answer-counts.json`. Until step 4 is done it says "stats endpoint not deployed yet"
and commits the counts alone.

### What the stats count (so the pages' claims are true)

- **Starts:** rows whose `event` is `game_started` and whose `game_slug` is not empty, by the event's time (the same rule
  as the answer counts: the browser's clock when it is within a day of arrival, else arrival), on the UK clock.
  Tallied per UK date, per date and level (a blank level is `none`) and per date and hour, and kept for the last 35 UK
  dates, one script property per date.
- **Left out:** `test_ping` rows (they are not `game_started`), and any row whose `game_slug` or level is `test` or
  `terminal-test`. Your own play on the live site is counted, as in the answer counts.
- **Levels are published as text, so they are kept plain:** a level that is not a short label of letters, digits,
  spaces and `_ . + -` (24 characters at most) is counted as `other`, and so is any level beyond the first 40 on one
  date. The Sheet's endpoint accepts any text from anyone; this stops a made-up "level" reaching a page.
- **Complete days only.** Every window ends on the day before `as_of`: today is still being played, and a part-day at
  the end of a chart reads as a fall. `daily` is the last 30 dates, oldest first, every date present; `levels` the last
  7; `hours` the last 28 (four whole weeks), Saturday and Sunday as `weekend`.
- **Countries** are GA4's `sessions` from the **GA4 country daily** tab, over 28 dates ending on the newest date the tab
  holds (GA4's figures arrive a day or so late). Blank and `(not set)` are `Unknown`. A country under 10 sessions is
  summed into `Other countries`, listed last. GA4 runs cookieless, so sessions are visits, not people (canon 1.2.1).
  If the tab's newest date is more than 3 days behind, or its columns are not date, country, activeUsers, sessions,
  engagedSessions, eventCount, `?stats=1` answers `{"error":…}` and the daily job fails rather than publish old figures.
- **Figures below 10 are hidden.** Every count from 1 to 9 is published as the text `"<10"`; 0 stays 0. In `levels`
  the hidden ones come after the published ones, in name order, so their order says nothing about their size.
- A fault in the stats never touches the answer counts: the two are fetched, checked and committed each on its own
  (`scripts/fetch-answer-counts.py`).

## 14 Nov 2026: safe tallies

Version `2026-11-14-b` (contract COUNTS-SAFE-TALLY). The same project, the same web address, the same read-only
permission. Anyone can post an event, and its `game_slug` becomes a key in the counts. A slug such as `constructor`
used to turn that count, and the total, into text, so the daily job refused the figures and every game's answer count
stopped moving until the row was deleted from the Sheet by hand; `__proto__` was silently never counted. Those names
are now counted like any other slug. For ordinary slugs the figures are unchanged, and so are `?stats=1`'s.

No reset and no backfill: the stored counts are read as they are, and the next run carries on from them.

1. Open https://script.google.com/home. Open **MaffsGames Answer Counts** (blue icon, standalone). Check the title at the top says **MaffsGames Answer Counts** before doing anything else.
2. Open `Code.gs` and find the line that starts `const SHEET_ID =`. Copy that whole line somewhere safe (and the `const SHEET_NAME =` line under it, if yours is not `Sheet1`).
3. Select everything in `Code.gs` and delete it.
4. Paste the whole of `docs/apps-script-counts.js` from the repo.
5. Replace the pasted `const SHEET_ID = 'PASTE_THE_SHEET_ID_HERE';` line with the line you copied in step 2 (and `SHEET_NAME`, if you copied it).
6. Click **Save** (the disk icon).
7. Click **Deploy** → **Manage deployments**.
8. Click the pencil on the existing deployment.
9. Set **Version** to **New version**.
10. Click **Deploy**. Do not use *New deployment*: the address must not change. If Google asks for any permission, stop and tell Claude which one it named.
11. In a private window open `<exec URL>?version=1`. It must show `{"version":"2026-11-14-b"}`.
12. Open `<exec URL>`. It shows the counts as before: `{"as_of":"…","since":"2026-09-01","total":…,"games":{…}}`, with `total` a number.
13. Open `<exec URL>?stats=1`. It shows the stats as before, beginning `{"as_of":"…","daily":[`.

The "Stats" section's check above names the earlier version, `2026-11-14-a`; after this redeploy the live one is `-b`.

## 15 Dec 2026: the last 28 days (MOST-PLAYED-28D)

The payload gains an optional `recent`: `{"days":28,"from":"yyyy-mm-dd","to":"yyyy-mm-dd","games":{slug: answers}}`, the answers per game over the 28 complete UK dates ending the day before `as_of`. The home page's Most played ranks by it and falls back to the all-time `games` when `recent` is missing or empty, so nothing changes until the script is redeployed. The same pass tallies `question_answered` per UK date and slug (one script property per date, `a:<date>`, the last 35 dates; test slugs, slugs that are not a short plain label and any slug past the 170th of a date are left out of these tallies only). The all-time counts are untouched.

Redeploy (Jon): paste `docs/apps-script-counts.js` over Code.gs, then Deploy > Manage deployments > edit the deployment > New version. The first run after it reads the Sheet again from the oldest date kept (the saved tallies do not cover `recent` yet), so run `backfill()` until the log says `caught up: true`. Check: `<exec URL>?version=1` shows `2026-12-15-a`, and `<exec URL>` ends with `"recent":{"days":28,...}`.
