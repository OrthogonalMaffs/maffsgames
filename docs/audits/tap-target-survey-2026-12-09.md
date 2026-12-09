# Tap-target survey, 2026-12-09

Contract TAP-TARGET-SURVEY (Jon, 9 Dec 2026: "survey pls"). Facts only: no recommendation on the fix. Made by `scripts/survey-tap-targets.py` (not in CI); raw rows in `docs/audits/tap-target-survey-2026-12-09/` (`normal.json`, `aa.json`, one screen per line).

## Method

- **Main measured:** `8624901ac4fda76822abd04efa182de35bf22b99` (the branch at `8a2cb4e5`; any commits between them change no page or asset).
- **Pages:** 109 listed games (the roster's listed sections), each on its start screen and its first question screen, reached by `measure-phone-fit.py`'s own `measure_one()` (unchanged; the targets are read at the two moments it reads the page); The 6 P's and one escape room (Big School Begins, its first lock) the same way; and, as they load: the homepage (which is the games portal on main: `index.html`), the escape-rooms index, the Essentials page, /updates/, the privacy page, one when-will-i-use-this page (angles) and one parents page (fractions). Its footer pre-check is not run.
- **Sizes and modes:** 320x568, 375x667 and 390x844, each in normal mode and in Aa mode (`measure-phone-fit.py`'s AA_INIT: the stored preference set before the page loads).
- **A tap target:** a visible, enabled element that takes a tap: `a[href]`, `button`, `input` (not hidden), `select`, `textarea`, `summary`, a `label` naming a control, any element with role button, link, tab, checkbox, radio, switch or option, or with tabindex >= 0. Read-only keypad and fraction boxes are inputs, so they count. Size: `getBoundingClientRect()`. Under 44px in either direction is a hit. A link displayed inline whose nearest block holds letters or digits outside every link and button is **inline** (WCAG 2.5.8's exception), counted apart, never a hit. Off-screen elements (skip links parked outside the page) are not counted.
- **Source:** for each hit, the rule that wins (importance, then specificity, then order) for its failing direction: height, min-height, max-height, line-height, vertical padding, font-size (width: width, min-width, max-width, horizontal padding, font-size); where the element sets no box size of its own, the nearest of its four ancestors that is the same size (within 2px) and sets it ("on ..." in the tables: the bar a link fills). "No size rule" means the box is the height of its text. A rule in a `schools/assets/` file, or in a `<style>` one of them injects, is a shared part; anything else is page-owned. Line numbers are on main `8624901a`.
- **What it cannot see:** a tap area enlarged by a pseudo-element or by padding outside the element's box (an `::after` with negative inset, say) is invisible to `getBoundingClientRect()`, so such a target reads as its visible box. The cascade reading is an approximation (no `:is()`/`:where()` specificity, no cascade layers, no shadow DOM). Only the first question of each game's default level is seen, as in phone-fit.
- **Unmeasured screens:** 2 page(s) had a screen not reached at some size or mode (listed at the end). 3 page(s) show no start screen (they had started by the time the layout settled), so only their question screen is measured.

## Shared parts (schools/assets/)

One row per rule. Sizes are the rendered width x height (px) at each size: normal mode, then Aa. "Pages (measured)" counts the distinct pages surveyed where the element is under 44px; "Pages loading the file" counts every HTML page on the site whose source loads that asset (a static count: where the part can appear, not where it was seen). "+ for 44px" is the extra height to 44px (44 minus the smallest height seen) per size, normal / Aa, with the extra width where a width is under 44px too. The inferred column is read from each part's CSS, not measured.

| Part (file:line, rule) | Element | 320x568 normal | 375x667 normal | 390x844 normal | 320x568 Aa | 375x667 Aa | 390x844 Aa | Pages (measured) | Pages loading the file | Fixed/sticky bar | + for 44px (320 / 375 / 390) | Larger tap area, same box? (inferred) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `schools/assets/site-footer.css:33` `.site-footer (on footer.site-footer)` (height: 40px) | `footer.site-footer > a` | 35–64x40 | 35–64x40 | 35–64x40 | 35–101x40 | 35–101x40 | 35–101x40 | 116 | 194 | fixed | +4 (and 9 wider) / +4 (and 9 wider); +4 (and 9 wider) / +4 (and 9 wider); +4 (and 9 wider) / +4 (and 9 wider) | Inferred: not upward without covering the page's bottom 4px above the bar (the bar is fixed to the screen's bottom edge and its links already fill its 40px); sideways, the links could take more padding only where the phone row (About, Contact, Privacy, Feedback) still fits. |
| `schools/assets/fraction-input.js:62` `.mfi-in` (height: 40px) | `span.mfi.maffs-keypad-answer-host[role=group] > input.mfi-in[type=text]`, `span.mfi.maffs-keypad-answer-host > input.mfi-in[type=text]`, `input#tNum` | 44–61x40 | 44–61x40 | – | 44–61x40 | 44–61x40 | – | 3 | 5 | no | +4 / +4; +4 / +4; – / – | Inferred: not upward or downward: a fraction's top and bottom boxes sit .1rem apart (under 700px tall) with the 2px bar between, so a larger area would overlap the other box; the boxes are already 44px or more wide. |
| `schools/assets/page-bar.css:84` `.page-bar .a11y-btn` (height: 30px) | `button#a11yBtn` | 36x30 | 36x30 | 36x30 | 36x30 | 36x30 | 36x30 | 2 | 72 | no | +14 (and 8 wider) / +14 (and 8 wider); +14 (and 8 wider) / +14 (and 8 wider); +14 (and 8 wider) / +14 (and 8 wider) | Inferred: possibly: the button is 30px tall inside the 48px bar (page-bar.css:27), so a tap area up to the bar's height fits without the bar growing. |
| `schools/assets/teacher-invite.js:45` `.teacher-invite a` (line-height: inherit) | `p#teacherInvite a` | 231–287x32–34 | 287–324x16–32 | 315–324x16–32 | – | – | – | 2 | 133 | fixed/no | +12 / –; +28 / –; +28 / – | Inferred: possibly: it is a text link whose height is its line (font: inherit); vertical padding on the link would enlarge the area, overlapping the lines around it where it wraps. |
| `schools/assets/launch-sash.css:9` `.launch-sash-link` (min-height: 34px) | `div#launchSash a.launch-sash-link` | 320x34 | 375x34 | 390x34 | 320x34 | 375x34 | 390x34 | 1 | 1 | no | +10 / +10; +10 / +10; +10 / +10 | Inferred: not without the strip growing or the area overlapping the hero above or the ticker below (the strip is full width, in the page's flow). |
| `schools/assets/stage-exit.css:11` `.hud .stage-exit-stages, .hud .stage-exit-home` (min-width: min-content) | `button#stageExitHudBtn` | 42x44 | – | – | – | – | – | 1 | 22 | no | +0 (and 2 wider) / –; – / –; – / – | Inferred: possibly: the button is already 44px tall (its -12px margins keep the HUD's height) and 2px short in width; horizontal padding would add 2px to the HUD row. |

### The footer at 44px and the fold

Every phone-fit measurement takes the fold as `innerHeight - 40` (the fixed footer's height). At 44px it would be `innerHeight - 44`. Counted from the rows measured here (question screens reached, with the fixed footer): the pages whose last answer control (in Aa at 320x568, the first, the gate's own reading) or Next after a wrong answer ends above today's fold and would end below the new one. Pages already below the fold are not counted.

| Mode | Size | Question screens measured | Last answer control newly below | Next newly below |
|---|---|---|---|---|
| normal | 320x568 | 107 | 2: matrix-crunch, prime-or-composite | 1: scale-factor-scaling |
| normal | 375x667 | 107 | 0 | 0 |
| normal | 390x844 | 107 | 0 | 0 |
| Aa | 320x568 | 107 | 0 | 0 |
| Aa | 375x667 | 107 | 0 | 0 |
| Aa | 390x844 | 107 | 0 | 0 |

## Page-owned hits

Per page: distinct targets under 44px (one per selector and label, over every screen, size and mode), and the smallest, worst first (by its smaller side).

Pages with any: **112** of 118.

| Page | Hits | Smallest target | Its size (w x h) | Where | Set by |
|---|---|---|---|---|---|
| trig-wars | 13 | `input#p1ang` "45" | 278x3 | 390x844 normal, question | `games/trig-wars/index.html` (input[type="range"]) height: 3px |
| estimation-golf | 10 | `a` "← Back" | 47x13 | 320x568 normal, question | `games/estimation-golf/index.html` (style attribute) font-size: 13px |
| log-laws | 5 | `input#skipCob` "on" | 14.7x18 | 320x568 Aa, start | `games/log-laws/index.html:485` (.opt-row input) height: 18px |
| fermi-lab | 14 | `button#hintToggle-0` "Show hint" | 54x15 | 320x568 normal, question | `games/fermi-lab/index.html:97` (.step-hint-toggle) padding-top: 0px |
| word-problem-decoder | 28 | `button#topicToggle` "Deselect all" | 61x15 | 320x568 normal, start | `games/word-problem-decoder/index.html:78` (.topic-toggle) font-size: 12px |
| @home | 11 | `button#factToggle` "Read more ▾" | 76x16 | 320x568 normal, page | `index.html:592` (.fact-toggle) padding-top: 0px |
| angle-ace | 4 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/angle-ace/index.html:28` (a.back-link) font-size: 0.82rem |
| bearing-blitz | 3 | `div#gameContainer a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/bearing-blitz/index.html:27` (a.back-link) font-size: 0.82rem |
| binomial-blaster | 6 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/binomial-blaster/index.html` (no size rule: the height of its text or the browser's default)  |
| characteristic-quest | 4 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/characteristic-quest/index.html:29` (a.back-link) font-size: 0.82rem |
| circle-theorem-spotter | 3 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/circle-theorem-spotter/index.html` (no size rule: the height of its text or the browser's default)  |
| component-crusher | 7 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/component-crusher/index.html:41` (a.back-link) font-size: 0.82rem |
| constructions-lab | 10 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/constructions-lab/index.html:27` (a.back-link) font-size: 0.82rem |
| coordinate-geometry-dash | 6 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/coordinate-geometry-dash/index.html:29` (a.back-link) font-size: 0.82rem |
| differentiation-duel | 3 | `div.header.maffs-compact-header > a.back` "← Back" | 42.9x16 | 375x667 normal, start | `games/differentiation-duel/index.html:67` (.back) font-size: 13px |
| dimension-checker | 4 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/dimension-checker/index.html:27` (a.back-link) font-size: 0.82rem |
| eigenvalue-extractor | 4 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/eigenvalue-extractor/index.html:29` (a.back-link) font-size: 0.82rem |
| eigenvector-engine | 4 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/eigenvector-engine/index.html:35` (a.back-link) font-size: 0.82rem |
| force-resolver | 5 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/force-resolver/index.html` (no size rule: the height of its text or the browser's default)  |
| formula-forge | 9 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/formula-forge/index.html:32` (a.back-link) font-size: 0.82rem |
| formula-unlocked | 8 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/formula-unlocked/index.html:34` (a.back-link) font-size: 0.82rem |
| gradient-hunter | 9 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/gradient-hunter/index.html:38` (a.back-link) font-size: 0.82rem |
| graph-transformer | 16 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/graph-transformer/index.html:29` (a.back-link) font-size: 0.82rem |
| growth-and-decay | 6 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/growth-and-decay/index.html:40` (a.back-link) font-size: 0.82rem |
| higher-power | 7 | `div.leaderboard-note > a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/higher-power/index.html` (no size rule: the height of its text or the browser's default)  |
| index-laws | 3 | `div.header > a.back` "← Back" | 42.9x16 | 390x844 normal, start | `games/index-laws/index.html:68` (.back) font-size: 13px |
| integration-duel | 5 | `div.header.maffs-compact-header > a.back` "← Back" | 42.9x16 | 375x667 normal, start | `games/integration-duel/index.html:68` (.back) font-size: 13px |
| linear-equation-solver | 6 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/linear-equation-solver/index.html:30` (a.back-link) font-size: 0.82rem |
| matrix-crunch | 6 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/matrix-crunch/index.html` (no size rule: the height of its text or the browser's default)  |
| moments-master | 5 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/moments-master/index.html` (no size rule: the height of its text or the browser's default)  |
| normal-navigator | 3 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/normal-navigator/index.html` (no size rule: the height of its text or the browser's default)  |
| partial-fractions-duel | 3 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/partial-fractions-duel/index.html` (no size rule: the height of its text or the browser's default)  |
| prime-or-composite | 3 | `div.header > a.back-link` "← Back to Games" | 105x16 | 390x844 normal, start | `games/prime-or-composite/index.html:44` (.back-link) font-size: 13px |
| probability-paradox | 3 | `div.container > a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/probability-paradox/index.html` (no size rule: the height of its text or the browser's default)  |
| proportion-blaster | 8 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/proportion-blaster/index.html` (no size rule: the height of its text or the browser's default)  |
| quadratic-factoriser | 10 | `div.header > a.back` "← Back" | 42.9x16 | 390x844 normal, start | `games/quadratic-factoriser/index.html:76` (.back) font-size: 13px |
| scale-factor-scaling | 7 | `div.container > a.back-link` "← Back to Games" | 103x16 | 320x568 normal, start | `games/scale-factor-scaling/index.html:32` (a.back-link) font-size: 0.82rem |
| screening-room | 7 | `div.header > a.back-link` "← Back to Games" | 105x16 | 320x568 normal, start | `games/screening-room/index.html:50` (.back-link) font-size: 13px |
| sequence-solver | 6 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/sequence-solver/index.html` (no size rule: the height of its text or the browser's default)  |
| six-sevens-bruv | 4 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/six-sevens-bruv/index.html:27` (a.back-link) font-size: 0.82rem |
| standard-form-blitz | 5 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/standard-form-blitz/index.html` (no size rule: the height of its text or the browser's default)  |
| stat-attack | 6 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/stat-attack/index.html:39` (a.back-link) font-size: 0.82rem |
| surd-simplifier | 5 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/surd-simplifier/index.html` (no size rule: the height of its text or the browser's default)  |
| test-the-claim | 9 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/test-the-claim/index.html:40` (a.back-link) font-size: 0.82rem |
| trig-identity-duel | 6 | `div#menu a` "🏆 Global leaderboard" | 135x16 | 320x568 normal, start | `games/trig-identity-duel/index.html` (no size rule: the height of its text or the browser's default)  |
| unit-converter | 7 | `div.container > a.back-link` "← Back to Games" | 105.1x16 | 320x568 normal, start | `games/unit-converter/index.html:31` (a.back-link) font-size: 0.82rem |
| 52dle | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/52dle/index.html` (no size rule: the height of its text or the browser's default)  |
| @parents-fractions | 2 | `div.guide-foot > a` "All parent guides" | 105x18 | 320x568 normal, page | `parents/fractions/index.html` (no size rule: the height of its text or the browser's default)  |
| @wwiut-angles | 3 | `div.guide-foot > a` "MaffsGames home" | 120x18 | 320x568 normal, page | `when-will-i-use-this/angles/index.html` (no size rule: the height of its text or the browser's default)  |
| as-you-can-see | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/as-you-can-see/index.html` (no size rule: the height of its text or the browser's default)  |
| cast-away | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/cast-away/index.html` (no size rule: the height of its text or the browser's default)  |
| correlation-or-coincidence | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/correlation-or-coincidence/index.html` (no size rule: the height of its text or the browser's default)  |
| estimation-engine | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/estimation-engine/index.html` (no size rule: the height of its text or the browser's default)  |
| free-daily-pizza | 2 | `div.lb-link > a` "Global leaderboard" | 121x18 | 320x568 normal, start | `games/free-daily-pizza/index.html` (no size rule: the height of its text or the browser's default)  |
| how-many-parts | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/how-many-parts/index.html` (no size rule: the height of its text or the browser's default)  |
| i-found-a-mark | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/i-found-a-mark/index.html` (no size rule: the height of its text or the browser's default)  |
| its-a-sine | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/its-a-sine/index.html` (no size rule: the height of its text or the browser's default)  |
| its-just-base-60-bruv | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/its-just-base-60-bruv/index.html` (no size rule: the height of its text or the browser's default)  |
| just-pythag-it-bruv | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/just-pythag-it-bruv/index.html` (no size rule: the height of its text or the browser's default)  |
| maffscards | 3 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/maffscards/index.html` (no size rule: the height of its text or the browser's default)  |
| modular-battle | 2 | `div.header > a.back` "← Back" | 48x18 | 320x568 normal, start | `games/modular-battle/index.html:24` (.back) font-size: 14px |
| prisoners-dilemma | 6 | `div.container > a.back-link` "← Back to Games" | 109.6x18 | 320x568 normal, start | `games/prisoners-dilemma/index.html:58` (.back-link) font-size: 0.85rem |
| proof-builder | 4 | `div.container > a.back-link` "← Back to Games" | 109.6x18 | 320x568 normal, start | `games/proof-builder/index.html:29` (a.back-link) font-size: 0.85rem |
| simultaneous-solver | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/simultaneous-solver/index.html` (no size rule: the height of its text or the browser's default)  |
| some-thingies | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/some-thingies/index.html` (no size rule: the height of its text or the browser's default)  |
| split-it | 3 | `div.header > a.back` "← BACK" | 52.7x18 | 320x568 normal, start | `games/split-it/index.html:36` (.back) font-size: 14px |
| squared-squirrel | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/squared-squirrel/index.html` (no size rule: the height of its text or the browser's default)  |
| sums-in-disguise | 13 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/sums-in-disguise/index.html` (no size rule: the height of its text or the browser's default)  |
| suvat | 3 | `div.header.maffs-compact-header > a.back` "← Back" | 48x18 | 320x568 normal, start | `games/suvat/index.html:33` (.back) font-size: 14px |
| take-a-walk | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/take-a-walk/index.html` (no size rule: the height of its text or the browser's default)  |
| trig-worms | 3 | `div.header.maffs-compact-header > a.back` "← Back" | 48x18 | 320x568 normal, start | `games/trig-worms/index.html:24` (.back) font-size: 14px |
| venn-diagrams-again | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/venn-diagrams-again/index.html` (no size rule: the height of its text or the browser's default)  |
| who-ate-all-the-pies | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/who-ate-all-the-pies/index.html` (no size rule: the height of its text or the browser's default)  |
| whose-side-are-you-on | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/whose-side-are-you-on/index.html` (no size rule: the height of its text or the browser's default)  |
| y-so-steep | 2 | `div.lb-link > a` "Global leaderboard" | 123x18 | 320x568 normal, start | `games/y-so-steep/index.html` (no size rule: the height of its text or the browser's default)  |
| spot-the-muppet | 9 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 18.8x36 | 320x568 Aa, question | `games/spot-the-muppet/index.html:140` (.a11y-toggle) height: 36px |
| complex-converter | 2 | `a.back-link` "← Back to Games" | 102.9x19.5 | 320x568 normal, start | `games/complex-converter/index.html:35` (.back-link) font-size: 13px |
| @escape-rooms | 2 | `div.wrap > a.back-link` "← MaffsGames" | 89.9x20.8 | 320x568 normal, page | `escape-rooms/assets/engine.css:17` (.back-link) font-size: 13px |
| @room-big-school-begins | 6 | `div.wrap > a.back-link` "← All escape rooms" | 112.9x20.8 | 320x568 normal, start | `escape-rooms/assets/engine.css:17` (.back-link) font-size: 13px |
| chart-interrogator | 4 | `div.header > a.back-link` "← Back to Games" | 102.9x20.8 | 320x568 normal, start | `games/chart-interrogator/index.html:37` (.back-link) font-size: 13px |
| decimal-detective | 2 | `div#gameHeader a.back-link` "← Back to Games" | 102.9x20.8 | 320x568 normal, question | `games/decimal-detective/index.html:34` (.back-link) font-size: 13px |
| equation-builder | 2 | `div.header > a.back-link` "Back to Games" | 102.9x20.8 | 390x844 normal, start | `games/equation-builder/index.html:37` (.back-link) font-size: 13px |
| expectation-station | 11 | `div#gameHeader a.back-link` "← Back to Games" | 102.9x20.8 | 320x568 normal, question | `games/expectation-station/index.html:36` (.back-link) font-size: 13px |
| given-that | 2 | `div#gameHeader a.back-link` "← Back to Games" | 102.9x20.8 | 320x568 normal, question | `games/given-that/index.html:38` (.back-link) font-size: 13px |
| negative-number-line | 2 | `div#gameHeader a.back-link` "← Back to Games" | 102.9x20.8 | 320x568 normal, question | `games/negative-number-line/index.html:33` (.back-link) font-size: 13px |
| seven-bridges | 3 | `div#gameHeader a.back-link` "← Back to Games" | 102.9x20.8 | 320x568 normal, question | `games/seven-bridges/index.html:33` (.back-link) font-size: 13px |
| tax-theft | 3 | `div.header > a.back-link` "← Back to Games" | 102.9x20.8 | 320x568 normal, start | `games/tax-theft/index.html:83` (.back-link) font-size: 13px |
| wrong-on-the-internet | 7 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 20.8x36 | 320x568 Aa, question | `games/wrong-on-the-internet/index.html:159` (.a11y-toggle) height: 36px |
| spot-the-error | 3 | `button#a11yBtn` "Aa" | 35.1x26 | 320x568 normal, start | `games/spot-the-error/index.html:118` (.a11y-btn) line-height: 1 |
| equatle | 21 | `div.kr > button.key` "1" | 26.1x42 | 320x568 normal, question | `games/equatle/index.html:115` (.key) height: 42px |
| factor-theorem | 14 | `div.mobile-tabs > button.mobile-tab` "Example" | 84x28.8 | 320x568 normal, start | `games/factor-theorem/index.html:96` (.mobile-tab) padding-top: 0.4rem |
| truth-buster | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 28.8x36 | 320x568 Aa, question | `games/truth-buster/index.html:130` (.a11y-toggle) height: 36px |
| four-quadrant-explorer | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 30.1x36 | 320x568 normal, question | `games/four-quadrant-explorer/index.html:108` (.a11y-toggle) height: 36px |
| boolean-blitz | 2 | `button#aaBtn` "Aa" | 40.4x30.8 | 320x568 normal, start | `games/boolean-blitz/index.html:89` (.aa-btn, .home-btn) padding-top: 0.4rem |
| truth-will-set-you-free | 1 | `button#aaBtn` "Aa" | 40.4x30.8 | 320x568 normal, start | `games/truth-will-set-you-free/index.html:89` (.aa-btn, .home-btn) padding-top: 0.4rem |
| think-of-a-number | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 31x36 | 320x568 Aa, question | `games/think-of-a-number/index.html:142` (.a11y-toggle) height: 36px |
| distinctly-average | 1 | `div.header > a.back` "← Back" | 31.2x44 | 320x568 normal, start | `games/distinctly-average/index.html:60` (.back) font-size: 14px |
| like-terms-collector | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 33x36 | 320x568 normal, question | `games/like-terms-collector/index.html:145` (.a11y-toggle) height: 36px |
| probability-pioneer | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 33x36 | 375x667 normal, question | `games/probability-pioneer/index.html:198` (.a11y-toggle) height: 36px |
| better-value | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, question | `games/better-value/index.html:190` (.a11y-toggle) height: 36px |
| core-maths-paper1 | 1 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, start | `games/core-maths-paper1/index.html:66` (.a11y-toggle) height: 36px |
| core-maths-paper2a | 1 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, start | `games/core-maths-paper2a/index.html:62` (.a11y-toggle) height: 36px |
| core-maths-paper2b | 1 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, start | `games/core-maths-paper2b/index.html:62` (.a11y-toggle) height: 36px |
| core-maths-paper2c | 1 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, start | `games/core-maths-paper2c/index.html:73` (.a11y-toggle) height: 36px |
| expected-damage | 1 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, question | `games/expected-damage/index.html:288` (.a11y-toggle) height: 36px |
| formula-plug-in | 1 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, question | `games/formula-plug-in/index.html:170` (.a11y-toggle) height: 36px |
| maths-court | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, question | `games/maths-court/index.html:160` (.a11y-toggle) height: 36px |
| new-shapes | 1 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, question | `games/new-shapes/index.html:231` (.a11y-toggle) height: 36px |
| shape-shifter | 2 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, question | `games/shape-shifter/index.html:140` (.a11y-toggle) height: 36px |
| terrible-advice | 7 | `button#a11yToggle` "Toggle dyslexia-friendly mode" | 36x36 | 320x568 normal, question | `games/terrible-advice/index.html:157` (.a11y-toggle) height: 36px |
| @the-6-ps | 4 | `ul.sites > a` "Mathslinks" | 104.6x42 | 320x568 normal, start | `the-6-ps/index.html:63` (.sites a) padding-top: 0.45rem |
| percentage-flip | 1 | `input#answerInput` "Your answer" | 140x42.6 | 320x568 normal, question | `games/percentage-flip/index.html:54` (.answer-input) padding-top: 0.3rem |

## Inline links (not judged)

Distinct inline links per page (over every screen, size and mode).

| Page | Inline links |
|---|---|
| @updates | 173 |
| @escape-rooms | 4 |
| @privacy | 4 |
| @wwiut-angles | 4 |
| @essentials | 3 |
| core-maths-paper2c | 2 |
| @parents-fractions | 1 |
| @room-big-school-begins | 1 |
| @the-6-ps | 1 |
| core-maths-paper1 | 1 |
| core-maths-paper2a | 1 |
| core-maths-paper2b | 1 |
| decimal-detective | 1 |
| expectation-station | 1 |
| four-quadrant-explorer | 1 |
| given-that | 1 |
| like-terms-collector | 1 |
| maths-court | 1 |
| negative-number-line | 1 |
| probability-pioneer | 1 |
| seven-bridges | 1 |
| shape-shifter | 1 |
| spot-the-muppet | 1 |
| terrible-advice | 1 |
| think-of-a-number | 1 |
| truth-buster | 1 |
| wrong-on-the-internet | 1 |

## Unmeasured screens

| Page | Screen | Sizes and modes | Why (the driver's words) |
|---|---|---|---|
| just-pythag-it-bruv | question | 320x568 normal, 375x667 normal, 390x844 normal, 320x568 aa, 375x667 aa, 390x844 aa | started; no option group, input or submit; it shows a drawing, "" |
| maffscards | question | 320x568 normal, 375x667 normal, 390x844 normal, 320x568 aa, 375x667 aa, 390x844 aa | started; no option group, input or submit; it shows "Aa", a drawing, "Sum of factors72", "Largest prime factor23" |
