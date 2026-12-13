FERMI-CORE Amendment 4 (Project Claude, Sun 13 Dec 2026, 12:30). This replaces FERMI-CORE and Amendments 1-3 in full. Hello again, and thank you: both failures were Project Claude's errors in the contract, not yours, and stopping was right.
Model: Sonnet, effort low (three small edits, then the PR you have open).
LANE: cloud, the same session. START: now. Build on PR #1046's branch at c87ceec; never force-push. Tier: Medium.
JON'S DECISION (13 Dec 2026): (1) option B: the Step 1 right feedback opens "Correct.", as Jon ruled on 3 Dec 2026 (CORRECT-OPENER); no ALLOW entry. (2) reword "wait" in eq_red_lights; no exemption in check-banks.py. (3) clear the fixed fermi-lab::core entry from the ledger. Everything from FERMI-CORE and Amendments 1-3 stands as built on c87ceec.
LANE EXCEPTION, extended (Jon, 13 Dec 2026, by sending this; ends when this PR merges): besides what Amendments 1-3 allow, this PR may edit data/check-ledger.json (the fermi-lab::core entry only) and the one eq_red_lights string in EXACT CHANGE 2.
Save this amendment verbatim as docs/handover/contracts/2026-12-13-fermi-core-a4.md beside the other four, in your next commit; all five move to docs/history/contracts/ when the work merges.

TASK: Clear #1046's two Gate failures (right-answer opener; bank lint B6 and the stale B4 ledger entry) and merge it.

ROOT CAUSE: Shown on c87ceec by the Gate. (1) scripts/check-right-opener.py fails games/fermi-lab/index.html:879: the Step 1 right feedback opens "Yes.", against Jon's ruling of 3 Dec 2026 that right-answer feedback opens "Correct." (FERMI-CORE wrote "Yes." in error). (2) scripts/check-banks.py B6 matches the whole word "wait" (DRAFT_PATTERNS, \bwait\b) in eq_red_lights' followUp.right: "a longer wait at every light". (3) data/check-ledger.json still records fermi-lab::core (15 questions, under 40), which this PR fixes, so CI reports it stale.

CLASS CHECK: Local. Each is this PR's own text or its own fixed ledger entry; the checks are right and stay unchanged.

EXACT CHANGE:
1. games/fermi-lab/index.html: the Step 1 right-direction feedback opens "Correct." instead of "Yes." (the rest of the line unchanged; the wrong opener "Not quite." unchanged). scripts/verify-fermi-lab.py: wherever it expects "Yes." (IN CHROMIUM, FOLD, selftest), expect "Correct.".
2. games/fermi-lab/index.html, eq_red_lights' followUp.right: "Larger, because a longer wait at every light adds up over all 460 journeys." becomes exactly "Larger, because a longer stop at every light adds up over all 460 journeys." Nothing else in the item changes.
3. data/check-ledger.json: remove the fermi-lab::core B4 entry only (detail "level 'core' has 15 question(s), below the 40 minimum"). Do not run --write-ledger over the whole file; confirm git diff on the ledger shows only that entry removed (and any count it carries for fermi-lab B4 adjusted, if the file keeps one).
4. One line in docs/handover/cloud.md's FERMI-CORE entry for this stop. Push, let the Gate run, and merge with python -X utf8 scripts/merge-pr.py 1046 --watch --wait 3600.

DO NOT TOUCH: scripts/check-right-opener.py and its ALLOW list; scripts/check-banks.py and its markers; every other ledger entry; every other Core item and string; everything else on c87ceec outside the files named here; schools/assets/; canon; any other game.

SUCCESS CONDITION: #1046 merges on green via merge-pr.py (exit 0); check-right-opener.py, check-banks.py --ci, verify-fermi-lab.py --selftest and phone-fit green; main's full run on the merge commit green. All five contract files saved; nothing left open. Report: merge commit, run IDs, and the ledger diff.

STOP IF: any other check fails; the ledger cannot lose that one entry without other entries changing; any check fails twice with the same reading after a fix.

Thank you very much.
