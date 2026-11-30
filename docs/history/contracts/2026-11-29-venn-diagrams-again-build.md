VENN-DIAGRAMS-AGAIN-BUILD (Project Claude, Sun 29 Nov 2026 17:05; re-checked against main 4732e35 at 17:40). Cloud lane. Tier: Medium (a new game in new files, its registration lines in the shared checks, and new stages ADDED to one shared bank module whose existing output is proven unchanged): merge on green with merge-pr.py; the game merges UNLISTED.
Send: now (the cloud lane is free: 3-GON-START-ART merged as faa4304).
From Project Claude. Jon's rulings:
- 1 Oct 2026: the name, "Venn Diagrams AGAIN?".
- 27 Nov 2026: the next build after 3-gon Line-up.
- 28 Nov 2026 10:41: keep the advanced stage, "including not getting the intersection given to you, that skill is hard won and important"; phone input tap to select, tap to drop; "let's build the bones first" (plain look, placeholder LINES and tagline).
- 28 Nov 2026 10:43: "The don't always need to work it out. But at harder levels it should not always be given."
- 29 Nov 2026 16:27: levels KS3 and GCSE, Stage 5 labelled Higher; slug venn-diagrams-again.
- 29 Nov 2026 16:34: "one source makes more sense": the game's questions live in schools/assets/hcf-lcm-gen.js, the HCF and LCM topic's bank-first module (canon §8.2.1), not in a second bank.
Recommended: Claude Code, Opus, high effort. A five-stage game with tap-to-place Venn diagrams (two and three circles), a divide-by-a-prime ladder and typed answers, from 240 items the module below generates, with an independent verifier; modelled on It's Just Base 60, Bruv.

TASK: Build "Venn Diagrams AGAIN?" at /games/venn-diagrams-again/ and merge it unlisted: HCF and LCM by prime-factor Venn diagrams in five stages (Fill the Venn; Read it off; From scratch; Which one?; Advanced (Higher)). Its 240 items come from MaffsHcfLcm.venn(n), a block added to schools/assets/hcf-lcm-gen.js verbatim from this contract; The 6 P's questions from the same file stay byte-identical.

ROOT CAUSE: New build, not a fault.
- Shown: docs/resit-coverage-audit.md marks N4.1 COVERED (line 119) by prime-factorisation, prime-or-composite, factor-race and wrong-on-the-internet; none of those pages contains "HCF", "LCM", "common factor" or "common multiple" except as a diagnostic (wrong-on-the-internet, line 1536). HCF and LCM are otherwise practised only in escape-room locks (lines 1687-1701) and The 6 P's (schools/assets/six-ps/hcf-lcm.json). No game teaches HCF or LCM by prime factors.
- Shown: the site's search log has "hcf" and "multiples" (todo TODO-SEARCH-DEMAND, 27 Nov 2026).
- Shown: schools/assets/hcf-lcm-gen.js (MaffsHcfLcm, contract SIX-PS-BANKS batch 9, 21 Nov 2026) is the topic's bank-first module; its header: "a future game loads this same file: the bank is its output, never a copy". Canon §8.2.1: "When the game is built, it imports the bank's generator; it never copies the questions." scripts/gen-six-ps.py reads only MaffsHcfLcm.STAGES and bank() (gen-six-ps.py:4302).

CLASS CHECK: The bank's location is the architectural question, and it is settled at the architectural layer: one HCF/LCM source (Jon, 29 Nov). The Venn stages are added to the existing module as VENN_STAGES and venn(n), beside STAGES and bank(), which are not touched, so The 6 P's output cannot change (proved by gen-six-ps.py --check, step 2). Everything else is a new build: every shared behaviour comes from existing shared assets used exactly as games/its-just-base-60-bruv/index.html uses them (level resolve, stage boards, answer lock, MaffsNext, MaffsOptions.shuffle, MaffsAnswer, MaffsKeypad, MaffsText, stage-exit, teacher-invite, site-nav, leaderboard, score history, answer count, analytics). The Venn drawing and tile layout are this game's own, inside its page. No other shared asset changes. Do NOT load schools/assets/large-screen.js: new pages join through todo LARGE-SCREEN-ROLLOUT.

