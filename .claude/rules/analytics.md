# Analytics — Dual Logging (GA4 + Google Sheets)

All 91 games send events to both GA4 and a Google Sheets backend via the `mfg()` wrapper function.

## Infrastructure
- GA4 cookieless mode (`G-992JLHLP2D`) — no cookies, GDPR/PECR compliant
- Google Sheets backend via Apps Script — raw event-level data, no sampling
- Shared wrapper: `schools/assets/analytics.js` — loaded on every game via `<script>` tag
- GA4's tag is loaded only by `analytics.js`, and only on the live host (12 Oct 2026, GA4-LIVE-ONLY): pages carry no gtag snippet. Data before that date includes test traffic (800×600); crawlers still reach GA4 (filtering them is a separate decision). Canon §1.1.
- Apps Script code: `docs/apps-script-endpoint.js` — includes daily email report + Dashboard charts
- Daily report emails to Jon (owner) at 7am UK time

## Usage
Call `mfg()` instead of `gtag('event',...)`. The wrapper sends to both GA4 and Sheets.

## Events — Required on ALL Games

```js
mfg('game_started', { game_slug: 'slug', level: currentLevel, mode: selectedMode });
mfg('question_answered', { game_slug: 'slug', level: currentLevel, question_index: n, correct: bool });
mfg('game_completed', { game_slug: 'slug', level: currentLevel, score: n, questions_answered: n, questions_correct: n });
mfg('personal_best_set', { game_slug: 'slug', level: currentLevel, score: n, previous_best: n });
```

Abandon tracking handled automatically by `analytics.js` on `pagehide`: a started game whose page is left
unfinished, once; never a tab switch that comes back (Jon, 11 Oct 2026; canon §1.3 has the trade-off).

## Portal events — root `index.html` only, not games

```js
mfg('filter_applied',     { level, topic, fresh, search_used, search_length, search_query,
                            result_count, trigger, filter_type, filter_value });
mfg('game_card_clicked',  { level, topic, fresh, search_used, search_length, search_query,
                            result_count, game_slug, section, filter_type, filter_value });
```

`trigger` is `level` | `topic` | `fresh` | `search` | `reset` (sent when a typed search is emptied; Jon, 29 Sep 2026) | `clear` (the one click on "Clear the filters to see N games", which empties the chips and keeps the words; SEARCH-DEMAND, 29 Dec 2026). `fresh` is sent when the New and updated view tab is chosen (a lesson tile sends `search`). With several
chips pressed, `level` and `topic` are comma lists (`all` when none); `fresh` is true while the New and updated
view is showing and nothing is filtered. Search is debounced 1000 ms and only sends when the trimmed query
changed. `section` is the name of the view a card was in (`Most played`, `Daily`, `New and updated`,
`All games`), or `Results` while a filter or search is active. `result_count` is the number `applyFilters()` already
computed (`exactCount`, 0 for a fuzzy-only search) — never recount.

**`filter_value` exists because the Sheets endpoint drops unknown keys.** `doPost` writes a fixed
column list, so of everything above only `event`, `game_slug` and `level` would reach the sheet.
`filter_type`/`filter_value` are reserved columns nothing else writes, so the state is packed in,
in exactly this key order:

```
v1|level=<level>;topic=<topic>;fresh=0|1;su=0|1;sl=<search_length>;q=<search_query>;n=<result_count>
```

`filter_type` = `trigger` on `filter_applied`, `section` on `game_card_clicked`. `;`, `=` and `|`
are stripped from `q` so a search term cannot break parsing. Keep the `v1|` prefix: it is what lets
the format change later without invalidating rows already in the sheet.

**Two rules that must survive the move to generated cards:** `getFilterState()` is the only reader
of filter state, and card clicks use ONE delegated listener — never per-card handlers on the ~130
duplicated `.game-card` elements.

## Rules
- `game_slug` always matches the directory name
- `level` from game state / URL param
- `question_index` is 1-based
- Games without levels use level `'all'`
- Multi-mode games MUST include `mode` on all events
- Do not add any additional data collection without explicit approval from Jon

- **The `level` parameter is the resolved level (R10, 13 Oct 2026).** In every `mfg(...)` call it is the variable that holds `MaffsLevel.resolve`'s result, never a string literal; the one literal allowed is `'all'`, and only where the game's declaration lists `'all'` in `boards`. `level` carries only the site's levels (LEVEL-VALUES, Jon, 14 Dec 2026): a deck, difficulty or tier (`main-easy`, `higher`) goes in `mode`, and the check refuses a resolved variable whose declared levels are not site levels. `scripts/check-level-logged.py` fails CI on any other literal. **GA4/Sheets level data from before this merge is unreliable for every game the check fixed** (they logged one fixed level whatever was played): see `docs/handover/home.md`, LEVEL-LOGGED.

## One question_answered per question (Jon's rulings, 13-14 Nov 2026)
- A game sends one `question_answered` per question. `correct` is true only when the question was right at the first try; `attempts` is the number of tries. A game that lets the player retry still sends one event, not one per try.
- A multi-part step that is marked as a whole is one question. Chart Interrogator's Phase 2 comparison sends one `question_answered`: `correct` = every part right on the first submission, `attempts` = submissions.
- `game_completed` means the run ended, not that it was won: a game over sends it too. The Dashboard's "Completed" counts ended runs.
- Where a game sends more `question_answered` than its `questions_answered` reports (Chart Interrogator: `questions_answered` stays its Phase 1 count, so the leaderboard figure is unchanged), the Dashboard's "Questions answered" counts the `question_answered` events (`docs/apps-script-endpoint.js`), never the `questions_answered` field.
- `scripts/check-answer-logging.py` enforces the part a check can see: no page logs only `correct:true`.
