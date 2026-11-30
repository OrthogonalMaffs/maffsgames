VENN-DIAGRAMS-AGAIN-BUILD AMENDMENT 1 (Project Claude, Sun 29 Nov 2026 20:40; ruling on the Aa 375x667 STOP on PR #953). Cloud lane, PR #953. If this is a new session: check out branch claude/dazzling-allen-psfotz (PR #953, head 63be556), read docs/handover/contracts/2026-11-29-venn-diagrams-again-build.md there (the contract this amends) and the STOP IF entry in docs/handover/cloud.md, merge main in, then apply the changes below.

Jon's rulings, 29 Nov 2026 20:28: the shorter Stage 4 question texts below ("yes those shorter texts work"); a separate answer line may be dropped where the working line already states the same answer ("2 is a good decision"). No exception for Aa at any size: Aa exists for dyslexic readers, who are core to the audience.

Changes to the contract:
1. The bank. In schools/assets/hcf-lcm-gen.js on your branch, replace the VENN_CONTEXTS array (from the line "  var VENN_CONTEXTS = [" to its closing "  ];" inclusive) with the lines below, verbatim. Nothing else changes: same contexts, ranges, units and order, so every item's numbers, answers and slips are unchanged; only the 48 Stage 4 "text" fields change (now 105-120 characters, from 120-170).
   - The block's sha256 becomes f74783548682810bcb0e7c77ca28cbd1191f99d94ade6e34397b4c01a4381ee5.
   - The file's sha256 becomes e48c7de2771913ab8513d394f4d1ce912d2b1d23f5958537d2445dd09143da02.
   - The 240-item output's sha256 (step 2's definition) becomes 70c18fda1641c68a27aa16b855e98c88c3cf1d0d569ee84027127aa7fb493d73.
   - The 6 P's output is unchanged: 5bc603ff6a6b284d01918645fc6fd59a269372d6c2d496be2693b18a68fd8ff5.
   Update every place your verifier and PR state these hashes.
2. Correction: the SUCCESS CONDITION's short file hash "6f9ab852…c0f361" was Project Claude's error; you were right to read step 2's full hash. Both are now superseded by change 1. The SUCCESS CONDITION's first line now reads: "schools/assets/hcf-lcm-gen.js has sha256 e48c7de2771913ab8513d394f4d1ce912d2b1d23f5958537d2445dd09143da02; venn(1..5) gives 240 items, hash 70c18fda1641c68a27aa16b855e98c88c3cf1d0d569ee84027127aa7fb493d73; gen-six-ps.py --check passes with The 6 P's unchanged."
3. Step 3k, Wrong: the separate line giving the right answer as a number (or the right button) is dropped wherever the working line states that same answer; the highlighted right button or the drawn correct Venn stays. Apply this on every stage, not only Stage 4. The verifier's step 5c check ("every wrong answer shows exactly its LINES line, the right answer, the working and Next") counts the answer as shown when the working states it; say so in a comment naming this amendment.
4. Your "Decided for you" items are accepted: the index-form answer line already dropped; the empty tray, the Check buttons and the instruction half of the prompt stepping aside after marking; the student's own marked diagram, or Stage 2's question diagram, stepping aside as a last resort (SR-35), never the correct diagram shown after a wrong answer.
5. Stage 5's s5-04 and s5-10: apply change 3, then re-measure. If either is still below the fold at 375 x 667 Aa, stop and report the figures (the STOP IF stands); do not shrink tiles under 36 px, text, or the correct diagram.
6. Save this amendment verbatim as docs/handover/contracts/<date>-venn-diagrams-again-build-amendment-1.md and include it in the PR. The PR body's pointer to the committed contract file is fine.

Then re-run the verifier, phone fit (normal, Aa, laptop) and the Gate. The tier is unchanged: Medium, merge on green with merge-pr.py; the game merges unlisted.

THE NEW VENN_CONTEXTS (verbatim):
  var VENN_CONTEXTS = [
    ['packs', 'hcf', 12, 90, function (a, b) { return a + ' red and ' + b + ' blue pens are shared into identical packs, none left over. What is the greatest number of packs?'; }, 'packs'],
    ['ribbon', 'hcf', 24, 150, function (a, b) { return 'Ribbons of ' + a + ' cm and ' + b + ' cm are cut into equal pieces, none left over. What is the longest a piece can be?'; }, 'cm'],
    ['tiles', 'hcf', 40, 150, function (a, b) { return 'A floor ' + a + ' cm by ' + b + ' cm is covered with identical square tiles, none cut. What is the largest side the tiles can have?'; }, 'cm'],
    ['teams', 'hcf', 12, 60, function (a, b) { return a + ' boys and ' + b + ' girls are split into identical teams, nobody left out. What is the greatest number of teams?'; }, 'teams'],
    ['buses', 'lcm', 6, 30, function (a, b) { return 'Buses leave every ' + a + ' minutes and every ' + b + ' minutes, both at 9:00. How many minutes until they next leave together?'; }, 'minutes'],
    ['hotdogs', 'lcm', 4, 24, function (a, b) { return 'Hot dogs come in packs of ' + a + ' and buns in packs of ' + b + '. What is the fewest hot dogs you can buy with exactly as many buns?'; }, 'hot dogs'],
    ['lights', 'lcm', 6, 40, function (a, b) { return 'Two lighthouses flash every ' + a + ' seconds and every ' + b + ' seconds, together now. How long until they next flash together?'; }, 'seconds'],
    ['laps', 'lcm', 40, 100, function (a, b) { return 'Two runners lap a track in ' + a + ' seconds and ' + b + ' seconds, starting together. When are they next on the line together?'; }, 'seconds']
  ];
