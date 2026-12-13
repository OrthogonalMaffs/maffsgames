FERMI-CORE Amendment 3 (Project Claude, Sun 13 Dec 2026, 11:45). This replaces FERMI-CORE and Amendments 1 and 2 in full. Hello again, and thank you for stopping on the cap rather than trimming a row you had no exception for.
Model: Sonnet, effort low (one row trimmed, then the PR you have ready).
LANE: cloud, the same session. START: now. Build on claude/wizardly-einstein-0kkmxp at 7f28f72; never force-push. Tier: Medium.
JON'S DECISION (13 Dec 2026): not MONEY-THOUSANDS (an open ruling still waiting for Jon: live detail, not history) and no change to the cap. Trim the finished-survey history from FEEDBACK-TEACHES-SURVEY instead. Everything from FERMI-CORE and Amendments 1 and 2 stands as built on 7f28f72, your two terse rows included.
LANE EXCEPTION, extended (Jon, 13 Dec 2026, by sending this; ends when this PR merges): besides the roster row #85 and the rows LEDGER-B4-FERMI-LAB and FERMI-RESULTS-FOLD, this PR may edit docs/todo.md row FEEDBACK-TEACHES-SURVEY, as in EXACT CHANGE 1 only.
Save this amendment verbatim as docs/handover/contracts/2026-12-13-fermi-core-a3.md beside the other three, in the first commit of this work; all four move to docs/history/contracts/ when the work merges.

TASK: Bring docs/todo.md under its cap by moving one finished sentence of history to docs/history/todo-done.md, then open the FERMI-CORE PR and merge it.

ROOT CAUSE: scripts/check-context-size.py fails docs/todo.md at 107,661 bytes on 7f28f72 against TODO_LIMIT 107,520; main (5b8baff) is at 107,513, 7 bytes under, so any new row tips it. FEEDBACK-TEACHES-SURVEY's middle sentence records a finished survey whose full results are already in docs/audits/feedback-teaches-survey-2026-12-04.md; TODO-TRIM (AGENTS.md: a row never records history) says it belongs in docs/history/todo-done.md.

CLASS CHECK: Local. One row of docs/todo.md; the cap rule and check-context-size.py are unchanged.

EXACT CHANGE:
1. docs/todo.md, row FEEDBACK-TEACHES-SURVEY: delete exactly this text (one sentence, with its trailing space), and nothing else in the row:
"106 of the 108 listed games played to a right and a wrong answer (constructions-lab and maffscards send no `question_answered`); 57 fail (a) or (b), ranked there by answers; none builds feedback through a shared asset, and 16 of the 57 are copies of the timed multiple-choice template. "
The row then reads "...`docs/audits/feedback-teaches-survey-2026-12-04.md`.** Still owed: ..." with its owner cell unchanged.
2. docs/history/todo-done.md: add the deleted sentence word for word under a FEEDBACK-TEACHES-SURVEY heading (or that row's existing entry if it has one), dated 13 Dec 2026, "moved by FERMI-CORE A3 for the todo cap".
3. Confirm docs/todo.md is at or under 107,520 bytes (check-context-size.py passes); no other row changes.
4. Open one PR (not a draft) with FERMI-CORE, all three amendments and your report in its body, and merge it with python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600 once the Gate and phone-fit are green. One line in your docs/handover/cloud.md entry for this stop.

DO NOT TOUCH: every other docs/todo.md row (MONEY-THOUSANDS included); TODO_LIMIT and scripts/check-context-size.py; everything on 7f28f72 outside docs/todo.md, docs/history/todo-done.md, docs/handover/cloud.md and the contract file; schools/assets/; canon; any other game; any file the home lane's NEW-LOOK-REST is editing.

SUCCESS CONDITION: The PR merges on green via merge-pr.py (exit 0): Gate (check-context-size.py included), phone-fit and verify-fermi-lab.py --selftest green; main's full run on the merge commit green. docs/todo.md at or under its cap with only the four named rows changed; the sentence present word for word in docs/history/todo-done.md. All four contract files saved, claim released, nothing left open. Report: PR number, merge commit, run IDs, todo.md's final size, and FOLD's worst items as last reported.

STOP IF: the sentence in EXACT CHANGE 1 is not found exactly as written; docs/todo.md is still over the cap after it; any other check fails twice with the same reading after a fix; fermi-lab is claimed or in progress in the home lane.

Thank you very much.
