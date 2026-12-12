START-PICTURES. Cloud lane, in a fresh session. Tier: Shared. It works on its own branch, new-look-startpic, and merges into new-look once the Circle Theorem Spotter Aa fix (home lane, branch new-look-cts) is on new-look. Never merged to main until Jon says "merge". Send: now; step 0 says when to cut the branch. Checked against origin/new-look at b2b11b16 on 11 Dec, 20:20.
From Project Claude. Jon, 11 Dec 2026:
- 20:10: "but they all DO have a picture now, they have their front page picture";
- 20:11: "I don't need to go live tonight. lets get the pictures in there, most of the boring games have space for it on a big screen anyway, they're built to the old standard of not very wide".
Recommended: Claude Code, Sonnet, medium effort.
Context: read scripts/apply-covers.py (the pattern to follow), docs/art/covers/covers.json's format, and games/factor-race/index.html :118–125 and :164–170 (an existing start picture). Read other games only around their start-screen container.

TASK: Give every game that has no start-screen picture its own cover as one, written by one script and held by one check, so each game opens with its picture rather than a wall of text. The 19 games with their own start art keep it.

ROOT CAUSE: Shown on b2b11b16.
- Every listed game has a cover: 114 docs/art/covers/<slug>-600.webp files, plus 1200-wide versions, with covers.json. But only the home page cards show them (apply-covers.py).
- 19 game pages show a picture on their start screen, mostly assets/start.webp with class="start-art": factor-race :167, styled at :120–123 (full card width, rounded; capped at 120px tall, centre-cropped, on screens 600px tall or less, Jon's ruling of 2 Nov). The other 101 open on text only.
- Start containers vary: id="menu" in 59 pages, id="startScreen" in 43, and others.

CLASS CHECK: Architectural. One script writes the picture into every page that lacks one, one shared stylesheet styles it, and one check holds the rule, the way apply-covers.py does for the home cards. No per-game hand edits, and the existing start art is left as it is.

EXACT CHANGE:
0. Wait until origin/new-look contains the Circle Theorem Spotter Aa fix (a commit touching games/circle-theorem-spotter/ after b2b11b16). Then pull, create new-look-startpic from origin/new-look, and save this contract verbatim to docs/handover/contracts/2026-12-11-start-pictures.md.
1. schools/assets/start-art.css, one shared rule for the picture:
   - .start-art: block, the start container's full width, height auto, rounded corners as factor-race's, margin as factor-race's;
   - on screens 600px tall or less: max-height 120px, object-fit cover, centre (Jon's 2 Nov rule, kept);
   - on phones (max-width 600px): max-height 160px, object-fit cover, centre, so the Start control stays above the fold.
   Games with their own start art keep their own rules; this file does not change them.
2. scripts/apply-start-art.py (write, --check, --selftest), modelled on apply-covers.py. For every game page in the roster's listed sections that has a cover and no start picture of its own:
   - insert as the first child of its start container: <img class="start-art" src="/docs/art/covers/<slug>-600.webp" srcset="/docs/art/covers/<slug>-600.webp 600w, /docs/art/covers/<slug>-1200.webp 1200w" sizes="(max-width: 700px) 100vw, 600px" width="1200" height="630" alt="" decoding="async">. alt is empty because the start screen's title names the game;
   - link /schools/assets/start-art.css once in <head>.
   Finding the start container:
   - the element with id menu, startScreen, menuScreen or start-screen, in that order, if exactly one exists and it is the first screen shown;
   - otherwise an entry in a small map in the script (slug → selector) that you add after reading that page;
   - report every page you mapped by hand.
   The write is idempotent (a second run changes nothing).
   --check fails on:
   - a listed game with neither its own start art nor exactly one .start-art cover;
   - a cover start picture whose file does not exist;
   - a page that has its own art and a cover picture too.
   --selftest plants each of those faults, and each must be caught.
   Give the script a "# ci-line:" header in apply-covers.py's form, so the Gate runs --check and --selftest.
3. Run the write, then --check. Leave the 19 games with own art unchanged; list them in the report.
4. Phone fit: the picture must not push any game's first-screen control below the fold. Run measure-phone-fit.py for the pages you changed, in normal and Aa mode where it can run here. For any game that no longer fits, cap that game's picture lower or hide it under 600px wide, in start-art.css by a data attribute the script writes (data-start-art="short" or "none"), never by editing the game's own CSS. Report each. The Gate's phone-fit-full is the final proof.
5. Large-screen layer: for games in data/large-screen.json whose start screen changed height, re-measure with measure-large-screen.py --only <slug> and apply-large-screen.py. Never hand-edit the data.
6. Screenshots, WebP of at most 60 KB each, on new-look-shots under startpic/: the start screen at 360×780 and 1280×900 for 12 games chosen across levels (include sequence-solver, prime-or-composite, index-laws, trig-wars, surd-simplifier and unit-converter). Post one comment on PR #1034.
7. Merge origin/new-look into new-look-startpic, push, fast-forward new-look, push, and wait for PR #1034's Gate (pending counts as running). Report:
   - the commit;
   - the Gate result;
   - how many games gained a picture;
   - the hand-mapped containers;
   - every cap or hide from step 4;
   - any large-screen re-measure;
   - the comment link.
   Close-out in docs/handover/cloud.md, kept short.

DO NOT TOUCH:
- each game's own CSS, questions, answers, text, behaviour and analytics;
- the 19 games' own start art;
- the covers and covers.json (read only);
- theme.css, site.css and index.html;
- other checks' logic;
- canon and AGENTS.md (report a one-line canon addition for §7.5 in your close-out instead; Project Claude will place it);
- timings files;
- main.

SUCCESS CONDITION:
- Every listed game opens with a picture: its own art or its cover.
- apply-start-art.py --check and --selftest pass in the Gate.
- No game's first control is pushed below the fold.
- The screenshots are posted.
- PR #1034's Gate is green.

STOP IF:
- a game's start container cannot be found without changing its markup;
- a picture can only fit by editing the game's own CSS;
- a check other than the new one needs its logic changed;
- a merge conflicts in a file this task changed;
- a check still fails after your second fix (the standing rule);
- a push is refused (never force);
- anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies.
Thank you.
