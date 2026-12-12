Recommended model and effort: Opus, high (shared stylesheet, a new Gate rule in a shared measuring script, and pre-merge docs on the PR that goes live).
Lane: cloud. Send: now. Branch: new-look-startpic, fast-forwarded into new-look (PR #1034) as before. Never force-push. Jon merges #1034 only when he says "merge"; do not merge it.

Hello, and thank you for last night's work: the Surd diagnosis was excellent. This is the last task before the new look goes live, please.

TASK: Stop the start picture pushing the Start control below the fold on laptops, make that a Gate rule for every game with a start picture, and finish the pre-merge docs for PR #1034.

ROOT CAUSE: schools/assets/start-art.css (new-look 38803ae) limits the picture's height only under 600 px wide (160 px), under 600 px tall (120 px) and through the CAPS tiers. On any wider, taller screen .start-art is width:100%; height:auto, so its height is the start container's width x 630/1200, with no limit. Screenshots on new-look-shots (startpic/) show it at 1280x900: Boolean Blitz's Start is entirely below the fold, and Matrix Crunch's is half hidden behind the fixed site footer (schools/assets/site-footer.css:26). R2's laptop sizes (1366x768, 1280x720) are shorter still. Nothing caught it: scripts/measure-phone-fit.py measures the start screen (window.__pfStart, called at :516) but only reports it, never judges it (its comment at :305 says that a start-screen rule was Jon's to rule on), and the CAPS were measured at phone sizes only (comment above CAPS in scripts/apply-start-art.py).

JON'S RULING (12 Dec 2026, 02:24): at 1366x768 and 1280x720, normal mode, the Start control of every game with a start picture (a cover or its own art) must end above the fold. Games with their own art that already fail are recorded as known failures with a todo row each and are not fixed in this task. Cover games are fixed now.

CLASS CHECK: Yes, a bug class. The missing height limit is in the shared stylesheet that all 87 covers load, and the missing check is in the shared measuring script. So the fix goes in both shared layers: one base rule in start-art.css, one judged entry in measure-phone-fit.py's laptop mode. No game's own CSS changes.

EXACT CHANGE:
1. schools/assets/start-art.css: add to the base .start-art rule (line 4, no new media query, so no new breakpoint):
   max-height:30vh;object-fit:cover;object-position:center
   The phone, short-screen and CAPS rules come later in the file, so they still win on phones (check this: no phone measurement may change). Update the file's comment to say why (laptops, 12 Dec 2026, Jon's ruling).
2. scripts/measure-phone-fit.py, laptop mode only:
   - gate_sizes(): for a game that has a start picture, add the entry "<size> start" when the Start control's bottom (r["start"]["start"]["bottom"]) is greater than its fold. Decide "has a start picture" by importing scripts/apply-start-art.py's own classification (own_art() at :183, plus its cover test and OWN_ART), never a second list. A game with no Start control found is not judged here.
   - The selftest's allowed laptop entries (:1133) take "start" alongside "option" and "next". Add planted cases next to the laptop ones at :1059-1064: Start below the fold is HARD_FAIL, listed is KNOWN_FAIL, listed but fitting is STALE, and a game with no picture is not judged.
   - Rewrite the docstring (top of file, the --laptop paragraph and the "start screen, reported, never judged" comment at :305) and the report's start-screen heading (:904) to say the laptop start rule is now judged (Jon, 12 Dec 2026) and phones stay report-only.
3. Measure in CI's browser. The PR's phone-fit-full run (.github/workflows/phone-fit-full.yml, laptop job) is Chromium 153 and is the proof. Local measurement in your Chromium is for drafting only.
   - Any cover game still failing after step 1 gets a tier in apply-start-art.py's CAPS. The existing tiers already act on screens 800 px tall or less (start-art.css): "short" gives 90 px and "hide" hides it. Run the script to write it, and give the reason in the CAPS comment.
   - Any own-art game failing goes into scripts/phone-fit-state.json known-failures.laptop as "<size> start". Its pages stay untouched, and it gets a todo row (step 7).
