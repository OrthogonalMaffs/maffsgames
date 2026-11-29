ANSWER-AUDIT-RUN — home lane (on Jon's PC: it needs his key) — Small tier (a report only): merges on green
Recommended: Claude Code, Sonnet, effort medium. The script exists and is documented; this runs it and commits its report.
Send when: now (Sun 29 Nov 2026, 16:30; the key was made on 16 Nov; the home lane is free). Re-checked against main 1806521. The cloud lane is running 3-GON-START-ART at the same time (different files); if main moves before you merge, merge main in and re-run the Gate.

TASK: Run the answer audit (scripts/audit-answers.py) over its 21 games, using Jon's API credit before it expires at 00:00 UTC on 6 Dec 2026, and commit the report for Project Claude to triage.

ROOT CAUSE: Row ANSWER-AUDIT-RUN (docs/todo.md): contract ANSWER-AUDIT-PILOT (16 Nov 2026) built the tool; it has never been run. The $100 credit expires 6 Dec 2026 (the row). Jon, 28 Nov 2026: "lets try and plan that in for tomorrow."

CLASS CHECK: Not a bug class: running an existing, documented tool. The audit is itself the architectural check (an independent solver against every bank); its findings are leads, never edits.

EXACT CHANGE:
0. Already done (16 Nov 2026): API key "maffs-audit" created in the Claude Console (promo credit only, no payment method on file); saved alone in /home/maffs/.config/maffs/anthropic-audit-key, mode 600, 107 bytes. The anthropic package was installed into ~/.venvs/maffs (Python 3.12). An unused ~/.venvs/audit also exists: leave it. ~/mg-audit is an old detached worktree at 0f4f19e5: do not use it; work in your own fresh worktree from origin/main as usual.

1. First commit: your lane's standing close-out of its previous task (FUNCTION-BRACKETS-FIT, #949: its run IDs and merge, as its home.md entry says), and this contract saved verbatim as docs/handover/contracts/2026-11-29-answer-audit-run.md.

2. Check the key file without reading it: `stat -c '%a %s' ~/.config/maffs/anthropic-audit-key` must show 600 and a non-zero size. Never cat, print, copy or log it, and never set ANTHROPIC_API_KEY. If the shell already has ANTHROPIC_API_KEY set, stop (STOP IF 1).

3. Use ~/.venvs/maffs/bin/python for every command below (written "python"); first confirm `~/.venvs/maffs/bin/python -c "import anthropic"` succeeds. `python -X utf8 scripts/extract-banks.py`, then `python -X utf8 scripts/audit-answers.py --dry-run`. Record in the PR body: questions sent per game, the total sent, the total excluded for a figure, and the estimated cost of each pass. (16 Nov: 1,228 sent, 137 excluded, about $13 for pass 1, at most about $50 for pass 2. Banks have changed since, so the count may differ a little.)

4. The pilot: `python -X utf8 scripts/audit-answers.py --game surd-simplifier`. Record its counts (agree, resolved, disagree, unclear, error) and its actual cost.

5. All 21: `python -X utf8 scripts/audit-answers.py` (default --max-usd 50). A batch can take a while: run it in the background and check on it, rather than one long foreground call. If it is interrupted, resume with --batch-id / --pass2-batch-id from data/audit/<run>/state.json, as the script's docstring says; never start a second fresh full run while one batch is still open.

6. Commit docs/audits/answer-audit-<date>.md (the script's report). This contract overrides the docstring's "not committed by this task": Project Claude triages it from the repo. If a check requires docs/audits/REGISTER.md to list it, do what that check says. Never commit data/audit/ (gitignored) or anything containing the key.

7. Row ANSWER-AUDIT-RUN in docs/todo.md: rewrite it to what is still owed: "Project Claude triages every DISAGREE and UNCLEAR in docs/audits/answer-audit-<date>.md (a lead, not a verdict); Jon decides whether to widen it to more games." Move the finished part (the run steps) word for word to docs/history/todo-done.md, with the run's totals and actual cost.

8. Totals in the PR body and home.md: per game and overall, the counts by status, both passes' actual tokens and cost, and the credit used.

DO NOT TOUCH: any bank, game, verifier or checker (the audit's findings are leads: nothing is changed because of them in this task); scripts/audit-answers.py and scripts/extract-banks.py; canon; AGENTS.md; the roster; docs/handover/cloud.md; games/3-gon-line-up/ and scripts/verify-3-gon-line-up.py (the cloud lane's task); ~/.venvs/audit and ~/mg-audit.

SUCCESS CONDITION: The dry run, the pilot and the full run have completed within the $50 cap; the report is committed at docs/audits/answer-audit-<date>.md with every DISAGREE and UNCLEAR listed; the key was never printed, logged or committed; row ANSWER-AUDIT-RUN is rewritten to the triage; Gate green; merged with merge-pr.py --watch; main green.

STOP IF: (1) The key file is missing, not mode 600, inside the repository, or ANTHROPIC_API_KEY is set in the shell: stop and report (Jon fixes it). (2) `import anthropic` fails in ~/.venvs/maffs: report the error; do not install into any other environment. (3) extract-banks.py reports a missing bank, or the dry run sends fewer than 1,000 questions: report the per-game counts. (4) The dry run's pass 1 estimate exceeds $30, or the script refuses to start under --max-usd: report the figures; do not raise the cap. (5) The pilot's ERROR plus UNCLEAR exceeds 10% of what it sent (the extraction or prompts may be broken): stop before the full run and report. (6) Any request is refused by the script's pre-send check: report which; never bypass it. (7) The API returns an authentication, billing or credit error: stop and report. (8) A check still fails after your second fix (standing rule). (9) merge-pr.py can't reach GitHub, or a push is refused (never force). (10) Anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies: report it under "Decided for you", and never use it to override a STOP IF.