EXACT CHANGE:
1. First commit:
   a. The standing close-out of 3-GON-START-ART (#950) in your new entry in docs/handover/cloud.md: merged as faa4304 (squash); merge-pr.py's last line "main faa4304 run 46286108686: GREEN" (exit 0); main's runs on faa4304: check-site 46286108686, phone-fit-full 46286108671, pages 46286108341, all first attempt. Confirm each from GitHub Actions before writing it. Then git mv its contract from docs/handover/contracts/ (2026-11-29-3-gon-start-art.md) to docs/history/contracts/.
   b. In the same commit, save this contract verbatim as docs/handover/contracts/<date>-venn-diagrams-again-build.md.

2. The bank (schools/assets/hcf-lcm-gen.js).
   - Insert the MODULE BLOCK below verbatim, as whole lines, immediately before the line
       root.MaffsHcfLcm = { STAGES: STAGES, makeRng: makeRng, bank: bank, gcd: gcd, lcm: lcm };
     and change that line to
       root.MaffsHcfLcm = { STAGES: STAGES, makeRng: makeRng, bank: bank, gcd: gcd, lcm: lcm, VENN_STAGES: VENN_STAGES, venn: venn };
     The block's last line is an empty line, so one empty line separates it from the export line. Nothing else in the file changes. On main 4732e35 the file's sha256 is 0ffa3b105384a76cfced57485e0363433a9e1538d1d6e881c10928c1a46f6a00; after the change it must be 6f9ab852e6ecd206c18e2e6421badff25227408bbcb3ce9510316ad0dcef01d8 (the block itself, LF line endings: 549c9572657a1f4f7c720d2f8d85c560a765efd20fd301d7e537c9dafd4761fd).
   - The output: for n = 1..5 in order, every item of MaffsHcfLcm.venn(n) as JSON.stringify(item) + "\n", UTF-8: 240 lines, sha256 c7299efc5f69685564ca0be547344336483cde4c57989c89514f62b532dfb407 (Project Claude, Node 22; Python's json.dumps(item, separators=(",", ":"), ensure_ascii=False) of the parsed items gives the same hash). The module throws if any of its own checks fails.
   - The 6 P's: python -X utf8 scripts/gen-six-ps.py --check passes with schools/assets/six-ps/hcf-lcm.json unchanged (Project Claude: JSON.stringify of STAGES.map(bank) is identical before and after, sha256 5bc603ff6a6b284d01918645fc6fd59a269372d6c2d496be2693b18a68fd8ff5).
   - The page loads ../../schools/assets/hcf-lcm-gen.js and takes every item from MaffsHcfLcm.venn(n). Never copy, embed or edit an item.

3. The page: games/venn-diagrams-again/index.html, one HTML page on shared assets.
   - Structure modelled on games/its-just-base-60-bruv/index.html: stage choice (#stageList .stage-btn), boards, start and results screens, feedback, MaffsLock, score submission through MaffsLock.finishOnce with MaffsScoreHistory, integration.
   - Theme light: data-theme="light", Outfit from theme.css (canon §7.5.1: the lowest tier served is KS3). No decorative emoji.
   - Level: MaffsLevel.resolve({ slug: 'venn-diagrams-again', levels: ['ks3', 'gcse'], fallback: 'ks3', boards: ['stage-1', 'stage-2', 'stage-3', 'stage-4', 'stage-5'] }): one level of content, the roster listing KS3 and GCSE, as Base 60.
   a. Title "Venn Diagrams AGAIN?". Sub-line, a placeholder until Jon writes his tagline: "HCF and LCM the prime-factor way: build the Venn diagram, then read the answers off it." Calculator badge: data-calc="not-allowed", "Non-calculator".
   b. Start screen: the five stages, by VENN_STAGES' names, Stage 5's button reading "Advanced (Higher)".
   c. A run: 10 items from the chosen stage's 48, no repeat within a run (MaffsOptions.shuffle), session-random (never date-seeded). Board 'stage-N'. A point for each item right first time; score out of 10; one attempt per step. An item with several steps (below) scores its point only if every marked step is right first time; a wrong marked step ends the item: its feedback, then Next.
   d. Maths: every number expression, product and power on screen (2 × 2 × 3, 2² × 3, the HCF and LCM in index form) is rendered with KaTeX through MaffsText.html with \( \) delimiters (canon §7.1.1), never ASCII (no ^, no x for times). A power of 1 shows no index; a prime whose power is 0 is not shown.
   e. The Venn diagram (stages 1, 3, 4's scratch pad and 5's three-number items):
      - Two circles labelled with the two numbers (three for three numbers), regions keyed a, both, b (three: a, b, c, ab, ac, bc, abc) by dataset.val.
      - The tray: each number's prime tiles under its own label (item "fact": a list per number, in order), each tile a <button> whose dataset.val is its prime and whose aria-label names its number and prime, at least 44 px.
      - Tap a tile, then tap a region: the tile moves there. A tile can only go to a region whose key contains its own number's letter (a to a or both; b to b or both; three numbers likewise). Tap a placed tile to take it back to the tray. Keys: the tiles and regions are reachable by Tab with Enter or Space.
      - Placed tiles sit inside their region (inside each circle the region is in, outside every other), clear of each other and of every circle line, at least 36 px. The layout is the page's; the verifier proves it from the rendered page (step 5c). In "both" (and every overlap), one tile from each number with the same prime is drawn as one paired tile; an unpaired tile in an overlap is drawn with a dashed edge.
      - "Check" is enabled when every tile is placed. Marking (by dataset.val, never rendered HTML): for every region R and every letter x in R's key, the primes of x's tiles in R, as a multiset, equal the item's regions[R]. Anything else is wrong.
      - Stage 1 linked items (linked true): for each prime in regions.both, one tile of each number is joined as a linked pair, drawn joined in the tray; tapping either selects both, and the pair can go only to "both". Unlinked items have no joined tiles.
      - Stage 5 three-number items with centre_given true: the abc region's tiles are already placed and locked, one per number per prime.
   f. Stage 1, Fill the Venn: the two numbers with their factorisations (\(60 = 2 \times 2 \times 3 \times 5\)), the tray, the Venn, Check. One marked step: the Venn.
   g. Stage 2, Read it off: the filled Venn drawn (not interactive), each region showing its primes: show "list" as single tiles, show "powers" grouped as powers (\(2^{2}\), \(3\)). Two typed boxes, "HCF" then "LCM", and one Check: both marked by MaffsAnswer.exact against hcf and lcm; the point needs both.
   h. Stage 3, From scratch: three marked steps in order.
      - The ladder, for each number in turn: the number shown; buttons 2, 3, 5 and 7 (dataset.val the prime). A prime that divides the current value adds a rung (the quotient below it); one that doesn't is refused with LINES.ladder_refused and costs nothing (trying a prime is the method). At 1 the number's tiles are its rungs' primes, in the order found; the ladder is not marked, and its tiles must equal the item's fact as a multiset (it always will: the primes are 2, 3, 5 and 7 only).
      - The Venn, unlinked (Stage 1's input). Marked.
      - HCF and LCM typed (Stage 2's boxes). Marked.
   i. Stage 4, Which one?: the item's text; two buttons, "HCF" and "LCM" (dataset.val hcf and lcm), marked against "want". Right: one typed box with the item's unit after it, marked by MaffsAnswer.exact against "answer". A "Show a Venn" button opens the two numbers' prime tiles and an unlinked Venn as a scratch pad: never marked, no analytics, closed with the item.
   j. Stage 5, Advanced (Higher), by "kind":
      - three: three numbers, their tiles, the three-circle Venn (centre placed and locked when centre_given), marked as in 3e; then HCF and LCM typed, marked. The point needs both steps.
      - other_number: "The HCF of \(G\) and another number is \(H\). Their LCM is \(L\). What is the other number?" (G given, H hcf, L lcm); one box, MaffsAnswer.exact against "answer".
      - missing_powers: two numbers named A and B in index form from a_powers and b_powers, the hidden prime of each (hidden: [["a", p], ["b", q]]) drawn as that prime with an empty power box; then "HCF = " and "LCM = " in index form from hcf_powers and lcm_powers (an HCF with no primes shows \(1\)). The two boxes take whole numbers, marked by MaffsAnswer.exact against answer[0] and answer[1]; the point needs both.
      - index_form: A and B in index form; "HCF = " and "LCM = " rows, each with every prime in A or B as its base and an empty power box; 0 means the prime is not in it, and a blank box is unreadable (MaffsAnswer). Marked prime by prime against hcf_powers and lcm_powers (a missing prime is power 0); the point needs both rows.
   k. Feedback (canon §7.6):
      - Right: "Right: " and the item's working line, then Next. A right answer reveals something, so it waits as d by dx's does (MaffsNext.wrong with its reveal floor, games/d-by-dx-why/index.html:643).
      - Wrong: the LINES line below, the right answer shown (the correct Venn drawn filled, the right button highlighted, or the right number), the working line, then MaffsNext.wrong. The choices stay visible and locked.
      - The whole feedback, Next included, must be above the fold at 375 x 667, 390 x 844, 1280 x 720 and 1366 x 768, normal and Aa, for every item (step 6).
   l. Working lines (built from the item, every number from the bank):
      - Two numbers: "Shared primes in the middle: \(\ldots\). HCF = the middle multiplied = H. LCM = everything in the diagram multiplied = L." (the middle as a product; for an empty middle: "Nothing is shared, so the HCF is 1 and the LCM is the two numbers multiplied: L.")
      - Three numbers: the same with "the centre" for the middle.
      - Stage 4, before the two-number line: hcf "It has to go into both numbers exactly: a common factor, so the HCF." lcm "It has to be in both times tables: a common multiple, so the LCM."
      - other_number: "HCF × LCM = the two numbers multiplied, so the other number is \(H \times L \div G = N\)."
      - missing_powers and index_form: "The HCF takes each prime's smaller power and the LCM the larger." followed by both in index form.
   m. LINES: one object, under the comment "Placeholders by Project Claude, 29 Nov 2026; Jon writes the real lines after playing." No line anywhere else. Verbatim, one per key:
      counted_twice: "A shared prime goes in the middle once, not in both circles."
      repeats_unmatched: "Match the repeats: only as many of each prime as both numbers have go in the middle."
      wrong_region: "Some primes are in the wrong part of the diagram."
      ladder_refused: "That prime doesn't divide it. Try another."
      swapped: "Those are the other way round: the HCF is the small one, the LCM the big one."
      product: "Multiplying the numbers gives a common multiple, but not the lowest."
      hcf_one: "They do share a prime, so the HCF isn't 1."
      largest_shared_only: "The HCF is every shared prime multiplied, not just the biggest one."
      larger_number: "The LCM has to be a multiple of both numbers."
      wrong_operation: "Wrong one: think about whether the answer goes into the numbers, or the numbers go into it."
      pair_hcf: "That's the HCF of two of them. The HCF goes into all three."
      pair_lcm: "That's the LCM of two of them. The LCM is a multiple of all three."
      h_times_l: "HCF × LCM is the two numbers multiplied: divide by the number you know."
      l_over_h: "Close: divide HCF × LCM by the number you know."
      l_over_a_only: "Close: multiply by the HCF before dividing."
      powers_swapped: "Swapped: the HCF takes the smaller power of each prime, the LCM the larger."
      powers_wrong: "Check each prime's power: smaller for the HCF, larger for the LCM."
      not_this_time: "Not this time."
      Which line shows:
      - A wrong Venn, two circles: counted_twice if a prime has a tile from each number outside the middle (one in a and one in b); else repeats_unmatched if the middle's two sides differ or don't match regions.both; else wrong_region. Three circles: wrong_region.
      - A typed number: the slip whose value it equals (slips_hcf, slips_lcm or slips, by key), else not_this_time. In a two-box step, the first wrong box's line.
      - Stage 4's button: wrong_operation.
      - missing_powers: not_this_time. index_form: powers_swapped if the HCF row equals lcm_powers or the LCM row equals hcf_powers, else powers_wrong.
   n. Analytics: game_started, question_answered (question_id = the item's id, correct true or false; once per item, at its end) and game_completed only, as Base 60. Level 'ks3' or 'gcse' as resolved; mode the run's board key. The ladder, the scratch pad and refused primes send nothing.

4. Integration, each as Base 60 and 3-gon Line-up did it at their builds (grep -rn "3-gon-line-up" scripts/ schools/assets/ data/ .claude/rules/ to find every list):
   - stage-exit.js, teacher-invite.js, site-nav.js (via scripts/apply-site-nav.py), answer-count.js;
   - schools/assets/launch-dates.json "venn-diagrams-again": the merge date;
   - .claude/rules/game-roster.md:
     - a row numbered 119 under "## Unlisted", whose count goes from (10) to (11);
     - its note "- **New <date> (contract VENN-DIAGRAMS-AGAIN-BUILD, cloud lane):** `venn-diagrams-again`, merged unlisted for Jon to play all five stages; its questions come from schools/assets/hcf-lcm-gen.js (MaffsHcfLcm.venn), the HCF and LCM topic's one source (Jon, 29 Nov 2026).";
     - Game "Venn Diagrams AGAIN?"; levels KS3, GCSE; topics Number; calculator not allowed;
     - description: "HCF and LCM by prime-factor Venn diagrams in five stages: fill the Venn from given primes (shared primes paired at first, then not), read the HCF and LCM off a filled one, do it from scratch with a divide-by-a-prime ladder, choose HCF or LCM for a word problem, and an advanced Higher stage (three numbers, working backwards, index form). Five stages × 48 (240 questions) from MaffsHcfLcm.venn; every wrong answer a named slip with its own line.";
   - a data/games.json entry (unlisted), then apply-meta.py and check-meta.py: search phrase "HCF and LCM"; keywords including "hcf", "lcm", "highest common factor", "lowest common multiple", "prime factors", "prime factorisation", "venn diagram", "multiples", "factors", "index form";
   - docs/audits/findings/venn-diagrams-again.yml, as docs/audits/findings/3-gon-line-up.yml (findings []);
   - the MIGRATED and registration lists 3-gon-line-up is in: check-theme.py, check-levels.py, check-answer-lock.py, check-start-mount.py ("#stageList .stage-btn"), check-teacher-invite.py ("results"), audit-register.py (note "new, unlisted until Jon has played and approved it (contract VENN-DIAGRAMS-AGAIN-BUILD)"), verify-stage-exit.py;
   - check-leaderboard-coverage.js: only what it requires for an unlisted game.
   - No noindex. No /updates/ line while unlisted. The 6 P's topic row (scripts/gen-exam-topics.py:93) keeps its null slug until Jon lists the game.

5. The verifier: scripts/verify-venn-diagrams-again.py in CI, with the ci-shards header (as verify-3-gon-line-up.py has; ci-deps games/venn-diagrams-again/ schools/assets/hcf-lcm-gen.js) and --selftest.
   a. The bank: read the 240 items from the module in Chromium (as gen-six-ps.py:4302 reads bank()), never by re-implementing the module. Check the hash in step 2. Then recompute everything with your own code (sympy.factorint or your own trial division, math.gcd, math.lcm), never the module's:
      - every two-number item: regions rebuild both numbers (a + both, b + both as multisets equal each number's prime factors); a and b share no prime; hcf and lcm equal gcd and lcm; stage 4's answer equals the one "want" names and its text contains both numbers;
      - every three-number item: each number equals the product of every region whose key holds its letter; hcf and lcm of all three;
      - other_number: gcd and lcm of given and answer equal hcf and lcm, and no other whole number does;
      - missing_powers: the two hidden powers are the only pair from 0 to 8 consistent with hcf_powers and lcm_powers; A and B differ;
      - index_form: the products of hcf_powers and lcm_powers equal gcd and lcm of A and B; some prime is in both at different powers;
      - every slip: its value differs from its answer and from every other slip of the same answer;
      - the counts: 48 a stage; stage 1 items 1-24 linked and 25-48 not, at least 12 of 25-48 sharing a prime at different powers; stage 2: 4 with HCF 1, 2 where one number divides the other, 24 "list" and 24 "powers", every LCM at most 1000; stage 3: numbers 12-150 over 2, 3, 5 and 7 only, LCM at most 1000, at least 24 with a shared prime at different powers; stage 4: 24 hcf and 24 lcm, 6 per context, LCM answers at most 400; stage 5: 16 three (8 centre_given), 8 other_number, 8 missing_powers, 16 index_form; no pair of numbers repeated within stages 1-4.
   b. Lines: LINES has exactly the keys in 3m; every slip key in the bank has a line; no line is unused.
   c. In Chromium:
      - each stage played to the end; each run has 10 different items of that stage;
      - every placed tile's rendered box lies inside each circle its region is in and outside every other (from the SVG's circles in page coordinates), clear of the circle lines and of every other tile, at all four sizes, normal and Aa, with every item's tiles all placed correctly (the fullest diagram);
      - a linked pair moves together and only to the middle; a tile cannot be placed in a region without its letter;
      - every wrong answer shows exactly its LINES line, the right answer, the working and Next;
      - a refused ladder prime shows ladder_refused and leaves the score unchanged;
      - the score is the right answers, with one game_completed and one leaderboard submission on the run's board, and no events but the three in 3n.
   d. For every item: the feedback, Next included, is above the fold at 375 x 667, 390 x 844, 1280 x 720 and 1366 x 768, normal and Aa. Figures from CI.
   e. Plants, each caught:
      - an item's hcf changed by 1;
      - a shared prime moved from both to a in a stage 1 item;
      - a slip made equal to its answer;
      - a placed tile moved across a circle line;
      - two placed tiles overlapping;
      - a stage 4 "want" swapped;
      - a missing_powers item given a second solution;
      - a wrong LINES line shown for a slip.

6. Phone fit and contrast.
   - Measure the game in normal, Aa and laptop modes (scripts/measure-phone-fit.py). It must pass every size without any known-failure entry.
   - scripts/check-contrast.py passes, including tiles, paired tiles, dashed tiles, regions and the selected tile.
   - SR-35: the tray and the diagram give way before they cost the fold.

7. Merge on green via scripts/merge-pr.py. Record the merge commit, its last line and main's run IDs in your cloud.md entry, and run end-task. Report for Jon: https://maffsgames.co.uk/games/venn-diagrams-again/ (please play each stage and get some wrong, including a repeated prime in Stage 1's second half and the three-number items).

DO NOT TOUCH:
- Every other game page.
- schools/assets/ except the block and the one export line in schools/assets/hcf-lcm-gen.js (step 2). Every existing line of that file stays as it is.
- The bank's items: the module only.
- scripts/gen-six-ps.py, scripts/six_ps_rules.py, scripts/gen-exam-topics.py and schools/assets/six-ps/ (The 6 P's).
- Firebase rules.
- scripts/check-site.py, scripts/measure-phone-fit.py and every other checker, except the registration and MIGRATED list lines in step 4.
- The hub, the Essentials page and the homepage: listing is Jon's later decision.
- docs/todo.md (the home lane's ANSWER-AUDIT-RUN may be editing it), canon, AGENTS.md and docs/handover/home.md.
- Any other session's entries in cloud.md. If main gains cloud.md changes (the archive bot's included), merge main in and keep both sides.

SUCCESS CONDITION:
- schools/assets/hcf-lcm-gen.js has sha256 6f9ab852…c0f361; venn(1..5) gives 240 items, hash c7299efc…dfb407; gen-six-ps.py --check passes with The 6 P's unchanged.
- /games/venn-diagrams-again/ plays all five stages from MaffsHcfLcm.venn on the light theme, every placed tile inside its region and clear of the others at every size.
- Every answer is marked by dataset.val or MaffsAnswer. Every wrong answer shows its own line, the right answer, the working and Next above the fold at all four sizes, normal and Aa, for every item.
- The verifier passes with all eight plants caught.
- These pass: check-site, phone fit (normal, Aa, laptop, no known failures), check-contrast, check-answer-lock, check-levels, check-theme, check-meta, check-site-nav, check-start-mount, check-teacher-invite, leaderboard coverage and gen-six-ps --check.
- The game is unlisted. The roster row and note, games.json, launch date and findings file are in.
- The 3-GON-START-ART close-out is in the first commit.
- Merged with merge-pr.py, and cloud.md records it.

STOP IF:
- hcf-lcm-gen.js on your branch's base does not have sha256 0ffa3b10…6a00 (someone changed it): report; do not insert the block.
- After the insertion the file's hash, the output's hash, the count, or the 6 P's check differ from step 2, or the module throws: report all; never edit the block or an item.
- Your independent recomputation disagrees with the bank on any item: report the item; never edit it.
- A placed tile cannot fit inside its region, clear of the others, at 320 x 568 or any of the four sizes, without tiles under 36 px: report the item, the region and the figures.
- An item's feedback cannot fit above the fold at any of the four sizes without smaller text, removed content or keys under 44 px: report the item and the figures.
- A shared check needs an exemption for this game, or a change to any shared asset beyond step 2 is needed.
- A check still fails after your second fix (standing rule).
- merge-pr.py can't reach GitHub.
- A push is refused (never force).
- Anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies: report it under "Decided for you", and never use it to override a STOP IF.

MODULE BLOCK (inserted verbatim into schools/assets/hcf-lcm-gen.js, step 2; sha256 549c9572…4761fd):
  /* ---------- Venn Diagrams AGAIN? (contract VENN-DIAGRAMS-AGAIN-BUILD, Jon, 29 Nov 2026: one source, canon 8.2.1) ----------
     The game's five stages, 48 items each, by prime-factor Venn diagrams. Separate from STAGES and bank(): The 6 P's reads
     only those, so its questions are unchanged. MaffsHcfLcm.venn(n) returns stage n's 48 items, fixed seed, the same every load.
       1 Fill the Venn     two numbers 12-200 over 2, 3, 5, 7, 11, as prime tiles: 24 with the shared tiles linked, 24 without
                           (at least 12 of those 24 share a prime at different powers, 2^3 v 2^2)
       2 Read it off       a filled Venn: HCF then LCM (LCM at most 1000); 24 tiles listed, 24 as powers; 4 share nothing, 2 nest
       3 From scratch      two numbers 12-150 over 2, 3, 5, 7 (the ladder's primes), LCM at most 1000; at least 24 repeat cases
       4 Which one?        word problems, 24 HCF and 24 LCM (LCM at most 400), interleaved; the choice, then the number
       5 Advanced          16 three numbers (8 with the centre given), 8 find the other number, 8 missing powers, 16 index form
     An item's regions are prime lists; a region's product is its value. Slips map a named wrong answer to its value; a slip
     equal to the answer or to an earlier slip is dropped, so a typed value never names two slips. Every HCF and LCM here is
     also recomputed by scripts/verify-venn-diagrams-again.py with separate code. */
  var VENN_STAGES = [
    { n: 1, name: 'Fill the Venn', size: 48 },
    { n: 2, name: 'Read it off', size: 48 },
    { n: 3, name: 'From scratch', size: 48 },
    { n: 4, name: 'Which one?', size: 48 },
    { n: 5, name: 'Advanced', size: 48 }
  ];
  var VENN_SEED = 20261129;
  var V_PRIMES = [2, 3, 5, 7, 11];

  function vRand(rng, n) { return Math.floor(rng() * n); }
  function vChoice(rng, a) { return a[vRand(rng, a.length)]; }
  function vSample(rng, a, k) { return shuffle(rng, a).slice(0, k); }
  function vInt(rng, lo, hi) { return lo + vRand(rng, hi - lo + 1); }
  function vProd(xs) { var p = 1; for (var i = 0; i < xs.length; i++) p *= xs[i]; return p; }
  function vLcm(a, b) { return a / gcd(a, b) * b; }
  function vNum(a, b) { return a - b; }
  function vFactor(n) {
    var out = [], d = 2;
    while (d * d <= n) { while (n % d === 0) { out.push(d); n /= d; } d++; }
    if (n > 1) out.push(n);
    return out;
  }
  function vCount(xs) { var c = {}; xs.forEach(function (p) { c[p] = (c[p] || 0) + 1; }); return c; }
  function vElems(c) {
    var out = [];
    Object.keys(c).map(Number).sort(vNum).forEach(function (p) { for (var i = 0; i < c[p]; i++) out.push(p); });
    return out;
  }
  function vRegions2(fa, fb) {
    var ca = vCount(fa), cb = vCount(fb), both = {}, oa = {}, ob = {};
    Object.keys(ca).forEach(function (p) { if (cb[p]) both[p] = Math.min(ca[p], cb[p]); });
    Object.keys(ca).forEach(function (p) { var r = ca[p] - (both[p] || 0); if (r) oa[p] = r; });
    Object.keys(cb).forEach(function (p) { var r = cb[p] - (both[p] || 0); if (r) ob[p] = r; });
    return { a: vElems(oa), both: vElems(both), b: vElems(ob) };
  }
  function vRegions3(fs) {
    var cs = fs.map(vCount), reg = { a: {}, b: {}, c: {}, ab: {}, ac: {}, bc: {}, abc: {} }, primes = {};
    cs.forEach(function (c) { Object.keys(c).forEach(function (p) { primes[p] = 1; }); });
    Object.keys(primes).forEach(function (p) {
      var n = cs.map(function (c) { return c[p] || 0; }), m = Math.min(n[0], n[1], n[2]), r = n.map(function (x) { return x - m; });
      if (m) reg.abc[p] = m;
      [[0, 1, 'ab'], [0, 2, 'ac'], [1, 2, 'bc']].forEach(function (t) {
        var k = Math.min(r[t[0]], r[t[1]]);
        if (k) { reg[t[2]][p] = k; r[t[0]] -= k; r[t[1]] -= k; }
      });
      ['a', 'b', 'c'].forEach(function (key, i) { if (r[i]) reg[key][p] = r[i]; });
    });
    var out = {};
    ['a', 'b', 'c', 'ab', 'ac', 'bc', 'abc'].forEach(function (k) { out[k] = vElems(reg[k]); });
    return out;
  }
  function vRepeatDiff(fa, fb) {
    var ca = vCount(fa), cb = vCount(fb);
    return Object.keys(ca).some(function (p) { return cb[p] && ca[p] !== cb[p]; });
  }
  function vSlips(answer, cands) {
    var out = {}, vals = [];
    cands.forEach(function (c) {
      if (c[1] === null || c[1] === answer || vals.indexOf(c[1]) >= 0) return;
      out[c[0]] = c[1]; vals.push(c[1]);
    });
    return out;
  }
  function vFail(msg) { throw new Error('MaffsHcfLcm.venn: ' + msg); }
  function vCheckTwo(id, a, b, reg) {
    if (vProd(reg.a.concat(reg.both)) !== a || vProd(reg.b.concat(reg.both)) !== b) vFail(id + ': the Venn does not rebuild ' + a + ' and ' + b);
    var h = vProd(reg.both), l = vProd(reg.a.concat(reg.both, reg.b));
    if (h !== gcd(a, b) || l !== vLcm(a, b)) vFail(id + ': Venn and gcd/lcm disagree');
    return [h, l];
  }
  function vTwoSlips(a, b, h, l, both, want) {
    if (want === 'hcf') {
      var shared = both.length ? Math.max.apply(null, both) : null;
      return vSlips(h, [['swapped', l], ['hcf_one', both.length ? 1 : null], ['largest_shared_only', shared], ['product', a * b]]);
    }
    return vSlips(l, [['swapped', h], ['product', a * b], ['larger_number', Math.max(a, b)]]);
  }
  function vNumbers(lo, hi, primes) {
    var out = {};
    for (var n = lo; n <= hi; n++) {
      var f = vFactor(n);
      if (f.length >= 2 && f.length <= 5 && f.every(function (p) { return primes.indexOf(p) >= 0; })) out[n] = f;
    }
    return out;
  }
  function vPickPairs(rng, pool, count, wantRepeat, used, o) {
    o = o || {};
    var cap = o.cap || 2, nums = Object.keys(pool).map(Number).sort(vNum), cand = [];
    for (var i = 0; i < nums.length; i++) for (var j = i + 1; j < nums.length; j++) {
      var a = nums[i], b = nums[j], g = gcd(a, b);
      if (!!o.coprime !== (g === 1)) continue;
      if ((g === a || g === b) !== !!o.nest) continue;
      if (o.lcmMax && vLcm(a, b) > o.lcmMax) continue;
      cand.push([a, b]);
    }
    cand = shuffle(rng, cand);
    var rep = cand.filter(function (p) { return vRepeatDiff(pool[p[0]], pool[p[1]]); });
    var oth = cand.filter(function (p) { return !vRepeatDiff(pool[p[0]], pool[p[1]]); });
    var chosen = [], key = o.taken || {};     // o.taken: shared by one stage's calls, so no pair repeats in a stage
    function take(src, k) {
      var n = 0;
      for (var s = 0; s < src.length; s++) {
        var p = src[s];
        if (n >= k || chosen.length >= count) break;
        if (key[p] || (used[p[0]] || 0) >= cap || (used[p[1]] || 0) >= cap) continue;
        chosen.push(p); key[p] = 1;
        used[p[0]] = (used[p[0]] || 0) + 1; used[p[1]] = (used[p[1]] || 0) + 1;
        n++;
      }
      return n;
    }
    if (take(rep, wantRepeat) < wantRepeat) vFail('too few repeat pairs');
    take(oth, count - chosen.length);
    take(rep, count - chosen.length);
    if (chosen.length < count) vFail('only ' + chosen.length + ' of ' + count + ' pairs');
    return chosen.map(function (p) { return rng() < 0.5 ? p : [p[1], p[0]]; });
  }
  function vEasiest(pool) {
    return function (p, q) {
      return (pool[p[0]].length + pool[p[1]].length) - (pool[q[0]].length + pool[q[1]].length) ||
             Math.max(p[0], p[1]) - Math.max(q[0], q[1]);
    };
  }

  function vStage1(rng) {
    var pool = vNumbers(12, 200, V_PRIMES), used = {}, taken = {}, items = [];
    var halves = [[true, vPickPairs(rng, pool, 24, 6, used, { taken: taken })],
                  [false, vPickPairs(rng, pool, 24, 12, used, { taken: taken })]];
    halves.forEach(function (h) {
      h[1].sort(vEasiest(pool)).forEach(function (p) {
        var a = p[0], b = p[1], reg = vRegions2(pool[a], pool[b]), id = 's1-' + ('0' + (items.length + 1)).slice(-2);
        var hl = vCheckTwo(id, a, b, reg);
        items.push({ id: id, stage: 1, nums: [a, b], fact: [pool[a], pool[b]], linked: h[0], regions: reg,
                     repeat_diff: vRepeatDiff(pool[a], pool[b]), hcf: hl[0], lcm: hl[1] });
      });
    });
    if (items.slice(24).filter(function (i) { return i.repeat_diff; }).length < 12) vFail('s1: fewer than 12 repeat cases unlinked');
    return items;
  }
  function vTwoStage(rng, stage, pool, pairs, extra) {
    return pairs.sort(vEasiest(pool)).map(function (p, n) {
      var a = p[0], b = p[1], reg = vRegions2(pool[a], pool[b]), id = 's' + stage + '-' + ('0' + (n + 1)).slice(-2);
      var hl = vCheckTwo(id, a, b, reg), it = { id: id, stage: stage, nums: [a, b] };
      extra(it, n, pool[a], pool[b]);
      it.regions = reg; it.hcf = hl[0]; it.lcm = hl[1];
      it.slips_hcf = vTwoSlips(a, b, hl[0], hl[1], reg.both, 'hcf');
      it.slips_lcm = vTwoSlips(a, b, hl[0], hl[1], reg.both, 'lcm');
      return it;
    });
  }
  function vStage2(rng) {
    var pool = vNumbers(12, 200, V_PRIMES), used = {}, taken = {};
    // the scarce kinds first (nothing shared, one divides the other), so the cap on each number cannot starve them
    var pairs = vPickPairs(rng, pool, 4, 0, used, { coprime: true, lcmMax: 1000, taken: taken })
      .concat(vPickPairs(rng, pool, 2, 0, used, { nest: true, lcmMax: 1000, taken: taken }))
      .concat(vPickPairs(rng, pool, 42, 14, used, { lcmMax: 1000, taken: taken }));
    var items = vTwoStage(rng, 2, pool, pairs, function (it, n) { it.show = n % 2 === 0 ? 'list' : 'powers'; });
    if (items.filter(function (i) { return i.hcf === 1; }).length !== 4) vFail('s2: want exactly 4 with HCF 1');
    return items;
  }
  function vStage3(rng) {
    var pool = vNumbers(12, 150, [2, 3, 5, 7]), used = {};
    var pairs = vPickPairs(rng, pool, 48, 24, used, { cap: 3, lcmMax: 1000 });
    var items = vTwoStage(rng, 3, pool, pairs, function (it, n, fa, fb) { it.fact = [fa, fb]; it.repeat_diff = vRepeatDiff(fa, fb); });
    if (items.filter(function (i) { return i.repeat_diff; }).length < 24) vFail('s3: fewer than 24 repeat cases');
    return items;
  }

  var VENN_CONTEXTS = [
    ['packs', 'hcf', 12, 90, function (a, b) { return a + ' red pens and ' + b + ' blue pens are shared into identical packs, with none left over. What is the greatest number of packs?'; }, 'packs'],
    ['ribbon', 'hcf', 24, 150, function (a, b) { return 'Two ribbons, ' + a + ' cm and ' + b + ' cm long, are cut into pieces all the same length, with nothing left over. What is the longest each piece can be?'; }, 'cm'],
    ['tiles', 'hcf', 40, 150, function (a, b) { return 'A floor ' + a + ' cm by ' + b + ' cm is covered with identical square tiles, none of them cut. What is the largest side length the tiles can have?'; }, 'cm'],
    ['teams', 'hcf', 12, 60, function (a, b) { return a + ' boys and ' + b + ' girls are split into teams, each team with the same number of boys and the same number of girls, and nobody left out. What is the greatest number of teams?'; }, 'teams'],
    ['buses', 'lcm', 6, 30, function (a, b) { return 'One bus leaves the station every ' + a + ' minutes and another every ' + b + ' minutes. They both leave at 9:00. How many minutes later do they next leave together?'; }, 'minutes'],
    ['hotdogs', 'lcm', 4, 24, function (a, b) { return 'Hot dogs come in packs of ' + a + ' and buns in packs of ' + b + '. What is the smallest number of hot dogs you can buy and have exactly the same number of buns?'; }, 'hot dogs'],
    ['lights', 'lcm', 6, 40, function (a, b) { return 'Two lighthouses flash every ' + a + ' seconds and every ' + b + ' seconds. They flash together now. How many seconds until they next flash together?'; }, 'seconds'],
    ['laps', 'lcm', 40, 100, function (a, b) { return 'Two runners take ' + a + ' seconds and ' + b + ' seconds to lap a track. They start together on the line. After how many seconds are they next on the line together?'; }, 'seconds']
  ];
  function vStage4(rng) {
    var items = [], seen = {};
    VENN_CONTEXTS.forEach(function (c) {
      var key = c[0], want = c[1], cand = [];
      for (var a = c[2]; a <= c[3]; a++) for (var b = a + 1; b <= c[3]; b++) {
        var g = gcd(a, b);
        if (g < 2 || g === a || g === b) continue;
        if (vFactor(a).concat(vFactor(b)).some(function (p) { return p > 7; })) continue;
        if (want === 'lcm' && vLcm(a, b) > 400) continue;
        cand.push([a, b]);
      }
      var got = 0;
      shuffle(rng, cand).forEach(function (p) {
        if (got === 6 || seen[p]) return;
        seen[p] = 1; got++;
        var q = rng() < 0.5 ? [p[1], p[0]] : p, x = q[0], y = q[1], reg = vRegions2(vFactor(x), vFactor(y));
        var hl = vCheckTwo('s4-' + key + '-' + x + '-' + y, x, y, reg), ans = want === 'hcf' ? hl[0] : hl[1];
        items.push({ id: '', stage: 4, context: key, want: want, nums: [x, y], text: c[4](x, y), unit: c[5], regions: reg,
                     hcf: hl[0], lcm: hl[1], answer: ans,
                     slips: vSlips(ans, [['wrong_operation', want === 'hcf' ? hl[1] : hl[0]], ['product', x * y]]) });
      });
      if (got !== 6) vFail('s4 ' + key + ': only ' + got);
    });
    function bySize(i, j) { return Math.max(i.nums[0], i.nums[1]) - Math.max(j.nums[0], j.nums[1]); }
    var hc = items.filter(function (i) { return i.want === 'hcf'; }).sort(bySize);
    var lc = items.filter(function (i) { return i.want === 'lcm'; }).sort(bySize);
    var out = [];
    hc.forEach(function (x, k) { out = out.concat(rng() < 0.5 ? [x, lc[k]] : [lc[k], x]); });
    out.forEach(function (it, n) { it.id = 's4-' + ('0' + (n + 1)).slice(-2); });
    return out;
  }

  function vPowers(ps, e, keepZero) {
    var o = {};
    ps.forEach(function (p) { if (keepZero || e[p]) o[p] = e[p]; });
    return o;
  }
  function vFromPowers(ps, e) { return vProd(ps.map(function (p) { return Math.pow(p, e[p]); })); }
  function vStage5(rng) {
    var items = [];
    // 5a three numbers
    var pool = vNumbers(12, 200, [2, 3, 5, 7]), nums = Object.keys(pool).map(Number).sort(vNum), trip = [];
    for (var i = 0; i < nums.length; i++) for (var j = i + 1; j < nums.length; j++) for (var k = j + 1; k < nums.length; k++) {
      var a = nums[i], b = nums[j], c = nums[k];
      if (gcd(gcd(a, b), c) < 2 || vLcm(vLcm(a, b), c) > 2000) continue;
      if (b % a === 0 || c % a === 0 || c % b === 0) continue;
      var r3 = vRegions3([pool[a], pool[b], pool[c]]);
      if (!r3.ab.length && !r3.ac.length && !r3.bc.length) continue;
      trip.push([a, b, c]);
    }
    var used = {}, chosen = [];
    shuffle(rng, trip).forEach(function (t) {
      if (chosen.length === 16 || t.some(function (x) { return (used[x] || 0) >= 2; })) return;
      chosen.push(t); t.forEach(function (x) { used[x] = (used[x] || 0) + 1; });
    });
    if (chosen.length !== 16) vFail('s5 three: only ' + chosen.length);
    chosen.sort(function (p, q) { return Math.max.apply(null, p) - Math.max.apply(null, q); }).forEach(function (t, n) {
      var fs = [pool[t[0]], pool[t[1]], pool[t[2]]], reg = vRegions3(fs);
      ['a', 'b', 'c'].forEach(function (key, idx) {
        var inside = Object.keys(reg).filter(function (r) { return r.indexOf(key) >= 0; });
        if (vProd([].concat.apply([], inside.map(function (r) { return reg[r]; }))) !== t[idx]) vFail('s5 three ' + n + ': rebuild ' + key);
      });
      var h = vProd(reg.abc), l = vProd([].concat.apply([], Object.keys(reg).map(function (r) { return reg[r]; })));
      if (h !== gcd(gcd(t[0], t[1]), t[2]) || l !== vLcm(vLcm(t[0], t[1]), t[2])) vFail('s5 three ' + n + ': Venn and gcd/lcm disagree');
      items.push({ id: '', stage: 5, kind: 'three', nums: t, fact: fs, centre_given: n % 2 === 0, regions: reg, hcf: h, lcm: l,
                   slips_hcf: vSlips(h, [['swapped', l], ['pair_hcf', gcd(t[0], t[1])], ['hcf_one', 1]]),
                   slips_lcm: vSlips(l, [['swapped', h], ['product', t[0] * t[1] * t[2]], ['pair_lcm', vLcm(t[0], t[1])]]) });
    });
    // 5b find the other number
    var cand = [];
    for (i = 0; i < nums.length; i++) for (j = i + 1; j < nums.length; j++) {
      var g = gcd(nums[i], nums[j]);
      if (g >= 2 && g !== nums[i] && g !== nums[j]) cand.push([nums[i], nums[j]]);
    }
    var got = 0, seenN = {};
    shuffle(rng, cand).forEach(function (p) {
      if (got === 8 || seenN[p[0]] || seenN[p[1]]) return;
      seenN[p[0]] = seenN[p[1]] = 1;
      var a = p[0], b = p[1], h = gcd(a, b), l = vLcm(a, b);
      if (h * l / a !== b) vFail('backwards ' + a + ' ' + b);
      for (var x = 1; x <= l; x++) if (x !== b && l % x === 0 && gcd(a, x) === h && vLcm(a, x) === l) vFail('backwards ' + a + ' ' + b + ': not unique');
      items.push({ id: '', stage: 5, kind: 'other_number', given: a, hcf: h, lcm: l, answer: b,
                   slips: vSlips(b, [['h_times_l', h * l], ['l_over_h', l / h], ['l_over_a_only', l / a]]) });
      got++;
    });
    if (got !== 8) vFail('s5 other number: only ' + got);
    // 5b missing powers: a's power of one prime and b's power of another, from the HCF and LCM in index form
    var seenP = {}, tries = 0;
    got = 0;
    while (got < 8 && tries++ < 5000) {
      var ps = vSample(rng, [2, 3, 5, 7], 3), ea = {}, eb = {};
      ps.forEach(function (q) { ea[q] = vInt(rng, 0, 3); });
      ps.forEach(function (q) { eb[q] = vInt(rng, 0, 3); });
      if (!ps.every(function (q) { return ea[q] || eb[q]; })) continue;
      if (!ea[ps[0]] || !eb[ps[1]]) continue;
      if (ps.every(function (q) { return ea[q] === eb[q]; })) continue;          // the two numbers must differ
      var hp = {}, lp = {};
      ps.forEach(function (q) { hp[q] = Math.min(ea[q], eb[q]); lp[q] = Math.max(ea[q], eb[q]); });
      var sols = [];
      for (var x = 0; x <= 6; x++) for (var y = 0; y <= 6; y++) {
        var ta = Object.assign({}, ea), tb = Object.assign({}, eb);
        ta[ps[0]] = x; tb[ps[1]] = y;
        if (ps.every(function (q) { return Math.min(ta[q], tb[q]) === hp[q] && Math.max(ta[q], tb[q]) === lp[q]; })) sols.push([x, y]);
      }
      if (sols.length !== 1) continue;
      var av = vFromPowers(ps, ea), bv = vFromPowers(ps, eb);
      if (av > 5000 || bv > 5000) continue;
      var pk = JSON.stringify([vPowers(ps, ea, true), vPowers(ps, eb, true)]);
      if (seenP[pk]) continue;
      seenP[pk] = 1;
      if (vFromPowers(ps, hp) !== gcd(av, bv) || vFromPowers(ps, lp) !== vLcm(av, bv)) vFail('missing powers: gcd/lcm disagree');
      items.push({ id: '', stage: 5, kind: 'missing_powers', a_powers: vPowers(ps, ea, true), b_powers: vPowers(ps, eb, true),
                   hidden: [['a', ps[0]], ['b', ps[1]]], hcf_powers: vPowers(ps, hp, true), lcm_powers: vPowers(ps, lp, true),
                   answer: [ea[ps[0]], eb[ps[1]]] });
      got++;
    }
    if (got !== 8) vFail('s5 missing powers: only ' + got);
    // 5c index form only: always a shared prime at different powers
    got = 0;
    while (got < 16) {
      ps = vSample(rng, V_PRIMES, vChoice(rng, [3, 3, 4])).sort(vNum);
      ea = {}; eb = {};
      ps.forEach(function (q) { ea[q] = vInt(rng, 0, 4); });
      ps.forEach(function (q) { eb[q] = vInt(rng, 0, 4); });
      if (!ps.every(function (q) { return ea[q] || eb[q]; })) continue;
      if (!ps.some(function (q) { return ea[q] && eb[q] && ea[q] !== eb[q]; })) continue;
      var sa = 0, sb = 0;
      ps.forEach(function (q) { sa += ea[q]; sb += eb[q]; });
      if (sa < 3 || sb < 3) continue;
      pk = JSON.stringify([vPowers(ps, ea, true), vPowers(ps, eb, true)]);
      if (seenP[pk]) continue;
      seenP[pk] = 1;
      hp = {}; lp = {};
      ps.forEach(function (q) { hp[q] = Math.min(ea[q], eb[q]); lp[q] = Math.max(ea[q], eb[q]); });
      items.push({ id: '', stage: 5, kind: 'index_form', a_powers: vPowers(ps, ea), b_powers: vPowers(ps, eb),
                   hcf_powers: vPowers(ps, hp), lcm_powers: vPowers(ps, lp) });
      got++;
    }
    items.forEach(function (it, n) { it.id = 's5-' + ('0' + (n + 1)).slice(-2); });
    return items;
  }

  var VENN_BUILD = { 1: vStage1, 2: vStage2, 3: vStage3, 4: vStage4, 5: vStage5 }, vCache = {};
  function venn(stage) {
    if (!VENN_BUILD[stage]) throw new Error('MaffsHcfLcm.venn: no stage ' + stage);
    if (!vCache[stage]) vCache[stage] = VENN_BUILD[stage](makeRng(VENN_SEED + stage * 7919));
    return vCache[stage];
  }