4. If the new base rule makes any data/large-screen.json entry stale (check-large-screen.py --static), re-measure only those pages with the existing scripts, as you did for the seven last night.
5. updates/index.html, December 2026, first item under <h3>New</h3> (:108), no link:
   <li><strong>12 Dec 2026:</strong> Teaching full time, running this site, tutoring, raising a family and decorating my daughter's room wasn't enough, so I gave MaffsGames a brand new look. Every game now has its own picture, and there are tweaks galore behind the scenes. An early Christmas present for you all: a brand new MaffsGames.</li>
   Jon has waived the no-family-details rule for this one line only (12 Dec 2026). Record the waiver in the commit message and the handover entry so the personal-details scan doesn't treat it as a leak. The scan still applies to everything else.
6. docs/canon.md:
   - At the end of §7.5.4 (the start-screen mount, line 1605 onward), add: "A listed game without its own start art opens with its cover, written by scripts/apply-start-art.py and held by its check; a phone cap or hide is a data-start-art in the script's CAPS, never the game's CSS. On a laptop (1366 × 768, 1280 × 720) the picture must not push Start below the fold: a gate in measure-phone-fit.py --laptop (Jon, 12 Dec 2026)."
   - In §7.6.1 "How it is checked" (around :1362-1369), add one sentence naming the laptop start entry.
7. docs/todo.md (TODO-TRIM rules apply), add rows:
   - SLIM-START: about 56 games hide their picture under 600 px wide because Start sat within 45 px of the fold. Slim those start screens so phones can show the picture. Owner: after switch-over.
   - MATHS-COURT-BACK: Maths Court's "Back to Games" link now sits below the start picture (start container's first child). Owner: after switch-over.
   - START-GHOST-GLYPH: the faint dy/dx (Differentiation Duel) and xⁿ (Index Laws) title lettering now sits squashed under the picture. Owner: after switch-over.
   - One row per own-art game recorded as a laptop start known failure, naming the size and how far below the fold.
8. .claude/rules/analytics.md, Portal events section (:28-58): bring it in line with index.html on new-look. Per docs/handover/home.md:50, level and topic are now comma lists, a card click's section is the view name or "Results" (no longer a section id or heading), and "fresh" is sent when the New view tab is chosen (index.html:2997), not by a New & updated button. Read index.html :2855-3120 and describe only what the code does.
9. docs/handover/cloud.md: add to the START-PICTURES entry the Surd padding fix (games/surd-simplifier/index.html, Aa under 760 px, .q-card padding 1rem), the diagnostic detour (prompt 4 lines in Chromium 153 against 3 in 158, 944 px against the 940 px fold, diagnostic commit reverted), and add this task's entry.
10. Before each push: personal-details scan of added lines, commits and PR body (except the waived line), the skip-CI word check, and the selftests of apply-start-art.py and measure-phone-fit.py. Fast-forward new-look and watch the Gate and phone-fit-full to the end.

DO NOT TOUCH:
- Any game's own CSS or markup, apart from what apply-start-art.py writes for CAPS. That includes the own-art games: record them, don't fix them.
- The phone and Aa rules and their lists in phone-fit-state.json: no phone or Aa entry is added, removed or changed.
- The start-art phone tiers' values in start-art.css.
- main, and merging PR #1034.
- The parked games (equatle, estimation-golf, factor-theorem, how-many-parts, d-by-dx-why).
- LOCAL-BROWSER-PIN: the row stays as written, and it isn't built here.

SUCCESS CONDITION:
- On new-look, the Gate and phone-fit-full (all modes) are green.
- The laptop job judges "<size> start", and no cover game is on known-failures.laptop.
- The measure-phone-fit.py and apply-start-art.py selftests pass, including the new planted cases.
- Phone and Aa results are unchanged from the run on 38803ae.
- updates/index.html, canon, todo, analytics.md and cloud.md are changed as above.
- Report to Jon with:
  - for each game, the laptop Start bottom/fold at both sizes for any cover game that needed a CAPS tier;
  - the list of own-art known failures;
  - the run IDs;
  - three screenshots at 1366x768 (Boolean Blitz, Matrix Crunch and one own-art game) pushed to new-look-shots under startpic-laptop/.

STOP IF (report and wait, don't patch):
- More than 10 cover games still fail after step 1. Then 30vh is the wrong number, and Jon decides.
- Any phone or Aa result changes.
- A game with a start picture fails with its picture hidden, which means the picture isn't the cause.
- The laptop job can't find the Start control on a game it judges.
- Importing apply-start-art.py's classification would need that script changed beyond exposing a function.
- Any check fails twice with the same reading after a fix.

Thank you very much.
