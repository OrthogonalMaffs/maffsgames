INITIALS-STANDARD (Project Claude, Sat 28 Nov 2026 19:30; checked against main 87ee5bf)
Jon, 27 Nov 2026, 21:25: "make the 3 letters the standard accross the site please" (after LEADERBOARD-PAGE's lane found three games storing a typed name, up to 20 characters, on the device).
RECOMMENDED: Claude Code, Opus 5.5, effort medium. Three game pages onto one shared rule, a guard, the privacy page.
LANE: cloud. SEND: now (alongside FUNCTION-BRACKETS in the home lane; no shared files except /updates/index.html, so whichever merges second merges main in first). First commit carries ESTIMATION-FOUNDATION's close-out (AGENTS.md): #946 squash-merged as 87ee5bf by merge-pr.py; record its last line from that session if you have it (expected form "main 87ee5bf run 46134262712: GREEN"); main's runs on 87ee5bf: check-site 46134262712, phone-fit-full 46134262730, pages 46134261843, each success, first attempt. Move docs/handover/contracts/2026-11-28-estimation-foundation.md and -amendment-1.md to docs/history/contracts/. Save this contract verbatim as docs/handover/contracts/2026-11-28-initials-standard.md in the same commit.
TIER: Medium (merge on green).

TASK: Make three-letter initials the only way a student names anything on MaffsGames: replace the three free-text name boxes with initials under the shared rule, clear the names already stored on devices, guard against a new name box, and make the privacy page say exactly what is stored on the device.

ROOT CAUSE (shown, file:line on 87ee5bf):
- Three games keep a "today's list" with a name a student types, up to 20 characters, on the device only (never sent; no analytics call carries it):
  - games/equatle/index.html:286 (input #lbname, maxlength 20, "Your name…"), list read and written by llb/slb :592-593 under LBK = 'eq_lb_' + date (:580);
  - games/52dle/index.html:212 (input #nameIn, maxlength 20), list under listKey() = '52dle_list_' + level + '_' + date (:1628), read and written :1631-1641;
  - games/prime-or-composite/index.html:237 (input #name-input, maxlength 20, "Anonymous"), list under LKEY = 'poc_lb_' + date (:328), read :525, written :544.
- On a shared college computer each list shows the next student the names of everyone before them; and a typed name can be personal data, so the privacy page (privacy/index.html:172-178, "Local Storage") cannot truthfully say what it says: it lists only the accessibility preference and leaderboard initials, and says they "contain no personal data".
- Everywhere else the site names people by three-letter initials under one shared rule: MaffsInitials in schools/assets/firebase-leaderboard.js:1-37 (normaliseInitials: letters A-Z, upper-cased; isBlocked: a blocked list), used by the leaderboard pop-up (:247-248; refusal message "Those initials are not allowed." :408; saved as mfg_initials :416, read :428). All three pages already load firebase-leaderboard.js (equatle :214, 52dle :133, prime-or-composite :154).

CLASS CHECK: A class: three pages each hand-rolled their own name box instead of using the shared initials rule (the same shape in three components, with a shared rule already in place). The fix is all three onto MaffsInitials, and a guard so no page can add a free-text name box again; not a privacy-page sentence explaining the names.

EXACT CHANGE:
1. First commit: the close-out and contract save in the LANE line above.
2. The three pages: each name box becomes a three-letter initials box (maxlength 3, autocapitalize characters, letters only), validated by MaffsInitials.normaliseInitials and isBlocked exactly as the leaderboard pop-up does (a blocked combination is refused with the pop-up's own message, "Those initials are not allowed."), pre-filled from mfg_initials when saved, and saving to mfg_initials as the pop-up does. Blank still records as the page's current anonymous default. Placeholders and labels say "Your initials". Each list shows initials. Nothing else in the pages changes.
3. Names already stored: on load, each page removes its own past days' list keys (eq_lb_*, 52dle_list_*, poc_lb_* other than today's), and in today's list replaces any entry whose name is not three letters A-Z with "---", keeping its score. Never touch another game's keys.
4. A guard in CI (a check of its own, registered in the CI pack; or an existing static check; named in the report): no page under games/, escape-rooms/ or the site root has a text input for a person's name (placeholder, label, aria-label or id naming a name) that is not limited to three characters and validated through MaffsInitials. Plants, each must FAIL: a maxlength 20 name box restored; an initials box that skips isBlocked; a page writing a name key without MaffsInitials.
5. privacy/index.html, the Local Storage section (:172-178): list everything stored on the device: the accessibility preference; your initials; your own score history and personal bests; and the three games' today's lists, by initials. None of it is personal data, and none of it is sent anywhere except initials you choose to add to a leaderboard score (as the leaderboard paragraph at :169 says). Keep the gameplay-log sentence and the PECR sentence.
6. /updates/: one line (games that keep a list on your device now use your initials, like the leaderboards). docs/handover/cloud.md entry.
7. Merge on green: python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600, run from main's checkout (merge main in and re-run the Gate if main moves first). Record its last line and main's run IDs in cloud.md.

DO NOT TOUCH:
- schools/assets/firebase-leaderboard.js (MaffsInitials and the pop-up as they are), progress.js, the Firebase rules and boards.
- Every other part of the three games (play, scoring, streaks, stats keys, share text).
- Every other game; canon; docs/todo.md; the roster; scripts/merge-pr.py; every workflow.
- No force-push.

SUCCESS CONDITION:
- The three pages take initials only, under MaffsInitials, and show initials; stored names are cleared as in step 3 (proved by a test that seeds a 20-character name and past-day keys, then loads the page).
- The guard and its three plants run in CI; the three games' verifiers pass.
- The privacy page as step 5; /updates/ line.
- Every existing check passes in CI; merged with merge-pr.py, main green; last line and main's run IDs in cloud.md.

STOP IF:
- Any other page stores or sends something a student types about themselves (a name, a class, an email outside the feedback form): list it; do not change it here.
- A game's verifier depends on the 20-character name and cannot be updated without changing what it tests: report it.
- A check still fails after your second fix (standing rule).
- main is red when you come to merge: report it; do not use --override.
- merge-pr.py cannot reach GitHub or refuses for a reason other than freshness: report its output; do not merge another way.
