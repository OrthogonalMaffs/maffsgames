# Handover: home lane

**Queue (cross-lane facts; never archived)**

- PHONE-SCROLL (Small; Project Claude, 10 Nov 05:55, Amendments 1-3): merged as a594c8f (#721) under Jon's one-off ruling of 10 Nov 07:05; main run 42772678182 GREEN (89/89 jobs; phone-fit-full 42772678203 green). Entry below.

- DOCS-BUNDLE (Docs; Project Claude, 9 Nov 19:10, Amendments 1-2): merged as 10d3167.

- WHOSE-SIDE: the cloud lane owns the game until stage 5; timer-policy.md's line is `docs/todo.md` row WHOSE-SIDE-TIMER-LINE. DONE lines moved to docs/history/handover-home-archive.md, 8 Nov.

- One lane at a time: AGENTS.md, Lane ownership (rule e, BACKLOG-ONE).

- DONE queue: docs/history/handover-home-archive.md

- how-many-parts: `docs/todo.md` row HOW-MANY-PARTS-FRACTION (§3)

- Cloud owns Gate files and docs/handover/cloud.md; home does not edit them. GATE-FIX #634 merged as 16c40530; incorporated here by merge dd370c69. GATE-RESUME #630–#632 and root-image removal #633 are merged.

## 2026-12-13 (home): UGH-PLANT-FIXED (check-ugh-stats.py selftest: two game-2 plants given their own fixed counts)
Contract `docs/history/contracts/2026-12-13-ugh-plant-fixed.md`. MERGED as 680cf71 (#1056) under Jon's one-PR override (13 Dec 20:56); main's runs on 680cf71 all green: check-site 49164832615, phone-fit-full 49164832682, pages build and deployment 49164831350. Plants "a GCSE game as game 2" and "a game 2 at 0.0" now carry a COUNTS plant (game2_counts) built from the repo's file with fixed numbers; selftest 13/13 on 5f63456's counts and on 9f49c65's. Survey (report only, no changes): scripts that name auto-recorded files in a selftest:
- check-answer-count.py reads the repo's answer-counts.json as a check, not inside a plant: stale or odd counts fail it honestly.
- fetch-answer-counts.py --selftest plants its own payloads: independent of the repo files.
- verify-finder.py routes answer-counts.json to its own 404/200 body: independent.
- serve-stubbed.py pins answer-counts.json and ugh-stats.json to fixed stubs: independent.
- check-ugh-stats.py other plants run on "the repo's files" (typed answer not exact, whole number at 1 dp, question_answered sent) bite on Q1 of Six Sevens whatever the numbers; they need six-sevens-bruv in counts and launch-dates only.

## 2026-12-12 (home): NEW-LOOK-REST (the other 63 games onto the cream theme, one PR each; branches claude/new-look-rest-<slug>, Small tier)
Agent Claude Code; WSL worktrees ~/mg-nlr-<slug>. Contract: `docs/handover/contracts/2026-12-12-new-look-rest.md`. Each PR merges itself on green with merge-pr.py; after a /clear read **Progress** and carry on from the next game.
- Handed to the cloud lane at game 14 (Jon, 14 Dec); progress lives in docs/handover/cloud.md. The home lane does not resume it.
- Order (answers played, ties alphabetical; graph-sketcher and curling-friction excepted, due rebuilds): core-maths-paper1, given-that, higher-power, decimal-detective, formula-unlocked, graph-transformer, terrible-advice, linear-equation-solver, core-maths-paper2b, maths-court, truth-buster, wrong-on-the-internet, quadratic-factoriser, bearing-blitz, integration-duel, differentiation-duel, shape-shifter, word-problem-decoder, spot-the-muppet, spot-the-error, probability-pioneer, proof-builder, expected-damage, fermi-lab, growth-and-decay, core-maths-paper2a, eigenvector-engine, angle-ace, modular-battle, matrix-crunch, better-value, probability-paradox, chart-interrogator, new-shapes, force-resolver, boolean-blitz, complex-converter, suvat, coordinate-geometry-dash, equation-builder, log-laws, normal-navigator, proportion-blaster, trig-identity-duel, factor-theorem, screening-room, binomial-blaster, truth-will-set-you-free, core-maths-paper2c, test-the-claim, trig-worms, component-crusher, eigenvalue-extractor, expectation-station, dimension-checker, gradient-hunter, characteristic-quest, constructions-lab, glorious-gantt, moments-master, partial-fractions-duel, regression-rumble, stat-attack.
- **Progress:** 12 of 63 merged (core-maths-paper1 #1037, given-that #1039, higher-power #1040, decimal-detective #1041, formula-unlocked #1043, graph-transformer #1047, terrible-advice #1048, linear-equation-solver #1049, core-maths-paper2b #1050, maths-court #1051, truth-buster #1052, wrong-on-the-internet #1053 (a33b69b)). In flight: quadratic-factoriser (this PR). Next: bearing-blitz, integration-duel, differentiation-duel.
- Skipped: none yet.

## 2026-12-11 (home): NEW-LOOK-D4 (five more games onto the cream theme; branch new-look-d4, Shared tier)
Agent Claude Code; the Windows clone the port-8000 server serves, branch `new-look-d4` from `new-look` 0283aae2 (D3 and SWITCH in). Contract: `docs/handover/contracts/2026-12-11-new-look-d4.md`. Not merged to main: waits for Jon's "merge".
- Done, one commit each, old to new maps with ratios in the messages: trig-wars (canvases read tokens), formula-forge (its violet `--hint` renamed `--violet`, a base token), prisoners-dilemma (28 avatar hexes now `--av-*` tokens; Aa table and buttons tightened), surd-simplifier (large-screen need re-measured and applied, 817/839), standard-form-blitz (Aa options tightened after its verifier's layout failed). All five in MIGRATED; check-theme, check-contrast and the five verifiers pass.
- Local phone-fit: Aa as the untouched pages; normal mode with real fonts within 1px of the untouched pages (surd and standard-form-blitz show Next 1px lower at 320x568, over the fold on this machine for old and new alike); CI's Gate decides. trig-wars' sideways scroll (todo 1.34) untouched.
- Noted: check-large-screen --static cannot run in this clone (no origin/main, rule 7).
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-11 (home): NEW-LOOK-D3 (five games onto the cream theme; branch new-look-d3, Shared tier)
Agent Claude Code; the Windows clone the port-8000 server serves, branch `new-look-d3` from `new-look` 89b0357e. Contract: `docs/handover/contracts/2026-12-11-new-look-d3.md`. Not merged to main: waits for Jon's "merge".
- Done, one commit each, old to new maps with ratios in the messages: formula-plug-in (c41fd4db, Jon played it), circle-theorem-spotter, index-laws, tax-theft, seven-bridges. All five in MIGRATED; check-theme and check-contrast pass; none is on the large-screen layer; phone-fit (Aa, local) as before.
- Next: D2 is not on `new-look` yet (no record in cloud.md). When it is: merge origin/new-look into new-look-d3, push, fast-forward `new-look` to it, push, then watch PR #1034's Gate. Jon plays the last four from the local server.
- Noted: this clone had no git identity (set to Vector52F, repo-local). Local normal-mode phone-fit stops on the footer-width check (3 pages, none touched here); CI is the authority.
Record: agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a.

## 2026-12-10 (home): NEW-LOOK-A3b (search tightened; branch new-look, PR #1034, Shared tier)
Agent Claude Code; worktree `~/mg-new-look`, branch `new-look`. Contract: `docs/handover/contracts/2026-12-10-new-look-a3b.md`. Not merged: waits for Jon's "merge" at the switch-over.
- Done: other names match whole words (plus s/es); `tan, tangent` group deleted; `y mx c, gradient, straight line graph`; title matches listed first (`.card-title`, and `.card-name` on /essentials/, where a search also reorders the topic sections and clearing restores them).
- Parked for Project Claude, two of the six over-matches: "diff" still finds Scale Factor Scaling (typed words match inside "difference"; found() was to stay unchanged); "average" still finds Squared Squirrel (its card says "means", which is "mean" plus "s").
- "pythagerus" is 4 edits from the title's "Pythag", so in the fuzzy pass a title also counts if it has a name from a group the typed word nearly matches.

## 2026-12-10 (home): NEW-LOOK-A3 (search made forgiving; branch new-look, PR #1034, Shared tier)
Agent Claude Code; worktree `~/mg-new-look`, branch `new-look`. Contract: `docs/handover/contracts/2026-12-10-new-look-a3.md`. Not merged: waits for Jon's "merge" at the switch-over.
- Done: `search.js` tidies the typing, matches words of 3 letters or fewer as whole words, knows other names (SYNONYMS), and `MaffsSearch.filter` shows close matches under "Did you mean" only when nothing matches exactly. The portal and `/essentials/` both use it; `result_count` / `n` still count exact matches.
- Test change: the `nth term, sequence` group made "Sequence Solver" match "nth term" by title, so verify-search's keywords-only unit case and dropped-keywords plant moved to "Pattern Solver" and better-value / "best buy".
- Groups that over-match (reported, not changed): "average" reaches model/modelling/modes cards through "mode" and "mean"; "diff" reaches "difference"; "index" reaches "superpowers"; "gradient" reaches Angle Ace through "straight line".
- Owed at switch-over: the /updates/ line covers search too.

## 2026-12-10 (home): NEW-LOOK-A2 (the home page's level sections replaced by a finder; branch new-look, PR #1034, Shared tier)
Agent Claude Code; worktree `~/mg-new-look`, branch `new-look`. Contract and Amendment 1: `docs/handover/contracts/2026-12-10-new-look-a2.md`. Not merged: waits for Jon's "merge" at the switch-over.
- Done: one card per game (138 cards -> 113); level chips, topic chips, six lesson tiles (sixth is "Area"), views Most played / Daily / New and updated / All games, results with count and Clear; "Daily" header link; the phone header wraps.
- Checks: new `scripts/verify-finder.py`; `verify-new-and-updated.py` reads the view (it now arrives open on a phone); `test-section-clicks.py` finds cards in the one grid.
- Owed at switch-over: the /updates/ line (this contract keeps other pages untouched); `.claude/rules/analytics.md` still describes level sections and the New & updated button (level and topic are now comma lists; a card click's section is the view name or "Results").
- For Project Claude: Most played uses all-time counts since 1 Sep. A 28-day version needs the counts Apps Script to return recent per-game counts, and Jon would have to redeploy it. Post-freeze.

## 2026-12-10 (home): NEW-LOOK-A (site.css, the home page restyled with covers on every card, apply-covers.py; the new-look PR, Shared tier)

Claude Code (home lane), worktree `~/mg-new-look`, branch `new-look` (the contract names it, no `claude/` prefix), from 5c77509 (fresh origin/main). The contract is at `docs/handover/contracts/2026-12-10-new-look-a.md` (verbatim). Shared tier: one PR for the whole new look, kept open across tasks A, B, C and the game batches; it stops at every Gate green and is merged only when Jon says "merge" at the switch-over.

- **Close-out of TAP-TARGET-SURVEY (#1019):** its entry below carries the merge line, main's three runs on 63408f5 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **Done:** `schools/assets/site.css` (tokens, components, measured contrast table at its top); `index.html` restyled onto it (site header and nav, hero with the trust line, the search box and the answer total; Essentials panel, the escape-room band moved up as a panel, Free Daily Pizza strip; every existing section after them in order; "More from MaffsGames" link list after the last level section; no emoji, the ticker's trophy and star included); `scripts/apply-covers.py`. origin/main merged in (a24a51d: #1032 3-gon Line-up, #1033 four covers); all 138 cover cards carry their cover, The 6 P's included (the one card outside `games/`). Jon's PENDING ruling of 10 Dec is spent: #1033 reached main, so the list and its code are deleted.
- **For task B:** the footer keeps its navy until then.
- **Next:** the PR "NEW-LOOK" holds at Gate green; merged only on Jon's "merge" at the switch-over. This PC's port-8000 server serves this branch for Jon's play-through.

## 2026-12-09 (home): TAP-TARGET-SURVEY (every tappable control under 44px at phone sizes, measured; report only, nothing fixed)

Claude Code (home lane), worktree `~/mg-tap-survey`, branch `claude/tap-target-survey`, from 8624901. The contract is at `docs/handover/contracts/2026-12-09-tap-target-survey.md` (verbatim). Medium tier: merge on green with merge-pr.py; Project Claude reviews after merge; Jon rules on the fix from the report.

- **Close-out of PAIR-FRACTIONS (#1012):** its entry below carries the merge line, main's three runs on 0ccec65 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **scripts/survey-tap-targets.py** (not in CI, no ci-line): `measure_page()` measures one page at one size in one mode; `write_report()` is apart from it. Games, The 6 P's and the room are driven by `measure-phone-fit.py`'s own `measure_one()`, unchanged: its page is wrapped so the targets are read straight after its `__pfStart()` and `__pfAsking()` readings, and its ask and Next readings are kept for the fold count. Its footer pre-check is not run. `--selftest` (12 planted cases, no browser) passes.
- **Run:** main 8624901, 109 listed games and 9 other pages, 320x568, 375x667 and 390x844, normal and Aa: 1,374 screens, about 15 minutes a mode locally. Raw rows: `docs/audits/tap-target-survey-2026-12-09/normal.json` and `aa.json`; report: `docs/audits/tap-target-survey-2026-12-09.md`.
- **Found (facts; Jon chooses the fix):** six shared rules under 44px: the footer's links (`site-footer.css:33`, 40px, fixed; under 44px on 116 measured pages, 194 pages load it), fraction boxes (`fraction-input.js:62`, 40px under 700px tall), the Aa button (`page-bar.css:84`, 36x30), the teacher-invite link (`teacher-invite.js:45`, its text's height), the homepage strip (`launch-sash.css:9`, 34px) and the stage-exit HUD button (`stage-exit.css:11`, 42px wide, one game at 320x568). A 44px footer would put 2 games' last answer control (matrix-crunch, prime-or-composite) and 1 game's Next (scale-factor-scaling) newly below the fold, all at 320x568 normal; no other size or mode changes. Page-owned hits on 112 of 118 pages (worst: trig-wars' range slider, 278x3). Unmeasured: the question screens of just-pythag-it-bruv and maffscards (no option group, input or submit), so no STOP.
- **Decided for you:** (1) On main the homepage is the games portal (`index.html`), so it is measured once, as both. (2) The 6 P's and Big School Begins go through `measure_one()` with its URL rewritten from `/games/<key>/` to the page's path, and `declared_start` answers "" for those two keys in the survey's own process; `measure-phone-fit.py` is not changed. (3) Other pages: when-will-i-use-this/angles and parents/fractions (both carry the shared bar or footer); the room is Big School Begins. (4) Raw rows keep each screen's counts and only its hits and inline links, not every passing target (about 1.7 MB a mode as it is). (5) A rule's selector is ignored as a size source when it is the bare universal reset (`*`), and an ancestor counts only when its box is the target's size (within 2px): a first run blamed `* { padding: 0 }` and `body { min-height: 100vh }`. (6) The table adds "Pages loading the file" (a static count) beside the pages measured, as a part is seen only on the screens surveyed. (7) Off-screen elements (parked skip links) are not counted. (8) The inferred column is read from each part's CSS, never measured.
- **Next:** Gate green; merge with merge-pr.py; Project Claude reviews after merge; Jon rules on the fix (Project Claude adds the todo row then).
- **Merged (recorded by NEW-LOOK-A's first commit; each run confirmed with gh api):** 9 Dec, 20:19 UTC, as 63408f5 (squash, #1019) by merge-pr.py on its first run. PR head 6a91e19; its Gate passed there (check-site 48392443215, phone-fit-full 48392443187). Main on 63408f5: check-site 48396322787 (done 20:43 UTC), phone-fit-full 48396322756 and the pages build 48396318592, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-09-tap-target-survey.md`.
Record: agent Claude Code; wall from the contract's send to main green (9 Dec 20:43 UTC); review cycles 0; amendments 0; usage n/a.

## 2026-12-07 (home): PAIR-FRACTIONS (The 6 P's pair boxes can take fractions; straight-line graphs gets its 32 run-over-rise slips back)

Claude Code (home lane), worktree `~/mg-pf`, branch `claude/pair-fractions`, from f142110. The contract is at `docs/handover/contracts/2026-12-07-pair-fractions.md` (verbatim). Medium tier: merge on green with merge-pr.py; Project Claude reviews after merge; Jon reviews by playing the straight-line topic.

- **Close-out of STRAIGHT-LINE-BANK (#1010):** its entry below carries the merge line, main's three runs on 0a78502 (each confirmed with gh api: success, attempt 1) and its Record line; its contract moved to `docs/history/contracts/`.
- **docs/six-ps-schema.md, the pair row:** a pair answer may carry `"fractions": true`; then each value under `x` and `y`, the key's and each slip's, is a whole number or `{"n": n, "d": d}` (d > 1, lowest terms, sign on n). Without it, values are numbers as before.
- **the-6-ps/index.html:** with `fractions: true` each pair box is the shared `MaffsFractionInput`, signed and `bottomOptional` as in Y So Steep? (one box until "/" splits it; "−" makes it negative), named by the labels as before; the top boxes keep the ids `#in-x` and `#in-y` (bottoms `#in-x-den`, `#in-y-den`). The keypad gets its "/" key (`keys.fraction`) over them. Each box is read by `MaffsAnswer.fraction` and marked by value (2/4 equals 1/2, 4/2 equals 2); a slip matches by value the same way; a box that is empty or not a number or fraction is unreadable. The shown answer writes a fraction value as `\frac`. A pair without `fractions` takes exactly main's paths: validation, rendering, reading, marking and answer text (the verifier's `PAIR_MAIN_HTML` and the simultaneous checks below). No shared asset changed.
- **scripts/gen-six-ps.py:** `validate()` takes `fractions` only as true and only on a pair, and the `{n, d}` shape only under it. The straight-line topic sets `fractions: true` on every question and keeps the run-over-rise slips (SL_DROPPED is gone; the run prints one line naming the 32 instead). `check_straight_line` recomputes each fraction slip from the question: its m is the reciprocal of the m recomputed from the stem or grid, its c that c, and its line the game's run-over-rise line. 32 restored (m = ±1/2, ±1/3, ±1/4), all Stage 2. Keys stay whole (the assert stays). `straight-line-graphs.json` regenerated: the same 144 questions, `fractions: true` on each and 32 slips added, nothing else changed; `--check` PASS ("36 banks match their games").
- **scripts/verify-the-6-ps.py:** new unit "pair fractions". At 1280 x 800, five Stage 2 questions with a run-over-rise slip: each asks in two one-box fraction inputs; "3/" typed splits the m box and Backspace in its empty bottom box joins it; the run-over-rise m ("1/2" for 2) and the same m in other terms ("2/4") are each marked wrong with the run-over-rise line shown; the right m as "4/2" is marked right; the page's judge() reads the pair by value and an empty, "1/0" or "abc" box as unreadable; an unfractioned simultaneous question is marked and shown as on main ("1/2" unreadable there). At 375 x 667 on a touch screen: the keypad's "/" key splits the m box, DEL joins it, and the run-over-rise m typed on the keypad shows its line. `fill()` gives a fraction pair's box its own group's sign and types "/" on the keypad. Three plants caught: a fraction read as unreadable; a slip matched by string, not value; `fractions: true` ignored (decimal boxes drawn).
- **/updates/:** the contract's line under December's Fixed, dated 7 Dec 2026, "The 6 P's" linked as other lines are.
- **Jon's review:** in The 6 P's straight-line topic (https://maffsgames.co.uk/the-6-ps/), on a graph question type the gradient upside down (for example 1/2 where m is 2) and read the explanation.
- **Next:** Gate green; merge with merge-pr.py; Project Claude reviews after merge; Jon plays the topic.
- **Merged (recorded by TAP-TARGET-SURVEY's first commit; each run confirmed with gh api):** 7 Dec, 20:46 UTC, as 0ccec65 (squash, #1012) by merge-pr.py on its first run. PR head 1f93d87; its Gate passed there (check-site 47912291950, phone-fit-full 47912292087). Main on 0ccec65: check-site 47915336544 (done 21:03 UTC), phone-fit-full 47915336427 and the pages build 47915334213, each success on attempt 1. end-task removed the worktree and branch; its contract moved to `docs/history/contracts/2026-12-07-pair-fractions.md`.
Record: agent Claude Code; wall from the contract's send to main green (7 Dec 21:03 UTC); review cycles 0; amendments 0; usage n/a.

