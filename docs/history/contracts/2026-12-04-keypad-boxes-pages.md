# KEYPAD-BOXES-PAGES (contract, verbatim; received 4 Dec 2026)

KEYPAD-BOXES-PAGES. Cloud lane A (a new session). Tier: Medium: merge on green with merge-pr.py (no hold). Runs alongside lane B (PROPORTION-TOPIC, #988); no shared files between them except docs/handover/cloud.md and updates/index.html (add your own entry/line; when merging main in, keep both sides). Send: now (#987 squash-merged as 4f90393; merge-pr.py's last line "main 4f90393 run 47313966366: GREEN"). Branch from origin/main (08501ca or later).
From Project Claude's review of #987 at 2a9092e, 4 Dec 2026 10:11: the lane's STOP IF (two pages read raw() rather than filled() for Check), option A (the lane's recommendation, approved by Project Claude): the pages ask the component. Jon, 07:49 (fractions-only boxes), 09:59 ("all these fixes should be across the board").
Recommended: Claude Code, Opus, medium effort. Two pages brought to the component's contract, a canon line saying so, and a case in each page's verifier.

TASK: Make Who Ate All the Pies? and The 6 P's ask the shared fraction input whether it is filled before Check or Enter can mark, so a box held after a refused decimal point can never be marked on any page.

ROOT CAUSE: Shown (main 08501ca). games/who-ate-all-the-pies/index.html:541 turns Check on from raws() (every raw non-empty), not fi.filled(); its Enter path (:616) already asks fi.filled(). the-6-ps/index.html:1015 (readInput, case 'fraction') reads fractionInput.raw() for Check and Enter alike and never asks filled(). So with a held top box ("0" after 0 then ".") and a digit in the bottom box, both pages can mark 0 over that digit while the line is on screen. Y So Steep? (:626) and Possibly, Maybe (:482) already ask filled().

CLASS CHECK: A class of two call sites bypassing the shared component's readiness test. The authority is fraction-input.js's filled(); the fix is each page asking it (the component is already right), plus a standing line in canon so every future page does the same, held by each fraction page's verifier. Changing raw() to hide held values (option B) is rejected: it would change what raw() means for every caller and hide the cause.

EXACT CHANGE:
0. Close-out of KEYPAD-BOXES (+ KEYPAD-BOXES-HOLD), PR #987 (first commit, per AGENTS.md's cloud close-out rule): move docs/handover/contracts/2026-12-04-keypad-boxes.md to docs/history/contracts/; record in your cloud.md entry: #987 squash-merged as 4f90393 by merge-pr.py, exit 0; main runs check-site 47313966366, phone-fit-full 47313966563, pages 47313965195, each success on attempt 1 (confirm with gh api); and its Record line as #987's lane reported it. If any of those runs is red or unconfirmable, STOP before step 1.
1. games/who-ate-all-the-pies/index.html: refresh() (:541): for a fraction question (fi set), Check is on only when fi.filled(); other question types unchanged.
2. the-6-ps/index.html: for format 'fraction', Check and Enter mark only when fractionInput.filled(); when not filled, they do what the page already does for an unfilled answer (no mark). Other formats unchanged.
3. Canon §7.6.1 (FRACTION-STACK): one line: "A page using MaffsFractionInput turns Check on, and lets Enter mark, only when the input's filled() is true; never from raw()." (KEYPAD-BOXES-PAGES, 4 Dec 2026.)
4. Verifiers: scripts/verify-who-ate-all-the-pies.py and the check that plays The 6 P's fraction case: type 0 then "." into the top box (keyboard; script for "." where a keypad has no point key), then a digit in the bottom box: Check stays off, Enter marks nothing, the line shows; Backspace to empty in the top box, type the right answer: marked right. A plant each, caught: the page's Check turned on from raw() again.
5. /updates/: no line (covered by KEYPAD-BOXES' line).
6. cloud.md entry; merge on green with merge-pr.py (merge origin/main in first if main has gained checks; lane B may have merged).

DO NOT TOUCH: schools/assets/fraction-input.js and keypad.js (#987 stands); every other page; marking logic beyond the readiness test; banks; Proportion Blaster, leaderboards/, the roster and docs/todo.md (lane B's files); Gate registration lines and timings files.

SUCCESS CONDITION: On all four fraction-box pages, a held box keeps Check off and Enter from marking; the canon line in §7.6.1; both verifiers carry the new case with a plant caught; KEYPAD-BOXES closed out in the first commit; merged on green; cloud.md entry written.

STOP IF: main's runs on #987's merge are red or unconfirmable; either page needs more than its readiness test changed; the 6 P's fraction case cannot be reached by its existing check without a new driver (report it); a merge of main brings a conflict that needs more than keeping both sides.
